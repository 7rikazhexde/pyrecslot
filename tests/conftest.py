"""Shared setup for all tests.

Every test gets a fixed home folder, Japanese as its language (unless marked with lang), no
NVIDIA App settings of this machine, and no way to reach Discord or the user environment. The
Harness runs a reservation with a fake clock, a fake key sender and a fake detector, so a whole
run takes no real time.
"""

import io
from collections.abc import Callable
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from pyrecslot.console.log import EventLogger
from pyrecslot.console.prompt import Answer
from pyrecslot.i18n import ENV_LANGUAGE, set_language
from pyrecslot.reservation.detect import Detection
from pyrecslot.reservation.hotkey import Hotkey, parse_hotkey
from pyrecslot.reservation.runner import Runner, RunOptions
from pyrecslot.reservation.schedule import Schedule
from pyrecslot.state import StateStore

JST = timezone(timedelta(hours=9))
T0 = datetime(2026, 12, 11, 20, 59, 0, tzinfo=JST)
# How long a test waits for a thread or a process, in seconds. The computers of the CI can stand
# still for seconds. A long limit costs nothing: each wait ends as soon as the thing happens.
PATIENCE = 60.0
# Not a parent of tmp_path, so output about test files keeps their real paths.
TEST_HOME = "C:\\Users\\pyrecslot-test-home"


