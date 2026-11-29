import math
from lib import W, f, star, eye, cloud
from lib2 import *


# ---------- helpers ----------
def egg(cx, cy, rx, ry, cid, kind, rot=0):
    if kind == 0:
        pat = (f'<path d="{zigzag(cx - rx - 10, cx + rx + 10, cy - ry * .3, ry * .12, rx * .25)}"/>'
               f'<path d="{zigzag(cx - rx - 10, cx + rx + 10, cy + ry * .3, ry * .12, rx * .25)}"/>'
               f'<path d="M{cx - rx},{cy} H{cx + rx}"/>')
    elif kind == 1:
        pat = dots(cx - rx, cy - ry, cx + rx, cy + ry, rx * .55, f(rx * .13))
    elif kind == 2:
        pat = stripes(cx - rx, cy - ry, cx + rx, cy + ry, ry * .28, 0)
    else:
        pat = waves(cx - rx - 10, cy - ry * .5, cx + rx + 10, cy + ry * .6, ry * .35, ry * .08, rx * .7)
    return (f'<g transform="rotate({rot} {cx} {cy})"><clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" {W}/>{inside(cid, pat)}</g>')


def frosting(x0, x1, y, n, depth):
    step = (x1 - x0) / n
    d = [f"M{x0},{y - 16} H{x1} V{y}"]
    for i in range(n):
        xa, xb = x1 - i * step, x1 - (i + 1) * step
        dd = depth if i % 2 == 0 else depth * .45
        d.append(f"C{f(xa)},{f(y + dd)} {f(xb)},{f(y + dd)} {f(xb)},{y}")
    return f'<path d="{" ".join(d)} Z" {W}/>'


def flame(x, y, s=1.0):
    return (f'<path d="M{x},{f(y - 34 * s)} C{f(x + 16 * s)},{f(y - 14 * s)} {f(x + 14 * s)},{y} {x},{y} C{f(x - 14 * s)},{y} {f(x - 16 * s)},{f(y - 14 * s)} {x},{f(y - 34 * s)} Z" {W}/>'
            f'<path d="M{x},{f(y - 18 * s)} C{f(x + 6 * s)},{f(y - 8 * s)} {f(x + 5 * s)},{f(y - 3 * s)} {x},{f(y - 3 * s)} C{f(x - 5 * s)},{f(y - 3 * s)} {f(x - 6 * s)},{f(y - 8 * s)} {x},{f(y - 18 * s)} Z" {W} {D}/>')


def balloon(x, y, rx, ry, string_to):
    return (f'<path d="M{x},{y + ry} Q{x - 20},{f((y + ry + string_to[1]) / 2)} {string_to[0]},{string_to[1]}" {D}/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" {W}/><path d="M{x - 7},{y + ry + 10} L{x},{y + ry - 2} L{x + 7},{y + ry + 10} Z" {W}/>'
            f'<path d="M{f(x - rx * .55)},{f(y - ry * .3)} Q{f(x - rx * .5)},{f(y - ry * .65)} {f(x - rx * .2)},{f(y - ry * .75)}" {D}/>')


def bunting(x0, x1, y, sag, n):
    out = [f'<path d="M{x0},{y} Q{(x0 + x1) / 2},{y + sag * 2} {x1},{y}" {D}/>']
    for i in range(n):
        t0, t1 = (i + .1) / n, (i + .9) / n
        p = lambda t: (x0 + (x1 - x0) * t, y + 4 * sag * t * (1 - t))
        (ax, ay), (bx, by) = p(t0), p(t1)
        mx, my = p((t0 + t1) / 2)
        out.append(f'<path d="M{f(ax)},{f(ay)} L{f(bx)},{f(by)} L{f(mx)},{f(my + 40)} Z" {W}/>')
    return "".join(out)


