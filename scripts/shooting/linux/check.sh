#!/bin/bash
# check.sh FILM|PICTURE...: looks for names, real paths and the old name by text recognition. Of a film: every second,
# and five pictures a second at the start and the end of a recording (20 to 25 s and 33 to 40 s). Prints counts, never a name.
source "$(dirname "$0")/lib.sh"
D=$S/check; rm -rf "$D"; mkdir -p "$D"
for f in "$@"; do
  n=$(basename "${f%.*}")
  case $f in
    *.mp4)
      ffmpeg -v error -i "$f" -vf fps=1,scale=2*iw:-1 "$D/$n-s%03d.png"
      ffmpeg -v error -ss 20 -t 5 -i "$f" -vf fps=5,scale=2*iw:-1 "$D/$n-b%03d.png" 2>/dev/null
      ffmpeg -v error -ss 33 -t 7 -i "$f" -vf fps=5,scale=2*iw:-1 "$D/$n-e%03d.png" 2>/dev/null
      ;;
    *) ffmpeg -v error -i "$f" -vf "scale=2*iw:-1" "$D/$(basename "$f" | tr . -).png" ;;
  esac
done
find "$D" -name '*.png' -print0 |
  OMP_THREAD_LIMIT=1 xargs -0 -P "$(nproc)" -I{} sh -c 'tesseract "$1" "${1%.png}" -l eng+jpn --psm 11 >/dev/null 2>&1' _ {}
python3 "$K/names.py" "$D"