@pytest.fixture(autouse=True)
def _test_home(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Output hides the home folder; give tests a fixed one instead of the real one."""
    monkeypatch.setenv("USERPROFILE", TEST_HOME)
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "local"))  # what pyrecslot remembers
    monkeypatch.setenv("HOME", TEST_HOME)
    monkeypatch.setattr("pyrecslot.home.HOME_VARIABLE", "%USERPROFILE%")  # as on Windows


@pytest.fixture(autouse=True)
def _patience(monkeypatch: pytest.MonkeyPatch) -> None:
    """pyrecslot gives up on a process after a few seconds; in the tests a slow start is no failure.

    A test about giving up sets a short limit itself.
    """
    for limit in (
        "recording.macmute.ANSWER_SECONDS",
        "recording.ffrecord.FIRST_PICTURE_TIMEOUT",
        "recording.ffrecord.PART_TIMEOUT",
        "recording.sckhelper.PICTURE_LIMIT",
        "recording.sckhelper.START_LIMIT",
        "recording.sckhelper.ASK_LIMIT",
    ):
        monkeypatch.setattr(f"pyrecslot.{limit}", PATIENCE)


def pytest_configure(config: pytest.Config) -> None:
    """Register the marker for the language of a test."""
    config.addinivalue_line("markers", "lang(code): display language of the test (default ja)")


@pytest.fixture(autouse=True)
def _language(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> None:
    """Japanese unless marked otherwise, whatever the machine's language is.

    PYRECSLOT_LANG is set too, so ``main()`` and subprocesses choose the same language.
    """
    marker = request.node.get_closest_marker("lang")
    language = marker.args[0] if marker else "ja"
    monkeypatch.setenv(ENV_LANGUAGE, language)
    set_language(language)


class FakeClock:
    """Clock whose sleep() advances time instantly and runs registered hooks."""

    def __init__(self, start: datetime = T0) -> None:
        """Set the clock to ``start``."""
        self.current = start
        self.hooks: list[tuple[datetime, Callable[[], None]]] = []

    def now(self) -> datetime:
        """The time of this clock."""
        return self.current

    def sleep(self, seconds: float) -> None:
        """Move the time on, and run the actions that are due."""
        self.current += timedelta(seconds=seconds)
        due = [hook for hook in self.hooks if hook[0] <= self.current]
        for hook in due:
            self.hooks.remove(hook)
            hook[1]()

    def at(self, when: datetime, action: Callable[[], None]) -> None:
        """Run ``action`` when the clock reaches ``when``."""
        self.hooks.append((when, action))


class RecordingSender:
    """Keeps each hotkey with its time instead of sending it."""

    def __init__(self, clock: FakeClock) -> None:
        """Set up without a hotkey sent."""
        self.clock = clock
        self.sent: list[tuple[datetime, str]] = []

    def send(self, hotkey: Hotkey) -> None:
        """Keep the hotkey with its time."""
        self.sent.append((self.clock.now(), hotkey.text))


class FakePrompter:
    """Gives the same answer to every question."""

    def __init__(self, answer: Answer = Answer.YES, interactive: bool = True) -> None:
        """Set the answer, and whether the user can be asked."""
        self.answer = answer
        self._interactive = interactive
        self.asked = 0

    @property
    def interactive(self) -> bool:
        """Whether the user can be asked."""
        return self._interactive

    def confirm(self, message: str, timeout: float, should_abort: Callable[[], bool]) -> Answer:
        """Count the question and give the answer."""
        self.asked += 1
        return self.answer


class FakeDetector:
    """Gives the results in turn; the last one stays."""

    def __init__(self, *results: Detection) -> None:
        """Set the results."""
        self.results = list(results) or [Detection.NOT_DETECTED]
        self.calls: list[Path | None] = []

    def __call__(self, watch_dir: Path | None) -> Detection:
        """The next result; unknown without a folder."""
        self.calls.append(watch_dir)
        if watch_dir is None:
            return Detection.UNKNOWN
        return self.results.pop(0) if len(self.results) > 1 else self.results[0]


class Harness:
    """A runner with everything around it replaced."""

    def __init__(self, tmp_path: Path) -> None:
        """Set up the replacements."""
        self.clock = FakeClock()
        self.sender = RecordingSender(self.clock)
        self.store = StateStore(tmp_path / "state")
        self.output = io.StringIO()
        self.prompter = FakePrompter()
        self.detector = FakeDetector()
        self.alive_pids: set[int] = {1000}
        self.state_snapshots: list[str] = []

    def is_alive(self, pid: int) -> bool:
        """Whether a process is one of those said to run."""
        return pid in self.alive_pids

    def runner(
        self,
        schedule: Schedule,
        *,
        hotkey: str = "alt+f9",
        stop_hotkey: str | None = None,
        watch_dir: Path | None = None,
        assume_yes: bool = False,
        output_dir: Path | None = None,
        dry_run: bool = False,
        notifier: object = None,
        crop: object = None,
        crop_skipped: str = "",
        crop_queue: object = None,
        watcher: object = None,
    ) -> Runner:
        """Make a runner that uses the replacements."""
        options = RunOptions(
            crop=crop,  # type: ignore[arg-type]
            crop_skipped=crop_skipped,
            schedule=schedule,
            hotkey=parse_hotkey(hotkey),
            stop_hotkey=parse_hotkey(stop_hotkey or hotkey),
            watch_dir=watch_dir,
            assume_yes=assume_yes,
            lead=10,
            output_dir=output_dir,
            dry_run=dry_run,
        )
        return Runner(
            options,
            sender=self.sender,
            clock=self.clock,
            store=self.store,
            logger=EventLogger(self.clock, self.output),
            prompter=self.prompter,
            detector=self.detector,
            is_alive=self.is_alive,
            pid=1000,
            notifier=notifier,  # type: ignore[arg-type]
            crop_queue=crop_queue,  # type: ignore[arg-type]
            watcher=watcher,  # type: ignore[arg-type]
        )

    @property
    def log(self) -> str:
        """What was logged so far."""
        return self.output.getvalue()

    def sent_keys(self) -> list[str]:
        """The hotkeys that were sent, without their times."""
        return [key for _, key in self.sender.sent]


@pytest.fixture(autouse=True)
def not_on_a_mac(monkeypatch: pytest.MonkeyPatch) -> None:
    """The recorders of Windows on every system; tests about a Mac ask for the ``mac`` fixture."""
    monkeypatch.setattr("pyrecslot.config.on_mac", lambda: False)


@pytest.fixture(autouse=True)
def _large_disk(monkeypatch: pytest.MonkeyPatch) -> None:
    """Room for every recording, however full the disk of the machine running the tests is."""
    monkeypatch.setattr("pyrecslot.reservation.space.free_space", lambda folder: 10**15)


@pytest.fixture
def mac(not_on_a_mac: None, monkeypatch: pytest.MonkeyPatch) -> None:
    """The recorder and folders of a Mac, on every system."""
    monkeypatch.setattr("pyrecslot.config.on_mac", lambda: True)


@pytest.fixture(autouse=True)
def not_on_linux(monkeypatch: pytest.MonkeyPatch) -> None:
    """The recorders and folders of Windows, also when the tests run on Linux."""
    monkeypatch.setattr("pyrecslot.config.on_linux", lambda: False)


@pytest.fixture
def linux(not_on_linux: None, monkeypatch: pytest.MonkeyPatch) -> None:
    """The recorder and folders of Linux with X11, on every system."""
    monkeypatch.setattr("pyrecslot.config.on_linux", lambda: True)
    monkeypatch.delenv("WAYLAND_DISPLAY", raising=False)
    monkeypatch.setenv("XDG_SESSION_TYPE", "x11")


@pytest.fixture
def wayland(linux: None, monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """The same with Wayland, and with no screen chosen before."""
    monkeypatch.setenv("XDG_SESSION_TYPE", "wayland")
    monkeypatch.setattr("pyrecslot.recording.portal.default_state_dir", lambda: tmp_path / "portal")


@pytest.fixture(autouse=True)
def no_nvidia_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep tests independent of the NVIDIA App settings of the machine running them."""
    monkeypatch.setattr("pyrecslot.reservation.capture.read_gallery_dir", lambda: None)


@pytest.fixture(autouse=True)
def no_discord_webhook(monkeypatch: pytest.MonkeyPatch) -> None:
    """Never post to a real Discord channel from the tests."""
    monkeypatch.delenv("PYRECSLOT_DISCORD_WEBHOOK_URL", raising=False)
    monkeypatch.delenv("PYRECSLOT_DISCORD_BOT_TOKEN", raising=False)

    def refuse(url: str, body: bytes, timeout: float):  # type: ignore[no-untyped-def]
        """Stand in for the request to Discord."""
        raise AssertionError("tests must not send real Discord notifications")

    def refuse_bot(*args: object) -> None:
        """Stand in for the connection of the bot."""
        raise AssertionError("tests must not connect to the real Discord")

    monkeypatch.setattr("pyrecslot.discord.discord_bot.connect_gateway", refuse_bot)
    monkeypatch.setattr("pyrecslot.discord.discord_bot.urllib_request", refuse_bot)
    monkeypatch.setattr("pyrecslot.discord.notify.urllib_post", refuse)
    monkeypatch.setattr("pyrecslot.cli.app.urllib_post", refuse)

    def refuse_keychain(*args: object, **kwargs: object) -> None:
        """Stand in for the keychain of the Mac."""
        raise AssertionError("tests must not use the real keychain")

    monkeypatch.setattr("pyrecslot.discord.keychain._security", refuse_keychain)
    monkeypatch.setattr("pyrecslot.discord.credentials._advapi32", refuse_keychain)

    # Nor read or change what is saved for the user on this PC (HKCU\Environment too).
    saved: dict[str, str] = {}
    monkeypatch.setattr(
        "pyrecslot.settings.UserEnvironment.read", lambda self, name: saved.get(name)
    )

    def keep(self: object, name: str, value: str | None) -> None:
        """Stand in for saving a secret for the user."""
        if value is None:
            saved.pop(name, None)
        else:
            saved[name] = value

    monkeypatch.setattr("pyrecslot.settings.UserEnvironment.write", keep)
    monkeypatch.setattr("pyrecslot.settings.UserEnvironment.left_over", lambda self, name: None)


@pytest.fixture
def harness(tmp_path: Path) -> Harness:
    """A runner with everything around it replaced."""
    return Harness(tmp_path)