def bow(cx, top, s=1.0):
    return (f'<path d="M{cx},{top} C{f(cx - 50 * s)},{f(top - 45 * s)} {f(cx - 62 * s)},{f(top + 8 * s)} {cx},{top} Z" {W}/>'
            f'<path d="M{cx},{top} C{f(cx + 50 * s)},{f(top - 45 * s)} {f(cx + 62 * s)},{f(top + 8 * s)} {cx},{top} Z" {W}/>'
            f'<circle cx="{cx}" cy="{top}" r="{f(9 * s)}" {W}/>')


def present(x, y, w, h, cid, pattern):
    lid = 26
    body = f'<clipPath id="{cid}"><rect x="{x}" y="{y + lid}" width="{w}" height="{h - lid}"/></clipPath><rect x="{x}" y="{y + lid}" width="{w}" height="{h - lid}" {W}/>'
    body += inside(cid, pattern)
    rb = max(w * .12, 14)
    return (body + f'<rect x="{f(x + w / 2 - rb / 2)}" y="{y + lid}" width="{f(rb)}" height="{h - lid}" {W}/>'
            f'<rect x="{x - 8}" y="{y}" width="{w + 16}" height="{lid}" {W}/>'
            f'<rect x="{f(x + w / 2 - rb / 2)}" y="{y}" width="{f(rb)}" height="{lid}" {W}/>' + bow(x + w / 2, y, min(w / 160, 1.2)))


def bat(x, y, s=1.0):
    p = lambda dx, dy: f"{f(x + dx * s)},{f(y + dy * s)}"
    return (f'<path d="M{p(-50, 0)} Q{p(-35, -25)} {p(-14, -10)} Q{p(-8, -26)} {p(0, -14)} Q{p(8, -26)} {p(14, -10)} Q{p(35, -25)} {p(50, 0)} '
            f'Q{p(36, -4)} {p(26, 6)} Q{p(16, -2)} {p(0, 12)} Q{p(-16, -2)} {p(-26, 6)} Q{p(-36, -4)} {p(-50, 0)} Z" {W}/>'
            f'<circle cx="{f(x - 5 * s)}" cy="{f(y - 4 * s)}" r="{f(2.5 * s)}" fill="#000"/><circle cx="{f(x + 5 * s)}" cy="{f(y - 4 * s)}" r="{f(2.5 * s)}" fill="#000"/>')


def candy(x, y, r, rot=0):
    return (f'<g transform="rotate({rot} {x} {y})"><path d="M{x - r},{y} L{f(x - r * 2)},{f(y - r * .8)} V{f(y + r * .8)} Z M{x + r},{y} L{f(x + r * 2)},{f(y - r * .8)} V{f(y + r * .8)} Z" {W}/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" {W}/><path d="M{f(x - r * .5)},{f(y - r * .8)} L{f(x + r * .5)},{f(y + r * .8)}" {D}/></g>')


