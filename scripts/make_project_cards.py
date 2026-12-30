"""Generate assets/projects/*.svg: one animated card per featured project.

Each card pairs a small animation of how the project works with a real screen
from it (assets/screens/*.jpg, embedded because GitHub blocks external images
inside SVGs). stagechain shows condensed output from its support_ticket_router.py
example; the SEC diff card has no screenshot, so it draws a labelled sketch.

Usage:
    python scripts/make_project_cards.py
"""

import base64
import struct
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
W, H = 600, 470
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
TEAL, BLUE, RED, GREEN, AMBER, DIM, INK = (
    "#7ee8e0", "#4f9dff", "#ff7b72", "#34d399", "#ffd98a", "#8fa2b8", "#e6edf3")


def text(x, y, s, fill=DIM, size=13, extra="", font=None):
    fam = f' font-family="{font}"' if font else ""
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}"{fam} {extra}>{escape(s)}</text>'


def node(x, label, color=TEAL, y=88, w=96):
    return (f'<rect x="{x}" y="{y - 16}" width="{w}" height="32" rx="8" fill="#101a2e" stroke="{color}" stroke-opacity=".7"/>'
            + text(x + w / 2, y + 4.5, label, INK, 13, 'text-anchor="middle"'))


def filing():
    css = """.pk{animation:pk 6s ease-in-out infinite}.ok{animation:ok 6s infinite}
@keyframes pk{0%{transform:translateX(0);opacity:0}6%,20%{opacity:1}30%,45%{transform:translateX(212px)}65%{transform:translateX(424px);opacity:1}72%,100%{transform:translateX(424px);opacity:0}}
@keyframes ok{0%,68%{opacity:.15}76%,100%{opacity:1}}"""
    return css, ('<path d="M70 88H530" stroke="#2b3a55" stroke-width="2"/>' + node(24, "retrieve") + node(236, "answer") + node(448, "verify", GREEN)
                 + f'<circle class="pk" cx="126" cy="88" r="5" fill="{AMBER}"/>'
                 + f'<g class="ok"><circle cx="548" cy="72" r="10" fill="{GREEN}"/><path d="M543 72l4 4 7-8" fill="none" stroke="#05070d" stroke-width="2.2"/></g>')


def stagechain():
    ys = [66, 90, 114]
    css = "".join(f".t{i}{{animation:t{i} 6s linear infinite;animation-delay:{i * 2}s}}"
                  f"@keyframes t{i}{{0%{{transform:translate(0,0);opacity:1}}13%{{transform:translate(180px,0);opacity:1}}"
                  f"28%{{transform:translate(330px,{y - 90}px);opacity:1}}33%,100%{{transform:translate(330px,{y - 90}px);opacity:0}}}}"
                  for i, y in enumerate(ys))
    lines = "".join(f'<path d="M286 90L440 {y}" stroke="#2b3a55" stroke-width="2"/>' for y in ys)
    outs = "".join(f'<rect x="440" y="{y - 10}" width="130" height="20" rx="6" fill="#101a2e" stroke="{c}" stroke-opacity=".7"/>'
                   + text(505, y + 4, n, INK, 12, 'text-anchor="middle"')
                   for y, c, n in zip(ys, (AMBER, RED, BLUE), ("billing", "technical", "general")))
    dots = "".join(f'<circle class="t{i}" cx="106" cy="90" r="5" fill="{c}" opacity="0"/>' for i, c in enumerate((AMBER, RED, BLUE)))
    return css, '<path d="M100 90H200" stroke="#2b3a55" stroke-width="2"/>' + lines + dots + node(24, "intake", y=90, w=80) + node(196, "triage", y=90, w=90) + outs


