"""Tests for pyrecslot in the folder for applications of a Mac.

They cover the app that is made, when it is made again, what is never touched, and the commands.
Nothing is opened, and the real folders for applications are not used.
"""

import importlib.util
import os
import plistlib
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from pyrecslot.cli.app import main
from pyrecslot.gui import macinstall
from pyrecslot.gui.macinstall import AppError

needs_mac = pytest.mark.skipif(sys.platform != "darwin", reason="needs the tools of macOS")


@pytest.fixture
def places(tmp_path: Path) -> tuple[Path, Path]:
    """Stand-ins for the folder of all users, which exists, and that of the user."""
    (tmp_path / "all").mkdir()
    return tmp_path / "all", tmp_path / "user"


@pytest.fixture
def program(tmp_path: Path) -> Path:
    """A pyrecslot-gui whose path is hard to quote."""
    if sys.platform == "win32":
        pytest.skip("Windows has no such paths, and pyrecslot app is not for it")
    path = tmp_path / 'it\'s "a" \\ & $HOME 録画' / "pyrecslot-gui"
    path.parent.mkdir()
    path.touch(mode=0o755)
    return path


@pytest.fixture
def tools(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """Stand in for the tools of macOS; the names of those that were run."""
    run: list[str] = []

    def tool(*command: str) -> None:
        """Make the parts of an app that osacompile makes."""
        run.append(Path(command[0]).name)
        if run[-1] == "osacompile":
            resources = Path(command[3]) / "Contents" / "Resources"
            (resources / "Scripts").mkdir(parents=True)
            (resources / "Scripts" / "main.scpt").write_bytes(Path(command[4]).read_bytes())
            info = {"CFBundleExecutable": "applet", "CFBundleIconName": "applet"}
            (resources.parent / "Info.plist").write_bytes(plistlib.dumps(info))

    monkeypatch.setattr(macinstall, "_tool", tool)
    return run


def other_app(folder: Path) -> Path:
    """Another app of the same name in ``folder``."""
    contents = folder / macinstall.APP / "Contents"
    contents.mkdir(parents=True)
    info = {"CFBundleIdentifier": "com.example.pyrecslot"}
    (contents / "Info.plist").write_bytes(plistlib.dumps(info))
    return contents.parent


@needs_mac
def test_the_app(places: tuple[Path, Path], program: Path) -> None:
    """Checks: the app that the tools of macOS make, for a path that is hard to quote.
    Expected: pyrecslot's name and icon, no icon in the Dock, a valid signature, a script that names
        the program and cannot be written to; nothing else is left in the folder.
    """
    app, made = macinstall.install(program, places)
    assert made and app == places[0] / "pyrecslot.app"
    info = plistlib.loads((app / "Contents" / "Info.plist").read_bytes())
    assert info["CFBundleName"] == "pyrecslot" and info["LSUIElement"] is True
    assert "CFBundleIconName" not in info
    resources = app / "Contents" / "Resources"
    assert (resources / info["CFBundleIconFile"]).read_bytes() == macinstall.ICON.read_bytes()
    subprocess.run(["/usr/bin/codesign", "--verify", "--strict", str(app)], check=True)
    script = resources / "Scripts" / "main.scpt"
    assert not script.stat().st_mode & 0o222
    text = subprocess.run(["/usr/bin/osadecompile", str(script)], capture_output=True, check=True)
    assert macinstall._text(str(program)) in text.stdout.decode()
    assert os.listdir(places[0]) == ["pyrecslot.app"]


def test_the_same_app_stays(
    places: tuple[Path, Path], program: Path, tools: list[str], tmp_path: Path
) -> None:
    """Checks: install twice, then for another program, then uninstall.
    Expected: the second time nothing is made and the permission stays; then the app is replaced,
        and the permission of the old one is taken back, as after uninstall.
    """
    app, made = macinstall.install(program, places)
    before = app.stat().st_ino
    assert made
    assert macinstall.install(program, places) == (app, False)
    assert app.stat().st_ino == before and "tccutil" not in tools
    assert macinstall.install(tmp_path / "pyrecslot-gui", places) == (app, True)
    assert app.stat().st_ino != before and os.listdir(places[0]) == ["pyrecslot.app"]
    assert tools.count("osacompile") == 2 and tools.count("tccutil") == 1
    macinstall.uninstall(places)
    assert tools.count("tccutil") == 2


def test_a_changed_app_is_made_again(
    places: tuple[Path, Path], program: Path, tools: list[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Checks: install when the signature of the app there is broken.
    Expected: it is made again.
    """
    macinstall.install(program, places)
    monkeypatch.setattr(macinstall, "_is_whole", lambda app: False)
    assert macinstall.install(program, places)[1]


def test_the_folder_of_the_user(
    places: tuple[Path, Path], program: Path, tools: list[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Checks: install without the right to write to the folder of all users.
    Expected: the app is in the folder of the user, which is made.
    """
    monkeypatch.setattr(macinstall.os, "access", lambda path, mode: False)
    assert macinstall.install(program, places)[0] == places[1] / "pyrecslot.app"


def test_another_app_is_never_touched(
    places: tuple[Path, Path], program: Path, tools: list[str], tmp_path: Path
) -> None:
    """Checks: install and uninstall where another app, or a link to ours, has the name.
    Expected: install refuses; uninstall removes nothing.
    """
    app = other_app(places[0])
    with pytest.raises(AppError):
        macinstall.install(program, places)
    assert macinstall.uninstall(places) == [] and app.is_dir()
    shutil.rmtree(app)
    real, _ = macinstall.install(program, (tmp_path / "all" / "real",))
    app.symlink_to(real, target_is_directory=True)
    with pytest.raises(AppError):
        macinstall.install(program, places)
    assert macinstall.uninstall(places) == [] and real.is_dir()


def test_an_open_app_stays(
    places: tuple[Path, Path], program: Path, tools: list[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Checks: a new app and uninstall while the app is open, then uninstall when it is closed.
    Expected: both refuse and the app stays; then it is removed.
    """
    app, _ = macinstall.install(program, places)
    table = {7: (1, f"{app}/Contents/MacOS/applet")}
    monkeypatch.setattr(macinstall, "process_table", lambda: table)
    with pytest.raises(AppError):
        macinstall.install(program.with_name("other"), places)
    with pytest.raises(AppError):
        macinstall.uninstall(places)
    assert app.is_dir()
    table.clear()
    assert macinstall.uninstall(places) == [app] and not app.exists()


def test_nothing_is_left_after_a_failure(
    places: tuple[Path, Path], program: Path, tools: list[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Checks: a tool of macOS fails, with no app and with an older one there.
    Expected: an error; no half made app, and the older one stays.
    """
    good = macinstall._tool

    def broken(*command: str) -> None:
        """Stand in for a tool that fails."""
        raise AppError("codesign")

    monkeypatch.setattr(macinstall, "_tool", broken)
    with pytest.raises(AppError):
        macinstall.install(program, places)
    assert os.listdir(places[0]) == []
    monkeypatch.setattr(macinstall, "_tool", good)
    app, _ = macinstall.install(program, places)
    before = app.stat().st_ino
    monkeypatch.setattr(macinstall, "_tool", broken)
    with pytest.raises(AppError):
        macinstall.install(program.with_name("other"), places)
    assert os.listdir(places[0]) == ["pyrecslot.app"] and app.stat().st_ino == before


def test_the_program(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Checks: pyrecslot called by a link, as uv makes one, by python -m, and without the GUI.
    Expected: the pyrecslot-gui next to the link; the one next to Python; an error.
    """
    links, tool = tmp_path / "links", tmp_path / "tool"
    for folder in (links, tool):
        folder.mkdir()
        (folder / "pyrecslot-gui").touch(mode=0o755)
    monkeypatch.setattr(importlib.util, "find_spec", lambda name: object())
    monkeypatch.setattr(sys, "executable", str(tool / "python"))
    monkeypatch.setattr(sys, "argv", [str(links / "pyrecslot")])
    assert macinstall.gui_program() == links / "pyrecslot-gui"
    monkeypatch.setattr(sys, "argv", [str(tmp_path / "package" / "__main__.py")])
    assert macinstall.gui_program() == tool / "pyrecslot-gui"
    monkeypatch.setattr(importlib.util, "find_spec", lambda name: None)
    with pytest.raises(AppError):
        macinstall.gui_program()


@pytest.mark.lang("en")
class TestCommands:
    """``pyrecslot app``."""

    def test_install_and_uninstall(
        self,
        mac: None,
        places: tuple[Path, Path],
        program: Path,
        tools: list[str],
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        """Checks: install twice, then uninstall twice.
        Expected: each says what it did; the permission is explained only for a new app.
        """
        monkeypatch.setattr(macinstall, "folders", lambda: places)
        monkeypatch.setattr(macinstall, "gui_program", lambda: program)
        said = []
        for action in ("install", "install", "uninstall", "uninstall"):
            assert main(["app", action]) == 0
            said.append(capsys.readouterr().out)
        assert "Added" in said[0] and "allow pyrecslot" in said[0]
        assert "already" in said[1] and "allow pyrecslot" not in said[1]
        assert "Removed" in said[2] and "is not in Applications" in said[3]

    def test_an_error_is_shown(
        self,
        mac: None,
        places: tuple[Path, Path],
        program: Path,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        """Checks: install where another app has the name.
        Expected: exit code 1 and the reason.
        """
        other_app(places[0])
        monkeypatch.setattr(macinstall, "folders", lambda: places)
        monkeypatch.setattr(macinstall, "gui_program", lambda: program)
        assert main(["app", "install"]) == 1
        assert "another app of this name" in capsys.readouterr().err

    def test_only_on_a_mac(self, capsys: pytest.CaptureFixture[str]) -> None:
        """Checks: pyrecslot app on another system.
        Expected: there is no such command.
        """
        with pytest.raises(SystemExit):
            main(["app", "install"])
        assert "invalid choice" in capsys.readouterr().err