def burst(cx, cy, r, n, style, cid):
    out = []
    if style == 0:
        d = " ".join(f"M{f(cx + r * .25 * math.cos(math.radians(a)))},{f(cy + r * .25 * math.sin(math.radians(a)))} L{f(cx + r * .85 * math.cos(math.radians(a)))},{f(cy + r * .85 * math.sin(math.radians(a)))}"
                     for a in range(0, 360, 360 // n))
        out.append(f'<path d="{d}"/>')
        out += [f'<circle cx="{f(cx + r * math.cos(math.radians(a)))}" cy="{f(cy + r * math.sin(math.radians(a)))}" r="{f(r * .08)}" {W}/>' for a in range(0, 360, 360 // n)]
        out.append(star(cx, cy, r * .18))
    elif style == 1:
        out += [f'<ellipse cx="{f(cx + r * .6 * math.cos(math.radians(a)))}" cy="{f(cy + r * .6 * math.sin(math.radians(a)))}" rx="{f(r * .32)}" ry="{f(r * .1)}" '
                f'transform="rotate({a} {f(cx + r * .6 * math.cos(math.radians(a)))} {f(cy + r * .6 * math.sin(math.radians(a)))})" {W}/>' for a in range(0, 360, 360 // n)]
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{f(r * .2)}" {W}/>')
        out += [sparkle(round(cx + r * 1.05 * math.cos(math.radians(a + 15)), 1), round(cy + r * 1.05 * math.sin(math.radians(a + 15)), 1), round(r * .09, 1)) for a in range(0, 360, 60)]
    else:
        for a in range(0, 360, 360 // n):
            ex, ey = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)) * .8 + r * .25
            out.append(f'<path d="M{cx},{cy} Q{f(cx + r * .8 * math.cos(math.radians(a)))},{f(cy + r * .8 * math.sin(math.radians(a)) - r * .2)} {f(ex)},{f(ey)}" {D}/>')
            out.append(star(ex, ey, r * .09))
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{f(r * .12)}" {W}/>')
    return "".join(out)


# ================= Snowman (portrait) =================
svg("holidays_snowman", 600, 800, f"""
{"".join(snowflake(x, y, r) for x, y, r in [(80, 80, 24), (520, 70, 22), (180, 180, 16), (450, 200, 18), (60, 300, 18), (550, 330, 16), (90, 520, 14), (520, 540, 14)])}
{"".join(f'<circle cx="{x}" cy="{y}" r="5" {W}/>' for x, y in [(300, 60), (140, 120), (400, 110), (250, 150), (40, 420), (570, 440), (150, 400), (480, 420)])}
{pine(80, 700, 190)}{pine(540, 710, 150)}
<path d="M0,690 Q300,660 600,690 V800 H0 Z" {W}/>
<path d="M60,740 Q120,725 180,740 M420,750 Q480,735 540,750" {D}/>
<!-- arms -->
<path d="M222,425 L110,345 M150,372 L120,330 M140,366 L100,372 M378,425 L490,340 M452,368 L470,325 M462,360 L505,365" stroke-width="9"/>
<path d="M222,425 L110,345 M150,372 L120,330 M140,366 L100,372 M378,425 L490,340 M452,368 L470,325 M462,360 L505,365" stroke="#fff" stroke-width="2"/>
<!-- body -->
<circle cx="300" cy="600" r="122" {W}/>
<circle cx="300" cy="432" r="92" {W}/>
<circle cx="300" cy="295" r="70" {W}/>
{"".join(f'<circle cx="300" cy="{y}" r="10" fill="#000"/>' for y in (410, 450, 560, 610))}
<!-- scarf -->
<path d="M330,368 L348,478 L388,470 L362,362 Z" {W}/>
<path d="M336,400 L370,394 M341,430 L377,424 M345,458 L383,452" {D}/>
<path d="M350,478 L346,494 M362,476 L360,492 M374,474 L374,490 M386,471 L388,487" {D}/>
<path d="M230,345 Q300,378 370,345 L374,374 Q300,408 226,374 Z" {W}/>
<path d="M260,358 L256,388 M300,366 V398 M340,358 L344,388" {D}/>
<!-- face -->
<circle cx="275" cy="282" r="8" fill="#000"/><circle cx="325" cy="282" r="8" fill="#000"/>
<path d="M300,300 L358,314 L300,322 Z" {W}/><path d="M318,306 L322,317 M336,309 L339,318" {D}/>
{"".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#000"/>' for x, y in [(268, 330), (284, 338), (300, 341), (316, 338), (332, 330)])}
<!-- hat -->
<rect x="246" y="140" width="108" height="98" rx="6" {W}/>
<rect x="246" y="206" width="108" height="22" {W}/>
<ellipse cx="300" cy="238" rx="84" ry="16" {W}/>
{leaf(330, 214, 30, -20, width=.45, veins=1)}{leaf(330, 214, 30, -100, width=.45, veins=1)}
<circle cx="326" cy="218" r="7" {W}/><circle cx="338" cy="222" r="7" {W}/>
""", "Snowman")

# ================= Easter bunny (portrait) =================
svg("holidays_easter_bunny", 600, 800, f"""
{fancy_sun(510, 80, 30)}{cloud(50, 110, .55)}
<path d="M0,690 Q300,670 600,690"/>
{grass_band(0, 600, 740, 12, 26, 3)}
{egg(80, 700, 30, 38, "e1", 1, -15)}{egg(530, 705, 28, 36, "e2", 2, 12)}{egg(460, 760, 24, 30, "e3", 3, -8)}
{stem_flower(40, 790, 120, 26, "tulip")}{stem_flower(560, 790, 140, 28, "daisy", -1)}{stem_flower(150, 790, 70, 20, "round")}
<!-- ears -->
<ellipse cx="250" cy="130" rx="34" ry="100" transform="rotate(-12 250 130)" {W}/>
<ellipse cx="250" cy="140" rx="18" ry="70" transform="rotate(-12 250 140)" {D}/>
<ellipse cx="350" cy="130" rx="34" ry="100" transform="rotate(12 350 130)" {W}/>
<ellipse cx="350" cy="140" rx="18" ry="70" transform="rotate(12 350 140)" {D}/>
<!-- body -->
<ellipse cx="300" cy="490" rx="125" ry="145" {W}/>
<ellipse cx="238" cy="640" rx="58" ry="26" {W}/><ellipse cx="362" cy="640" rx="58" ry="26" {W}/>
<path d="M212,640 V652 M232,642 V656 M384,642 V656 M404,640 V652" {D}/>
<!-- head -->
<circle cx="300" cy="275" r="88" {W}/>
{eye(268, 262, 12)}{eye(332, 262, 12)}
<path d="M288,295 Q300,288 312,295 Q312,306 300,310 Q288,306 288,295 Z" {W}/>
<path d="M300,310 V322 M300,322 Q288,336 276,326 M300,322 Q312,336 324,326"/>
<rect x="290" y="324" width="20" height="16" rx="3" {W} {D}/><path d="M300,324 V340" {D}/>
<path d="M240,300 L196,292 M240,312 L196,318 M360,300 L404,292 M360,312 L404,318" {D}/>
<circle cx="245" cy="320" r="13" {D}/><circle cx="355" cy="320" r="13" {D}/>
<!-- egg in paws -->
{egg(300, 520, 90, 110, "big", 0)}
<circle cx="212" cy="520" r="26" {W}/><circle cx="388" cy="520" r="26" {W}/>
<path d="M200,510 H214 M200,524 H214 M386,510 H400 M386,524 H400" {D}/>
""", "Easter bunny")

# ================= Easter eggs (landscape) =================
basket = "M180,360 H560 L520,520 H220 Z"
svg("holidays_easter_eggs", 800, 600, f"""
{fancy_sun(720, 70, 30)}{cloud(60, 100, .55)}{bird(330, 60)}{bird(360, 80, .7)}
<path d="M0,520 Q400,505 800,520"/>
<path d="M190,362 C190,150 550,150 550,362" stroke-width="24"/><path d="M190,362 C190,150 550,150 550,362" stroke="#fff" stroke-width="14"/>
{egg(230, 320, 44, 56, "a", 1, -15)}{egg(310, 300, 46, 60, "b", 0, -5)}{egg(400, 296, 48, 62, "c", 3, 5)}{egg(490, 316, 44, 56, "d", 2, 15)}
{egg(270, 345, 40, 50, "e", 2, 10)}{egg(450, 345, 40, 50, "g", 1, -10)}{egg(360, 350, 42, 50, "h", 0, 0)}
<clipPath id="bask"><path d="{basket}"/></clipPath>
<path d="{basket}" {W}/>
{inside("bask", stripes(170, 360, 570, 520, 20, 45) + stripes(170, 360, 570, 520, 20, 135))}
<rect x="170" y="350" width="400" height="26" rx="8" {W}/>
<!-- chick -->
<circle cx="670" cy="440" r="46" {W}/>
{eye(655, 430, 7)}{eye(688, 430, 7)}
<path d="M664,446 L672,460 L680,446 Z" {W} {D}/>
<path d="M622,450 Q605,430 612,415 M718,450 Q735,430 728,415" />
<path d="M640,400 L650,410 L660,396 L670,410 L680,396 L690,410 L700,400 L692,385 Q670,372 648,385 Z" {W}/>
<path d="M610,470 C610,545 730,545 730,470 L715,452 L700,470 L685,452 L670,470 L655,452 L640,470 L625,452 Z" {W}/>
<path d="M650,495 L662,510 L674,497" {D}/>
{grass_band(0, 800, 600, 14, 26, 8)}
{stem_flower(70, 600, 100, 26, "tulip")}{stem_flower(110, 600, 70, 20, "daisy")}{stem_flower(760, 600, 80, 22, "round", -1)}
{egg(150, 555, 24, 30, "s1", 3, 20)}{egg(590, 560, 22, 28, "s2", 1, -20)}
""", "Easter eggs")

# ================= Jack-o'-lantern (landscape) =================
pump = "M190,385 C190,225 610,225 610,385 C610,525 500,545 400,545 C300,545 190,525 190,385 Z"
small = lambda cx, cy, r, cid: (f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{f(r * .75)}"/></clipPath>'
                                f'<path d="M{cx - 4},{f(cy - r * .7)} Q{cx},{f(cy - r * 1.1)} {cx + 10},{f(cy - r * 1.05)} L{cx + 6},{f(cy - r * .7)} Z" {W}/>'
                                f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{f(r * .75)}" {W}/>'
                                + inside(cid, "".join(f'<path d="M{f(cx + d * .5)},{f(cy - r)} C{f(cx + d)},{f(cy - r * .3)} {f(cx + d)},{f(cy + r * .3)} {f(cx + d * .5)},{f(cy + r)}"/>' for d in (-r * .6, 0, r * .6))))
svg("holidays_jack_o_lantern", 800, 600, f"""
{moon(110, 100, 60)}
{"".join(star(x, y, r) for x, y, r in [(260, 60, 16), (520, 50, 14), (740, 90, 18), (40, 250, 12), (760, 260, 12)])}
{bat(390, 90, 1.1)}{bat(600, 150, .9)}{bat(250, 180, .7)}
<!-- fence -->
<rect x="0" y="380" width="800" height="16" {W}/><rect x="0" y="440" width="800" height="16" {W}/>
{"".join(f'<path d="M{x},530 V360 L{x + 18},340 L{x + 36},360 V530 Z" {W}/>' for x in range(10, 800, 70))}
<path d="M0,520 Q400,505 800,520 V600 H0 Z" {W}/>
{grass_band(0, 800, 600, 14, 22, 5)}
<!-- pumpkin -->
<path d="M390,250 C385,215 395,195 420,188 L428,202 C410,208 406,222 410,250 Z" {W}/>
{leaf(418, 212, 70, -25, veins=3)}
<path d="M428,200 C455,170 490,195 470,212 C455,222 448,205 462,200" {D}/>
<clipPath id="pump"><path d="{pump}"/></clipPath>
<path d="{pump}" {W}/>
{inside("pump", "".join(f'<path d="M{400 + d * .5},235 C{400 + d * 1.05},300 {400 + d * 1.05},470 {400 + d * .5},550"/>' for d in (-260, -140, 0, 140, 260)))}
<path d="M285,345 L325,282 L365,345 Z" {W}/><path d="M435,345 L475,282 L515,345 Z" {W}/>
<path d="M385,385 L400,360 L415,385 Z" {W}/>
<path d="M280,410 Q400,455 520,410 Q400,530 280,410 Z" {W}/>
<rect x="350" y="424" width="26" height="24" {W}/><rect x="426" y="424" width="26" height="24" {W}/>
{small(110, 500, 60, "p1")}{small(690, 505, 56, "p2")}
{candy(240, 565, 14, 20)}{candy(560, 575, 14, -15)}{candy(760, 570, 12, 10)}
""", "Jack-o'-lantern")

# ================= Birthday cake (portrait) =================
svg("holidays_birthday_cake", 600, 800, f"""
{bunting(0, 600, 30, 30, 8)}
{balloon(80, 200, 50, 62, (110, 470))}{balloon(520, 230, 48, 60, (490, 480))}{balloon(150, 330, 36, 46, (130, 520))}
{"".join(f'<rect x="{x}" y="{y}" width="12" height="12" transform="rotate({a} {x + 6} {y + 6})" {W} {D}/>' for x, y, a in [(260, 120, 20), (360, 150, 45), (440, 360, 10), (60, 600, 30), (540, 620, 60), (300, 90, 70)])}
{"".join(f'<circle cx="{x}" cy="{y}" r="7" {W} {D}/>' for x, y in [(220, 180), (400, 110), (470, 330), (40, 420), (560, 420), (520, 700)])}
<ellipse cx="300" cy="705" rx="250" ry="34" {W}/><ellipse cx="300" cy="700" rx="200" ry="20" {D}/>
<!-- bottom tier -->
<clipPath id="t1"><rect x="110" y="545" width="380" height="150" rx="10"/></clipPath>
<rect x="110" y="545" width="380" height="150" rx="10" {W}/>
<g clip-path="url(#t1)">{"".join(f'<circle cx="{x}" cy="640" r="12" {W}/>' for x in range(140, 480, 50))}{"".join(f'<circle cx="{x}" cy="670" r="7" {W}/>' for x in range(165, 460, 50))}</g>
{frosting(110, 490, 560, 10, 34)}
<!-- middle tier -->
<clipPath id="t2"><rect x="160" y="430" width="280" height="118" rx="8"/></clipPath>
<rect x="160" y="430" width="280" height="118" rx="8" {W}/>
{inside("t2", stripes(150, 470, 450, 548, 22, 60))}
{frosting(160, 440, 445, 8, 26)}
<!-- top tier -->
<rect x="210" y="330" width="180" height="102" rx="8" {W}/>
{heart(255, 395, 14)}{heart(300, 395, 14)}{heart(345, 395, 14)}
{frosting(210, 390, 345, 6, 20)}
<!-- candles -->
{"".join(f'<clipPath id="c{x}"><rect x="{x - 9}" y="262" width="18" height="70"/></clipPath><rect x="{x - 9}" y="262" width="18" height="70" rx="3" {W}/>' + inside(f"c{x}", stripes(x - 9, 262, x + 9, 332, 12, 45)) + flame(x, 256) for x in (240, 270, 300, 330, 360))}
{"".join(f'<path d="M{x},262 V252" {D}/>' for x in (240, 270, 300, 330, 360))}
""", "Birthday cake")

# ================= Presents (landscape) =================
svg("holidays_presents", 800, 600, f"""
{bunting(0, 800, 30, 26, 10)}
{balloon(90, 170, 46, 58, (110, 420))}{balloon(710, 160, 46, 58, (690, 420))}
{"".join(f'<rect x="{x}" y="{y}" width="12" height="12" transform="rotate({a} {x + 6} {y + 6})" {W} {D}/>' for x, y, a in [(250, 120, 20), (560, 110, 45), (420, 90, 10), (180, 300, 30), (620, 280, 60)])}
{"".join(sparkle(x, y, r) for x, y, r in [(330, 130, 12), (500, 160, 10), (230, 220, 10), (600, 210, 12)])}
<path d="M0,540 H800"/>
<path d="M0,570 H800 M120,540 V570 M330,570 V600 M520,540 V570 M700,570 V600" {D}/>
{present(110, 440, 130, 100, "pd", f'<path d="{zigzag(100, 250, 485, 10, 18)} {zigzag(100, 250, 515, 10, 18)}"/>')}
{present(230, 330, 240, 210, "pa", dots(230, 360, 470, 540, 38, 9))}
{present(270, 210, 160, 120, "pc", "".join(star(x, y, 10) for x, y in [(290, 260), (330, 300), (380, 255), (410, 305), (300, 320)]))}
{present(480, 400, 170, 140, "pb", stripes(480, 426, 650, 540, 22, 45))}
{present(662, 478, 90, 62, "pe", "")}
""", "Presents")

# ================= Advent wreath (landscape) =================
def branch_at(a, length=60):
    r = math.radians(a)
    x, y = 400 + 280 * math.cos(r), 430 + 90 * math.sin(r)
    return leaf(x, y, length, a + 90 + (25 if int(a) % 24 else -25), width=.28, veins=4)


def candle(x, base, h, lit, cid):
    top = base - h
    out = (f'<clipPath id="{cid}"><rect x="{x - 24}" y="{top}" width="48" height="{h}"/></clipPath>'
           f'<rect x="{x - 24}" y="{top}" width="48" height="{h}" rx="5" {W}/>'
           f'{inside(cid, "".join(star(x, y, 9) for y in range(top + 40, base, 50)))}'
           f'<path d="M{x - 24},{top + 8} Q{x - 14},{top + 30} {x - 6},{top + 8}" {W} {D}/>'
           f'<path d="M{x},{top} V{top - 10}" {D}/>')
    return out + (flame(x, top - 6, 1.2) if lit else "")


svg("holidays_advent_wreath", 800, 600, f"""
{"".join(star(x, y, r) for x, y, r in [(80, 80, 24), (720, 70, 22), (250, 60, 14), (560, 50, 16), (400, 120, 12)])}
{"".join(sparkle(x, y, r) for x, y, r in [(160, 180, 12), (640, 180, 12), (330, 40, 10), (480, 90, 10)])}
<path d="M0,540 H800"/>
<ellipse cx="400" cy="440" rx="330" ry="110" {W}/>
<ellipse cx="400" cy="430" rx="280" ry="90" {W}/>
<ellipse cx="400" cy="430" rx="220" ry="58" {W}/>
{"".join(branch_at(a, 75) for a in range(180, 360, 8))}
{candle(250, 362, 120, True, "k1")}{candle(550, 362, 120, True, "k2")}
{"".join(branch_at(a, 75) for a in range(0, 180, 8))}
{candle(300, 505, 130, False, "k3")}{candle(500, 505, 130, False, "k4")}
{"".join(f'<circle cx="{x}" cy="{y}" r="16" {W}/><rect x="{x - 5}" y="{y - 22}" width="10" height="7" {W} {D}/>' for x, y in [(160, 470), (400, 512), (640, 470), (210, 400), (590, 400)])}
{bow(400, 500, 1)}
""", "Advent wreath")

# ================= St. Martin lantern (portrait) =================
houses = [(0, 110, 650), (100, 120, 610), (210, 100, 660), (300, 130, 620), (420, 90, 650), (500, 110, 600)]
house_svg = "".join(f'<rect x="{x}" y="{t}" width="{w}" height="{800 - t}" {W}/><path d="M{x - 6},{t} L{x + w / 2},{t - 50} L{x + w + 6},{t} Z" {W}/>'
                    + "".join(f'<rect x="{wx}" y="{wy}" width="24" height="30" {W} {D}/>' for wx in range(x + 18, x + w - 30, 44) for wy in range(t + 30, 780, 60))
                    for x, w, t in houses)
lantern_body = "M200,240 C110,250 110,420 200,430 H460 C550,420 550,250 460,240 Z"
svg("holidays_lantern", 600, 800, f"""
{moon(520, 90, 46)}
{"".join(star(x, y, r) for x, y, r in [(60, 60, 18), (300, 40, 14), (420, 140, 12), (40, 300, 14), (560, 330, 14), (120, 440, 12)])}
{house_svg}
<!-- sticks -->
<path d="M0,790 L150,110 Q160,88 190,92 L330,112 M560,800 L470,470 M140,800 L130,520"/>
<path d="M330,112 V150" {D}/>
<!-- big lantern -->
<path d="M330,150 L230,240 M330,150 L430,240" {D}/>
<clipPath id="lan"><path d="{lantern_body}"/></clipPath>
<path d="{lantern_body}" {W}/>
{inside("lan", "".join(f'<path d="M120,{y} Q330,{y + 18} 540,{y}"/>' for y in range(270, 430, 30)))}
<ellipse cx="330" cy="240" rx="135" ry="16" {W}/><ellipse cx="330" cy="430" rx="135" ry="16" {W}/>
{star(260, 330, 26)}{moon(400, 335, 30)}
<!-- small lanterns -->
<path d="M470,470 L478,480 V500" {D}/>
<path d="M478,500 L448,520 M478,500 L508,520" {D}/>
<rect x="436" y="520" width="84" height="100" rx="12" {W}/>
<clipPath id="sl"><rect x="436" y="520" width="84" height="100" rx="12"/></clipPath>
{inside("sl", stripes(436, 520, 520, 620, 18, 90))}
<rect x="430" y="512" width="96" height="14" rx="6" {W}/><rect x="430" y="614" width="96" height="14" rx="6" {W}/>
<path d="M130,520 L140,530 V545" {D}/>
{star(140, 600, 56)}
<circle cx="140" cy="604" r="14" {W}/>
""", "Lantern")

# ================= Fireworks (landscape) =================
buildings = [(0, 110, 430), (100, 90, 470), (180, 120, 400), (420, 110, 420), (520, 100, 460), (610, 90, 390), (690, 110, 450)]
bld = "".join(f'<rect x="{x}" y="{t}" width="{w}" height="{600 - t}" {W}/>'
              + "".join(f'<rect x="{wx}" y="{wy}" width="18" height="24" {W} {D}/>' for wx in range(x + 14, x + w - 24, 32) for wy in range(t + 20, 580, 44))
              for x, w, t in buildings)
svg("holidays_fireworks", 800, 600, f"""
{moon(60, 60, 34)}
{"".join(star(x, y, r) for x, y, r in [(220, 40, 12), (560, 30, 14), (760, 200, 12), (340, 300, 10)])}
{burst(200, 150, 100, 16, 0, "b1")}
{burst(560, 160, 110, 12, 1, "b2")}
{burst(400, 260, 80, 12, 2, "b3")}
{burst(720, 320, 50, 12, 0, "b4")}
<path d="M300,400 Q305,350 300,330 M640,390 Q650,330 640,300" {D}/>
{bld}
<!-- clock tower -->
<rect x="320" y="250" width="100" height="350" {W}/>
<path d="M310,250 L370,170 L430,250 Z" {W}/>
<circle cx="370" cy="320" r="38" {W}/><circle cx="370" cy="320" r="30" {D}/>
<path d="M370,320 V294 M370,320 V300" stroke-width="6"/>
{"".join(f'<path d="M{f(370 + 26 * math.cos(math.radians(a)))},{f(320 + 26 * math.sin(math.radians(a)))} L{f(370 + 30 * math.cos(math.radians(a)))},{f(320 + 30 * math.sin(math.radians(a)))}" {D}/>' for a in range(0, 360, 30))}
<path d="{arch(350, 520, 40, 80)}" {W}/>
<rect x="338" y="400" width="24" height="34" {W} {D}/><rect x="378" y="400" width="24" height="34" {W} {D}/>
{flag(370, 170, 36)}
""", "Fireworks")
