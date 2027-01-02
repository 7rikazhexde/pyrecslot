"""align.py LANG: both samples of several-flow, 30 pictures a second, each showing the same picture
of the sample at the same moment -> raw/...-playerN-same.mp4. Only which of the 60 pictures a
second is taken changes (by a few hundredths of a second); no picture is made up. The bar's
place, known from sample's formula, tells the picture.
"""

import math
import os
import subprocess
import sys

from bar import bars

R = (
    os.environ.get("SHOOT", "/private/tmp/pyrecslot-shoot")
    + "/raw/film-several-flow-"
    + sys.argv[1]
)
W, H = 640, 392


def place(n):
    return (570 + 440 * math.sin(2 * math.pi * n / 120) + 69.5) / 2


def numbers(X):
    # the steady clock n = n0 + i/2 that fits best, then for each picture the number near it
    # with the right place
    best = min(
        (sum(abs(place(n0 / 2 + i / 2) - X[i]) for i in range(0, len(X), 7)), n0 / 2)
        for n0 in range(240)
    )[1]
    out = []
    for i, x in enumerate(X):
        c = best + i / 2
        out.append(
            min(
                range(math.floor(c) - 3, math.ceil(c) + 4),
                key=lambda n: (round(abs(place(n) - x) / 1.0), abs(n - c)),
            )
        )
    return best, out


X = [bars(f"{R}-player{i}.mp4", "crop=640:1:0:269") for i in (1, 2)]
N = [numbers(x) for x in X]
print("clock", [n[0] for n in N])
start = round(N[0][0])
picks = []
for x, (_, n) in zip(X, N):
    p = []
    last = 0
    for k in range(1440):
        t = start + k
        lo = max(last, 2 * k - 6)
        hi = min(len(n) - 1, 2 * k + 6)
        j = min(
            range(lo, hi + 1),
            key=lambda j: (
                abs(place(t) - x[j]) > 1.5 or abs(n[j] - t) > 1,
                abs(n[j] - t),
                abs(j - 2 * k),
            ),
        )
        p.append(j)
        last = j
    picks.append(p)
for i, (x, p) in enumerate(zip(X, picks)):
    same = [
        p[k] == p[k - 1]
        or (x[p[k]] == x[p[k - 1]] and abs(math.cos(2 * math.pi * (start + k) / 120)) > 0.15)
        for k in range(1, 1440)
    ]
    run = b = 0
    for s in same:
        run = run + 1 if s else 0
        b = max(b, run)
    runs = []
    c = 0
    for k, v in enumerate([*same, 0], 1):
        if v:
            c += 1
        else:
            if c > 1:
                runs.append((round(k / 30, 1), c))
            c = 0
    print("  stops of 2 or more (second, pictures):", runs)
    print(
        f"player{i + 1}: repeats {100 * sum(same[29:]) / len(same[29:]):.1f}% worst "
        f"second {min(30 - sum(same[a : a + 30]) for a in range(29, 1409, 30))} longest "
        f"stop {b} moved by "
        f"{min(j - 2 * k for k, j in enumerate(p))}..{max(j - 2 * k for k, j in enumerate(p))} "
        "of 1/60 s"
    )
d = [abs(X[0][a] - X[1][b]) for a, b in zip(*picks)]
step = [abs(place(start + k + 1) - place(start + k)) for k in range(1440)]
print(
    "A and B apart: max",
    max(d),
    "px; more than 1 px in",
    sum(v > 1 for v in d),
    "pictures; more than one picture in",
    sum(v > s + 1.5 for v, s in zip(d, step)),
)
if len(sys.argv) > 2:
    sys.exit()
for i, p in enumerate(picks):
    r = subprocess.Popen(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            f"{R}-player{i + 1}.mp4",
            "-pix_fmt",
            "bgr24",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=subprocess.PIPE,
    )
    w = subprocess.Popen(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "bgr24",
            "-s",
            f"{W}x{H}",
            "-r",
            "30",
            "-i",
            "-",
            "-c:v",
            "libx264",
            "-qp",
            "6",
            "-preset",
            "veryfast",
            "-pix_fmt",
            "yuv420p",
            f"{R}-player{i + 1}-same.mp4",
        ],
        stdin=subprocess.PIPE,
    )
    at = -1
    for j in p:
        while at < j:
            f = r.stdout.read(W * H * 3)
            at += 1
        w.stdin.write(f)
    w.stdin.close()
    w.wait()
    r.kill()
