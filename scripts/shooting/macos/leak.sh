#!/bin/zsh
# The plain scene must stand, then each of the seven leaks must stop with exit code 3 and the right kind.
source ${0:A:h}/scene.sh
typeset -A KINDS=(user 'user name' name 'full name' home 'home folder' pc 'name of the PC' tooltip 'user name' log 'home folder' preset 'a preset other than the one of the sample')
{ before=($(pgrep -x Flet)); good=0; open_scene gui ja leak-none; grep -E '^(READY|STOPPED|Error)' $W/out.txt && grep -q '^READY' $W/out.txt && good=1; close_scene
for l in user name home pc tooltip log preset; do
  export SHOT_LEAK=$l SHOT_TEST_NAME= SHOT_TEST_PC=; [ $l = name ] && export SHOT_TEST_NAME="Xaverius Madeupname"; [ $l = pc ] && export SHOT_TEST_PC=madeup-computer
  [ -z "$SHOT_TEST_NAME" ] && unset SHOT_TEST_NAME; [ -z "$SHOT_TEST_PC" ] && unset SHOT_TEST_PC
  open_scene gui ja leak-$l; for i in {1..20}; do kill -0 $G 2>/dev/null || break; sleep .25; done
  wait $G; code=$?; echo "$l: exit $code | $(grep -hE '^(READY|STOPPED|Error)' $W/out.txt | head -1)"
  for p in $(pgrep -x Flet); do [[ " $before " == *" $p "* ]] || { kill $p; echo "  closed the window this test had opened"; }; done
  kind=${KINDS[$l]}; [[ $code == 3 ]] && grep -q "^STOPPED: $kind in" $W/out.txt && good=$((good+1))
done
[ $good = 8 ] && echo PASSED || echo 'FAILED: do not take any picture'; } 2>&1 | m
