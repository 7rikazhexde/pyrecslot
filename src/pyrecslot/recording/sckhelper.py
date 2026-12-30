"""ScreenCaptureKit in a process of its own, which ends with the recording.

macOS (seen on 27.2) mixes up programs that are the same executable, as all programs of Python
are: while one of them that has used ScreenCaptureKit is still open, even an idle one, the
others get no answer, and a recording may never begin. A window of pyrecslot stays open for hours,
so it must not use ScreenCaptureKit itself. A helper that hangs can also be replaced.

One helper makes all recordings of pyrecslot, as two of them would disturb each other.

The two sides talk in pickled messages: a request is a number, a name and its arguments, an answer
is the number and ``(True, value)`` or ``(False, key, values)`` for a CaptureError. Answers may come
in another order, as a recording that is being saved does not hold up the others. When the pipe
closes because pyrecslot was killed, the helper ends the recordings, so that the files are complete.
"""

import contextlib
import functools
import itertools
import os
import pickle
import queue
import subprocess
import sys
import threading
import time
from collections.abc import Callable
from pathlib import Path
from typing import IO, Any

from pyrecslot.recording.captureerror import CaptureError
from pyrecslot.recording.sckrecord import Picture, Screen, Stream
from pyrecslot.recording.screens import Display, Window

IDLE_SECONDS = 30.0  # longer than from the check until the start
PICTURE_LIMIT = 4.0
START_LIMIT = 8.0
ASK_LIMIT = 5.0
STOP_LIMIT = 200.0  # the index of a long recording takes a while
TRIES = 2
MISSES = 3  # looks without an answer, while other recordings go on


# ------------------------------------------------------------------ the helper


class _Recordings:
    """The recordings of the helper, each with a key that pyrecslot chose."""

    def __init__(self) -> None:
        """Begin without a recording."""
        # The lock of a recording is held while it starts, so that a stop comes after that.
        self._streams: dict[int, tuple[Stream, threading.Lock]] = {}
        self._busy: list[threading.Thread] = []
        self.stopping: set[int] = set()  # those that pyrecslot has asked to stop

    def __bool__(self) -> bool:
        """Whether something is recorded, or about to be."""
        return bool(self._streams)

    def add(self, key: int, stream: Stream) -> None:
        """Keep a recording that is about to start."""
        self._streams[key] = (stream, threading.Lock())

    def start(self, key: int) -> None:
        """Begin a recording that was added; one that does not start is dropped."""
        stream, lock = self._streams[key]
        with lock:
            try:
                stream.start()
            except BaseException:
                self._streams.pop(key, None)
                with contextlib.suppress(CaptureError):
                    stream.stop()
                raise

    def ended(self, key: int) -> bool:
        """Whether a recording is over although nobody stopped it."""
        return key not in self._streams or self._streams[key][0].ended()

    def stop(self, key: int) -> tuple[bool, str | None]:
        """End a recording.

        Returns:
            Whether the file is complete, and why the recording ended, if that is a failure.
        """
        found = self._streams.get(key)
        if found is None:
            return False, None
        stream, lock = found
        with lock:
            if key not in self._streams:  # stopped, or not started, while this waited
                return False, None
            try:
                return stream.stop(), stream.problem()
            finally:
                self._streams.pop(key, None)

    def in_background(self, work: Callable[[], None]) -> None:
        """Do something that takes a while on a thread of its own."""
        self._busy = [thread for thread in self._busy if thread.is_alive()]
        thread = threading.Thread(target=work, name="pyrecslot-recording", daemon=True)
        self._busy.append(thread)
        thread.start()

    def close(self) -> None:
        """End everything that is still recorded, and wait for all files."""

        def end(key: int) -> None:
            """End one recording."""
            with contextlib.suppress(CaptureError):
                self.stop(key)

        for key in [key for key in self._streams if key not in self.stopping]:
            self.in_background(functools.partial(end, key))
        for thread in self._busy:
            thread.join()


def serve(screen: Screen, requests: IO[bytes], answers: IO[bytes], idle: float) -> None:
    """Answer the requests of pyrecslot.

    It ends when the pipe closes, or when nothing is recorded and nothing was asked for long.

    Args:
        screen: What can be recorded.
        requests: Where the requests come from.
        answers: Where the answers go.
        idle: The seconds without a request after which it ends.
    """
    # None: the pipe is closed. An empty request: a recording was stopped.
    waiting: queue.Queue[tuple[Any, ...] | None] = queue.Queue()
    writing = threading.Lock()
    recordings = _Recordings()

    def read() -> None:
        """Put the requests in the queue, and None at the end."""
        with contextlib.suppress(EOFError, OSError, pickle.UnpicklingError):
            while True:
                waiting.put(pickle.load(requests))
        waiting.put(None)

    def reply(number: int, work: Callable[[], object]) -> None:
        """Do ``work``, and answer with what it returns."""
        answer: tuple[Any, ...]
        try:
            answer = (number, True, work())
        except CaptureError as exc:
            answer = (number, False, exc.key, exc.values)
        with writing, contextlib.suppress(OSError):  # pyrecslot is gone: the pipe tells it too
            pickle.dump(answer, answers)
            answers.flush()

    def stop(number: int, key: int) -> None:
        """Stop a recording, and have the loop see that it is over."""
        reply(number, lambda: recordings.stop(key))
        waiting.put(())

    threading.Thread(target=read, name="pyrecslot-requests", daemon=True).start()
    try:
        while True:
            try:
                request = waiting.get(timeout=None if recordings else idle)
            except queue.Empty:
                return
            if request is None:
                return
            if not request:  # the wait for the next one may have an end now
                continue
            number, name, *args = request
            if name == "picture":
                reply(number, functools.partial(screen.picture, *args))
            elif name == "start":
                key, *what = args
                try:
                    recordings.add(key, screen.open(*what))
                except CaptureError as exc:
                    reply(number, functools.partial(_raise, exc))
                    continue
                recordings.in_background(
                    functools.partial(reply, number, functools.partial(recordings.start, key))
                )
            elif name == "ended":
                reply(number, functools.partial(recordings.ended, *args))
            else:  # stop
                recordings.stopping.update(args)
                recordings.in_background(functools.partial(stop, number, *args))
    finally:
        recordings.close()


