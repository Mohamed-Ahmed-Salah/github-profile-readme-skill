"""Generates the pixel-art animated SVGs for the GitHub profile README."""
import math, os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

BG = "#0d0d14"
GRID = "#16161f"
CREAM = "#f4ecd8"
DIM = "#8a8597"
RED = "#e5484d"
PINK = "#f4a6b8"

FONT = {
"A":".###.#...##...#######...##...##...#","B":"####.#...##...#####.#...##...#####.",
"C":".###.#...##....#....#....#...#.###.","D":"####.#...##...##...##...##...#####.",
"E":"######....#....####.#....#....#####","F":"######....#....####.#....#....#....",
"G":".###.#...##....#.####...##...#.####","H":"#...##...##...#######...##...##...#",
"I":".###...#....#....#....#....#...###.","J":"..###...#....#....#....#.#..#..##..",
"K":"#...##..#.#.#..##...#.#..#..#.#...#","L":"#....#....#....#....#....#....#####",
"M":"#...###.###.#.##.#.##...##...##...#","N":"#...##...###..##.#.##..###...##...#",
"O":".###.#...##...##...##...##...#.###.","P":"####.#...##...#####.#....#....#....",
"Q":".###.#...##...##...##.#.##..#..##.#","R":"####.#...##...#####.#.#..#..#.#...#",
"S":".#####....#.....###.....#....#####.","T":"#####..#....#....#....#....#....#..",
"U":"#...##...##...##...##...##...#.###.","V":"#...##...##...##...##...#.#.#...#..",
"W":"#...##...##...##.#.##.#.##.#.#.#.#.","X":"#...##...#.#.#...#...#.#.#...##...#",
"Y":"#...##...#.#.#...#....#....#....#..","Z":"#####....#...#...#...#...#....#####",
" ":"."*35, "/":"....#...#....#...#....#...#...#....",
"·":"."*15+"..#.."+"."*15, ".":"."*30+"..#..", "-":"."*15+".###."+"."*15,
"_":"."*30+"#####",
"0":".###.#...##..###.#.###..##...#.###.","1":"..#...##....#....#....#....#...###.",
"2":".###.#...#....#...#...#...#...#####","3":"####.....#....#.###.....#....#####.",
"4":"...#...##..#.#.#..#.#####...#....#.","5":"######....####.....#....##...#.###.",
"6":".###.#....#....####.#...##...#.###.","7":"#####....#...#...#...#....#....#...",
"8":".###.#...##...#.###.#...##...#.###.","9":".###.#...##...#.####....#....#.###.",
"+":"......#....#..#####..#....#........",
"%":"##...##..#...#...#...#...#..##...##","!":"..#....#....#....#....#.........#..",
":":"......#....#.........#....#........","↑":"..#...###.#.#.#..#....#....#....#..","&":".##..#..#..##...##.##..#.#..#..##.#", ">":".#.....#.....#.....#...#...#...#...",
}


def text(s, x, y, px, color, extra=""):
    """Pixel text. Each glyph is 5x7 cells, advance 6 cells."""
    out = []
    for i, ch in enumerate(s):
        g = FONT[ch]
        assert len(g) == 35, ch
        for k, c in enumerate(g):
            if c == "#":
                cx, cy = k % 5, k // 5
                out.append(f'<rect x="{x + (i*6+cx)*px}" y="{y + cy*px}" width="{px}" height="{px}"/>')
    return f'<g fill="{color}" {extra}>' + "".join(out) + "</g>"


def text_width(s, px):
    return (len(s) * 6 - 1) * px


def sprite(rows, pal, ox, oy, px, extra=""):
    out = []
    for r, line in enumerate(rows):
        for c, ch in enumerate(line):
            if ch in pal:
                out.append(f'<rect x="{ox + c*px}" y="{oy + r*px}" width="{px}" height="{px}" fill="{pal[ch]}"/>')
    return f"<g {extra}>" + "".join(out) + "</g>"


def cells(pts, color, ox, oy, px, extra=""):
    out = "".join(f'<rect x="{ox + x*px}" y="{oy + y*px}" width="{px}" height="{px}"/>' for x, y in pts)
    return f'<g fill="{color}" {extra}>{out}</g>'


