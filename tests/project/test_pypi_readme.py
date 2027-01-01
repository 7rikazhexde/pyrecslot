"""Tests for the script that turns README.md into the project page of PyPI.

The script is loaded from scripts/ by path.
"""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[2]
_spec = importlib.util.spec_from_file_location("pypi_readme", ROOT / "scripts" / "pypi_readme.py")
assert _spec and _spec.loader
pypi_readme = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pypi_readme)

GITHUB = "<!-- begin: github -->\nplayer\n<!-- end: github -->\n"
PYPI = "<!-- begin: pypi\npicture\nend: pypi -->\n"


def test_the_picture_takes_the_place_of_the_player() -> None:
    """Checks: a README with one part for GitHub and one for PyPI.
    Expected: the picture is shown, the player and the markers are gone, the rest is the same.
    """
    text = pypi_readme.pypi_readme(f"before\n\n{GITHUB}{PYPI}\nafter\n")
    assert text == "before\n\npicture\n\nafter\n"


@pytest.mark.parametrize("text", ["", GITHUB, PYPI, GITHUB + PYPI + PYPI])
def test_a_missing_or_repeated_part_is_an_error(text: str) -> None:
    """Checks: a README without one of the parts, or with a part twice.
    Expected: an error, so that the packages are not built with a wrong page.
    """
    with pytest.raises(ValueError, match="exactly one part"):
        pypi_readme.pypi_readme(text)


def test_the_readme_of_the_repository_can_be_turned() -> None:
    """Checks: README.md of this repository.
    Expected: the page for PyPI has the picture and no address of a GitHub attachment.
    Notes: PyPI shows such an address as a plain link.
    """
    text = pypi_readme.pypi_readme((ROOT / "README.md").read_text(encoding="utf-8"))
    assert "demo-en.webp" in text
    assert "user-attachments" not in text
