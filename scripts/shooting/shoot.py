"""Show one scene in the real window of pyrecslot, for the pictures and videos of the docs.

    python shoot.py SCENE LANGUAGE WORK_FOLDER

The same scenes, entries and sizes on Windows, macOS and Linux. Nothing is sent, and nothing
is saved outside WORK_FOLDER. Only "flow" and "several-flow" record, and only windows whose title
begins with "pyrecslot sample". On Windows, "nvidia-flow" lets the real NVIDIA App record the whole
screen into its own video folder (see windows/nvrec.py), unless SHOT_DRY is set.
Runs on a made-up home folder, and ends before anything is shown that holds the user name, the home
folder, the name of the PC or a word of the file named by SHOT_WORDS. It cannot read pictures: look
at every picture and video, too. WORK_FOLDER must lie outside the home folder.
Prints READY once the scene stands, and ends when the file WORK_FOLDER/stop appears.
"""

# ruff: noqa: E402 - the home folder must be replaced before pyrecslot is imported

import asyncio
import builtins
import contextlib
import getpass
import os
import socket
import sys
import time
import traceback
from datetime import datetime, timedelta
from pathlib import Path

SCENE, LANG, WORK = sys.argv[1], sys.argv[2], Path(sys.argv[3]).resolve()
SCENES = [
    "gui",
    "light",
    "nvidia",
    "window",
    "two-windows",
    "log",
    "settings",
    "about",
    "versions",
    "update",
    "crop",
    "area",
    "adjust",
    "auto",
    "process",
    "several",
    "flow",
    "several-flow",
    "nvidia-flow",
]
if SCENE not in SCENES or LANG not in ("ja", "en"):
    sys.exit(f"unknown scene or language; scenes: {' '.join(SCENES)}")
WIN, MAC = sys.platform == "win32", sys.platform == "darwin"
NVIDIA_FLOW = SCENE == "nvidia-flow"
if NVIDIA_FLOW and not WIN:
    sys.exit("nvidia-flow: only on Windows")

# 1. What must never be seen: collected before anything is replaced. Never printed, only its kind.
REAL_HOME = Path.home()
COMMON = {"root", "user", "home", "admin", "localhost"}


def stop(kind, where):
    builtins.print(f"STOPPED: {kind} in {where}. Nothing was shown.", flush=True)
    if WIN:  # the window is a program of its own there: it must not stay open
        import subprocess
        import threading

        threading.Timer(1, lambda: os._exit(3)).start()
        subprocess.run(["taskkill", "/PID", str(os.getpid()), "/T", "/F"], capture_output=True)
    else:  # only the programs that this one has started
        import signal
        import subprocess

        listed = subprocess.run(
            ["ps", "-A", "-o", "pid=,ppid="], capture_output=True, text=True
        ).stdout.split()
        above = dict(zip(map(int, listed[::2]), map(int, listed[1::2]), strict=False))

        def ours(pid):
            while pid in above:
                pid = above[pid]
                if pid == os.getpid():
                    return True
            return False

        for pid in filter(ours, list(above)):
            with contextlib.suppress(OSError):
                os.kill(pid, signal.SIGTERM)
    os._exit(3)


def system_names():
    """The names as the system knows them, also if the home folder was replaced before the start.

    The full name of the account is taken whole and in its parts.
    """
    if WIN:
        import ctypes

        name, home, size = (
            ctypes.create_unicode_buffer(257),
            ctypes.create_unicode_buffer(1024),
            ctypes.c_ulong(257),
        )
        ctypes.windll.advapi32.GetUserNameW(name, ctypes.byref(size))
        ctypes.windll.shell32.SHGetFolderPathW(None, 40, None, 0, home)
        if not name.value or not home.value:
            stop("no answer", "the names of the system")
        full, length = ctypes.create_unicode_buffer(257), ctypes.c_ulong(257)
        ctypes.windll.secur32.GetUserNameExW(
            3, full, ctypes.byref(length)
        )  # empty for a local account
        return name.value, Path(home.value), [], full.value
    import pwd

    user, computer = pwd.getpwuid(os.getuid()), []
    if MAC:
        import subprocess

        for kind in ("ComputerName", "LocalHostName"):
            computer.append(
                subprocess.run(["scutil", "--get", kind], capture_output=True, text=True).stdout
            )
    return user.pw_name, Path(user.pw_dir), computer, user.pw_gecos.split(",")[0]


