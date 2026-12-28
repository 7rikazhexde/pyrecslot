"""Tests for whose sound is mixed when several windows are recorded at the same time."""

import pytest

from recslot.recording.screens import Window
from recslot.recording.severalwindows import mixed_programs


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
