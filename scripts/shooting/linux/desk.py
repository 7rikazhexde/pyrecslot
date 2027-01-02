"""desk.py: what a user does and sees, on a desktop without a screen.

desk.py scale N | png FILE | mp4 FILE SECONDS | key KEY | do ACTION...
"""

import os
import sys
import time

import gi

gi.require_version("Gst", "1.0")
from gi.repository import Gio, GLib, Gst  # noqa: E402

b = Gio.bus_get_sync(Gio.BusType.SESSION)
V = GLib.Variant


def c(n, p, i, m, a=None):
    return b.call_sync(n, p, i, m, a, None, 0, 8000, None)


D = "org.gnome.Mutter.DisplayConfig"
S = "org.gnome.Mutter.ScreenCast"
R = "org.gnome.Mutter.RemoteDesktop"
W, H = map(int, os.environ["SIZE"].split("x"))
SC = float(os.environ["SC"])


def state():
    return c(D, "/org/gnome/Mutter/DisplayConfig", D, "GetCurrentState").unpack()


cmd = sys.argv[1]
if cmd == "scale":
    s = state()
    m = s[1][0]
    mode = next(x for x in m[1] if x[6].get("is-current"))[0]
    if float(sys.argv[2]) != 1:
        c(
            D,
            "/org/gnome/Mutter/DisplayConfig",
            D,
            "ApplyMonitorsConfig",
            V(
                "(uua(iiduba(ssa{sv}))a{sv})",
                (s[0], 1, [(0, 0, float(sys.argv[2]), 0, True, [(m[0][0], mode, {})])], {}),
            ),
        )
elif cmd in ("png", "mp4"):
    Gst.init(None)
    name = state()[1][0][0][0]
    x = c(S, "/org/gnome/Mutter/ScreenCast", S, "CreateSession", V("(a{sv})", ({},))).unpack()[0]
    st = c(
        S, x, S + ".Session", "RecordMonitor", V("(sa{sv})", (name, {"cursor-mode": V("u", 0)}))
    ).unpack()[0]
    loop = GLib.MainLoop()
    out = sys.argv[2]

    def ready(con, snd, path, ifc, sig, par):
        node = par.unpack()[0]
        if cmd == "png":
            d = (
                f"pipewiresrc path={node} num-buffers=3 keepalive-time=200 ! videoconvert ! "
                "video/x-raw,format=RGB ! pngenc snapshot=false compression-level=1 ! "
                f"multifilesink location={out}"
            )
        else:
            d = (
                f"pipewiresrc path={node} do-timestamp=true keepalive-time=1000 ! queue ! "
                "videoconvert ! videorate ! "
                f"video/x-raw,format=I420,framerate={os.environ.get('FPS', '30')}/1 ! "
                "x264enc speed-preset=ultrafast qp-max=16 qp-min=8 key-int-max=30 ! mp4mux "
                f"! filesink location={out}"
            )
        global p
        p = Gst.parse_launch(d)
        bus = p.get_bus()
        bus.add_signal_watch()

        def msg(_, m):
            if m.type in (Gst.MessageType.EOS, Gst.MessageType.ERROR):
                if m.type == Gst.MessageType.ERROR:
                    print("CAP", m.parse_error())
                loop.quit()

        bus.connect("message", msg)
        p.set_state(Gst.State.PLAYING)
        print("CAP on", flush=True)
        if cmd == "mp4":
            GLib.timeout_add(
                int(float(sys.argv[3]) * 1000), lambda: p.send_event(Gst.Event.new_eos()) and False
            )

    b.signal_subscribe(S, S + ".Stream", "PipeWireStreamAdded", st, None, 0, ready)
    c(S, x, S + ".Session", "Start")
    GLib.timeout_add_seconds(int(float(sys.argv[3]) + 15) if cmd == "mp4" else 12, loop.quit)
    loop.run()
    p.set_state(Gst.State.NULL)
else:
    x = c(R, "/org/gnome/Mutter/RemoteDesktop", R, "CreateSession").unpack()[0]
    c(R, x, R + ".Session", "Start")

    def N(m, s, *a):
        c(R, x, R + ".Session", m, V(s, a))

    LW, LH = W / SC, H / SC
    pos = [LW - 1, LH - 1]
    KEYS = {
        "Escape": 0xFF1B,
        "Return": 0xFF0D,
        "Tab": 0xFF09,
        "BackSpace": 0xFF08,
        "Up": 0xFF52,
        "Down": 0xFF54,
        "Left": 0xFF51,
        "Right": 0xFF53,
        "Ctrl": 0xFFE3,
    }

    def key(k):
        for d in (True, False):
            N("NotifyKeyboardKeysym", "(ub)", k, d)
            time.sleep(0.03)

    def home():
        N("NotifyPointerMotionRelative", "(dd)", 9000.0, 9000.0)
        time.sleep(0.05)

    def move(X, Y, t=0.5):
        n = max(1, int(t * 30))
        x0, y0 = pos
        for i in range(1, n + 1):
            f = i / n
            f = f * f * (3 - 2 * f)
            nx, ny = x0 + (X - x0) * f, y0 + (Y - y0) * f
            N("NotifyPointerMotionRelative", "(dd)", nx - pos[0], ny - pos[1])
            pos[:] = [nx, ny]
            time.sleep(1 / 30)

    def btn(d):
        N("NotifyPointerButton", "(ib)", 272, d)
        time.sleep(0.08)

    a = sys.argv[2:] if cmd == "do" else sys.argv[1:]
    if a[0] == "key":
        key(KEYS[a[1]])
        sys.exit()
    home()
    for s in a:
        k, _, v = s.partition(":")
        if k == "move":
            X, Y = map(float, v.split(","))
            move(X, Y)
        elif k == "jump":
            X, Y = map(float, v.split(","))
            move(X, Y, 0.03)
        elif k == "click":
            X, Y = map(float, v.split(","))
            move(X, Y)
            time.sleep(0.25)
            btn(True)
            btn(False)
            time.sleep(0.3)
        elif k == "drag":
            X, Y, X2, Y2 = map(float, v.split(","))
            move(X, Y)
            time.sleep(0.5)
            btn(True)
            time.sleep(0.2)
            move(X2, Y2, 1.8 if abs(X2 - X) > 99 else 0.8)
            time.sleep(1.0)
            btn(False)
        elif k == "type":
            for ch in v:
                key(ord(ch))
                time.sleep(0.09)
        elif k == "key":
            key(KEYS[v])
        elif k in ("hold", "release"):
            N("NotifyKeyboardKeysym", "(ub)", KEYS[v], k == "hold")
            time.sleep(0.2)
        elif k == "times":
            n, q = v.split(",")
            [(key(KEYS[q]), time.sleep(0.12)) for _ in range(int(n))]
        elif k == "wait":
            time.sleep(float(v))
