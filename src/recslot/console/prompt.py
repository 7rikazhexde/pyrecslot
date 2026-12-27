"""Yes/no confirmation with a timeout that can also be aborted by a stop request."""

import sys
import time
from collections.abc import Callable
from enum import Enum
from typing import Protocol, TextIO


class Answer(Enum):
    """The answer to a yes/no question."""

    YES = "yes"
    NO = "no"
    TIMEOUT = "timeout"
    ABORTED = "aborted"


class Prompter(Protocol):
    """Asks yes/no questions."""

    @property
    def interactive(self) -> bool:
        """Whether there is somebody who could answer."""
        ...

    def confirm(self, message: str, timeout: float, should_abort: Callable[[], bool]) -> Answer:
        """Ask, and wait for the answer.

        Args:
            message: The question.
            timeout: How many seconds to wait.
            should_abort: Tells whether to give up earlier.
        """
        ...


def _is_windows_console(fd: int) -> bool:
    """Whether ``fd`` is a real console input handle.

    isatty() is also true for the NUL device (e.g. ``< NUL``), which must count as
    non-interactive; GetConsoleMode succeeds only on console handles.
    """
    import ctypes
    import msvcrt
    from ctypes import wintypes

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.GetConsoleMode.argtypes = (wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD))
    kernel32.GetConsoleMode.restype = wintypes.BOOL
    mode = wintypes.DWORD()
    return bool(kernel32.GetConsoleMode(msvcrt.get_osfhandle(fd), ctypes.byref(mode)))


def interpret(answer: str) -> Answer:
    """YES for "y" or "yes", in any letter case; NO for everything else."""
    return Answer.YES if answer.strip().lower() in {"y", "yes"} else Answer.NO


class ConsolePrompter:
    """Asks in the terminal."""

    POLL_INTERVAL = 0.1

    def __init__(self, stdin: TextIO | None = None, stream: TextIO | None = None) -> None:
        """Use the given streams, or stdin and stdout."""
        self._stdin = stdin if stdin is not None else sys.stdin
        self._stream = stream if stream is not None else sys.stdout

    @property
    def interactive(self) -> bool:
        """Whether the input is a terminal, so that somebody could answer."""
        try:
            if not self._stdin.isatty():
                return False
            if sys.platform == "win32":
                return _is_windows_console(self._stdin.fileno())
            return True
        except (AttributeError, ValueError, OSError):
            return False

    def confirm(self, message: str, timeout: float, should_abort: Callable[[], bool]) -> Answer:
        """Ask in the terminal, and wait for a line.

        Args:
            message: The question.
            timeout: How many seconds to wait.
            should_abort: Tells whether to give up earlier.
        """
        self._stream.write(message)
        self._stream.flush()
        if sys.platform == "win32":
            result = self._read_windows(timeout, should_abort)
        else:
            result = self._read_posix(timeout, should_abort)
        if isinstance(result, Answer):
            self._stream.write("\n")
            self._stream.flush()
            return result
        return interpret(result)

    def _read_windows(self, timeout: float, should_abort: Callable[[], bool]) -> str | Answer:
        """Read a line on Windows; TIMEOUT or ABORTED if none came."""
        import msvcrt

        # Discard keys typed while waiting for the start time, so that a stray
        # earlier "y" or Enter is not taken as the answer.
        while msvcrt.kbhit():
            msvcrt.getwch()
        deadline = time.monotonic() + timeout
        buffer: list[str] = []
        while True:
            # msvcrt has no blocking read with a timeout, so poll the console.
            while msvcrt.kbhit():
                char = msvcrt.getwch()
                if char in ("\r", "\n"):
                    msvcrt.putwch("\n")
                    return "".join(buffer)
                if char == "\x03":
                    raise KeyboardInterrupt
                if char == "\x08":
                    if buffer:
                        buffer.pop()
                        for c in ("\b", " ", "\b"):
                            msvcrt.putwch(c)
                    continue
                if char in ("\x00", "\xe0"):
                    msvcrt.getwch()  # discard the second half of a special key
                    continue
                buffer.append(char)
                msvcrt.putwch(char)
            if should_abort():
                return Answer.ABORTED
            if time.monotonic() >= deadline:
                return Answer.TIMEOUT
            time.sleep(self.POLL_INTERVAL)

    def _read_posix(self, timeout: float, should_abort: Callable[[], bool]) -> str | Answer:
        """Read a line on macOS or Linux; TIMEOUT or ABORTED if none came."""
        import select

        deadline = time.monotonic() + timeout
        while True:
            ready, _, _ = select.select([self._stdin], [], [], self.POLL_INTERVAL)
            if ready:
                return self._stdin.readline()
            if should_abort():
                return Answer.ABORTED
            if time.monotonic() >= deadline:
                return Answer.TIMEOUT
