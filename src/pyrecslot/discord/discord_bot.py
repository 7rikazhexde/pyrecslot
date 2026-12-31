"""A Discord bot that answers ``/status`` and does nothing else.

It connects from the PC to Discord's Gateway, so it needs no server and no open port.
Only the user set in the settings gets an answer, visible to that user alone. The bot
cannot start or stop anything: recording and processing are started at the PC.

The bot token is a secret: whoever has it controls the bot. It is kept like the webhook URL
and never appears in logs or errors. The bot runs on its own threads, and nothing that goes
wrong here may reach a recording.
"""

import contextlib
import json
import logging
import random
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Callable, Mapping
from contextlib import AbstractContextManager
from dataclasses import dataclass
from enum import Enum
from typing import Any, Protocol

from pyrecslot import __version__
from pyrecslot.discord.notify import COLORS
from pyrecslot.discord.report import Report
from pyrecslot.home import hide_home
from pyrecslot.i18n import t
from pyrecslot.tls import tls_context

ENV_BOT_TOKEN = "PYRECSLOT_DISCORD_BOT_TOKEN"
API = "https://discord.com/api/v10"
GATEWAY = "wss://gateway.discord.gg/?v=10&encoding=json"
COMMAND = "status"
# Discord wants a first response within 3 seconds.
HTTP_TIMEOUT = 5.0
HELLO_TIMEOUT = 20.0
# Discord allows 1000 logins a day and resets the token of a bot that needs more. The wait
# between two logins doubles, and starts over only after a connection that lasted.
MIN_WAIT = 5.0
MAX_WAIT = 300.0
# Without a network nothing reaches Discord, so no login is used: try again sooner.
OFFLINE_MAX_WAIT = 30.0
LASTING = 300.0
# Failures in a row before they are reported: Discord itself drops a connection now and then.
REPORT_AFTER = 3
MAX_ANSWERS = 3
MAX_NAME = 50
EPHEMERAL = 64

_TOKEN = re.compile(r"[\w-]+\.[\w-]+\.[\w-]+")
_USER_ID = re.compile(r"\d{15,20}")
_SAFE = re.compile(r"[\w.-]+")
# Ids of users, applications and messages, and the tokens of interactions.
_SECRETISH = re.compile(r"\b\d{15,20}\b|\b[\w-]{60,}\b")

# Close codes after which Discord refuses every new login with the same settings.
_FATAL_CLOSE_CODES = frozenset({4004, 4010, 4011, 4012, 4013, 4014})


class BotError(Exception):
    """A problem that trying again does not solve."""


class BotState(Enum):
    """Whether the bot can answer."""

    OFF = "off"
    CONNECTING = "connecting"
    CONNECTED = "connected"
    FAILED = "failed"


def check_bot_token(token: str) -> None:
    """Catch a pasted client secret or user ID.

    Raises:
        ValueError: It does not look like a bot token. The message never contains the value.
    """
    if not _TOKEN.fullmatch(token):
        raise ValueError(t("error.bot.token"))


def check_user_id(user_id: str) -> None:
    """Check that the text looks like the ID of a Discord user.

    Raises:
        ValueError: It does not.
    """
    if not _USER_ID.fullmatch(user_id):
        raise ValueError(t("error.bot.user_id"))


def check_computer_name(name: str) -> None:
    """Check the name for this computer.

    Raises:
        ValueError: It is too long for one line of the answer.
    """
    if len(name) > MAX_NAME:
        raise ValueError(t("error.bot.name", max=MAX_NAME))


def describe_computer(name: str = "") -> str:
    """The computer as the answer shows it.

    Args:
        name: The name of the settings. The host name is never read: it may contain the name
            of a person.

    Returns:
        The kind of system, after the name if there is one.
    """
    if sys.platform == "win32":
        system = "Windows"
    elif sys.platform == "darwin":
        system = "macOS"
    else:
        system = "Linux"
    return t("report.computer.named", name=name, system=system) if name else system


@dataclass(frozen=True)
class BotConfig:
    """The ``[discord_bot]`` table; the token may come from the environment instead."""

    token: str | None = None
    user_id: str | None = None
    name: str = ""

    def __repr__(self) -> str:  # keep the secret out of tracebacks and debug output
        """Show whether a token is set, but no secret."""
        return f"BotConfig(token={'****' if self.token else None!r}, user_id='****')"


