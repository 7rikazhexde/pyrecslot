"""vlc.py: crop-before.png and crop-after.png -> out/: a window of VLC, before and after pyrecslot.

VLC starts with an empty profile and is filmed alone. The title bar is cut off, as in a recording of
NVIDIA App. pyrecslot then crops the picture and makes it 640 wide.
"""

import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import cli
from film import window_camera
from lib import FFMPEG, OUT, RAW, RUNS, close, frame, own, place, say

TITLES = (
    "VLCメディアプレイヤー",
    "VLC メディアプレーヤー",
    "VLCメディアプレーヤー",
    "VLC media player",
)
QUIET = [
    "--ignore-config",
    "--no-one-instance",
    "--no-qt-privacy-ask",
    "--no-qt-updates-notif",
    "--no-qt-recentplay",
    "--no-qt-name-in-title",
    "--no-video-title-show",
    "--no-audio",
    "--language=ja",
    "--loop",
]
AREA = "1280:720:0:21"  # the picture inside the window without its title bar


def sample(folder):
    """The sample with a clock, so that both pictures can be seen to show the same moment."""
    fonts = Path(os.environ["SYSTEMROOT"]) / "Fonts"
    shutil.copy(fonts / "arial.ttf", folder / "a.ttf")  # a path with "C:" needs escapes
    shutil.copy(fonts / "consola.ttf", folder / "c.ttf")
    middle = "fontcolor=white:x=(w-text_w)/2"
    graph = (
        "gradients=s=1280x720:r=30:d=20:n=4:c0=0x1b1464:c1=0x1f4fa3:c2=0x2aa198:c3=0x32247a"
        ":x0=0:y0=0:x1=1280:y1=720:speed=0.012:seed=7,"
        f"drawtext=fontfile=a.ttf:text='pyrecslot sample':fontsize=80:{middle}:y=290,"
        rf"drawtext=fontfile=c.ttf:text='%{{pts\:hms}}':fontsize=42:{middle}:y=432,format=yuv420p"
    )
    code = ["-t", "20", "-c:v", "libx264", "-crf", "12", "sample.mp4"]
    subprocess.run([*FFMPEG, "-f", "lavfi", "-i", graph, *code], cwd=folder, check=True)


def film(folder, target):
    vlc = Path(os.environ["PROGRAMFILES"]) / "VideoLAN" / "VLC" / "vlc.exe"
    if not vlc.exists():
        sys.exit("VLC is missing: see README.md")
    empty = folder / "profile"
    empty.mkdir(exist_ok=True)
    os.environ["APPDATA"] = os.environ["LOCALAPPDATA"] = str(empty)
    player = subprocess.Popen([str(vlc), *QUIET, "sample.mp4"], cwd=folder)
    try:
        time.sleep(3)
        hwnd = next(filter(None, (own(player.pid, title, 0.6) for title in TITLES)), None)
        if not hwnd:
            sys.exit("no window of VLC: nothing filmed")
        x0, y0, x1, y1 = frame(hwnd)
        place(hwnd, 40, 40, x1 - x0, y1 - y0)
        time.sleep(1)
        camera = window_camera(hwnd, time.time(), 12, target)
        say("camera:", camera.communicate(timeout=40)[1].strip()[-300:] or "ok")
    finally:
        close(player)


def main():
    folder = RUNS / "vlc"
    folder.mkdir(parents=True, exist_ok=True)
    sample(folder)
    film(folder, RAW / "vlc.mkv")
    before, after = folder / "before.mp4", folder / "after.mp4"
    after.unlink(missing_ok=True)
    cut = ["-ss", "1", "-i", str(RAW / "vlc.mkv"), "-vf", "crop=1280:794:0:30:exact=1,fps=30"]
    code = ["-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", str(before)]
    subprocess.run([*FFMPEG, *cut, *code], check=True)
    cli.start("vlc", "crop", before, "-c", AREA, "-w", "640", "-o", after)
    for name, video in (("crop-before", before), ("crop-after", after)):
        still = ["-ss", "5", "-i", str(video), "-frames:v", "1", str(OUT / f"{name}.png")]
        subprocess.run([*FFMPEG, *still], check=True)
        say(f"{name}.png")


if __name__ == "__main__":
    main()
