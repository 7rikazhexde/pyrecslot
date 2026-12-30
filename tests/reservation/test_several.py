"""Tests for what several reservations of one process share: the state file and the disk."""

from datetime import timedelta
from pathlib import Path

import pytest

from pyrecslot.reservation.several import SharedSpace, SharedStore
from pyrecslot.state import AlreadyRunningError, RunState, StateStore, Status
from tests.conftest import T0


def state(status: Status, start: int, stop: int, pid: int = 1000) -> RunState:
    """A reservation that starts and stops so many minutes after T0."""
    minute = timedelta(minutes=1)
    return RunState(pid, status, T0 + start * minute, T0 + stop * minute, None, "", "", T0)


class TestSharedStore:
    """The one state file for several reservations."""

    def test_what_others_see(self, tmp_path: Path) -> None:
        """Checks: one that waits, then others that record, which end one by one.
        Expected: the file has the recording that stops first, else the next start, and how many
            others there are; it is gone after the last one.
        """
        file = StateStore(tmp_path)
        shared = SharedStore(file)
        stores = {n: shared.share(n) for n in (1, 2, 3)}
        stores[1].acquire(state(Status.WAITING, 5, 90), lambda pid: True)
        stores[2].acquire(state(Status.RECORDING, 0, 60), lambda pid: True)
        stores[3].acquire(state(Status.RECORDING, 0, 30), lambda pid: True)
        for number, others in ((3, 2), (2, 1), (1, 0)):
            seen, own = file.read(), stores[number].read()
            assert seen is not None and own is not None
            assert (seen.stop_at, seen.others) == (own.stop_at, others)
            stores[number].remove()
        assert file.read() is None

    def test_a_stop_for_one_and_for_all(self, tmp_path: Path) -> None:
        """Checks: a stop for the first, then one from another process.
        Expected: the first request reaches only the first; the other one everybody, once.
        """
        file = StateStore(tmp_path)
        shared = SharedStore(file)
        one, two = shared.share(1), shared.share(2)
        one.request_stop()  # before it has begun: not lost
        one.acquire(state(Status.WAITING, 5, 90), lambda pid: True)
        two.acquire(state(Status.WAITING, 5, 90), lambda pid: True)
        one.clear_stop_request()
        assert not two.consume_stop_request()
        assert one.stop_requested() and one.consume_stop_request()
        assert not one.consume_stop_request()
        file.request_stop()
        assert two.consume_stop_request() and one.consume_stop_request()
        assert not two.consume_stop_request() and not file.stop_requested()

    def test_an_old_request_and_another_process(self, tmp_path: Path) -> None:
        """Checks: a stop request left from before, and a reservation of another process.
        Expected: the old request stops nobody; the other process is not pushed aside.
        """
        file = StateStore(tmp_path)
        file.request_stop()
        shared = SharedStore(file)
        shared.share(1).acquire(state(Status.WAITING, 5, 90), lambda pid: True)
        assert not shared.share(1).consume_stop_request()
        shared.share(1).remove()
        file.write(state(Status.WAITING, 5, 90, pid=7))
        with pytest.raises(AlreadyRunningError):
            shared.share(2).acquire(state(Status.WAITING, 5, 90), lambda pid: True)
        assert not shared.busy


class TestSharedSpace:
    """The room that the reservations need together."""

    def test_the_sum(self, tmp_path: Path) -> None:
        """Checks: needs on the same disk and on another one, of recordings and one that waits.
        Expected: the own need and other disks do not count; one that waits only when asked.
        """
        disks = SharedSpace(lambda one, other: one.name == other.name)
        here, there = Path("a"), Path("b")
        disks.note(1, here, 5, recording=True)
        disks.note(2, here, 7, recording=True)
        disks.note(3, here, 11, recording=False)
        disks.note(4, there, 100, recording=True)
        assert disks.others(1, here) == 18
        assert disks.others(1, here, recording=True) == 7
        disks.forget(2)
        assert disks.others(1, here) == 11

    def test_real_folders(self, tmp_path: Path) -> None:
        """Checks: two folders of one disk, of which one is not made yet.
        Expected: their needs are added.
        """
        disks = SharedSpace()
        disks.note(1, tmp_path / "not" / "yet", 5, recording=True)
        assert disks.others(2, tmp_path) == 5
