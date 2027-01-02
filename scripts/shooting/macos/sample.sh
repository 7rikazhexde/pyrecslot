#!/bin/zsh
# sample.sh: rec.mp4 (16 s, for the crop area scenes) and long.mp4 (300 s, for process) -> v/. Uses the screen.
# The sample recording, taken as pictures of the window: no sharing mark in its title bar.
source ${0:A:h}/scene.sh
{ $S/players/player-a -v error -x 640 -y 360 -left 10 -top 60 -loop 0 -window_title "pyrecslot sample" $S/v/a90.mp4 >/dev/null 2>&1 & P=$!
sleep 2.5
h=($($PY -c "import sys
from pyrecslot.recording.sck import MacScreen
w=max((w for w in MacScreen().windows() if w.pid==int(sys.argv[1])),key=lambda w:w.width*w.height);print(w.handle,w.width,w.height)" $P)); echo $h
/usr/bin/python3 $K/frames.py 16 12 $(/usr/bin/python3 -c 'import time;print(time.time()+1)') $S/v/rec-raw.mp4 $h[1] 1280x784; kill $P
ffmpeg -v error -y -i $S/v/rec-raw.mp4 -c:v libx264 -crf 14 -pix_fmt yuv420p $S/v/rec.mp4
ffmpeg -v error -y -stream_loop -1 -i $S/v/rec.mp4 -t 300 -c copy $S/v/long.mp4
ffmpeg -v error -y -ss 9 -i $S/v/rec.mp4 -frames:v 1 $S/v/rec.png; ffprobe -v error -show_entries stream=width,height:format=duration -of csv=p=0 $S/v/rec.mp4 | xargs; } 2>&1 | m
