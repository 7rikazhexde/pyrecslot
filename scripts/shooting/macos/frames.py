"""frames.py SECONDS FPS START OUT HANDLE WxH: one window as a video, a process for each window.

START is the time of the first picture (seconds since 1970), the same for all windows. Counts,
before the compression, how many pictures are new in each second. For /usr/bin/python3: with the
Python of the project, macOS can end the recording of pyrecslot when this one ends.
"""

import ctypes
import os
import queue
import subprocess
import sys
import threading
import time

FLAGS = 1 | (16 if os.environ.get("NOMINAL") else 8)  # 8: two pixels for a point, 16: one
CG = ctypes.CDLL("/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics")
CF = ctypes.CDLL("/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation")
P = ctypes.c_void_p


class Rect(ctypes.Structure):
    _fields_ = [(n, ctypes.c_double) for n in "xywh"]


CG.CGWindowListCreateImage.argtypes = [Rect, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_uint32]
CG.CGWindowListCreateImage.restype = P
for n in ("CGImageGetWidth", "CGImageGetHeight", "CGImageGetBytesPerRow"):
    f = getattr(CG, n)
    f.argtypes = [P]
    f.restype = ctypes.c_size_t
CG.CGImageGetDataProvider.argtypes = [P]
CG.CGImageGetDataProvider.restype = P
CG.CGDataProviderCopyData.argtypes = [P]
CG.CGDataProviderCopyData.restype = P
CF.CFDataGetLength.argtypes = [P]
CF.CFDataGetLength.restype = ctypes.c_long
CF.CFDataGetBytePtr.argtypes = [P]
CF.CFDataGetBytePtr.restype = P
CF.CFRelease.argtypes = [P]
NULL = Rect.in_dll(CG, "CGRectNull")


def grab(handle, size):
    image = CG.CGWindowListCreateImage(NULL, 8, handle, FLAGS)
    if not image:
        return None
    w, h, row = (
        CG.CGImageGetWidth(image),
        CG.CGImageGetHeight(image),
        CG.CGImageGetBytesPerRow(image),
    )
    data = CG.CGDataProviderCopyData(CG.CGImageGetDataProvider(image))
    raw = ctypes.string_at(CF.CFDataGetBytePtr(data), CF.CFDataGetLength(data))
    CF.CFRelease(data)
    CF.CFRelease(image)
    W, H = size  # the window may change its height a little: always the first size
    if row != w * 4 or w != W:
        raw = b"".join((raw[y * row : y * row + w * 4] + bytes(W * 4))[: W * 4] for y in range(h))
    return (raw + b"\x11\x11\x11\xff" * max(0, W * H - len(raw) // 4))[: W * H * 4]


secs, FPS, t0, out, handle = (
    float(sys.argv[1]),
    int(sys.argv[2]),
    float(sys.argv[3]),
    sys.argv[4],
    int(sys.argv[5]),
)
W, H = map(int, sys.argv[6].split("x"))
enc = subprocess.Popen(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "bgra",
        "-s",
        sys.argv[6],
        "-r",
        str(FPS),
        "-i",
        "-",
        "-c:v",
        "h264_videotoolbox",
        "-b:v",
        "30M",
        out,
    ],
    stdin=subprocess.PIPE,
)

q = queue.Queue(FPS)


def write():
    while (d := q.get()) is not None:
        enc.stdin.write(d)


w = threading.Thread(target=write)
w.start()
total = int(secs * FPS)
n = late = 0
last = None
seen = []
longest = 0
time.sleep(max(0, t0 - time.time()))
while n < total:
    t1 = time.time()
    d = grab(handle, (W, H)) or last
    longest = max(longest, time.time() - t1)
    spent = globals().get("spent", 0) + time.time() - t1
    grabs = globals().get("grabs", 0) + 1
    now = min(total, max(n + 1, int((time.time() - t0) * FPS) + 1))
    late += now - n - 1
    for i in range(now - n):
        q.put(d)
        seen.append(i == 0 and d != last)
    last = d
    n = now
    time.sleep(
        max(0, min(t1 + 1 / FPS, t0 + n / FPS) - time.time())
    )  # a slow picture: take the next at once
q.put(None)
w.join()
enc.stdin.close()
enc.wait()


def report(new, fps, label):
    new = new[fps:]
    secs = [sum(new[i : i + fps]) for i in range(0, len(new) - fps + 1, fps)]
    run = best = 0
    for x in new:
        run = 0 if x else run + 1
        best = max(best, run)
    print(
        f"{out.split('/')[-1]} {label}: repeats {100 - 100 * sum(new) / len(new):.1f}% "
        f"new/s min {min(secs)} longest stop {best}"
    )


report(
    seen,
    FPS,
    f"{FPS}/s late {late} grabs {grabs} mean {spent / grabs * 1000:.0f} ms longest "
    f"{longest * 1000:.0f} ms",
)
if FPS == 60:
    for p in (0, 1):
        report(
            [seen[i] or (i > 0 and seen[i - 1]) for i in range(p, total, 2)], 30, f"30/s from {p}"
        )
