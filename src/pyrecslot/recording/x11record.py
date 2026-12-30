"""Recording on a Linux desktop with X11: ffmpeg takes the picture with ``x11grab``.

Unlike Windows, X11 gives a picture whenever ffmpeg asks for one, also of a still window.
"""

import os
import shutil
from collections.abc import Callable
from pathlib import Path

from pyrecslot.processes import launchers
from pyrecslot.recording import x11
from pyrecslot.recording.captureerror import CaptureError
from pyrecslot.recording.ffrecord import (
    FPS,
    CaptureOptions,
    FfmpegRecorder,
    SoundCapture,
    _output,
    _pick_display,
    _Source,
    can_encode,
    nvenc_args,
)
from pyrecslot.recording.loopback import OnSound
from pyrecslot.recording.programsound import ProgramCapture, available, of_window
from pyrecslot.recording.pulse import PulseCapture
from pyrecslot.recording.screens import Displays, Windows
from pyrecslot.recording.windowchoice import find

# Without a GPU the CPU encodes, which has enough to do with the program that is recorded.
CPU_FPS = 30
# ffmpeg would first collect pictures to learn what they look like. The first one would then be old
# when it comes, up to 0.3 seconds for a small window, and the sound would be early by that.
_AT_ONCE = ("-probesize", "32", "-analyzeduration", "0")
# The colors of HD video, named in the file, so that players do not guess.
COLORS = "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
_COLOR_NAMES = ("-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709")


def find_encoder(ffmpeg: str | None) -> tuple[str, bool]:
    """Find the ffmpeg to use.

    Returns:
        The path of ffmpeg, and whether an NVIDIA GPU encodes.

    Raises:
        CaptureError: ffmpeg is missing or cannot encode.
    """
    ffmpeg = ffmpeg or shutil.which("ffmpeg")
    if ffmpeg is None:
        raise CaptureError("no_ffmpeg")
    gpu = can_encode(ffmpeg, "h264_nvenc")
    if not gpu and not can_encode(ffmpeg, "libx264"):
        raise CaptureError("no_encoder")
    return ffmpeg, gpu


def picture_rate(gpu: bool) -> int:
    """The pictures per second: fewer when the CPU encodes."""
    return FPS if gpu else CPU_FPS


def encode_args(gpu: bool, width: int) -> list[str]:
    """How a recording is encoded: each picture is written at once."""
    cpu = ("-c:v", "libx264", "-preset", "veryfast", "-tune", "zerolatency", "-crf", "23")
    return [*(nvenc_args(width) if gpu else cpu), *_COLOR_NAMES]


