"""Tests for the recording of several windows at the same time, with a screen that is made up."""

from pathlib import Path

import pytest

from pyrecslot.recording.captureerror import CaptureError
from pyrecslot.recording.ffrecord import CaptureOptions
from pyrecslot.recording.sckseveral import ScreenCaptureKitWindows
from pyrecslot.recording.screens import Display, Window, WindowTarget
from pyrecslot.recording.severalwindows import PartEvent, PartState, SeveralWindowsRecorder
from tests.conftest import T0
from tests.recording.test_sckrecord import FakeScreen, FakeStream

SAFARI = Window(1, "one", "Safari", 10, 1280, 720)
CHROME = Window(2, "two", "Google Chrome", 20, 1280, 720)
STEM = "pyrecslot 2026-12-11 20.59.00"


class Screen(FakeScreen):
    """A screen that keeps every recording."""

    def __init__(self) -> None:
        """Set up two windows."""
        super().__init__()
        self.open_windows = [SAFARI, CHROME]
        self.streams: dict[int, FakeStream] = {}
        self.refused: set[int] = set()

    def open(self, source: Window | Display, path: Path, sound: bool) -> FakeStream:
        """Keep the recording by its window."""
        stream = super().open(source, path, sound)
        stream.refuse = "window_missing" if source.handle in self.refused else None
        self.streams[source.handle] = stream
        return stream


def make(folder: Path, *windows: Window) -> tuple[SeveralWindowsRecorder, Screen]:
    """A recorder of ``windows`` and the screen it uses."""
    screen = Screen()
    options = [CaptureOptions(window=WindowTarget(w.title, w.program, w.handle)) for w in windows]
    recorder = ScreenCaptureKitWindows(
        options, folder, screen=lambda: screen, sleep=lambda seconds: None
    )
    return recorder, screen


def events(recorder: SeveralWindowsRecorder) -> list[tuple[PartEvent, int]]:
    """What happened to which window since the last look."""
    return [(event, part.number) for event, part in recorder.news()]


def test_two_windows(tmp_path: Path) -> None:
    """Checks: two windows from the check to the end.
    Expected: a file each, with its number and program; all as planned, and saved as news.
    """
    recorder, _ = make(tmp_path, SAFARI, CHROME)
    recorder.prepare()
    recorder.check()
    recorder.start(T0)
    assert recorder.left == 2 and not recorder.ended() and len(recorder.growing) == 2
    assert recorder.stop().name == f"{STEM} 1 Safari.mp4"
    assert [path.name for path in recorder.saved] == [
        f"{STEM} 1 Safari.mp4",
        f"{STEM} 2 Google Chrome.mp4",
    ]
    assert recorder.as_planned
    assert sorted(events(recorder), key=lambda one: one[1]) == [
        (PartEvent.SAVED, 1),
        (PartEvent.SAVED, 2),
    ]


def test_one_that_cannot_start(tmp_path: Path) -> None:
    """Checks: macOS refuses the first window at the start.
    Expected: the other one is recorded; it is not as planned, and no empty file is left.
    """
    recorder, screen = make(tmp_path, SAFARI, CHROME)
    screen.refused.add(1)
    recorder.check()
    recorder.start(T0)
    assert events(recorder) == [(PartEvent.LOST, 1)] and recorder.left == 1
    recorder.stop()
    assert not recorder.as_planned
    assert [path.name for path in tmp_path.iterdir()] == [f"{STEM} 2 Google Chrome.mp4"]


def test_none_can_start(tmp_path: Path) -> None:
    """Checks: macOS refuses all windows.
    Expected: an error, as with a single window.
    """
    recorder, screen = make(tmp_path, SAFARI, CHROME)
    screen.refused |= {1, 2}
    recorder.check()
    with pytest.raises(CaptureError):
        recorder.start(T0)


