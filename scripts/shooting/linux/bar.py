"""bar.py FILM: do the samples A and B of the finished several-flow film (1280x660) stand at the
same place?

Finds the white line in both windows in every frame and prints how many frames B is behind A, and
how many frames stand apart by more than one frame of movement. Pass: behind 0, apart 0.
"""

import subprocess
import sys

import numpy as np

W, H = 1280, 660
raw = subprocess.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-i",
        sys.argv[1],
        "-vf",
        f"scale={W}:{H},crop=480:{H}:16:0",
        "-pix_fmt",
        "gray",
        "-f",
        "rawvideo",
        "-",
    ],
    capture_output=True,
).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, H, 480)


def line(part, top):
    """x of the line: about 52 bright pixels side by side, in the rows where the line moves."""
    b = part[:, top : top + 12].max(1) > 170
    b.sum(1)
    x = np.full(len(b), np.nan)
    for i, r in enumerate(b):
        p = np.flatnonzero(r)
        if 44 < len(p) < 64 and p[-1] - p[0] < 64:
            x[i] = p.mean()
    return x


a, b = line(f, 208), line(f, 532)
print("line seen in", int(np.isfinite(a).sum()), int(np.isfinite(b).sum()), "of", len(f))


def gap(k):
    d = np.abs(a[max(0, -k) : len(a) - max(0, k)] - b[max(0, k) : len(b) - max(0, -k)])
    return np.nanmean(d)


best = min(range(-60, 61), key=gap)
d = np.abs(a - b)
step = (
    np.array(
        [
            np.nanmax(np.abs(a[max(0, i - 1) : i + 2] - a[i])) if np.isfinite(a[i]) else np.nan
            for i in range(len(a))
        ]
    )
    + 1.5
)
print(
    f"B behind A: {best} frames, mean distance {np.nanmean(d):.1f} px, largest "
    f"{np.nanmax(d):.1f} px, apart by more than one frame: {int((d > step).sum())} of "
    f"{int(np.isfinite(d).sum())}"
)
t = np.arange(len(b))
ok = np.isfinite(b)
best = None  # how evenly the line moves: distance from the true path of the sample, in frames
for ph in np.linspace(0, 120, 481):
    s = np.sin(2 * np.pi * (t + ph) / 120)
    A = np.c_[s[ok], np.ones(ok.sum())]
    c, e, *_ = np.linalg.lstsq(A, b[ok], rcond=None)
    if best is None or e[0] < best[0]:
        best = (e[0], ph, c)
_, ph, c = best
r = b - (c[0] * np.sin(2 * np.pi * (t + ph) / 120) + c[1])
v = np.abs(c[0] * 2 * np.pi / 120 * np.cos(2 * np.pi * (t + ph) / 120))
m = ok & (v > 4)
print(
    "line against the true path: 95% within "
    f"{np.percentile(np.abs(r[m] / v[m]), 95):.1f} frames, largest "
    f"{np.max(np.abs(r[m] / v[m])):.1f}"
)
