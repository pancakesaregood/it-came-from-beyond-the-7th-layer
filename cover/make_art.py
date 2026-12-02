"""Generate cover/creature.svg: the creature rising behind the OSI stack.

Coordinates are points on the 6 x 9.6 in cover (432 x 691.2), so the SVG lays
directly over the page. Layer order: glow, head, tentacles (back), the seven
bars, tentacle tips (front, draped over Layer 7). No SVG filters, so it renders
the same in the PNG (EPUB) and the vector PDF.

Run: python cover/make_art.py
"""
import math
import os

W, H = 432, 691.2
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "creature.svg")

# The stack: matches the layer numbers placed in cover.typ.
BAR_X, BAR_W, BAR_H, BAR_TOP, PITCH = 86.4, 295.2, 20.16, 360.0, 28.8


def bar_color(i):
    base = (0x4E, 0x68, 0x78)
    f = 1 - 0.045 * i
    return "#%02x%02x%02x" % tuple(int(c * f) for c in base)


def bez(p, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p
    u = 1 - t
    x = u**3 * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t**3 * x3
    y = u**3 * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t**3 * y3
    dx = 3 * u * u * (x1 - x0) + 6 * u * t * (x2 - x1) + 3 * t * t * (x3 - x2)
    dy = 3 * u * u * (y1 - y0) + 6 * u * t * (y2 - y1) + 3 * t * t * (y3 - y2)
    n = math.hypot(dx, dy) or 1
    return x, y, -dy / n, dx / n  # point and unit normal


def width(t, w0):
    # Thick base, long taper, tiny rounded tip.
    return w0 * (1 - t) ** 0.85 + 0.8


def outline(p, w0, t0=0.0, t1=1.0, steps=90):
    left, right = [], []
    for k in range(steps + 1):
        t = t0 + (t1 - t0) * k / steps
        x, y, nx, ny = bez(p, t)
        w = width(t, w0) / 2
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    pts = left + right[::-1]
    return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + " Z"


def suckers(p, w0, side, t0=0.3, t1=0.93, n=9):
    out = []
    for k in range(n):
        t = t0 + (t1 - t0) * k / (n - 1)
        x, y, nx, ny = bez(p, t)
        w = width(t, w0)
        cx, cy = x + side * nx * w * 0.28, y + side * ny * w * 0.28
        r = max(w * 0.17, 0.9)
        out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#e9f5cf" stroke="#4f7a4a" stroke-width="0.6"/>')
        out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.45:.2f}" fill="#9cc48a"/>')
    return out


# (centerline control points, base width, sucker side, where the front-drawn tip starts)
TENTACLES = [
    (((118, 402), (100, 285), (22, 262), (40, 338)), 24, -1, 0.55),   # far left, curling out
    (((150, 404), (128, 296), (186, 280), (172, 392)), 18, -1, 0.62),  # grips Layer 7, left
    (((284, 404), (306, 296), (248, 280), (262, 392)), 18, 1, 0.62),   # grips Layer 7, right
    (((318, 402), (352, 272), (428, 250), (404, 338)), 24, 1, 0.55),   # far right, curling out
]

# Slime dripping off the underside of Layer 7: (x, length)
DRIPS = [(118, 9), (205, 14), (214, 6), (336, 11)]


def tentacle_layer(front):
    parts = []
    for i, (p, w0, side, tip) in enumerate(TENTACLES):
        t0 = tip if front else 0.0
        if front and tip >= 1:
            continue
        x0, y0 = p[0]
        x3, y3 = p[3]
        gid = f"tg{i}"
        parts.append(
            f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x3}" y2="{y3}">'
            '<stop offset="0" stop-color="#3f6e45"/><stop offset="0.55" stop-color="#9fd086"/>'
            '<stop offset="1" stop-color="#d8f0b8"/></linearGradient>')
        # soft halo, then the body, then a highlight along the back
        parts.append(f'<path d="{outline(p, w0 + 7, t0)}" fill="#c5e3a5" opacity="0.10"/>')
        parts.append(f'<path d="{outline(p, w0, t0)}" fill="url(#{gid})" stroke="#24402a" stroke-width="1.1" stroke-linejoin="round"/>')
        parts += suckers(p, w0, side, max(0.3, t0), 0.93, 9 if not front else 5)
    return "\n".join(parts)


svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}pt" height="{H}pt">',
       "<defs>",
       '<radialGradient id="glow" cx="216" cy="320" r="190" gradientUnits="userSpaceOnUse">'
       '<stop offset="0" stop-color="#c5e3a5" stop-opacity="0.34"/>'
       '<stop offset="0.55" stop-color="#7fb37a" stop-opacity="0.10"/>'
       '<stop offset="1" stop-color="#101a22" stop-opacity="0"/></radialGradient>',
       '<radialGradient id="head" cx="216" cy="300" r="80" gradientUnits="userSpaceOnUse">'
       '<stop offset="0" stop-color="#2c4a37"/><stop offset="1" stop-color="#14231b"/></radialGradient>',
       '<radialGradient id="eyeglow" gradientUnits="objectBoundingBox" cx="0.5" cy="0.5" r="0.5">'
       '<stop offset="0" stop-color="#f4ffb0" stop-opacity="0.75"/>'
       '<stop offset="1" stop-color="#f4ffb0" stop-opacity="0"/></radialGradient>',
       "</defs>",
       # glow behind everything
       f'<ellipse cx="216" cy="325" rx="215" ry="150" fill="url(#glow)"/>',
       # the head, rising from behind Layer 7
       '<path d="M158,392 C156,318 182,284 216,284 C250,284 276,318 274,392 Z" fill="url(#head)" '
       'stroke="#c5e3a5" stroke-opacity="0.55" stroke-width="1.4"/>',
       # brow ridge
       '<path d="M180,318 Q198,306 212,320 M220,320 Q234,306 252,318" fill="none" stroke="#0c1610" stroke-width="3" stroke-linecap="round"/>',
       ]
for cx in (196, 236):
    svg.append(f'<ellipse cx="{cx}" cy="333" rx="22" ry="16" fill="url(#eyeglow)"/>')
    svg.append(f'<ellipse cx="{cx}" cy="333" rx="10" ry="6.5" fill="#f4ffb0" stroke="#e0f080" stroke-width="0.8"/>')
    svg.append(f'<ellipse cx="{cx}" cy="333" rx="1.9" ry="5.6" fill="#101a22"/>')
svg.append(tentacle_layer(front=False))
for i in range(7):
    y = BAR_TOP + i * PITCH
    svg.append(f'<rect x="{BAR_X}" y="{y}" width="{BAR_W}" height="{BAR_H}" rx="3" fill="{bar_color(i)}"/>')
# a faint slime highlight on Layer 7, where it's being gripped
svg.append(f'<rect x="{BAR_X}" y="{BAR_TOP}" width="{BAR_W}" height="2.2" rx="1" fill="#c5e3a5" opacity="0.35"/>')
y0 = BAR_TOP + BAR_H - 1
for x, ln in DRIPS:
    r = 2.6
    svg.append(f'<path d="M{x - 2.2},{y0} C{x - 2},{y0 + ln * 0.6} {x - r},{y0 + ln} {x},{y0 + ln + r} '
               f'C{x + r},{y0 + ln} {x + 2},{y0 + ln * 0.6} {x + 2.2},{y0} Z" fill="#a9d68f" opacity="0.9"/>')
    svg.append(f'<circle cx="{x - 0.8}" cy="{y0 + ln + 0.6}" r="0.8" fill="#e9f5cf"/>')
svg.append(tentacle_layer(front=True))
svg.append("</svg>")

open(OUT, "w", encoding="utf-8").write("\n".join(svg))
print("wrote", OUT)
