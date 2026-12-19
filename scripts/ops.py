"""The on-call dashboard: one incident from crash spike to deploy, as a looping SVG."""
import os, sys
sys.argv = [sys.argv[0], sys.argv[1]]
OUT = sys.argv[1]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen.py")).read()
# reuse palette, font and helpers from gen.py without running its writers
exec(src[:src.index("# ---------------------------------------------------------------- banner")])

T = 14.0          # loop length in seconds
GREEN = "#3fb950"
AMBER = "#e0a93b"
PANEL = "#11111a"
LINE = "#2a2a38"
MONO = 'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"'
css = []
_n = [0]


def window(a, b=97.0):
    """Class that is visible from a% to b% of the loop."""
    _n[0] += 1
    k = f"k{_n[0]}"
    if a <= 0:
        css.append(f"@keyframes {k}{{0%,{b-0.01:.2f}%{{opacity:1}}{b:.2f}%,100%{{opacity:0}}}}")
    elif b >= 100:
        css.append(f"@keyframes {k}{{0%,{a-0.01:.2f}%{{opacity:0}}{a:.2f}%,100%{{opacity:1}}}}")
    else:
        css.append(f"@keyframes {k}{{0%,{a-0.01:.2f}%{{opacity:0}}{a:.2f}%,{b-0.01:.2f}%{{opacity:1}}{b:.2f}%,100%{{opacity:0}}}}")
    css.append(f".{k}{{animation:{k} {T}s infinite;animation-timing-function:steps(1)}}")
    return k


def typed(x, y, w, a, dur, bg=PANEL):
    """A cover that slides right off the text, so it looks typed."""
    _n[0] += 1
    k = f"t{_n[0]}"
    b = a + dur
    css.append(f"@keyframes {k}{{0%,{a:.2f}%{{transform:translateX(0)}}{b:.2f}%,100%{{transform:translateX({w}px)}}}}")
    css.append(f".{k}{{animation:{k} {T}s infinite;animation-timing-function:steps({max(4, int(w/8))})}}")
    return f'<rect class="{k}" x="{x}" y="{y}" width="{w}" height="18" fill="{bg}"/>'


def panel(x, y, w, h, title, dot):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="26" fill="#16161f"/>'
            f'<rect x="{x}" y="{y+26}" width="{w}" height="2" fill="{LINE}"/>'
            f'<rect x="{x+12}" y="{y+10}" width="6" height="6" fill="{dot}"/>'
            + text(title, x + 26, y + 6, 2, DIM))


def mono(x, y, s, color=CREAM, size=12, extra=""):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<text x="{x}" y="{y}" {MONO} font-size="{size}" fill="{color}" {extra} xml:space="preserve">{s}</text>'