@dataclass(frozen=True)
class BotSettings:
    """What the bot needs to run."""

    token: str
    user_id: str
    name: str = ""

    def __repr__(self) -> str:
        """Hide all values."""
        return "BotSettings(token='****', user_id='****')"


def resolve_bot_settings(configured: BotConfig, environ: Mapping[str, str]) -> BotSettings | None:
    """Combine the config file with the environment.

    Args:
        configured: The table of the config file.
        environ: The environment variables, which win.

    Returns:
        The settings, or None if the bot is off.
    """
    token = environ.get(ENV_BOT_TOKEN, "").strip() or configured.token
    if not token:
        if configured.user_id:  # half set up: say so, as for a token without a user ID
            raise BotError(t("error.bot.no_token"))
        return None
    try:
        check_bot_token(token)
    except ValueError as exc:
        raise BotError(str(exc)) from None
    if not configured.user_id:
        raise BotError(t("error.bot.no_user_id"))
    return BotSettings(token, configured.user_id, configured.name)


# (method, url, body, headers, timeout) -> (status, response body)
Requester = Callable[[str, str, bytes, Mapping[str, str], float], tuple[int, bytes]]


def urllib_request(
    method: str, url: str, body: bytes, headers: Mapping[str, str], timeout: float
) -> tuple[int, bytes]:
    """Send one request to Discord.

    Returns:
        The status code and the body, also for an error of the server.
    """
    request = urllib.request.Request(url, data=body, method=method, headers=dict(headers))
    try:
        with urllib.request.urlopen(request, timeout=timeout, context=tls_context()) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


class Connection(Protocol):
    """What the bot needs of a WebSocket connection."""

    def recv(self, timeout: float | None = None) -> str | bytes:
        """The next message.

        Args:
            timeout: The seconds to wait; None for no limit.

        Raises:
            TimeoutError: None came.
        """
        ...

    def send(self, message: str) -> None:
        """Send a text message."""
        ...

    def close(self) -> None:
        """End the connection."""
        ...


def connect_gateway() -> AbstractContextManager[Connection]:
    """Open the connection to Discord's Gateway."""
    # Only the GUI has this package.
    from websockets.sync.client import connect

    # The library's debug messages would contain the login, and so the token.
    silent = logging.Logger("pyrecslot.discord", logging.CRITICAL + 1)
    return connect(  # type: ignore[return-value]
        GATEWAY,
        ssl=tls_context(),
        user_agent_header=None,
        ping_interval=None,  # Discord has its own heartbeat
        close_timeout=2,
        max_size=4 * 1024 * 1024,
        logger=silent,
    )


