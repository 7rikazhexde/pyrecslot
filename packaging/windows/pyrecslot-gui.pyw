"""Starts the GUI of the installed app (see build.py). Run by python\\pythonw.exe."""

import ctypes
import os
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent

# Setup and the uninstaller look for this mutex (AppMutex in pyrecslot.iss) and ask to close
# pyrecslot first. Windows releases it when the process ends.
mutex = ctypes.WinDLL("kernel32").CreateMutexW(None, False, "pyrecslot.gui")

# Use the bundled client instead of downloading one into the user's profile.
os.environ["FLET_VIEW_PATH"] = str(APP / "flet")

from pyrecslot.gui import main  # noqa: E402

sys.exit(main())
