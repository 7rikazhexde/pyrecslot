"""The command line.

``main`` is what ``pyrecslot`` starts.
"""

from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command in ``argv``, or the one that pyrecslot was started with."""
    from pyrecslot.cli.app import main as run_app

    return run_app(argv)
