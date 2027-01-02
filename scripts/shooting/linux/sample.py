"""Make the sample video of the docs, the same on every system. The font comes from matplotlib.

    uv run --no-project --with matplotlib python sample.py OUT.mp4 A|B|auto

auto: the colors move faster, so that every part of the picture changes, which the automatic
analysis needs.
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import matplotlib

out, second = str(Path(sys.argv[1]).resolve()), sys.argv[2:3] == ["B"]
colors = (
    "c0=0x4a1942:c1=0xa3421f:c2=0xc9a227:c3=0x2b1a3d"
    if second
    else "c0=0x1b1464:c1=0x1f4fa3:c2=0x2aa198:c3=0x32247a"
)
speed = 0.012 if sys.argv[2:3] != ["auto"] else float(sys.argv[3]) if sys.argv[3:] else 0.06
folder = tempfile.mkdtemp()  # the font by a plain name: a path with "C:" needs escapes in a filter
shutil.copy(
    Path(matplotlib.get_data_path()) / "fonts" / "ttf" / "DejaVuSans.ttf", Path(folder) / "font.ttf"
)
graph = (
    f"gradients=s=1280x720:r=30:d=120:n=4:{colors}:x0=0:y0=0:x1=1280:y1=720:speed={speed}:seed=7,"
    "drawtext=fontfile=font.ttf:text='pyrecslot "
    "sample':fontsize=72:fontcolor=white:x=(w-text_w)/2:y=310[a];"
    "color=white:s=140x6:r=30:d=120[bar];"
    "[a][bar]overlay=x='570+440*sin(2*PI*t/4)':y=470:shortest=1,format=yuv420p[v]"
)
subprocess.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-f",
        "lavfi",
        "-i",
        f"sine=frequency={330 if second else 220}:duration=120",
        "-filter_complex",
        graph,
        "-map",
        "[v]",
        "-map",
        "0:a",
        "-af",
        "volume=0.05",
        "-c:v",
        "libx264",
        "-crf",
        "16",
        "-c:a",
        "aac",
        "-t",
        "120",
        out,
    ],
    check=True,
    cwd=folder,
)
