"""Tests for a reservation that records several windows of a Mac at the same time.

They use the Harness from conftest, the real recorder and a screen that is made up. The
reservation starts at 21:00:00 for 30 minutes.
"""

from datetime import timedelta
from pathlib import Path

import pytest

from pyrecslot.i18n import t
from pyrecslot.reservation import space
from pyrecslot.reservation.runner import Outcome, Runner
from pyrecslot.reservation.schedule import Schedule
from pyrecslot.reservation.several import SharedSpace
from pyrecslot.state import RunState, StateStore, Status
from tests.conftest import Harness
from tests.recording.test_sckseveral import CHROME, SAFARI, make
from tests.reservation.test_runner_direct import START, STOP, Notices


class Several:
    """A runner for Safari and Chrome."""

    def __init__(self, harness: Harness, folder: Path) -> None:
        """Set up the recorder and the notifications."""
        self.harness, self.folder = harness, folder
        self.recorder, self.screen = make(folder, SAFARI, CHROME)
        self.notices = Notices()

    def runner(self, **options: object) -> Runner:
        """Make the runner."""
        runner = self.harness.runner(
            Schedule(start_at=START, duration=timedelta(minutes=30)),
            watch_dir=self.folder,
            notifier=self.notices,
            **options,  # type: ignore[arg-type]
        )
        runner._direct = runner._several = self.recorder
        return runner

    def titles(self) -> list[str]:
        """The titles of the notifications."""
        return [notice.title for notice in self.notices.sent]


@pytest.fixture
def several(harness: Harness, tmp_path: Path) -> Several:
    """A runner of two windows."""
    folder = tmp_path / "videos"
    folder.mkdir()
    return Several(harness, folder)


def test_two_windows_as_planned(several: Several, tmp_path: Path) -> None:
    """Checks: two windows with a folder for the finished videos, where another video appears.
    Expected: one start and one end for both, and both files moved; the other video stays.
    """
    foreign = several.folder / "foreign.mp4"
    several.harness.clock.at(START + timedelta(minutes=5), lambda: foreign.write_bytes(b"x"))
    runner = several.runner(output_dir=tmp_path / "out")
    assert runner.run() is Outcome.COMPLETED
    assert several.harness.clock.now() >= STOP
    assert len(list((tmp_path / "out").iterdir())) == 2
    assert list(several.folder.iterdir()) == [foreign]
    assert several.titles() == [t("notify.recording.started"), t("notify.recording.completed")]
    assert "Safari" in several.harness.log
    assert not any(w.program in repr(several.notices.sent) for w in (SAFARI, CHROME))


def test_one_is_closed(several: Several) -> None:
    """Checks: the window of Safari is closed after ten minutes.
    Expected: the other goes on until 21:30; the state tells that one is left; the end says that
        not all was recorded, with an exit code of its own.
    """
    seen: list[RunState | None] = []

    def close() -> None:
        """Close the window."""
        several.screen.streams[1].over = True

    several.harness.clock.at(START + timedelta(minutes=10), close)
    several.harness.clock.at(
        START + timedelta(minutes=11), lambda: seen.append(several.harness.store.read())
    )
    runner = several.runner()
    assert runner.run() is Outcome.PARTIAL and Outcome.PARTIAL.exit_code
    assert several.harness.clock.now() >= STOP
    assert seen[0] is not None and (seen[0].windows, seen[0].windows_left) == (2, 1)
    assert several.titles()[1:] == [
        t("notify.part.ended", number=1),
        t("notify.partial.title"),
    ]
    assert runner.failure and len(list(several.folder.iterdir())) == 2


