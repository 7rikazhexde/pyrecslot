"""Recording a window or a display of a Mac with ScreenCaptureKit.

macOS writes the picture and the sound into an MP4 itself, so there are no parts to put
together. The file can be played only once macOS has finished it. The calls to macOS are in
``sck``; this module needs no Mac, so that it can be tested everywhere.
"""

import contextlib
import time
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Protocol

from pyrecslot.cropping.crop import CropRect
from pyrecslot.recording import blackpart
from pyrecslot.recording.captureerror import CaptureError
from pyrecslot.recording.ffrecord import (
    BLACK_EDGE,
    BLACK_SECONDS,
    PART_LOOKS,
    PART_PAUSE,
    CaptureOptions,
    program_in_name,
)
from pyrecslot.recording.macmute import Mute
from pyrecslot.recording.screens import Display, Window
from pyrecslot.recording.windowchoice import find
from pyrecslot.reservation.mover import claimed_destination

FPS = 60
OLDEST_MACOS = 15  # the first with SCRecordingOutput
# The brightest value of a black picture, of 255.
BLACK_LEVEL = 2
LOOK_AGAIN = 0.5
ASK_AGAIN = 3.0  # seconds


@dataclass(frozen=True)
class Picture:
    """A picture of what would be recorded.

    Attributes:
        width: The width in dots.
        height: The height in dots.
        row_bytes: The bytes of one row.
        data: Four bytes for each dot: blue, green, red and one that is not looked at.
    """

    width: int
    height: int
    row_bytes: int
    data: bytes

    def is_black(self, region: CropRect | None = None) -> bool:
        """Whether ``region``, or all of it, is black.

        The very edge is not looked at.
        """
        left, top, right, bottom = self._area(region)
        view = memoryview(self.data)
        for y in range(top + BLACK_EDGE, bottom - BLACK_EDGE):
            begin = y * self.row_bytes + (left + BLACK_EDGE) * 4
            row = view[begin : y * self.row_bytes + (right - BLACK_EDGE) * 4]
            if any(max(row[color::4], default=0) > BLACK_LEVEL for color in range(3)):
                return False
        return True

    def black_cells(self, region: CropRect | None = None) -> blackpart.Cells:
        """The black cells of ``region``, or of all of it."""
        left, top, right, bottom = self._area(region)
        return blackpart.black_cells(
            self.data, self.row_bytes, left, top, right - left, bottom - top
        )

    def _area(self, region: CropRect | None) -> tuple[int, int, int, int]:
        """Left, top, right and bottom of ``region`` if it fits in, else of the whole picture."""
        if region is not None:
            right, bottom = region.x + region.width, region.y + region.height
            inside = right <= self.width and bottom <= self.height
            if inside and min(region.width, region.height) > 4 * BLACK_EDGE:
                return region.x, region.y, right, bottom
        return 0, 0, self.width, self.height


class Stream(Protocol):
    """A recording that macOS makes."""

    def start(self) -> None:
        """Begin to record."""
        ...

    def ended(self) -> bool:
        """Whether macOS ended it."""
        ...  # by macOS

    def problem(self) -> str | None:
        """Why macOS ended it, if that is a failure."""
        ...  # why, if that is a failure

    def stop(self) -> bool:
        """End the recording; whether the file is complete."""
        ...  # whether the file is complete


class Muting(Protocol):
    """The speakers: silent from ``start`` to ``stop``."""

    def start(self) -> bool:
        """Silence them; whether that worked."""
        ...

    def stop(self) -> bool:
        """Put the sound back; whether that worked."""
        ...


class Screen(Protocol):
    """What can be recorded on a Mac."""

    def version(self) -> int:
        """The main version of macOS."""
        ...

    def allowed(self) -> bool:
        """Whether pyrecslot has the permission to record the screen."""
        ...

    def ask(self) -> None:
        """Make macOS ask the user for the permission."""
        ...

    def displays(self) -> list[Display]:
        """The displays."""
        ...

    def windows(self) -> list[Window]:
        """The windows of all programs."""
        ...

    def launchers(self) -> frozenset[int]:
        """The programs that started pyrecslot."""
        ...  # the programs that started pyrecslot

    def hidden(self, handle: int) -> bool:
        """Whether a window is open but not on the screen."""
        ...

    def picture(self, source: Window | Display) -> Picture:
        """What a recording would show now."""
        ...

    def open(self, source: Window | Display, path: Path, sound: bool) -> Stream:
        """Prepare a recording of ``source`` into ``path``."""
        ...