# ---------------------------------------------------------------- banner
SAMURAI = [
    ".......KK.......",
    "......KHHK......",
    ".....KKHHKK.....",
    "....KHHHHHHK....",
    "...KHHHHHHHHK...",
    "...KWWWWWWWWK...",
    "...KSESSSSHHK.ww",
    "...KSSSSSSHHKw..",
    "....KSSSSSHK....",
    ".....KKSSKK.....",
    "...KKRRWWRRKK...",
    "..KRRRRWWRRRRK..",
    "..KRrRRRWRRrRK..",
    "..KRrRRRRRRrRK..",
    "..KKWWWWWWWWKK..",
    "..KGGGGGGGGGGK..",
    ".KGGgGGGGGGgGGK.",
    ".KGGgGGGGGGgGGK.",
    "KGGGgGGKKGGgGGGK",
    "KGGGGGK..KGGGGGK",
    ".KKKKK....KKKKK.",
    ".KSSK......KSSK.",
    "KKKKK......KKKKK",
]
SPAL = {"K": "#0a0a0f", "H": "#2b2340", "W": CREAM, "w": RED, "S": "#e8b48a", "E": "#0a0a0f",
        "R": "#c8323c", "r": "#7d1a26", "G": "#3b3f58", "g": "#262a3d"}
BLADE, HILT, GUARD, SKIN, SLEEVE = "#dfe6ef", "#e0a93b", "#0a0a0f", "#e8b48a", "#c8323c"


def line_pts(x0, y0, x1, y1):
    n = max(abs(x1 - x0), abs(y1 - y0))
    return [(round(x0 + (x1 - x0) * t / n), round(y0 + (y1 - y0) * t / n)) for t in range(n + 1)]


def sword_frame(hands, hilt, guard, blade_from, blade_to, sleeve):
    return [(sleeve, SLEEVE), (hands, SKIN), (hilt, HILT), (guard, GUARD),
            (line_pts(*blade_from, *blade_to), BLADE)]


FRAMES = {
    "f-idle": sword_frame([(2, 11), (3, 11)], [(1, 10), (2, 12)], [(0, 9)],
                          (-1, 8), (-8, 1), [(4, 11), (4, 12)]),
    "f-slash": sword_frame([(-1, 12), (0, 12)], [(-2, 12), (-3, 12)], [(-4, 11), (-4, 12), (-4, 13)],
                           (-5, 12), (-17, 12), [(1, 11), (1, 12), (2, 12)]),
    "f-follow": sword_frame([(0, 14), (1, 14)], [(-1, 15)], [(-2, 16), (-3, 15)],
                            (-3, 17), (-9, 22), [(2, 13), (2, 14)]),
}


def sword_pose(a):
    """Arm and katana for a blade angle in degrees (0 = right, 90 = up, 180 = left)."""
    t = math.radians(a)
    dx, dy = math.cos(t), -math.sin(t)
    sh = (4.0, 11.5)
    hx, hy = sh[0] + 2.6 * dx, sh[1] + 2.6 * dy
    pt = lambda k: (round(hx + k * dx), round(hy + k * dy))
    sleeve = sorted({(round(sh[0] + k * dx), round(sh[1] + k * dy)) for k in (0.3, 1.1, 1.8)})
    hands = sorted({pt(0), pt(-0.6)})
    hilt = sorted({pt(-1.6)})
    guard = sorted({pt(1.2)})
    blade = sorted({pt(k / 2) for k in range(4, 26)})
    return [(sleeve, SLEEVE), (hands, SKIN), (hilt, HILT), (guard, GUARD), (blade, BLADE)]


def sword_swing(sx, sy, P, cycle=3.6):
    """Every pose is its own group, shown for its own slice of the loop.
    From guard straight into the cut (11 fast frames), then a calm return."""
    keys = [(0, 135)]                                    # guard
    swing = [135 + (238 - 135) * (i / 11) ** 0.85 for i in range(1, 12)]
    keys += [(66.5 + i * 0.32, a) for i, a in enumerate(swing)]           # the cut
    keys += [(90 + i * 2, a) for i, a in enumerate((215, 185, 160, 140))]  # return
    keys.append((100, None))
    out, css = [], []
    for i, (start, a) in enumerate(keys[:-1]):
        end = keys[i + 1][0]
        name = f"sw{i}"
        if start == 0:
            css.append(f"@keyframes {name}{{0%,{end-0.01:.2f}%{{opacity:1}}{end:.2f}%,100%{{opacity:0}}}}")
        else:
            css.append(f"@keyframes {name}{{0%,{start-0.01:.2f}%{{opacity:0}}{start:.2f}%,{end-0.01:.2f}%{{opacity:1}}{end:.2f}%,100%{{opacity:0}}}}")
        body = ""
        if 66 < start < 71:  # inside the cut: ghost the last two blade positions
            for back, op in ((2, ".18"), (1, ".4")):
                pa = keys[max(i - back, 0)][1]
                body += cells(sword_pose(pa)[-1][0], "#cfe6ff", sx, sy, P, f'opacity="{op}"')
        body += "".join(cells(pts, col, sx, sy, P) for pts, col in sword_pose(a))
        out.append(f'<g style="animation:{name} {cycle}s infinite;animation-timing-function:steps(1)">{body}</g>')
    return "<style>" + "".join(css) + "</style>" + "".join(out)


