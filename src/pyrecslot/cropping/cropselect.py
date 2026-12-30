"""Choosing a crop rectangle by hand: frames from the video and the geometry.

The GUI shows a frame scaled down to fit and lets the user drag a rectangle on
it. Everything here is kept in the video's own pixels; the GUI converts to and
from its display size with ``Scale``. Frames are extracted with ffmpeg, so this
needs nothing beyond the standard library.
"""

import json
import shutil
from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

from pyrecslot.cropping.crop import CropRect
from pyrecslot.cropping.cropdetect import CommandRunner, DetectError, run_capture
from pyrecslot.i18n import t

DEFAULT_FPS = 30.0
MIN_SIZE = 2  # the smallest width and height of a frame
GRAB_DISTANCE = 8  # how close to an edge counts as on it, in pixels of the display


@dataclass(frozen=True)
class VideoFacts:
    """What the screen for choosing needs to know about a video.

    Attributes:
        width: The width in pixels.
        height: The height in pixels.
        duration: The length in seconds.
        fps: The frames per second.
    """

    width: int
    height: int
    duration: float
    fps: float

    @property
    def frame_seconds(self) -> float:
        """How long one frame is shown, in seconds."""
        return 1 / self.fps if self.fps > 0 else 1 / DEFAULT_FPS


@dataclass(frozen=True)
class Scale:
    """The size of a frame on the display.

    Attributes:
        video_width: The width of the video in its own pixels.
        video_height: The height of the video in its own pixels.
        display_width: The width it is shown at.
    """

    video_width: int
    video_height: int
    display_width: float

    @property
    def factor(self) -> float:
        """How much larger the frame is shown than it is."""
        return self.display_width / self.video_width

    @property
    def display_height(self) -> float:
        """The height it is shown at."""
        return self.video_height * self.factor

    def to_video(self, x: float, y: float) -> tuple[int, int]:
        """A display position as video pixels, clamped to the video."""
        vx = round(x / self.factor)
        vy = round(y / self.factor)
        return min(max(vx, 0), self.video_width), min(max(vy, 0), self.video_height)

    def to_display(self, rect: CropRect) -> tuple[float, float, float, float]:
        """(left, top, width, height) of ``rect`` on the display."""
        f = self.factor
        return rect.x * f, rect.y * f, rect.width * f, rect.height * f


def rect_between(a: tuple[int, int], b: tuple[int, int]) -> CropRect | None:
    """The rectangle with corners ``a`` and ``b`` (any order), or None if it is empty."""
    left, right = sorted((a[0], b[0]))
    top, bottom = sorted((a[1], b[1]))
    if right - left < MIN_SIZE or bottom - top < MIN_SIZE:
        return None
    return CropRect(right - left, bottom - top, left, top)


def clamp_rect(rect: CropRect, width: int, height: int) -> CropRect | None:
    """``rect`` cut to the video, or None if nothing of it is left."""
    left = min(max(rect.x, 0), width)
    top = min(max(rect.y, 0), height)
    right = min(rect.x + rect.width, width)
    bottom = min(rect.y + rect.height, height)
    return rect_between((left, top), (right, bottom))


@dataclass(frozen=True)
class Grip:
    """What a drag or an arrow key moves: one edge, the two at a corner, or the whole frame.

    Attributes:
        horizontal: -1 for the left edge, 1 for the right one, 0 for neither.
        vertical: -1 for the top edge, 1 for the bottom one, 0 for neither.
    """

    horizontal: int = 0
    vertical: int = 0


WHOLE = Grip()


def _side(position: float, start: float, size: float) -> int:
    """Which edge along one axis a position is on: -1, 1, or 0 for neither."""
    # A small frame keeps room in its middle, so that it can still be moved.
    reach = min(GRAB_DISTANCE, size / 4)
    if position <= start + reach:
        return -1
    return 1 if position >= start + size - reach else 0


def grip_at(
    scale: Scale, rect: CropRect, x: float, y: float, adjust_only: bool = False
) -> Grip | None:
    """Find what a drag from a position moves.

    Args:
        scale: How the video is shown.
        rect: The frame.
        x: The position on the display.
        y: The position on the display.
        adjust_only: Never draw: outside the frame, take the edge or corner on that side. Without
            it, a frame that fills the video cannot be moved, so a drag inside it draws.

    Returns:
        What is moved, or None if a new frame is drawn.
    """
    left, top, width, height = scale.to_display(rect)
    grip = Grip(_side(x, left, width), _side(y, top, height))
    if adjust_only:
        return grip
    if not (
        left - GRAB_DISTANCE <= x <= left + width + GRAB_DISTANCE
        and top - GRAB_DISTANCE <= y <= top + height + GRAB_DISTANCE
    ):
        return None
    fills = (rect.width, rect.height) == (scale.video_width, scale.video_height)
    return None if fills and grip == WHOLE else grip


def _move_side(side: int, start: int, size: int, by: int, limit: int) -> tuple[int, int]:
    """The new start and size along one axis of a video that is ``limit`` long."""
    end = start + size
    if side < 0:
        start = min(max(start + by, 0), end - MIN_SIZE)
    elif side > 0:
        end = max(min(end + by, limit), start + MIN_SIZE)
    return start, end - start


