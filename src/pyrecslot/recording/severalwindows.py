"""Recording several windows at the same time, each into a file of its own.

They start and stop together. One that cannot start, or ends before, does not end the others.
"""

import threading
from collections import deque
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Protocol

from pyrecslot import config
from pyrecslot.recording.captureerror import CaptureError
from pyrecslot.recording.ffrecord import CaptureOptions
from pyrecslot.recording.sckrecord import Muting
from pyrecslot.recording.screens import Window, WindowTarget

MOST_WINDOWS = 4


def sound_source(window: Window | WindowTarget) -> str:
    """What gives the sound of a window: windows with the same one cannot be told apart.

    macOS gives the sound of a program. On Windows and X11 it is that of a process and those it
    started, so two windows of a program are apart if each has a process of its own. On Wayland
    the user names the program.

    Returns:
        A name for it, or "" if it is not known.
    """
    if config.on_mac():
        return window.program
    if window.pid:
        return str(window.pid)
    return window.program if config.on_linux() else ""


def mixed_programs(windows: Sequence[Window | WindowTarget]) -> dict[str, int]:
    """The programs of windows whose sound is mixed, with the number of these windows."""
    sources = [sound_source(window) for window in windows]
    found: dict[str, int] = {}
    for source in dict.fromkeys(sources):
        same = [w for w, one in zip(windows, sources, strict=True) if one == source]
        if source and len(same) > 1:
            found[same[0].program] = max(len(same), found.get(same[0].program, 0))
    return found


class WindowRecorder(Protocol):
    """What records one window; see ``FfmpegRecorder`` and ``ScreenCaptureKitRecorder``."""

    name: str
    options: CaptureOptions
    chosen: str
    window: Window | None
    sound_problem: str | None
    unchecked: str | None
    black_part: int | None

    @property
    def writing(self) -> Path | None:
        """The file that grows while recording, or None."""
        ...

    def prepare(self) -> None:
        """Check that this computer can record at all."""
        ...

    def check(self) -> None:
        """Look at the picture without saving it."""
        ...

    def start(self, now: datetime) -> None:
        """Begin to record."""
        ...

    def ended(self) -> bool:
        """Whether the recording is over although nobody stopped it."""
        ...

    def paused(self) -> bool:
        """Whether the picture may stand still, as the window is not shown."""
        ...

    def empty(self) -> bool:
        """Whether the file has no data yet."""
        ...

    def stop(self) -> Path:
        """End the recording and save it."""
        ...

    def release(self) -> None:
        """Give back what was held for the recording."""
        ...


class PartState(Enum):
    """Where the recording of one window is."""

    WAITING = "waiting"
    RECORDING = "recording"
    SAVING = "saving"
    SAVED = "saved"
    LOST = "lost"


class PartEvent(Enum):
    """What happened to the recording of one window."""

    LOST = "lost"  # it cannot be recorded
    UNCHECKED = "unchecked"  # nobody could look at the picture
    BLACK = "black"  # a part of the picture is black
    EMPTY = "empty"  # nothing was written soon after the start
    HIDDEN = "hidden"  # it is not on the screen, so that its picture may stand still
    SILENT = "silent"  # recorded without its sound
    ENDED = "ended"  # over before its time
    SAVED = "saved"
    NOT_SAVED = "not_saved"


@dataclass
class Part:
    """The recording of one window.

    Attributes:
        number: Its number, from 1; the only name for it that may leave the computer.
        recorder: What records it.
        state: Where it is.
        problem: Why it was lost.
        early: Whether it ended before its time.
        file: Its file, also when it is not complete.
        hidden: Whether the window was not on the screen at the last look.
        told: What was told already and is told only once.
    """

    number: int
    recorder: WindowRecorder
    state: PartState = PartState.WAITING
    problem: CaptureError | None = None
    early: bool = False
    file: Path | None = None
    hidden: bool = False
    told: set[PartEvent] = field(default_factory=set)

    @property
    def window(self) -> Window | WindowTarget:
        """The window as it was found, or else as it was chosen."""
        return self.recorder.window or self.recorder.options.window or WindowTarget("")

    @property
    def program(self) -> str:
        """The program of the window, as far as it is known."""
        return self.window.program


