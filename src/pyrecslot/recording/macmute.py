"""Muting the speakers of a Mac while it records, and putting the sound back.

A process of its own mutes and waits: when its pipe closes, it puts the sound back. The pipe
also closes when pyrecslot is killed, so that no crash leaves the Mac silent. ScreenCaptureKit
takes the sound before it reaches the speakers, so the recording has it all the same.
"""

import contextlib
import select
import signal
import subprocess
import sys
from typing import IO, Protocol

ANSWER_SECONDS = 5.0
LOOK_SECONDS = 1.0


class Speakers(Protocol):
    """The output devices for the sound."""

    def current(self) -> int:
        """The device that plays now; 0 if there is none."""
        ...  # the device that plays now, 0 if there is none

    def mute(self, device: int) -> bool | None:
        """Silence a device.

        Returns:
            True if it is silent now, None if it was before, False if it cannot be done.
        """
        ...  # None: it was silent, False: it cannot

    def restore(self, device: int) -> None:
        """Put the sound of a device back."""
        ...


# ------------------------------------------------------------------ the process


def _code(text: str) -> int:
    """The four letters that CoreAudio uses as a name, as a number."""
    return int.from_bytes(text.encode("ascii"), "big")


class CoreAudio:
    """The output devices of macOS.

    A device without a mute switch gets the volume 0.
    """

    def __init__(self) -> None:
        """Open CoreAudio."""
        import ctypes

        class Address(ctypes.Structure):
            """AudioObjectPropertyAddress of CoreAudio: which property is meant."""

            _fields_ = [(name, ctypes.c_uint32) for name in ("selector", "scope", "element")]

        self._ctypes = ctypes
        self._address = Address
        self._library = ctypes.CDLL("/System/Library/Frameworks/CoreAudio.framework/CoreAudio")
        # What was changed: the device, then the switch or the volumes as they were.
        self._before: dict[int, list[tuple[str, int, float]]] = {}

    def _get(
        self, device: int, selector: str, scope: str, element: int, kind: type
    ) -> float | None:
        """Read a property of a device.

        Args:
            device: The device.
            selector: The four letters of the property.
            scope: The four letters of its part, such as "outp" for the output.
            element: The channel; 0 for the whole device.
            kind: The type of the value.

        Returns:
            The value, or None if the device does not have it.
        """
        c = self._ctypes
        address = self._address(_code(selector), _code(scope), element)
        value, size = kind(), c.c_uint32(c.sizeof(kind))
        failed = self._library.AudioObjectGetPropertyData(
            c.c_uint32(device), c.byref(address), 0, None, c.byref(size), c.byref(value)
        )
        return None if failed else value.value

    def _set(self, device: int, selector: str, element: int, value: float) -> bool:
        """Set the mute switch or the volume of a device; whether it worked."""
        c = self._ctypes
        address = self._address(_code(selector), _code("outp"), element)
        data = c.c_uint32(int(value)) if selector == "mute" else c.c_float(value)
        return not self._library.AudioObjectSetPropertyData(
            c.c_uint32(device), c.byref(address), 0, None, c.c_uint32(c.sizeof(data)), c.byref(data)
        )

    def current(self) -> int:
        """The device that plays now; 0 if there is none."""
        # 1 is the object that stands for the whole system.
        return int(self._get(1, "dOut", "glob", 0, self._ctypes.c_uint32) or 0)

    def mute(self, device: int) -> bool | None:
        """Silence a device, and keep how it was.

        Returns:
            True if it is silent now, None if it was before, False if it cannot be done.
        """
        switch = self._get(device, "mute", "outp", 0, self._ctypes.c_uint32)
        if switch:
            return None
        if switch is not None and self._set(device, "mute", 0, 1):
            self._before[device] = [("mute", 0, 0)]
            return True
        # The whole device, or else its left and right side.
        for elements in ((0,), (1, 2)):
            volumes = [
                (element, volume)
                for element in elements
                if (volume := self._get(device, "volm", "outp", element, self._ctypes.c_float))
                is not None
            ]
            if volumes and not any(volume for _, volume in volumes):
                return None
            changed = [("volm", e, v) for e, v in volumes if self._set(device, "volm", e, 0)]
            if changed:
                self._before[device] = changed
                return True
        return False

    def restore(self, device: int) -> None:
        """Put the sound of a device back, unless somebody changed it meanwhile."""
        for selector, element, value in self._before.pop(device, []):
            kind = self._ctypes.c_uint32 if selector == "mute" else self._ctypes.c_float
            now = self._get(device, selector, "outp", element, kind)
            # Somebody who turned the sound on or up meanwhile keeps that.
            if now == (1 if selector == "mute" else 0):
                self._set(device, selector, element, value)


def guard(speakers: Speakers, requests: IO[bytes], answers: IO[bytes]) -> None:
    """Mute until ``requests`` closes, also what is plugged in meanwhile.

    Args:
        speakers: The output devices.
        requests: Its end is the sign to put the sound back.
        answers: Gets whether the speakers are silent, and later whether the sound is back.
    """
    seen: list[int] = []
    try:
        while True:
            device = speakers.current()
            # Each device once: who turns the sound on again wants to hear it.
            if device not in seen:
                seen.append(device)
                done = speakers.mute(device) is not False if device else False
                if len(seen) == 1:
                    with contextlib.suppress(OSError):
                        answers.write(b"1" if done else b"0")
                        answers.flush()
            if select.select([requests], [], [], LOOK_SECONDS)[0]:
                return
    finally:
        for device in seen:
            speakers.restore(device)


def main() -> None:
    """Mute the Mac until the input closes."""

    def leave(number: int, frame: object) -> None:
        """End the program in the usual way, so that the sound comes back."""
        raise SystemExit

    signal.signal(signal.SIGTERM, leave)  # logging out, for example
    signal.signal(signal.SIGHUP, leave)
    guard(CoreAudio(), sys.stdin.buffer, sys.stdout.buffer)


# --------------------------------------------------------------- pyrecslot's side


class Mute:
    """Silent speakers from ``start`` to ``stop``."""

    def __init__(self, command: list[str] | None = None) -> None:
        """Prepare to mute; ``command`` starts the process that does it."""
        self._command = command or [sys.executable, "-m", "pyrecslot.recording.macmute"]
        self._process: subprocess.Popen[bytes] | None = None

    def start(self) -> bool:
        """Silence the speakers.

        It never raises: the recording goes on.

        Returns:
            Whether they are silent now.
        """
        try:
            process = subprocess.Popen(
                self._command,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                start_new_session=True,  # Ctrl+C is for pyrecslot
            )
        except OSError:
            return False
        self._process = process
        assert process.stdout is not None
        if not select.select([process.stdout], [], [], ANSWER_SECONDS)[0]:
            return False
        return process.stdout.read(1) == b"1"

    def stop(self) -> bool:
        """Put the sound back.

        Returns:
            Whether that is done.
        """
        process, self._process = self._process, None
        if process is None:
            return True
        assert process.stdin is not None and process.stdout is not None
        with contextlib.suppress(OSError):
            process.stdin.close()
        process.stdout.close()
        try:
            return process.wait(ANSWER_SECONDS) == 0
        except subprocess.TimeoutExpired:
            return False  # it is still at it, and not killed for that reason


if __name__ == "__main__":
    main()
