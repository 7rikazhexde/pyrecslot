#!/bin/bash
# pics.sh LANG [PICTURE...]: pictures of the desktop -> raw/, then picfinish.py cuts them -> out/. All if no picture is named.
source "$(dirname "$0")/lib.sh"
L=$1; shift
if [ "$1" != inside ]; then
  [ $# = 0 ] && set -- gui window two-windows several log crop settings versions auto adjust choose-window
  scenes=() dialog=()
  for name in "$@"; do [ "$name" = choose-window ] && dialog=("$name") || scenes+=("$name"); done
  if [ ${#scenes[@]} -gt 0 ]; then
    SIZE=3440x2600 SC=2 in_desktop "$L" bash "$0" "$L" inside "${scenes[@]}" || exit 1
  fi
  if [ ${#dialog[@]} -gt 0 ]; then # its place, and that of its buttons, belong to this size
    SIZE=3440x1840 SC=2 in_desktop "$L" bash "$0" "$L" inside "${dialog[@]}" || exit 1
  fi
  exec "$PY" "$K/picfinish.py" "$S" "$L" "$@"
fi
shift
for name in "$@"; do
  scene=$name X=240 Y=36; unset SHOT_PRESS SHOT_LOG
  export SHOT_W=1000 SHOT_H=803 SHOT_START=30
  case $name in
    crop) export SHOT_W=1240 SHOT_H=936 ;;
    auto | adjust) export SHOT_W=1240 SHOT_H=936 SHOT_PRESS=1 ;;
    settings) export SHOT_H=1200 ;;
    log) export SHOT_LOG=1 ;;
    choose-window)
      scene=flow X=690 Y=48; export SHOT_PRESS=2 SHOT_START=20
      play A "pyrecslot sample"; sleep 3; place "pyrecslot sample" 20 200
      ;;
  esac
  rm -f "$S/raw/$name-$L.png"
  if open_scene $scene "$L" $X $Y; then
    case $name in
      auto | adjust) for _ in $(seq 120); do grep -q '^PRESSED' "$W/out.txt" && break; sleep .25; done ;;
      choose-window) wait_dialog; desk do click:860,422 wait:.7; pointer_away ;;
    esac
    sleep 1.5
    desk png "$S/raw/$name-$L.png" >/dev/null
    area_of '^pyrecslot$' >"$S/raw/$name-$L.txt"
    grep '^LOG' "$W/out.txt"
  fi
  [ $name = choose-window ] && { desk do click:1143,248; kill "${PLAYERS[@]}"; }
  close_scene
  [ -s "$S/raw/$name-$L.png" ] || { echo "$name: no picture"; exit 1; }
done
