"""Tests for the copy of the Flet app with pyrecslot's name and icon.

It is made from a small made up app.
"""

import plistlib
import subprocess
import sys
from pathlib import Path

import pytest

from pyrecslot.gui import macapp

ICNS = Path(macapp.__file__).parent / "assets" / "pyrecslot.icns"


@pytest.fixture
def flet(tmp_path: Path) -> Path:
    """A small app that stands in for that of Flet."""
    app = tmp_path / "Flet.app"
    (app / "Contents" / "MacOS").mkdir(parents=True)
    (app / "Contents" / "Resources").mkdir()
    (app / "Contents" / "MacOS" / "Flet").write_bytes(Path("/usr/bin/true").read_bytes())
    (app / "Contents" / "MacOS" / "Flet").chmod(0o755)
    info = {
        "CFBundleName": "Flet",
        "CFBundleExecutable": "Flet",
        "CFBundleIdentifier": "com.example.flet",
        "CFBundleIconName": "AppIcon",
        "CFBundlePackageType": "APPL",
    }
    (app / "Contents" / "Info.plist").write_bytes(plistlib.dumps(info))
    return app


@pytest.mark.skipif(sys.platform != "darwin", reason="needs the tools of macOS")
class TestCopy:
    """The copy of the Flet app."""

    def test_name_and_icon(self, flet: Path, tmp_path: Path) -> None:
        """Checks: a copy, asked for twice.
        Expected: it has pyrecslot's name and icon and a valid signature; the original keeps its
            own, and the second time nothing is made again.
        """
        cache = tmp_path / "cache"
        folder = macapp.named_app(flet, ICNS, cache)
        contents = folder / macapp.APP / "Contents"
        info = plistlib.loads((contents / "Info.plist").read_bytes())
        assert info["CFBundleName"] == "pyrecslot" and info["CFBundleExecutable"] == "Flet"
        assert "CFBundleIconName" not in info
        icon = contents / "Resources" / info["CFBundleIconFile"]
        assert icon.read_bytes() == ICNS.read_bytes()
        subprocess.run(["/usr/bin/codesign", "--verify", str(folder / macapp.APP)], check=True)
        assert plistlib.loads((flet / "Contents" / "Info.plist").read_bytes())["CFBundleName"] == (
            "Flet"
        )
        made = contents.stat().st_mtime_ns
        assert macapp.named_app(flet, ICNS, cache) == folder
        assert contents.stat().st_mtime_ns == made
        assert [path.name for path in cache.iterdir()] == [folder.name]

    def test_nothing_is_left_after_a_failure(
        self, flet: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Checks: signing fails.
        Expected: an error, and no half made app that would be used the next time.
        """

        def broken(*command: str) -> None:
            """Stand in for a tool that fails."""
            raise subprocess.CalledProcessError(1, command)

        monkeypatch.setattr(macapp, "_tool", broken)
        with pytest.raises(subprocess.SubprocessError):
            macapp.named_app(flet, ICNS, tmp_path / "cache")
        assert list((tmp_path / "cache").iterdir()) == []


def test_the_icon_is_there() -> None:
    """Checks: the icon file in the package.
    Expected: an icon of macOS.
    """
    assert ICNS.read_bytes()[:4] == b"icns"
