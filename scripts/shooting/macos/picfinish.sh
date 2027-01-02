#!/bin/zsh
# picfinish.sh LANG: pictures of pics.sh (raw/) -> out/: joins the two settings pictures, cuts the dialogs, scales.
export PYRECSLOT_DISCORD_WEBHOOK_URL= PYRECSLOT_DISCORD_BOT_TOKEN=  # not needed here, not passed on
S=${SHOOT:-/private/tmp/pyrecslot-shoot}; K=${0:A:h}; R=$S/raw; O=$S/out; l=$1; mkdir -p $O
sc(){ ffmpeg -v error -y -i $1 -vf "scale=$2:-1:flags=lanczos" -frames:v 1 -map_metadata -1 $O/mac-$3-$l.png; }
for n in gui window several log; do sc $R/$n-$l.png 1400 $n; done; sc $R/crop-$l.png 1600 crop-select
/usr/bin/python3 $K/picfinish.py join $R/settings-top-$l.png $R/settings-low-$l.png $R/settings-$l.png && sc $R/settings-$l.png 1000 settings
/usr/bin/python3 $K/picfinish.py cut $R/versions-$l.png $R/versions-cut-$l.png && sc $R/versions-cut-$l.png 896 versions
