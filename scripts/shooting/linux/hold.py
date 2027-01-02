import subprocess
import sys

import numpy as np


# moving frames per second and longest standstill in a region: FILE [x y w h as fractions]
def run(f, box=(0, 0, 1, 1), thr=0.02):
    p = (
        subprocess.run(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v",
                "-show_entries",
                "stream=width,height,r_frame_rate",
                "-of",
                "csv=p=0",
                f,
            ],
            capture_output=True,
            text=True,
        )
        .stdout.strip()
        .split(",")
    )
    W, H = int(p[0]), int(p[1])
    n, d = map(int, p[2].split("/"))
    fps = n / d
    x, y, w, h = (
        int(W * box[0]),
        int(H * box[1]),
        int(W * box[2]) // 2 * 2,
        int(H * box[3]) // 2 * 2,
    )
    q = subprocess.Popen(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            f,
            "-vf",
            f"crop={w}:{h}:{x}:{y},format=gray",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=subprocess.PIPE,
    )
    prev = None
    mv = []
    while len(b := q.stdout.read(w * h)) == w * h:
        a = np.frombuffer(b, np.uint8).astype(np.int16)
        if prev is not None:
            mv.append(np.abs(a - prev).mean() > thr)
        prev = a
    mv = np.array(mv)
    k = round(fps)
    mv = mv[k:]
    sec = [int(mv[i : i + k].sum()) for i in range(0, len(mv) - k + 1, k)]
    run = best = 0
    for m in mv:
        run = 0 if m else run + 1
        best = max(best, run)
    return fps, sec, best / fps, 1 - mv.mean()


if __name__ == "__main__":
    box = tuple(map(float, sys.argv[2:6])) if len(sys.argv) > 5 else (0, 0, 1, 1)
    fps, sec, b, r = run(sys.argv[1], box)
    print(
        f"{sys.argv[1].split('/')[-1]}: {fps:g} fps, moving/s min {min(sec)} median "
        f"{int(np.median(sec))}, longest still {b:.2f} s, repeats {r:.1%} | "
        f"{' '.join(map(str, sec))}"
    )
