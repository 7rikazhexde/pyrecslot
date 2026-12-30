"""The sound of one program on Linux, taken from PipeWire.

A recording stream of our own is linked to each stream that the program plays, also to those it
starts later. PipeWire mixes them. While the program plays nothing, no sound comes, and never that
of another program.
"""

import contextlib
import json
import shutil
import subprocess
import threading
import time
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from pathlib import PurePosixPath
from typing import Any
from uuid import uuid4

from pyrecslot.processes import ancestors, process_table
from pyrecslot.recording.childjob import tied
from pyrecslot.recording.loopback import CHANNELS, RATE, LoopbackError, OnSound
from pyrecslot.recording.pulse import START_TIMEOUT, PulseCapture

TOOLS = ("pw-record", "pw-dump", "pw-link")  # of the package pipewire-bin
_PLAYS = "Stream/Output/Audio"
_COMMAND_NAME = 15  # Linux cuts the names of processes to this length
_ANSWER_TIMEOUT = 5.0


@dataclass(frozen=True)
class Stream:
    """Something that a program plays.

    Attributes:
        node: The number that PipeWire gave it.
        program: The name of the program, such as "firefox".
        pid: The process as the program tells it, which may be wrong in a sandbox; 0 if unknown.
    """

    node: int
    program: str
    pid: int


Wanted = Callable[[Stream], bool]


class Graph:
    """What plays and records at PipeWire, kept up to date with what ``pw-dump`` tells."""

    def __init__(self) -> None:
        """Know nothing yet."""
        self._objects: dict[int, tuple[str, dict[str, Any]]] = {}

    def update(self, changes: Iterable[dict[str, Any]]) -> set[int]:
        """Follow the changes.

        Returns:
            The numbers of what is gone. They may be given out again.
        """
        gone = set()
        for change in changes:
            number, info = change.get("id"), change.get("info")
            if not isinstance(number, int):
                continue
            if info is None:
                self._objects.pop(number, None)
                gone.add(number)
                continue
            kind = str(change.get("type", "")).rsplit(":", 1)[-1]
            self._objects[number] = (kind, info.get("props") or {})
        return gone

    def _of(self, kind: str) -> list[tuple[int, dict[str, Any]]]:
        """The objects of a kind with their properties."""
        return [
            (number, props) for number, (known, props) in self._objects.items() if known == kind
        ]

    def streams(self) -> list[Stream]:
        """What plays now."""
        found = []
        for number, node in self._of("Node"):
            if node.get("media.class") != _PLAYS:
                continue
            client = self._objects.get(_number(node.get("client.id")), ("", {}))[1]
            props = {**client, **node}
            binary = PurePosixPath(str(props.get("application.process.binary") or "")).name
            program = binary or str(props.get("application.name") or "")
            pid = _number(props.get("application.process.id"))
            found.append(Stream(number, program, max(pid, 0)))
        return found

    def node(self, name: str) -> int | None:
        """The number of the node with this name."""
        return next((n for n, props in self._of("Node") if props.get("node.name") == name), None)

    def ports(self, node: int, direction: str) -> dict[int, str]:
        """The ports of a node, each with its channel, such as "FL"."""
        return {
            number: str(props.get("audio.channel") or "")
            for number, props in self._of("Port")
            if _number(props.get("node.id")) == node
            and props.get("port.direction") == direction
            and not props.get("port.monitor")
        }


def _number(value: object) -> int:
    """A property as a number; -1 if it is none."""
    try:
        return int(str(value))
    except ValueError:
        return -1


def goes_to(channel: str) -> tuple[str, ...]:
    """The channels of a stereo recording that a channel of a program belongs to."""
    if channel == "LFE":
        return ()
    if channel.endswith("L"):
        return ("FL",)
    if channel.endswith("R"):
        return ("FR",)
    return ("FL", "FR")


def of_window(pid: int, program: str) -> Wanted:
    """Tell which streams belong to a window.

    They are those of its process and of the processes it started, as browsers play their sound
    from one of these. In a sandbox a program does not know its own number: then its name counts.

    Args:
        pid: The process of the window.
        program: The name of its program.
    """
    known: dict[tuple[int, str], bool] = {}

    def wanted(stream: Stream) -> bool:
        """Whether the stream belongs to the window."""
        key = stream.pid, stream.program
        if key not in known:
            table = process_table()
            name = PurePosixPath(table.get(stream.pid, (0, ""))[1]).name
            if name and name[:_COMMAND_NAME] == stream.program[:_COMMAND_NAME]:
                known[key] = pid in {stream.pid, *ancestors(table, stream.pid)}
            else:
                known[key] = bool(program) and stream.program[:_COMMAND_NAME] == program
        return known[key]

    return wanted


def of_program(program: str) -> Wanted:
    """Tell which streams belong to a program that was chosen by its name."""
    return lambda stream: stream.program == program


