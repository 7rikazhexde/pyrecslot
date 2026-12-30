"""Tests for the sound of one program on Linux.

They cover how the answers of PipeWire are read, which streams belong to a window or a program,
and what is linked. Small Python programs stand in for PipeWire's tools.
"""

import subprocess
import sys
import time
from typing import Any

import pytest

from pyrecslot.recording import programsound
from pyrecslot.recording.loopback import LoopbackError
from pyrecslot.recording.programsound import (
    Graph,
    ProgramCapture,
    Stream,
    goes_to,
    of_program,
    of_window,
    playing_programs,
)
from tests.conftest import PATIENCE

TABLE = {1: (0, "init"), 100: (1, "firefox"), 101: (100, "utility"), 200: (1, "vlc")}


def told(number: int, kind: str, **props: Any) -> dict[str, Any]:
    """What ``pw-dump`` tells of an object; "__" stands for a dot in the names."""
    named = {key.replace("__", "."): value for key, value in props.items()}
    return {"id": number, "type": f"PipeWire:Interface:{kind}", "info": {"props": named}}


def stream(number: int, client: int, **props: Any) -> dict[str, Any]:
    """Something that plays."""
    return told(number, "Node", media__class="Stream/Output/Audio", client__id=client, **props)


def port(number: int, node: int, direction: str, channel: str) -> dict[str, Any]:
    """A port of a node."""
    return told(number, "Port", node__id=node, port__direction=direction, audio__channel=channel)


class TestGraph:
    """What PipeWire tells."""

    def test_streams(self) -> None:
        """Checks: a stream that names its program, one whose client does, one without a file
            name, and the speakers; then the first one ends.
        Expected: the three streams with their programs; the ended one is gone.
        """
        graph = Graph()
        graph.update(
            [
                told(1, "Client"),
                told(2, "Client", application__process__binary="/usr/bin/vlc"),
                stream(
                    10,
                    1,
                    application__process__binary="firefox",
                    application__process__id="100",
                ),
                stream(11, 2),
                stream(12, 3, application__name="A Radio"),
                told(13, "Node", media__class="Audio/Sink"),
            ]
        )
        assert graph.streams() == [
            Stream(10, "firefox", 100),
            Stream(11, "vlc", 0),
            Stream(12, "A Radio", 0),
        ]
        assert graph.update([{"id": 10, "info": None}]) == {10}
        assert [one.node for one in graph.streams()] == [11, 12]

    def test_ports(self) -> None:
        """Checks: the ports of a node, among them one that only repeats what goes out.
        Expected: those of the direction that was asked for, with their channels.
        """
        graph = Graph()
        monitor = port(32, 10, "out", "FL")
        monitor["info"]["props"]["port.monitor"] = True
        graph.update(
            [port(30, 10, "out", "FL"), port(31, 10, "in", "FR"), monitor, port(33, 9, "out", "")]
        )
        assert graph.ports(10, "out") == {30: "FL"}
        assert graph.ports(10, "in") == {31: "FR"}

    @pytest.mark.parametrize(
        ("channel", "sides"),
        [
            ("FL", ("FL",)),
            ("RR", ("FR",)),
            ("MONO", ("FL", "FR")),
            ("FC", ("FL", "FR")),
            ("LFE", ()),
        ],
    )
    def test_channels(self, channel: str, sides: tuple[str, ...]) -> None:
        """Checks: the channels of a program.
        Expected: left and right stay, one in the middle goes to both, the deep one is left out.
        """
        assert goes_to(channel) == sides