def crescent(cx, cy, R, thick, a0, a1, ys, ox, oy, px, extra=""):
    """A tapered crescent: thick in the middle, a sharp point at each end.
    Outer edge is a bright core, the body is pale steel, the inside is a faint haze."""
    core, body, haze = [], [], []
    for x in range(-R - 2, R + 3):
        for y in range(int(-(R + 2) * ys) - 1, int((R + 2) * ys) + 2):
            yy = y / ys
            r = math.hypot(x, yy)
            a = math.degrees(math.atan2(-yy, x)) % 360
            if not (a0 <= a <= a1):
                continue
            t = thick * math.sin(math.pi * (a - a0) / (a1 - a0)) ** 0.8
            if R - 1 < r <= R:
                core.append((cx + x, cy + y))
            elif R - t < r <= R - 1:
                body.append((cx + x, cy + y))
            elif R - t - 1.6 < r <= R - t and t > 1.2:
                haze.append((cx + x, cy + y))
    inner = (cells(haze, "#6f8db0", ox, oy, px, 'opacity=".45"') + cells(body, "#cfe6ff", ox, oy, px)
             + cells(core, "#ffffff", ox, oy, px))
    return f"<g {extra}>{inner}</g>"


def banner():
    W, H, P = 1280, 320, 6
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" shape-rendering="crispEdges">',
             "<style>"
             "@keyframes idle{0%,69.9%{opacity:1}70%,93.9%{opacity:0}94%,100%{opacity:1}}"
             "@keyframes slash{0%,69.9%{opacity:0}70%,77.9%{opacity:1}78%,100%{opacity:0}}"
             "@keyframes follow{0%,77.9%{opacity:0}78%,93.9%{opacity:1}94%,100%{opacity:0}}"
             "@keyframes arc{0%,69.9%{opacity:0}70%{opacity:1}73%{opacity:.7}77%,100%{opacity:0}}"
             "@keyframes wave{0%,69.9%{opacity:0;transform:translateX(0) scale(.7)}70%{opacity:1;transform:translateX(0) scale(.7)}"
             "80%{opacity:.9;transform:translateX(-380px) scale(1.25)}86%{opacity:0;transform:translateX(-560px) scale(1.5)}100%{opacity:0;transform:translateX(-560px) scale(1.5)}}"
             ".wave{transform-box:fill-box;transform-origin:center;animation:wave 3.6s infinite;animation-timing-function:steps(5)}"
             "@keyframes wind{0%,69.9%{opacity:0;transform:translateX(0)}70%{opacity:.9;transform:translateX(0)}82%{opacity:0;transform:translateX(-640px)}100%{opacity:0;transform:translateX(-640px)}}"
             ".wind{animation:wind 3.6s infinite;animation-timing-function:steps(8)}"
             "@keyframes shake{0%,69.9%{transform:translate(0,0)}70%{transform:translate(5px,0)}71%{transform:translate(-5px,3px)}72%{transform:translate(4px,-3px)}73%{transform:translate(-3px,1px)}74%,100%{transform:translate(0,0)}}"
             ".shake{animation:shake 3.6s infinite;animation-timing-function:steps(1)}"
             "@keyframes flash{0%,69.9%{opacity:0}70%{opacity:.06}72%,100%{opacity:0}}"
             "@keyframes lunge{0%,69.9%{transform:translateX(0)}70%,92%{transform:translateX(-18px)}94%,100%{transform:translateX(0)}}"
             ".lunge{animation:lunge 3.6s infinite;animation-timing-function:steps(1)}"
             "@keyframes dust{0%,69.9%{opacity:0;transform:translate(0,0)}70%{opacity:1;transform:translate(0,0)}80%{opacity:0;transform:translate(36px,-24px)}100%{opacity:0}}"
             ".dust{animation:dust 3.6s infinite;animation-timing-function:steps(4)}"
             "@keyframes gust{0%,69.9%{transform:translateX(0)}80%{transform:translateX(-70px)}100%{transform:translateX(0)}}"
             ".gust{animation:gust 3.6s infinite;animation-timing-function:steps(10)}"
             "@keyframes blink{0%,49.9%{opacity:1}50%,100%{opacity:0}}"
             "@keyframes eye{0%,95.9%{opacity:0}96%,100%{opacity:1}}"
             ".f-idle{animation:idle 3.6s infinite}.f-slash{animation:slash 3.6s infinite}"
             ".f-follow{animation:follow 3.6s infinite}.arc{animation:arc 3.6s infinite}"
             ".flash{animation:flash 3.6s infinite}.cur{animation:blink 1s infinite}.eye{animation:eye 4.1s infinite}"
             "@keyframes fall{from{transform:translate(0,0)}to{transform:translate(-260px,360px)}}"
             ".p{animation:fall linear infinite;animation-timing-function:steps(60)}"
             "</style>",
             f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    # grid
    g = "".join(f'<rect x="{x}" y="0" width="1" height="{H}"/>' for x in range(0, W, 48))
    g += "".join(f'<rect x="0" y="{y}" width="{W}" height="1"/>' for y in range(0, H, 48))
    parts.append(f'<g fill="{GRID}">{g}</g>')
    parts.append('<g>')

    # moon
    cx, cy, r = 1150, 92, 9
    moon = [(x, y) for x in range(-r, r + 1) for y in range(-r, r + 1) if x * x + y * y <= r * r + 2]
    parts.append(cells(moon, "#efe6cf", cx - 3, cy - 3, P))
    parts.append(cells([(-3, -2), (-2, -2), (-3, -1), (3, 2), (4, 2), (4, 3), (1, -5), (-1, 5), (0, 5)], "#d9cfb6", cx - 3, cy - 3, P))

    # petals
    import random
    random.seed(7)
    parts.append('<g>')
    for i in range(16):
        x = random.randint(820, 1300)
        y = random.randint(-40, 20)
        d = random.uniform(6, 11)
        delay = -random.uniform(0, 11)
        s = random.choice([4, 6])
        col = random.choice([PINK, "#e98aa0", "#ffd1dc"])
        parts.append(f'<rect class="p" x="{x}" y="{y}" width="{s}" height="{s}" fill="{col}" style="animation-duration:{d:.1f}s;animation-delay:{delay:.1f}s"/>')
    parts.append('</g>')

    # ground
    gy = 288
    parts.append(f'<rect x="780" y="{gy}" width="{W-780}" height="{P}" fill="#2a2a38"/>')
    parts.append(f'<rect x="780" y="{gy+P}" width="{W-780}" height="{H-gy-P}" fill="#15151e"/>')
    for gx in (840, 900, 990, 1210, 1240):
        parts.append(f'<rect x="{gx}" y="{gy-P}" width="{P}" height="{P}" fill="#3a5a40"/><rect x="{gx+P}" y="{gy-2*P}" width="{P}" height="{2*P}" fill="#4f7a55"/>')

    # samurai: feet row 22 sits on ground
    sx, sy = 1060, gy - 23 * P
    parts.append('<g class="shake"><g class="lunge">')
    parts.append(sprite(SAMURAI, SPAL, sx, sy, P))
    parts.append(f'<rect class="eye" x="{sx+5*P}" y="{sy+6*P}" width="{P}" height="{P}" fill="#e8b48a"/>')
    parts.append(sword_swing(sx, sy, P))
    # swing trail: a tapered crescent around the samurai
    parts.append(crescent(0, 12, 18, 4.5, 105, 255, 0.8, sx, sy, P, 'class="arc"'))
    parts.append('</g></g>')
    # dust kicked up at the feet
    parts.append(cells([(0, 0), (2, -1), (4, 0), (1, -3), (5, -2)], "#5a5a70", sx + 2 * P, gy - P, P, 'class="dust"'))
    # flying air blade: a crescent with two afterimages behind it
    wy = sy + 12 * P
    for delay, op in ((0.10, .2), (0.05, .45), (0, 1)):
        parts.append(f'<g style="animation-delay:{delay}s;opacity:{op}">'
                     + crescent(0, 0, 11, 5.5, 108, 252, 1.35, sx - 20 * P, wy, P, f'class="wave" style="animation-delay:{delay}s"')
                     + '</g>')
    # wind streaks that rush ahead of the wave
    streaks = [(-14, 120, 2), (-8, 60, 3), (-3, 160, 2), (3, 90, 3), (9, 140, 2), (15, 70, 2)]
    for i, (dy, w, h) in enumerate(streaks):
        parts.append(f'<rect class="wind" x="{sx - 24*P - (i % 3) * 30}" y="{wy + dy*P//2}" width="{w}" height="{h}" fill="{CREAM}" style="animation-delay:{i*0.015:.3f}s"/>')
    parts.append('</g>')

    # text
    parts.append(text("// MOBILE ENGINEER · RIYADH", 80, 62, 3, RED))
    name = "MOHAMED AHMED"
    parts.append(text(name, 80, 96, 9, CREAM))
    parts.append(f'<rect class="cur" x="{80 + text_width(name, 9) + 18}" y="96" width="27" height="63" fill="{RED}"/>')
    parts.append(text("FLUTTER · SWIFTUI · SPRING BOOT · REACT", 80, 196, 3, DIM))
    parts.append(text("SCREEN TO SERVER. ONE BLADE.", 80, 236, 4, CREAM))
    # the wave cuts the tagline: a red slice that shows for a moment as it passes
    parts.append('<style>@keyframes cut{0%,79.9%{opacity:0}80%{opacity:1}85%,100%{opacity:0}}</style>')
    parts.append(f'<clipPath id="cut"><rect x="0" y="236" width="{W}" height="14"/></clipPath>')
    parts.append(f'<g clip-path="url(#cut)" style="animation:cut 3.6s infinite">'
                 + text("SCREEN TO SERVER. ONE BLADE.", 86, 236, 4, RED) + '</g>')
    parts.append("</svg>")
    return "".join(parts)


