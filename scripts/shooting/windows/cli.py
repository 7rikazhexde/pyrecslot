"""cli.py: the picture of the command line, cli-run.png -> out/, in the form of a terminal.

    python cli.py                      a real dry run: no key is sent and nothing is recorded
    python cli.py in FOLDER ARGUMENT...  pyrecslot itself, in the made-up home folder FOLDER

The second way is used by this script and by vlc.py.
"""

import os
import subprocess
import sys
from pathlib import Path

from lib import OUT, RUNS, TOOLS, mask, say

COMMAND = ["run", "--now", "--duration", "10s", "--dry-run"]
COLUMNS, SIZE, LINE, EDGE, FINE = 100, 26, 40, 44, 4
TIME = 21  # the letters of the date at the start of a line of the log


def inside(home, arguments):
    """pyrecslot with a made-up home folder; no saved secret is looked at."""
    os.environ["USERPROFILE"] = os.environ["HOME"] = str(home)
    os.environ["APPDATA"] = str(home / "AppData" / "Roaming")
    os.environ["LOCALAPPDATA"] = str(home / "AppData" / "Local")
    os.environ["PYRECSLOT_LANG"] = "en"
    Path.home = classmethod(lambda cls: cls(home))
    from pyrecslot import settings
    from pyrecslot.reservation import capture

    settings.UserEnvironment.read = lambda self, name: None
    settings.UserEnvironment.left_over = lambda self, name: None
    capture.read_gallery_dir = lambda *a, **k: home / "Videos"
    import pyrecslot.cli.app as app

    sys.argv = ["pyrecslot", "--config", str(home / "empty.toml"), *arguments]
    return app.main()


def start(name, *arguments):
    """Run it as a program of its own: what it printed."""
    home = RUNS / name / "home" / "sample"
    for part in ("Videos", "AppData/Roaming", "AppData/Local"):
        (home / part).mkdir(parents=True, exist_ok=True)
    (home / "empty.toml").write_text("")
    done = subprocess.run(
        [sys.executable, str(TOOLS / "cli.py"), "in", str(home), *map(str, arguments)],
        capture_output=True,
        encoding="utf-8",
    )
    if done.returncode:
        say(done.stdout, done.stderr)
        sys.exit("pyrecslot failed")
    return done.stdout


def draw(text):
    from PIL import Image, ImageDraw, ImageFont

    font = ImageFont.truetype("CascadiaMono.ttf", SIZE)
    rows = [[("PS> ", "#7aa2f7"), (f"pyrecslot {' '.join(COMMAND)}", "#ffffff")]]
    for line in filter(None, map(str.rstrip, text.splitlines())):
        while line:  # wrapped as in a terminal of this width
            if line.startswith("[20"):
                rows.append([(line[:TIME], "#8b93a5"), (line[TIME:COLUMNS], "#d6d9e0")])
            else:
                rows.append([(line[:COLUMNS], "#d6d9e0")])
            line = line[COLUMNS:]
    w, h = int(font.getlength("M" * COLUMNS)) + 2 * EDGE, LINE * len(rows) + 2 * EDGE
    image = Image.new("RGB", (w, h), "#16181d")
    pen = ImageDraw.Draw(image)
    for n, row in enumerate(rows):
        x = EDGE
        for part, color in row:
            pen.text((x, EDGE + n * LINE), part, font=font, fill=color)
            x += font.getlength(part)
    corners = Image.new("L", (w * FINE, h * FINE), 0)
    box = (0, 0, w * FINE - 1, h * FINE - 1)
    ImageDraw.Draw(corners).rounded_rectangle(box, 20 * FINE, fill=255)
    image.putalpha(corners.resize((w, h), Image.LANCZOS))
    return image


def main():
    if sys.argv[1:2] == ["in"]:
        sys.exit(inside(Path(sys.argv[2]), sys.argv[3:]))
    text = start("cli", *COMMAND)
    if mask(text) != text:
        sys.exit("STOPPED: a name in the text. Nothing was drawn.")
    say(text)
    draw(text).save(OUT / "cli-run.png", optimize=True)
    say("cli-run.png")


if __name__ == "__main__":
    main()
