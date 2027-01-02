"""Play a video again and again in a GTK window with the title bar of GNOME, the picture W x H.

/usr/bin/python3 player.py FILE TITLE PROGRAM W H
"""

import os
import sys

import gi

for n, v in (("Gdk", "3.0"), ("Gtk", "3.0"), ("Gst", "1.0")):
    gi.require_version(n, v)
from gi.repository import Gdk, GLib, Gst, Gtk  # noqa: E402

file, title, program, w, h = *sys.argv[1:4], *map(int, sys.argv[4:6])
GLib.set_prgname(program)
GLib.set_application_name(program)
Gst.init(None)
Gtk.init()
Gtk.Settings.get_default().props.gtk_application_prefer_dark_theme = True
css = Gtk.CssProvider()
css.load_from_data(
    b"headerbar { min-height: 36px; padding: 0 6px; } headerbar button "
    b"{ min-height: 24px; min-width: 24px; padding: 0; margin: 0; }"
)
Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(), css, 800)
window = Gtk.Window(title=title, resizable=True)
bar = Gtk.HeaderBar(
    title=title, show_close_button=True, decoration_layout=":minimize,maximize,close"
)
bar.get_style_context().add_class("default-decoration")
window.set_titlebar(bar)
play = Gst.ElementFactory.make("playbin")
sink = Gst.ElementFactory.make("gtksink")
sink.props.max_lateness = -1
sink.props.qos = False  # show late frames too, a busy machine must not skip any
play.props.uri = Gst.filename_to_uri(file)
play.props.video_sink = sink
play.connect("about-to-finish", lambda p: setattr(p.props, "uri", Gst.filename_to_uri(file)))
sink.props.widget.set_size_request(w, h)
window.add(sink.props.widget)
window.show_all()
window.connect("destroy", Gtk.main_quit)
play.set_state(Gst.State.PAUSED)
play.get_state(5 * Gst.SECOND)
if at := int(
    os.environ.get("START_AT", 0)
):  # both players start at the same moment of the same clock (CLOCK_MONOTONIC, ns)
    play.use_clock(Gst.SystemClock.obtain())
    play.set_start_time(Gst.CLOCK_TIME_NONE)
    play.set_base_time(at)
play.set_state(Gst.State.PLAYING)
Gtk.main()