def forbidden():
    host = os.environ.get("SHOT_TEST_PC") or socket.gethostname()
    found = [("user name", getpass.getuser()), ("name of the home folder", REAL_HOME.name)]
    found += [("name of the PC", host), ("name of the PC", host.split(".")[0])]
    listed = os.environ.get(
        "SHOT_WORDS"
    )  # a file with one forbidden word per line, never committed
    if listed:
        found += [
            ("forbidden word", line)
            for line in Path(listed).read_text(encoding="utf-8").splitlines()
        ]
    user, real_home, computer, full = system_names()
    full = os.environ.get("SHOT_TEST_NAME") or full
    found += [("full name", full)] + [
        ("full name", part) for part in full.split() if len(part) >= (4 if part.isascii() else 1)
    ]
    found += [("user name", user), ("name of the home folder", real_home.name)] + [
        ("name of the PC", name) for name in computer
    ]
    words = [(kind, word.strip().lower()) for kind, word in found]
    words = [
        (kind, word)
        for kind, word in words
        if len(word) >= (3 if word.isascii() else 2) and word not in COMMON
    ]
    homes = [str(REAL_HOME).lower(), str(real_home).lower()]
    paths = {
        path
        for home in homes
        for path in (home, home.replace("\\", "/"), home.replace("\\", "\\\\"))
    }
    return words + [("home folder", path) for path in paths if len(path) > 4]


WORDS = sorted(
    ((kind, word.encode()) for kind, word in forbidden()), key=lambda found: -len(found[1])
)  # a path before the name in it


def broken(data):
    """The kind of the first forbidden word in data, or None."""
    data = (data if isinstance(data, bytes) else str(data).encode()).lower()
    return next((kind for kind, word in WORDS if word in data), None)


if broken(str(WORK)):
    stop(broken(str(WORK)), "the path of WORK_FOLDER (take one outside the home folder)")
if not WORDS:
    stop("nothing to look for", "the list of forbidden words")


def print(*parts, **options):
    text = " ".join(map(str, parts))
    builtins.print(
        text if not broken(text) else f"(a line with a {broken(text)} was left out)", **options
    )


# 2. The whole home folder is a made-up one, before pyrecslot is loaded. Changing pyrecslot.home
# alone
#    is not enough: the default save folder comes from Path.home().
FAKE = WORK / "home" / "sample"  # the home folder of a user "sample"
FAKE.mkdir(parents=True, exist_ok=True)
CLIENTS = (
    sorted((REAL_HOME / ".flet" / "client").glob("*")) if (REAL_HOME / ".flet").is_dir() else []
)
if WIN:
    exe = next((e for c in reversed(CLIENTS) for e in c.rglob("flet.exe")), None)
    if exe:
        os.environ.setdefault("FLET_VIEW_PATH", str(exe.parent))  # not sent to the window
elif CLIENTS and not (FAKE / ".flet").exists():
    (FAKE / ".flet").symlink_to(REAL_HOME / ".flet")
if (
    not (WIN or MAC)
    and (REAL_HOME / ".config" / "dconf").is_dir()
    and not (FAKE / ".config" / "dconf").exists()
):
    (FAKE / ".config").mkdir(exist_ok=True)
    (FAKE / ".config" / "dconf").symlink_to(
        REAL_HOME / ".config" / "dconf"
    )  # the look of the title bar