class X11Recorder(FfmpegRecorder):
    """Records on an X11 desktop."""

    def __init__(
        self,
        options: CaptureOptions,
        folder: Path,
        *,
        ffmpeg: str | None = None,
        windows: Windows = x11.list_windows,
        displays: Displays = x11.list_displays,
        sound: Callable[[int, OnSound, bool], SoundCapture] | None = None,
        exists: Callable[[int], bool] = x11.window_exists,
        minimized: Callable[[int], bool] = x11.window_minimized,
        started_by: Callable[[], frozenset[int]] = launchers,
        place: Callable[[int], tuple[int, int] | None] = x11.display_place,
        number: int = 0,
    ) -> None:
        """Set up a recording.

        Args:
            options: What to record.
            folder: Where the file is made.
            ffmpeg: Where ffmpeg is; None to look for it.
            windows: Lists the windows.
            displays: Lists the displays.
            sound: Makes the capture of the sound; None for that of the sound server.
            exists: Whether a window is still open.
            minimized: Whether a window is minimized.
            started_by: The programs that started pyrecslot.
            place: Where a display begins in the picture of the whole desktop.
            number: Which one of several windows it records at the same time; 0 for the only one.
        """
        super().__init__(
            options,
            folder,
            ffmpeg=ffmpeg,
            windows=windows,
            displays=displays,
            sound=sound or self._sound_of,
            exists=exists,
            minimized=minimized,
            started_by=started_by,
            number=number,
        )
        self._place = place
        self._gpu = False
        self._whole: x11.WholeWindow | None = None

    def _sound_of(self, pid: int, on_sound: OnSound, everything: bool) -> SoundCapture:
        """The capture of the sound: that of the program, or of everything for a display."""
        window = self.window
        if not everything and window is not None:
            if available():
                return ProgramCapture(of_window(pid, window.program), on_sound)
            self.speaker_problem = (
                "PipeWire's tools were not found (package pipewire-bin): "
                "the sound of the whole PC is recorded, not only that of the program"
            )
        return PulseCapture(self._ffmpeg or "ffmpeg", on_sound)

    def _use_tools_of(self, other: FfmpegRecorder) -> None:
        """Use what ``other`` found in ``prepare``."""
        super()._use_tools_of(other)
        assert isinstance(other, X11Recorder)
        self._gpu = other._gpu

    def _check_tools(self, ffmpeg: str | None) -> str:
        """Find ffmpeg, and check that it can take pictures from X11.

        Raises:
            CaptureError: It is missing or cannot.
        """
        ffmpeg, self._gpu = find_encoder(ffmpeg)
        if "x11grab" not in _output([ffmpeg, "-hide_banner", "-devices"]):
            raise CaptureError("no_x11grab")
        return ffmpeg

    def _source(self) -> _Source:
        """Find the window or the display as it is now, and how ffmpeg reads it.

        Raises:
            CaptureError: It is not there, or the window is minimized.
        """
        screen = os.environ.get("DISPLAY", "")
        target = self.options.window
        if target is not None:
            window = find(target, self._windows(), self._started_by)
            if window.minimized or self._minimized(window.handle):
                raise CaptureError("window_minimized")
            self.window = window
            self.chosen = f"{window.program}, {window.width} x {window.height}"
            where = ("-window_id", str(window.handle), "-i", screen)
            self._keep_whole(window.handle)
            return _Source("", window.width, window.height, window, where)
        display = _pick_display(self._displays(), self.options.display)
        place = self._place(display.number) if display is not None else None
        if display is None or place is None:
            raise CaptureError("display_missing", number=self.options.display or 1)
        self.chosen = f"display {display.number}, {display.width} x {display.height}"
        size = f"{display.width}x{display.height}"
        where = ("-video_size", size, "-i", f"{screen}+{place[0]},{place[1]}")
        return _Source("", display.width, display.height, None, where)

    def _keep_whole(self, handle: int) -> None:
        """Have X11 keep the picture of the window complete, instead of the last one."""
        self._let_go()
        self._whole = x11.WholeWindow(handle)

    def _let_go(self) -> None:
        """Stop keeping the picture of a window complete."""
        whole, self._whole = self._whole, None
        if whole is not None:
            whole.close()

    def _picture_args(self, source: _Source, rate: int | None) -> tuple[list[str], str]:
        """The arguments that make ffmpeg take single pictures, without the mouse pointer."""
        grab = ["-f", "x11grab", *_AT_ONCE, "-draw_mouse", "0", "-framerate", str(rate or 10)]
        return [*grab, *source.inputs], "[0:v]format=bgra"

    def _record_args(self, source: _Source) -> list[str]:
        """The arguments that make ffmpeg record the picture."""
        # An even size, as the encoder needs one.
        graph = f"[0:v]crop=trunc(iw/2)*2:trunc(ih/2)*2:0:0,{COLORS},showinfo=checksum=0"
        return [
            *(
                "-f",
                "x11grab",
                *_AT_ONCE,
                "-framerate",
                str(picture_rate(self._gpu)),
                *source.inputs,
            ),
            *("-filter_complex", graph, "-fps_mode", "passthrough"),
            *encode_args(self._gpu, source.width),
        ]

    def release(self) -> None:
        """Let go of the window; also needed when nothing is recorded after ``prepare``."""
        self._let_go()
