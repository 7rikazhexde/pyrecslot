#!/bin/zsh
# check.sh FILM|PICTURE...: names, real paths and the old name, by text recognition. Of a film: every second, and every
# picture 20 to 25 s and 33 to 40 s (start and stop of the recording). Prints counts only, never a name. Look yourself, too.
export PYRECSLOT_DISCORD_WEBHOOK_URL= PYRECSLOT_DISCORD_BOT_TOKEN=  # not needed here, not passed on
S=${SHOOT:-/private/tmp/pyrecslot-shoot}; D=$S/check; rm -rf $D; mkdir -p $D; L=()
for f in $@; do case $f in *.mp4) n=${f:t:r}; ffmpeg -v error -i $f -vf fps=1 $D/$n-s%03d.png & ffmpeg -v error -ss 20 -t 5 -i $f $D/$n-b%03d.png 2>/dev/null & ffmpeg -v error -ss 33 -t 7 -i $f $D/$n-e%03d.png 2>/dev/null &;; *) L+=($f);; esac; done; wait
W=${SHOT_WORDS:-$(git -C ${0:A:h} rev-parse --path-format=absolute --git-path info/private-words 2>/dev/null)}; [ -s $W ] || { echo "No list of private words: see README.md"; exit 1; }
print -l $D/*.png(N) $L | grep . | xargs -n 60 -P 8 $S/ocr $W | awk '/^files/{f+=$2;n+=$9;p+=$12;o+=$15;next}/words looked/{next}{print}END{print "files",f,"names",n,"real paths",p,"old name",o; exit (n+p+o>0||f==0)}'