def move_rect(rect: CropRect, grip: Grip, by: tuple[int, int], width: int, height: int) -> CropRect:
    """``rect`` with ``grip`` moved by video pixels, inside a video of this size.

    An edge stops before the opposite one; the whole frame keeps its size.
    """
    if grip == WHOLE:
        x = min(max(rect.x + by[0], 0), width - rect.width)
        y = min(max(rect.y + by[1], 0), height - rect.height)
        return CropRect(rect.width, rect.height, x, y)
    x, new_width = _move_side(grip.horizontal, rect.x, rect.width, by[0], width)
    y, new_height = _move_side(grip.vertical, rect.y, rect.height, by[1], height)
    return CropRect(new_width, new_height, x, y)


def grip_point(rect: CropRect, grip: Grip, near: tuple[int, int]) -> tuple[int, int]:
    """The pixel to look at while ``grip`` moves: on that edge, as close to ``near`` as it gets."""

    def along(side: int, start: int, size: int, position: int) -> int:
        """The pixel along one axis: on the edge ``side``, or the nearest one of the frame."""
        last = start + size - 1
        if side:
            return start if side < 0 else last
        return min(max(position, start), last)

    return (
        along(grip.horizontal, rect.x, rect.width, near[0]),
        along(grip.vertical, rect.y, rect.height, near[1]),
    )


def rect_text(rect: CropRect) -> str:
    """The ``W:H:X:Y`` form used for presets."""
    return f"{rect.width}:{rect.height}:{rect.x}:{rect.y}"


@dataclass(frozen=True)
class Lens:
    """Where to place an enlarged copy of the frame so ``center`` sits in a square view.

    Attributes:
        zoom: How many times larger the copy is.
        size: The width and height of the view.
    """

    zoom: int
    size: int

    def placement(
        self, center: tuple[int, int], video_width: int, video_height: int
    ) -> tuple[float, float, float, float]:
        """(left, top, width, height) of the enlarged frame inside the view."""
        x, y = center
        half = self.size / 2
        return (
            half - (x + 0.5) * self.zoom,
            half - (y + 0.5) * self.zoom,
            video_width * self.zoom,
            video_height * self.zoom,
        )


def _fps(text: str) -> float:
    """Read ffprobe's frame rate, such as "30000/1001"; the default if it is none."""
    try:
        value = Fraction(text)
    except (ValueError, ZeroDivisionError):
        return DEFAULT_FPS
    return float(value) if value > 0 else DEFAULT_FPS


@dataclass
class FrameSource:
    """Reads facts and single frames of one video with ffprobe/ffmpeg.

    Attributes:
        path: The video.
        ffmpeg: Where ffmpeg is; None to look for it.
        ffprobe: Where ffprobe is; None to look for it.
        run: Runs a command and captures its output.
    """

    path: Path
    ffmpeg: str | None = None
    ffprobe: str | None = None
    run: CommandRunner = run_capture

    def __post_init__(self) -> None:
        """Look for ffmpeg and ffprobe if their places were not given."""
        self.ffmpeg = self.ffmpeg or shutil.which("ffmpeg")
        self.ffprobe = self.ffprobe or shutil.which("ffprobe")

    def facts(self) -> VideoFacts:
        """Read the size, the length and the frame rate.

        Raises:
            DetectError: ffprobe is missing or cannot read the video.
        """
        if self.ffprobe is None:
            raise DetectError(t("error.ffprobe_missing"))
        code, out, err = self.run(
            [
                self.ffprobe,
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_entries",
                "stream=width,height,avg_frame_rate:format=duration",
                "-of",
                "json",
                str(self.path),
            ]
        )
        try:
            info = json.loads(out.decode("utf-8"))
            stream = info["streams"][0]
            return VideoFacts(
                int(stream["width"]),
                int(stream["height"]),
                float(info["format"]["duration"]),
                _fps(str(stream.get("avg_frame_rate", ""))),
            )
        except (ValueError, KeyError, IndexError, TypeError):
            reason = err.strip().splitlines()[-1] if err.strip() else f"exit code {code}"
            raise DetectError(t("error.video_unreadable", path=self.path, reason=reason)) from None

    def frame_command(self, seconds: float) -> list[str]:
        """The command that writes the frame at ``seconds`` as a PNG to its output."""
        return [
            self.ffmpeg or "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-ss",
            f"{max(0.0, seconds):.3f}",
            "-i",
            str(self.path),
            "-frames:v",
            "1",
            "-f",
            "image2pipe",
            "-c:v",
            "png",
            "-",
        ]

    def frame(self, seconds: float) -> bytes:
        """The frame at ``seconds`` as PNG bytes, in the video's own size.

        Raises:
            DetectError: ffmpeg is missing or gave no frame.
        """
        if self.ffmpeg is None:
            raise DetectError(t("error.ffmpeg_missing"))
        code, out, err = self.run(self.frame_command(seconds))
        if code != 0 or not out:
            lines: Sequence[str] = err.strip().splitlines() or [f"exit code {code}"]
            raise DetectError(
                t("error.detect.frame_unreadable", seconds=f"{seconds:.2f}", reason=lines[-1])
            )
        return out