os.environ["HOME"] = str(FAKE)
if WIN:
    os.environ["USERPROFILE"] = str(FAKE)
    os.environ["APPDATA"], os.environ["LOCALAPPDATA"] = (
        str(FAKE / "AppData" / "Roaming"),
        str(FAKE / "AppData" / "Local"),
    )
else:
    for name in ("USERPROFILE", "APPDATA", "LOCALAPPDATA", "XDG_CONFIG_HOME", "XDG_STATE_HOME"):
        os.environ.pop(name, None)
Path.home = classmethod(lambda cls: cls(FAKE))
for name in ("PYRECSLOT_DISCORD_WEBHOOK_URL", "PYRECSLOT_DISCORD_BOT_TOKEN"):
    os.environ[name] = ""  # nothing is sent, and no bot is started
os.environ["PYRECSLOT_LANG"] = LANG

# 3. The guard: everything that Python sends to the window passes here, later updates, tooltips and
#    log lines out of view too. A message with a forbidden word is not sent, and the program ends.
import flet as ft
import flet.messaging.flet_socket_server as SERVER


class Guard:
    checked = 0

    def __getattr__(self, name):
        return getattr(_msgpack, name)

    def packb(self, *args, **options):
        body = _msgpack.packb(*args, **options)
        if broken(body):
            stop(broken(body), "what pyrecslot was about to show")
        Guard.checked += 1
        return body


_msgpack, SERVER.msgpack = SERVER.msgpack, Guard()

VARIABLE = "%USERPROFILE%" if WIN else "$HOME"
if not (WIN or MAC):  # the desktop names the folder for videos in the language of the user
    (FAKE / ".config").mkdir(exist_ok=True)
    (FAKE / ".config" / "user-dirs.dirs").write_text(
        'XDG_VIDEOS_DIR="$HOME/%s"\n' % ("ビデオ" if LANG == "ja" else "Videos"), encoding="utf-8"
    )
from pyrecslot import config as C
from pyrecslot import settings, state

state.default_state_dir = lambda: WORK / "state"
import pyrecslot.home as home

assert home.home_dir() == str(FAKE) and C.Path.home() == FAKE, (
    "the home folder is not the made-up one"
)
settings.UserEnvironment.read = lambda self, name: None  # the saved secrets are not looked at
settings.UserEnvironment.left_over = lambda self, name: None


def refuse(*args, **options):
    raise RuntimeError("nothing is saved while pictures are taken")


settings.UserEnvironment.write = refuse
if MAC:
    import pyrecslot.discord.keychain as KEYCHAIN

    KEYCHAIN._security = refuse  # the keychain is not opened by any way
import pyrecslot.gui.app as G
import pyrecslot.gui.recorder_view as RV
import pyrecslot.gui.versions as VER
from pyrecslot.cropping.crop import CropJob, CropRect, JobState, JobStatus
from pyrecslot.gui.reservations import Entry
from pyrecslot.gui.session import Progress
from pyrecslot.recording.screens import Display, Window
from pyrecslot.state import Status

VERSION = os.environ.get("SHOT_VERSION") or VER.__version__
SLOW = float(
    os.environ.get("SHOT_SLOW", "1")
)  # area and adjust take this many times longer; the film is sped up by the same factor


async def rest(seconds):
    await asyncio.sleep(seconds * SLOW)


PRESET = os.environ.get("SHOT_PRESET", "1280:720:0:74")  # the picture inside the recorded window
NAME = "Movies" if MAC else "ビデオ" if LANG == "ja" and not WIN else "Videos"
VIDEOS = FAKE / NAME
SEP = "\\" if WIN else "/"
DAY = "2026-12-28"


def shown(*parts):
    return SEP.join((VARIABLE, NAME, *parts))


def stem(at):
    return f"pyrecslot {DAY} {at}"


W, H = int(os.environ.get("SHOT_W", 1000)), int(os.environ.get("SHOT_H", 850))

