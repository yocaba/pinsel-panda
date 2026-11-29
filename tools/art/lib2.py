"""Detailed-style helpers: patterns (clipped), plants, scenery. Main outlines 5, details 3."""
import math
import random
from lib import f, W, svg as _svg, star

D = 'stroke-width="3"'   # detail lines
P = 'stroke-width="2.5"'  # pattern lines


def svg(name, w, h, body, title):
    _svg(name, w, h, body.replace('stroke-width="6"', 'stroke-width="5"'), title)


def clip(cid, markup):
    return f'<clipPath id="{cid}">{markup}</clipPath>'


def inside(cid, markup):
    return f'<g clip-path="url(#{cid})" {P}>{markup}</g>'


# ---------- patterns ----------
def scales(x0, y0, x1, y1, r):
    out, row = [], 0
    y = y0
    while y < y1 + r:
        off = r if row % 2 else 0
        x = x0 - off
        while x < x1 + 2 * r:
            out.append(f"M{f(x - r)},{f(y)} A{r},{r} 0 0,0 {f(x + r)},{f(y)}")
            x += 2 * r
        y += r
        row += 1
    return f'<path d="{" ".join(out)}"/>'


def bricks(x0, y0, x1, y1, w, h):
    out, row = [], 0
    y = y0
    while y < y1:
        out.append(f"M{x0},{f(y)} H{x1}")
        off = w / 2 if row % 2 else 0
        x = x0 + off
        while x < x1:
            out.append(f"M{f(x)},{f(y)} V{f(min(y + h, y1))}")
            x += w
        y += h
        row += 1
    return f'<path d="{" ".join(out)}"/>'


def stripes(x0, y0, x1, y1, gap, angle=45):
    out = []
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    L = math.hypot(x1 - x0, y1 - y0)
    a = math.radians(angle)
    dx, dy = math.cos(a), math.sin(a)
    nx, ny = -dy, dx
    k = -L / 2
    while k <= L / 2:
        px, py = cx + nx * k, cy + ny * k
        out.append(f"M{f(px - dx * L)},{f(py - dy * L)} L{f(px + dx * L)},{f(py + dy * L)}")
        k += gap
    return f'<path d="{" ".join(out)}"/>'


def dots(x0, y0, x1, y1, gap, r):
    out, row = [], 0
    y = y0
    while y <= y1:
        x = x0 + (gap / 2 if row % 2 else 0)
        while x <= x1:
            out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}"/>')
            x += gap
        y += gap * 0.87
        row += 1
    return "".join(out)


def waves(x0, y0, x1, y1, gap, amp, wl=40):
    out = []
    y = y0
    while y <= y1:
        d = [f"M{x0},{f(y)}"]
        x, up = x0, True
        while x < x1:
            d.append(f"Q{f(x + wl / 4)},{f(y - amp if up else y + amp)} {f(x + wl / 2)},{f(y)}")
            x += wl / 2
            up = not up
        out.append(" ".join(d))
        y += gap
    return f'<path d="{" ".join(out)}"/>'


def zigzag(x0, x1, y, amp, step):
    d = [f"M{x0},{f(y)}"]
    x, up = x0, True
    while x < x1:
        x += step
        d.append(f"L{f(x)},{f(y - amp if up else y + amp)}")
        up = not up
    return " ".join(d)


# ---------- nature ----------
def leaf(x, y, length, angle, width=0.38, veins=3, attrs=W):
    """Leaf from its stem point (x, y) pointing at angle (degrees, 0 = right)."""
    w = length * width
    body = (f'<path d="M0,0 C{f(length * 0.3)},{f(-w)} {f(length * 0.8)},{f(-w * 0.8)} {length},0 '
            f'C{f(length * 0.8)},{f(w * 0.8)} {f(length * 0.3)},{f(w)} 0,0 Z" {attrs}/>')
    v = [f"M0,0 L{f(length * 0.85)},0"]
    for i in range(1, veins + 1):
        t = length * i / (veins + 1.3)
        v.append(f"M{f(t)},0 L{f(t + length * 0.15)},{f(-w * 0.55)} M{f(t)},0 L{f(t + length * 0.15)},{f(w * 0.55)}")
    return f'<g transform="translate({f(x)},{f(y)}) rotate({angle})">{body}<path d="{" ".join(v)}" {D}/></g>'


