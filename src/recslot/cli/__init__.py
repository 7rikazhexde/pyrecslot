"""The command line.

``main`` is what ``recslot`` starts.
"""

from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command in ``argv``, or the one that recslot was started with."""
    from recslot.cli.app import main as run_app

    return run_app(argv)