def clearline():
    css = ".v{animation:v 1.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes v{50%{transform:scaleY(.4)}}.fl{animation:fl 2.8s infinite}@keyframes fl{50%{opacity:.35}}"
    hs = [10, 18, 28, 40, 24, 14, 32, 46, 30, 20, 12, 26, 38, 22, 16, 34, 44, 28, 18, 30, 48, 42, 50, 36, 44, 26, 14, 22, 36, 28, 16, 24, 34, 20, 12, 18]
    bars = "".join(f'<rect class="v" style="animation-delay:-{i * .13:.2f}s" x="{26 + i * 11}" y="{90 - h / 2}" width="6" height="{h}" rx="3" fill="{RED if 20 <= i <= 24 else BLUE}"/>'
                   for i, h in enumerate(hs))
    return css, bars + f'<g class="fl"><rect x="444" y="76" width="130" height="28" rx="14" fill="#3a1518" stroke="{RED}"/>' + text(509, 94.5, "flagged moment", RED, 13, 'text-anchor="middle"') + "</g>"


def conductor():
    css = ".d{animation:d 7s cubic-bezier(.3,.9,.4,1) infinite backwards}@keyframes d{0%{transform:translateY(-34px);opacity:0}9%,88%{transform:none;opacity:1}96%,100%{opacity:0}}"
    out, k = [], 0
    for m, (cap, jobs) in enumerate([(100, (44, 34, 18)), (100, (52, 40)), (100, (60, 24, 12)), (100, (36, 30, 26)), (100, (70, 22))]):
        x = 24 + m * 112
        out.append(f'<rect x="{x}" y="74" width="104" height="34" rx="7" fill="#101a2e" stroke="#2b3a55"/>')
        cx = x + 2
        for j, w in enumerate(jobs):
            c = (BLUE, "#a78bfa", TEAL)[j]
            out.append(f'<rect class="d" style="animation-delay:{(j * 5 + m) * .16:.2f}s" x="{cx}" y="78" width="{w - 2}" height="26" rx="4" fill="{c}"/>')
            cx += w
            k += 1
    return css, "".join(out)


def backtest():
    ys = [104, 100, 102, 94, 97, 88, 91, 84, 89, 80, 83, 76, 79, 70, 73, 66]
    pts = "L".join(f"{24 + i * 36.8:.0f} {y}" for i, y in enumerate(ys))
    css = ".f{animation:f 8s linear infinite}.cl{animation:f 8s linear infinite}@keyframes f{0%{transform:translateX(0)}85%,100%{transform:translateX(480px)}}"
    return css, (f'<path d="M{pts}" fill="none" stroke="{GREEN}" stroke-width="2.5" stroke-linejoin="round"/>'
                 '<clipPath id="k"><rect x="24" y="56" width="554" height="60"/></clipPath><g clip-path="url(#k)"><g class="f">'
                 '<rect x="98" y="54" width="600" height="64" fill="#0c1424"/>'
                 '<rect x="98" y="54" width="600" height="64" fill="url(#h)"/>'
                 f'<path d="M98 54V118" stroke="{AMBER}" stroke-width="2"/>' + text(106, 72, "as_of(t)", AMBER, 13, font=MONO) + "</g></g>")


def boom():
    css = ".l{stroke-dasharray:1;animation:l 7s ease-out infinite}@keyframes l{0%{stroke-dashoffset:1}45%,92%{stroke-dashoffset:0;opacity:1}100%{opacity:0;stroke-dashoffset:0}}"
    lines = [("M24 108C240 106 380 100 576 60", AMBER, 0), ("M24 106C200 104 400 98 576 84", TEAL, .3), ("M24 100H150V90H250V78H380V84H470V90H576", BLUE, .6), ("M24 108C220 108 420 106 576 100", "#e58fd0", .9)]
    grid = "".join(f'<path d="M24 {y}H576" stroke="#1b2740"/>' for y in (60, 76, 92, 108))
    return css, grid + "".join(f'<path class="l" pathLength="1" style="animation-delay:{t}s" d="{d}" fill="none" stroke="{c}" stroke-width="2.5"/>' for d, c, t in lines)


