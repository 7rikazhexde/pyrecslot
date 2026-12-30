"""What the terminal that pyrecslot writes to understands."""

import os
import sys
from typing import TextIO


def positions_work(stream: TextIO | None = None) -> bool:
    """Whether text can be put at a place on the screen, not only one after the other.

    Args:
        stream: Where the text goes; None for stdout. It must be a terminal that knows control
            sequences.
    """
    out = stream or sys.stdout
    try:
        if not out.isatty() or os.environ.get("TERM") == "dumb":
            return False
        return sys.platform != "win32" or _allow_sequences(out.fileno())
    except (AttributeError, ValueError, OSError):
        return False


def _allow_sequences(fd: int) -> bool:
    """Ask the console of Windows to understand control sequences.

    The older console of Windows understands them only when asked to.

    Returns:
        Whether it does now.
    """
    if sys.platform != "win32":
        return True
    import ctypes
    import msvcrt
    from ctypes import wintypes

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.GetConsoleMode.argtypes = (wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD))
    kernel32.SetConsoleMode.argtypes = (wintypes.HANDLE, wintypes.DWORD)
    handle, mode = msvcrt.get_osfhandle(fd), wintypes.DWORD()
    if not kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
        return False
    return bool(kernel32.SetConsoleMode(handle, mode.value | 0x4))
