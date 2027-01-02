"""film.py KIND LANG [dry]: the films of the windows -> raw/. KIND: flow, nvidia-flow, several-flow,
process or area.

Each window is filmed alone by an ffmpeg of its own: in one ffmpeg the still window holds back the
moving one. encode.py lays them over a plain picture. Only nvidia-flow films the whole screen, as
NVIDIA App records it and shows its messages there; "dry" plays it without its keys.
The pointer is not filmed. A take with any input of a user is thrown away.
"""

import ctypes
import json
import subprocess
import sys
import threading
import time
from ctypes import wintypes as wt

from lib import (
    LOSSLESS,
    RAW,
    TOOLS,
    close,
    close_scene,
    draw_active,
    frame,
    on_top,
    open_scene,
    own,
    place,
    play,
    read_log,
    room,
    say,
    user32,
)

ONE = [("A.mp4", "pyrecslot sample", 30, 61, 704, 470)]
TWO = [
    ("A.mp4", "pyrecslot sample A", 30, 61, 640, 360),
    ("B.mp4", "pyrecslot sample B", 30, 493, 640, 360),
]
LOWER = [("A.mp4", "pyrecslot sample", 30, 245, 704, 470)]
KINDS = {  # the size of the film, its seconds, the place of pyrecslot, the samples
    "flow": ((1788, 910), 42, (758, 30, 1000, 850), ONE),
    "several-flow": ((1724, 910), 38, (694, 30, 1000, 850), TWO),
    "process": ((1000, 850), 24, (0, 0, 1000, 850), []),
    "area": ((1240, 983), 24, (0, 0, 1240, 983), []),
    # lower, so that the messages of NVIDIA App at the upper right cover neither window
    "nvidia-flow": ((1920, 1080), 55, (758, 214, 1000, 850), LOWER),
}


def last_input():
    """When the last key or mouse input was. Nothing else is read."""
    info = (ctypes.c_uint * 2)(8, 0)
    user32.GetLastInputInfo(ctypes.byref(info))
    return info[1]


def idle():
    clock = ctypes.windll.kernel32.GetTickCount
    clock.restype = ctypes.c_uint
    return ((clock() - last_input()) & 0xFFFFFFFF) / 1000


def wait_until_idle():
    for _ in range(300):
        if idle() >= 60:
            return
        time.sleep(1)
    sys.exit("IN USE: no 60 seconds without input within 5 minutes; nothing filmed")


