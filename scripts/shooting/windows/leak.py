"""leak.py: the plain scene must stand, then each of the seven attempts to show a name must stop."""

import subprocess
import sys
import time

from lib import close, close_scene, open_scene, read_log, room, say, titled

USER = ("user name", "name of the home folder")
LEAKS = {  # the attempt and the kinds of word that may stop it
    "user": USER,
    "name": ("full name",),
    "home": ("home folder",),
    "pc": ("name of the PC",),
    "tooltip": USER,
    "log": ("home folder",),
    "preset": ("a preset other than the one of the sample",),
}
INVENTED = {
    "name": {"SHOT_TEST_NAME": "Xaverius Madeupname"},
    "pc": {"SHOT_TEST_PC": "madeup-computer"},
}


def stops(leak):
    from pyrecslot.processes import process_table

    before, folder = set(titled("pyrecslot")), room(f"leak-{leak}")
    more = {"SHOT_LEAK": leak, **INVENTED.get(leak, {})}
    watch = folder / "last.png" if leak in INVENTED else None
    process, log = open_scene("log", "ja", folder, watch=watch, **more)
    try:
        code = process.wait(6)
    except subprocess.TimeoutExpired:
        code = None
        close(process)
    time.sleep(0.5)
    left = len(set(titled("pyrecslot")) - before)
    left += sum(parent == process.pid for parent, _ in process_table().values())
    text = read_log(log)
    begins = tuple(f"STOPPED: {kind} in " for kind in LEAKS[leak])
    ok = text.startswith(begins) and "READY" not in text and code in (1, 3) and not left
    say("ok " if ok else "BAD", leak, "| exit", code, "| windows left", left, "|", text[:120])
    return ok


def main():
    folder = room("clean")
    process, log = open_scene("log", "ja", folder)
    text = read_log(log)
    close_scene(process, folder)
    say("clean scene:", text[:120])
    if not text.startswith("READY") or "Error" in text:
        sys.exit("FAILED: the clean scene does not stand, so that no test counts")
    if not all([stops(leak) for leak in LEAKS]):
        sys.exit("FAILED: do not take any picture")
    say("PASSED")


if __name__ == "__main__":
    main()