def daisy(cx, cy, r, n=12, center=0.35):
    out = []
    for i in range(n):
        a = i * 360 / n
        out.append(f'<ellipse cx="{f(cx + r * 0.55 * math.cos(math.radians(a)))}" cy="{f(cy + r * 0.55 * math.sin(math.radians(a)))}" '
                   f'rx="{f(r * 0.48)}" ry="{f(r * 0.17)}" transform="rotate({f(a)} {f(cx + r * 0.55 * math.cos(math.radians(a)))} {f(cy + r * 0.55 * math.sin(math.radians(a)))})" {W}/>')
    cr = r * center
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{f(cr)}" {W}/>')
    out.append(f'<g {P}>' + "".join(f'<circle cx="{f(cx + dx)}" cy="{f(cy + dy)}" r="1.5" fill="#000"/>'
                                      for dx, dy in [(-cr * .4, -cr * .3), (cr * .35, -cr * .35), (0, cr * .1), (-cr * .3, cr * .45), (cr * .4, cr * .35)]) + "</g>")
    return "".join(out)


def stem_flower(x, ground, h, r, kind="daisy", leaf_side=1):
    top = ground - h
    out = [f'<path d="M{x},{ground} C{x - 8},{f(ground - h * 0.4)} {x + 8},{f(ground - h * 0.7)} {x},{f(top + r * 0.6)}"/>',
           leaf(x, ground - h * 0.35, h * 0.38, -40 if leaf_side > 0 else -140, veins=2)]
    if kind == "daisy":
        out.append(daisy(x, top, r))
    elif kind == "tulip":
        out.append(f'<path d="M{f(x - r * .8)},{f(top - r * .6)} C{f(x - r * .9)},{f(top + r * .7)} {f(x + r * .9)},{f(top + r * .7)} {f(x + r * .8)},{f(top - r * .6)} '
                   f'L{f(x + r * .4)},{f(top - r * .1)} L{x},{f(top - r * .8)} L{f(x - r * .4)},{f(top - r * .1)} Z" {W}/>')
        out.append(f'<path d="M{x},{f(top - r * .8)} V{f(top + r * .2)}" {D}/>')
    else:  # round flower
        for i in range(6):
            a = math.radians(i * 60)
            out.append(f'<circle cx="{f(x + r * .55 * math.cos(a))}" cy="{f(top + r * .55 * math.sin(a))}" r="{f(r * .45)}" {W}/>')
        out.append(f'<circle cx="{x}" cy="{top}" r="{f(r * .38)}" {W}/>')
        out.append(f'<circle cx="{x}" cy="{top}" r="{f(r * .15)}" {D}/>')
    # Small flowers get thinner lines so their petals stay open for coloring.
    return f'<g {D}>' + "".join(out) + "</g>" if r < 24 else "".join(out)


def grass_band(x0, x1, y, density=14, h=26, seed=1):
    rnd = random.Random(seed)
    d = []
    x = x0
    while x < x1:
        hh = h * rnd.uniform(0.5, 1.1)
        lean = rnd.uniform(-10, 10)
        d.append(f"M{f(x)},{y} Q{f(x + lean * 0.3)},{f(y - hh * 0.6)} {f(x + lean)},{f(y - hh)}")
        x += density * rnd.uniform(0.6, 1.4)
    return f'<path d="{" ".join(d)}" {D}/>'


def tuft(x, y, s=1.0):
    return (f'<path d="M{f(x - 14 * s)},{y} Q{f(x - 12 * s)},{f(y - 18 * s)} {f(x - 20 * s)},{f(y - 30 * s)} '
            f'M{x},{y} Q{f(x - 2 * s)},{f(y - 22 * s)} {f(x + 2 * s)},{f(y - 38 * s)} '
            f'M{f(x + 14 * s)},{y} Q{f(x + 12 * s)},{f(y - 18 * s)} {f(x + 22 * s)},{f(y - 28 * s)}" {D}/>')