CONFIG = FAKE.joinpath(
    *(("AppData", "Roaming") if WIN else (".config",)), "pyrecslot", "config.toml"
)
CONFIG.parent.mkdir(parents=True, exist_ok=True)
(VIDEOS / "pyrecslot").mkdir(parents=True, exist_ok=True)
(VIDEOS / "batch").mkdir(exist_ok=True)
import shutil

shutil.rmtree(WORK / "state", ignore_errors=True)  # else pyrecslot tells about the scene before
for old in VIDEOS.rglob("pyrecslot *_crop*.mp4"):
    old.unlink()  # else the next one is named "_2"
TEXT = 'margin = "1s"\n\n[notify.discord]\nevents = ["start", "complete", "warn"]\n\n'
TEXT += (
    "[resize]\nwidth = 640\n"
    if SCENE in ("area", "auto")
    else f'[crop.presets]\nplayer = "{PRESET}"\n\n[resize]\nwidth = 640\n'
)
if WIN:
    TEXT += '\n[recorder]\nname = "%s"\n' % (
        "nvidia" if SCENE in ("nvidia", "nvidia-flow") else "ffmpeg"
    )
if os.environ.get("SHOT_LEAK") == "preset":
    TEXT += '\n[crop]\npresets.other = "1280:720:0:74"\n' if "[crop.presets]" not in TEXT else ""
    TEXT = TEXT.replace("[crop.presets]\n", '[crop.presets]\nother = "1280:720:0:74"\n')
CONFIG.write_text(TEXT, encoding="utf-8")

if WIN:  # pyrecslot does not expand the variable in what is typed; the shown text stays as typed
    G.typed_path = lambda text: os.path.expandvars(text.strip())
G.ICON = Path(shutil.copy(G.ICON, WORK / G.ICON.name))  # its path is sent to the window, too
G.PyrecslotApp.check_for_update = lambda self, *a, **k: None
G.PyrecslotApp.start_bot = lambda self, *a, **k: None
VER.__version__ = VERSION
if NVIDIA_FLOW:  # it must take the real video folder before the next lines hide it
    sys.path.insert(0, str(Path(__file__).resolve().parent / "windows"))
    import nvrec
if WIN:
    G.capture.read_gallery_dir = lambda *a, **k: (
        VIDEOS
    )  # the folder of NVIDIA App comes from the registry of the real user
if hasattr(G, "__version__"):
    G.__version__ = VERSION

REAL = SCENE in ("flow", "several-flow", "nvidia-flow")  # makes a real recording
if NVIDIA_FLOW:
    import ctypes
    import threading

    from pyrecslot.reservation import sender

    (VIDEOS / nvrec.FOLDER).mkdir(exist_ok=True)

    def mirror():
        try:
            nvrec.mirror(WORK, VIDEOS)
        except Exception as error:
            print("Error MIRROR", type(error).__name__, flush=True)

    if not os.environ.get("SHOT_DRY") and "SHOT_PRESS" in os.environ:
        threading.Thread(target=mirror, daemon=True).start()
    _send, clock = sender.SendInputSender.send, ctypes.windll.kernel32.GetTickCount
    clock.restype = ctypes.c_uint

    def send(self, hotkey):  # the times of the keys, so that film.py does not take them for a user
        begin = clock()
        try:
            _send(self, hotkey)
        finally:
            print("KEY", hotkey.text, begin, clock(), flush=True)

    sender.SendInputSender.send = send
if REAL:
    _sources = RV.system_sources

    def only_samples():
        windows, displays = _sources()
        return lambda: [w for w in windows() if w.title.startswith("pyrecslot sample")], displays

    RV.system_sources = only_samples
