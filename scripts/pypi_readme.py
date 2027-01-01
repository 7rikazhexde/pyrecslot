"""Turn README.md into the project page of PyPI, which cannot play a video.

Run by installer.yml right before the Python packages are built. It changes README.md in the
checkout of the runner only. README.md holds both versions of the part that differs:

    <!-- begin: github -->
    The player of GitHub. It is removed here.
    <!-- end: github -->
    <!-- begin: pypi
    The picture for PyPI, hidden in a comment. It is shown here.
    end: pypi -->
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GITHUB = re.compile(r"<!-- begin: github -->\n.*?<!-- end: github -->\n", re.DOTALL)
PYPI = re.compile(r"<!-- begin: pypi\n(.*?)end: pypi -->\n", re.DOTALL)


def pypi_readme(text: str) -> str:
    """The README with the part for PyPI in place of the part for GitHub."""
    for name, pattern in (("github", GITHUB), ("pypi", PYPI)):
        if len(pattern.findall(text)) != 1:
            raise ValueError(f"README.md needs exactly one part for {name}")
    return PYPI.sub(lambda part: part[1], GITHUB.sub("", text))


def main() -> int:
    """Rewrite README.md and return the exit code."""
    readme = ROOT / "README.md"
    try:
        text = pypi_readme(readme.read_text(encoding="utf-8"))
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    readme.write_text(text, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
