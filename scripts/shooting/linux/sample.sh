#!/bin/bash
# sample.sh: the recordings that the scenes use -> v/. rec.mp4: the window of the sample, recorded by pyrecslot itself;
# long.mp4: the same ten times; rec-full-ja.mp4 and rec-full-en.mp4: the whole desktop, for the automatic detection.
source "$(dirname "$0")/lib.sh"
case $1 in
  "")
    SIZE=3440x1840 SC=2 in_desktop en bash "$0" window
    for l in ja en; do SIZE=1920x1080 SC=1 in_desktop $l bash "$0" full $l; done
    for f in rec long rec-full-ja rec-full-en; do
      echo "$f: $(ffprobe -v error -show_entries stream=width,height:format=duration -of csv=p=0 "$S/v/$f.mp4" | xargs)"
    done
    ;;
  window)
    R=$S/run/sample; rm -rf "$R"; mkdir -p "$R/out"; : >"$R/empty.toml"
    play A "pyrecslot sample"; sleep 4; place "pyrecslot sample" 20 200
    "$S/src/.venv/bin/pyrecslot" --config "$R/empty.toml" run --now --duration 16s --lead 1 --window --sound-app player-a \
      --no-notify --watch-dir "$R/out" >"$R/log.txt" 2>&1 &
    P=$!; wait_dialog; answer_dialog; wait $P
    cp "$R"/out/*.mp4 "$S/v/rec.mp4"
    ffmpeg -v error -y -stream_loop 9 -i "$S/v/rec.mp4" -c copy "$S/v/long.mp4"
    kill "${PLAYERS[@]}"
    ;;
  full)
    play auto "pyrecslot sample" 1280 720; sleep 4; place "pyrecslot sample" 360 150; sleep 2
    desk mp4 "$S/v/rec-full-$2.mp4" 16
    kill "${PLAYERS[@]}"
    ;;
esac
