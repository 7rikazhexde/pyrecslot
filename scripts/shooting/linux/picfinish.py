"""picfinish.py WORK LANG PICTURE...: cut the windows out of the pictures of the desktop, with clear
corners.

Reads raw/PICTURE-LANG.png and the place of the window (.txt) from the work folder, writes
out/linux-*.png. "before" makes the three pictures of the recording itself: the window, its corners
and the cut picture.
"""

import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

WIDTH = {"crop": 1600, "auto": 1600, "adjust": 1600, "settings": 1000, "versions": 896}
NAME = {"crop": "crop-select", "auto": "crop-auto", "adjust": "crop-adjust"}
PLAIN = 41  # the gray of a dialog, in red, green and blue


def rounded(picture, width, radius, bottom):
    """The picture in this width; outside the round corners it is clear."""
    picture = picture.resize((width, round(picture.height * width / picture.width)), Image.LANCZOS)
    mask = Image.new("L", (picture.width * 4, picture.height * 4), 0)
    box = (0, 0, mask.width - 1, mask.height - 1)
    corners = (True, True, bottom, bottom)
    ImageDraw.Draw(mask).rounded_rectangle(box, radius * 4, 255, corners=corners)
    picture = picture.convert("RGBA")
    picture.putalpha(mask.resize(picture.size, Image.LANCZOS))
    clear = Image.new("RGBA", picture.size)  # nothing of the background stays under a clear corner
    return Image.composite(picture, clear, picture.getchannel("A").point(lambda a: 255 * (a > 0)))


def dialog(picture):
    """The left, upper, right and lower edge of the gray dialog in the middle of a window."""
    like = abs(np.asarray(picture).astype(int) - PLAIN).max(2) <= 2
    middle = like.shape[1] // 2
    rows = np.where(like[:, middle - 300 : middle + 300].mean(1) > 0.6)[0]
    center = (rows.min() + rows.max()) // 2
    columns = np.where(like[center - 60 : center + 60].mean(0) > 0.3)[0]
    return columns.min(), rows.min(), columns.max() + 1, rows.max() + 1


def main():
    work, lang, names = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]
    out = work / "out"
    for name in names:
        picture = Image.open(work / "raw" / f"{name}-{lang}.png").convert("RGB")
        x, y, w, h = map(int, (work / "raw" / f"{name}-{lang}.txt").read_text().split())
        window = picture.crop((x, y, x + w, y + h))
        width = WIDTH.get(name, 1400)
        if name == "choose-window":  # the dialog of the desktop, always in the same place
            done = rounded(picture.crop((1060, 452, 2380, 1452)), 1100, 25, True)
        elif name in ("settings", "versions"):
            done = rounded(
                window.crop(dialog(window)), width, 42 if name == "settings" else 63.6, True
            )
        else:
            done = rounded(window, width, 20 if width == 1400 else 18, False)
        target = out / f"linux-{NAME.get(name, name)}-{lang}.png"
        done.save(target, optimize=True)
        print(target.name, *done.size)


def before():
    """The picture of the recorded window, its two left corners in large."""
    work = Path(sys.argv[1])
    raw = work / "raw" / "before.png"
    cut = [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-ss",
        "9",
        "-i",
        work / "v" / "rec.mp4",
        "-frames:v",
        "1",
        raw,
    ]
    subprocess.run(cut, check=True)
    window = Image.open(raw).convert("RGB")
    window.save(work / "out" / "linux-crop-before.png", optimize=True)
    bar = window.height - 720
    window.crop((0, bar, 1280, window.height)).resize((640, 360), Image.LANCZOS).save(
        work / "out" / "linux-crop-after.png", optimize=True
    )
    corners = Image.new("RGBA", (840, 400), (255, 255, 255, 0))
    for left, top in ((0, 0), (440, window.height - 40)):
        corners.paste(
            window.crop((0, top, 40, top + 40)).resize((400, 400), Image.NEAREST), (left, 0)
        )
    corners.save(work / "out" / "linux-corners.png", optimize=True)
    print("linux-crop-before.png linux-crop-after.png linux-corners.png")


if __name__ == "__main__":
    before() if sys.argv[3:] == ["before"] else main()