def picture_on_screen(hwnd):
    """The 16:9 picture of the sample on the screen, as a crop preset for a recording of it."""
    area, corner = wt.RECT(), wt.POINT(0, 0)
    user32.GetClientRect(wt.HWND(hwnd), ctypes.byref(area))
    user32.ClientToScreen(wt.HWND(hwnd), ctypes.byref(corner))
    w = min(area.right, area.bottom * 16 // 9)
    h = w * 9 // 16
    return f"{w}:{h}:{corner.x + (area.right - w) // 2}:{corner.y + (area.bottom - h) // 2}"


def camera(source, seconds, target):
    graph = ["-filter_complex", f"{source},format=bgr0[v]", "-map", "[v]", "-t", str(seconds)]
    return subprocess.Popen(
        ["ffmpeg", "-v", "error", "-nostdin", "-y", *graph, *LOSSLESS, str(target)],
        stderr=subprocess.PIPE,
        text=True,
    )


def window_camera(hwnd, base, seconds, target):
    """All cameras count from the same moment (base)."""
    source = (
        f"gfxcapture=hwnd={hwnd}:capture_cursor=0:capture_border=1:max_framerate=60,"
        f"hwdownload,format=bgra,setpts='if(eq(N,0),st(0,time(0)-{base:.3f}),0)*0"
        "+PTS-STARTPTS+ld(0)/TB',fps=60:start_time=0"
    )
    return camera(source, seconds, target)


def wait_for(cameras, seconds, pyrecslot, at):
    """A still window gives no new picture, and its camera waits for one: so its size changes, after
    the end of the film."""
    for n in range(20):
        if all(one.poll() is not None for one in cameras):
            break
        if at:
            place(pyrecslot, at[0], at[1], at[2] + 20 * (n % 2 + 1), at[3])
        time.sleep(0.5)
    for one in cameras:
        say("camera:", one.communicate(timeout=seconds + 25)[1].strip()[-300:] or "ok")


def stop_nvidia(folder):
    """The key only toggles: it is sent once, and only to a recording that surely still runs."""
    import nvrec

    from pyrecslot.reservation.hotkey import parse_hotkey
    from pyrecslot.reservation.sender import SendInputSender

    time.sleep(1)
    say("recordings of NVIDIA App:", len(nvrec.recorded(folder)), "in", folder)
    if nvrec.growing(folder):
        SendInputSender().send(parse_hotkey("alt+f9"))
        time.sleep(3)
        say("STILL RECORDED: stop key sent once. Still growing:", nvrec.growing(folder))


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in KINDS or sys.argv[2] not in ("ja", "en"):
        sys.exit(__doc__)
    kind, lang, dry = sys.argv[1], sys.argv[2], "dry" in sys.argv[3:]
    size, seconds, at, samples = KINDS[kind]
    nvidia = kind == "nvidia-flow"
    wait_until_idle()
    for old in RAW.glob(f"film-{kind}-{lang}*"):
        old.unlink()
    say("no input for 60 s: the film begins")
    inputs, ended = {last_input()}, threading.Event()

    def watch():
        while not ended.wait(0.02):
            inputs.add(last_input())

    threading.Thread(target=watch, daemon=True).start()
    opened, cameras, parts, windows, app, log = [], [], [], [], None, None
    folder = room(f"film-{kind}-{lang}", "long.mp4" if kind == "process" else "window.mp4")
    try:
        if nvidia:  # nothing but a plain picture and the two windows may be on the screen
            opened.append(subprocess.Popen([sys.executable, str(TOOLS / "backdrop.py")]))
            if not own(opened[0].pid, "pyrecslot-backdrop", 10):
                sys.exit("no plain picture: nothing filmed")
        for clip, title, *box in samples:
            opened.append(play(clip, title, *box))
            hwnd = own(opened[-1].pid, title, 10)
            if not hwnd:
                sys.exit("a sample did not appear: nothing filmed")
            windows.append(hwnd)
            if nvidia:
                on_top(hwnd)
        more = {"SHOT_PRESS": "6", "SHOT_START": "22"} if samples else {"SHOT_PRESS": "4"}
        if kind == "flow":
            more["SHOT_PRESET"] = "704:396:0:37"
        if nvidia:
            more["SHOT_PRESET"] = picture_on_screen(windows[0])
            if dry:
                more["SHOT_DRY"] = "1"
        app, log = open_scene(kind, lang, folder, at[2:], **more)
        text = read_log(log)
        hwnd = own(app.pid, "pyrecslot") if app.poll() is None else None
        if not hwnd or "READY" not in text or "Error" in text:
            say(text[-600:])
            sys.exit("pyrecslot did not stand: nothing filmed")
        place(hwnd, *at)
        if nvidia:
            on_top(hwnd)
        user32.SetForegroundWindow(wt.HWND(hwnd))
        draw_active(hwnd)
        windows.append(hwnd)
        boxes = [(x0, y0, x1 - x0, y1 - y0) for x0, y0, x1, y1 in map(frame, windows)]
        base = time.time()
        if nvidia:
            parts.append(RAW / f"film-{kind}-{lang}.mkv")
            screen = "ddagrab=output_idx=0:draw_mouse=0:framerate=60,hwdownload,format=bgra"
            cameras.append(camera(screen, seconds, parts[0]))
        else:
            for n, one in enumerate(windows):
                parts.append(RAW / f"film-{kind}-{lang}-{n}.mkv")
                cameras.append(window_camera(one, base, seconds, parts[-1]))
        time.sleep(max(0, base + seconds + 1 - time.time()))
        wait_for(cameras, seconds, hwnd, None if nvidia else at)
        ended.set()
        # the keys that pyrecslot sent to NVIDIA App are input, too
        lines = [line.split() for line in read_log(log).splitlines() if line.startswith("KEY ")]
        keys = [(int(line[-2]) - 50, int(line[-1]) + 50) for line in lines]
        if any(not any(a <= t <= b for a, b in keys) for t in sorted(inputs)[1:]):
            for part in parts:
                part.unlink(missing_ok=True)
            sys.exit("INPUT during the take: thrown away")
        plan = {"size": size, "seconds": seconds, "windows": boxes}
        (RAW / f"film-{kind}-{lang}.json").write_text(json.dumps(plan))
        for line in read_log(log).splitlines():
            if line.startswith(("PRESSED", "AREA", "Error", "STOPPED")):
                say(line)
        say("filmed:", *(part.name for part in parts))
    finally:
        ended.set()
        for one in cameras:
            close(one)
        if app:
            close_scene(app, folder)
        if nvidia and not dry and log and "KEY " in read_log(log):
            stop_nvidia(folder)
        for one in reversed(opened):
            close(one)


if __name__ == "__main__":
    main()