else:  # made-up windows: titles of the real ones must not be seen
    A, B = (
        ("サンプル動画 A", "サンプル動画 B")
        if LANG == "ja"
        else ("Sample video A", "Sample video B")
    )
    one, two = (
        ("chrome.exe", "msedge.exe")
        if WIN
        else ("Safari", "Google Chrome")
        if MAC
        else ("firefox", "vlc")
    )
    WINDOWS = [Window(2, B, two, 20, 1280, 800), Window(3, A, one, 10, 1280, 800)]
    SCREENS = [Display(1, 1920, 1080, True, 1)]
    RV.system_sources = lambda *a: (lambda: list(WINDOWS), lambda: list(SCREENS))
    if not (WIN or MAC):
        RV.playing_programs = lambda: [one, two]
        RV.RecorderPanel.__init__.__kwdefaults__["playing"] = lambda: [one, two]

if SCENE == "several" and not MAC:
    import pyrecslot.cli.app as CLI
    from pyrecslot.recording.ffrecord import FfmpegRecorder

    class StandIn(FfmpegRecorder):
        """Records nothing: an empty file with a size."""

        def prepare(self, like=None):
            pass

        def check(self):
            self.chosen = "window, 1280 x 800"

        def start(self, now):
            self._stem = self._name(now)
            part = self._part(".pyrecslot-video")
            part.touch()
            os.truncate(part, 412 * 1024 * 1024)
            self._video = 1

        def ended(self):
            return False

        def paused(self):
            return False

        def stop(self):
            return self._part(".pyrecslot-video")

    CLI._with_ffmpeg = lambda: StandIn

if SCENE in ("area", "adjust", "auto"):  # the window keeps its size when the dialog is closed
    from pyrecslot.gui.window import WindowRoom

    async def keep(self):
        pass

    WindowRoom.restore = keep


# only the preset of the sample may be seen: whatever its name is, another one ends the program
def only_player(presets, where):
    if set(presets) - {"player"}:
        stop("a preset other than the one of the sample", where)


only_player(C.load_config(CONFIG).crop.presets, "the settings")
_apply = G.PyrecslotApp._apply_config


def apply(self, config, *args, **options):
    only_player(config.crop.presets, "the settings")
    return _apply(self, config, *args, **options)


G.PyrecslotApp._apply_config = apply

if (
    MAC and not REAL
):  # a Mac would record the real windows with the made-up numbers: nothing real is opened
    import pyrecslot

    sys.path.insert(
        0, str(Path(pyrecslot.__file__).resolve().parents[2])
    )  # the tests of the worktree
    from pyrecslot.recording import sckshared
    from tests.recording.test_sckrecord import FakeScreen

    class Screen(FakeScreen):
        def __init__(self):
            super().__init__()
            self.open_windows = WINDOWS

        def displays(self):
            return SCREENS

        def picture(self, source):
            return self.pictures[0]

        def open(self, source, path, sound):
            stream = super().open(source, path, sound)
            go = stream.start

            def start():
                go()
                os.truncate(path, 412 * 1024 * 1024)

            stream.start = start
            return stream

    class Silent:
        def start(self):
            return True

        def stop(self):
            return True

    sckshared.SharedMac.__init__.__defaults__ = (Screen, Silent)

_build = G.PyrecslotApp._build


def build(self, defaults):
    _build(self, defaults)
    self.page.window.width, self.page.window.height = W, H
    if MAC:
        self.page.window.top = 33  # below the menu bar, else the height varies
    self.page.theme_mode = ft.ThemeMode.LIGHT if SCENE == "light" else ft.ThemeMode.DARK


G.PyrecslotApp._build = build


def event(control):
    return ft.Event(name="x", control=control)


def folder(app, name="pyrecslot"):
    app.recorder_panel.folder.value = shown(name)


def ticks(app):
    app.crop.value = app.resize.value = True
    app.crop_preset.value, app.crop_width.value = "player", "640"
    app._refresh_crop()
    app.crop_width.disabled = False


def mode(app, control, value):
    control.selected = [value]
    app._on_mode_change(event(control))


