"""setup.py [COMMIT]: make the work folder: pyrecslot with its .venv, and the samples.

COMMIT is origin/main if left out. Opens no window. Run it with "uv run --no-project python".
"""

import io
import os
import re
import shutil
import subprocess
import sys
import tarfile

from lib import OUT, RAW, RUNS, SRC, TOOLS, WORK, say


def run(*command, **options):
    return subprocess.run(list(map(str, command)), check=True, **options)


def check_programs():
    for name in ("ffmpeg", "ffplay", "ffprobe", "uv", "git"):
        if not shutil.which(name):
            sys.exit(f"{name} is missing: see README.md")
    filters = run("ffmpeg", "-hide_banner", "-filters", capture_output=True, text=True).stdout
    for name in ("gfxcapture", "ddagrab", "drawtext", "gradients"):
        if not re.search(rf"\b{name}\b", filters):
            sys.exit(f"this ffmpeg has no {name}: take a full build of 8.1 or later")


def main():
    commit = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
    check_programs()
    os.environ.pop("VIRTUAL_ENV", None)  # that of "uv run" is not the one to fill
    for folder in (RAW, RUNS, OUT):
        folder.mkdir(parents=True, exist_ok=True)
    top = run("git", "rev-parse", "--show-toplevel", cwd=TOOLS, capture_output=True, text=True)
    packed = run("git", "archive", commit, cwd=top.stdout.strip(), capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(packed)) as files:
        files.extractall(SRC, filter="data")
    run("uv", "sync", "-q", "--all-extras", cwd=SRC)
    python = SRC / ".venv" / "Scripts" / "python.exe"
    run("uv", "pip", "install", "-q", "--python", python, "numpy", "pillow")
    # the window program of Flet: pyrecslot would fetch it at its first start
    ready = "import flet_desktop as f; f.ensure_client_cached()"
    run(python, "-c", ready, stdout=subprocess.DEVNULL)
    make = ("uv", "run", "-q", "--no-project", "--with", "matplotlib", "python")
    run(*make, TOOLS / "sample.py")
    shown = "import pyrecslot; print(pyrecslot.__version__)"
    version = run(python, "-c", shown, capture_output=True, text=True).stdout.strip()
    say(f"ready: pyrecslot {version} in {WORK}")


if __name__ == "__main__":
    main()
