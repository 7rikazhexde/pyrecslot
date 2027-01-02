#!/bin/zsh
# film.sh flow|several-flow|process|area LANG: films each window by a process of its own (frames.py) -> raw/,
# the sample at 60 pictures a second, pyrecslot at 30, all from the same start time. Counts -> raw/NAME.count
source ${0:A:h}/scene.sh
{ s=$1; l=$2; n=film-$s-$l; caffeinate -du -w $$ >/dev/null 2>&1 &
/usr/bin/python3 -c "import ctypes;C=ctypes.CDLL('/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics')
class P(ctypes.Structure): _fields_=[('x',ctypes.c_double),('y',ctypes.c_double)]
C.CGWarpMouseCursorPosition.argtypes=[P];C.CGWarpMouseCursorPosition(P(12,935))"
play(){ $S/players/$1 -v error -x 640 -y 360 -left $4 -top $5 -loop 0 -window_title "$2" $S/v/$3.mp4 >/dev/null 2>&1 & PL+=($!); }
PL=(); sec=48; export SHOT_PRESS=4 SHOT_START=26
case $s in flow) play player-a "pyrecslot sample" a90 10 60;; several-flow) play player-a "pyrecslot sample A" a90 10 60; play player-b "pyrecslot sample B" b90 10 480;; process) sec=15;; area) sec=21; export SHOT_W=1240;; esac
[ -n "$PL" ] && sleep 2.5; T=(); i=0
for p in $PL; do i=$((i+1)); h=($($PY -c "import sys
from pyrecslot.recording.sck import MacScreen
w=max((w for w in MacScreen().windows() if w.pid==int(sys.argv[1])),key=lambda w:w.width*w.height);print(w.handle,w.width,w.height)" $p)); T+=("$n-player$i 60 $h[1] $h[2]x$h[3]"); done
open_scene $s $l $n; grep -E '^(READY|STOPPED|Error)' $W/out.txt
if grep -q '^READY' $W/out.txt; then h=($($PY $K/win.py $B)) && { if [ $s = area ]; then T+=("$n 30 $h[1] $h[2]x$h[3]"); else T+=("$n 30 $h[1] $((h[2]*2))x$((h[3]*2))"); fi; t=$(/usr/bin/python3 -c 'import time;print(time.time()+1)'); R=()
  for x in $T; do a=(${=x}); N=; [[ $a[1] == *player* || $s == area ]] && N=1; NOMINAL=$N /usr/bin/python3 $K/frames.py $sec $a[2] $t $S/raw/$a[1].mp4 $a[3] $a[4] > $S/raw/$a[1].count & R+=($!); done; wait $R; cat $S/raw/$n*.count; }; fi
grep -vE '^(READY|LOG)' $W/out.txt; close_scene; [ -n "$PL" ] && kill $PL; find $W/home/sample/Movies -name '*.mp4' -exec basename {} \; ; } 2>&1 | m
