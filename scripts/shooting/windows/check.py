"""check.py FILM|PICTURE...: looks for names, real paths and the old name by text recognition.

Of a film: every second, and five pictures a second at the start and the end of a recording (14 to
34 s). Each picture is read twice as large, as it is and inverted. Prints counts, never a name.
"""

import getpass
import platform
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from lib import FFMPEG, TOOLS, WORK, private_words, say
from PIL import Image, ImageOps

FOLDER, PARTS = WORK / "check", 6
LARGEST = 2590  # the text recognition takes no larger side
PATHS = re.compile(r"c:\\users|/users/|/home/")
OLD = re.compile(r"(?<![a-z])recslot")
ALIKE = str.maketrans("i1|!0¥5", "llllo\\s")


def stills(file):
    """The pictures to read, by name."""
    name = f"{file.stem}-{file.suffix[1:]}"
    if file.suffix != ".mp4":
        return [(name, file)]
    for part, cut in {"s": ["fps=1"], "b": ["fps=5", "-ss", "14", "-t", "20"]}.items():
        target = FOLDER / "stills" / f"{name}-{part}%03d.png"
        ask = [*cut[1:], "-i", str(file), "-vf", cut[0], str(target)]
        subprocess.run([*FFMPEG, *ask], check=True)
    return [(p.stem, p) for p in sorted((FOLDER / "stills").glob(f"{name}-*.png"))]


def prepare(job):
    name, file = job
    image = Image.open(file).convert("RGBA")
    flat = Image.new("RGB", image.size, (40, 40, 40))
    flat.paste(image, (0, 0), image)
    k = min(2, LARGEST / max(flat.size))
    large = flat.resize((round(flat.width * k), round(flat.height * k)), Image.LANCZOS)
    large.save(FOLDER / f"{name}.c.png", compress_level=1)
    inverted = ImageOps.autocontrast(ImageOps.invert(large.convert("L")))
    inverted.save(FOLDER / f"{name}.d.png", compress_level=1)


def recognize(part):
    shell = ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "RemoteSigned", "-File"]
    command = [*shell, str(TOOLS / "ocr.ps1"), str(FOLDER), str(part), str(PARTS)]
    done = subprocess.run(command, capture_output=True, text=True, errors="replace")
    if done.returncode:
        say(done.stdout, done.stderr)
        raise SystemExit("the text recognition failed")
    return done.stdout.strip()


def bare(text):
    """Without spaces, and with letters that the recognition mixes up made one."""
    return re.sub(r"\s", "", text).lower().translate(ALIKE).replace("rn", "m")


def one_off(word):
    """Finds the word also with one wrong, missing or additional letter; for 5 letters or more."""
    word = bare(word)
    letters = [re.escape(letter) for letter in word]
    forms = {"".join(letters)}
    if len(word) >= 5:
        for i in range(len(word)):
            forms.add("".join([*letters[:i], ".", *letters[i + 1 :]]))
            if i:
                forms.add("".join([*letters[:i], ".", *letters[i:]]))
            if 0 < i < len(word) - 1:
                forms.add("".join([*letters[:i], *letters[i + 1 :]]))
    return re.compile("|".join(forms))


def main():
    files = [Path(name) for name in sys.argv[1:]]
    if not files or not all(file.is_file() for file in files):
        sys.exit(__doc__)
    shutil.rmtree(FOLDER, ignore_errors=True)
    (FOLDER / "stills").mkdir(parents=True)
    with ThreadPoolExecutor(PARTS) as pool:
        jobs = [job for found in pool.map(stills, files) for job in found]
        list(pool.map(prepare, jobs))
        say(next(iter(list(pool.map(recognize, range(PARTS))))))
    words = [getpass.getuser(), Path.home().name, platform.node(), *private_words()]
    patterns = [one_off(word) for word in words if len(word) > 1]
    proof = one_off("USERPROFILE")
    if not all(p.search(bare(f"x {w} y")) for p, w in zip(patterns, words, strict=False)):
        sys.exit("the count does not work")
    count, proofs = {"names": 0, "real paths": 0, "old name": 0}, 0
    for name, _ in jobs:
        texts = [p.read_text(encoding="utf-8-sig") for p in FOLDER.glob(f"{name}.?.*.txt")]
        if not texts:
            sys.exit("a picture was not read")
        flat = [bare(text) for text in texts]
        found = {
            "names": any(p.search(text) for p in patterns for text in flat),
            "real paths": any(PATHS.search(re.sub(r"\s", "", t).lower()) for t in texts),
            "old name": any(OLD.search(text.lower()) for text in texts),
        }
        proofs += any(proof.search(text) for text in flat)
        for kind, hit in found.items():
            count[kind] += hit
            if hit:
                say(f"{kind} in {name}")
    say("files", len(jobs), *(f"{kind} {number}" for kind, number in count.items()))
    say(f"%USERPROFILE% was read in {proofs} of them")
    sys.exit(bool(count["names"] or count["real paths"]))


if __name__ == "__main__":
    main()