def available() -> bool:
    """Whether the sound of one program can be taken here."""
    return all(shutil.which(tool) for tool in TOOLS)


def playing_programs() -> list[str]:
    """The names of the programs that have a sound stream now, sorted."""
    try:
        told = subprocess.run(
            ["pw-dump", "-N"],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=_ANSWER_TIMEOUT,
            check=False,
        ).stdout
        changes = json.loads(told or b"[]")
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return []
    graph = Graph()
    graph.update(changes)
    return sorted({one.program for one in graph.streams()} - {""}, key=str.lower)


def _takes_raw() -> bool:
    """Whether pw-record must be told to write samples only; older versions always do."""
    told = subprocess.run(
        ["pw-record", "--help"], capture_output=True, timeout=_ANSWER_TIMEOUT, check=False
    )
    return b"--raw" in told.stdout + told.stderr


class ProgramCapture(PulseCapture):
    """Hands the sound of one program to a function.

    It is made to stand in for LoopbackCapture.
    """

    def __init__(self, wanted: Wanted, on_sound: OnSound) -> None:
        """Set up the capture. It begins with ``start``.

        Args:
            wanted: Tells which streams are taken.
            on_sound: Gets the time of each piece and its samples.
        """
        super().__init__("", on_sound)
        self._wanted = wanted
        self._name = f"pyrecslot-{uuid4().hex}"
        self._graph = Graph()
        self._monitor: subprocess.Popen[bytes] | None = None
        self._follower: threading.Thread | None = None
        self._linked: set[tuple[int, int]] = set()
        self._ready = threading.Event()

    def start(self) -> None:
        """Start the capture.

        Raises:
            LoopbackError: There is no sound to take.
        """
        if not available():
            raise LoopbackError("PipeWire's tools were not found (package pipewire-bin)")
        try:
            raw = ["--raw"] if _takes_raw() else []
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise LoopbackError(f"pw-record: {type(exc).__name__}") from exc
        # Linked by hand only (target 0). Else it would get the sound of everything, or a
        # microphone.
        self._command = [
            *("pw-record", "--target", "0", "--latency", "20ms", "--rate", str(RATE)),
            *("-P", f'{{ "node.name": "{self._name}", "node.autoconnect": false }}'),
            *("--channels", str(CHANNELS), "--format", "s16", *raw, "-"),
        ]
        self._monitor = subprocess.Popen(
            tied(["pw-dump", "-N", "-m"]),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        self._follower = threading.Thread(
            target=self._follow, args=(self._monitor,), name="pyrecslot-sound-links", daemon=True
        )
        self._follower.start()
        try:
            super().start()
        except LoopbackError:
            self.stop()
            raise

    def _wait_for_start(self) -> None:
        """Wait until PipeWire knows the recording stream; sound comes only when some plays."""
        assert self._process is not None
        deadline = time.monotonic() + START_TIMEOUT
        while not self._ready.wait(0.05) and time.monotonic() < deadline:
            if self._process.poll() is not None:
                return
        if not self._ready.is_set():
            raise LoopbackError("PipeWire did not answer")

    def stop(self) -> None:
        """End the capture."""
        super().stop()
        monitor, self._monitor = self._monitor, None
        if monitor is None:
            return
        with contextlib.suppress(OSError):
            monitor.kill()
        monitor.wait()
        if self._follower is not None:
            self._follower.join(_ANSWER_TIMEOUT)
        if monitor.stdout is not None:
            monitor.stdout.close()

    def _follow(self, monitor: "subprocess.Popen[bytes]") -> None:
        """Link what the program plays, now and later."""
        assert monitor.stdout is not None
        lines: list[bytes] = []
        # Each report is a list of its own, whose brackets are at the beginning of a line.
        for line in monitor.stdout:
            lines.append(line)
            if line.rstrip() != b"]":
                continue
            with contextlib.suppress(ValueError):
                gone = self._graph.update(json.loads(b"".join(lines)))
                self._linked = {pair for pair in self._linked if not gone & set(pair)}
            lines.clear()
            self._link()

    def _link(self) -> None:
        """Link what is not linked yet."""
        node = self._graph.node(self._name)
        inputs = self._graph.ports(node, "in") if node is not None else {}
        if len(inputs) < CHANNELS:
            return
        for stream in self._graph.streams():
            if not self._wanted(stream):
                continue
            for output, channel in self._graph.ports(stream.node, "out").items():
                for own, side in inputs.items():
                    if side in goes_to(channel) and (output, own) not in self._linked:
                        self._linked.add((output, own))
                        _connect(output, own)
        self._ready.set()


def _connect(output: int, own: int) -> None:
    """Link two ports. One that is gone meanwhile has nothing to record."""
    with contextlib.suppress(OSError, subprocess.TimeoutExpired):
        subprocess.run(
            ["pw-link", str(output), str(own)],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=_ANSWER_TIMEOUT,
            check=False,
        )