def ask_again(
    request: Callable[[], None],
    answered: Callable[[float], bool],
    timeout: float,
    every: float = ASK_AGAIN,
) -> bool:
    """Ask macOS, and again when no answer comes.

    Seen on macOS 27: with several programs of Python using ScreenCaptureKit, some of its answers
    never arrive. It answers within a tenth of a second otherwise.

    Args:
        request: Asks the question.
        answered: Waits for some seconds and tells whether the answer is there.
        timeout: The seconds to wait in all.
        every: The seconds after which to ask again.

    Returns:
        Whether an answer came.
    """
    for _ in range(max(1, round(timeout / every))):
        request()
        if answered(every):
            return True
    return False


def check_allowed(screen: Screen) -> None:
    """Check that pyrecslot may look at the screen and record it.

    Raises:
        CaptureError: It may not, or macOS is too old.
    """
    if screen.version() < OLDEST_MACOS:
        raise CaptureError("old_macos", version=OLDEST_MACOS)
    if not screen.allowed():
        screen.ask()
        raise CaptureError("no_permission")


def mac_screen() -> Screen:
    """The screen of this Mac, with a helper for ScreenCaptureKit."""
    from pyrecslot.recording.sck import MacScreen
    from pyrecslot.recording.sckhelper import HelperScreen

    return HelperScreen(MacScreen())


