"""encode.py KIND LANG: the films of film.py -> out/, 30 pictures a second, with the poster.

The pictures are counted three times: before the windows are laid together, after it, and in the
finished film. A film that is not smooth is not kept.
"""

import json
import subprocess
import sys

import numpy as np
from count import drags, late, smooth, told
from lay import even, lay, together
from lib import FFMPEG, OUT, RAW, say

ONE = [("A.mp4", (30, 98, 704, 396))]
TWO = [("A.mp4", (30, 61, 640, 360)), ("B.mp4", (30, 493, 640, 360))]
LOWER = [("A.mp4", (30, 282, 704, 396))]
KINDS = {  # name, first second, seconds, width, second of the poster, places of the samples
    "flow": ("reserve-flow", 3, 37, 1280, 22.0, ONE),
    "nvidia-flow": ("reserve-flow-nvidia", 3, 41, 1280, 22.0, LOWER),
    "several-flow": ("win-several-flow", 3, 33, 1280, 21.0, TWO),
    "process": ("process-videos", 2, 13, 1000, 4.67, []),
    "area": ("select-area", 2, 20, 1240, 5.42, []),
}


def measure(files, places, cut=()):
    """The samples in their places: smooth, and A and B in step. files: one for each place."""
    found = [
        smooth(clip[0], file, clip, box, cut)
        for file, (clip, box) in zip(files, places, strict=True)
    ]
    good = all(ok for ok, _ in found)
    if len(found) == 2:
        apart = int(np.abs(found[0][1] - found[1][1]).max())
        good &= told(apart <= 1, "A and B apart: at most", apart)
    return good


def finish(film, mp4, look, cut, poster):
    bt709 = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
    code = ["-c:v", "libx264", "-preset", "slow", "-crf", "20", *bt709, "-color_range", "tv"]
    clean = ["-movflags", "+faststart", "-map_metadata", "-1"]
    start, seconds = cut[:2], cut[2:]
    made = [*start, "-i", str(film), *seconds, "-an", "-vf", look, *code, *clean, str(mp4)]
    subprocess.run([*FFMPEG, *made], check=True)
    still = ["-ss", str(poster), "-i", str(mp4), "-frames:v", "1", "-q:v", "4"]
    subprocess.run([*FFMPEG, *still, str(mp4.with_suffix(".jpg"))], check=True)


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in KINDS or sys.argv[2] not in ("ja", "en"):
        sys.exit(__doc__)
    kind, lang = sys.argv[1:]
    name, start, seconds, width, poster, places = KINDS[kind]
    plan = RAW / f"film-{kind}-{lang}.json"
    if not plan.exists():
        sys.exit(f"no film: run film.py {kind} {lang} first")
    plan = json.loads(plan.read_text())
    film, mp4 = RAW / f"laid-{kind}-{lang}.mkv", OUT / f"{name}-{lang}.mp4"
    cut = ("-ss", str(start), "-t", str(seconds))
    look = (
        f"scale={width}:-2:flags=lanczos:out_color_matrix=bt709:out_range=tv,fps=30,"
        "crop=trunc(iw/2)*2:trunc(ih/2)*2,format=yuv420p"
    )

    def need(good):
        if not good:
            for file in (film, mp4, mp4.with_suffix(".jpg")):
                file.unlink(missing_ok=True)
            sys.exit("RESULT BAD: no film kept")

    evens = []
    if kind == "nvidia-flow":
        from screen import make

        make(lang, film)
    else:
        parts = [RAW / f"film-{kind}-{lang}-{n}.mkv" for n in range(len(plan["windows"]))]
        evens = [RAW / f"even-{kind}-{lang}-{n}.mkv" for n in range(len(parts))]
        for part, target in zip(parts, evens, strict=True):
            even(part, target)
        if kind == "several-flow":
            together(evens[0], parts[1], evens[1], (1, 31, 640, 360))
        say("before the windows are laid together:")
        inside = [  # the place of the sample in the film of its own window
            (clip, (x - at[0], y - at[1], w, h))
            for (clip, (x, y, w, h)), at in zip(places, plan["windows"], strict=False)
        ]
        need(measure(evens[: len(places)], inside, cut))
        if kind == "area":
            need(drags(evens[0], cut))
        lay(evens, plan, film)
    say("after the windows are laid together:")
    need(measure([film] * len(places), places, cut))
    if kind == "area":
        need(drags(film, cut))
    finish(film, mp4, look, cut, poster)
    say("in the finished film:")
    part = width / plan["size"][0]
    small = [(clip, tuple(round(v * part) for v in box)) for clip, box in places]
    need(measure([mp4] * len(places), small))
    if not places:
        need(late(evens[0], mp4, look, cut))
    say(f"RESULT ok: {mp4.name}, {mp4.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
