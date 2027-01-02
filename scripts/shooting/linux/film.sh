#!/bin/bash
# film.sh KIND LANG: the film of the whole desktop -> raw/. KIND: flow, several-flow, process, area, auto or adjust.
source "$(dirname "$0")/lib.sh"
kind=$1 L=$2 out=$S/raw/film-$1-$2.mp4
if [ -z "$3" ]; then
  rm -f "$out"
  case $kind in
    flow | several-flow) export SIZE=1720x920 SHOT_PRESET=640:360:0:36 ;;
    process | area | auto | adjust) export SIZE=1720x1080 ;;
    *) echo "unknown kind: $kind"; exit 1 ;;
  esac
  [ "$kind" = several-flow ] && export FPS=60 # even60.py chooses 30 of them
  SC=1 in_desktop "$L" bash "$0" "$kind" "$L" inside
  [ -s "$out" ] && echo "filmed: ${out##*/}" || { echo "no film"; exit 1; }
  exit
fi

film() { # SECONDS: start the film of the desktop
  desk mp4 "$out" "$1" >"$W/film.txt" 2>&1 &
  FILM=$!
  for _ in $(seq 40); do grep -q "CAP on" "$W/film.txt" && break; sleep .1; done
}
row_of() { # A|B: the row in which the dialog shows this sample; the order varies
  desk png "$W/dialog.png" >/dev/null
  ffmpeg -v error -y -i "$W/dialog.png" -vf "crop=350:40:615:400,negate,scale=1400:-1" "$W/row.png"
  [[ $(tesseract "$W/row.png" - --psm 7 2>/dev/null) == *"$1"* ]] && echo 1 || echo 2
}

X=240 Y=36
export SHOT_W=1000 SHOT_H=803 SHOT_PRESS=4 SHOT_START=30
case $kind in
  process) seconds=44 ;;
  area | adjust) seconds=92; export SHOT_W=1240 SHOT_H=936 SHOT_PRESS=8 SHOT_SLOW=4 ;; # encode.sh makes it four times as fast
  auto) seconds=23; export SHOT_W=1240 SHOT_H=936 ;;
  flow)
    seconds=62 X=690 Y=48; export SHOT_PRESS=5
    play A "pyrecslot sample"; sleep 3; place "pyrecslot sample" 20 200
    ;;
  several-flow)
    seconds=70 X=690 Y=48; export SHOT_PRESS=5 SHOT_START=36
    # Both players start at the same moment of the same clock. Otherwise the two samples are not in step.
    START_AT=$(python3 -c "import time; print(time.monotonic_ns() + 3_000_000_000)"); export START_AT
    play A "pyrecslot sample A"; play B "pyrecslot sample B"; sleep 4
    place "pyrecslot sample A" 20 48; place "pyrecslot sample B" 20 484
    for n in B A; do to_front "pyrecslot sample $n"; sleep 2; done
    ;;
esac
if open_scene "$kind" "$L" $X $Y; then
  film $seconds
  case $kind in
    flow) wait_dialog; answer_dialog ;;
    several-flow) for n in A B; do wait_dialog; answer_dialog "$(row_of $n)"; sleep 1.5; done ;;
  esac
  wait $FILM
fi
grep -E '^(PRESSED|AREA|ADJUSTED|Error|STOPPED)' "$W/out.txt" | cut -c1-200
close_scene
[ -n "${PLAYERS[*]}" ] && kill "${PLAYERS[@]}"
