"""pyrecslot in the folder for applications of a Mac: ``pyrecslot app install`` and ``uninstall``.

A small app starts the installed ``pyrecslot-gui``. pyrecslot itself stays where uv or pip put it,
so an update of pyrecslot does not touch the app. That matters: macOS ties the permission to record
the screen to the exact contents of an app that nobody signed, and asks again after any change.

The app is an AppleScript that every Mac can compile. A shell script would not do: macOS would
then give the permission to Python and not to pyrecslot.
"""

import contextlib
import hashlib
import importlib.util
import os
import plistlib
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Sequence
from pathlib import Path

from pyrecslot.gui.macapp import APP, ICON_IN_CATALOG, ICON_NAME
from pyrecslot.gui.macapp import INFO as WINDOW_INFO
from pyrecslot.i18n import catalog, t
from pyrecslot.processes import process_table

ICON = Path(__file__).parent / "assets" / ICON_NAME
IDENTIFIER = f"{WINDOW_INFO['CFBundleIdentifier']}.launcher"
CONTENTS_KEY = "PyrecslotContents"  # tells whether an app is the one that would be made now
INFO = {
    **WINDOW_INFO,
    "CFBundleIdentifier": IDENTIFIER,
    "LSUIElement": True,  # only the window is in the Dock, not this app too
}
# An app that is not started from a terminal has only the folders of macOS on its PATH.
# These are where Homebrew puts ffmpeg.
TOOL_FOLDERS = ("/opt/homebrew/bin", "/usr/local/bin")
TOOL_TIMEOUT = 60.0
# The window has a process of its own that is no child of pyrecslot-gui. The two talk through a
# socket of pyrecslot-gui, whose path is the first argument of the window. Going by the time or the
# name instead could close a window that was opened from a terminal.
SCRIPT = """use framework "AppKit"
use scripting additions
property gui : ""

on alive()
	if gui is "" then return false
	try
		do shell script "/bin/kill -0 " & gui
		return true
	on error
		return false
	end try
end alive

on pyrecslotWindow()
	try
		set number_ to do shell script "/usr/sbin/lsof -a -U -Fn -p " & gui & ¬
			" | /usr/bin/grep '^n/' | /usr/bin/cut -c2- | /usr/bin/sort -u | " & ¬
			"while read -r socket; do /usr/bin/pgrep -f '/MacOS/Flet '$socket' '; done | " & ¬
			"/usr/bin/head -1"
		return current application's NSRunningApplication's ¬
			runningApplicationWithProcessIdentifier:(number_ as integer)
	on error
		return missing value
	end try
end pyrecslotWindow

on start()
	set program to {program}
	try
		do shell script "test -x " & quoted form of program
	on error
		set message_ to {missing_en}
		if user locale of (system info) starts with "ja" then set message_ to {missing_ja}
		activate
		display alert "pyrecslot" message message_ as critical
		set gui to ""
		quit
		return
	end try
	set gui to do shell script "cd; PATH=" & quoted form of {folders} & ":$PATH; export PATH; " & ¬
		quoted form of program & " </dev/null >/dev/null 2>&1 & echo $!"
end start

on run
	start()
end run

on idle
	if not alive() then quit
	return 3
end idle

on reopen
	if not alive() then
		start()
		return
	end if
	set window_ to pyrecslotWindow()
	if window_ is not missing value then window_'s activateWithOptions:3
end reopen

on quit
	-- macOS ends this app after the user allowed it to record, and starts it again.
	if alive() then
		set window_ to pyrecslotWindow()
		if window_ is not missing value then window_'s terminate()
	end if
	continue quit
end quit
"""


class AppError(ValueError):
    """The app cannot be made or removed."""


def folders() -> tuple[Path, Path]:
    """Where apps are: those of all users, and those of this user."""
    return Path("/Applications"), Path.home() / "Applications"


def gui_program() -> Path:
    """The ``pyrecslot-gui`` that belongs to this pyrecslot, by a path that an update keeps.

    Raises:
        AppError: There is none, or it could not open a window.
    """
    if importlib.util.find_spec("flet") is None:
        raise AppError(t("cli.app.no_gui"))
    # Next to the command as it was called: uv has a link there, and may move what it leads to.
    called = Path(sys.argv[0]).absolute().parent
    for folder in (called, Path(sys.executable).parent):
        program = folder / "pyrecslot-gui"
        if os.access(program, os.X_OK):
            return program
    raise AppError(t("cli.app.no_gui"))


def _text(value: str) -> str:
    """``value`` as a text of AppleScript."""
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _script(program: Path) -> str:
    """The script of the app that starts ``program``."""
    values = {
        "program": str(program),
        "folders": ":".join(TOOL_FOLDERS),
        "missing_en": catalog("en")["cli.app.program_missing"],
        "missing_ja": catalog("ja")["cli.app.program_missing"],
    }
    script = SCRIPT
    for name, value in values.items():
        script = script.replace("{" + name + "}", _text(value))
    return script