# ---------------------------------------------------------------- phone
HAND = [
    "...KK.......",
    "..KWWK......",
    "..KWWK......",
    "..KWWKKKK...",
    "..KWWKWWKKK.",
    "KKKWWKWWKWWK",
    "KWKWWWWWWWWK",
    "KWWWWWWWWWWK",
    ".KWWWWWWWWWK",
    "..KWWWWWWWK.",
    "...KWWWWWK..",
    "...KRRRRRK..",
    "...KRRRRRK..",
]


def phone():
    U = 4
    W, H = 90 * U, 150 * U
    css = (
        "<style>"
        "@keyframes hand{0%{transform:translate(340px,640px)}12%{transform:translate(160px,112px)}"
        "15%{transform:translate(160px,116px)}18%{transform:translate(160px,112px)}"
        "24%{transform:translate(240px,240px)}31%{transform:translate(160px,144px)}"
        "35%{transform:translate(160px,148px)}52%{transform:translate(160px,276px)}"
        "56%{transform:translate(160px,272px)}66%{transform:translate(340px,640px)}100%{transform:translate(340px,640px)}}"
        ".hand{animation:hand 8s infinite;animation-timing-function:steps(7)}"
        "@keyframes home{0%,21.9%{opacity:1}22%,87.9%{opacity:0}88%,100%{opacity:1}}"
        "@keyframes app{0%,21.9%{opacity:0}22%,87.9%{opacity:1}88%,100%{opacity:0}}"
        ".home{animation:home 8s infinite}.app{animation:app 8s infinite}"
        "@keyframes press{0%,14.9%{opacity:0}15%,19.9%{opacity:1}20%,100%{opacity:0}}"
        ".press{animation:press 8s infinite}"
        "@keyframes ripple{0%,14.9%{transform:scale(.4);opacity:0}15%{transform:scale(.6);opacity:1}"
        "22%{transform:scale(1.6);opacity:0}100%{transform:scale(1.6);opacity:0}}"
        ".ripple{transform-box:fill-box;transform-origin:center;animation:ripple 8s infinite;animation-timing-function:steps(4)}"
        "@keyframes c1{0%,35%{transform:translate(0,0)}52%,100%{transform:translate(0,128px)}}"
        ".c1{animation:c1 8s infinite;animation-timing-function:steps(7)}"
        "@keyframes lift{0%,34.9%{opacity:0}35%,53.9%{opacity:1}54%,100%{opacity:0}}"
        ".lift{animation:lift 8s infinite}"
        "@keyframes up{0%,40%{transform:translate(0,0)}48%,100%{transform:translate(0,-64px)}}"
        ".up{animation:up 8s infinite;animation-timing-function:steps(4)}"
        "@keyframes blink{0%,49.9%{opacity:1}50%,100%{opacity:0}}.cur{animation:blink 1s infinite}"
        "</style>"
    )
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" shape-rendering="crispEdges">', css]

    def R(x, y, w, h, c, extra=""):
        return f'<rect x="{x*U}" y="{y*U}" width="{w*U}" height="{h*U}" fill="{c}" {extra}/>'

    # body with stepped corners
    p.append(R(12, 8, 56, 126, "#0a0a0f"))
    p.append(R(10, 10, 60, 122, "#0a0a0f"))
    p.append(R(13, 9, 54, 124, "#2b2b3a"))
    p.append(R(11, 11, 58, 120, "#2b2b3a"))
    p.append(R(14, 14, 52, 112, BG))
    p.append(R(34, 15, 12, 2, "#0a0a0f"))  # notch
    p.append(R(36, 128, 8, 1, "#4a4a5e"))  # home bar
    p.append(R(70, 34, 1, 10, "#2b2b3a"))  # side button

    # home screen
    home = [R(16, 15, 6, 2, DIM), R(60, 15, 4, 2, DIM)]
    icons = ["#e5484d", "#2b2340", "#e0a93b", "#4f7a55", "#5b8def", "#8a6fd6", "#3fb6a8", "#d9cfb6", "#c8323c"]
    for i, col in enumerate(icons):
        cx, cy = 18 + (i % 3) * 16, 22 + (i // 3) * 16
        home.append(R(cx, cy, 12, 12, col))
        home.append(R(cx, cy, 12, 1, "#ffffff", 'opacity=".25"'))
    # katana glyph on the tapped icon (col 1 row 0)
    kx, ky = 34, 22
    home.append(cells(line_pts(3, 9, 9, 3), CREAM, kx * U, ky * U, U))
    home.append(cells([(2, 9), (3, 10), (2, 10)], "#0a0a0f", kx * U, ky * U, U))
    home.append(R(kx, ky, 12, 12, "#000000", 'class="press" opacity=".35"'))
    home.append(f'<rect class="ripple" x="{(kx-2)*U}" y="{(ky-2)*U}" width="{16*U}" height="{16*U}" fill="none" stroke="{CREAM}" stroke-width="{U}"/>')
    home.append(R(16, 104, 48, 16, "#1b1b27"))
    for i, col in enumerate(["#e5484d", "#5b8def", "#e0a93b", "#3fb6a8"]):
        home.append(R(19 + i * 11, 106, 9, 9, col))
    p.append(f'<g class="home">{"".join(home)}</g>')

    # app screen: a list of cards to reorder
    app = [R(14, 14, 52, 112, "#11111a"), R(16, 18, 30, 3, CREAM), R(16, 23, 18, 2, DIM)]
    cards = [(RED, "c1"), ("#5b8def", "up"), ("#e0a93b", "up"), ("#3fb6a8", "")]
    order = []
    for i, (col, cls) in enumerate(cards):
        y = 30 + i * 16
        g = R(18, y, 44, 12, "#1d1d2a") + R(18, y, 2, 12, col) + R(23, y + 3, 20, 2, CREAM) + R(23, y + 7, 12, 2, DIM) + R(54, y + 4, 4, 4, col)
        if cls == "c1":
            g = R(19, y + 1, 44, 12, "#000000", 'class="lift" opacity=".6"') + g + R(18, y, 44, 12, "none", f'class="lift" stroke="{RED}" stroke-width="2"')
        order.append((cls, f'<g class="{cls}">{g}</g>' if cls else g))
    # dragged card drawn last so it sits on top
    order.sort(key=lambda t: t[0] == "c1")
    app += [g for _, g in order]
    p.append(f'<g class="app">{"".join(app)}</g>')

    # caption
    cap = "TAP · HOLD · DRAG"
    cw = text_width(cap, 3)
    p.append(text(cap, (W - cw) // 2 - 6, 138 * U, 3, DIM))
    p.append(f'<rect class="cur" x="{(W + cw)//2 + 3}" y="{138*U}" width="12" height="21" fill="{RED}"/>')

    # hand, fingertip at the group origin
    p.append(f'<g class="hand">{sprite(HAND, {"K": "#0a0a0f", "W": CREAM, "R": RED}, -3*U - 2, -2, U)}</g>')
    p.append("</svg>")
    return "".join(p)


# ---------------------------------------------------------------- divider
def divider():
    W, H, P = 1280, 40, 4
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" shape-rendering="crispEdges">',
         "<style>@keyframes shine{0%{transform:translateX(0)}60%,100%{transform:translateX(300px)}}"
         ".s{animation:shine 3s infinite;animation-timing-function:steps(25)}</style>"]
    mid = H // 2
    kx = W // 2 - 150
    p.append(f'<rect x="0" y="{mid}" width="{kx-24}" height="{P//2}" fill="#3a3a4d"/>')
    p.append(f'<rect x="{kx+324}" y="{mid}" width="{W-kx-324}" height="{P//2}" fill="#3a3a4d"/>')
    # handle with wrap pattern
    for i in range(14):
        p.append(f'<rect x="{kx + i*P}" y="{mid-P}" width="{P}" height="{2*P}" fill="{RED if i % 2 else "#7d1a26"}"/>')
    p.append(f'<rect x="{kx-P}" y="{mid-P}" width="{P}" height="{2*P}" fill="#e0a93b"/>')
    p.append(f'<rect x="{kx+14*P}" y="{mid-3*P}" width="{P*2}" height="{6*P}" fill="#e0a93b"/>')
    bx = kx + 16 * P
    p.append(f'<rect x="{bx}" y="{mid-P}" width="{220}" height="{2*P}" fill="#dfe6ef"/>')
    p.append(f'<rect x="{bx+220}" y="{mid-P}" width="{P}" height="{P}" fill="#dfe6ef"/>')
    p.append(f'<rect x="{bx}" y="{mid}" width="{216}" height="{P//2}" fill="#9aa3b2"/>')
    p.append(f'<clipPath id="b"><rect x="{bx}" y="{mid-P}" width="224" height="{2*P}"/></clipPath>')
    p.append(f'<g clip-path="url(#b)"><rect class="s" x="{bx-60}" y="{mid-P}" width="{3*P}" height="{P}" fill="#ffffff"/></g>')
    p.append("</svg>")
    return "".join(p)


for name, fn in (("banner.svg", banner), ("divider.svg", divider)):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(fn())
print("ok")


# ---------------------------------------------------------------- link buttons
import base64

ICONS = {
    "linkedin": ["##........", "##........", "..........", "##.##.###.", "##.###..##",
                 "##.##...##", "##.##...##", "##.##...##", "##.##...##"],
    "x": ["##......##", ".##....##.", "..##..##..", "...####...", "....##....",
          "...####...", "..##..##..", ".##....##.", "##......##"],
    "email": ["############", "##........##", "#.#......#.#", "#..#....#..#", "#...#..#...#",
              "#....##....#", "#..........#", "#..........#", "############"],
}


def grid_pts(rows):
    return [(c, r) for r, line in enumerate(rows) for c, ch in enumerate(line) if ch == "#"]


def chip(label, color, icon=None):
    """A slim pixel chip: 2px border, optional pixel icon, pixel label. 30px tall."""
    h, px, pad = 30, 2, 10
    iw = 0
    inner = ""
    if icon:
        pts = grid_pts(ICONS[icon])
        iw = (max(x for x, _ in pts) + 1) * px
        ih = (max(y for _, y in pts) + 1) * px
        inner += cells(pts, color, pad, (h - ih) // 2, px)
        iw += 8
    tw = text_width(label, px)
    w = pad + iw + tw + pad
    inner += text(label, pad + iw, (h - 7 * px) // 2, px, color)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges">'
            f'<rect x="2" y="0" width="{w-4}" height="{h}" fill="{color}"/><rect x="0" y="2" width="{w}" height="{h-4}" fill="{color}"/>'
            f'<rect x="2" y="2" width="{w-4}" height="{h-4}" fill="{BG}"/>' + inner + "</svg>")


# ---------------------------------------------------------------- downloads counter
def stats():
    W, H = 680, 90
    big = 6
    frames = ["000K", "008K", "021K", "039K", "058K", "074K", "087K", "095K", "099K", "100K+"]
    n = len(frames)
    css, out = [], []
    for i, f in enumerate(frames):
        a, b = i * 100 / n, (i + 1) * 100 / n
        if i == n - 1:
            k = f"0%,{a-0.01:.2f}%{{opacity:0}}{a:.2f}%,100%{{opacity:1}}"
        elif i == 0:
            k = f"0%,{b-0.01:.2f}%{{opacity:1}}{b:.2f}%,100%{{opacity:0}}"
        else:
            k = f"0%,{a-0.01:.2f}%{{opacity:0}}{a:.2f}%,{b-0.01:.2f}%{{opacity:1}}{b:.2f}%,100%{{opacity:0}}"
        css.append(f"@keyframes n{i}{{{k}}}")
        out.append(text(f, 24, 14 + 12, big, RED if i == n - 1 else CREAM,
                        f'style="animation:n{i} 1.6s 1 forwards;animation-timing-function:steps(1)"'))
    nw = text_width("100K+", big)
    lx = nw + 28 + 24
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" shape-rendering="crispEdges">',
             "<style>" + "".join(css) + "</style>",
             f'<rect x="4" y="0" width="{W-8}" height="{H}" fill="{BG}"/><rect x="0" y="4" width="{W}" height="{H-8}" fill="{BG}"/>'] + out
    parts.append(text("DOWNLOADS", lx, 30, 3, CREAM))
    parts.append(text("IOS & ANDROID", lx, 56, 2, DIM))
    sx = lx + text_width("DOWNLOADS", 3) + 70
    parts.append(f'<rect x="{sx-30}" y="22" width="2" height="48" fill="#3a3a4d"/>')
    parts.append(text("8+", sx, 26, big, CREAM))
    parts.append(text("APPS", sx + text_width("8+", big) + 20, 30, 3, CREAM))
    parts.append(text("SHIPPED", sx + text_width("8+", big) + 20, 56, 2, DIM))
    parts.append("</svg>")
    return "".join(parts)


# ---------------------------------------------------------------- app icons
APPS = [  # file, label, tilt (0 = straight), fade-in delay in seconds
    ("cleanlife.jpg", "Clean Life", 0, 0.00),
    ("oriflame.jpg", "Oriflame", 0, 0.08),
    ("marcom-attend.jpg", "Marcom Attend", 0, 0.16),
    ("esri.jpg", "Esri MENA", 0, 0.24),
    ("fushati.png", "Fushati", 0, 0.32),
    ("saladbar.png", "SaladBar", 0, 0.40),
]


def app_icon(path, label, tilt, delay):
    W, H, S = 92, 90, 56
    raw = open(path, "rb").read()
    mime = "image/png" if path.endswith(".png") else "image/jpeg"
    data = base64.b64encode(raw).decode()
    ix, iy = (W - S) // 2, 8
    lw = text_width(label, 2)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            "<style>@keyframes in{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}"
            f".i{{opacity:0;animation:in .6s cubic-bezier(.2,.7,.2,1) {delay}s 1 forwards}}</style>"
            f'<clipPath id="r"><rect x="{ix}" y="{iy}" width="{S}" height="{S}" rx="13"/></clipPath>'
            f'<g class="i"><g>'
            f'<rect x="{ix}" y="{iy+3}" width="{S}" height="{S}" rx="13" fill="#000" opacity=".25"/>'
            f'<rect x="{ix}" y="{iy}" width="{S}" height="{S}" rx="13" fill="#fff"/>'
            f'<image clip-path="url(#r)" x="{ix}" y="{iy}" width="{S}" height="{S}" href="data:{mime};base64,{data}" preserveAspectRatio="xMidYMid slice"/>'
            f'<rect x="{ix+.5}" y="{iy+.5}" width="{S-1}" height="{S-1}" rx="13" fill="none" stroke="#ffffff" stroke-opacity=".18"/>'
            "</g></g>"
            f'<text class="i" x="{W/2}" y="{iy + S + 18}" text-anchor="middle" fill="{DIM}" '
            'font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="11.5" '
            f'font-weight="500" letter-spacing=".2">{label}</text>'
            "</svg>")


HERE = os.path.dirname(os.path.abspath(__file__))
files = {
    "chip-portfolio.svg": chip("VIEW PORTFOLIO", RED),
    "chip-linkedin.svg": chip("LINKEDIN", CREAM, "linkedin"),
    "chip-email.svg": chip("EMAIL", CREAM, "email"),
    "stats.svg": stats(),
}
for f, label, tilt, delay in APPS:
    files["app-" + f.split(".")[0] + ".svg"] = app_icon(os.path.join(HERE, "apps", f), label, tilt, delay)
for name, svg in files.items():
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(svg)
for old in ("btn-portfolio.svg", "btn-linkedin.svg", "btn-x.svg", "btn-email.svg"):
    if os.path.exists(os.path.join(OUT, old)):
        os.remove(os.path.join(OUT, old))