class SeveralWindowsRecorder:
    """Several recordings that the reservation handles like one.

    Attributes:
        parts: The recordings of the windows.
        sound_problem: Always None: the news tell it for each window.
        unchecked: Always None, like ``sound_problem``.
        speaker_problem: What went wrong with the speakers, for the log.
        black_part: Always None, like ``sound_problem``.
    """

    source = "window"
    _failure = "ffmpeg_failed"  # the key of an error that nobody has foreseen

    def __init__(
        self,
        recorders: Sequence[WindowRecorder],
        speakers: Muting | None = None,
        *,
        look_together: bool = False,
    ) -> None:
        """Set up the recordings.

        Args:
            recorders: What records the windows, one for each.
            speakers: Silences the speakers meanwhile; None to leave them alone.
            look_together: Whether the pictures of all windows can be looked at at once.
        """
        self.parts = [Part(number, one) for number, one in enumerate(recorders, 1)]
        self.name = recorders[0].name
        self.sound = recorders[0].options.sound
        self._look_together = look_together
        self.sound_problem: str | None = None
        self.unchecked: str | None = None
        self.speaker_problem: str | None = None
        self.black_part: int | None = None
        self._speakers = speakers
        self._news: deque[tuple[PartEvent, Part]] = deque()
        self._saving: list[threading.Thread] = []
        self._over = threading.Event()

    def _with(self, *states: PartState) -> list[Part]:
        """The recordings in one of ``states``."""
        return [part for part in self.parts if part.state in states]

    @property
    def chosen(self) -> str:
        """The programs and sizes, for the log."""
        there = [p for p in self.parts if p.state is not PartState.LOST and p.recorder.chosen]
        return "; ".join(f"{part.number}: {part.recorder.chosen}" for part in there)

    @property
    def left(self) -> int:
        """How many windows are to be recorded, or are recorded now."""
        return len(self._with(PartState.WAITING, PartState.RECORDING))

    @property
    def writing(self) -> Path | None:
        """One of the files that grow now, or None."""
        return next(iter(self.growing), None)

    @property
    def growing(self) -> list[Path]:
        """The files that grow now."""
        return [part.file for part in self._with(PartState.RECORDING) if part.file is not None]

    @property
    def saved(self) -> list[Path]:
        """The finished files."""
        return [part.file for part in self._with(PartState.SAVED) if part.file is not None]

    @property
    def incomplete(self) -> list[Path]:
        """The files that were not finished."""
        return [part.file for part in self._with(PartState.LOST) if part.file is not None]

    @property
    def as_planned(self) -> bool:
        """Whether every window was recorded until the stop."""
        return all(part.state is PartState.SAVED and not part.early for part in self.parts)

    def public_name(self, text: str) -> str:
        """``text`` without the programs in the names of the files, which may leave the computer."""
        for part in self.parts:
            if part.file is not None and part.program:
                stem = part.file.stem
                begin, found, _ = stem.partition(f" {part.number} ")
                text = text.replace(stem, (begin + found).rstrip())
        return text

    def news(self) -> list[tuple[PartEvent, Part]]:
        """What happened since the last call."""
        found = []
        while self._news:
            found.append(self._news.popleft())
        return found

    def _lose(self, part: Part, problem: CaptureError, event: PartEvent = PartEvent.LOST) -> None:
        """Go on without a window."""
        part.state, part.problem = PartState.LOST, problem
        self._news.append((event, part))

    def _need_one(self) -> None:
        """Check that a window is left to record.

        Raises:
            CaptureError: There is none; it tells why the first one was lost.
        """
        if not self._with(PartState.WAITING, PartState.RECORDING):
            raise self.parts[0].problem or CaptureError("window_missing")

    # ---------------------------------------------------------------- before

    def prepare(self) -> None:
        """Check that this computer can record at all."""
        self.parts[0].recorder.prepare()

    def check(self) -> None:
        """Look at the picture of each window.

        Raises:
            CaptureError: None of them can be recorded.
        """
        problems: dict[int, CaptureError] = {}

        def look(part: Part) -> None:
            """Look at one picture."""
            try:
                part.recorder.check()
            except CaptureError as exc:
                problems[part.number] = exc
            except Exception as exc:  # the others can still be recorded
                problems[part.number] = self._unforeseen(exc)

        waiting = self._with(PartState.WAITING)
        if self._look_together:
            _at_once(look, waiting)
        else:
            for part in waiting:
                look(part)
        handles: set[int] = set()
        for part in waiting:
            window, problem = part.recorder.window, problems.get(part.number)
            if problem is None and window is not None and window.handle in handles:
                problem = CaptureError("same_window")
            if problem is not None:
                self._lose(part, problem)
                continue
            if window is not None:
                handles.add(window.handle)
            if part.recorder.unchecked:
                self._news.append((PartEvent.UNCHECKED, part))
            self._tell_flaws(part)
        self._need_one()

    def _tell_flaws(self, part: Part) -> None:
        """Tell once that a part of the picture is black, or that there is no sound."""
        flaws = {
            PartEvent.BLACK: part.recorder.black_part is not None,
            PartEvent.SILENT: part.recorder.sound_problem is not None,
        }
        for event, there in flaws.items():
            if there and event not in part.told:
                part.told.add(event)
                self._news.append((event, part))

    def _unforeseen(self, exc: Exception) -> CaptureError:
        """The error for a problem that nobody has foreseen."""
        return CaptureError(self._failure, error=f"{type(exc).__name__}: {exc}")

    # ------------------------------------------------------------- recording

    def start(self, now: datetime) -> None:
        """Begin all recordings at once; returns when each one records or cannot.

        Raises:
            CaptureError: None of them can start.
        """

        def begin(part: Part) -> None:
            """Begin one recording."""
            try:
                part.recorder.start(now)
            except CaptureError as exc:
                self._lose(part, exc)
            except Exception as exc:  # the others must go on
                self._lose(part, self._unforeseen(exc))
            else:
                part.file, part.state = part.recorder.writing, PartState.RECORDING
                self._tell_flaws(part)

        # Linux ends ffmpeg together with the thread that started it, so these threads stay.
        _at_once(begin, self._with(PartState.WAITING), stay_until=self._over)
        self._need_one()
        if self._speakers is not None and not self._speakers.start():
            self.speaker_problem = "the speakers could not be muted; recording anyway"

    def ended(self) -> bool:
        """Whether all recordings are over although nobody stopped them.

        One that is over is saved in the background, while the others go on.
        """
        for part in self._with(PartState.RECORDING):
            if part.recorder.ended():
                part.early, part.state = True, PartState.SAVING
                self._news.append((PartEvent.ENDED, part))
                thread = threading.Thread(target=self._save, args=(part,), daemon=True)
                self._saving.append(thread)
                thread.start()
                continue
            self._tell_flaws(part)
            hidden = part.recorder.paused()
            if hidden and not part.hidden:
                self._news.append((PartEvent.HIDDEN, part))
            part.hidden = hidden
        return not self._with(PartState.RECORDING)

    def paused(self) -> bool:
        """Always False: the news tell it for each window."""
        return False

    def empty(self) -> bool:
        """Always False: the news tell which windows have a file without data."""
        for part in self._with(PartState.RECORDING):
            if part.recorder.empty():
                self._news.append((PartEvent.EMPTY, part))
        return False

    def _save(self, part: Part) -> None:
        """End one recording."""
        try:
            part.file = part.recorder.stop()
        except CaptureError as exc:
            self._lose(part, exc, PartEvent.NOT_SAVED)
        except Exception as exc:  # the others must be saved all the same
            self._lose(part, self._unforeseen(exc), PartEvent.NOT_SAVED)
        else:
            part.state = PartState.SAVED
            self._news.append((PartEvent.SAVED, part))

    def stop(self) -> Path:
        """End all recordings.

        Returns:
            The first of the files; ``saved`` has all of them.

        Raises:
            CaptureError: None of them is complete.
        """
        left = self._with(PartState.RECORDING)
        for part in left:
            part.state = PartState.SAVING
        try:
            _at_once(self._save, left)
            for thread in self._saving:
                thread.join()
        finally:
            if self._speakers is not None and not self._speakers.stop():
                self.speaker_problem = "the sound of the Mac may still be muted"
        if not self.saved:
            raise next(p.problem for p in self.parts if p.problem is not None)
        return self.saved[0]

    def release(self) -> None:
        """Give back what was held for the recordings."""
        for part in self.parts:
            part.recorder.release()
        self._over.set()


def _at_once(
    work: Callable[[Part], None],
    parts: Sequence[Part],
    stay_until: threading.Event | None = None,
) -> None:
    """Do ``work`` for all ``parts`` at the same time, and wait for the last one.

    Args:
        work: What to do; it raises nothing.
        parts: The recordings.
        stay_until: Keeps the threads until it is set, although the work is done.
    """
    done = [threading.Event() for _ in parts]

    def run(part: Part, finished: threading.Event) -> None:
        """Work for one of them."""
        try:
            work(part)
        finally:
            finished.set()
        if stay_until is not None:
            stay_until.wait()

    for part, finished in zip(parts, done, strict=True):
        threading.Thread(target=run, args=(part, finished), daemon=True).start()
    for finished in done:
        finished.wait()
