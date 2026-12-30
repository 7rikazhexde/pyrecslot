"""What several recordings of a Mac at overlapping times must share.

Two helpers for ScreenCaptureKit would disturb each other, and the speakers are one thing: the
first recording to end must not put the sound back while another still wants it off.
"""

import threading
from collections.abc import Callable

from pyrecslot.recording.macmute import Mute
from pyrecslot.recording.sckrecord import Muting, Screen, mac_screen


class SharedMac:
    """The screen and the speakers of this Mac, for all reservations of one process."""

    def __init__(
        self,
        make_screen: Callable[[], Screen] = mac_screen,
        make_mute: Callable[[], Muting] = Mute,
    ) -> None:
        """Set up without opening anything.

        Args:
            make_screen: Opens the screen of this Mac.
            make_mute: Makes what silences the speakers.
        """
        self._make_screen = make_screen
        self._make_mute = make_mute
        self._lock = threading.Lock()
        self._opened: Screen | None = None
        self._speakers: Muting | None = None
        self._silent = False
        self._holding: set[object] = set()

    def screen(self) -> Screen:
        """The screen, the same for everyone."""
        with self._lock:
            if self._opened is None:
                self._opened = self._make_screen()
            return self._opened

    def mute(self) -> Muting:
        """The speakers for one recording."""
        return _Share(self)

    def hold(self, who: object) -> bool:
        """Silence the speakers for ``who``; whether they are silent."""
        with self._lock:
            self._holding.add(who)
            if self._speakers is None:
                self._speakers = self._make_mute()
                self._silent = self._speakers.start()
            return self._silent

    def let_go(self, who: object) -> bool:
        """Put the sound back if ``who`` was the last one; whether that worked."""
        with self._lock:
            self._holding.discard(who)
            if self._holding or self._speakers is None:
                return True
            speakers, self._speakers = self._speakers, None
            return speakers.stop()


class _Share:
    """The speakers, silent as long as one of the recordings wants that."""

    def __init__(self, mac: SharedMac) -> None:
        """Set up a share of ``mac``."""
        self._mac = mac

    def start(self) -> bool:
        """Silence them; whether that worked."""
        return self._mac.hold(self)

    def stop(self) -> bool:
        """Put the sound back, unless another recording goes on; whether that worked."""
        return self._mac.let_go(self)