def ops():
    W, H = 880, 430
    body = []
    pad = 12

    # ---------------- monitoring (top left)
    mx, my, mw, mh = 0, 0, 430, 200
    body.append(panel(mx, my, mw, mh, "MONITORING", GREEN))
    tx = mx + mw - 12
    for tag in ("GRAFANA", "CRASHLYTICS", "SENTRY"):
        tw = text_width(tag, 1) + 10
        tx -= tw + 6
        body.append(f'<rect x="{tx}" y="{my+7}" width="{tw}" height="13" fill="none" stroke="{LINE}" stroke-width="1"/>')
        body.append(text(tag, tx + 5, my + 10, 1, DIM))
    body.append(mono(mx + 14, my + 48, "crash-free sessions", DIM, 11))
    # graph: 48 columns
    gx, gy, gh, cw = mx + 14, my + 62, 110, 8
    base = [96, 97, 96, 97, 97, 96, 97, 96, 97, 97, 96, 97, 96, 97, 97, 96, 97, 96, 97, 97]
    spike = [88, 72, 55, 41, 38, 40, 39, 41]
    recover = [60, 82, 93, 96, 97, 96, 97, 97, 96, 97, 97, 96, 97, 96, 97, 97, 96, 97, 97, 96]
    cols = [(v, GREEN, 0) for v in base]
    cols += [(v, RED, 6 + i * 0.9) for i, v in enumerate(spike)]
    cols += [(v, GREEN, 80 + i * 0.75) for i, v in enumerate(recover)]
    for i, (v, col, a) in enumerate(cols[:50]):
        x = gx + i * cw
        top = gy + gh - int(gh * v / 100)
        g = (f'<rect x="{x}" y="{top}" width="{cw}" height="3" fill="{col}"/>'
             f'<rect x="{x}" y="{top+3}" width="{cw}" height="{gy+gh-top-3}" fill="{col}" opacity=".12"/>')
        body.append(g if a == 0 else f'<g class="{window(a)}">{g}</g>')
    body.append(f'<rect x="{gx}" y="{gy+gh}" width="{50*cw}" height="1" fill="{LINE}"/>')
    # status line
    body.append(f'<g class="{window(0, 6)}">' + text("99.9% CRASH-FREE", mx + 14, my + 180, 2, GREEN) + '</g>')
    alert = window(6.5, 80)
    body.append(f'<g class="{alert}">' + text("! CRASH SPIKE  IOS 2.4.1", mx + 14, my + 180, 2, RED) + '</g>')
    body.append(f'<g class="{window(86, 100)}">' + text("RESOLVED  99.9% CRASH-FREE", mx + 14, my + 180, 2, GREEN) + '</g>')
    _n[0] += 1
    css.append(f"@keyframes bl{{0%,49%{{opacity:1}}50%,100%{{opacity:.25}}}}.bl{{animation:bl .6s infinite}}")
    body.append(f'<g class="{window(6.5, 80)}"><rect class="bl" x="{mx+mw-26}" y="{my+174}" width="12" height="12" fill="{RED}"/></g>')

    # ---------------- logs (bottom left)
    lx, ly, lw, lh = 0, 212, 430, 218
    body.append(panel(lx, ly, lw, lh, "LOGS", AMBER))
    calm = [("INFO ", "GET /v2/cart 200 41ms"), ("INFO ", "POST /v2/orders 201 88ms"),
            ("INFO ", "push sent: order_shipped"), ("INFO ", "GET /v2/products 200 23ms"),
            ("INFO ", "sync ok: 312 items"), ("INFO ", "GET /v2/cart 200 38ms")]
    storm = [("INFO ", "GET /v2/cart 200 44ms"), ("ERROR", "CartView.swift:142 nil item"),
             ("WARN ", "sync retry 2/3 user=8812"), ("ERROR", "CartView.swift:142 nil item"),
             ("ERROR", "fatal: unexpectedly found nil"), ("ERROR", "CartView.swift:142 nil item")]
    fixed = [("INFO ", "deploy v2.4.2 rollout 10%"), ("INFO ", "GET /v2/cart 200 39ms"),
             ("INFO ", "rollout 100% no new crashes"), ("INFO ", "POST /v2/orders 201 76ms"),
             ("INFO ", "sync ok: 318 items"), ("INFO ", "GET /v2/cart 200 35ms")]
    colors = {"INFO ": DIM, "WARN ": AMBER, "ERROR": RED}

    def logs(lines, a, b, stagger):
        out = []
        for i, (lvl, msg) in enumerate(lines):
            yy = ly + 54 + i * 26
            row = mono(lx + 14, yy, "12:04:" + f"{10+i*3:02d}", "#55556a", 11)
            row += mono(lx + 82, yy, lvl, colors[lvl], 11, 'font-weight="700"')
            row += mono(lx + 130, yy, msg, CREAM if lvl == "ERROR" else "#b9b4c4", 11)
            if lvl == "ERROR":
                row = f'<rect x="{lx+8}" y="{yy-14}" width="{lw-16}" height="20" fill="{RED}" opacity=".10"/>' + row
            out.append(f'<g class="{window(a + i * stagger, b)}">{row}</g>')
        return "".join(out)

    body.append(logs(calm, 0, 6.5, 0))
    body.append(logs(storm, 6.5, 80, 1.4))
    body.append(logs(fixed, 80, 100, 1.2))

    # ---------------- claude code (right)
    cx, cy, cwid, ch = 450, 0, 430, 290
    body.append(panel(cx, cy, cwid, ch, "CLAUDE CODE", "#d97757"))
    steps = [  # (start %, prefix, text, colour, typed?)
        (14, "$ ", "claude", CREAM, True),
        (19, "> ", "crash spike in 2.4.1. find the cause.", CREAM, True),
        (28, "● ", "reading Crashlytics + Sentry events", DIM, False),
        (32, "● ", "1,204 crashes · CartView.swift:142", DIM, False),
        (37, "● ", "cause: cart item is nil after sync", AMBER, False),
        (42, "● ", "patch: guard + fallback, test added", DIM, False),
        (47, "✓ ", "48 tests passed", GREEN, False),
        (52, "> ", "ship it", CREAM, True),
        (56, "● ", "release/2.4.2 pushed · CI started", DIM, False),
    ]
    for i, (a, pre, msg, col, ty) in enumerate(steps):
        yy = cy + 52 + i * 24
        pc = "#d97757" if pre.strip() in (">", "$") else (GREEN if pre.strip() == "✓" else col)
        row = mono(cx + 14, yy, pre, pc, 12, 'font-weight="700"') + mono(cx + 32, yy, msg, col, 12)
        if ty:
            w = int(len(msg) * 7.3) + 8
            row += typed(cx + 30, yy - 13, w, a, 3 if len(msg) > 10 else 1.5)
        body.append(f'<g class="{window(a)}">{row}</g>')
    # idle cursor before the session starts, and after it ends
    body.append(f'<g class="{window(0, 14)}"><rect class="bl" x="{cx+14}" y="{cy+40}" width="8" height="15" fill="{CREAM}"/></g>')
    body.append(f'<g class="{window(60)}"><rect class="bl" x="{cx+14}" y="{cy+52+9*24-12}" width="8" height="15" fill="{CREAM}"/></g>')

    # ---------------- deploy (bottom right)
    dx, dy, dw, dh = 450, 302, 430, 128
    body.append(panel(dx, dy, dw, dh, "DEPLOY", "#5b8def"))
    stages = [("BUILD", 60, 7), ("TEST", 67, 6), ("SHIP", 73, 6)]
    bw, gap = 118, 20
    for i, (name, a, d) in enumerate(stages):
        bx = dx + 14 + i * (bw + gap)
        by = dy + 44
        body.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="34" fill="#16161f" stroke="{LINE}" stroke-width="2"/>')
        _n[0] += 1
        k = f"f{_n[0]}"
        css.append(f"@keyframes {k}{{0%,{a:.2f}%{{transform:scaleX(0)}}{a+d:.2f}%,97%{{transform:scaleX(1)}}97.01%,100%{{transform:scaleX(0)}}}}")
        css.append(f".{k}{{transform-box:fill-box;transform-origin:left center;animation:{k} {T}s infinite;animation-timing-function:steps(8)}}")
        body.append(f'<rect class="{k}" x="{bx+2}" y="{by+2}" width="{bw-4}" height="30" fill="{GREEN}" opacity=".22"/>')
        body.append(text(name, bx + 10, by + 10, 2, CREAM))
        body.append(f'<g class="{window(a + d)}">' + text("OK", bx + bw - 30, by + 10, 2, GREEN) + '</g>')
        if i < 2:
            body.append(f'<rect x="{bx+bw+4}" y="{by+16}" width="{gap-8}" height="2" fill="{LINE}"/>')
    body.append(f'<g class="{window(79.5)}">' + mono(dx + 14, dy + 108, "v2.4.2 → App Store · Google Play", CREAM, 12)
                + mono(dx + 290, dy + 108, "rollout 100%", GREEN, 12) + '</g>')
    body.append(f'<g class="{window(0, 60)}">' + mono(dx + 14, dy + 108, "idle · last deploy v2.4.1", "#55556a", 12) + '</g>')

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W+2*pad}" height="{H+2*pad}" viewBox="{-pad} {-pad} {W+2*pad} {H+2*pad}" shape-rendering="crispEdges">'
            f'<style>{"".join(css)}</style>'
            f'<rect x="-12" y="-12" width="{W+24}" height="{H+24}" fill="{BG}"/>' + "".join(body) + "</svg>")


svg = ops()
with open(os.path.join(OUT, "ops.svg"), "w") as f:
    f.write(svg)
print("ok", len(svg))