class DiscordBot:
    """Keeps the bot connected until ``close``."""

    def __init__(
        self,
        settings: BotSettings,
        report: Callable[[], Report],
        on_event: Callable[[str, str], None] = lambda message, level: None,
        *,
        connect: Callable[[], AbstractContextManager[Connection]] | None = None,
        request: Requester | None = None,
        monotonic: Callable[[], float] = time.monotonic,
        wait: Callable[[float], object] | None = None,
    ) -> None:
        """Set up the bot. It connects with ``start``.

        Args:
            settings: The token, the user who gets answers, and the name for this computer.
            report: Called for each ``/status``, on a thread of its own; it may take seconds.
            on_event: Gets a message and a level of the GUI's log.
            connect: Opens the connection; None for the one to Discord.
            request: Sends a request; None for the one to Discord.
            monotonic: A clock that never goes back.
            wait: Waits for a number of seconds, or until ``close``.
        """
        self.settings = settings
        self.state = BotState.OFF
        self._report = report
        self._on_event = on_event
        self._connect = connect or connect_gateway
        self._request = request or urllib_request
        self._monotonic = monotonic
        self._closed = threading.Event()
        self._wait = wait or self._closed.wait
        self._logged_in = False
        self._connection: Connection | None = None
        self._thread: threading.Thread | None = None
        self._registered = False
        self._failures = 0
        self._answers = threading.BoundedSemaphore(MAX_ANSWERS)

    def start(self) -> None:
        """Connect, on a thread of its own."""
        self.state = BotState.CONNECTING
        self._thread = threading.Thread(target=self.run, name="pyrecslot-bot", daemon=True)
        self._thread.start()

    def close(self, timeout: float = 0.0) -> None:
        """Disconnect.

        Args:
            timeout: The seconds to wait for the thread to end.
        """
        self._closed.set()
        self.state = BotState.OFF
        connection = self._connection
        if connection is not None:
            # Closing waits for Discord, and the window must not.
            threading.Thread(target=_close_quietly, args=(connection,), daemon=True).start()
        if self._thread is not None and timeout:
            self._thread.join(timeout)

    # -------------------------------------------------------------- connection

    def run(self) -> None:
        """Stay connected; returns after ``close`` or an error that stays."""
        delay = MIN_WAIT
        while not self._closed.is_set():
            started = self._monotonic()
            self._logged_in = False
            try:
                self._session()
                problem = ""
            except BotError as exc:
                self._fail(str(exc))
                return
            except Exception as exc:  # no connection, sleep, an answer nobody expected
                if getattr(getattr(exc, "rcvd", None), "code", None) in _FATAL_CLOSE_CODES:
                    self._fail(t("error.bot.refused"))
                    return
                problem = self._clean(f"{type(exc).__name__}: {exc}")
            finally:
                self._connection = None
            if self._closed.is_set():
                return
            self.state = BotState.CONNECTING
            if self._monotonic() - started >= LASTING:
                delay = MIN_WAIT
                self._failures = 0
            self._failures += 1
            if self._failures == REPORT_AFTER:
                self._event(t("bot.lost", error=problem or "-"), "warn")
            elif problem:
                self._event(f"BOT connection lost: {problem}", "debug")
            cap = MAX_WAIT if self._logged_in else OFFLINE_MAX_WAIT
            self._wait(min(delay, cap) + random.uniform(0, 1))
            delay = min(delay * 2, MAX_WAIT)

    def _session(self) -> None:
        """One connection, until Discord asks for a new one (returns) or it breaks (raises)."""
        with self._connect() as connection:
            self._connection = connection
            if self._closed.is_set():
                return
            hello = json.loads(connection.recv(timeout=HELLO_TIMEOUT))
            interval = float(hello["d"]["heartbeat_interval"]) / 1000
            connection.send(json.dumps(self._login()))
            self._logged_in = True  # one of the logins of the day is used
            sequence: int | None = None
            answered = True
            next_beat = self._monotonic() + interval * random.random()
            while not self._closed.is_set():
                beat = False
                try:
                    message = json.loads(
                        connection.recv(timeout=max(0.0, next_beat - self._monotonic()))
                    )
                except TimeoutError:
                    message = {}
                op = message.get("op")
                if op == 0:
                    sequence = message.get("s") or sequence
                    self._dispatch(str(message.get("t")), message.get("d") or {})
                elif op == 1:
                    beat = True
                elif op == 11:
                    answered = True
                elif op in (7, 9):  # reconnect, or the login is no longer valid
                    return
                due = self._monotonic() >= next_beat
                if due and not answered:
                    raise ConnectionError("no answer to the heartbeat")
                if due or beat:
                    connection.send(json.dumps({"op": 1, "d": sequence}))
                if due:
                    answered = False
                    next_beat = self._monotonic() + interval

    def _login(self) -> dict[str, object]:
        """The message that logs the bot in. It holds the token."""
        return {
            "op": 2,
            "d": {
                "token": self.settings.token,
                # No events are asked for: commands arrive without any.
                "intents": 0,
                "properties": {"os": "windows", "browser": "pyrecslot", "device": "pyrecslot"},
            },
        }

    def _dispatch(self, event: str, data: dict[str, Any]) -> None:
        """React to an event from Discord."""
        if event == "READY":
            self.state = BotState.CONNECTED
            self._event(t("bot.connected"), "info" if not self._registered else "debug")
            if self._failures >= REPORT_AFTER:
                self._event(t("bot.back"), "info")
            if not self._registered:
                self._spawn(self._register, str(data["application"]["id"]))
        elif event == "INTERACTION_CREATE":
            self._spawn(self._answer, data)

    def _spawn(self, work: Callable[[Any], None], argument: object) -> None:
        """Run ``work`` beside the connection, whose heartbeat must not wait for it."""
        if not self._answers.acquire(blocking=False):
            return

        def guarded() -> None:
            """Do the work, and log an error instead of raising it."""
            try:
                work(argument)
            except Exception as exc:
                self._event(
                    t("bot.error", error=self._clean(f"{type(exc).__name__}: {exc}")), "warn"
                )
            finally:
                self._answers.release()

        threading.Thread(target=guarded, name="pyrecslot-bot-answer", daemon=True).start()

    # ---------------------------------------------------------------- command

    def _register(self, application: str) -> None:
        """Make ``/status`` known; the same command again only replaces itself."""
        command = {
            "name": COMMAND,
            "type": 1,
            "description": "Show the state of pyrecslot",
            "description_localizations": {"ja": "pyrecslot の状態を表示します"},
            "integration_types": [0],  # installed on a server
            "contexts": [0, 1],  # in the server and in a direct message to the bot
        }
        self._call(
            "POST",
            f"/applications/{_safe(application)}/commands",
            command,
            {"Authorization": f"Bot {self.settings.token}"},
        )
        self._registered = True

    def _answer(self, interaction: dict[str, Any]) -> None:
        """Answer a command, if it is ``/status`` from the user of the settings."""
        if interaction.get("type") != 2 or interaction["data"].get("name") != COMMAND:
            return
        identity, token = _safe(interaction["id"]), _safe(interaction["token"])
        callback = f"/interactions/{identity}/{token}/callback"
        member = interaction.get("member") or {}
        user = member.get("user") or interaction.get("user") or {}
        if str(user.get("id")) != self.settings.user_id:
            denied = _message({"content": t("bot.denied"), "flags": EPHEMERAL})
            self._call("POST", callback, {"type": 4, "data": denied})
            return
        # The check takes longer than Discord waits: promise an answer, then fill it in.
        self._call("POST", callback, {"type": 5, "data": {"flags": EPHEMERAL}})
        computer = (t("report.computer.label"), describe_computer(self.settings.name))
        try:
            answer = _message({"embeds": [_embed(self._report(), computer)]})
        except Exception as exc:
            self._event(t("bot.error", error=self._clean(f"{type(exc).__name__}: {exc}")), "warn")
            answer = _message({"content": f"{t('bot.failed')}\n{': '.join(computer)}"})
        application = _safe(interaction["application_id"])
        self._call("PATCH", f"/webhooks/{application}/{token}/messages/@original", answer)

    def _call(
        self, method: str, path: str, data: object, headers: Mapping[str, str] | None = None
    ) -> None:
        """Send one request to Discord.

        Errors name neither the path nor the token.

        Args:
            method: The HTTP method.
            path: The address after that of the API.
            data: What is sent, as JSON.
            headers: More headers.
        """
        status, response = self._request(
            method,
            API + path,
            json.dumps(data).encode("utf-8"),
            {
                "Content-Type": "application/json",
                "User-Agent": (
                    f"DiscordBot (https://github.com/7rikazhexde/pyrecslot, {__version__})"
                ),
                **(headers or {}),
            },
            HTTP_TIMEOUT,
        )
        if not 200 <= status < 300:
            try:
                reason = str(json.loads(response).get("message", ""))
            except (ValueError, AttributeError):
                reason = ""
            raise ConnectionError(f"Discord returned HTTP {status} {reason}".rstrip())

    # ---------------------------------------------------------------- messages

    def _fail(self, message: str) -> None:
        """Note an error that stays, and tell about it."""
        self.state = BotState.FAILED
        self._event(t("bot.stopped", error=message), "warn")

    def _event(self, message: str, level: str) -> None:
        """Tell about something, with nothing in it that is private."""
        self._on_event(hide_home(self._clean(message)), level)

    def _clean(self, message: str) -> str:
        """A message for the log, with nothing in it that names the account."""
        message = message.replace(self.settings.token, "****").replace(
            self.settings.user_id, "****"
        )
        return _SECRETISH.sub("****", message)


def _close_quietly(connection: Connection) -> None:
    """Close a connection, whatever its state is."""
    with contextlib.suppress(Exception):  # it is going away
        connection.close()


def _safe(value: object) -> str:
    """An id or token from Discord that goes into a URL."""
    text = str(value)
    if not _SAFE.fullmatch(text) or ".." in text:
        raise ValueError("unexpected characters in an id from Discord")
    return text


def _message(content: dict[str, object]) -> dict[str, object]:
    """A message that can ping nobody."""
    return {**content, "allowed_mentions": {"parse": []}}


def _embed(report: Report, computer: tuple[str, str]) -> dict[str, object]:
    """The report as Discord shows it, below the computer that sends it."""
    return {
        "title": report.title,
        "color": COLORS[report.kind],
        "fields": [
            {"name": name, "value": hide_home(value) or "-", "inline": len(value) <= 24}
            for name, value in (computer, *report.fields)
        ],
        "footer": {"text": f"pyrecslot {__version__}"},
    }