def bubble_crown(cx, cy, rx, ry, n=9, seed=3):
    """Leafy tree crown: a ring of bumps."""
    rnd = random.Random(seed)
    d = []
    for i in range(n):
        a0 = 2 * math.pi * i / n
        a1 = 2 * math.pi * (i + 1) / n
        am = (a0 + a1) / 2
        bump = rnd.uniform(1.18, 1.32)
        p0 = (cx + rx * math.cos(a0), cy + ry * math.sin(a0))
        p1 = (cx + rx * math.cos(a1), cy + ry * math.sin(a1))
        c = (cx + rx * bump * math.cos(am), cy + ry * bump * math.sin(am))
        if i == 0:
            d.append(f"M{f(p0[0])},{f(p0[1])}")
        d.append(f"Q{f(c[0])},{f(c[1])} {f(p1[0])},{f(p1[1])}")
    return " ".join(d) + " Z"


def tree(x, ground, h, seed=3, apples=0):
    tw = h * 0.09
    crown_cy = ground - h * 0.68
    rx, ry = h * 0.36, h * 0.3
    out = [f'<path d="M{f(x - tw)},{ground} C{f(x - tw * .7)},{f(ground - h * .2)} {f(x - tw * .8)},{f(ground - h * .4)} {f(x - tw * .6)},{f(crown_cy)} '
           f'L{f(x + tw * .6)},{f(crown_cy)} C{f(x + tw * .8)},{f(ground - h * .4)} {f(x + tw * .7)},{f(ground - h * .2)} {f(x + tw * 1.1)},{ground} Z" {W}/>',
           f'<path d="M{f(x - tw * .2)},{f(ground - 10)} V{f(ground - h * .18)} M{f(x + tw * .3)},{f(ground - h * .12)} V{f(ground - h * .3)} '
           f'M{f(x)},{f(ground - h * .26)} V{f(ground - h * .38)}" {D}/>',
           f'<path d="{bubble_crown(x, crown_cy, rx, ry, 10, seed)}" {W}/>',
           f'<path d="{bubble_crown(x, crown_cy + ry * .1, rx * .55, ry * .5, 7, seed + 1)}" {D}/>']
    rnd = random.Random(seed)
    for _ in range(apples):
        ax = x + rnd.uniform(-rx * .8, rx * .8)
        ay = crown_cy + rnd.uniform(-ry * .7, ry * .7)
        out.append(f'<circle cx="{f(ax)}" cy="{f(ay)}" r="{f(h * .035)}" {W} {D}/>')
    return "".join(out)


def pine(x, ground, h):
    out = [f'<rect x="{f(x - h * .05)}" y="{f(ground - h * .15)}" width="{f(h * .1)}" height="{f(h * .15)}" {W}/>']
    tiers = 3
    for i in range(tiers):
        top = ground - h + i * h * 0.22
        bot = ground - h * 0.15 - (tiers - 1 - i) * h * 0.18
        half = h * (0.18 + i * 0.08)
        out.append(f'<path d="M{x},{f(top)} L{f(x + half)},{f(bot)} Q{x},{f(bot + 10)} {f(x - half)},{f(bot)} Z" {W}/>')
    return "".join(out)


def palm(x, ground, h, lean=30):
    tx, ty = x + lean, ground - h
    trunk = (f'<path d="M{f(x - 14)},{ground} C{f(x - 10)},{f(ground - h * .5)} {f(tx - 14)},{f(ty + h * .3)} {f(tx - 8)},{f(ty)} '
             f'L{f(tx + 8)},{f(ty)} C{f(tx)},{f(ty + h * .3)} {f(x + 10)},{f(ground - h * .5)} {f(x + 14)},{ground} Z" {W}/>')
    rings = []
    for i in range(1, 8):
        t = i / 8
        px = x + (tx - x) * t * t
        py = ground - h * t
        rings.append(f"M{f(px - 12)},{f(py + 3)} Q{f(px)},{f(py - 4)} {f(px + 12)},{f(py + 3)}")
    fronds = []
    for ang, ln in [(-160, 1.0), (-120, .9), (-60, .9), (-20, 1.0), (20, .8), (160, .8)]:
        fronds.append(leaf(tx, ty, h * .45 * ln, ang, width=.22, veins=5))
    coconuts = "".join(f'<circle cx="{f(tx + dx)}" cy="{f(ty + 12)}" r="9" {W}/>' for dx in (-10, 8))
    return trunk + f'<path d="{" ".join(rings)}" {D}/>' + "".join(fronds) + coconuts