def _info(app: Path) -> dict[str, object]:
    """The settings of an app; empty if they cannot be read."""
    try:
        return plistlib.loads((app / "Contents" / "Info.plist").read_bytes())
    except (OSError, ValueError, plistlib.InvalidFileException):
        return {}


def _is_ours(app: Path) -> bool:
    """Whether ``app`` was made here."""
    return not app.is_symlink() and _info(app).get("CFBundleIdentifier") == IDENTIFIER


def _check_closed(app: Path) -> None:
    """Make sure that ``app`` is not open.

    Raises:
        AppError: It is.
    """
    inside = f"{app}/"
    if any(name.startswith(inside) for _, name in process_table().values()):
        raise AppError(t("cli.app.running"))


def installed(places: Sequence[Path]) -> list[Path]:
    """The apps in ``places`` that were made here."""
    return [folder / APP for folder in places if _is_ours(folder / APP)]


def install(program: Path, places: Sequence[Path]) -> tuple[Path, bool]:
    """Put the app that starts ``program`` into the first of ``places`` that can be written to.

    Args:
        program: The ``pyrecslot-gui`` to start.
        places: The folders for apps. The last one is made if it is needed.

    Returns:
        The app, and whether it was made now: one that is as it should be stays, and with it the
        permission to record. For a new one macOS asks again.

    Raises:
        AppError: There is another app of this name, it is open, or a tool of macOS failed.
        OSError: The folder cannot be written to.
    """
    script = _script(program)
    parts = (script.encode(), repr(sorted(INFO.items())).encode(), ICON.read_bytes())
    contents = hashlib.sha256(b"\0".join(parts)).hexdigest()
    there = installed(places)
    if there:
        app = there[0]
        if _info(app).get(CONTENTS_KEY) == contents and _is_whole(app):
            return app, False
        _check_closed(app)
    else:
        folder = next((place for place in places if os.access(place, os.W_OK)), places[-1])
        folder.mkdir(parents=True, exist_ok=True)
        app = folder / APP
        if app.exists() or app.is_symlink():
            raise AppError(t("cli.app.other", path=app))
    with tempfile.TemporaryDirectory(prefix=".pyrecslot-", dir=app.parent) as making:
        new = Path(making) / APP
        _make(new, script, contents)
        if there:
            app.rename(Path(making) / "old.app")
        new.rename(app)
    if there:
        _forget_permission()
    return app, True


def _make(app: Path, script: str, contents: str) -> None:
    """Make the app at ``app``.

    Args:
        app: Where it is made.
        script: What it does.
        contents: What to write down as ``CONTENTS_KEY``.
    """
    source = app.with_suffix(".applescript")
    source.write_text(script, encoding="utf-8")
    _tool("/usr/bin/osacompile", "-s", "-o", str(app), str(source))
    inside = app / "Contents"
    resources = inside / "Resources"
    for icon in ("applet.icns", "Assets.car"):
        (resources / icon).unlink(missing_ok=True)
    shutil.copyfile(ICON, resources / ICON_NAME)
    # An app writes its variables into its script when it ends, which would break the signature.
    (resources / "Scripts" / "main.scpt").chmod(0o444)
    info = _info(app)
    info.pop(ICON_IN_CATALOG, None)
    (inside / "Info.plist").write_bytes(plistlib.dumps({**info, **INFO, CONTENTS_KEY: contents}))
    _tool("/usr/bin/codesign", "--force", "--sign", "-", str(app))


def _is_whole(app: Path) -> bool:
    """Whether nothing in ``app`` was changed since it was signed."""
    with contextlib.suppress(AppError):
        _tool("/usr/bin/codesign", "--verify", "--strict", str(app))
        return True
    return False


def _tool(*command: str) -> None:
    """Run a tool of macOS.

    Raises:
        AppError: It failed.
    """
    try:
        subprocess.run(command, check=True, capture_output=True, timeout=TOOL_TIMEOUT)
    except (OSError, subprocess.SubprocessError) as exc:
        raise AppError(t("cli.app.failed", tool=Path(command[0]).name)) from exc


def uninstall(places: Sequence[Path]) -> list[Path]:
    """Remove the apps in ``places`` that were made here.

    Returns:
        What was removed.

    Raises:
        AppError: One of them is open.
        OSError: One cannot be removed.
    """
    apps = installed(places)
    for app in apps:
        _check_closed(app)
    for app in apps:
        shutil.rmtree(app)
    if apps:
        _forget_permission()
    return apps


def _forget_permission() -> None:
    """Take back the permission to record that the app had, and only that of this app.

    It was for the old contents. The settings of macOS would go on to show it as given, while the
    new app may not record and the user cannot find out why.
    """
    with contextlib.suppress(AppError):
        _tool("/usr/bin/tccutil", "reset", "ScreenCapture", IDENTIFIER)
