#!/bin/bash
# encode.sh KIND LANG: the film of film.sh -> out/, 30 pictures a second, with its poster. Measures it before the compression.
source "$(dirname "$0")/lib.sh"
kind=$1 L=$2 raw=$S/raw/film-$1-$2.mp4
[ -s "$raw" ] || { echo "no film: run film.sh $kind $L first"; exit 1; }

finish() { # FILTER POSTER_SECOND [OPTIONS of the input]
  local filter=$1 poster=$2; shift 2
  ffmpeg -v error -y "$@" -i "$raw" -an -vf "$filter,format=yuv420p" -r 30 -c:v libx264 -preset slow -crf 24 \
    -movflags +faststart -map_metadata -1 "$out.mp4"
  poster "$poster"
}
poster() { ffmpeg -v error -y -ss "$1" -i "$out.mp4" -frames:v 1 -q:v 4 -map_metadata -1 "$out.jpg"; }

name=$(case $kind in flow) echo reserve-flow ;; process) echo process-videos ;; area) echo select-area ;; auto) echo auto-detect ;; *) echo "$kind" ;; esac)
out=$S/out/linux-$name-$L
case $kind in
  flow)
    finish "crop=1720:886:0:33,scale=1280:660:flags=lanczos" 30 -ss 3 -to 50
    "$PY" "$K/hold.py" "$raw" 0.0 0.25 0.37 0.38
    ;;
  several-flow) "$PY" "$K/even60.py" "$raw" "$out" && poster 36 && "$PY" "$K/bar.py" "$out.mp4" ;;
  process) # until 3 seconds after the last change: how long the processing takes depends on the machine
    last=$(ffmpeg -i "$raw" -vf "crop=480:60:740:380,freezedetect=n=-50dB:d=5" -f null - 2>&1 |
      sed -n 's/.*freeze_start: \([0-9]*\).*/\1/p' | tail -1)
    [ -n "$last" ] || { echo "the processing does not end in the film"; exit 1; }
    finish "crop=1000:850:240:36" $((last / 2)) -ss 2 -to $((last + 3))
    ;;
  auto) finish "crop=1240:982:240:36" 13 -ss 2 -to 17 ;;
  area | adjust)
    finish "crop=1240:982:240:36,setpts=PTS/4,fps=30,trim=0.5:20,setpts=PTS-STARTPTS" 11
    "$PY" "$K/drag.py" "$out.mp4"
    ;;
esac
ls -l "$out.mp4" | awk '{print "done: " $5 " bytes"}'