def diffs():
    css = ".a{animation:a 6s infinite}.m{animation:a 6s infinite;animation-delay:.8s}@keyframes a{0%,12%{opacity:.15}24%,90%{opacity:1}100%{opacity:.15}}"
    b = node(24, "10-K, year 1", w=120) + node(456, "10-K, year 2", w=120) + '<path d="M144 88H456" stroke="#2b3a55" stroke-width="2"/>'
    b += f'<g class="m"><rect x="186" y="74" width="104" height="28" rx="14" fill="#3a1518" stroke="{RED}"/>' + text(238, 92.5, "− removed", RED, 13, 'text-anchor="middle"') + "</g>"
    b += f'<g class="a"><rect x="310" y="74" width="104" height="28" rx="14" fill="#0d2f26" stroke="{GREEN}"/>' + text(362, 92.5, "+ added", GREEN, 13, 'text-anchor="middle"') + "</g>"
    return css, b


def redflag():
    css = ".g{animation:g 7s infinite backwards}@keyframes g{0%{opacity:.12}8%,90%{opacity:1}100%{opacity:.12}}"
    out = []
    for i, bad in enumerate((0, 1, 0, 0, 1)):
        x, c = 24 + i * 112, RED if bad else GREEN
        out.append(f'<rect x="{x}" y="72" width="104" height="34" rx="8" fill="#101a2e" stroke="#2b3a55"/>' + text(x + 14, 94, f"check {i + 1}", DIM, 13)
                   + f'<g class="g" style="animation-delay:{i * .5}s"><path d="M{x + 80} 100V79l13 5-13 5" fill="{c}" stroke="{c}" stroke-width="2"/></g>')
    return css, "".join(out)


def trades():
    css = ".q{animation:q 4s linear infinite}@keyframes q{0%{transform:translateX(0);opacity:0}8%,90%{opacity:1}100%{transform:translateX(430px);opacity:0}}"
    dots = "".join(f'<rect class="q" style="animation-delay:-{i * .5}s" x="72" y="83" width="14" height="10" rx="2" fill="{(TEAL, BLUE, AMBER)[i % 3]}"/>' for i in range(8))
    return css, '<path d="M70 88H530" stroke="#2b3a55" stroke-width="2"/>' + dots + node(24, "trades") + node(170, "database") + node(316, "REST API") + node(462, "analytics", w=114)


def terminal():
    """Condensed real output of stagechain's examples/support_ticket_router.py."""
    rows = [("$ python examples/support_ticket_router.py", INK), ("Trace(run_id=8db2e73a9b82, success=True, steps=3)", TEAL),
            ("  [1] intake (stage) [OK]", GREEN), ("        in:  'The app crashes every time I try to", DIM), ("              export a report.'", DIM),
            ("  [2] triage (router) [OK] -> goto:handle_technical", GREEN), ("  [3] handle_technical (stage) [OK] -> stop", GREEN),
            ("        out: \"[technical team] Investigating", DIM), ("              reported issue: ...\"", DIM),
            ("Trace(run_id=76cbd9a1b691, success=True, steps=3)", TEAL), ("  [1] intake (stage) [OK]", GREEN),
            ("  [2] triage (router) [OK] -> goto:handle_general", GREEN)]
    css = ".o{animation:o 12s infinite backwards}@keyframes o{0%{opacity:0}2%,96%{opacity:1}100%{opacity:0}}"
    return css, '<rect x="20" y="152" width="560" height="298" fill="#070b14"/>' + "".join(
        f'<g class="o" style="animation-delay:{i * .35:.2f}s">' + text(36, 180 + i * 23, s, c, 14.5, 'xml:space="preserve"', MONO) + "</g>" for i, (s, c) in enumerate(rows))


