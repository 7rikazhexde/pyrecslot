"""State file, stop requests and process liveness checks shared by ``run``/``stop``/``status``."""

import json
import os
import sys
import time
from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import datetime
from enum import StrEnum
from pathlib import Path

from pyrecslot.i18n import t

STATE_FILE_NAME = "state.json"
STOP_REQUEST_FILE_NAME = "stop.request"
LAST_VIDEO_FILE_NAME = "last-video.txt"

ProcessChecker = Callable[[int], bool]

# On Windows a file cannot be replaced or deleted while another process (``pyrecslot status``,
# ``pyrecslot stop``, the GUI) has it open: PermissionError. The other one closes it within
# milliseconds, so pyrecslot tries again for this long before it gives up.
REPLACE_RETRY_SECONDS = 2.0
REPLACE_RETRY_WAIT = 0.01
# How long a read tries again. Replacing the file takes a moment only, and the GUI waits meanwhile.
READ_RETRY_SECONDS = 0.5


class Status(StrEnum):
    """What a reservation is doing."""

    WAITING = "waiting"
    RECORDING = "recording"
    STOPPING = "stopping"


class StateError(RuntimeError):
    """The state file cannot be understood."""

    pass


@dataclass(frozen=True)
class RunState:
    """A reservation as the state file describes it to other pyrecslot processes.

    Attributes:
        pid: The process that runs the reservation.
        status: What it is doing.
        start_at: The planned start.
        stop_at: The planned stop.
        recording_started_at: When the recording started; None before that.
        hotkey: The hotkey that starts the recorder.
        stop_hotkey: The hotkey that stops it.
        updated_at: When the file was written.
        source: What pyrecslot records itself, "window" or "display"; empty with NVIDIA App.
        sound: Whether the sound is recorded.
        recorder: What records, if it is pyrecslot itself; empty with NVIDIA App.
        windows: How many windows are recorded at the same time.
        windows_left: How many of them are recorded now; 0 before the recording.
        others: How many more reservations the same process has.
    """

    pid: int
    status: Status
    start_at: datetime
    stop_at: datetime
    recording_started_at: datetime | None
    hotkey: str
    stop_hotkey: str
    updated_at: datetime
    # What pyrecslot records itself: "window" or "display"; empty with NVIDIA App.
    source: str = ""
    sound: bool = True
    recorder: str = ""  # what records then; empty with NVIDIA App
    windows: int = 1
    windows_left: int = 0
    others: int = 0

    @property
    def records_itself(self) -> bool:
        """Whether pyrecslot starts the recording itself.

        Only NVIDIA App needs a hotkey.
        """
        return not self.hotkey

    def describe_recorder(self) -> str:
        """The recorder and what it records.

        It names no window: ``/status`` leaves the PC.
        """
        if not self.records_itself:
            return "NVIDIA App"
        if self.source not in ("window", "display"):  # written by another version
            return "ffmpeg"
        name = "screencapturekit" if self.recorder == "screencapturekit" else "ffmpeg"
        sound = self.source if self.sound else "none"
        several = self.windows > 1
        return t(
            f"recorder.{name}",
            source=t(
                "recorder.source.windows" if several else f"recorder.source.{self.source}",
                count=self.windows,
            ),
            sound=t(f"recorder.sound.{sound}"),
        )

    def with_changes(self, **changes: object) -> "RunState":
        """A copy with other values for some of the fields."""
        return replace(self, **changes)  # type: ignore[arg-type]

    def to_dict(self) -> dict[str, object]:
        """The state as values that JSON can hold."""

        def iso(value: datetime | None) -> str | None:
            """The time as text, or None."""
            return value.isoformat(timespec="seconds") if value else None

        return {
            "pid": self.pid,
            "status": str(self.status),
            "start_at": iso(self.start_at),
            "stop_at": iso(self.stop_at),
            "recording_started_at": iso(self.recording_started_at),
            "hotkey": self.hotkey,
            "stop_hotkey": self.stop_hotkey,
            "updated_at": iso(self.updated_at),
            "source": self.source,
            "sound": self.sound,
            "recorder": self.recorder,
            "windows": self.windows,
            "windows_left": self.windows_left,
            "others": self.others,
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> "RunState":
        """The state that ``to_dict`` wrote.

        Raises:
            StateError: Something is missing or wrong.
        """
        try:
            started = data.get("recording_started_at")
            return cls(
                pid=int(data["pid"]),  # type: ignore[arg-type]
                status=Status(data["status"]),
                start_at=datetime.fromisoformat(str(data["start_at"])),
                stop_at=datetime.fromisoformat(str(data["stop_at"])),
                recording_started_at=datetime.fromisoformat(str(started)) if started else None,
                hotkey=str(data["hotkey"]),
                stop_hotkey=str(data["stop_hotkey"]),
                updated_at=datetime.fromisoformat(str(data["updated_at"])),
                source=str(data.get("source") or ""),
                sound=data.get("sound") is not False,
                recorder=str(data.get("recorder") or ""),
                windows=int(data.get("windows") or 1),  # type: ignore[call-overload]
                windows_left=int(data.get("windows_left") or 0),  # type: ignore[call-overload]
                others=int(data.get("others") or 0),  # type: ignore[call-overload]
            )
        except (KeyError, TypeError, ValueError) as exc:
            raise StateError(t("error.state.malformed", error=exc)) from exc


class AlreadyRunningError(RuntimeError):
    """Another reservation is running; there can be only one."""

    def __init__(self, state: RunState) -> None:
        """Make the error for the ``state`` of the other reservation."""
        super().__init__(f"another pyrecslot run is active (PID {state.pid}, {state.status})")
        self.state = state


def default_state_dir() -> Path:
    """The folder of the state file, for this system."""
    local_appdata = os.environ.get("LOCALAPPDATA")
    base = Path(local_appdata) if local_appdata else Path.home() / ".local" / "state"
    return base / "pyrecslot"


class StateStore:
    """The files that pyrecslot processes use to know about each other."""

    def __init__(self, directory: Path | None = None) -> None:
        """Use ``directory``, or the default folder."""
        self.directory = directory or default_state_dir()

    @property
    def state_path(self) -> Path:
        """The file with the state of the reservation."""
        return self.directory / STATE_FILE_NAME

    @property
    def stop_request_path(self) -> Path:
        """The file whose existence asks the reservation to stop."""
        return self.directory / STOP_REQUEST_FILE_NAME

    @property
    def last_video_path(self) -> Path:
        """The file that names the last finished video."""
        return self.directory / LAST_VIDEO_FILE_NAME

    def remember_video(self, video: Path) -> None:
        """Keep where the last finished video is, for ``pyrecslot show``.

        A failure is ignored: it must not disturb a recording.
        """
        try:
            self.directory.mkdir(parents=True, exist_ok=True)
            self.last_video_path.write_text(str(video.absolute()), encoding="utf-8")
        except (OSError, ValueError):
            pass  # the video itself is saved

    def last_video(self) -> Path | None:
        """Where the last finished video is, or None if none is known."""
        try:
            text = self.last_video_path.read_text(encoding="utf-8").strip()
        except (OSError, ValueError):
            return None
        return Path(text) if text else None

    def read(self) -> RunState | None:
        """Read the stored state.

        Returns:
            The state, or None if there is none.

        Raises:
            StateError: The file exists but cannot be parsed.
        """
        try:
            # Windows refuses to open the file at the moment another process replaces it.
            text = while_busy(
                lambda: self.state_path.read_text(encoding="utf-8"), seconds=READ_RETRY_SECONDS
            )
        except FileNotFoundError:
            return None
        except OSError as exc:
            raise StateError(t("error.state.unreadable", path=self.state_path, error=exc)) from exc
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise StateError(t("error.state.malformed", error=exc)) from exc
        if not isinstance(data, dict):
            raise StateError(t("error.state.not_object"))
        return RunState.from_dict(data)

    def write(self, state: RunState) -> None:
        """Replace the stored state, in one step."""
        self.directory.mkdir(parents=True, exist_ok=True)
        temp_path = self.state_path.with_name(f"{STATE_FILE_NAME}.{os.getpid()}.tmp")
        temp_path.write_text(json.dumps(state.to_dict(), indent=2), encoding="utf-8")
        # os.replace is atomic, so readers never see a half-written file.
        replace_file(temp_path, self.state_path)

    def remove(self) -> None:
        """Remove the stored state."""
        while_busy(lambda: self.state_path.unlink(missing_ok=True))

    def request_stop(self) -> None:
        """Ask the running reservation to stop."""
        self.directory.mkdir(parents=True, exist_ok=True)
        while_busy(self.stop_request_path.touch)

    def stop_requested(self) -> bool:
        """Whether a stop was asked for."""
        return self.stop_request_path.exists()

    def consume_stop_request(self) -> bool:
        """Whether a stop was asked for; the request is removed."""
        try:
            while_busy(self.stop_request_path.unlink)
        except FileNotFoundError:
            return False
        return True

    def clear_stop_request(self) -> None:
        """Remove a stop request, if there is one."""
        while_busy(lambda: self.stop_request_path.unlink(missing_ok=True))

    def active_state(self, is_alive: ProcessChecker) -> RunState | None:
        """Return the state only if its owning process is still running."""
        try:
            state = self.read()
        except StateError:
            return None
        if state is None or not is_alive(state.pid):
            return None
        return state

    def acquire(self, state: RunState, is_alive: ProcessChecker) -> str | None:
        """Register ``state`` as the single active run.

        Args:
            state: The new reservation.
            is_alive: Tells whether a process is still running.

        Returns:
            A warning if a stale state file was replaced, else None.

        Raises:
            AlreadyRunningError: Another live run owns the state file.
        """
        warning: str | None = None
        try:
            existing = self.read()
        except StateError as exc:
            existing = None
            warning = f"removed unreadable state file ({exc})"
        if existing is not None:
            if existing.pid != state.pid and is_alive(existing.pid):
                raise AlreadyRunningError(existing)
            warning = (
                f"removed stale state file left by PID {existing.pid} "
                f"(status {existing.status}); that process is no longer running"
            )
        self.write(state)
        return warning


def replace_file(
    source: Path,
    destination: Path,
    *,
    replace_func: Callable[[Path, Path], None] = os.replace,
    sleep: Callable[[float], None] = time.sleep,
    clock: Callable[[], float] = time.monotonic,
) -> None:
    """Move ``source`` over ``destination``, waiting while a reader holds ``destination`` open.

    Args:
        source: The new file.
        destination: The file to replace.
        replace_func: Moves the file.
        sleep: Waits between two tries.
        clock: Tells the time, to give up at some point.
    """
    while_busy(lambda: replace_func(source, destination), sleep=sleep, clock=clock)


def while_busy[T](
    action: Callable[[], T],
    *,
    seconds: float = REPLACE_RETRY_SECONDS,
    sleep: Callable[[float], None] = time.sleep,
    clock: Callable[[], float] = time.monotonic,
) -> T:
    """Do ``action`` with a file, again and again while another process has the file open.

    Args:
        action: What to do. It raises PermissionError while the file is in use.
        seconds: How long to try again.
        sleep: Waits between two tries.
        clock: Tells the time, to give up at some point.

    Returns:
        What ``action`` returned.
    """
    deadline = clock() + seconds
    while True:
        try:
            return action()
        except PermissionError:
            if clock() >= deadline:
                raise
            sleep(REPLACE_RETRY_WAIT)


def is_process_alive(pid: int) -> bool:
    """Whether a process with the id ``pid`` is running."""
    if pid <= 0:
        return False
    if sys.platform == "win32":
        return _is_process_alive_windows(pid)
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def _is_process_alive_windows(pid: int) -> bool:
    """Ask Windows whether the process is running."""
    import ctypes
    from ctypes import wintypes

    process_query_limited_information = 0x1000
    still_active = 259
    error_access_denied = 5

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
    kernel32.OpenProcess.restype = wintypes.HANDLE
    kernel32.GetExitCodeProcess.argtypes = (wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD))
    kernel32.GetExitCodeProcess.restype = wintypes.BOOL
    kernel32.CloseHandle.argtypes = (wintypes.HANDLE,)
    kernel32.CloseHandle.restype = wintypes.BOOL

    handle = kernel32.OpenProcess(process_query_limited_information, False, pid)
    if not handle:
        # A process we may not inspect still exists; any other failure means it is gone.
        return ctypes.get_last_error() == error_access_denied
    try:
        exit_code = wintypes.DWORD()
        if not kernel32.GetExitCodeProcess(handle, ctypes.byref(exit_code)):
            return True
        return exit_code.value == still_active
    finally:
        kernel32.CloseHandle(handle)
