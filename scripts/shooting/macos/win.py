"""win.py [PID ...]: number and size (points) of the pyrecslot window; PIDs: Flet programs that were
open before.
"""

import sys
import time

from pyrecslot.recording.sck import MacScreen

before = set(map(int, sys.argv[1:]))
for _ in range(40):
    w = [w for w in MacScreen().windows() if w.program == "Flet" and w.pid not in before]
    if w:
        w = max(w, key=lambda w: w.width * w.height)
        print(w.handle, w.width, w.height, w.pid)
        break
    time.sleep(0.2)
else:
    sys.exit("no window")
