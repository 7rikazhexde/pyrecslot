"""The optional GUI (``pip install pyrecslot[gui]``).

Flet is imported only when the GUI starts.
"""

import sys
from pathlib import Path

INSTALL_HINT = "the GUI needs the optional 'gui' dependencies: pip install \"pyrecslot[gui]\""


def main() -> int:
    """Run ``pyrecslot-gui``: read its options and open the GUI.

    ``--version``, ``--help`` and a mistake in the options end the program before a window opens.

    Returns:
        The exit code.
    """
    from pyrecslot.cli.app import parse_gui_options

    options = parse_gui_options(sys.argv[1:])
    return open_gui(options.config, options.lang)


def open_gui(config_path: Path | None = None, language: str | None = None) -> int:
    """Open the GUI.

    Args:
        config_path: The settings to use instead of the usual ones.
        language: The language of the window.

    Returns:
        The exit code.
    """
    try:
        from pyrecslot.gui.app import main as run_app
    except ImportError as exc:
        if exc.name is not None and exc.name.split(".")[0] == "flet":
            print(f"error: {INSTALL_HINT}", file=sys.stderr)
            return 1
        raise
    run_app(config_path, language)
    return 0
