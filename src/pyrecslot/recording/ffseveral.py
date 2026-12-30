"""Recording several windows at the same time on Windows and Linux, with an ffmpeg for each."""

from collections.abc import Callable, Sequence
from pathlib import Path

from pyrecslot.recording.ffrecord import CaptureOptions, FfmpegRecorder
from pyrecslot.recording.severalwindows import SeveralWindowsRecorder


class FfmpegWindows(SeveralWindowsRecorder):
    """Several recordings with ffmpeg."""

    def __init__(
        self,
        options: Sequence[CaptureOptions],
        folder: Path,
        *,
        make: Callable[..., FfmpegRecorder] = FfmpegRecorder,
    ) -> None:
        """Set up the recordings.

        Args:
            options: What to record, one for each window.
            folder: Where the files are made.
            make: Makes what records one window; it depends on the system.
        """
        self._recorders = [make(one, folder, number=n) for n, one in enumerate(options, 1)]
        # Each looks with an ffmpeg of its own. One after the other could take longer than the
        # time that is left until the start.
        super().__init__(self._recorders, look_together=True)

    def prepare(self) -> None:
        """Check once that ffmpeg can record here at all.

        On Wayland the user then chooses the windows, one after the other.
        """
        first, *others = self._recorders
        first.prepare()
        for one in others:
            one.prepare(first)
