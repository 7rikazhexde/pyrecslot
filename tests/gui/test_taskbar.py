"""Tests for the taskbar tag of the GUI window, so that it is pinned and relaunched as pyrecslot."""

import os
import sys
from pathlib import Path

import pytest

from pyrecslot.gui import taskbar
from pyrecslot.gui.taskbar import (
    PID_APP_ID,
    PID_RELAUNCH_COMMAND,
    PID_RELAUNCH_ICON,
    PID_RELAUNCH_NAME,
    TaskbarIdentity,
    relaunch_command,
)


def test_all_properties_with_app_id_last() -> None:
    """Checks: TaskbarIdentity.properties with an app ID, a relaunch command and an icon.
    Expected: the relaunch command, name and icon, then the app ID last.
    Notes: Windows reads the relaunch properties only if they are set before the app ID.
    """
    identity = TaskbarIdentity(
        "pyrecslot.gui", '"C:/bin/pyrecslot-gui.exe"', "C:/x/pyrecslot.ico,0"
    )
    assert identity.properties() == [
        (PID_RELAUNCH_COMMAND, '"C:/bin/pyrecslot-gui.exe"'),
        (PID_RELAUNCH_NAME, "pyrecslot"),
        (PID_RELAUNCH_ICON, "C:/x/pyrecslot.ico,0"),
        (PID_APP_ID, "pyrecslot.gui"),
    ]


@pytest.mark.parametrize(("command", "icon"), [(None, "i.ico,0"), ('"x.exe"', None)])
def test_relaunch_properties_are_all_or_nothing(command: str | None, icon: str | None) -> None:
    """Checks: properties when either the relaunch command or the icon is missing.
    Expected: only the app ID.
    """
    assert TaskbarIdentity("pyrecslot.gui", command, icon).properties() == [
        (PID_APP_ID, "pyrecslot.gui")
    ]


def test_relaunch_command_prefers_installed_launcher() -> None:
    """Checks: relaunch_command when pyrecslot-gui.exe is on PATH.
    Expected: that launcher, in quotes.
    """
    assert relaunch_command(lambda name: f"C:/bin/{name}.exe") == '"C:/bin/pyrecslot-gui.exe"'


def test_relaunch_command_falls_back_to_running_exe(tmp_path: Path) -> None:
    """Checks: relaunch_command with no launcher on PATH, from a running pyrecslot-gui.exe.
    Expected: the running exe's full path, in quotes.
    """
    exe = tmp_path / "pyrecslot-gui.exe"
    exe.write_bytes(b"")
    assert relaunch_command(lambda name: None, str(exe)) == f'"{exe.resolve()}"'


def test_relaunch_command_of_the_installed_app(tmp_path: Path) -> None:
    """Checks: relaunch_command when the GUI was started from pyrecslot-gui.pyw, as the installer
        does.
    Expected: the Python executable followed by the script, both in quotes.
    """
    script = tmp_path / "pyrecslot-gui.pyw"
    script.write_bytes(b"")
    command = relaunch_command(lambda name: f"C:/bin/{name}.exe", str(script))
    assert command == f'"{sys.executable}" "{script.resolve()}"'


def test_relaunch_command_unknown() -> None:
    """Checks: relaunch_command with no launcher and a command line that is not a file.
    Expected: None.
    """
    assert relaunch_command(lambda name: None, "python -m pyrecslot") is None


def test_default_identity_without_icon(tmp_path: Path) -> None:
    """Checks: default_identity when the icon file is missing.
    Expected: no icon is set.
    """
    assert taskbar.default_identity(tmp_path / "missing.ico").icon is None


@pytest.mark.skipif(sys.platform != "win32", reason="Windows only")
def test_descendants_include_a_child_process() -> None:
    """Checks: descendant_pids of this process while it has a child process.
    Expected: the child's PID is in the list.
    Notes: Windows only.
    """
    import subprocess

    child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
    try:
        assert child.pid in taskbar.descendant_pids(os.getpid())
    finally:
        child.kill()
        child.wait()


@pytest.mark.skipif(sys.platform != "win32", reason="Windows only")
def test_tag_window_gives_up_when_there_is_no_window() -> None:
    """Checks: tag_window for a process tree with no window, waiting 0.3 seconds.
    Expected: False, and one log line saying the window was not found.
    Notes: Windows only.
    """
    messages: list[str] = []
    identity = TaskbarIdentity("pyrecslot.test", None, None)
    assert not taskbar.tag_window(identity, root_pid=0, wait=0.3, log=messages.append)
    assert messages == ["taskbar identity not set: the window was not found"]
