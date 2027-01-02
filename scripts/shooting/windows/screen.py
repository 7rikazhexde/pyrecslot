"""screen.py look LANG: what is on the film of the whole screen beside the two windows, when, where?

For nvidia-flow only. "Strange" is every dot that is not the plain color and lies outside the two
windows and their shadows. The messages of NVIDIA App are strange, too: "look" tells their time and
place, and raw/mask-nvidia-flow-LANG.json allows only these. encode.py reads that file, paints the
small picture of the screen in the message black, and makes no film if anything else is strange.
"""

import json
import sys

import numpy as np
from lay import Turns, end, reader, writer
from lib import RAW, say

SHADOW = 48  # the shadow of a window, in dots
SMALL = [1648, 124, 1700, 176]  # the small picture in a message of NVIDIA App
LOW = np.array([0x18, 0x14, 0x10], np.uint8) - np.uint8(3)  # blue, green, red of the plain color


def load(lang):
    film = RAW / f"film-nvidia-flow-{lang}.mkv"
    return film, json.loads(film.with_suffix(".json").read_text())


def frames(film, plan):
    """Every picture. A film that was read only in part proves nothing."""
    w, h = plan["size"]
    read, n = reader(film, "-vf", "fps=60"), 0
    while len(data := read.stdout.read(w * h * 3)) == w * h * 3:
        yield np.frombuffer(data, np.uint8).reshape(h, w, 3)
        n += 1
    end(read)
    if abs(n - plan["seconds"] * 60) > 30:
        raise SystemExit(f"NOT USED: {n} pictures instead of {plan['seconds'] * 60}")


def outside(plan):
    w, h = plan["size"]
    free = np.ones((h, w), bool)
    for x, y, wide, high in plan["windows"]:
        top, left = max(0, y - SHADOW), max(0, x - SHADOW)
        free[top : y + high + SHADOW, left : x + wide + SHADOW] = False
    return free


def strange(picture, free):
    """The left, upper, right and lower edge around everything that is not plain, or None."""
    found = ((picture - LOW) > 6).any(axis=2) & free  # below LOW wraps round to far above 6
    if not found.any():
        return None
    rows, columns = np.flatnonzero(found.any(axis=1)), np.flatnonzero(found.any(axis=0))
    return [int(columns[0]), int(rows[0]), int(columns[-1]) + 1, int(rows[-1]) + 1]


def look(lang):
    film, plan = load(lang)
    free, half = outside(plan), plan["size"][1] // 2
    found, inside = {"upper half": [], "lower half": []}, []  # the messages, the mark
    for n, picture in enumerate(frames(film, plan)):
        for runs, top in zip(found.values(), (0, half), strict=True):
            part = slice(top, top + half)
            box = strange(picture[part], free[part])
            if box is None:
                continue
            box = [box[0], box[1] + top, box[2], box[3] + top]
            if runs and runs[-1][1] == n - 1:
                old = runs[-1][2]
                runs[-1][1:] = [n, [*map(min, old[:2], box[:2]), *map(max, old[2:], box[2:])]]
            else:
                runs.append([n, n, box])
        x0, y0, _, y1 = SMALL
        if (picture[y0:y1, x0 : x0 + 4] < 8).all():  # the black of a message, its bar has gone by
            inside.append(n)
    for name, runs in found.items():
        for first, last, box in runs:
            say(f"{name}: {json.dumps([first, last, box])}")
            small = [n for n in inside if first <= n <= last and name == "upper half"]
            if small:
                say(f"  small picture in it: {json.dumps([small[0], small[-1], SMALL])}")
    if not any(found.values()):
        say("nothing beside the two windows")


def make(lang, target):
    """The film of 30 pictures a second, painted before it is written."""
    film, plan = load(lang)
    mask = RAW / f"mask-nvidia-flow-{lang}.json"
    if not mask.exists():
        raise SystemExit(f"{mask.name} is missing: run screen.py look {lang} first")
    mask, free = json.loads(mask.read_text()), outside(plan)
    (x, y, wide, high), (w, h) = plan["windows"][0], plan["size"]
    sample = (slice(y + 70, y + high - 40), slice(x + 10, x + wide - 10))
    write, turns, painted, bad = writer(target, w, h), Turns(), 0, 0
    for n, one in enumerate(frames(film, plan)):
        picture, allowed = one.copy(), free.copy()
        black = [box for first, last, box in mask["black"] if first <= n <= last]
        painted += bool(black)
        for x0, y0, x1, y1 in black:
            picture[y0:y1, x0:x1] = 0
        for first, last, (x0, y0, x1, y1) in mask["allowed"]:
            if first <= n <= last:
                allowed[y0:y1, x0:x1] = False
        box = strange(picture, allowed)
        if box:
            bad += 1
            if bad < 6:
                say(f"STRANGE at {n / 60:.2f} s: {box}")
        shown = turns.add(picture[sample].tobytes(), picture)  # the sample alone gives the turn
        if shown is not None:
            write.stdin.write(shown.tobytes())
    end(write)
    say(f"painted {painted} pictures, with something not allowed: {bad}")
    if bad:
        target.unlink()
        raise SystemExit("NOT USED: no film made")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "look" or sys.argv[2] not in ("ja", "en"):
        sys.exit(__doc__)
    look(sys.argv[2])
