"""Tests for whose sound is mixed when several windows are recorded at the same time."""

import threading

import pytest

from pyrecslot.recording.screens import Window
from pyrecslot.recording.severalwindows import Part, _at_once, mixed_programs
from tests.conftest import PATIENCE


def windows(*made: tuple[str, int]) -> list[Window]:
    """Windows with these programs and processes."""
    return [Window(n, f"title {n}", program, pid) for n, (program, pid) in enumerate(made, 1)]


def test_on_a_mac(mac: None) -> None:
    """Checks: programs that are there once, twice and three times, and unknown ones.
    Expected: those that are there more than once, whatever their processes are.
    """
    made = windows(("A", 1), ("B", 2), ("A", 3), ("", 4), ("", 5), ("C", 6), ("C", 6), ("C", 6))
    assert mixed_programs(made) == {"A": 2, "C": 3}


@pytest.mark.parametrize(
    ("pids", "expected"), [((1, 1), {"a.exe": 2}), ((1, 2), {}), ((0, 0), {}), ((1, 0), {})]
)
def test_on_windows(pids: tuple[int, int], expected: dict[str, int]) -> None:
    """Checks: two windows of a program, in one process, in two, and in unknown ones.
    Expected: mixed only in one process.
    """
    assert mixed_programs(windows(*(("a.exe", pid) for pid in pids))) == expected


def test_on_wayland(linux: None) -> None:
    """Checks: windows whose process Linux does not tell, two of them with the same program named.
    Expected: these two are mixed; those without a program are not counted.
    """
    assert mixed_programs(windows(("vlc", 0), ("vlc", 0), ("", 0), ("", 0))) == {"vlc": 2}


def test_the_threads_stay() -> None:
    """Checks: starting two recordings together, each in a thread, until they are over.
    Expected: the call returns when both have started, but the threads live on: Linux would end
        what they started together with them.
    """
    threads: list[threading.Thread] = []
    over = threading.Event()
    parts = [Part(number, None) for number in (1, 2)]  # type: ignore[arg-type]
    _at_once(lambda part: threads.append(threading.current_thread()), parts, stay_until=over)
    assert len(threads) == 2 and all(thread.is_alive() for thread in threads)
    over.set()
    for thread in threads:
        thread.join(PATIENCE)
        assert not thread.is_alive()