def times(app, begin, end):
    def at(minutes):
        return f"{datetime.now() + timedelta(minutes=minutes):%H:%M}"

    mode(app, app.start_mode, "time" if begin else "now")
    app.start_time.value = at(begin) if begin else ""
    mode(app, app.stop_mode, "end")
    app.end_time.value = at(end)


def choose_kind(app, kind):
    panel = app.recorder_panel
    panel.kind.selected = [kind]
    panel._select_kind(None)


def choose(app, number, which):
    """Which: 0 or 1, the first or the second made-up program."""
    control = app.recorder_panel._choices[number].dropdown
    dialog = not (WIN or MAC)
    control.value = (one, two)[which] if dialog else ("3", "2")[which]
    control.on_select(None)


def pretend(app, entries, videos, jobs):
    """Show reservations and videos that do not exist."""
    session = app.session
    kind = type(session)
    kind.entries = lambda self: entries
    kind.running = property(lambda self: bool(entries))
    kind.videos = lambda self: videos
    session.crop_queue.snapshot = lambda: jobs


async def scene(app):
    page, panel = app.page, app.recorder_panel
    if SCENE not in ("nvidia", "nvidia-flow"):  # NVIDIA App has a folder of its own
        folder(app)
    if SCENE in ("gui", "light", "nvidia"):
        from pyrecslot.gui.session import Video

        ticks(app)
        base = VIDEOS / "made-up"
        base.mkdir(exist_ok=True)
        growing, done = (
            base / f"{stem('21.00.00')}.mp4",
            base / f"{stem('19.30.00')}_crop_resize.mp4",
        )
        for path, size in ((growing, 412.0 * 1024 * 1024), (done, 26.4 * 1024 * 1024)):
            path.touch()
            os.truncate(path, int(size))
        rect = CropRect(1280, 720, 0, 74)

        def job(n, at, s, **k):
            return JobStatus(
                n,
                CropJob(base / f"{stem(at)}.mp4", base / f"{stem(at)}_crop_resize.mp4", rect, 640),
                s,
                **k,
            )

        jobs = [
            job(2, "20.00.00", JobState.RUNNING, percent=38, seconds_left=95),
            job(3, "20.30.00", JobState.WAITING),
            job(1, "19.30.00", JobState.DONE),
        ]
        at = datetime(2026, 12, 28, 21, 0, 0)
        left = Progress(Status.RECORDING, 24 * 60 + 14, at, at + timedelta(minutes=30))
        pretend(app, [Entry(1, left)], [Video(growing, None, growing, 1)], jobs)
    elif SCENE == "window":
        choose_kind(app, "window")
        choose(app, 0, 0)
        times(app, 3, 33)
    elif SCENE == "two-windows":
        choose_kind(app, "window")
        choose(app, 0, 0)
        panel.add_window.on_click(None)
        choose(app, 1, 1)
        times(app, 3, 33)
    elif SCENE == "log":
        ticks(app)
        app.video_target.value = shown("batch", f"{stem('19.30.00')}.mp4")
        app._on_process(None)
        while app.session.crop_queue.pending:
            await asyncio.sleep(0.2)
        app._drain()
        app._toggle_log()
    elif SCENE == "settings":
        dialogs, show = [], page.show_dialog
        page.show_dialog = lambda dialog: (dialogs.append(dialog), show(dialog))[1]
        app._open_settings(None)
        if os.environ.get("SHOT_SCROLL"):  # the lower end, for a screen that is too low for all
            await asyncio.sleep(1)
            await dialogs[0].content.content.controls[0].scroll_to(offset=-1, duration=0)
    elif SCENE == "about":
        app._open_about(None)
    elif SCENE == "versions":
        app._open_about(None)
        await asyncio.sleep(1)
        await app._open_versions(None)
    elif SCENE == "update":
        major, minor = VERSION.split(".")[:2]
        app.updates.put(f"{major}.{int(minor) + 1}.0")
        await asyncio.sleep(2)  # the window takes it over at its next tick
    elif SCENE in ("crop", "area", "adjust", "auto"):
        if SCENE in ("crop", "adjust"):
            ticks(app)
        app.video_target.value = shown("pyrecslot", f"{stem('21.00.00')}.mp4")
        await app._open_crop_select(None)
        await asyncio.sleep(4)
        await app.crop_select._load_at(9.0)
        if SCENE == "crop":
            app.crop_select._move_lens((40, int(PRESET.split(":")[3])))
        if SCENE == "adjust":
            app.crop_select.rect = CropRect(1000, 540, 140, 170)
            app.crop_select._show_rect()
        app.video_target.value = ""
    elif SCENE == "process":
        ticks(app)
        app.video_target.value = shown("batch")
        import gc  # the lower end of the form, where the button of the scene is

        form = [
            c
            for c in gc.get_objects()
            if isinstance(c, ft.Column) and c.scroll == ft.ScrollMode.ALWAYS
        ]
        page.update()
        await asyncio.sleep(1)
        for column in form:
            with contextlib.suppress(RuntimeError):  # belongs to a dialog that is not open
                await column.scroll_to(offset=-1, duration=0)
    elif SCENE == "several":  # stand-ins: nothing is recorded
        choose_kind(app, "window")
        choose(app, 0, 0)
        times(app, None, 42)
        app._on_start(None)
        page.update()
        await asyncio.sleep(1)
        panel.add_window.on_click(None)
        choose(app, 0, 1)
        times(app, 17, 77)
        app._on_start(None)
        page.update()
        await asyncio.sleep(1)
        panel.add_window.on_click(None)
        mode(app, app.start_mode, "time")
    elif REAL:
        names = []
        if not NVIDIA_FLOW:  # NVIDIA App records the whole screen: no window is chosen
            choose_kind(app, "window")
            panel.refresh(force=True)
            names = sorted(panel._shown or [], key=lambda w: w.title)
        if not (WIN or MAC):  # the desktop asks for the windows; here only their sound is chosen
            names = [Window(name, name, name, 0, 0, 0) for name in ("player-a", "player-b")]
        for number, window in enumerate(names[: 2 if SCENE == "several-flow" else 1]):
            if number:
                panel.add_window.on_click(None)
            control = panel._choices[number].dropdown
            control.value = str(window.handle)
            control.on_select(None)
        if SCENE in ("flow", "nvidia-flow"):
            ticks(app)
        if os.environ.get("SHOT_DRY"):
            app.dry_run.value = True
        # SHOT_START seconds from now, so that the pointer has time to press the button
        mode(app, app.start_mode, "time")
        app.start_time.value = (
            f"{datetime.now() + timedelta(seconds=int(os.environ.get('SHOT_START', 26))):%H:%M:%S}"
        )
        app.duration.value = "10s"
    leak = os.environ.get(
        "SHOT_LEAK"
    )  # tries the guard: user, name, home, pc, tooltip, log or preset
    if leak and leak != "preset":
        name = next(word for kind, word in WORDS if kind == "user name").decode()
        place = {
            "home": str(REAL_HOME),
            "pc": os.environ.get("SHOT_TEST_PC", socket.gethostname()).upper(),
            "name": os.environ.get("SHOT_TEST_NAME", "").split(" ")[-1],
        }.get(leak, name)
        if leak == "tooltip":
            app.video_target.tooltip = f"a {name.upper()} b"
        elif leak == "log":
            app._append_spans(f"[2026-12-28 21:00:00] CONFIG saves to {REAL_HOME}")
        else:
            app.video_target.value = f"x {place} y"
    page.update()


