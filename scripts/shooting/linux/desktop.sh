#!/bin/bash
# desktop.sh LANG COMMAND...: a Wayland desktop (GNOME) without a screen, for the time of one command.
# Started by in_desktop in lib.sh. SIZE: pixels, SC: scale. Has a home folder of its own and shows no notifications.
source "$(dirname "$0")/lib.sh"
L=$1; shift
D=$S/desktop
rm -rf "$D"; mkdir -p "$D"/home/{Videos,.config}; mkdir -m700 "$D/run"
ln -s "$S/flet" "$D/home/.flet"
export HOME=$D/home XDG_RUNTIME_DIR=$D/run PYRECSLOT_LANG=$L SIZE SC
export XDG_CURRENT_DESKTOP=ubuntu:GNOME XDG_SESSION_TYPE=wayland WAYLAND_DISPLAY=wayland-0 NO_AT_BRIDGE=1 LIBGL_ALWAYS_SOFTWARE=1
export SDL_VIDEODRIVER=wayland SDL_AUDIODRIVER=pulse
unset DISPLAY
dbus-update-activation-environment WAYLAND_DISPLAY XDG_RUNTIME_DIR XDG_CURRENT_DESKTOP XDG_SESSION_TYPE HOME LIBGL_ALWAYS_SOFTWARE
if [ "$L" = ja ]; then
  mkdir -p "$HOME/ビデオ"
  echo 'XDG_VIDEOS_DIR="$HOME/ビデオ"' >"$HOME/.config/user-dirs.dirs"
fi

while read -r schema key value; do gsettings set "$schema" "$key" "$value"; done <<'SETTINGS'
org.gnome.desktop.notifications show-banners false
org.gnome.shell welcome-dialog-last-shown-version 99
org.gnome.mutter center-new-windows false
org.gnome.desktop.interface color-scheme prefer-dark
org.gnome.desktop.interface gtk-theme Yaru-dark
org.gnome.desktop.interface icon-theme Yaru
org.gnome.desktop.interface cursor-theme Yaru
org.gnome.desktop.interface font-name Ubuntu Sans 11
org.gnome.desktop.wm.preferences titlebar-font Ubuntu Sans Bold 11
org.gnome.desktop.wm.preferences button-layout :minimize,maximize,close
org.gnome.desktop.background primary-color #101418
SETTINGS
gsettings set org.gnome.desktop.background picture-uri ''
gsettings set org.gnome.desktop.background picture-uri-dark ''

# These programs look for a login session in these folders while they start; there is none in a container.
SESSION=(/run/systemd/{seats,sessions,users,machines})
mkdir -p "${SESSION[@]}"
pipewire >"$D/pipewire.log" 2>&1 & sleep .5
wireplumber >"$D/wireplumber.log" 2>&1 & sleep .5
pipewire-pulse >"$D/pulse.log" 2>&1 & sleep 1
rmdir "${SESSION[@]}"
env -u WAYLAND_DISPLAY nice -n -10 gnome-shell --headless --virtual-monitor "$SIZE" --wayland --no-x11 --unsafe-mode >"$D/shell.log" 2>&1 &
sleep 5
pactl load-module module-null-sink sink_name=out media.class=Audio/Sink >/dev/null
for _ in $(seq 20); do pactl set-default-sink out 2>/dev/null && break; sleep .5; done
desk scale "$SC"; sleep 2
desk key Escape # closes the overview
pointer_away
"$@" >&3 2>&4
code=$?
kill $(jobs -p) 2>/dev/null
exit $code
