"""Tests for several reservations at overlapping times on Windows, which ffmpeg records.

What does not depend on the recorder is tested in ``test_reservations``.
"""

import time
from collections.abc import Callable
from pathlib import Path

import pytest

from pyrecslot.config import Config
from pyrecslot.gui.reservations import Finished, Reservations
from pyrecslot.gui.session import FormError, FormValues, GuiPrompter
from pyrecslot.i18n import t
from pyrecslot.recording.ffseveral import FfmpegWindows
from pyrecslot.recording.screens import Window, WindowTarget
from pyrecslot.reservation.runner import Outcome
from pyrecslot.state import StateStore, Status
from tests.conftest import PATIENCE
from tests.gui.test_reservations import FastClock
from tests.recording.test_ffseveral import NOTES, PLAYER, desk
from tests.recording.test_ffseveral import Desk as Pc

__all__ = ["desk"]  # a fixture
OTHER = Window(30, "third", "player.exe", PLAYER.pid, 640, 360)  # in the process of PLAYER


class Made:
    """Reservations that record the windows of a PC that is made up."""

    def __init__(self, folder: Path, pc: Pc) -> None:
        """Set up without a reservation."""
        pc.open.append(OTHER)
        self.pc, self.folder = pc, folder / "videos"
        self.lines: list[str] = []
        self.finished: list[Finished] = []
        self.all = Reservations(
            Config(),
            on_line=self.lines.append,
            on_finish=self.finished.append,
            prompter=GuiPrompter(lambda request: None, lambda request: None),
            store=StateStore(folder / "state"),
            clock=FastClock(),
        )

    def add(self, *windows: Window, recorder: str = "ffmpeg", start: str = "") -> str:
        """Make a reservation until 23:00."""
        targets = [WindowTarget(w.title, w.program, w.handle, pid=w.pid) for w in windows]
        form = FormValues(
            start_now=not start,
            start_time=start,
            use_duration=False,
            end_time="23:00",
            recorder=recorder,
            window=targets[0] if targets else None,
            more_windows=targets[1:],
            save_dir=str(self.folder),
        )
        return self.all.start(form)

    def until(self, reached: Callable[[], bool]) -> None:
        """Wait until something is so."""
        deadline = time.monotonic() + PATIENCE
        while not reached():
            assert time.monotonic() < deadline, "\n".join(self.lines)
            time.sleep(0.01)

    def recording(self) -> list[int]:
        """The numbers of the reservations that record now."""
        entries = self.all.entries()
        return [one.number for one in entries if one.progress.status is Status.RECORDING]


@pytest.fixture
def made(tmp_path: Path, desk: Pc, monkeypatch: pytest.MonkeyPatch) -> Made:
    """Reservations on a PC with three windows."""
    monkeypatch.setattr("pyrecslot.cli.app.FfmpegRecorder", desk.make)
    monkeypatch.setattr(
        "pyrecslot.cli.app.FfmpegWindows",
        lambda options, folder, make: FfmpegWindows(options, folder, make=desk.make),
    )
    return Made(tmp_path, desk)


def test_two_at_the_same_time(made: Made) -> None:
    """Checks: a reservation of one window, then one of two; the first is stopped alone.
    Expected: the second goes on; each has its own files, and nothing else is left.
    """
    made.add(PLAYER)
    made.until(lambda: made.recording() == [1])
    made.add(NOTES, OTHER)
    made.until(lambda: sorted(made.recording()) == [1, 2])
    growing = [video for video in made.all.videos() if video.growing is not None]
    assert len(growing) == 3 and all(video.path.suffix == ".mp4" for video in growing)
    made.all.stop_one(1)
    made.until(lambda: made.recording() == [2] and made.all.count == 1)
    assert len(list(made.folder.glob("*.mp4"))) == 1
    made.all.stop()
    made.all.wait(PATIENCE)
    assert made.finished == [
        Finished(Outcome.STOPPED, name="予約 1"),
        Finished(Outcome.STOPPED, name="予約 2"),
    ]
    assert len(list(made.folder.iterdir())) == len(list(made.folder.glob("*.mp4"))) == 3


def test_what_does_not_go_together(made: Made) -> None:
    """Checks: beside a recorded window: the same one, the whole screen, NVIDIA App, a window of
        the same process, and one of another.
    Expected: the first three are refused; the fourth is made with a note on the sound; the last
        one without.
    """
    made.add(PLAYER)
    assert made.all.can_add
    for windows, recorder in (((PLAYER,), "ffmpeg"), ((), "ffmpeg"), ((), "nvidia")):
        with pytest.raises(FormError):
            made.add(*windows, recorder=recorder)
    assert made.add(OTHER, start="22:00") == t("gui.log.mixed_sound", program="player")
    assert made.add(NOTES, start="22:00") == ""
    made.all.stop()
    made.all.wait(PATIENCE)


def test_nothing_beside_a_hotkey_recorder(made: Made, monkeypatch: pytest.MonkeyPatch) -> None:
    """Checks: whether another one can be added while a reservation of NVIDIA App is there.
    Expected: no.
    """
    made.add(PLAYER, start="22:00")
    made.all._all[0].form.recorder = "nvidia"
    assert not made.all.can_add
    made.all.stop()
    made.all.wait(PATIENCE)
