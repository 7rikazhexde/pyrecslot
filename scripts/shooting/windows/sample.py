"""sample.py: the samples -> v/. Started by setup.py; what is there already is kept.

A.mp4 and B.mp4: 90 s, so that they do not start over during a film. Only the colors differ.
window.mp4: a recording with black bars above and below the picture; long.mp4: the same 15 times.
"""

import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib
from lib import CLIPS, FFMPEG, say

COLORS = {
    "A": ("c0=0x1b1464:c1=0x1f4fa3:c2=0x2aa198:c3=0x32247a", 220),
    "B": ("c0=0x4a1942:c1=0xa3421f:c2=0xc9a227:c3=0x2b1a3d", 330),
}


def sample(name):
    target = CLIPS / f"{name}.mp4"
    if target.exists():
        return
    colors, tone = COLORS[name]
    font = Path(matplotlib.get_data_path()) / "fonts" / "ttf" / "DejaVuSans.ttf"
    graph = (
        f"gradients=s=1280x720:r=30:d=90:n=4:{colors}:x0=0:y0=0:x1=1280:y1=720:speed=0.012:seed=7,"
        "drawtext=fontfile=font.ttf:text='pyrecslot sample':fontsize=72:fontcolor=white"
        ":x=(w-text_w)/2:y=310[a];"
        "color=white:s=140x6:r=30:d=90[bar];"
        "[a][bar]overlay=x='570+440*sin(2*PI*t/4)':y=470:shortest=1,format=yuv420p[v]"
    )
    with tempfile.TemporaryDirectory() as folder:
        shutil.copy(font, Path(folder) / "font.ttf")  # a path with "C:" needs escapes in a filter
        sound = ["-f", "lavfi", "-i", f"sine=frequency={tone}:duration=90"]
        code = ["-af", "volume=0.05", "-c:v", "libx264", "-crf", "16", "-c:a", "aac", "done.mp4"]
        subprocess.run(
            [*FFMPEG, *sound, "-filter_complex", graph, "-map", "[v]", "-map", "0:a", *code],
            check=True,
            cwd=folder,
        )
        shutil.move(Path(folder) / "done.mp4", target)


def recordings():
    window, long = CLIPS / "window.mp4", CLIPS / "long.mp4"
    if not window.exists():
        bars = ["-t", "20", "-vf", "pad=1280:868:0:74", "-c:v", "libx264", "-crf", "16"]
        subprocess.run([*FFMPEG, "-i", CLIPS / "A.mp4", *bars, "-c:a", "copy", window], check=True)
    if not long.exists():
        loop = ["-stream_loop", "14", "-i", window, "-c", "copy", long]
        subprocess.run([*FFMPEG, *loop], check=True)


if __name__ == "__main__":
    CLIPS.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(sample, COLORS))
    recordings()
    say("samples", *sorted(p.name for p in CLIPS.glob("*.mp4")))