class ScreenCaptureKitRecorder:
    """One recording. ``prepare`` first, then ``check``, ``start`` and ``stop``.

    Attributes:
        options: What is recorded.
        folder: Where the file is made.
        path: The finished recording.
        sound_problem: Always None: macOS records both or nothing.
        unchecked: Why nobody looked at the picture, or None.
        chosen: The program and size, without the title, which may be private.
        number: Which one of several it is; the name of the file gets it. 0 for the only one.
        window: The window, once it was looked for.
        speaker_problem: What went wrong with the speakers, for the log.
        black_part: The percent of the picture, once a part of it is black.
    """

    name = "screencapturekit"

    def __init__(
        self,
        options: CaptureOptions,
        folder: Path,
        *,
        screen: Callable[[], Screen] = mac_screen,
        sleep: Callable[[float], None] = time.sleep,
        mute: Callable[[], Muting] = Mute,
        number: int = 0,
    ) -> None:
        """Set up a recording.

        Args:
            options: What to record.
            folder: Where the file is made.
            screen: Opens the screen of this Mac.
            sleep: Waits between two pictures.
            mute: Makes what silences the speakers.
            number: Which one of several windows it records at the same time; 0 for the only one.
        """
        self.options = options
        self.folder = folder
        self.path: Path | None = None  # the finished recording
        self.sound_problem: str | None = None  # macOS records both or nothing
        self.unchecked: str | None = None  # why nobody looked at the picture
        self.chosen = ""
        self.number = number
        self.window: Window | None = None
        # What went wrong with the speakers, for the log.
        self.speaker_problem: str | None = None
        self.black_part: int | None = None  # percent of the picture, once a part of it is black
        self._speakers = mute() if options.mute else None
        self._make_screen = screen
        self._sleep = sleep
        self._opened: Screen | None = None
        self._stream: Stream | None = None
        self._file: Path | None = None
        self._handle = 0

    @property
    def source(self) -> str:
        """What is recorded: "window" or "display"."""
        return "display" if self.options.window is None else "window"

    @property
    def sound(self) -> bool:
        """Whether the sound is recorded."""
        return self.options.sound

    @property
    def _screen(self) -> Screen:
        """The screen of this Mac, opened when it is needed first."""
        if self._opened is None:
            self._opened = self._make_screen()
        return self._opened

    # ---------------------------------------------------------------- before

    def prepare(self) -> None:
        """Check that this Mac can record at all.

        Raises:
            CaptureError: It cannot.
        """
        check_allowed(self._screen)
        try:
            self.folder.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            raise CaptureError("no_folder", folder=self.folder) from exc

    def check(self) -> None:
        """Look at the picture without saving it.

        Another program that has used ScreenCaptureKit and is still open, even an idle one, can
        keep macOS from answering. A recording works all the same, so it is not given up.

        Raises:
            CaptureError: It cannot be recorded.
        """
        self.unchecked = None
        source = self._source()
        hidden = isinstance(source, Window) and source.minimized
        try:
            for attempt in range(round(BLACK_SECONDS / LOOK_AGAIN)):
                if attempt:
                    self._sleep(LOOK_AGAIN)
                picture = self._screen.picture(source)
                if not picture.is_black(self.options.region):
                    self._look_for_black_part(source, picture)
                    return
        except CaptureError as exc:
            if exc.key == "no_answer":
                self.unchecked = exc.reason_en()
                return
            if hidden:
                raise CaptureError("window_hidden") from None
            raise
        raise CaptureError("window_hidden" if hidden else "black")

    def _look_for_black_part(self, source: Window | Display, picture: Picture) -> None:
        """Set ``black_part`` if the same part is black in several pictures.

        Only before the recording: asking the helper for pictures meanwhile could disturb it.

        Args:
            source: What will be recorded.
            picture: The first of the pictures.
        """
        black = picture.black_cells(self.options.region)
        share = blackpart.black_share(black)
        for _ in range(PART_LOOKS - 1):
            if share is None:
                return
            self._sleep(PART_PAUSE)
            try:
                picture = self._screen.picture(source)
            except CaptureError:
                return  # there was a picture before, so it can be recorded
            black = blackpart.in_both(black, picture.black_cells(self.options.region))
            share = blackpart.black_share(black)
        self.black_part = share

    def _source(self) -> Window | Display:
        """Find the window or the display as it is now.

        Raises:
            CaptureError: It is not there.
        """
        target = self.options.window
        if target is not None:
            window = find(target, self._screen.windows(), self._screen.launchers)
            self.window = window
            # Without the title, which may be private.
            self.chosen = f"{window.program}, {window.width} x {window.height} points"
            return window
        number = self.options.display
        for display in self._screen.displays():
            if display.number == number or (not number and display.primary):
                size = f"{display.width} x {display.height} points"
                self.chosen = f"display {display.number}, {size}"
                return display
        raise CaptureError("display_missing", number=number or 1)

    # ------------------------------------------------------------- recording

    def start(self, now: datetime) -> None:
        """Begin to record; returns once macOS records.

        Args:
            now: The time that the name of the file gets.

        Raises:
            CaptureError: macOS does not record.
        """
        source = self._source()
        self._handle = source.handle if isinstance(source, Window) else 0
        with claimed_destination(self.folder, f"{self._stem(now)}.mp4") as path:
            stream = self._screen.open(source, path, self.options.sound)
            try:
                stream.start()
            except BaseException:
                with contextlib.suppress(CaptureError):
                    stream.stop()
                with contextlib.suppress(OSError):
                    path.unlink(missing_ok=True)
                raise
        self._stream, self._file = stream, path
        if self._speakers is not None and not self._speakers.start():
            self.speaker_problem = "the speakers could not be muted; recording anyway"

    def _stem(self, now: datetime) -> str:
        """The name of the file, which tells several recordings of the same time apart."""
        stem = f"pyrecslot {now:%Y-%m-%d %H.%M.%S}"
        if not self.number:
            return stem
        program = program_in_name(self.window.program) if self.window is not None else ""
        return f"{stem} {self.number} {program}".rstrip()

    def ended(self) -> bool:
        """Whether the recording is over although nobody stopped it (the window was closed)."""
        return self._stream is None or self._stream.ended()

    def paused(self) -> bool:
        """Whether the window is not on the screen, so that its picture may stand still."""
        return bool(self._handle) and self._screen.hidden(self._handle)

    def empty(self) -> bool:
        """Whether the file has no data yet.

        macOS makes the file at once and says that it records, also when it never gets a first
        picture. It reports that error only at the stop.
        """
        path = self.writing
        try:
            return path is not None and path.stat().st_size == 0
        except OSError:
            return False  # not known

    @property
    def writing(self) -> Path | None:
        """The file that grows while recording, or None."""
        return self._file if self.path is None else None

    def stop(self) -> Path:
        """End the recording.

        Returns:
            The file.

        Raises:
            CaptureError: The file is not complete.
        """
        stream, path = self._stream, self._file
        assert stream is not None and path is not None
        try:
            complete = stream.stop()
        finally:
            if self._speakers is not None and not self._speakers.stop():
                self.speaker_problem = "the sound of the Mac may still be muted"
        problem = stream.problem()
        if problem is not None:
            key = "sck_empty" if self.empty() else "sck_ended"
            raise CaptureError(key, error=problem, file=path)
        if not complete or not path.is_file() or not path.stat().st_size:
            raise CaptureError("not_finished", file=path)
        self.path = path
        return path

    def release(self) -> None:
        """Nothing to do: macOS keeps nothing open."""
