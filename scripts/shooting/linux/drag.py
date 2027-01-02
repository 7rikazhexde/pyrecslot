"""drag.py FILM [x:y:w:h]: does the frame that is drawn or moved go on without a stop? For area and
adjust.

Counts in the finished film in which of its pictures something inside the region changes. Only the
frame, the numbers and the magnifier move there. Prints one line for each second (# new, . repeated)
and the longest stop inside a movement.
"""

import re
import subprocess
import sys

import numpy as np

FPS = 30
REGION = "100:200:960:460"  # the picture of the video in the dialog, without the slider


def changes(film, region):
    """One character for each picture: # if it differs from the one before."""
    w, h = map(int, region.split(":")[2:])
    x, y = region.split(":")[:2]
    cut = f"crop={w}:{h}:{x}:{y},format=gray"
    command = ["ffmpeg", "-v", "error", "-i", film, "-vf", cut, "-f", "rawvideo", "-"]
    raw = subprocess.run(command, stdout=subprocess.PIPE, check=True).stdout
    pictures = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.int16)
    moved = (np.abs(np.diff(pictures, axis=0)) > 40).sum((1, 2)) > 150
    return "".join(".#"[int(m)] for m in moved)


def main():
    line = changes(sys.argv[1], sys.argv[2] if sys.argv[2:] else REGION)
    for start in range(0, len(line), FPS):
        print(f"{start // FPS:3} {line[start : start + FPS]}")
    # A movement begins and ends slowly, less than a pixel for each picture: a third of a
    # second is left out.
    moves = [
        m.group()[10:-10] for m in re.finditer(r"#(?:\.{0,3}#)*", line) if len(m.group()) >= 30
    ]
    longest = max((len(stop) for move in moves for stop in move.split("#")), default=0)
    print(f"movements {len(moves)}, longest stop inside a movement {longest} pictures")


if __name__ == "__main__":
    main()
