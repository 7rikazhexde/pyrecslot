#!/bin/zsh
P=${0:A:h}/pic.sh; l=$1
$P gui $l gui-$l; $P window $l window-$l; $P several $l several-$l; SHOT_LOG=1 $P log $l log-$l; SHOT_W=1240 $P crop $l crop-$l
$P settings $l settings-top-$l; SHOT_SCROLL=1 $P settings $l settings-low-$l; $P versions $l versions-$l
