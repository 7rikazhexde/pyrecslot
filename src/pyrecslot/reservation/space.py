"""Whether the disk has room for a recording."""

import shutil
from datetime import timedelta
from pathlib import Path

# Bytes a second before anything is measured: 28 Mbit/s, seen for a playing video with up to 60
# pictures a second. The real size depends on the picture and on the settings of the recorder.
TYPICAL_RATE = 28_000_000 / 8
# The size of a shorter recording says little about the rest of it.
MEASURE_AFTER = timedelta(seconds=60)
# Left free on top of the recording, as a full disk is a problem for the whole computer.
RESERVE = 1024**3


def free_space(folder: Path) -> int | None:
    """The free space where ``folder`` is or will be made.

    Returns:
        The number of bytes, or None if that cannot be told.
    """
    for place in (folder, *folder.parents):
        if place.is_dir():
            try:
                return shutil.disk_usage(place).free
            except OSError:
                return None
    return None


def rate_of(written: int, elapsed: timedelta, files: int = 1) -> float:
    """Bytes a second of a recording so far, or the typical ones if it is too early to tell.

    Args:
        written: The bytes recorded so far.
        elapsed: How long the recording goes on.
        files: How many files are recorded at the same time.
    """
    if written <= 0 or elapsed < MEASURE_AFTER:
        return TYPICAL_RATE * files
    return written / elapsed.total_seconds()


def space_needed(
    left: timedelta, *, joined: bool, rate: float = TYPICAL_RATE, written: int = 0
) -> int:
    """The bytes that must be free to go on recording.

    Args:
        left: How long the recording still goes on.
        joined: Whether the recording is copied into a new file at the end, so that for a moment
            all of it is there twice.
        rate: The bytes a second it takes.
        written: The bytes recorded so far, which are copied too if ``joined``.
    """
    growth = round(rate * max(0.0, left.total_seconds()))
    return growth + (written + growth if joined else 0) + RESERVE


def format_bytes(count: int) -> str:
    """A number of bytes with a unit that suits it."""
    size = float(count)
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024 or unit == "GB":
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024
    return "?"
