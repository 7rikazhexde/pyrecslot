#!/bin/zsh
# pic.sh SCENE LANG NAME: one picture of the pyrecslot window alone -> raw/NAME.png
source ${0:A:h}/scene.sh
{ mkdir -p $S/raw; caffeinate -du -w $$ >/dev/null 2>&1 &
open_scene $1 $2 pic-$3; grep -E '^(READY|STOPPED|Error|LOG)' $W/out.txt
if grep -q '^READY' $W/out.txt; then sleep 1.2; r=($($PY $K/win.py $B)) || exit 1; screencapture -x -o -l $r[1] $S/raw/$3.png; echo "$3 window $r[2]x$r[3]"; fi
close_scene; left=$(kill -0 $G 2>/dev/null && echo open || echo closed); echo "$3 $left"; } 2>&1 | m