class TestWhich:
    """Which streams belong to what is recorded."""

    def test_of_a_window(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Checks: streams of the process of a window, of one that it started, of another program,
            and of a second process of the same program.
        Expected: only the first two.
        """
        monkeypatch.setattr(programsound, "process_table", lambda: {**TABLE, 300: (1, "firefox")})
        wanted = of_window(100, "firefox")
        assert wanted(Stream(1, "firefox", 100)) and wanted(Stream(1, "utility", 101))
        assert not wanted(Stream(1, "vlc", 200)) and not wanted(Stream(1, "firefox", 300))

    def test_in_a_sandbox(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Checks: programs that tell a number of another process, or none that runs.
        Expected: their names count.
        """
        monkeypatch.setattr(programsound, "process_table", lambda: TABLE)
        wanted = of_window(200, "vlc")
        assert wanted(Stream(1, "vlc", 100)) and wanted(Stream(1, "vlc", 2))
        assert not wanted(Stream(1, "firefox", 2))

    def test_of_a_program(self) -> None:
        """Checks: a program that was chosen by its name.
        Expected: its streams, whatever their process is.
        """
        wanted = of_program("vlc")
        assert wanted(Stream(1, "vlc", 200)) and not wanted(Stream(1, "firefox", 200))


class TestPlaying:
    """The list of programs."""

    def test_names(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Checks: two streams of one program and one of another; then an answer that is none.
        Expected: each name once, sorted; then an empty list.
        """
        answers = [
            b'[{"id":1,"type":"a:Node","info":{"props":{"media.class":"Stream/Output/Audio",'
            b'"application.name":"vlc"}}},{"id":2,"type":"a:Node","info":{"props":{"media.class":'
            b'"Stream/Output/Audio","application.name":"Radio"}}},{"id":3,"type":"a:Node","info":'
            b'{"props":{"media.class":"Stream/Output/Audio","application.name":"vlc"}}}]',
            b"no",
        ]
        monkeypatch.setattr(
            programsound.subprocess,
            "run",
            lambda *a, **k: subprocess.CompletedProcess(a, 0, answers.pop(0)),
        )
        assert playing_programs() == ["Radio", "vlc"]
        assert playing_programs() == []

    def test_no_pipewire(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Checks: a computer without PipeWire's tools.
        Expected: an empty list.
        """

        def missing(*args: object, **options: object) -> None:
            """Stand in for a program that is not there."""
            raise FileNotFoundError

        monkeypatch.setattr(programsound.subprocess, "run", missing)
        assert playing_programs() == []


# Tells of the recording stream and of one program, then of another stream of that program.
DUMP = """
import json, sys, time
name = sys.argv[1]
def node(number, **props): return {"id": number, "type": "a:Node", "info": {"props": props}}
def port(number, of, way):
    props = {"node.id": of, "port.direction": way, "audio.channel": "FL" if number % 2 else "FR"}
    return {"id": number, "type": "a:Port", "info": {"props": props}}
def say(*what): print(json.dumps(what, indent=2), flush=True)
plays = {"media.class": "Stream/Output/Audio", "application.name": "vlc"}
other = {**plays, "application.name": "firefox"}
say(node(1, **{"node.name": name}), port(11, 1, "in"), port(12, 1, "in"),
    node(2, **plays), port(21, 2, "out"), port(22, 2, "out"),
    node(3, **other), port(31, 3, "out"), port(32, 3, "out"))
say(node(4, **plays), port(41, 4, "out"), port(42, 4, "out"))
time.sleep(60)
"""


class TestCapture:
    """The capture itself."""

    def test_links(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Checks: a program that plays two streams, the second one later, beside another program.
        Expected: both are linked, side by side, and the other program is not; what comes is
            handed on; both helpers end with the capture.
        """
        linked: list[tuple[int, int]] = []
        sounds: list[bytes] = []
        started: list[subprocess.Popen[bytes]] = []
        popen = subprocess.Popen

        def start(command: list[str], **options: Any) -> "subprocess.Popen[bytes]":
            """Start a stand-in for one of PipeWire's tools."""
            code = (
                [DUMP, capture._name]
                if "pw-dump" in command
                else [
                    "import sys, time; sys.stdout.buffer.write(bytes(8)); "
                    "sys.stdout.flush(); time.sleep(60)"
                ]
            )
            started.append(popen([sys.executable, "-c", *code], **options))
            return started[-1]

        monkeypatch.setattr(programsound, "available", lambda: True)
        monkeypatch.setattr(programsound, "_takes_raw", lambda: False)
        monkeypatch.setattr(programsound, "START_TIMEOUT", PATIENCE)
        monkeypatch.setattr(programsound, "_connect", lambda *pair: linked.append(pair))
        monkeypatch.setattr("subprocess.Popen", start)
        capture = ProgramCapture(of_program("vlc"), lambda when, sound: sounds.append(sound))
        capture.start()
        deadline = time.monotonic() + PATIENCE
        while (len(linked) < 4 or not sounds) and time.monotonic() < deadline:
            time.sleep(0.01)
        capture.stop()
        assert sorted(linked) == [(21, 11), (22, 12), (41, 11), (42, 12)]
        assert b"".join(sounds) == bytes(8)
        assert len(started) == 2 and all(one.poll() is not None for one in started)

    def test_no_tools(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Checks: a computer without PipeWire's tools.
        Expected: an error that names the package.
        """
        monkeypatch.setattr(programsound, "available", lambda: False)
        with pytest.raises(LoopbackError, match="pipewire-bin"):
            ProgramCapture(of_program("vlc"), lambda when, sound: None).start()

    def test_recorder_ends(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Checks: pw-record ends at once with an error, while pw-dump goes on.
        Expected: that error, and nothing is left running.
        """
        popen, started = subprocess.Popen, []

        def start(command: list[str], **options: Any) -> "subprocess.Popen[bytes]":
            """Stand in for both tools."""
            code = (
                "import time; time.sleep(60)"
                if "pw-dump" in command
                else "import sys; sys.exit('no such format')"
            )
            started.append(popen([sys.executable, "-c", code], **options))
            return started[-1]

        monkeypatch.setattr(programsound, "available", lambda: True)
        monkeypatch.setattr(programsound, "_takes_raw", lambda: False)
        monkeypatch.setattr(programsound, "START_TIMEOUT", PATIENCE)
        monkeypatch.setattr("subprocess.Popen", start)
        with pytest.raises(LoopbackError, match="no such format"):
            ProgramCapture(of_program("vlc"), lambda when, sound: None).start()
        assert len(started) == 2 and all(one.poll() is not None for one in started)
