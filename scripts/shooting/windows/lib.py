"""Read by the other tools, not run by itself: the folders, the list of private words, the windows
and the scenes. Only windows that these tools opened are touched.
"""

import contextlib
import ctypes
import getpass
import os
import shutil
import subprocess
import sys
import time
import traceback
from ctypes import wintypes as wt
from pathlib import Path

# before any program is started: nothing is sent, and no bot is started
os.environ["PYRECSLOT_DISCORD_WEBHOOK_URL"] = ""
os.environ["PYRECSLOT_DISCORD_BOT_TOKEN"] = ""
os.environ["PYTHONUTF8"] = "1"

TOOLS = Path(__file__).resolve().parent
PLAIN = "0x101418"  # the plain color behind the windows
LOSSLESS = ["-c:v", "libx264rgb", "-preset", "ultrafast", "-qp", "0"]
FFMPEG = ["ffmpeg", "-v", "error", "-nostdin", "-y"]


def _words_file():
    """The list of private words: SHOT_WORDS, or the file in the clone that holds these tools."""
    given = os.environ.get("SHOT_WORDS")
    if given:
        return Path(given)
    ask = ["git", "rev-parse", "--path-format=absolute", "--git-path", "info/private-words"]
    found = subprocess.run(ask, capture_output=True, text=True, cwd=TOOLS)
    return Path(found.stdout.strip() or "missing")


def private_words():
    lines = (line.strip() for line in WORDS.read_text(encoding="utf-8-sig").splitlines())
    return [line for line in lines if line and not line.startswith("#")]


def _hide(text, word, shown):
    at = text.lower().find(word.lower())
    while at >= 0:
        text = text[:at] + shown + text[at + len(word) :]
        at = text.lower().find(word.lower(), at + len(shown))
    return text


def mask(text):
    """The text without the home folder, the user name and the private words."""
    home = str(Path.home())
    for path in (home.replace("\\", "\\\\"), home, home.replace("\\", "/")):
        text = _hide(text, path, "%USERPROFILE%")
    for word in (getpass.getuser(), *private_words()):
        if len(word) > 2:
            text = _hide(text, word, "***")
    return text


def say(*parts):
    print(mask(" ".join(map(str, parts))), flush=True)


def _masked_error(kind, error, trace):
    sys.stderr.write(mask("".join(traceback.format_exception(kind, error, trace))))


WORDS = _words_file()
if not WORDS.is_file() or not private_words():
    sys.exit("No list of private words: see README.md")
sys.excepthook = _masked_error
if not os.environ.get("SHOOT"):
    sys.exit("SHOOT is not set: see README.md")
WORK = Path(os.environ["SHOOT"]).resolve()  # the work folder
if WORK.is_relative_to(Path.home()):
    sys.exit("SHOOT lies in the home folder: take a folder outside it")
SRC, CLIPS, RAW, RUNS, OUT = (WORK / name for name in ("src", "v", "raw", "run", "out"))

# The windows -----------------------------------------------------------------------------------
ctypes.WinDLL("shcore").SetProcessDpiAwareness(2)
user32, gdi32, dwmapi = ctypes.WinDLL("user32"), ctypes.WinDLL("gdi32"), ctypes.WinDLL("dwmapi")
_pointer, _number = ctypes.c_void_p, ctypes.c_int
for _call in (
    user32.GetWindowDC,
    gdi32.CreateCompatibleDC,
    gdi32.CreateCompatibleBitmap,
    gdi32.SelectObject,
):
    _call.restype = _pointer
user32.GetWindowDC.argtypes = [wt.HWND]
user32.ReleaseDC.argtypes = [wt.HWND, _pointer]
user32.PrintWindow.argtypes = [wt.HWND, _pointer, wt.UINT]
user32.SetWindowPos.argtypes = [wt.HWND, _pointer, _number, _number, _number, _number, wt.UINT]
gdi32.CreateCompatibleDC.argtypes = [_pointer]
gdi32.CreateCompatibleBitmap.argtypes = [_pointer, _number, _number]
gdi32.SelectObject.argtypes = [_pointer, _pointer]
gdi32.DeleteObject.argtypes = gdi32.DeleteDC.argtypes = [_pointer]
gdi32.GetDIBits.argtypes = [_pointer, _pointer, wt.UINT, wt.UINT, _pointer, _pointer, wt.UINT]