def test_a_window_that_is_closed_before_and_the_same_twice(tmp_path: Path) -> None:
    """Checks: a window that is gone at the check, and the same window twice.
    Expected: each is lost with its reason, and the rest can be recorded.
    """
    recorder, screen = make(tmp_path, SAFARI, CHROME, CHROME)
    screen.open_windows.remove(SAFARI)
    recorder.check()
    assert events(recorder) == [(PartEvent.LOST, 1), (PartEvent.LOST, 3)]
    assert recorder.parts[2].problem is not None
    assert recorder.parts[2].problem.key == "same_window"
    assert recorder.left == 1


def test_a_window_that_is_closed_while_recording(tmp_path: Path) -> None:
    """Checks: the first window is closed, then the second.
    Expected: the first is saved while the other goes on; over only with the last one.
    """
    recorder, screen = make(tmp_path, SAFARI, CHROME)
    recorder.check()
    recorder.start(T0)
    screen.streams[1].over = True
    assert not recorder.ended() and recorder.left == 1
    recorder.stop()
    assert recorder.parts[0].early and not recorder.parts[1].early
    assert len(recorder.saved) == 2 and not recorder.as_planned
    assert screen.streams[1].stops == screen.streams[2].stops == 1


def test_one_that_is_not_saved(tmp_path: Path) -> None:
    """Checks: the end of the first recording fails, once as macOS tells, once unforeseen.
    Expected: the other one is saved both times; the first is not among the files.
    """

    def broken() -> bool:
        """Fail in a way nobody has foreseen."""
        raise RuntimeError("unforeseen")

    for number in range(2):
        folder = tmp_path / str(number)
        folder.mkdir()
        recorder, screen = make(folder, SAFARI, CHROME)
        recorder.check()
        recorder.start(T0)
        if number:
            screen.streams[1].stop = broken  # type: ignore[method-assign]
        else:
            screen.streams[1].complete = False
        assert recorder.stop().name.endswith(" 2 Google Chrome.mp4")
        assert recorder.parts[0].state is PartState.LOST and len(recorder.incomplete) == 1
        assert (PartEvent.NOT_SAVED, 1) in events(recorder)


def test_a_window_out_of_sight(tmp_path: Path) -> None:
    """Checks: a window is minimized while recording, looked at twice.
    Expected: told once, and again after it was back.
    """
    recorder, screen = make(tmp_path, SAFARI, CHROME)
    recorder.check()
    recorder.start(T0)
    for hidden, told in ((True, 1), (True, 0), (False, 0), (True, 1)):
        screen.offscreen = {2} if hidden else set()
        recorder.ended()
        assert len(events(recorder)) == told


def test_one_whose_file_stays_empty(tmp_path: Path) -> None:
    """Checks: macOS writes nothing for the second window, and reports it only at the stop.
    Expected: the news name only that window; the other one is saved, and the error says that the
        file is empty.
    """
    recorder, screen = make(tmp_path, SAFARI, CHROME)
    recorder.check()
    recorder.start(T0)
    screen.streams[2].path.write_bytes(b"")
    assert not recorder.empty() and events(recorder) == [(PartEvent.EMPTY, 2)]
    screen.streams[2].trouble = "first sample"
    recorder.stop()
    assert sorted(events(recorder), key=lambda one: one[1]) == [
        (PartEvent.SAVED, 1),
        (PartEvent.NOT_SAVED, 2),
    ]
    problem = recorder.parts[1].problem
    assert problem is not None and problem.key == "sck_empty"
    assert not recorder.as_planned


def test_what_leaves_the_mac(tmp_path: Path) -> None:
    """Checks: the name of a file for a notification.
    Expected: the number, without the program.
    """
    recorder, _ = make(tmp_path, SAFARI, CHROME)
    recorder.check()
    recorder.start(T0)
    recorder.stop()
    shown = recorder.public_name(f"saved {recorder.saved[1].name}")
    assert shown == f"saved {STEM} 2.mp4"