def rock(x, y, w, h, seed=1):
    rnd = random.Random(seed)
    body = (f'<path d="M{f(x)},{f(y)} C{f(x - 5)},{f(y - h * .6)} {f(x + w * .2)},{f(y - h)} {f(x + w * .45)},{f(y - h)} '
            f'C{f(x + w * .75)},{f(y - h * 1.02)} {f(x + w + 5)},{f(y - h * .6)} {f(x + w)},{f(y)} Z" {W}/>')
    cx = x + w * rnd.uniform(.3, .6)
    crack = f'<path d="M{f(cx)},{f(y - h * .9)} L{f(cx + 8)},{f(y - h * .6)} L{f(cx - 4)},{f(y - h * .4)}" {D}/>'
    return body + crack


def hills(w, y, amp=40, seed=2):
    rnd = random.Random(seed)
    d = [f"M0,{y}"]
    x = 0
    while x < w:
        step = rnd.uniform(160, 260)
        d.append(f"Q{f(x + step / 2)},{f(y - amp * rnd.uniform(.6, 1.3))} {f(min(x + step, w))},{y}")
        x += step
    return f'<path d="{" ".join(d)}"/>'


def bird(x, y, s=1.0):
    return f'<path d="M{f(x - 16 * s)},{f(y)} Q{f(x - 8 * s)},{f(y - 10 * s)} {x},{y} Q{f(x + 8 * s)},{f(y - 10 * s)} {f(x + 16 * s)},{y}" {D}/>'


def fancy_sun(cx, cy, r, n=12):
    pts = []
    for i in range(2 * n):
        rr = r * 1.55 if i % 2 == 0 else r * 1.15
        a = math.radians(i * 180 / n)
        pts.append(f"{f(cx + rr * math.cos(a))},{f(cy + rr * math.sin(a))}")
    e = r * .33
    return (f'<polygon points="{" ".join(pts)}" {W}/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" {W}/>'
            f'<circle cx="{cx}" cy="{cy}" r="{f(r * .78)}" {D}/>'
            f'<circle cx="{f(cx - e)}" cy="{f(cy - e * .3)}" r="{f(r * .08)}" fill="#000"/>'
            f'<circle cx="{f(cx + e)}" cy="{f(cy - e * .3)}" r="{f(r * .08)}" fill="#000"/>'
            f'<path d="M{f(cx - e)},{f(cy + e * .5)} Q{cx},{f(cy + e * 1.4)} {f(cx + e)},{f(cy + e * .5)}" {D}/>')


def heart(cx, cy, s, attrs=W):
    return (f'<path d="M{cx},{f(cy + s * .9)} C{f(cx - s * 1.4)},{f(cy)} {f(cx - s * .9)},{f(cy - s * 1.1)} {cx},{f(cy - s * .4)} '
            f'C{f(cx + s * .9)},{f(cy - s * 1.1)} {f(cx + s * 1.4)},{f(cy)} {cx},{f(cy + s * .9)} Z" {attrs}/>')


def snowflake(cx, cy, r):
    d = []
    for i in range(6):
        a = math.radians(i * 60)
        ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
        d.append(f"M{cx},{cy} L{f(ex)},{f(ey)}")
        for t in (.5, .75):
            bx, by = cx + r * t * math.cos(a), cy + r * t * math.sin(a)
            for s in (-1, 1):
                b = a + s * math.radians(45)
                d.append(f"M{f(bx)},{f(by)} L{f(bx + r * .25 * math.cos(b))},{f(by + r * .25 * math.sin(b))}")
    return f'<path d="{" ".join(d)}" {D}/>'


def bubble(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" {W} {D}/>'
            f'<path d="M{f(cx - r * .5)},{f(cy - r * .2)} A{f(r * .55)},{f(r * .55)} 0 0,1 {f(cx - r * .1)},{f(cy - r * .55)}" {D}/>')