def titled(title):
    """The visible windows with this title; other titles are neither kept nor shown."""
    found = []

    @ctypes.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
    def look(hwnd, _):
        if user32.IsWindowVisible(hwnd):
            text = ctypes.create_unicode_buffer(200)
            user32.GetWindowTextW(hwnd, text, 200)
            if text.value == title:
                found.append(hwnd)
        return True

    user32.EnumWindows(look, 0)
    return found


def own(pid, title, timeout=5):
    """The window with this title that belongs to the program pid or to one that it started."""
    from pyrecslot.processes import process_table

    end = time.time() + timeout
    while time.time() < end:
        table = process_table()
        for hwnd in titled(title):
            owner = wt.DWORD()
            user32.GetWindowThreadProcessId(wt.HWND(hwnd), ctypes.byref(owner))
            at = owner.value
            for _ in range(8):
                if at == pid:
                    return hwnd
                at = table.get(at, (0, ""))[0]
        time.sleep(0.2)
    return None


def frame(hwnd):
    """The window without its invisible border: left, top, right, bottom on the screen."""
    r = wt.RECT()
    dwmapi.DwmGetWindowAttribute(wt.HWND(hwnd), 9, ctypes.byref(r), ctypes.sizeof(r))
    return r.left, r.top, r.right, r.bottom


def outer(hwnd):
    r = wt.RECT()
    user32.GetWindowRect(wt.HWND(hwnd), ctypes.byref(r))
    return r.left, r.top, r.right, r.bottom


def place(hwnd, x, y, w, h):
    """Put the visible frame at x, y with the size w, h."""
    o, f = outer(hwnd), frame(hwnd)
    wide, high = w + (o[2] - o[0]) - (f[2] - f[0]), h + (o[3] - o[1]) - (f[3] - f[1])
    user32.SetWindowPos(hwnd, None, x - (f[0] - o[0]), y - (f[1] - o[1]), wide, high, 0x0014)


def on_top(hwnd):
    user32.SetWindowPos(hwnd, ctypes.c_void_p(-1), 0, 0, 0, 0, 0x0013)


class FlashInfo(ctypes.Structure):
    _fields_ = [
        ("size", wt.UINT),
        ("hwnd", wt.HWND),
        ("flags", wt.DWORD),
        ("count", wt.UINT),
        ("timeout", wt.DWORD),
    ]


def draw_active(hwnd):
    """The title bar as that of the window in front. A window that may not come to the front flashes
    for some seconds, and the end of it would draw the title bar anew: so that is stopped first."""
    stop = FlashInfo(ctypes.sizeof(FlashInfo), hwnd, 0, 0, 0)  # 0: FLASHW_STOP
    user32.FlashWindowEx(ctypes.byref(stop))
    user32.SendMessageW(wt.HWND(hwnd), 0x86, 1, 0)


def picture(hwnd):
    """The window alone, drawn by itself: nothing in front of it or behind it gets in."""
    from PIL import Image

    o, f = outer(hwnd), frame(hwnd)
    w, h = o[2] - o[0], o[3] - o[1]
    dc = user32.GetWindowDC(hwnd)
    memory = gdi32.CreateCompatibleDC(dc)
    bitmap = gdi32.CreateCompatibleBitmap(dc, w, h)
    old = gdi32.SelectObject(memory, bitmap)
    ok = user32.PrintWindow(hwnd, memory, 2)
    head = (ctypes.c_byte * 40)()
    ctypes.memmove(head, (ctypes.c_int32 * 4)(40, w, -h, 1 | 32 << 16), 16)
    data = ctypes.create_string_buffer(w * h * 4)
    gdi32.SelectObject(memory, old)
    gdi32.GetDIBits(memory, bitmap, 0, h, data, head, 0)
    gdi32.DeleteObject(bitmap)
    gdi32.DeleteDC(memory)
    user32.ReleaseDC(hwnd, dc)
    if not ok:
        raise RuntimeError("PrintWindow failed")
    image = Image.frombuffer("RGB", (w, h), data, "raw", "BGRX", 0, 1)
    return image.crop((f[0] - o[0], f[1] - o[1], f[2] - o[0], f[3] - o[1]))


