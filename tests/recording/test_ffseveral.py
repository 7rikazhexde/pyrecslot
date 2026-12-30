"""Tests for recording several windows at the same time with ffmpeg.

A small Python program stands in for ffmpeg: it tells of pictures, and makes the files at the end.
"""

import subprocess
import sys
from pathlib import Path

import pytest

from pyrecslot.recording import ffrecord
from pyrecslot.recording.captureerror import CaptureError
from pyrecslot.recording.ffrecord import CaptureOptions, FfmpegRecorder, program_in_name
from pyrecslot.recording.ffseveral import FfmpegWindows
from pyrecslot.recording.loopback import LoopbackError
from pyrecslot.recording.screens import Window, WindowTarget
from pyrecslot.recording.severalwindows import PartEvent
from tests.conftest import T0

PLAYER = Window(10, "demo - Player", "player.exe", 100, 1280, 720)
NOTES = Window(20, "notes", "notes.exe", 200, 900, 600)
STEM = "pyrecslot 2026-12-11 20.59.00"
# Tells of one picture, and ends with a "q", as ffmpeg does.
FFMPEG = """
import sys
print("n: 0 pts: 0 pts_time:0", file=sys.stderr, flush=True)
sys.stdin.read(1)
"""


class NoSound:
    """A capture of the sound that hears nothing, or cannot begin."""

    def __init__(self, works: bool) -> None:
        """Set it up."""
        self._works = works

    def start(self) -> None:
        """Begin, or fail."""
        if not self._works:
            raise LoopbackError("no device")

    def stop(self) -> None:
        """End it."""


class Desk:
    """The windows of a PC, and what records them."""

    def __init__(self) -> None:
        """Set up two windows."""
        self.open = [PLAYER, NOTES]
        self.minimized: set[int] = set()
        self.silent: set[int] = set()  # processes without sound
        self.checked = 0

    def make(self, options: CaptureOptions, folder: Path, number: int = 0) -> FfmpegRecorder:
        """What records one window."""
        return FfmpegRecorder(
            options,
            folder,
            windows=lambda: list(self.open),
            displays=list,
            sound=lambda pid, on_sound, exclude: NoSound(pid not in self.silent),
            exists=lambda handle: any(w.handle == handle for w in self.open),
            minimized=lambda handle: handle in self.minimized,
            started_by=lambda: frozenset(),
            number=number,
        )

    def record(self, folder: Path, *windows: Window) -> FfmpegWindows:
        """What records ``windows``."""
        options = [
            CaptureOptions(WindowTarget(w.title, w.program, w.handle, pid=w.pid)) for w in windows
        ]
        return FfmpegWindows(options, folder, make=self.make)


@pytest.fixture
def desk(monkeypatch: pytest.MonkeyPatch) -> Desk:
    """A PC with two windows and an ffmpeg that is made up."""
    made = Desk()
    real = subprocess.Popen

    def popen(command: list[str], **kwargs: object) -> object:
        """Start the small program in place of ffmpeg."""
        return real([sys.executable, "-c", FFMPEG], **kwargs)  # type: ignore[call-overload]

    def run(command: list[str], timeout: float | None) -> "subprocess.CompletedProcess[str]":
        """Make the file that ffmpeg would join."""
        Path(command[-1]).write_bytes(b"mp4")
        return subprocess.CompletedProcess(command, 0, "", "")

    def check_tools(ffmpeg: str | None) -> str:
        """Count how often ffmpeg is looked for."""
        made.checked += 1
        return "ffmpeg"

    monkeypatch.setattr(ffrecord.subprocess, "Popen", popen)
    monkeypatch.setattr(ffrecord, "_run", run)
    monkeypatch.setattr(ffrecord, "check_tools", check_tools)
    monkeypatch.setattr(FfmpegRecorder, "check", lambda self: self._source() and None)
    monkeypatch.setattr(FfmpegRecorder, "_look", lambda self, source: None)
    return made


def events(recorder: FfmpegWindows) -> list[tuple[PartEvent, int]]:
    """What happened to which window since the last look, by the window."""
    return sorted(((e, p.number) for e, p in recorder.news()), key=lambda one: one[1])


def test_two_windows(tmp_path: Path, desk: Desk) -> None:
    """Checks: two windows from the check to the end.
    Expected: ffmpeg is looked for once; a file each, with its number and program without ".exe",
        and nothing else in the folder.
    """
    recorder = desk.record(tmp_path, PLAYER, NOTES)
    recorder.prepare()
    recorder.check()
    recorder.start(T0)
    assert desk.checked == 1 and recorder.name == "ffmpeg"
    assert recorder.left == 2 and not recorder.ended() and len(recorder.growing) == 2
    recorder.stop()
    recorder.release()
    names = [f"{STEM} 1 player.mp4", f"{STEM} 2 notes.mp4"]
    assert [path.name for path in recorder.saved] == names
    assert sorted(path.name for path in tmp_path.iterdir()) == names
    assert recorder.as_planned and events(recorder) == [(PartEvent.SAVED, 1), (PartEvent.SAVED, 2)]
    assert recorder.public_name(names[0]) == f"{STEM} 1.mp4"


