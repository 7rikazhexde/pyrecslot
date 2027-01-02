#!/bin/bash
# Read by the other scripts, not run by itself: the folders, the list of private words, and the windows on the desktop.
K=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)     # the tools
S=${SHOOT:-/tmp/pyrecslot-shoot}                    # the work folder
PY=$S/src/.venv/bin/python
SHOT_WORDS=${SHOT_WORDS:-$(git -C "$K" rev-parse --path-format=absolute --git-path info/private-words 2>/dev/null)}
[ -s "$SHOT_WORDS" ] || { echo "No list of private words: see README.md"; exit 1; }
export SHOT_WORDS PYRECSLOT_DISCORD_WEBHOOK_URL='' PYRECSLOT_DISCORD_BOT_TOKEN=''

in_desktop() { # LANG COMMAND...: run a command in a new desktop (SIZE, SC). Its services write to session.log
  local lang=$1; shift
  exec 9>"$S/desktop.lock"
  flock -n 9 || { echo "Another desktop is open: one at a time"; return 1; }
  LANG=$([ "$lang" = ja ] && echo ja_JP.UTF-8 || echo C.UTF-8) SIZE=${SIZE:-1720x920} SC=${SC:-1} \
    timeout 400 dbus-run-session -- bash "$K/desktop.sh" "$lang" "$@" 3>&1 4>&2 >"$S/session.log" 2>&1
}

# The rest works inside the desktop only.
shell() { gdbus call --session -d org.gnome.Shell -o /org/gnome/Shell -m org.gnome.Shell.Eval "$1"; }
desk() { nice -n -10 /usr/bin/python3.12 "$K/desk.py" "$@"; }
WINDOWS='global.get_window_actors().map(a=>a.meta_window)'

place() { # TITLE X Y: move a window (title as a regular expression, place in points)
  shell "let w=$WINDOWS.find(w=>w.title&&w.title.match(/$1/)); w.move_frame(true,$(($2 * SC)),$(($3 * SC))); 1" >/dev/null
}
area_of() { # TITLE: x y width height of a window in pixels
  shell "$WINDOWS.filter(w=>w.title&&w.title.match(/$1/)).map(w=>{let r=w.get_frame_rect();return [r.x,r.y,r.width,r.height].join(' ')}).join(';')" |
    grep -oE '[0-9]+ [0-9]+ [0-9]+ [0-9]+' | head -1
}
to_front() { shell "$WINDOWS.find(w=>w.title=='$1').activate(global.get_current_time()); 1" >/dev/null; }
open_windows() { shell "$WINDOWS.filter(w=>w.title=='pyrecslot').length" | grep -oE "'[0-9]+'" | tr -d "'"; }
pointer_away() { desk do "jump:2,$((${SIZE#*x} / SC - 2))"; } # bottom left

wait_dialog() { # the question of the desktop which window to share
  local i
  for i in $(seq 60); do
    shell "$WINDOWS.filter(w=>w.get_wm_class()&&w.get_wm_class().match(/portal/i)).length" | grep -q "[1-9]" && break
    sleep .2
  done
  sleep 1
}
answer_dialog() { # [ROW]: choose the window in row 1 or 2 of the dialog, and share it
  desk do "click:860,$((${1:-1} == 1 ? 422 : 478))" wait:.7 click:1143,248 wait:.3
  pointer_away
}

play() { # A|B|auto TITLE [WIDTH HEIGHT]: a sample in a window of 640x360 points
  local n=a; [ "$1" = B ] && n=b
  nice -n -10 "$S/players/player-$n" "$K/player.py" "$S/v/$1.mp4" "$2" "player-$n" "${3:-640}" "${4:-360}" &
  PLAYERS+=($!)
}

open_scene() { # SCENE LANG X Y: the scene in a made-up home folder of its own. Sets W (its folder) and G (its process)
  local videos i
  W=$S/run/$1-$2
  [ "$2" = ja ] && videos=$W/home/sample/ビデオ || videos=$W/home/sample/Videos
  rm -rf "$W"; mkdir -p "$videos"/{pyrecslot,batch}
  case $1 in
    area | adjust | crop) cp "$S/v/rec.mp4" "$videos/pyrecslot/pyrecslot 2026-12-28 21.00.00.mp4" ;;
    auto) cp "$S/v/rec-full-$2.mp4" "$videos/pyrecslot/pyrecslot 2026-12-28 21.00.00.mp4" ;;
    process) cp "$S/v/long.mp4" "$videos/batch/pyrecslot 2026-12-28 19.30.00.mp4" ;;
    log) cp "$S/v/rec.mp4" "$videos/batch/pyrecslot 2026-12-28 19.30.00.mp4" ;;
  esac
  "$PY" -W ignore "$K/../shoot.py" "$1" "$2" "$W" >"$W/out.txt" 2>&1 &
  G=$!
  for i in $(seq 200); do
    grep -qE '^(READY|STOPPED|Error)' "$W/out.txt" && break
    kill -0 $G 2>/dev/null || break
    sleep .2
    ((i % 3)) || place '^pyrecslot$' "$3" "$4"
  done
  place '^pyrecslot$' "$3" "$4"
  grep -E '^(READY|STOPPED|Error)' "$W/out.txt" | cut -c1-200
  grep -q '^READY' "$W/out.txt"
}
close_scene() {
  touch "$W/stop"
  for _ in $(seq 24); do kill -0 $G 2>/dev/null || break; sleep .25; done
  kill $G 2>/dev/null
  wait $G 2>/dev/null
}
