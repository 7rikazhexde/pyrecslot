"""Recording several windows of a Mac at the same time, each into a file of its own.

They start and stop together. One that cannot start, or ends before, does not end the others.
"""

import threading
import time
from collections import deque
from collections.abc import Callable, Sequence
from dataclasses import dataclass, replace
from datetime import datetime
from enum import Enum
from pathlib import Path

from recslot.recording.captureerror import CaptureError
from recslot.recording.ffrecord import CaptureOptions
from recslot.recording.macmute import Mute
from recslot.recording.sckrecord import Muting, Screen, ScreenCaptureKitRecorder, mac_screen

MOST_WINDOWS = 4


def programs_twice(programs: Sequence[str]) -> list[str]:
    """The programs of which more than one window is recorded: macOS mixes their sound."""
    names = [program for program in programs if program]
    return [name for name in dict.fromkeys(names) if names.count(name) > 1]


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
    HIDDEN = "hidden"  # it is not on the screen, so that its picture may stand still
    ENDED = "ended"  # over before its time
    SAVED = "saved"
    NOT_SAVED = "not_saved"


@dataclass
class Part:
    """The recording of one window.

    Attributes:
        number: Its number, from 1; the only name for it that may leave the Mac.
        recorder: What records it.
        state: Where it is.
        problem: Why it was lost.
        early: Whether it ended before its time.
        file: Its file, also when it is not complete.
        hidden: Whether the window was not on the screen at the last look.
    """

    number: int
    recorder: ScreenCaptureKitRecorder
    state: PartState = PartState.WAITING
    problem: CaptureError | None = None
    early: bool = False
    file: Path | None = None
    hidden: bool = False

    @property
    def program(self) -> str:
        """The program of the window, as far as it is known."""
        window, target = self.recorder.window, self.recorder.options.window
        if window is not None:
            return window.program
        return target.program if target is not None else ""


class SeveralWindowsRecorder:
    """Several recordings that the reservation handles like one.

    Attributes:
        parts: The recordings of the windows.
        sound_problem: Always None: macOS records both or nothing.
        unchecked: Always None: the news tell it for each window.
        speaker_problem: What went wrong with the speakers, for the log.
        black_part: Always None, like ``unchecked``.
    """

    name = "screencapturekit"
    source = "window"

    def __init__(
        self,
        options: Sequence[CaptureOptions],
        folder: Path,
        *,
        screen: Callable[[], Screen] = mac_screen,
        sleep: Callable[[float], None] = time.sleep,
        mute: Callable[[], Muting] = Mute,
    ) -> None:
        """Set up the recordings.

        Args:
            options: What to record, one for each window.
            folder: Where the files are made.
            screen: Opens the screen of this Mac.
            sleep: Waits between two pictures.
            mute: Makes what silences the speakers.
        """
        self._make_screen = screen
        self._opened: Screen | None = None
        self.parts = [
            Part(
                number,
                # The speakers are one thing for all of them.
                ScreenCaptureKitRecorder(
                    replace(one, mute=False),
                    folder,
                    screen=self._screen,
                    sleep=sleep,
                    number=number,
                ),
            )
            for number, one in enumerate(options, 1)
        ]
        self.sound = options[0].sound
        self.sound_problem: str | None = None
        self.unchecked: str | None = None
        self.speaker_problem: str | None = None
        self.black_part: int | None = None
        self._speakers = mute() if options[0].mute else None
        self._news: deque[tuple[PartEvent, Part]] = deque()
        self._saving: list[threading.Thread] = []

    def _screen(self) -> Screen:
        """The screen that all share, so that one helper records them all."""
        if self._opened is None:
            self._opened = self._make_screen()
        return self._opened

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
        """``text`` without the programs in the names of the files, which may leave the Mac."""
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
        """Check that this Mac can record at all."""
        self.parts[0].recorder.prepare()

    def check(self) -> None:
        """Look at the picture of each window.

        Raises:
            CaptureError: None of them can be recorded.
        """
        handles: set[int] = set()
        for part in self._with(PartState.WAITING):
            recorder = part.recorder
            try:
                recorder.check()
                if recorder.window is not None and recorder.window.handle in handles:
                    raise CaptureError("same_window")
            except CaptureError as exc:
                self._lose(part, exc)
                continue
            if recorder.window is not None:
                handles.add(recorder.window.handle)
            if recorder.unchecked:
                self._news.append((PartEvent.UNCHECKED, part))
            if recorder.black_part is not None:
                self._news.append((PartEvent.BLACK, part))
        self._need_one()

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
                self._lose(part, CaptureError("sck_failed", error=f"{type(exc).__name__}: {exc}"))
            else:
                part.file, part.state = part.recorder.writing, PartState.RECORDING

        _at_once(begin, self._with(PartState.WAITING))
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
            hidden = part.recorder.paused()
            if hidden and not part.hidden:
                self._news.append((PartEvent.HIDDEN, part))
            part.hidden = hidden
        return not self._with(PartState.RECORDING)

    def paused(self) -> bool:
        """Always False: the news tell it for each window."""
        return False

    def _save(self, part: Part) -> None:
        """End one recording."""
        try:
            part.file = part.recorder.stop()
        except CaptureError as exc:
            self._lose(part, exc, PartEvent.NOT_SAVED)
        except Exception as exc:  # the others must be saved all the same
            error = CaptureError("sck_failed", error=f"{type(exc).__name__}: {exc}")
            self._lose(part, error, PartEvent.NOT_SAVED)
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
        """Nothing to do: macOS keeps nothing open."""


def _at_once(work: Callable[[Part], None], parts: Sequence[Part]) -> None:
    """Do ``work`` for all ``parts`` at the same time, and wait for the last one."""
    threads = [threading.Thread(target=work, args=(part,), daemon=True) for part in parts]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