def test_one_is_closed(tmp_path: Path, desk: Desk) -> None:
    """Checks: a window is closed while both are recorded.
    Expected: it is saved, and the other goes on until the stop.
    """
    recorder = desk.record(tmp_path, PLAYER, NOTES)
    recorder.prepare()
    recorder.start(T0)
    desk.open.remove(PLAYER)
    assert not recorder.ended() and recorder.left == 1
    recorder.stop()
    assert len(recorder.saved) == 2 and not recorder.as_planned
    assert [part.early for part in recorder.parts] == [True, False]


def test_one_is_minimized_before_and_the_same_twice(tmp_path: Path, desk: Desk) -> None:
    """Checks: a minimized window at the check, and the other window twice.
    Expected: two are lost, each with its reason; one is recorded.
    """
    desk.minimized.add(PLAYER.handle)
    recorder = desk.record(tmp_path, PLAYER, NOTES, NOTES)
    recorder.prepare()
    recorder.check()
    assert [part.problem and part.problem.key for part in recorder.parts] == [
        "window_minimized",
        None,
        "same_window",
    ]
    recorder.start(T0)
    recorder.stop()
    assert [path.name for path in tmp_path.iterdir()] == [f"{STEM} 2 notes.mp4"]


def test_what_is_told_once(tmp_path: Path, desk: Desk) -> None:
    """Checks: one window without sound and later with a black part; the other is minimized.
    Expected: each is told once for its window, however often one looks.
    """
    desk.silent.add(PLAYER.pid)
    recorder = desk.record(tmp_path, PLAYER, NOTES)
    recorder.prepare()
    recorder.start(T0)
    recorder.parts[0].recorder.black_part = 25
    desk.minimized.add(NOTES.handle)
    recorder.ended()
    recorder.ended()
    told = [(PartEvent.SILENT, 1), (PartEvent.BLACK, 1), (PartEvent.HIDDEN, 2)]
    assert events(recorder) == told
    recorder.stop()


def test_an_unforeseen_error(tmp_path: Path, desk: Desk, monkeypatch: pytest.MonkeyPatch) -> None:
    """Checks: the start of both windows fails in a way nobody has foreseen.
    Expected: an error that names ffmpeg, and no file is left.
    """

    def broken(self: FfmpegRecorder, source: object) -> None:
        """Fail."""
        raise RuntimeError("unforeseen")

    monkeypatch.setattr(FfmpegRecorder, "_begin", broken)
    recorder = desk.record(tmp_path, PLAYER, NOTES)
    recorder.prepare()
    with pytest.raises(CaptureError) as error:
        recorder.start(T0)
    assert error.value.key == "ffmpeg_failed" and not list(tmp_path.iterdir())


def test_two_reservations_in_the_same_second(tmp_path: Path, desk: Desk) -> None:
    """Checks: two single recordings that start in the same second in the same folder.
    Expected: a file each, before and after the end.
    """
    both = [
        desk.make(CaptureOptions(WindowTarget(w.title, w.program, w.handle)), tmp_path)
        for w in (PLAYER, NOTES)
    ]
    for one in both:
        one.prepare()
        one.start(T0)
    assert both[0].writing != both[1].writing
    assert {one.stop().name for one in both} == {f"{STEM}.mp4", f"{STEM} (1).mp4"}


def test_a_folder_that_is_gone(tmp_path: Path, desk: Desk) -> None:
    """Checks: the folder is deleted between the check and the start.
    Expected: an error that names it.
    """
    folder = tmp_path / "videos"
    recorder = desk.make(CaptureOptions(WindowTarget("notes")), folder)
    recorder.prepare()
    folder.rmdir()
    with pytest.raises(CaptureError) as error:
        recorder.start(T0)
    assert error.value.key == "no_folder"


@pytest.mark.parametrize(
    ("program", "expected"),
    [("chrome.exe", "chrome"), ("VLC.EXE", "VLC"), ("a/b:c", "a b c"), ("Tool 2.0", "Tool 2.0")],
)
def test_the_program_in_a_name(program: str, expected: str) -> None:
    """Checks: names of programs, one with characters that Windows forbids in a file name.
    Expected: without ".exe" and these characters.
    """
    assert program_in_name(program) == expected
