"""review.py FOLDER [OUT.html]: one page with every picture and film of FOLDER, to look at before a
commit.

The same for Windows, macOS and Linux: Python's standard library only. Japanese and English stand
side by side (names that end in -ja and -en). Pictures and films are inside the page, so the one
file is enough, also on a phone; nothing is loaded from the net and nothing is sent. The files for
the commit stay as they are. Files of a film's poster (same name, .jpg) are used as its first
picture. Default OUT: FOLDER/review.html. The page holds file names, no folders. If
FOLDER/checks.txt is there, it is shown at the top: one line for each check. Look at that file
first: it goes into the page as it is.
"""

import base64
import html
import pathlib
import re
import sys

KIND = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
    ".mp4": "video/mp4",
    ".webm": "video/webm",
}
FILM = (".mp4", ".webm")
LOOK = (
    "見るところは、ユーザー名、PC の名前、本物のフォルダ、古い名前が写っていないかと、"
    "動画が滑らかかです。"
)
HEAD = """<!DOCTYPE html>
<html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>画像と動画の確認</title>
<style>
:root { color-scheme: light dark }
body { font-family: system-ui, sans-serif; margin: 24px auto; max-width: 1500px; padding: 0 16px;
  line-height: 1.6 }
section > div { display: grid; gap: 16px;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 520px), 1fr)) }
figure { margin: 0 }
img, video { width: 100%; height: auto; border: 1px solid #8886; border-radius: 6px }
figcaption { font-size: 13px; opacity: .75 }
pre { white-space: pre-wrap; border: 1px solid #8886; border-radius: 6px; padding: 12px }
</style>
"""


def data(path):
    return f"data:{KIND[path.suffix.lower()]};base64,{base64.b64encode(path.read_bytes()).decode()}"


def show(path):
    name = html.escape(path.name)
    size = path.stat().st_size
    size = f"{size / 1e6:.1f} MB" if size >= 1e6 else f"{size / 1e3:.0f} KB"
    if path.suffix.lower() in FILM:
        poster = path.with_suffix(".jpg")
        poster = f' poster="{data(poster)}"' if poster.exists() else ""
        look = 'controls loop muted playsinline preload="metadata"'
        body = f'<video {look}{poster} src="{data(path)}"></video>'
    else:
        body = f'<img alt="{name}" src="{data(path)}">'
    return f"<figure>{body}<figcaption>{name} ({size})</figcaption></figure>"


def main():
    folder = pathlib.Path(sys.argv[1])
    out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else folder / "review.html"
    files = sorted(p for p in folder.iterdir() if p.suffix.lower() in KIND)
    films = {p.stem for p in files if p.suffix.lower() in FILM}
    rows = {}
    for p in files:
        if p.suffix.lower() == ".jpg" and p.stem in films:
            continue  # the poster of a film
        m = re.fullmatch(r"(.+)-(ja|en)", p.stem)
        rows.setdefault((p.suffix.lower() not in FILM, m[1] if m else p.stem), {})[
            m[2] if m else "one"
        ] = p
    if not rows:
        sys.exit("no pictures or films in the folder")
    parts, last = [], None
    for (still, name), row in sorted(rows.items()):
        if still != last:
            parts.append(f"<h2>{'画像' if still else '動画'}</h2>")
            last = still
        shown = "".join(show(row[k]) for k in ("ja", "en", "one") if k in row)
        parts.append(f"<section><h3>{html.escape(name)}</h3><div>{shown}</div></section>")
    checks = folder / "checks.txt"
    note = (
        "<pre>" + html.escape(checks.read_text(encoding="utf-8")) + "</pre>"
        if checks.exists()
        else "<p>調べた結果の記録（checks.txt）はありません。</p>"
    )
    n = len([1 for r in rows.values() for p in r.values() if p.suffix.lower() in FILM])
    m = sum(map(len, rows.values())) - n
    intro = f"<p>動画 {n} 本、画像 {m} 枚です。左が日本語版、右が英語版です。{LOOK}</p>"
    page = f"{HEAD}<h1>画像と動画の確認</h1>{intro}{note}{''.join(parts)}</html>\n"
    out.write_text(page, encoding="utf-8")
    print(f"{out.name}: {n} films, {m} pictures, {out.stat().st_size / 1e6:.1f} MB")


main()
