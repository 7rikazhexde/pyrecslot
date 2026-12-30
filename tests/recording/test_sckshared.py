"""Tests for the screen and the speakers that several recordings of a Mac share."""

from pyrecslot.recording.sckshared import SharedMac
from tests.recording.test_sckrecord import FakeScreen


class Speakers:
    """Speakers that note what is done with them."""

    def __init__(self, calls: list[str], works: bool = True) -> None:
        """Set up speakers that can be muted, or not."""
        self._calls, self._works = calls, works

    def start(self) -> bool:
        """Note it; whether they are silent."""
        self._calls.append("off")
        return self._works

    def stop(self) -> bool:
        """Note it."""
        self._calls.append("on")
        return True


def test_one_screen() -> None:
    """Checks: the screen for two recordings.
    Expected: the same, so that one helper records both.
    """
    mac = SharedMac(FakeScreen)
    assert mac.screen() is mac.screen()


def test_the_last_one_puts_the_sound_back() -> None:
    """Checks: two shares that begin and end at different times, and one ended twice.
    Expected: muted with the first and back with the last; afterwards it works again.
    """
    calls: list[str] = []
    mac = SharedMac(FakeScreen, lambda: Speakers(calls))
    first, second = mac.mute(), mac.mute()
    assert first.start() and second.start() and first.stop() and first.stop()
    assert calls == ["off"]
    assert second.stop()
    assert calls == ["off", "on"]
    assert first.start() and first.stop()
    assert calls == ["off", "on"] * 2


def test_speakers_that_cannot_be_muted() -> None:
    """Checks: a device that cannot be muted, for two recordings.
    Expected: both are told; the process that waits for another device ends with the last one.
    """
    calls: list[str] = []
    mac = SharedMac(FakeScreen, lambda: Speakers(calls, works=False))
    first, second = mac.mute(), mac.mute()
    assert not first.start() and not second.start()
    assert first.stop() and calls == ["off"]
    assert second.stop() and calls == ["off", "on"]
