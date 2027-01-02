#!/bin/zsh
# setup.sh [COMMIT]: origin/main if left out. Run it in a clone of pyrecslot. makes the work folder: source and .venv, samples, players, ocr. Does not use the screen.
export PYRECSLOT_DISCORD_WEBHOOK_URL= PYRECSLOT_DISCORD_BOT_TOKEN=  # not needed here, not passed on
set -e; K=${0:A:h}; S=${SHOOT:-/private/tmp/pyrecslot-shoot}; mkdir -p $S/{src,v,raw,run,out,players}
R=$(git -C $K rev-parse --show-toplevel); git -C $R archive ${1:-origin/main} | tar -x -C $S/src; (cd $S/src; uv sync -q --all-extras)
$S/src/.venv/bin/python -c 'import pyrecslot; print(pyrecslot.__version__)' > $S/version   # shown in the scenes
cp -f $(which ffplay) $S/players/player-a; cp -f $(which ffplay) $S/players/player-b   # -f: the copies are read-only
(cd $S; swiftc $K/ocr.swift -o ocr) & 
# The samples: 90 s, so that they do not start over during a film. Homebrew's ffmpeg has no drawtext: the text is a picture.
cd $S/v; uv run -q --no-project --with matplotlib python - <<'P'
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as p
from matplotlib.font_manager import FontProperties as F
import pathlib
f=p.figure(figsize=(12.8,7.2),dpi=100); font=F(fname=str(pathlib.Path(matplotlib.get_data_path())/"fonts/ttf/DejaVuSans.ttf"),size=51.84)
f.text(.5,1-348.5/720,"pyrecslot sample",color="white",ha="center",va="center",fontproperties=font); f.savefig("text.png",transparent=True)
P
gen(){ ffmpeg -v error -y -f lavfi -i "sine=frequency=$3:duration=90" -i text.png -filter_complex "gradients=s=1280x720:r=30:d=90:n=4:$2:x0=0:y0=0:x1=1280:y1=720:speed=0.012:seed=7[g];[g][1]overlay=0:0[a];color=white:s=140x6:r=30:d=90[bar];[a][bar]overlay=x='570+440*sin(2*PI*t/4)':y=470:shortest=1,format=yuv420p[v]" -map "[v]" -map 0:a -af volume=0.05 -c:v libx264 -crf 16 -c:a aac -t 90 $1; }
gen a90.mp4 "c0=0x1b1464:c1=0x1f4fa3:c2=0x2aa198:c3=0x32247a" 220 & gen b90.mp4 "c0=0x4a1942:c1=0xa3421f:c2=0xc9a227:c3=0x2b1a3d" 330 & wait
ls -l $S/v $S/players $S/ocr | awk '{print $5,$9}'
