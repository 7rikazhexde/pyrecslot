#!/bin/zsh
# encode.sh KIND LANG: films of film.sh -> out/, 30 pictures a second. Of the 60 a second of a sample, the
# even or the odd ones are taken, whichever repeat less (raw/*.count).
export PYRECSLOT_DISCORD_WEBHOOK_URL= PYRECSLOT_DISCORD_BOT_TOKEN=  # not needed here, not passed on
S=${SHOOT:-/private/tmp/pyrecslot-shoot}; R=$S/raw; O=$S/out; l=$2; mkdir -p $O
X=(-c:v libx264 -preset slow -crf 20 -x264-params aq-mode=3:deblock=1,1 -pix_fmt yuv420p -movflags +faststart -an -map_metadata -1)
bg="color=0x101418:s=1730x892:r=30:d=48"
half(){ local p=$(sed -n 's/.*30\/s from \([01]\): repeats \([0-9.]*\)%.*/\2 \1/p' $1 | sort -n | head -1 | cut -d' ' -f2); echo "select='eq(mod(n,2),$p)',setpts=N/30/TB"; }
i=$R/film-$1-$l
case $1 in
 flow) n=reserve-flow; p=12; ffmpeg -v error -y -i $i.mp4 -i $i-player1.mp4 -f lavfi -i $bg -filter_complex "[0]scale=1000:-1[a];[1]$(half $i-player1.count),scale=640:-1[b];[2][b]overlay=20:170[c];[c][a]overlay=700:21,scale=1280:660,fps=30" -t 48 $X $O/mac-$n-$l.mp4;;
 several-flow) n=several-flow; p=29.5; /usr/bin/python3 ${0:A:h}/align.py $l || exit 1   # the same picture of the sample for A and B
  ffmpeg -v error -y -i $i.mp4 -i $i-player1-same.mp4 -i $i-player2-same.mp4 -f lavfi -i $bg -filter_complex "[0]scale=1000:-1[a];[3][1]overlay=20:16[c];[c][2]overlay=20:455[e];[e][a]overlay=700:21,scale=1280:660,fps=30,trim=start=0.5,setpts=PTS-STARTPTS" -t 47.5 $X $O/mac-$n-$l.mp4; /usr/bin/python3 ${0:A:h}/apart.py $O/mac-$n-$l.mp4;;
 process) n=process-videos; p=5; ffmpeg -v error -y -i $i.mp4 -vf "scale=1000:-1,pad=1000:850:0:0:0x101418,fps=30" -t 14 $X $O/mac-$n-$l.mp4;;
 area) n=select-area; p=13; ffmpeg -v error -y -i $i.mp4 -vf "scale=1240:-1,pad=1240:852:0:0:0x101418,fps=30" -t 20 $X $O/mac-$n-$l.mp4;;
esac
ffmpeg -v error -y -ss $p -i $O/mac-$n-$l.mp4 -frames:v 1 -q:v 4 $O/mac-$n-$l.jpg
