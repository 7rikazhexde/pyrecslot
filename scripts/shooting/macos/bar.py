"""bar.py A B [FPS]: how far the white bars of two sample windows are apart, in time. Films 640
wide, or cut to it.
"""

import math
import subprocess
import sys


def bars(f, vf):
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", f, "-vf", "format=gray," + vf, "-f", "rawvideo", "-"],
        capture_output=True,
    ).stdout
    out = []
    for i in range(0, len(r), W):
        row = r[i : i + W]
        xs = [x for x in range(W) if row[x] > 190]
        out.append(sum(xs) / len(xs) if xs else None)
    return out


W = 640


def phase(xs, fps):  # position = mid + 220*sin(w t + p): fit p over windows of 4 s
    n = int(4 * fps)
    w = 2 * math.pi / 4 / fps
    out = []
    for s in range(0, len(xs) - n + 1, n):
        seg = [(s + i, x) for i, x in enumerate(xs[s : s + n]) if x is not None]
        a = sum(x * math.cos(w * i) for i, x in seg)
        b = sum(x * math.sin(w * i) for i, x in seg)
        out.append(math.atan2(a, b))
    return out


if __name__ == "__main__":
    a, b = sys.argv[1:3]
    fps = 60
    A, B = bars(a, "crop=640:1:0:269"), bars(b, "crop=640:1:0:269")
    print(
        "frames",
        len(A),
        len(B),
        "without bar",
        sum(x is None for x in A),
        sum(x is None for x in B),
        "range",
        round(min(x for x in A if x)),
        round(max(x for x in A if x)),
    )
    print(
        "B behind A by ms, each 4 s:",
        [
            round(((p - q + math.pi) % (2 * math.pi) - math.pi) / (2 * math.pi) * 4000)
            for p, q in zip(phase(A, fps), phase(B, fps))
        ],
    )