# The programs ----------------------------------------------------------------------------------
def close(process):
    """End one program that these tools started, with what it started."""
    if process.poll() is None:
        kill = ["taskkill", "/PID", str(process.pid), "/T", "/F"]
        subprocess.run(kill, capture_output=True)
        process.wait(10)


def play(clip, title, x, y, w, h):
    """A sample in a window of its own."""
    look = ["-v", "quiet", "-nostats", "-loop", "0", "-window_title", title]
    spot = ["-left", str(x), "-top", str(y), "-x", str(w), "-y", str(h)]
    return subprocess.Popen(
        ["ffplay", *look, *spot, str(CLIPS / clip)],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def size_of(file):
    """Width and height of a film or a picture."""
    ask = ["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height"]
    shown = subprocess.run(
        [*ask, "-of", "csv=p=0", str(file)], capture_output=True, text=True, check=True
    )
    return tuple(map(int, shown.stdout.strip().strip(",").split(",")[:2]))


def room(name, batch="window.mp4"):
    """A new made-up home folder with the recordings that the scenes use."""
    folder = RUNS / f"{time.strftime('%Y%m%d-%H%M%S')}-{name}"
    videos = folder / "home" / "sample" / "Videos"
    for part, clip, at in (("pyrecslot", "window.mp4", "21.00.00"), ("batch", batch, "19.30.00")):
        (videos / part).mkdir(parents=True)
        shutil.copy(CLIPS / clip, videos / part / f"pyrecslot 2026-12-28 {at}.mp4")
    import pyrecslot.gui  # shoot.py copies only the .ico; "about" shows the .png beside it

    icon = Path(pyrecslot.gui.__file__).parent / "assets" / "pyrecslot.png"
    shutil.copy(icon, folder / icon.name)
    return folder


def read_log(log):
    return log.read_text(encoding="utf-8", errors="replace").strip()


def open_scene(scene, lang, folder, size=(1000, 850), watch=None, **more):
    """Start shoot.py and wait until the scene stands or has ended: its process and its log.

    more: values for shoot.py (SHOT_...), set by name for this scene only.
    """
    log = folder / "out.txt"
    values = {"SHOT_W": str(size[0]), "SHOT_H": str(size[1]), **more}
    os.environ["SHOT_WORDS"] = str(WORDS)
    for name, value in values.items():
        os.environ[name] = value
    with log.open("w", encoding="utf-8") as out:
        process = subprocess.Popen(
            [sys.executable, "-X", "utf8", str(TOOLS.parent / "shoot.py"), scene, lang, folder],
            cwd=folder,
            stdin=subprocess.DEVNULL,
            stdout=out,
            stderr=subprocess.STDOUT,
        )
    for name in values:
        os.environ.pop(name)
    end = time.time() + 40
    while time.time() < end and process.poll() is None:
        text = read_log(log)
        if "READY" in text or "Error" in text:
            break
        if watch:  # the last picture before the end, only for tests with an invented name
            with contextlib.suppress(Exception):
                hwnd = own(process.pid, "pyrecslot", 0.1)
                if hwnd:
                    picture(hwnd).save(watch)
        time.sleep(0.05 if watch else 0.2)
    return process, log


def close_scene(process, folder):
    (folder / "stop").touch()
    try:
        process.wait(8)
    except subprocess.TimeoutExpired:
        close(process)
