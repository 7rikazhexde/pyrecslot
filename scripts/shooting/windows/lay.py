"""Read by encode.py: from the films of the windows, 60 pictures a second, to one film of 30.

The sample plays 30 pictures a second, but they reach the screen 1 to 3 pictures of the film apart.
Every second one would miss some and show others twice. So each new picture waits for its turn, at
most 1/20 s behind and 1/60 s ahead. Only filmed pictures are used, in their order.
"""

import subprocess

import numpy as np
from count import FINE, crop, numbers, pictures
from lib import FFMPEG, LOSSLESS, PLAIN, say, size_of


def reader(file, *how):
    ask = ["-i", str(file), *how, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    return subprocess.Popen([*FFMPEG, *ask], stdout=subprocess.PIPE)


def writer(file, w, h):
    raw = ["-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "30", "-i", "-"]
    return subprocess.Popen([*FFMPEG, *raw, *LOSSLESS, str(file)], stdin=subprocess.PIPE)


def end(*programs):
    for one in programs:
        if one.stdin:
            one.stdin.close()
        if one.wait():
            raise SystemExit("ffmpeg failed: no film made")


class Turns:
    """Gives each new picture its turn."""

    def __init__(self):
        self.waiting, self.shown, self.last, self.n = [], None, None, 0

    def add(self, key, picture):
        """Take one of 60 pictures a second. Every second call gives back the one to show."""
        n, self.n = self.n, self.n + 1
        if key != self.last:
            self.waiting.append((n, picture))
            self.last = key
        if n % 2 == 0:
            return None
        while len(self.waiting) > 1 and self.waiting[0][0] < n - 4:
            self.waiting.pop(0)
        if self.waiting:
            self.shown = self.waiting.pop(0)[1]
        return self.shown


def even(part, target):
    w, h = size_of(part)
    read, write, turns = reader(part), writer(target, w, h), Turns()
    while len(data := read.stdout.read(w * h * 3)) == w * h * 3:
        picture = turns.add(data, data)
        if picture:
            write.stdin.write(picture)
    end(read, write)


def together(first, part, target, box):
    """The two samples start at slightly different times. B is taken from its film at the moment
    when it shows the same picture of the sample as A, or the nearest, in the filmed order."""
    a = numbers(pictures(first, crop(box), *FINE), "A.mp4")
    b = numbers(pictures(part, crop(box), *FINE), "B.mp4")
    at, chosen = 0, []
    for number in a:
        at += int(np.argmin(np.abs(b[at : at + 90] - number)))
        chosen.append(at)
    w, h = size_of(part)
    read, write, n, data = reader(part), writer(target, w, h), -1, None
    for wanted in chosen:
        while n < wanted:
            data = read.stdout.read(w * h * 3)
            n += 1
        write.stdin.write(data)
    while read.stdout.read(w * h * 3):  # to its end, so that ffmpeg does not fail
        pass
    end(read, write)
    moved = np.array(chosen)[90:1081] / 60 - np.arange(90, 1081) / 30
    say(f"B moved earlier by {moved.min():.2f} to {moved.max():.2f} s")


def lay(films, plan, target):
    """Lay the windows over a plain picture, by the number of each picture: the times in the files
    are rounded, and with them every third picture would come late."""
    w, h = plan["size"]
    graph = f"color={PLAIN}:s={w}x{h}:r=30:d={plan['seconds']},format=bgra"
    graph += ",settb=1/30,setpts=N[p0];"
    files = []
    for i, (film, (x, y, *_)) in enumerate(zip(films, plan["windows"], strict=True)):
        files += ["-i", str(film)]
        graph += f"[{i}:v]settb=1/30,setpts=N[e{i}];"
        graph += f"[p{i}][e{i}]overlay={x}:{y}:format=rgb[p{i + 1}];"
    graph += f"[p{len(films)}]format=bgr0[v]"
    done = ["-filter_complex", graph, "-map", "[v]", *LOSSLESS, str(target)]
    subprocess.run([*FFMPEG, *files, *done], check=True)
