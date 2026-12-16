"""Builds wall-light.svg and wall-dark.svg: a name laid in bricks, bottom row first.

Change NAME (letters in FONT only) and run: python3 make_wall.py
"""
import random
from pathlib import Path

NAME = "NATHAN"
FONT = {  # 5 wide, 7 tall
    "N": ["10001", "11001", "11001", "10101", "10011", "10011", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
}
W, H = 1200, 340
U, R = 15, 14          # half-brick width, course height
COURSES = 14
TOP = 50
THEMES = {
    "light": dict(bricks=["#b5482f", "#c25336", "#a94029", "#bb4d38"], last="#e0a100",
                  text="#1f2328", muted="#59636e", line="#1f2328"),
    "dark": dict(bricks=["#c9573b", "#d66747", "#b94c33", "#cf5f45"], last="#f2b92e",
                 text="#f0f6fc", muted="#9198a1", line="#f0f6fc"),
}


def bricks():
    """Yield (column, course, length) in half-brick units, staggered per course."""
    for i, ch in enumerate(NAME):
        for row in range(COURSES):
            px = FONT[ch][row // 2]
            cells = [c for c in range(10) if px[c // 2] == "1"]
            while cells:
                start = cells.pop(0)
                end = start
                while cells and cells[0] == end + 1:
                    end = cells.pop(0)
                pos, length = start, (1 if row % 2 else 2)
                while pos <= end:
                    n = min(length, end - pos + 1)
                    yield i * 12 + pos, row, n
                    pos, length = pos + n, 2


def build(t):
    rnd = random.Random(7)
    x0 = (W - (len(NAME) * 12 - 2) * U) / 2
    ground = TOP + COURSES * R
    laid = sorted(bricks(), key=lambda b: (-b[1], b[0]))
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">',
        f'<title id="t">{NAME}, built out of bricks</title>',
        "<style>.b{animation:lay .45s cubic-bezier(.5,0,.9,.6) backwards}"
        "@keyframes lay{from{transform:translateY(-70px);opacity:0}60%{opacity:1}}"
        "@media (prefers-reduced-motion:reduce){.b{animation:none}}"
        'text{font-family:-apple-system,"Segoe UI","PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif}'
        "</style>",
    ]
    for k, (c, r, n) in enumerate(laid):
        last = k == len(laid) - 1
        fill = t["last"] if last else rnd.choice(t["bricks"])
        delay = 3.4 if last else k / len(laid) * 2.6
        out.append(f'<rect class="b" x="{x0 + c * U + 1:g}" y="{TOP + r * R + 1}" width="{n * U - 2}" '
                   f'height="{R - 2}" rx="1.5" fill="{fill}" style="animation-delay:{delay:.2f}s"/>')
    right = W - x0
    out += [
        f'<rect x="{x0:g}" y="{ground + 3}" width="{W - 2 * x0:g}" height="3" fill="{t["line"]}"/>',
        f'<text x="{x0:g}" y="{ground + 46}" font-size="28" font-weight="600" fill="{t["text"]}">臭搬砖的</text>',
        f'<text x="{right:g}" y="{ground + 46}" font-size="22" text-anchor="end" fill="{t["muted"]}">one brick at a time</text>',
        "</svg>",
    ]
    return "\n".join(out) + "\n"


for name, theme in THEMES.items():
    Path(__file__).with_name(f"wall-{name}.svg").write_text(build(theme), encoding="utf-8")
