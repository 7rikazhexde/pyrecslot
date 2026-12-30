"""Several reservations of one process: what each of them has to know about the others.

Other pyrecslot processes see one state file and make one stop request, as with a single
reservation.
"""

import threading
from collections.abc import Callable
from pathlib import Path

from pyrecslot.state import ProcessChecker, RunState, StateStore, Status


class SharedStore:
    """The one state file, for several reservations of this process.

    It holds the reservation that is recording and stops first, or else the one that starts first,
    and how many others there are. A stop request from outside is meant for all of them.
    """

    def __init__(self, store: StateStore) -> None:
        """Share the files of ``store``."""
        self.store = store
        self._lock = threading.RLock()
        self._states: dict[int, RunState] = {}
        self._stops: set[int] = set()

    def share(self, number: int) -> "ReservationStore":
        """The store for the reservation with this number."""
        return ReservationStore(self, number)

    @property
    def busy(self) -> bool:
        """Whether a reservation is active."""
        with self._lock:
            return bool(self._states)

    def state(self, number: int) -> RunState | None:
        """The state of one reservation, while it is active."""
        with self._lock:
            return self._states.get(number)

    def acquire(self, number: int, state: RunState, is_alive: ProcessChecker) -> str | None:
        """Register a reservation; the first one needs the state file for this process.

        Raises:
            AlreadyRunningError: Another process has a reservation.
        """
        with self._lock:
            warning = None
            if not self._states:
                warning = self.store.acquire(state, is_alive)
                self.store.clear_stop_request()  # an old one, meant for nobody here
            self.write(number, state)
            return warning

    def write(self, number: int, state: RunState) -> None:
        """Replace the state of one reservation."""
        with self._lock:
            self._states[number] = state
            self._show()

    def remove(self, number: int) -> None:
        """Forget a reservation that is over."""
        with self._lock:
            self._stops.discard(number)
            if self._states.pop(number, None) is None:
                return
            if self._states:
                self._show()
            else:
                self.store.remove()
                self.store.clear_stop_request()

    def _show(self) -> None:
        """Write the state that other processes see."""
        first = min(
            self._states.values(),
            key=lambda state: (
                (1, state.start_at) if state.status is Status.WAITING else (0, state.stop_at)
            ),
        )
        self.store.write(first.with_changes(others=len(self._states) - 1))

    def request_stop(self, number: int) -> None:
        """Ask one reservation to stop."""
        with self._lock:
            self._stops.add(number)

    def stop_requested(self, number: int) -> bool:
        """Whether a reservation is to stop."""
        with self._lock:
            if self._states and self.store.consume_stop_request():
                self._stops |= set(self._states)
            return number in self._stops

    def consume_stop_request(self, number: int) -> bool:
        """Whether a reservation is to stop; the request is taken away."""
        with self._lock:
            asked = self.stop_requested(number)
            self._stops.discard(number)
            return asked


class ReservationStore(StateStore):
    """The store as one of several reservations sees it."""

    def __init__(self, shared: SharedStore, number: int) -> None:
        """Set up the store of the reservation ``number``."""
        super().__init__(shared.store.directory)
        self._shared = shared
        self._number = number

    def read(self) -> RunState | None:
        """The state of this reservation, or what the file says before it has one."""
        return self._shared.state(self._number) or super().read()

    def active_state(self, is_alive: ProcessChecker) -> RunState | None:
        """The state of this reservation, or before it has one, of another process."""
        if self._shared.busy and self._shared.state(self._number) is None:
            return None
        return super().active_state(is_alive)

    def write(self, state: RunState) -> None:
        """Replace the state of this reservation."""
        self._shared.write(self._number, state)

    def remove(self) -> None:
        """Forget this reservation, as it is over."""
        self._shared.remove(self._number)

    def request_stop(self) -> None:
        """Ask this reservation to stop."""
        self._shared.request_stop(self._number)

    def stop_requested(self) -> bool:
        """Whether this reservation is to stop."""
        return self._shared.stop_requested(self._number)

    def consume_stop_request(self) -> bool:
        """Whether this reservation is to stop; the request is taken away."""
        return self._shared.consume_stop_request(self._number)

    def clear_stop_request(self) -> None:
        """Nothing to do: a request for this reservation was made after it was, so it counts."""

    def acquire(self, state: RunState, is_alive: ProcessChecker) -> str | None:
        """Register this reservation.

        Raises:
            AlreadyRunningError: Another process has a reservation.
        """
        return self._shared.acquire(self._number, state, is_alive)


class SharedSpace:
    """The room on the disk that the reservations of this process need together."""

    def __init__(self, same_disk: Callable[[Path, Path], bool] | None = None) -> None:
        """Start without a need.

        Args:
            same_disk: Tells whether two folders are on the same disk.
        """
        self._same_disk = same_disk or _same_disk
        self._lock = threading.Lock()
        self._needs: dict[object, tuple[Path, int, bool]] = {}

    def note(self, who: object, folder: Path, need: int, *, recording: bool) -> None:
        """Keep what ``who`` still needs in ``folder``."""
        with self._lock:
            self._needs[who] = (folder, need, recording)

    def forget(self, who: object) -> None:
        """Take the need of ``who`` away, as its recording is over."""
        with self._lock:
            self._needs.pop(who, None)

    def others(self, who: object, folder: Path, *, recording: bool = False) -> int:
        """The bytes that all others need on the disk of ``folder``.

        Args:
            who: Whose need does not count.
            folder: Where it records.
            recording: Whether only those count that record now.
        """
        with self._lock:
            needs = [need for key, need in self._needs.items() if key is not who]
        return sum(
            need
            for other, need, now in needs
            if (now or not recording) and self._same_disk(folder, other)
        )


def _same_disk(one: Path, other: Path) -> bool:
    """Whether two folders are on the same disk; also yes if that cannot be told."""

    def device(folder: Path) -> int | None:
        """The disk of a folder, or of the nearest one above it that is there."""
        for place in (folder, *folder.parents):
            try:
                return place.stat().st_dev
            except OSError:
                continue
        return None

    first, second = device(one), device(other)
    return first is None or second is None or first == second
