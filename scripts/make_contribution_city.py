"""Generate assets/contribution-city.svg: a year of contributions as a night skyline.

One building per day; its height is that day's GitHub contribution level (0-4).
Levels are read from the snake SVG that .github/workflows/snake.yml already
publishes to the `output` branch, so no token is needed.

Usage:
    python scripts/make_contribution_city.py [path/to/snake.svg]
"""

import random
import re
import sys
import urllib.request
from datetime import date, timedelta
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets" / "contribution-city.svg"
SNAKE = ("https://raw.githubusercontent.com/divyaanshkumar24/divyaanshkumar24/"
         "output/github-contribution-grid-snake.svg")
W, H = 1200, 385
WEEK, DAY = (19.6, 2.6), (-10.5, 8.6)   # projection of one week / one weekday
ORIGIN = (104, 150)
HEIGHTS = [2.5, 24, 50, 82, 118]
# (roof, left/front face, right face)
FACES = [("#1b2a41", "#121d30", "#0e1726"), ("#2f7f86", "#1c5560", "#133f4a"),
         ("#3fc6c0", "#23858a", "#17626b"), ("#7ee8e0", "#36a9a8", "#227d83"),
         ("#c9fff8", "#58d3cc", "#349b9b")]


def read_levels(svg):
    fills = dict(re.findall(r"\.c\.(c[0-9a-z]+)\{fill:var\(--c(\d)\)", svg))
    grid = {}
    for cls, x, y in re.findall(r'<rect class="c ?([^"]*)" x="(\d+)" y="(\d+)"', svg):
        grid[(int(x) - 2) // 16, (int(y) - 2) // 16] = int(fills[cls]) if cls else 0
    return grid


def pt(w, d, z=0.0):
    return ORIGIN[0] + w * WEEK[0] + d * DAY[0], ORIGIN[1] + w * WEEK[1] + d * DAY[1] - z


def poly(points, fill):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in points)}z" fill="{fill}"/>'


def building(w, d, level, rng):
    g = 0.1
    a, b, c, e = (w + g, d + g), (w + 1 - g, d + g), (w + 1 - g, d + 1 - g), (w + g, d + 1 - g)
    z = HEIGHTS[level]
    roof, front, side = FACES[level]
    out = [poly([pt(*e), pt(*c), pt(*c, z), pt(*e, z)], front),
           poly([pt(*c), pt(*b), pt(*b, z), pt(*c, z)], side),
           poly([pt(*a, z), pt(*b, z), pt(*c, z), pt(*e, z)], roof)]
    if level:
        for floor in range(int((z - 8) // 9)):
            for col in range(3):
                if rng.random() < 0.6:
                    x, y = pt(w + g + 0.14 + col * 0.24, d + 1 - g, 7 + floor * 9)
                    tw = f' class="w" style="animation-delay:-{rng.random() * 7:.1f}s"' if rng.random() < 0.22 else ""
                    out.append(f'<rect{tw} x="{x:.1f}" y="{y - 3.6:.1f}" width="2.5" height="3.6" fill="#ffd98a"/>')
        if level == 4:
            x, y = pt(w + 0.5, d + 0.5, z)
            out.append(f'<path d="M{x:.1f} {y:.1f}v-13" stroke="#8fa2b8"/>'
                       f'<circle class="b" cx="{x:.1f}" cy="{y - 14:.1f}" r="1.8" fill="#ff6b6b"/>')
    body = "".join(out)
    if not level:
        return body
    return f'<g class="r" style="animation-delay:{w * 0.028:.2f}s">{body}</g>'


def build(grid):
    rng = random.Random(7)
    weeks = max(w for w, _ in grid) + 1
    last = max(d for w, d in grid if w == weeks - 1)
    today = date.today()
    # The newest cell is the day the grid was generated: the latest matching weekday.
    end = today - timedelta(days=((today.weekday() + 1) % 7 - last) % 7)
    start = end - timedelta(days=(weeks - 1) * 7 + last)
    active = sum(v > 0 for v in grid.values())
    font = "font-family=\"-apple-system,'Segoe UI',Helvetica,Arial,sans-serif\""
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="Contribution city: my last year on GitHub, one building per day">',
         '''<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#05070d"/><stop offset="1" stop-color="#14203c"/></linearGradient>
<radialGradient id="moon"><stop stop-color="#7ee8e0" stop-opacity=".35"/><stop offset="1" stop-color="#7ee8e0" stop-opacity="0"/></radialGradient>
<clipPath id="c"><rect width="1200" height="385" rx="20"/></clipPath></defs>
<style>
.r{animation:rise .9s cubic-bezier(.2,.8,.2,1) backwards}
.w{animation:win 7s steps(1) infinite}
.b{animation:beacon 2s ease-in-out infinite}
.s{animation:win 5s ease-in-out infinite}
.p{animation:fly 26s linear infinite}
@keyframes rise{from{transform:translateY(60px);opacity:0}}
@keyframes win{0%,100%{opacity:1}45%,70%{opacity:.15}}
@keyframes beacon{50%{opacity:.15}}
@keyframes fly{from{transform:translate(-60px,118px)}to{transform:translate(1260px,40px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style><g clip-path="url(#c)"><rect width="1200" height="385" fill="url(#sky)"/>''']
    for _ in range(80):
        cls = ' class="s"' if rng.random() < .4 else ""
        p.append(f'<circle{cls} style="animation-delay:-{rng.random() * 5:.1f}s" cx="{rng.uniform(0, W):.0f}" '
                 f'cy="{rng.uniform(8, 190):.0f}" r="{rng.uniform(.5, 1.4):.1f}" fill="#e6edf3" opacity=".7"/>')
    p.append('<circle cx="1080" cy="70" r="90" fill="url(#moon)"/><path d="M1086 46a24 24 0 1 0 18 34a20 20 0 0 1-18-34z" fill="#e6f7f5"/>')
    p.append('<g class="p"><path d="M-46 0H-6" stroke="#8fa2b8" stroke-opacity=".35"/>'
             '<circle r="1.8" fill="#fff"/><circle class="b" cx="-5" r="1.6" fill="#ff6b6b"/></g>')
    p.append(poly([pt(-.5, -.5), pt(weeks + .5, -.5), pt(weeks + .5, 7.5), pt(-.5, 7.5)], "#0b1322"))
    for w, d in sorted(grid, key=lambda k: (k[1], k[0])):
        p.append(building(w, d, grid[w, d], rng))
    month = None
    for w in range(weeks):
        day = start + timedelta(days=7 * w)
        if day.month != month and w < weeks - 1:
            if month is not None or day.day <= 14:
                x, y = pt(w, 7.5)
                p.append(f'<text x="{x:.0f}" y="{y + 17:.0f}" fill="#8fa2b8" font-size="13" {font}>{day:%b}</text>')
            month = day.month
    p.append(f'<text x="36" y="46" fill="#e6edf3" font-size="22" font-weight="700" {font}>Contribution city</text>'
             f'<text x="36" y="70" fill="#8fa2b8" font-size="15" {font}>My last year on GitHub. One building per day, taller means busier.'
             '</text></g></svg>')
    print(f"{start} to {end}: {active} active days")
    return "\n".join(p)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        source = Path(sys.argv[1]).read_text()
    else:
        source = urllib.request.urlopen(SNAKE, timeout=30).read().decode()
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(build(read_levels(source)))
