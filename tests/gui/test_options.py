"""Tests for the options of ``pyrecslot-gui``."""

from pathlib import Path

import pytest

from pyrecslot import __version__
from pyrecslot.cli import helptext
from pyrecslot.cli.app import main as cli_main
from pyrecslot.gui import main

Opened = list[tuple[Path | None, str | None]]


@pytest.fixture
def opened(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Opened:
    """The windows that were opened, each with its config file and language."""
    pytest.importorskip("flet")
    windows: Opened = []
    monkeypatch.setattr("pyrecslot.gui.app.main", lambda *given: windows.append(given))
    monkeypatch.setattr("pyrecslot.config.default_config_path", lambda: tmp_path / "none.toml")
    monkeypatch.setenv("PYRECSLOT_LANG", "en")
    return windows


def start(monkeypatch: pytest.MonkeyPatch, *argv: str) -> int:
    """Run ``pyrecslot-gui`` with ``argv``."""
    monkeypatch.setattr("sys.argv", ["pyrecslot-gui", *argv])
    return main()


@pytest.mark.parametrize(
    ("argv", "expected"),
    [
        ([], (None, None)),
        (["--lang", "en"], (None, "en")),
        (["--config", "a.toml"], (Path("a.toml"), None)),
        (["--config=a.toml", "--lang=ja"], (Path("a.toml"), "ja")),
    ],
)
def test_opens_the_window(
    argv: list[str],
    expected: tuple[Path | None, str | None],
    opened: Opened,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Checks: pyrecslot-gui without options, and with --config and --lang.
    Expected: one window, with the config file and the language of the command line.
    """
    assert start(monkeypatch, *argv) == 0
    assert opened == [expected]


def test_pyrecslot_gui_command_passes_its_options(opened: Opened) -> None:
    """Checks: pyrecslot --lang ja gui.
    Expected: one window, in Japanese.
    """
    assert cli_main(["--lang", "ja", "gui"]) == 0
    assert opened == [(None, "ja")]


@pytest.mark.parametrize(
    ("option", "expected"),
    [("--version", f"pyrecslot-gui {__version__}\n"), ("--help", "--config"), ("-h", "--lang")],
)
def test_answers_without_a_window(
    option: str,
    expected: str,
    opened: Opened,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Checks: --version, --help and -h.
    Expected: the version or the options are printed, exit code 0, no window.
    """
    with pytest.raises(SystemExit) as end:
        start(monkeypatch, option)
    assert end.value.code == 0
    assert expected in capsys.readouterr().out
    assert opened == []


@pytest.mark.parametrize(
    ("argv", "named"),
    [
        (["--verison"], "--verison"),
        (["run", "--now"], "run --now"),
        (["--lang", "fr"], "'fr'"),
        (["--config"], "--config"),
    ],
)
def test_warns_about_a_mistake(
    argv: list[str],
    named: str,
    opened: Opened,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Checks: an unknown option, a command of pyrecslot, an unknown language, a missing value.
    Expected: a warning that names the mistake and --help, exit code 2, no window.
    """
    with pytest.raises(SystemExit) as end:
        start(monkeypatch, *argv)
    assert end.value.code == 2
    error = capsys.readouterr().err
    assert named in error
    assert "pyrecslot-gui --help" in error
    assert opened == []


@pytest.mark.parametrize(
    ("option", "expected", "is_error"),
    [("--version", __version__, False), ("--help", "--config", False), ("--foo", "--foo", True)],
)
def test_message_box_without_a_terminal(
    option: str,
    expected: str,
    is_error: bool,
    opened: Opened,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Checks: the options when Python has no output, as in a GUI program of Windows.
    Expected: one message box with the answer or the warning, no window.
    """
    boxes: list[tuple[str, bool]] = []
    monkeypatch.setattr(helptext, "show_message", lambda text, error: boxes.append((text, error)))
    monkeypatch.setattr("sys.stdout", None)
    monkeypatch.setattr("sys.stderr", None)
    with pytest.raises(SystemExit):
        start(monkeypatch, option)
    assert len(boxes) == 1
    assert expected in boxes[0][0]
    assert boxes[0][1] is is_error
    assert opened == []
