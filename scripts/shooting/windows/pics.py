"""pics.py LANG [NAME...]: pictures of the window of pyrecslot -> raw/, then picfinish.py cuts them
-> out/. All if no name is given.
"""

import sys
import time

import picfinish
from lib import (
    RAW,
    close_scene,
    draw_active,
    open_scene,
    own,
    picture,
    place,
    read_log,
    room,
    say,
)

SIZE = {"crop": (1240, 983), "settings": (1000, 1030)}


def take(scene, lang, name, **more):
    """One picture, as raw/NAME-LANG.png."""
    size, folder = SIZE.get(scene, (1000, 850)), room(f"{name}-{lang}")
    process, log = open_scene(scene, lang, folder, size, **more)
    try:
        hwnd = own(process.pid, "pyrecslot") if process.poll() is None else None
        time.sleep(0.5)
        text = read_log(log)
        say(name, text)
        if not hwnd or "READY" not in text or "Error" in text:
            sys.exit(f"{name}: no picture")
        place(hwnd, 60, 0, *size)
        time.sleep(0.8)
        draw_active(hwnd)
        time.sleep(0.25)
        picture(hwnd).save(RAW / f"{name}-{lang}.png")
    finally:
        close_scene(process, folder)


def main():
    lang, names = (sys.argv[1:] or [""])[0], sys.argv[2:] or list(picfinish.NAMES)
    if lang not in ("ja", "en") or set(names) - set(picfinish.NAMES):
        sys.exit(f"{__doc__}\nNAME: {' '.join(picfinish.NAMES)}")
    for name in names:
        take(name, lang, name, **({"SHOT_LOG": "1"} if name == "log" else {}))
        if name == "settings":  # the lower end, for picfinish.py to join
            take(name, lang, "settings-end", SHOT_SCROLL="1")
    picfinish.finish(lang, names)


if __name__ == "__main__":
    main()
