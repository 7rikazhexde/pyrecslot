"""Recording several windows of a Mac at the same time, with one helper for ScreenCaptureKit."""

import time
from collections.abc import Callable, Sequence
from dataclasses import replace
from pathlib import Path

from pyrecslot.recording.ffrecord import CaptureOptions
from pyrecslot.recording.macmute import Mute
from pyrecslot.recording.sckrecord import Muting, Screen, ScreenCaptureKitRecorder, mac_screen
from pyrecslot.recording.severalwindows import SeveralWindowsRecorder


class ScreenCaptureKitWindows(SeveralWindowsRecorder):
    """Several recordings with ScreenCaptureKit."""

    _failure = "sck_failed"

    def __init__(
        self,
        options: Sequence[CaptureOptions],
        folder: Path,
        *,
        screen: Callable[[], Screen] = mac_screen,
        sleep: Callable[[float], None] = time.sleep,
        mute: Callable[[], Muting] = Mute,
    ) -> None:
        """Set up the recordings.

        Args:
            options: What to record, one for each window.
            folder: Where the files are made.
            screen: Opens the screen of this Mac.
            sleep: Waits between two pictures.
            mute: Makes what silences the speakers.
        """
        self._make_screen = screen
        self._opened: Screen | None = None
        super().__init__(
            [
                # The speakers are one thing for all of them.
                ScreenCaptureKitRecorder(
                    replace(one, mute=False),
                    folder,
                    screen=self._screen,
                    sleep=sleep,
                    number=number,
                )
                for number, one in enumerate(options, 1)
            ],
            mute() if options[0].mute else None,
        )

    def _screen(self) -> Screen:
        """The screen that all share, so that one helper records them all."""
        if self._opened is None:
            self._opened = self._make_screen()
        return self._opened