def test_one_stays_empty(several: Several) -> None:
    """Checks: macOS writes nothing for Safari and reports it only at the stop.
    Expected: one warning within 10 s, without the program in the notification, also for those who
        chose only the start or the end; Chrome is saved, and the end says that not all was
        recorded.
    """
    seen: list[int] = []

    def empty() -> None:
        """Leave the file of Safari empty."""
        stream = several.screen.streams[1]
        stream.path.write_bytes(b"")
        stream.trouble = "first sample"

    def look() -> None:
        """Count the warnings in the log."""
        seen.append(several.harness.log.count("the file is still empty"))

    several.harness.clock.at(START + timedelta(seconds=1), empty)
    several.harness.clock.at(START + timedelta(seconds=10), look)
    assert several.runner().run() is Outcome.PARTIAL
    assert seen == [1] and several.harness.log.count("the file is still empty") == 1
    assert "window 1 (Safari): nothing is being recorded" in several.harness.log
    assert several.titles()[1:] == [
        t("notify.part.empty", number=1),
        t("notify.part.not_saved", number=1),
        t("notify.partial.title"),
    ]
    notice = several.notices.sent[1]
    assert notice.wanted(frozenset({"start"})) and notice.wanted(frozenset({"complete"}))
    assert "Safari" not in repr(several.notices.sent)
    assert [path.name for path in several.recorder.saved] == [
        "pyrecslot 2026-12-11 21.00.00 2 Google Chrome.mp4"
    ]


def test_both_are_closed(several: Several) -> None:
    """Checks: both windows are closed.
    Expected: the reservation ends early, as with a single window.
    """

    def close() -> None:
        """Close the windows."""
        for stream in several.screen.streams.values():
            stream.over = True

    several.harness.clock.at(START + timedelta(minutes=10), close)
    assert several.runner().run() is Outcome.ENDED_EARLY
    assert several.harness.clock.now() < STOP


def test_one_cannot_start_and_none_can(several: Several, harness: Harness) -> None:
    """Checks: Safari cannot be recorded; then neither can Chrome.
    Expected: Chrome alone, told as not complete; then an error with nothing recorded.
    """
    several.screen.refused = {1}
    assert several.runner().run() is Outcome.PARTIAL
    assert len(list(several.folder.iterdir())) == 1
    folder = several.folder / "second"
    folder.mkdir()
    other = Several(Harness(folder), folder)
    other.screen.refused = {1, 2}
    assert other.runner().run() is Outcome.FAILED
    assert not list(folder.glob("*.mp4"))


def test_ctrl_c(several: Several, monkeypatch: pytest.MonkeyPatch) -> None:
    """Checks: Ctrl+C while both record.
    Expected: both are saved.
    """

    def interrupt() -> None:
        """Press Ctrl+C."""
        raise KeyboardInterrupt

    several.harness.clock.at(START + timedelta(minutes=10), interrupt)
    assert several.runner().run() is Outcome.INTERRUPTED
    assert len(several.recorder.saved) == 2


@pytest.mark.parametrize(("others", "warned"), [(0, False), (3, True)])
def test_the_disk_for_all_reservations(
    several: Several, monkeypatch: pytest.MonkeyPatch, others: int, warned: bool
) -> None:
    """Checks: a disk with room for these two windows, without and with what others need.
    Expected: a warning only if it is too small for all together.
    """
    need = space.space_needed(timedelta(minutes=30), joined=False, rate=2 * space.TYPICAL_RATE)
    monkeypatch.setattr("pyrecslot.reservation.space.free_space", lambda folder: need + 10)
    shared = SharedSpace()
    shared.note("another", several.folder, others * 1024**3, recording=False)
    runner = several.runner()
    runner._shared_space = shared
    runner.run()
    assert (t("notify.space.before_title") in several.titles()) is warned
    assert shared.others("another", several.folder) == 0


def test_the_first_state_of_the_recording_counts_the_windows(
    several: Several, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Checks: every state that is written while two windows are recorded.
    Expected: "recording" always comes with both windows, from the first time on.
    Notes: written later, ``/status`` could say "0 / 2" just after the start.
    """
    written: list[RunState] = []
    write = StateStore.write

    def keep(store: StateStore, state: RunState) -> None:
        """Remember the state."""
        written.append(state)
        write(store, state)

    monkeypatch.setattr(StateStore, "write", keep)
    assert several.runner().run() is Outcome.COMPLETED
    left = [state.windows_left for state in written if state.status is Status.RECORDING]
    assert left and set(left) == {2}
