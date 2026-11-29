"""Helpers to author coloring-page SVGs. Output is plain SVG that SvgParser understands."""
import math
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../app/src/main/assets/pictures")
W = 'fill="#fff"'  # white fill hides lines behind (painter's order)


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def svg(name, w, h, body, title):
    doc = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'fill="none" stroke="#000" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">\n'
        f"<title>{title}</title>\n{body.strip()}\n</svg>\n"
    )
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f"{name}.svg"), "w") as fh:
        fh.write(doc)


def star(cx, cy, r, inner=0.45, n=5, rot=-90, attrs=W):
    pts = []
    for i in range(2 * n):
        rr = r if i % 2 == 0 else r * inner
        a = math.radians(rot + i * 180 / n)
        pts.append(f"{f(cx + rr * math.cos(a))},{f(cy + rr * math.sin(a))}")
    return f'<polygon points="{" ".join(pts)}" {attrs}/>'


def sun(cx, cy, r, rays=10, ray_len=None, face=True):
    ray_len = ray_len or r * 0.6
    out = []
    for i in range(rays):
        a = math.radians(i * 360 / rays)
        x1, y1 = cx + (r + 14) * math.cos(a), cy + (r + 14) * math.sin(a)
        x2, y2 = cx + (r + 14 + ray_len) * math.cos(a), cy + (r + 14 + ray_len) * math.sin(a)
        out.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" {W}/>')
    if face:
        e = r * 0.33
        out.append(f'<circle cx="{f(cx - e)}" cy="{f(cy - e * 0.4)}" r="{f(r * 0.08)}" fill="#000"/>')
        out.append(f'<circle cx="{f(cx + e)}" cy="{f(cy - e * 0.4)}" r="{f(r * 0.08)}" fill="#000"/>')
        out.append(f'<path d="M{f(cx - e)},{f(cy + e * 0.6)} Q{cx},{f(cy + e * 1.5)} {f(cx + e)},{f(cy + e * 0.6)}"/>')
    return "\n".join(out)


def cloud(x, y, s=1.0):
    """Cloud with its flat bottom-left corner at (x, y)."""
    def p(dx, dy):
        return f"{f(x + dx * s)},{f(y + dy * s)}"
    return (
        f'<path d="M{p(0, 0)} C{p(-30, 0)} {p(-30, -40)} {p(5, -42)} C{p(10, -80)} {p(70, -85)} {p(85, -50)} '
        f'C{p(105, -80)} {p(160, -70)} {p(150, -30)} C{p(180, -25)} {p(180, 0)} {p(150, 0)} Z" {W}/>'
    )


def scallop_circle(cx, cy, r, n, depth):
    """Closed wavy ring, e.g. a lion's mane or a flower."""
    d = []
    for i in range(n):
        a0 = math.radians(i * 360 / n)
        a1 = math.radians((i + 1) * 360 / n)
        am = (a0 + a1) / 2
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        qx, qy = cx + (r + depth) * 1.15 * math.cos(am), cy + (r + depth) * 1.15 * math.sin(am)
        if i == 0:
            d.append(f"M{f(x0)},{f(y0)}")
        d.append(f"Q{f(qx)},{f(qy)} {f(x1)},{f(y1)}")
    return f'<path d="{" ".join(d)} Z" {W}/>'


def grass(x, y, n=3, h=28, gap=12):
    d = []
    for i in range(n):
        bx = x + i * gap
        d.append(f"M{f(bx)},{f(y)} Q{f(bx - 4)},{f(y - h * 0.6)} {f(bx - 8 + i * 8)},{f(y - h)}")
    return f'<path d="{" ".join(d)}"/>'


def flower(cx, cy, r=22, petals=6, stem=None, attrs=W):
    out = []
    if stem:
        out.append(f'<path d="M{cx},{cy + r} Q{cx - 10},{f((cy + r + stem) / 2)} {cx},{stem}"/>')
        mid = (cy + r + stem) / 2
        out.append(f'<path d="M{cx - 3},{f(mid + 10)} Q{cx - 35},{f(mid - 5)} {cx - 40},{f(mid + 15)} Q{cx - 20},{f(mid + 25)} {cx - 3},{f(mid + 10)} Z" {W}/>')
    for i in range(petals):
        a = math.radians(i * 360 / petals)
        px, py = cx + r * math.cos(a), cy + r * math.sin(a)
        out.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="{f(r * 0.75)}" {attrs}/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{f(r * 0.7)}" {attrs}/>')
    return "\n".join(out)


def eye(cx, cy, r=12):
    """Friendly black eye with a white highlight."""
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#000"/>\n'
        f'<circle cx="{f(cx + r * 0.35)}" cy="{f(cy - r * 0.35)}" r="{f(r * 0.35)}" fill="#fff" stroke="none"/>'
    )
