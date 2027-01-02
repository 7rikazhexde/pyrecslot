#!/bin/bash
# leak.sh: the plain scene must stand, then each of the seven attempts to show a name must stop with exit code 3.
source "$(dirname "$0")/lib.sh"
[ -n "$1" ] || { in_desktop ja bash "$0" run; exit; }
export LOGNAME=leaktester # root has no user name to look for
good=0
open_scene window ja 240 36 && good=1
close_scene
while read -r leak kind; do
  unset SHOT_TEST_NAME SHOT_TEST_PC
  [ "$leak" = name ] && export SHOT_TEST_NAME="Xaverius Madeupname"
  [ "$leak" = pc ] && export SHOT_TEST_PC=madeup-computer
  SHOT_LEAK=$leak open_scene window ja 240 36 >/dev/null
  for _ in $(seq 20); do kill -0 "$G" 2>/dev/null || break; sleep .25; done
  kill -0 "$G" 2>/dev/null && touch "$W/stop"
  wait "$G"; code=$?; sleep .5
  echo "$leak: exit $code | $(grep -hE '^(READY|STOPPED|Error)' "$W/out.txt" | head -1) | windows left: $(open_windows)"
  [ $code = 3 ] && grep -q "^STOPPED: $kind in" "$W/out.txt" && good=$((good + 1))
done <<'LEAKS'
user user name
name full name
home home folder
pc name of the PC
tooltip user name
log home folder
preset a preset other than the one of the sample
LEAKS
if [ $good = 8 ]; then echo "PASSED"; else echo "FAILED: do not take any picture"; exit 1; fi
