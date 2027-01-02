"""Read by encode.py: counts what an eye sees: pictures that hardly change, the longest stop, jumps.

Two ways, as each has a blind spot:
  sample  which picture of the sample is shown? The same again: repeated. Back, or 3 further: a jump
  change  under 30% of the usual change around it: repeated, also when the noise of the compression
          hides an exact repeat
"""

import itertools
import subprocess

import numpy as np
from lib import CLIPS, FFMPEG, say, size_of

SAMPLES, FINE = {}, (320, 180)  # smaller, neighbors of the sample are mixed up


def pictures(file, where="", w=160, h=90, cut=()):
    """The film in a small size, in three colors: in gray, neighbors of the sample look the same."""
    small = f"{where}scale={w}:{h}:flags=area,format=gbrp"
    raw = subprocess.run(
        [*FFMPEG, *cut, "-i", str(file), "-vf", small, "-f", "rawvideo", "-"],
        capture_output=True,
        check=True,
    ).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 3 * h, w).astype(np.int16)


def crop(box):
    x, y, w, h = box
    return f"crop={w}:{h}:{x}:{y}:exact=1,"


def numbers(film, clip):
    """The number of the sample's picture in each picture of the film."""
    if clip not in SAMPLES:
        SAMPLES[clip] = pictures(CLIPS / clip, "", *FINE)
    sample, at, out = SAMPLES[clip], None, []
    for one in film:
        near = range(len(sample))
        if at is not None:
            near = range(max(0, at - 8), min(len(sample), at + 12))
        at = near[int(np.argmin([float(np.abs(sample[i] - one).mean()) for i in near]))]
        out.append(at)
    return np.array(out)


def longest(still):
    return max(
        [len(list(group)) + 1 for same, group in itertools.groupby(still) if same], default=1
    )


def told(ok, *parts):
    say("  ok " if ok else "  BAD", *parts)
    return bool(ok)


def line(name, still, jumps):
    new = min((int((~still[i : i + 30]).sum()) for i in range(0, len(still) - 29, 30)), default=0)
    ok = still.mean() <= 0.05 and longest(still) <= 2 and not jumps and new >= 25
    found = f"repeated {still.mean():.0%}, fewest new in a second {new}, "
    return told(ok, f"{name}: {found}longest stop {longest(still)}, jumps {jumps}")


def smooth(name, file, clip, box, cut=()):
    """Is the sample in this part of the film smooth? Also gives the numbers of its pictures."""
    shown = numbers(pictures(file, crop(box), *FINE, cut), clip)
    film = pictures(file, crop(box), cut=cut)
    step = np.diff(shown)
    change = np.abs(np.diff(film, axis=0)).mean(axis=(1, 2))
    usual = [np.median(change[max(0, i - 15) : i + 16]) for i in range(len(change))]
    still = change < np.maximum(0.3 * np.array(usual), 0.01)
    by_sample = line(f"{name} by sample", step == 0, int(((step < 0) | (step > 2)).sum()))
    jumps = int((change > 3 * np.median(change)).sum())
    return line(f"{name} by change", still, jumps) and by_sample, shown


def drags(file, cut=()):
    """The three movements of the frame: all that changes for a second or more without a pause."""
    change = np.abs(np.diff(pictures(file, "", 310, 246, cut), axis=0)).mean(axis=(1, 2))
    moving = np.flatnonzero(change >= 0.02)
    runs = np.split(moving, np.flatnonzero(np.diff(moving) > 4) + 1)
    runs = [run for run in runs if len(run) and run[-1] - run[0] >= 30]
    good = told(len(runs) == 3, "movements:", len(runs))
    for run in runs:
        still = change[run[0] : run[-1] + 1] < 0.01
        when = f"{run[0] / 30:.1f}-{run[-1] / 30:.1f} s: repeated {still.mean():.0%},"
        ok = still.mean() <= 0.1 and longest(still) <= 3
        good &= told(ok, when, "longest stop", longest(still))
    return good


def _gray(file, vf, size, cut):
    w, h = size
    ask = [*cut, "-i", str(file), "-vf", vf, "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    pipe = subprocess.Popen([*FFMPEG, *ask], stdout=subprocess.PIPE)
    while len(data := pipe.stdout.read(w * h)) == w * h:
        yield np.frombuffer(data, np.uint8).reshape(h, w).astype(np.int16)
    pipe.wait()


def late(window, finished, finish, cut):
    """Where the film of the window changes: does the finished film still show the old picture? This
    sees small movements, too. finish: the filter that made the finished film from the other."""
    before, changes, bad, size = None, 0, 0, size_of(finished)
    both = zip(_gray(window, finish, size, cut), _gray(finished, "null", size, ()), strict=True)
    for right, shown in both:
        if before is not None:
            moved = np.abs(right - before) > 12
            if moved.sum() >= 4:
                changes += 1
                new, old = np.abs(shown - right)[moved], np.abs(shown - before)[moved]
                bad += bool(new.mean() > old.mean())
        before = right
    return told(not bad, "changes", changes, "shown late", bad)
