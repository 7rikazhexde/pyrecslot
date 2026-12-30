"""The dialogs of Linux for choosing a file or a folder.

They belong to the desktop, which shows them over D-Bus. A system without a desktop, such as
Ubuntu in WSL, lacks them until the packages are installed.
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable, Sequence
from typing import Any

# The names in the errors of D-Bus; SocketException: no D-Bus runs at all.
_MISSING = ("org.freedesktop.portal", "ServiceUnknown", "UnknownInterface", "SocketException")


class LinuxPicker:
    """Chooses files with the dialogs of the desktop."""

    def __init__(self, picker: Any, missing: Callable[[], None]) -> None:
        """Set up the dialogs.

        Args:
            picker: The one of Flet.
            missing: Called where the desktop has no dialogs.
        """
        self._picker = picker
        self._missing = missing

    async def get_directory_path(self, **options: Any) -> str | None:
        """Have the user choose a folder; None if they chose none."""
        return await self._ask(self._picker.get_directory_path(**options))

    async def pick_files(self, **options: Any) -> Sequence[Any]:
        """Have the user choose files; empty if they chose none."""
        return await self._ask(self._picker.pick_files(**options)) or []

    async def _ask(self, dialog: Awaitable[Any]) -> Any:
        """Wait for the answer of a dialog; None if the desktop has no dialogs."""
        try:
            return await dialog
        except Exception as exc:  # Flet has no type of its own for what its program reports
            if not any(name in str(exc) for name in _MISSING):
                raise
            self._missing()
            return None