def shell(x, y, s=1.0):
    d = (f'<path d="M{f(x - 30 * s)},{y} C{f(x - 32 * s)},{f(y - 35 * s)} {f(x + 32 * s)},{f(y - 35 * s)} {f(x + 30 * s)},{y} '
         f'L{f(x + 8 * s)},{f(y + 10 * s)} L{f(x - 8 * s)},{f(y + 10 * s)} Z" {W}/>')
    ribs = " ".join(f"M{x},{f(y + 8 * s)} L{f(x + dx * s)},{f(y - 24 * s + abs(dx) * .25 * s)}" for dx in (-22, -11, 0, 11, 22))
    return d + f'<path d="{ribs}" {D}/>'


def starfish(cx, cy, r, rot=-90):
    s = f'<g {D}>' + star(cx, cy, r, inner=.5, rot=rot) + "</g>"
    dd = "".join(f'<circle cx="{f(cx + r * t * math.cos(math.radians(rot + i * 72)))}" cy="{f(cy + r * t * math.sin(math.radians(rot + i * 72)))}" r="2.5" fill="#000"/>'
                 for i in range(5) for t in (.35, .6))
    return s + dd


def seaweed(x, ground, h, sway=20, w=14):
    n = 16
    left, right = [], []
    for i in range(n + 1):
        t = i / n
        y = ground - h * t
        dx = sway * math.sin(t * math.pi * 2)
        ww = w * (1 - t * .8)
        left.append((x + dx - ww, y))
        right.append((x + dx + ww, y))
    d = f"M{f(left[0][0])},{f(left[0][1])} " + " ".join(f"L{f(px)},{f(py)}" for px, py in left[1:])
    d += f" Q{f(left[-1][0] + w * .3)},{f(left[-1][1] - 15)} {f(right[-1][0])},{f(right[-1][1])} "
    d += " ".join(f"L{f(px)},{f(py)}" for px, py in reversed(right[:-1])) + " Z"
    mid = f"M{f(x)},{ground} " + " ".join(f"L{f(x + sway * math.sin(i / n * math.pi * 2))},{f(ground - h * i / n)}" for i in range(1, n))
    return f'<path d="{d}" {W}/><path d="{mid}" {D}/>'


def coral(x, ground, s=1.0):
    def br(px, py, ang, ln, depth):
        if depth == 0:
            return []
        ex = px + ln * math.cos(math.radians(ang))
        ey = py + ln * math.sin(math.radians(ang))
        segs = [f"M{f(px)},{f(py)} L{f(ex)},{f(ey)}"]
        segs += br(ex, ey, ang - 28, ln * .7, depth - 1)
        segs += br(ex, ey, ang + 28, ln * .7, depth - 1)
        return segs
    segs = br(x, ground, -90, 70 * s, 4)
    return (f'<path d="{" ".join(segs)}" stroke-width="16"/>'
            f'<path d="{" ".join(segs)}" stroke="#fff" stroke-width="7"/>')


# ---------- scenes ----------
def meadow(w, ground, seed=1, flowers=()):
    out = [f'<path d="M0,{ground} Q{w / 2},{ground - 18} {w},{ground}"/>', grass_band(0, w, ground + 50, 15, 24, seed)]
    for x, h, r, kind in flowers:
        out.append(stem_flower(x, ground + 50, h, r, kind))
    return "".join(out)


def sky(w, sun=(720, 75), clouds=((140, 90, .6), (420, 70, .5)), birds=((560, 60),)):
    from lib import cloud
    out = [fancy_sun(sun[0], sun[1], 32)] if sun else []
    out += [cloud(x, y, s) for x, y, s in clouds]
    out += [bird(x, y) + bird(x + 35, y + 22, .7) for x, y in birds]
    return "".join(out)


def blade(x, y, length, angle, width=.3, attrs=W):
    """Tapered closed stripe (tiger/zebra stripes, grass blades)."""
    w = length * width
    return (f'<path d="M0,{f(-w / 2)} C{f(length * .4)},{f(-w / 2)} {f(length * .8)},{f(-w * .2)} {length},0 '
            f'C{f(length * .8)},{f(w * .2)} {f(length * .4)},{f(w / 2)} 0,{f(w / 2)} Z" '
            f'transform="translate({f(x)},{f(y)}) rotate({angle})" {attrs}/>')


