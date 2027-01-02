"""names.py FOLDER: count private words, real paths and the old name in the recognized text. Never
prints one.
"""

import os
import re
import sys
from pathlib import Path

WORDS = [
    line.strip().lower() for line in Path(os.environ["SHOT_WORDS"]).read_text("utf-8").splitlines()
]
WORDS = [word.replace(" ", "") for word in WORDS if word and not word.startswith("#")]
PATHS = re.compile(r"/home/|/users/|/root|/tmp|c:\\")
OLD = re.compile(r"(?<![a-z])recslot")

pictures = list(Path(sys.argv[1]).glob("*.png"))
count = {"names": 0, "real paths": 0, "old name": 0}
for picture in pictures:
    text = picture.with_suffix(".txt").read_text("utf-8").lower()
    flat = re.sub(r"[ \t]", "", text)
    found = {
        "names": sum(flat.count(word) for word in WORDS),
        "real paths": len(PATHS.findall(text)),
        "old name": len(OLD.findall(text)),
    }
    for kind, number in found.items():
        count[kind] += number
        if number:
            print(f"{kind} in {picture.name}")
print("files", len(pictures), *(f"{kind} {number}" for kind, number in count.items()))
sys.exit(not pictures or any(count.values()))