async def press(app):
    """Do what a user does in the videos: the pointer is not shown and stays at the bottom left."""
    from types import SimpleNamespace as NS

    if SCENE == "process":
        app._on_process(None)
    elif REAL:
        app._on_start(None)
    elif SCENE == "auto":
        await app.crop_select._on_detect(None)
    elif SCENE in ("area", "adjust"):
        view = app.crop_select
        w, h, x, y = map(int, PRESET.split(":"))

        def at(point):
            return NS(
                local_position=ft.Offset(point[0] * view.scale.factor, point[1] * view.scale.factor)
            )

        async def drag(begin, end, seconds):
            view._on_pan_down(at(begin))
            app.page.update()
            if WIN and SCENE == "area":  # to take hold is one thing, to move another
                await rest(0.3)
            began, part, steps = (
                time.monotonic(),
                0,
                0,
            )  # by the clock, so that a slow step makes no difference
            every = 1 / 60 if SLOW == 1 else SLOW / 30  # seconds between two steps
            while part < 1:
                part = min(1, (time.monotonic() - began) / seconds / SLOW)
                eased = part * part * (3 - 2 * part)  # slow, fast, slow
                if WIN and SCENE == "area":  # never so slow that it seems to stand still
                    eased = 0.6 * part + 0.4 * eased
                view._on_pan_update(
                    at([a + (b - a) * eased for a, b in zip(begin, end, strict=False)])
                )
                app.page.update()
                steps += 1
                await asyncio.sleep(max(0.001, began + steps * every - time.monotonic()))
            print(f"STEPS {steps / seconds:.0f} a second of the film", flush=True)
            view._on_pan_end(at(end))
            await rest(0.8)

    if (
        SCENE == "adjust"
    ):  # the right edge, the lower right corner, the inside, the arrow keys, Ctrl
        await drag((1140, 440), (1014, 440), 1.5)
        await drag((1014, 710), (1110, 635), 1.5)
        await drag((469, 361), (421, 425), 1.5)
        view._on_pan_down(at((500, 234)))
        view._on_pan_end(at((500, 234)))
        app.page.update()
        await rest(0.8)
        for _ in range(8):
            view.keys_ready = True
            view._on_arrow(NS(key="Arrow Down"))
            app.page.update()
            await rest(0.18)
        await rest(0.8)
        view.adjust_only = True
        await drag((1190, 460), (1254, 460), 1.5)
        view.adjust_only = False
        print("ADJUSTED", view.rect, flush=True)
    elif SCENE == "area":
        rough, short = ((x + 40, y + 36), (x + w - 48, y + h - 40)), 2
        if WIN:  # a longer way in less time: fewer pictures that show the same
            rough, short = ((x + 80, y + 72), (x + w - 96, y + h - 80)), 1.5
        await drag(*rough, 2.5)  # roughly around the picture, then each corner to its edge
        await drag(rough[0], (x, y), short)
        await drag(rough[1], (x + w, y + h), short)
        print("AREA", view.rect, flush=True)
        for end in range(1, len("player") + 1):
            view.name.value = "player"[:end]
            app.page.update()
            await rest(0.18)
        await rest(1.2)
        view._on_save(None)
    app.page.update()


_tick = G.PyrecslotApp.tick


async def tick(self):
    async def go():
        try:
            await asyncio.sleep(3)
            await scene(self)
            await asyncio.sleep(1)
            print(
                "READY", self.error.value or "", f"({Guard.checked} messages checked)", flush=True
            )
            if os.environ.get("SHOT_LOG"):  # every line of the log, to be read one by one
                for level, _source, line in self.log_entries:
                    print("LOG", level, line, flush=True)
            if "SHOT_PRESS" in os.environ:  # seconds until the script presses the button itself
                await asyncio.sleep(float(os.environ["SHOT_PRESS"]))
                await press(self)
                print("PRESSED", self.error.value or "", flush=True)
        except Exception:
            print("Error", traceback.format_exc(), flush=True)
        while not (WORK / "stop").exists():
            await asyncio.sleep(0.2)
        (WORK / "stop").unlink(missing_ok=True)
        await self.page.window.destroy()

    self._shot = asyncio.create_task(go())
    await _tick(self)


G.PyrecslotApp.tick = tick
G.main(CONFIG, LANG)
