"""Tests for the license pages of the installer, and the modules that pyrecslot starts by name."""

import re
from importlib.util import find_spec
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[2]


@pytest.mark.parametrize("language", ["en", "ja"])
def test_the_license_page_ends_with_the_license_itself(language: str) -> None:
    """Checks: packaging/windows/LICENSE.{en,ja}.txt, for each language.
    Expected: the page starts with a UTF-8 BOM and ends with the text of LICENSE.
    Notes: without the BOM, Inno Setup shows the Japanese text garbled.
    """
    page = (ROOT / "packaging" / "windows" / f"LICENSE.{language}.txt").read_bytes()
    assert page.startswith(b"\xef\xbb\xbf")  # without the BOM, Inno Setup shows garbled text
    original = (ROOT / "LICENSE").read_text(encoding="utf-8").strip()
    assert page.decode("utf-8-sig").replace("\r\n", "\n").strip().endswith(original)


def test_modules_started_by_name_exist() -> None:
    """Checks: every "-m", "pyrecslot..." in the sources, which starts a process of its own.
    Expected: the ScreenCaptureKit helper and the one that mutes a Mac, and both modules exist.
    Notes: the other tests start stand-ins, so they do not notice a module that was moved.
    """
    names = {
        name
        for path in (ROOT / "src" / "pyrecslot").rglob("*.py")
        for name in re.findall(r'"-m", "(pyrecslot[a-z.]*)"', path.read_text(encoding="utf-8"))
    }
    assert names == {"pyrecslot.recording.macmute", "pyrecslot.recording.sckhelper"}
    assert all(find_spec(name) for name in names)
