"""The optional GUI (``pip install pyrecslot[gui]``).

Flet is imported only when the GUI starts.
"""

import sys
from pathlib import Path

from pyrecslot.i18n import peek_language, peek_option

INSTALL_HINT = "the GUI needs the optional 'gui' dependencies: pip install \"pyrecslot[gui]\""


def peek_config(argv: list[str]) -> Path | None:
    """``--config`` from the command line of ``pyrecslot-gui``, which has no parser."""
    value = peek_option(argv, "--config")
    return Path(value) if value else None


def main(config_path: Path | None = None, language: str | None = None) -> int:
    """Open the GUI.

    ``pyrecslot-gui`` calls it without arguments, but takes ``--config`` and ``--lang``.

    Args:
        config_path: The settings to use instead of the usual ones.
        language: The language of the window.

    Returns:
        The exit code.
    """
    if language is None:
        language = peek_language(sys.argv[1:])
    if config_path is None:
        config_path = peek_config(sys.argv[1:])
    try:
        from pyrecslot.gui.app import main as run_app
    except ImportError as exc:
        if exc.name is not None and exc.name.split(".")[0] == "flet":
            print(f"error: {INSTALL_HINT}", file=sys.stderr)
            return 1
        raise
    run_app(config_path, language)
    return 0
