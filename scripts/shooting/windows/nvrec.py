"""The recordings that NVIDIA App makes during a take: watched and put away without being opened.

    python nvrec.py state RUN_FOLDER     does one of them still grow?
    python nvrec.py away RUN_FOLDER      take their names out of the video folder of the user

NVIDIA App saves in the real video folder. pyrecslot must not see that folder, as it holds the
user's own videos. So each new recording gets a second name (a hard link: the same file, not a copy)
in the made-up home folder. "away" removes the first name; the data stays in RUN_FOLDER.
Only files that were not there before, and whose names are those of NVIDIA App, are touched. Only
the part of a path below the video folder is kept or printed.
"""

import json
import os
import re
import sys
import time
from pathlib import Path

os.environ["PYRECSLOT_DISCORD_WEBHOOK_URL"] = ""
os.environ["PYRECSLOT_DISCORD_BOT_TOKEN"] = ""

# bound here, before shoot.py puts a made-up one in its place
from pyrecslot.reservation.capture import read_gallery_dir

FOLDER = "Desktop"
NAME = re.compile(r"Desktop \d{4}\.\d{2}\.\d{2} - \d{2}\.\d{2}\.\d{2}\.\d{2}\.mp4")


def names():
    with os.scandir(read_gallery_dir() / FOLDER) as found:
        return {entry.name for entry in found if NAME.fullmatch(entry.name)}


def mirror(run, videos, seconds=180):
    """Until the program ends: give every new recording its second name, and note it."""
    before, listed, end = names(), [], time.time() + seconds
    (run / "before.json").write_text(json.dumps({"count": len(before), "at": time.time()}))
    while time.time() < end:
        for name in names() - before:
            source = read_gallery_dir() / FOLDER / name
            os.link(source, videos / FOLDER / name)
            before.add(name)
            state = source.stat()
            listed.append({"name": name, "file": state.st_ino, "made": state.st_birthtime})
            (run / "recorded.json").write_text(json.dumps(listed))
        time.sleep(0.1)


def recorded(run):
    """The first name, the second name and the number of each recording of this take."""
    file, out = run / "recorded.json", []
    if not file.exists():
        return out
    began = json.loads((run / "before.json").read_text())["at"]
    for one in json.loads(file.read_text()):
        real = read_gallery_dir() / FOLDER / one["name"]
        link = run / "home" / "sample" / "Videos" / FOLDER / one["name"]
        known = NAME.fullmatch(one["name"]) and one["made"] >= began - 1
        if known and link.exists() and link.stat().st_ino == one["file"]:
            out.append((real, link, one["file"]))
        else:
            print("NOT SURE about one recording: left alone")
    return out


def growing(run, seconds=3):
    first = {link: link.stat().st_size for _, link, _ in recorded(run)}
    time.sleep(seconds)
    return any(link.stat().st_size != size for link, size in first.items())


def away(run):
    if growing(run):
        sys.exit("STILL GROWING: nothing done")
    for real, link, number in recorded(run):
        name = f"{FOLDER}/{real.name}"
        same = real.exists() and real.stat().st_ino == number == link.stat().st_ino
        if same and real.stat().st_nlink == 2:
            real.unlink()
            print("taken out of the video folder, unopened:", name, "| kept:", link.exists())
        else:
            print("LEFT ALONE:", name)


if __name__ == "__main__":
    import lib  # noqa: F401 - errors without the home folder

    if len(sys.argv) != 3 or sys.argv[1] not in ("state", "away"):
        sys.exit(__doc__)
    folder = Path(sys.argv[2]).resolve()
    if sys.argv[1] == "away":
        away(folder)
    else:
        print("recordings", len(recorded(folder)), "| still growing:", growing(folder))
