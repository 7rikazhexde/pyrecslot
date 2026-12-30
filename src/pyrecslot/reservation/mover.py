"""Finding finished recordings in the recorder's folder, and moving them to ``--output``."""

import contextlib
import os
import shutil
import threading
from collections.abc import Callable, Collection, Generator
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path

from pyrecslot.clock import Clock
from pyrecslot.reservation.detect import VIDEO_EXTENSIONS, is_pyrecslot_output

DEFAULT_TIMEOUT = timedelta(seconds=60)
DEFAULT_POLL = 0.5
# A file must keep the same size this long before it counts as finished.
DEFAULT_SETTLE = timedelta(seconds=2)
MOVING_SUFFIX = ".pyrecslot-moving"


def list_videos(directory: Path) -> set[Path]:
    """Recordings in ``directory`` and its subfolders.

    pyrecslot's own crop/resize outputs are left out.
    """
    try:
        return {
            path
            for path in directory.rglob("*")
            if path.suffix.lower() in VIDEO_EXTENSIONS
            and path.is_file()
            # An output still being written (maybe by an earlier run) is not a recording.
            and not is_pyrecslot_output(path, directory)
        }
    except OSError:
        return set()


@dataclass
class MoveResult:
    """What became of the new recordings.

    Attributes:
        moved: Each finished file with the place where it is now.
        pending: New files that never became ready (still growing or still locked).
    """

    moved: list[tuple[Path, Path]] = field(default_factory=list)
    # New files that never became ready (still growing or still locked).
    pending: list[Path] = field(default_factory=list)


def unique_destination(directory: Path, name: str, taken: Collection[Path] = ()) -> Path:
    """A path in ``directory`` that is free: ``name``, or ``name`` with a number.

    Those in ``taken`` are not free either.
    """
    candidate = directory / name
    stem, suffix = Path(name).stem, Path(name).suffix
    index = 1
    while candidate.exists() or candidate in taken:
        candidate = directory / f"{stem} ({index}){suffix}"
        index += 1
    return candidate


# The names that a reservation is about to use, as several may end or begin in the same second.
_claimed: set[Path] = set()
_claiming = threading.Lock()


@contextlib.contextmanager
def claimed_destination(directory: Path, name: str) -> Generator[Path, None, None]:
    """Like ``unique_destination``, and nobody else gets the same path until the block exits.

    The file must be there by then.
    """
    with _claiming:
        candidate = unique_destination(directory, name, _claimed)
        _claimed.add(candidate)
    try:
        yield candidate
    finally:
        with _claiming:
            _claimed.discard(candidate)


def _try_move(source: Path, output_dir: Path) -> Path | None:
    """Move one file.

    Returns:
        Where it is now, or None if the recorder still holds it open.
    """
    probe = source.with_name(source.name + MOVING_SUFFIX)
    try:
        # Renaming in place fails while another process has the file open
        # without delete sharing, which tells us the recorder has let go of it.
        os.rename(source, probe)
    except PermissionError:
        return None
    with claimed_destination(output_dir, source.name) as destination:
        try:
            shutil.move(probe, destination)
        except OSError:
            os.rename(probe, source)
            raise
    return destination


def _released(source: Path) -> Path | None:
    """Check that the recorder has let go of ``source``. Nothing is moved.

    Returns:
        ``source``, or None if it is still in use.
    """
    probe = source.with_name(source.name + MOVING_SUFFIX)
    try:
        os.rename(source, probe)
    except PermissionError:
        return None
    os.rename(probe, source)
    return source


def move_new_recordings(
    watch_dir: Path,
    before: set[Path],
    output_dir: Path,
    clock: Clock,
    *,
    only: Collection[Path] | None = None,
    timeout: timedelta = DEFAULT_TIMEOUT,
    poll: float = DEFAULT_POLL,
    settle: timedelta = DEFAULT_SETTLE,
) -> MoveResult:
    r"""Wait for recordings that appeared since ``before`` to be finished, then move them.

    ``output_dir`` is searched too: it may be the very folder the recorder saves in
    (``Videos\Desktop``), and a recording there stays where it is.

    Args:
        watch_dir: The folder where the recorder saves.
        before: The videos that were there before, also those in ``output_dir``. Each moved file
            is added to it, so nothing is moved twice.
        output_dir: Where the recordings go.
        clock: Tells the time and waits.
        only: The recordings that are meant, if they are known; others are left alone, as another
            reservation may record into the same folder.
        timeout: How long to wait for all of them.
        poll: The seconds between two looks.
        settle: How long a file must keep its size.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    return _handle_new_recordings(
        watch_dir,
        before,
        lambda path: _try_move(path, output_dir),
        clock,
        only=only,
        timeout=timeout,
        poll=poll,
        settle=settle,
    )


def find_new_recordings(
    watch_dir: Path,
    before: set[Path],
    clock: Clock,
    *,
    only: Collection[Path] | None = None,
    timeout: timedelta = DEFAULT_TIMEOUT,
    poll: float = DEFAULT_POLL,
    settle: timedelta = DEFAULT_SETTLE,
) -> MoveResult:
    """Wait for recordings that appeared since ``before`` to be finished, leaving them in place.

    Args:
        watch_dir: The folder where the recorder saves.
        before: The videos that were there before.
        clock: Tells the time and waits.
        only: The recordings that are meant, if they are known; others are left alone, as another
            reservation may record into the same folder.
        timeout: How long to wait for all of them.
        poll: The seconds between two looks.
        settle: How long a file must keep its size.

    Returns:
        The result; ``moved`` pairs each finished file with itself.
    """
    return _handle_new_recordings(
        watch_dir, before, _released, clock, only=only, timeout=timeout, poll=poll, settle=settle
    )


def _handle_new_recordings(
    watch_dir: Path,
    before: set[Path],
    handle: Callable[[Path], Path | None],
    clock: Clock,
    *,
    only: Collection[Path] | None,
    timeout: timedelta,
    poll: float,
    settle: timedelta,
) -> MoveResult:
    """Wait until each new recording keeps its size, then do something with it.

    Args:
        watch_dir: The folder where the recorder saves.
        before: The videos that were there before.
        handle: What to do with a finished file. It returns where the file is then, or None if it
            has to be tried again.
        clock: Tells the time and waits.
        only: The recordings that are meant, if they are known; others are left alone, as another
            reservation may record into the same folder.
        timeout: How long to wait for all of them.
        poll: The seconds between two looks.
        settle: How long a file must keep its size.
    """

    def videos() -> set[Path]:
        """The videos that may be new recordings."""
        if only is None:
            return list_videos(watch_dir)
        return {path for path in only if path.is_file()}

    result = MoveResult()
    deadline = clock.now() + timeout
    last_size: dict[Path, int] = {}
    stable_since: dict[Path, datetime] = {}
    while True:
        now = clock.now()
        new = sorted(videos() - before)
        for path in new:
            try:
                size = path.stat().st_size
            except OSError:
                continue
            if size != last_size.get(path):
                last_size[path] = size
                stable_since[path] = now
                continue
            if size == 0 or now - stable_since[path] < settle:
                continue
            destination = handle(path)
            if destination is not None:
                result.moved.append((path, destination))
                # The destination may be in watch_dir too (--output inside it, or the
                # same folder): it is handled, not a new recording.
                before = before | {path, destination}
        remaining = sorted(videos() - before)
        if result.moved and not remaining:
            return result
        if now >= deadline:
            result.pending = remaining
            return result
        clock.sleep(poll)
