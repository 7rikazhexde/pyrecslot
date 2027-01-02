"""picfinish.py LANG NAME...: cut the pictures of raw/ -> out/, in their own size, clear corners.

The settings are joined from two pictures, the upper and the lower end.
"""

import sys

import numpy as np
from lib import OUT, RAW, say
from PIL import Image, ImageDraw

NAMES = {  # the scene and its names in the docs
    "gui": ("gui", "gui-dark"),
    "light": ("gui-light",),
    "window": ("win-window",),
    "several": ("win-several",),
    "log": ("gui-log",),
    "crop": ("crop-select",),
    "settings": ("settings",),
    "update": ("update",),
    "about": ("about",),
    "versions": ("versions",),
}
WINDOW, DIALOG = 8, 28  # the radius of the corners


def rounded(image, radius):
    """The picture with clear, smooth corners."""
    mask = Image.new("L", (image.width * 8, image.height * 8), 0)
    box = (0, 0, mask.width - 1, mask.height - 1)
    ImageDraw.Draw(mask).rounded_rectangle(box, radius * 8, fill=255)
    out = image.convert("RGBA")
    out.putalpha(mask.resize(image.size, Image.LANCZOS))
    return out


def load(name, lang):
    return Image.open(RAW / f"{name}-{lang}.png").convert("RGB")


def dialog(image):
    """The left, upper, right and lower edge of the dialog in front, and its color."""
    dots = np.asarray(image).astype(int)
    h, w = dots.shape[:2]
    color = dots[h // 2 - 100 if h < 900 else 75, w // 2 + 130]
    same = abs(dots - color).max(axis=2) <= 1
    columns = np.where(same.mean(axis=0) > 0.15)[0]
    rows = np.where(same[:, columns[0] : columns[-1]].mean(axis=1) > 0.5)[0]
    box = (columns[0], rows[0], columns[-1] + 1, rows[-1] + 1)
    return tuple(map(int, box)), tuple(map(int, color))


def settings(lang):
    """The upper and the lower picture, joined where they show the same."""
    top, low = load("settings", lang), load("settings-end", lang)
    (x0, y0, x1, y1), color = dialog(top)
    a, b = (np.asarray(i).astype(int)[:, x0 + 10 : x1 - 45] for i in (top, low))
    first, last, cut = 135, 900, 600
    off = {s: abs(a[first + s : last] - b[first : last - s]).mean() for s in range(20, 500)}
    shift = min(off, key=off.get)
    say(f"settings: joined at {shift}, difference {off[shift]:.3f}")
    out = Image.new("RGB", (x1 - x0, y1 - y0 + shift))
    out.paste(top.crop((x0, y0, x1, cut + shift)), (0, 0))
    out.paste(low.crop((x0, cut, x1, y1)), (0, cut + shift - y0))
    out.paste(color, (out.width - 38, 70, out.width - 22, out.height - 60))  # the scroll bar
    return rounded(out, DIALOG)


def finish(lang, names):
    for name in names:
        if name == "settings":
            done = settings(lang)
        elif name in ("about", "versions"):
            image = load(name, lang)
            done = rounded(image.crop(dialog(image)[0]), DIALOG)
        elif name == "update":  # the line with the link only
            done = load(name, lang).crop((0, 31, 1000, 101))
        else:
            done = rounded(load(name, lang), WINDOW)
        for target in NAMES[name]:
            done.save(OUT / f"{target}-{lang}.png", optimize=True)
            say(f"{target}-{lang}.png", *done.size)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("ja", "en") or set(sys.argv[2:]) - set(NAMES):
        sys.exit(f"{__doc__}\nNAME: {' '.join(NAMES)}")
    finish(sys.argv[1], sys.argv[2:])