def _raise(exc: CaptureError) -> None:
    """Raise ``exc``."""
    raise exc


def main() -> None:
    """Answer on stdin and stdout until pyrecslot is gone."""
    from pyrecslot.recording.sck import MacScreen

    # Whatever the system prints must not get between the answers.
    answers = os.fdopen(os.dup(1), "wb")
    os.dup2(2, 1)
    serve(MacScreen(), sys.stdin.buffer, answers, IDLE_SECONDS)
    os._exit(0)  # not held up by a call that hangs


# --------------------------------------------------------------- pyrecslot's side


class Helper:
    """The process that uses ScreenCaptureKit for pyrecslot.

    Attributes:
        streams: How many recordings it makes now.
        asking: How many requests wait for its answer, for which it must stay.
    """

    def __init__(self, command: list[str] | None = None) -> None:
        """Start the process with ``command``, or the usual one."""
        self._process = subprocess.Popen(
            command or [sys.executable, "-m", "pyrecslot.recording.sckhelper"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            start_new_session=True,  # Ctrl+C is for pyrecslot, which then stops the recording
        )
        self.streams = 0
        self.asking = 0
        self._numbers = itertools.count(1)
        self._lock = threading.Lock()
        # Where the answer to each open question goes; None once there will be no more.
        self._asked: dict[int, queue.Queue[tuple[Any, ...] | None]] | None = {}
        threading.Thread(target=self._read, name="pyrecslot-answers", daemon=True).start()

    def _read(self) -> None:
        """Hand on the answers, and None to all who still wait at the end."""
        assert self._process.stdout is not None
        with contextlib.suppress(EOFError, OSError, pickle.UnpicklingError, ValueError):
            while True:
                number, *answer = pickle.load(self._process.stdout)
                with self._lock:
                    asked = (self._asked or {}).pop(number, None)
                if asked is not None:  # else it came too late
                    asked.put(tuple(answer))
        with self._lock:
            left, self._asked = self._asked or {}, None
        for asked in left.values():
            asked.put(None)

    def alive(self) -> bool:
        """Whether the process still runs."""
        return self._process.poll() is None

    def _send(self, *request: object) -> tuple[int, queue.Queue[tuple[Any, ...] | None]]:
        """Send a request.

        Returns:
            Its number, and where the answer will be.
        """
        assert self._process.stdin is not None
        answer: queue.Queue[tuple[Any, ...] | None] = queue.Queue()
        with self._lock:
            number = next(self._numbers)
            if self._asked is None:
                raise OSError("the process has ended")
            self._asked[number] = answer
            pickle.dump((number, *request), self._process.stdin)
            self._process.stdin.flush()
        return number, answer

    def ask(self, limit: float, *request: object) -> Any:
        """Ask the process something.

        Args:
            limit: The seconds to wait.
            request: The name of the request and its arguments.

        Returns:
            The answer.

        Raises:
            CaptureError: The answer is one, or "no_answer" if there is none in time.
        """
        try:
            number, waiting = self._send(*request)
        except (OSError, ValueError):
            raise CaptureError("no_answer") from None
        try:
            answer = waiting.get(timeout=limit)
        except queue.Empty:
            with self._lock:
                (self._asked or {}).pop(number, None)
            answer = None
        if answer is None:
            raise CaptureError("no_answer")
        if not answer[0]:
            raise CaptureError(answer[1], **answer[2])
        return answer[1]

    def tell(self, *request: object) -> None:
        """Send a request whose answer nobody needs."""
        with contextlib.suppress(OSError, ValueError):
            self._send(*request)

    def close(self) -> None:
        """End the process."""
        with contextlib.suppress(OSError):
            self._process.kill()
        self._process.wait()
        with contextlib.suppress(OSError):  # what was not sent any more
            if self._process.stdin is not None:
                self._process.stdin.close()


class HelperStream:
    """A recording that the helper makes, for pyrecslot."""

    _keys = itertools.count(1)

    def __init__(self, screen: "HelperScreen", source: Window | Display, path: Path, sound: bool):
        """Set up a recording of ``source`` into ``path``."""
        self._screen = screen
        self._key = next(self._keys)
        self._request = (self._key, source, path, sound)
        self._helper: Helper | None = None
        self._problem: str | None = None
        self._missed = 0

    def start(self) -> None:
        """Have a helper begin the recording."""
        self._helper = self._screen.start(*self._request)

    def ended(self) -> bool:
        """Whether the recording is over although nobody stopped it."""
        if self._helper is None:
            return True
        try:
            over = bool(self._helper.ask(ASK_LIMIT, "ended", self._key))
        except CaptureError:
            self._missed += 1
            # Giving up ends all recordings of the helper, so with others it gets more time.
            if self._helper.alive() and self._helper.streams > 1 and self._missed < MISSES:
                return False
            self._lose()
            return True
        self._missed = 0
        return over

    def problem(self) -> str | None:
        """Why it ended, if that is a failure."""
        return self._problem

    def stop(self) -> bool:
        """End the recording, and the helper if it was the last one.

        Returns:
            Whether the file is complete.
        """
        helper, self._helper = self._helper, None
        if helper is None:
            return False
        try:
            complete, self._problem = helper.ask(STOP_LIMIT, "stop", self._key)
        finally:
            self._screen.done(helper)
        return bool(complete)

    def _lose(self) -> None:
        """Give up a helper that does not answer in time."""
        if self._helper is not None:
            self._helper.close()
            self._screen.done(self._helper)
            self._helper = None
        self._problem = "the process that records ended or hangs"


class HelperScreen:
    """What can be recorded, asked of a helper where that needs ScreenCaptureKit."""

    def __init__(
        self,
        lists: Screen,
        make: Callable[[], Helper] = Helper,
        monotonic: Callable[[], float] = time.monotonic,
    ) -> None:
        """Set up the screen.

        Args:
            lists: Answers what is known without ScreenCaptureKit.
            make: Starts a helper for the rest.
            monotonic: A clock that never goes back.
        """
        self._lists = lists
        self._make = make
        self._helper: Helper | None = None
        self._lock = threading.Lock()
        # Until when each window or display that was looked at may be waiting for its recording.
        self._soon: dict[int, float] = {}
        self._monotonic = monotonic
        self.version = lists.version
        self.allowed = lists.allowed
        self.ask = lists.ask
        self.displays = lists.displays
        self.windows = lists.windows
        self.launchers = lists.launchers
        self.hidden = lists.hidden

    def request(self, limit: float, *request: object, keep: bool = False) -> tuple[Helper, Any]:
        """Ask the helper; one that does not answer is replaced.

        Args:
            limit: The seconds to wait.
            request: The name of the request and its arguments.
            keep: Whether it begins a recording, for which the helper stays until ``done``.

        Returns:
            The helper that answered, and the answer.
        """
        for left in reversed(range(TRIES)):
            with self._lock:
                helper = self._helper
                if helper is None or not helper.alive():
                    helper = self._helper = self._make()
                helper.asking += 1
            try:
                answer = helper.ask(limit, *request)
                if keep:
                    with self._lock:
                        helper.streams += 1
                return helper, answer
            except CaptureError as exc:
                if exc.key == "no_answer":
                    with self._lock:
                        if helper.streams:  # it records something else, which must go on
                            raise
                        helper.close()
                        if self._helper is helper:
                            self._helper = None
                    if left:
                        continue
                raise
            finally:
                with self._lock:
                    helper.asking -= 1
        raise AssertionError

    def start(self, key: int, source: Window | Display, path: Path, sound: bool) -> Helper:
        """Have a helper begin a recording.

        Args:
            key: What the recording is called from now on.
            source: What to record.
            path: The file to write.
            sound: Whether to record the sound.

        Returns:
            The helper, which counts the recording until ``done``.
        """
        try:
            return self.request(START_LIMIT, "start", key, source, path, sound, keep=True)[0]
        except CaptureError as exc:
            helper_left = self._helper
            if exc.key == "no_answer" and helper_left is not None:
                helper_left.tell("stop", key)  # it may still begin
            raise
        finally:
            with self._lock:
                self._soon.pop(source.handle, None)

    def done(self, helper: Helper) -> None:
        """Take a recording off ``helper``.

        It ends with the last one, unless another recording is about to begin.
        """
        with self._lock:
            helper.streams -= 1
            now = self._monotonic()
            if (
                helper.streams <= 0
                and not helper.asking
                and all(until < now for until in self._soon.values())
            ):
                helper.close()

    def picture(self, source: Window | Display) -> Picture:
        """What a recording would show now."""
        with self._lock:
            self._soon[source.handle] = self._monotonic() + IDLE_SECONDS
        picture: Picture = self.request(PICTURE_LIMIT, "picture", source)[1]
        return picture

    def open(self, source: Window | Display, path: Path, sound: bool) -> HelperStream:
        """Prepare a recording of ``source`` into ``path``."""
        return HelperStream(self, source, path, sound)


if __name__ == "__main__":
    main()
