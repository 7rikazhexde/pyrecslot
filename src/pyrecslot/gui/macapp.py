"""The window of pyrecslot as an app of its own on a Mac, with its name and icon.

The window is drawn by the Flet app, so the Dock and the menu bar show the name and the icon
of Flet. macOS takes both from the app itself. So pyrecslot copies the Flet app into the folder
for caches, changes them there, and lets Flet open the copy. The original stays as it is, and
a copy takes no space of its own on a Mac's disk.
"""

import contextlib
import hashlib
import os
import plistlib
import shutil
import subprocess
import tempfile
from pathlib import Path

VIEW_VARIABLE = "FLET_VIEW_PATH"  # where Flet looks for its app first
APP = "pyrecslot.app"
ICON_NAME = "pyrecslot.icns"
INFO = {
    "CFBundleIdentifier": "io.github.7rikazhexde.pyrecslot",
    "CFBundleName": "pyrecslot",
    "CFBundleDisplayName": "pyrecslot",
    "CFBundleIconFile": ICON_NAME,
}
ICON_IN_CATALOG = "CFBundleIconName"  # the icon of Flet, which would win
TOOL_TIMEOUT = 60.0


def named_app(original: Path, icon: Path, cache: Path) -> Path:
    """The folder with pyrecslot's copy of ``original``, which is made if it is not there yet.

    Args:
        original: The Flet app.
        icon: The icon for the copy.
        cache: The folder for caches.

    Raises:
        OSError: The copy cannot be made.
        subprocess.SubprocessError: A tool of macOS failed.
    """
    info_file = original / "Contents" / "Info.plist"
    # Another Flet, icon or name gives another folder, so an old copy is never used.
    parts = (str(original).encode(), info_file.read_bytes(), icon.read_bytes(), repr(INFO).encode())
    folder = cache / f"window-{hashlib.sha256(b'|'.join(parts)).hexdigest()[:12]}"
    if (folder / APP).is_dir():
        return folder
    cache.mkdir(parents=True, exist_ok=True)
    making = Path(tempfile.mkdtemp(prefix="making-", dir=cache))
    try:
        app = making / APP
        _tool("/bin/cp", "-Rc", str(original), str(app))
        contents = app / "Contents"
        shutil.copyfile(icon, contents / "Resources" / ICON_NAME)
        info = plistlib.loads(info_file.read_bytes())
        info.pop(ICON_IN_CATALOG, None)
        (contents / "Info.plist").write_bytes(plistlib.dumps({**info, **INFO}))
        # The name and the icon are part of what is signed; macOS opens no app that differs.
        _tool(
            *("/usr/bin/codesign", "--force", "--sign", "-"),
            *("--preserve-metadata=entitlements", str(app)),
        )
        with contextlib.suppress(OSError):  # another pyrecslot was faster
            making.rename(folder)
    finally:
        shutil.rmtree(making, ignore_errors=True)
    if not (folder / APP).is_dir():
        raise FileNotFoundError(folder / APP)
    return folder


def _tool(*command: str) -> None:
    """Run a tool of macOS.

    Raises:
        OSError: It cannot be started.
        subprocess.SubprocessError: It failed or took too long.
    """
    subprocess.run(command, check=True, capture_output=True, timeout=TOOL_TIMEOUT)


def use_named_app(icon: Path, cache: Path) -> None:
    """Let Flet open pyrecslot's copy of its app. If that fails, the window is that of Flet."""
    if os.environ.get(VIEW_VARIABLE):
        return
    import flet_desktop

    with contextlib.suppress(OSError, subprocess.SubprocessError, ValueError):
        original = flet_desktop.find_macos_app_bundle(flet_desktop.ensure_client_cached())
        if original is not None:
            os.environ[VIEW_VARIABLE] = str(named_app(Path(original), icon, cache))
