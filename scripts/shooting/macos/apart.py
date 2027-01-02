"""apart.py FILM: in the finished several-flow film (1280x660), how far the white bars of A and B
are apart.
"""

import subprocess
import sys

f = sys.argv[1]
P = []
for y0 in (16, 455):
    y = round((y0 + 268.5) * 0.7399) - 4
    r = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            f,
            "-vf",
            f"format=gray,crop=474:9:15:{y}",
            "-f",
            "rawvideo",
            "-",
        ],
        capture_output=True,
    ).stdout
    out = []
    n = 474 * 9
    for i in range(0, len(r), n):
        g = r[i : i + n]
        w = [
            max(g[474 * k + x] for k in (2, 3, 4, 5, 6)) - max(g[x], g[474 * 8 + x])
            for x in range(474)
        ]
        t = sum(max(0, v - 40) for v in w)
        out.append(sum(x * max(0, v - 40) for x, v in enumerate(w)) / t if t else None)
    P.append(out)
A, B = P
d = [abs(a - b) if a and b else None for a, b in zip(A, B)]
one = 220 * 2 * 3.14159 / 120 * 0.7399
ok = [v for v in d if v is not None]
print(
    f.split("/")[-1],
    "compared",
    len(ok),
    "of",
    len(d),
    "| apart: max",
    round(max(ok), 1),
    "px, over 1 px in",
    sum(v > 1 for v in ok),
    "| one picture is up to",
    round(one, 1),
    "px | more than one picture:",
    sum(v > one + 0.5 for v in ok),
)
