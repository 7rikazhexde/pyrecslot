#!/bin/zsh
# Read by the other scripts, not run by itself. open_scene SCENE LANG NAME: opens a scene in a work folder of its own; the caller captures. Sets G, W.
S=${SHOOT:-/private/tmp/pyrecslot-shoot}; K=${0:A:h}; PY=$S/src/.venv/bin/python
export SHOT_WORDS=${SHOT_WORDS:-$(git -C ${0:A:h} rev-parse --path-format=absolute --git-path info/private-words 2>/dev/null)} SHOT_PRESET=1248:702:16:64
export SHOT_VERSION=${SHOT_VERSION:-$(cat $S/version 2>/dev/null)}
[ -s "$SHOT_WORDS" ] || { echo "No list of private words: see README.md"; exit 1; }
export PYRECSLOT_DISCORD_WEBHOOK_URL= PYRECSLOT_DISCORD_BOT_TOKEN=
m(){ sed -E "s#/Users/[^/ ]*#~#g; s#$(id -un)#(NAME)#g"; }
open_scene(){ # SCENE LANG NAME
  W=$S/run/$3; rm -rf $W; mkdir -p $W/home/sample/Movies/{pyrecslot,batch}
  [ -f $S/v/rec.mp4 ] && [[ $1 == (crop|area) ]] && cp $S/v/rec.mp4 "$W/home/sample/Movies/pyrecslot/pyrecslot 2026-12-28 21.00.00.mp4"
  [ -f $S/v/rec.mp4 ] && [[ $1 == log ]] && cp $S/v/rec.mp4 "$W/home/sample/Movies/batch/pyrecslot 2026-12-28 19.30.00.mp4"
  [ -f $S/v/long.mp4 ] && [[ $1 == process ]] && cp $S/v/long.mp4 "$W/home/sample/Movies/batch/pyrecslot 2026-12-28 19.30.00.mp4"
  B=($(pgrep -x Flet)); (cd $S/src; exec $PY $K/../shoot.py $1 $2 $W > $W/out.txt 2>&1) & G=$!
  for i in {1..240}; do grep -qE '^(READY|STOPPED|Error)' $W/out.txt && break; kill -0 $G 2>/dev/null || break; sleep .25; done
}
kids(){ local p; for p in $(pgrep -P $1); do echo $p; kids $p; done }
close_scene(){ touch $W/stop; for i in {1..24}; do kill -0 $G 2>/dev/null || break; sleep .25; done; local k=($(kids $G)); kill $G $k 2>/dev/null; wait $G 2>/dev/null; local p; for p in $(pgrep -x Flet); do [[ " $B " == *" $p "* ]] || kill $p; done; }
