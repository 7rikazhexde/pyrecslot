"""picfinish.py join TOP BOTTOM OUT | cut IN OUT: only the dialog, with round clear corners."""

import subprocess
import sys


def load(path):
    size = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0", path],
        capture_output=True,
        text=True,
    ).stdout.strip()
    w, h = map(int, size.split(","))
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgba", "-"],
        capture_output=True,
    ).stdout
    return w, h, [bytearray(raw[y * w * 4 : (y + 1) * w * 4]) for y in range(h)]


def near(a, b):
    return all(abs(a[i] - b[i]) <= 3 for i in range(3))


def dialog(w, h, rows):
    """left, top, right, bottom of the dialog, which is centred: its edge is the first row or
    column, from outside, that is plain for a long way."""
    m = w // 2
    # The empty strip above the buttons' left side and left margin hold only the plain colour.
    inside = None
    for y in range(80, h):  # the first long run of one colour across the middle is the top edge
        run = {bytes(rows[y][x * 4 : x * 4 + 3]) for x in range(m - 250, m + 250, 5)}
        if all(near(p, next(iter(run))) for p in run) and 33 <= next(iter(run))[0] <= 60:
            top, inside = y, next(iter(run))
            break

    def hit(x, y):
        return near(rows[y][x * 4 : x * 4 + 3], inside)

    y = top + 30  # above the title: plain from edge to edge
    left = right = m
    while hit(left - 1, y):
        left -= 1
    while hit(right + 1, y):
        right += 1
    # the corners are round: go to the straight part of the sides
    y = top + 80
    while hit(left - 1, y):
        left -= 1
    while hit(right + 1, y):
        right += 1
    x = left + 24
    bottom = h - 1
    while not (hit(x + 40, bottom) and hit(x + 60, bottom)):
        bottom -= 1
    return left, top, right, bottom, inside


def save(rows, out, radius=56):
    w, h = len(rows[0]) // 4, len(rows)
    plain = bytes(rows[radius][4 * 4 : 4 * 4 + 3])
    for y in range(h):
        dy = max(radius - y - 0.5, y + 0.5 - (h - radius), 0)
        for x in list(range(radius)) + list(range(w - radius, w)):
            dx = max(radius - x - 0.5, x + 0.5 - (w - radius), 0)
            far = (dx * dx + dy * dy) ** 0.5 if dx and dy else 0
            rows[y][x * 4 + 3] = round(255 * max(0, min(1, radius - far + 0.5)))
            if rows[y][x * 4 + 3] < 255:
                rows[y][x * 4 : x * 4 + 3] = (
                    plain  # nothing of the window behind stays under the clear corner
                )
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgba",
            "-s",
            f"{w}x{h}",
            "-i",
            "-",
            out,
        ],
        input=b"".join(rows),
        check=True,
    )
    print(out.split("/")[-1], w, h)


if sys.argv[1] == "cut":
    w, h, rows = load(sys.argv[2])
    left, t, r, b, _ = dialog(w, h, rows)
    print(left, t, r, b)
    save([row[left * 4 : (r + 1) * 4] for row in rows[t : b + 1]], sys.argv[3])
else:
    w, h, a = load(sys.argv[2])
    _, _, c = load(sys.argv[3])
    left, t, r, b, plain = dialog(w, h, a)
    print(left, t, r, b)
    a = [row[left * 4 : (r + 1) * 4] for row in a[t : b + 1]]
    c = [row[left * 4 : (r + 1) * 4] for row in c[t : b + 1]]
    bar = (r - left + 1) - 80  # the scrollbar and what is right of it
    for rows in (a, c):
        for y in range(120, len(rows) - 140):
            for x in range(bar, r - left + 1):
                rows[y][x * 4 : x * 4 + 3] = plain
    cut = bar * 4
    low = len(a) - 260  # a line of the first shot well above the buttons
    piece = [bytes(row[:cut]) for row in a[low - 160 : low]]
    found = [y for y in range(160, low) if [bytes(row[:cut]) for row in c[y - 160 : y]] == piece]
    if not found:  # text may be drawn a little differently: take the nearest

        def off(y):
            return sum(
                sum(abs(p - q) for p, q in zip(c[y - 160 + k][:cut:16], piece[k][::16]))
                for k in range(0, 160, 8)
            )

        best = min(range(160, low), key=off)
        print("nearest", best, off(best))
        found = [best]
    print("joined at", low, found)
    save(a[:low] + c[found[0] :], sys.argv[4])