def big_leaf(x, y, length, angle, seed=0):
    """Jungle leaf with side cuts suggested by veins."""
    return leaf(x, y, length, angle, width=.45, veins=5)


def moon(cx, cy, r):
    return f'<path d="M{cx},{cy - r} A{r},{r} 0 1,0 {cx},{cy + r} A{r * .75},{r * .9} 0 1,1 {cx},{cy - r} Z" {W}/>'


def sparkle(x, y, r):
    return (f'<path d="M{x},{f(y - r)} Q{x},{y} {f(x + r)},{y} Q{x},{y} {x},{f(y + r)} Q{x},{y} {f(x - r)},{y} Q{x},{y} {x},{f(y - r)} Z" {W} {D}/>')


def limb(d, w=26):
    """Outlined tube along a path: arms, legs, tails, branches."""
    return f'<path d="{d}" stroke-width="{w}"/><path d="{d}" stroke="#fff" stroke-width="{w - 10}"/>'


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
            u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1])


def tube(p0, p1, p2, p3, w0, w1, n=28):
    """Closed tapered shape along a cubic curve; returns (path markup, centre points, normals)."""
    pts = [bez(p0, p1, p2, p3, i / n) for i in range(n + 1)]
    left, right, normals = [], [], []
    for i, (x, y) in enumerate(pts):
        a = pts[max(i - 1, 0)]
        b = pts[min(i + 1, n)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = (w0 + (w1 - w0) * i / n) / 2
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
        normals.append((nx, ny, w))
    d = "M" + " L".join(f"{f(x)},{f(y)}" for x, y in left) + " L" + " L".join(f"{f(x)},{f(y)}" for x, y in reversed(right)) + " Z"
    return f'<path d="{d}" {W}/>', pts, normals


def tentacle(p0, p1, p2, p3, w0=40, w1=8, suckers=True):
    shape, pts, normals = tube(p0, p1, p2, p3, w0, w1)
    out = [shape]
    if suckers:
        for i in range(3, len(pts) - 3, 3):
            (x, y), (nx, ny, w) = pts[i], normals[i]
            out.append(f'<circle cx="{f(x - nx * w * .45)}" cy="{f(y - ny * w * .45)}" r="{f(max(w * .32, 2.5))}" {W} {D}/>')
    return "".join(out)


def fishy(x, y, s, flip=False, kind=0):
    sx = -s if flip else s
    body = f'<path d="M-35,0 C-20,-25 20,-25 32,0 C20,25 -20,25 -35,0 Z" {W}/>'
    pat = ['<path d="M-5,-18 Q0,0 -5,18 M10,-17 Q15,0 10,17" stroke-width="3"/>',
           '<circle cx="5" cy="-6" r="4" stroke-width="3"/><circle cx="12" cy="6" r="3" stroke-width="3"/>',
           '<path d="M-10,-10 L15,-5 M-10,8 L15,4" stroke-width="3"/>'][kind % 3]
    return (f'<g transform="translate({x},{y}) scale({sx},{s})"><path d="M30,0 L55,-18 L55,18 Z" {W}/>{body}{pat}'
            f'<circle cx="-20" cy="-4" r="4" fill="#000"/></g>')


def seabed(w, y, seed=1, items=True):
    rnd = random.Random(seed)
    out = [f'<path d="M0,{y} Q{w / 4},{y - 18} {w / 2},{y} Q{w * .75},{y + 18} {w},{y - 5}"/>']
    out.append(f'<g {P}>' + "".join(f'<circle cx="{f(rnd.uniform(10, w - 10))}" cy="{f(rnd.uniform(y + 20, y + 60))}" r="3"/>' for _ in range(16)) + "</g>")
    return "".join(out)


def bubbles(spec):
    return "".join(bubble(x, y, r) for x, y, r in spec)


def spiral(cx, cy, r, turns=2.2, a0=0):
    n = int(turns * 24)
    pts = []
    for i in range(n + 1):
        t = i / n
        a = math.radians(a0 + t * turns * 360)
        rr = r * (1 - t * .85)
        pts.append(f"{f(cx + rr * math.cos(a))},{f(cy + rr * math.sin(a))}")
    return "M" + " L".join(pts)


def small_mush(x, ground, h, r, spots=True):
    top = ground - h
    out = (f'<path d="M{f(x - r * .35)},{ground} Q{f(x - r * .3)},{f(top + 10)} {f(x - r * .25)},{top} H{f(x + r * .25)} Q{f(x + r * .3)},{f(top + 10)} {f(x + r * .35)},{ground} Z" {W}/>'
           f'<path d="M{x - r},{top} Q{x - r},{f(top - r * 1.1)} {x},{f(top - r * 1.1)} Q{x + r},{f(top - r * 1.1)} {x + r},{top} Q{x},{f(top + r * .3)} {x - r},{top} Z" {W}/>')
    if spots:
        out += "".join(f'<circle cx="{f(x + dx * r)}" cy="{f(top - dy * r)}" r="{f(rr * r)}" {W} {D}/>' for dx, dy, rr in [(-.45, .35, .16), (.1, .7, .14), (.5, .3, .12)])
    return out


def crenel(x0, x1, top, bottom, mh=22, n=None):
    """Wall outline with battlements on top."""
    n = n or max(2, int((x1 - x0) // 50))
    s = (x1 - x0) / (2 * n - 1)
    d, x = [f"M{f(x0)},{bottom} V{top - mh}"], x0
    for i in range(2 * n - 1):
        x += s
        d.append(f"H{f(x)} V{top}" if i % 2 == 0 else f"H{f(x)} V{top - mh}")
    return " ".join(d) + f" V{bottom} Z"


def arch(x, y, w, h):
    return f"M{x},{y + h} V{f(y + w / 2)} A{f(w / 2)},{f(w / 2)} 0 0,1 {x + w},{f(y + w / 2)} V{y + h} Z"


def flag(x, y, h=48):
    return f'<path d="M{x},{y} V{y - h}"/><path d="M{x},{y - h} L{x + 40},{y - h + 11} L{x},{y - h + 22} Z" {W}/>'


def apple(x, y, r):
    return (f'<path d="M{x},{f(y - r * .7)} C{f(x - r * .4)},{f(y - r * 1.1)} {f(x - r * 1.1)},{f(y - r * .9)} {f(x - r)},{f(y - r * .1)} '
            f'C{f(x - r * .95)},{f(y + r * .8)} {f(x - r * .3)},{f(y + r * 1.05)} {x},{f(y + r * .85)} '
            f'C{f(x + r * .3)},{f(y + r * 1.05)} {f(x + r * .95)},{f(y + r * .8)} {f(x + r)},{f(y - r * .1)} '
            f'C{f(x + r * 1.1)},{f(y - r * .9)} {f(x + r * .4)},{f(y - r * 1.1)} {x},{f(y - r * .7)} Z" {W}/>'
            f'<path d="M{x},{f(y - r * .7)} Q{f(x + r * .1)},{f(y - r * 1.1)} {f(x + r * .25)},{f(y - r * 1.3)}" {D}/>'
            f'<path d="M{f(x + r * .1)},{f(y - r * 1.05)} Q{f(x + r * .6)},{f(y - r * 1.5)} {f(x + r * .9)},{f(y - r * 1.1)} Q{f(x + r * .5)},{f(y - r * .9)} {f(x + r * .1)},{f(y - r * 1.05)} Z" {W} {D}/>')


def drop(x, y, s):
    return (f'<path d="M{x},{f(y - s)} C{f(x + s * .2)},{f(y - s * .4)} {f(x + s * .6)},{f(y)} {f(x + s * .6)},{f(y + s * .35)} '
            f'A{f(s * .6)},{f(s * .6)} 0 0,1 {f(x - s * .6)},{f(y + s * .35)} C{f(x - s * .6)},{f(y)} {f(x - s * .2)},{f(y - s * .4)} {x},{f(y - s)} Z" {W} {D}/>')
