"""The optional GUI (``pip install pyrecslot[gui]``).

Flet is imported only when the GUI starts.
"""

import sys
from pathlib import Path

from pyrecslot.i18n import peek_language

INSTALL_HINT = "the GUI needs the optional 'gui' dependencies: pip install \"pyrecslot[gui]\""


def main(config_path: Path | None = None, language: str | None = None) -> int:
    """Open the GUI.

    ``pyrecslot-gui`` calls it without arguments, but takes ``--lang``.

    Args:
        config_path: The settings to use instead of the usual ones.
        language: The language of the window.

    Returns:
        The exit code.
    """
    if language is None:
        language = peek_language(sys.argv[1:])
    try:
        from pyrecslot.gui.app import main as run_app
    except ImportError as exc:
        if exc.name is not None and exc.name.split(".")[0] == "flet":
            print(f"error: {INSTALL_HINT}", file=sys.stderr)
            return 1
        raise
    run_app(config_path, language)
    return 0
