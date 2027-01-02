"""even60.py RAW OUT: several-flow, filmed with FPS=60, to 30 frames a second with as few repeats as
possible.

Each finished frame is one whole frame of the raw film (nothing is put together from two), in the
right order and at most 3 raw frames (0.05 s) away from its place. Of these the program takes the
row with the fewest repeats in both samples.
"""

import subprocess
import sys

import numpy as np

raw, out = sys.argv[1:3]
W, H = 1720, 920
S, N = 3 * 60, 49 * 30  # from second 3, 49 seconds


def ids(y):
    """A number per raw frame that grows when the sample changes (the part left of the dialog)."""
    d = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            raw,
            "-vf",
            f"crop=480:350:20:{y},scale=240:-2",
            "-pix_fmt",
            "gray",
            "-f",
            "rawvideo",
            "-",
        ],
        capture_output=True,
    ).stdout
    f = np.frombuffer(d, np.uint8).reshape(-1, 240 * (len(d) // 240 // FR)).astype(np.int16)
    return np.concatenate([[0], np.cumsum(np.abs(np.diff(f, axis=0)).mean(1) > 0.05)])


FR = int(
    subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", raw],
        capture_output=True,
        text=True,
    ).stdout
)
a, b = ids(90), ids(526)
OFFSETS = range(-3, 4)
cost = {o: 0.0 for o in OFFSETS}
back = []
for s in (a, b):
    print(
        "new pictures in the raw film per second:",
        [int(s[S + 60 * k + 60] - s[S + 60 * k]) for k in range(49)],
    )
for i in range(1, N):
    new, frm = {}, {}
    for o in OFFSETS:
        k = S + 2 * i + o
        best = None
        for p in OFFSETS:
            q = S + 2 * (i - 1) + p
            if q >= k:
                continue
            c = cost[p] + (a[k] == a[q]) + (b[k] == b[q]) + 0.02 * abs(o - p) + 0.001 * abs(o)
            if best is None or c < best[0]:
                best = (c, p)
        if best:
            new[o], frm[o] = best
    cost = {o: new.get(o, 1e9) for o in OFFSETS}
    back.append(frm)
o = min(cost, key=cost.get)
pick = [o]
for frm in reversed(back):
    o = frm[o]
    pick.append(o)
k = np.array([S + 2 * i + o for i, o in enumerate(reversed(pick))])
for n, s in (("A", a), ("B", b)):
    m = np.diff(s[k]) > 0
    still = max((len(r) for r in "".join(".x"[int(v)] for v in m).split("x")), default=0)
    print(
        f"{n}: moving/s min "
        f"{min(int(m[j : j + 30].sum()) for j in range(0, N - 30, 30))}, repeats "
        f"{100 * (1 - m.mean()):.1f}%, longest still {still} frames"
    )
p = subprocess.Popen(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "yuv420p",
        "-s",
        "1720x886",
        "-r",
        "30",
        "-i",
        "-",
        "-an",
        "-vf",
        "scale=1280:660:flags=lanczos,format=yuv420p",
        "-c:v",
        "libx264",
        "-preset",
        "slow",
        "-crf",
        "24",
        "-movflags",
        "+faststart",
        "-map_metadata",
        "-1",
        out + ".mp4",
    ],
    stdin=subprocess.PIPE,
)
r = subprocess.Popen(
    [
        "ffmpeg",
        "-v",
        "error",
        "-i",
        raw,
        "-vf",
        "crop=1720:886:0:33:exact=1,format=yuv420p",
        "-f",
        "rawvideo",
        "-",
    ],
    stdout=subprocess.PIPE,
)
want = set(k.tolist())
for n in range(k[-1] + 1):
    d = r.stdout.read(1720 * 886 * 3 // 2)
    if n in want:
        p.stdin.write(d)
r.kill()
p.stdin.close()
p.wait()
subprocess.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-ss",
        "36",
        "-i",
        out + ".mp4",
        "-frames:v",
        "1",
        "-q:v",
        "4",
        "-map_metadata",
        "-1",
        out + ".jpg",
    ],
    check=True,
)
