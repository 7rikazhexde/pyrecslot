"""The help of the command line, also in Japanese.

argparse counts each character as one column, but a terminal gives a Japanese one two. Long
lines then run over the edge and go on at the very left, outside their column.
"""

import argparse
import re
import sys
import textwrap
from typing import IO, NoReturn

from pyrecslot.i18n import t
from pyrecslot.recording.windowchoice import width_of

# A word of narrow characters, a gap, or one wide character. Closing marks stay with what is
# before them and opening ones with what follows, as no line begins or ends with them.
_OPENING = "（「『"
_CLOSING = "、。）」』ー？ぁぃぅぇぉっゃゅょァィゥェォッャュョ"
_PIECE = re.compile(rf"\s+|[{_OPENING}]*(?:[!-~]+|[^\s!-~])[{_CLOSING}]*")


def wrap(text: str, width: int) -> list[str]:
    """``text`` in lines of at most ``width`` columns."""
    text = " ".join(text.split())
    if width_of(text) == len(text):  # nothing wide: as argparse does it
        return textwrap.wrap(text, width)
    lines = [""]
    for piece in _PIECE.findall(text):
        if lines[-1] and width_of(lines[-1] + piece.rstrip()) > width:
            lines.append("")
        lines[-1] += piece if lines[-1] else piece.lstrip()
    return [line.rstrip() for line in lines if line.strip()]


class HelpFormatter(argparse.HelpFormatter):
    """Breaks the lines of the help by the width of the characters."""

    def _split_lines(self, text: str, width: int) -> list[str]:
        """Break the help text of one argument."""
        return wrap(text, width)

    def _fill_text(self, text: str, width: int, indent: str) -> str:
        """Break a description, and indent it."""
        return "\n".join(indent + line for line in wrap(text, width - len(indent)))


class Parser(argparse.ArgumentParser):
    """The parser of the command line, with this help.

    Its subcommands are of this class too, as argparse makes them like their parent.
    """

    def __init__(self, **kwargs: object) -> None:
        """Make a parser whose ``--help`` is translated too."""
        kwargs.setdefault("formatter_class", HelpFormatter)
        super().__init__(**{**kwargs, "add_help": False})  # type: ignore[arg-type]
        self.add_argument("-h", "--help", action="help", help=t("cli.help.help"))


def show_message(text: str, error: bool) -> None:
    """Show ``text`` in a message box of Windows, and wait until it is closed."""
    if sys.platform == "win32":
        import ctypes

        icon = 0x30 if error else 0x40  # MB_ICONWARNING, MB_ICONINFORMATION
        foreground = 0x10000  # MB_SETFOREGROUND
        ctypes.windll.user32.MessageBoxW(None, text, "pyrecslot", icon | foreground)


class GuiParser(Parser):
    """The parser of ``pyrecslot-gui``.

    On Windows a GUI program has no connection to the terminal it was started from: Python sets
    ``sys.stdout`` and ``sys.stderr`` to None, and what argparse prints is lost. A message box
    shows it then.
    """

    _failed = False

    def _print_message(self, message: str, file: IO[str] | None = None) -> None:
        """Print a text of argparse, or show it in a message box."""
        if message and file is None and sys.stderr is None:
            show_message(message.strip(), self._failed)
        else:
            super()._print_message(message, file)

    def error(self, message: str) -> NoReturn:
        """End with a warning that names the mistake and how to get the help."""
        self._failed = True
        hint = t("cli.gui.hint", command=f"{self.prog} --help")
        self.exit(2, f"{t('cli.error.prefix', error=message)}\n{hint}\n")