def sketch():
    css, out = "", ['<rect x="20" y="152" width="560" height="298" fill="#070b14"/>']
    rows = [(0, 500), (0, 440), (-1, 470), (-1, 300), (1, 490), (1, 510), (1, 260), (0, 480), (0, 380), (1, 450)]
    for i, (k, w) in enumerate(rows):
        y = 166 + i * 24
        if k:
            c, cls = (GREEN, "a") if k > 0 else (RED, "m")
            out.append(f'<g class="{cls}"><rect x="28" y="{y}" width="544" height="21" rx="4" fill="{c}" fill-opacity=".13"/>'
                       + text(38, y + 15.5, "+" if k > 0 else "−", c, 16) + f'<rect x="58" y="{y + 7}" width="{w}" height="7" rx="3.5" fill="{c}" fill-opacity=".65"/></g>')
        else:
            out.append(f'<rect x="58" y="{y + 7}" width="{w}" height="7" rx="3.5" fill="#26344f"/>')
    return css, "".join(out) + text(568, 438, "illustration", DIM, 13, 'text-anchor="end"')


def screen(name):
    data = (ASSETS / "screens" / f"{name}.jpg").read_bytes()
    i = 2
    while data[i + 1] not in (0xC0, 0xC2):
        i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    h, w = struct.unpack(">HH", data[i + 5:i + 9])
    ih = 560 * h / w
    shift = max(0, ih - 298)
    css = f".sc{{animation:sc {8 + shift / 25:.0f}s ease-in-out infinite alternate}}@keyframes sc{{0%,15%{{transform:none}}85%,100%{{transform:translateY(-{shift:.0f}px)}}}}"
    return css, f'<image class="sc" x="20" y="152" width="560" height="{ih:.1f}" href="data:image/jpeg;base64,{base64.b64encode(data).decode()}"/>'


CARDS = [("regulatory-filing-agent", "Regulatory Filing Intelligence Agent", filing, None),
         ("stagechain", "stagechain", stagechain, terminal),
         ("clearline", "Clearline", clearline, None),
         ("conductor", "Conductor", conductor, None),
         ("backtesting-engine", "Event-Driven Backtesting Engine", backtest, None),
         ("ai-boom-lens", "AI Boom Lens", boom, None),
         ("sec-risk-diff", "SEC Filing Risk-Factor Diff Tracker", diffs, sketch),
         ("red-flag-screener", "Public Company Red-Flag Screener", redflag, None),
         ("tradedata-pipeline", "TradedataPipeline", trades, None)]


def card(slug, title, motif, body):
    c1, m = motif()
    c2, b = body() if body else screen(slug)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(title)}" font-family="{SANS}">
<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#05070d"/><stop offset="1" stop-color="#0d1224"/></linearGradient>
<pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V8" stroke="#22304c" stroke-width="2"/></pattern>
<clipPath id="win"><path d="M20 152H580V440a10 10 0 0 1-10 10H30a10 10 0 0 1-10-10z"/></clipPath></defs>
<style>{c1}{c2}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="url(#bg)" stroke="#24303c"/>
{text(24, 38, title, INK, 21, 'font-weight="700"')}
{m}
<path d="M20 152V138a10 10 0 0 1 10-10H570a10 10 0 0 1 10 10V152z" fill="#1a2438"/>
<circle cx="35" cy="140" r="4" fill="{RED}"/><circle cx="49" cy="140" r="4" fill="{AMBER}"/><circle cx="63" cy="140" r="4" fill="{GREEN}"/>
<g clip-path="url(#win)">{b}</g>
<path d="M20 138a10 10 0 0 1 10-10H570a10 10 0 0 1 10 10V440a10 10 0 0 1-10 10H30a10 10 0 0 1-10-10z" fill="none" stroke="#24303c"/>
</svg>'''


if __name__ == "__main__":
    (ASSETS / "projects").mkdir(parents=True, exist_ok=True)
    for slug, *rest in CARDS:
        (ASSETS / "projects" / f"{slug}.svg").write_text(card(slug, *rest))
        print(slug)
