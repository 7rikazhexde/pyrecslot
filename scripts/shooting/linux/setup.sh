#!/bin/bash
# setup.sh [COMMIT]: origin/main if left out. Makes the work folder: the packages of the desktop, pyrecslot with its
# .venv, the samples and the players. Once for each container; running it again only adds what is missing.
export PYRECSLOT_DISCORD_WEBHOOK_URL= PYRECSLOT_DISCORD_BOT_TOKEN=  # not needed here, not passed on
K=$(cd "$(dirname "$0")" && pwd); S=${SHOOT:-/tmp/pyrecslot-shoot}
set -e
[ "$(id -u)" = 0 ] || { echo "Only for a container in which you are root, not for your own PC"; exit 1; }
mkdir -p "$S"/{src,v,raw,run,out,players}
missing=$(while read -r p; do dpkg -s "$p" >/dev/null 2>&1 || echo "$p"; done <"$K/packages.txt")
if [ -n "$missing" ]; then
  apt-get update -q >"$S/apt.log"
  DEBIAN_FRONTEND=noninteractive apt-get install -y -q $missing >>"$S/apt.log" 2>&1
fi
git -C "$(git -C "$K" rev-parse --show-toplevel)" archive "${1:-origin/main}" | tar -x -C "$S/src"
(cd "$S/src" && uv sync -q --all-extras && uv pip install -q --python .venv/bin/python numpy pillow)
for n in a b; do cp -f /usr/bin/python3.12 "$S/players/player-$n"; done # pyrecslot shows the name of the program
for n in A B auto; do
  [ -s "$S/v/$n.mp4" ] || uv run -q --no-project --with matplotlib python "$K/sample.py" "$S/v/$n.mp4" "$n" &
done
wait
if [ ! -d "$S/flet/client" ]; then # the window program of Flet, in a folder of its own
  mkdir -p "$S/fetch"
  HOME=$S/fetch "$S/src/.venv/bin/python" -c "import flet_desktop as f; getattr(f, next(n for n in dir(f) if 'ensure' in n))()"
  rm -rf "$S/flet"; mv "$S/fetch/.flet" "$S/flet"; rmdir "$S/fetch"
fi
pgrep -x dbus-daemon >/dev/null || { rm -f /run/dbus/pid; mkdir -p /run/dbus; dbus-daemon --system --fork; }
echo "ready: pyrecslot $("$S/src/.venv/bin/python" -c 'import pyrecslot; print(pyrecslot.__version__)'), samples $(ls "$S/v" | tr '\n' ' ')"
