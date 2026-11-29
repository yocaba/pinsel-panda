import math
from lib import W, f, star, eye, cloud
from lib2 import *


# ---------- helpers ----------
def petal(cx, cy, r, length, ang, w):
    return (f'<g transform="translate({f(cx)},{f(cy)}) rotate({f(ang)})">'
            f'<path d="M{r - 6},0 C{f(r + length * .3)},{-w} {f(r + length * .8)},{f(-w * .5)} {r + length},0 '
            f'C{f(r + length * .8)},{f(w * .5)} {f(r + length * .3)},{w} {r - 6},0 Z" {W}/></g>')


def sunflower(cx, cy, r, cid, n=16):
    out = [petal(cx, cy, r, r * .9, i * 360 / n + 180 / n, r * .26) for i in range(n)]
    out += [petal(cx, cy, r, r * 1.05, i * 360 / n, r * .3) for i in range(n)]
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" {W}/>')
    out.append(f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{f(r * .8)}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{f(r * .8)}" {D}/>')
    gap = max(r / 6, 8)
    out.append(inside(cid, stripes(cx - r, cy - r, cx + r, cy + r, gap, 45) + stripes(cx - r, cy - r, cx + r, cy + r, gap, 135)))
    return "".join(out)


def lily_pad(cx, cy, rx, ry, notch=-60):
    a1, a2 = math.radians(notch - 16), math.radians(notch + 16)
    d = (f"M{cx},{cy} L{f(cx + rx * math.cos(a2))},{f(cy + ry * math.sin(a2))} "
         f"A{rx},{ry} 0 1,1 {f(cx + rx * math.cos(a1))},{f(cy + ry * math.sin(a1))} Z")
    veins = " ".join(f"M{cx},{cy} L{f(cx + rx * .8 * math.cos(math.radians(a)))},{f(cy + ry * .8 * math.sin(math.radians(a)))}" for a in range(notch + 50, notch + 330, 50))
    return f'<path d="{d}" {W}/><path d="{veins}" {D}/>'


def acorn(x, y, s=1.0):
    return (f'<ellipse cx="{x}" cy="{f(y + 8 * s)}" rx="{f(13 * s)}" ry="{f(16 * s)}" {W}/>'
            f'<path d="M{f(x - 17 * s)},{f(y + 2 * s)} Q{x},{f(y - 22 * s)} {f(x + 17 * s)},{f(y + 2 * s)} Z" {W}/>'
            f'<path d="M{x},{f(y - 10 * s)} L{f(x + 4 * s)},{f(y - 20 * s)}" {D}/>')


def big_clipped_leaf(x, y, length, angle, width, veins, cid):
    w = length * width
    body = (f"M0,0 C{f(length * 0.3)},{f(-w)} {f(length * 0.8)},{f(-w * 0.8)} {length},0 "
            f"C{f(length * 0.8)},{f(w * 0.8)} {f(length * 0.3)},{f(w)} 0,0 Z")
    v = [f"M0,0 L{f(length * 0.95)},0"]
    for i in range(1, veins + 1):
        t = length * i / (veins + 1)
        v.append(f"M{f(t)},0 L{f(t + length * 0.15)},{f(-w)} M{f(t)},0 L{f(t + length * 0.15)},{f(w)}")
    return (f'<g transform="translate({f(x)},{f(y)}) rotate({angle})"><clipPath id="{cid}"><path d="{body}"/></clipPath>'
            f'<path d="{body}" {W}/><g clip-path="url(#{cid})"><path d="{" ".join(v)}" {D}/></g></g>')


# ================= Apple tree (portrait) =================
svg("nature_apple_tree", 600, 800, f"""
{sky(600, sun=(520, 70), clouds=((40, 110, .5),), birds=((230, 60),))}
<path d="M0,700 Q300,680 600,700"/>
<path d="M392,440 V600 M452,440 V600" {D}/>
{tree(300, 705, 560, 6)}
{"".join(apple(x, y, 20) for x, y in [(200, 230), (300, 180), (410, 250), (240, 360), (360, 390), (160, 320), (450, 340), (310, 290), (230, 160), (400, 160)])}
<rect x="372" y="598" width="100" height="16" rx="5" {W}/>
{apple(230, 690, 15)}{apple(520, 705, 16)}
<!-- basket -->
{apple(92, 628, 18)}{apple(132, 620, 18)}{apple(172, 628, 18)}
<path d="M70,628 Q130,560 190,628" stroke-width="4"/>
<clipPath id="bask"><path d="M62,640 H198 L184,705 H76 Z"/></clipPath>
<path d="M62,640 H198 L184,705 H76 Z" {W}/>
{inside("bask", stripes(60, 640, 200, 705, 14, 45) + stripes(60, 640, 200, 705, 14, 135))}
<rect x="56" y="634" width="148" height="14" rx="5" {W}/>
{grass_band(0, 600, 760, 12, 26, 3)}
{stem_flower(40, 795, 80, 20, "tulip")}{stem_flower(560, 795, 90, 22, "daisy", -1)}{stem_flower(300, 795, 50, 16, "round")}
""", "Apple tree")

# ================= Sunflower (portrait) =================
pickets = "".join(f'<path d="M{x},700 V590 L{x + 20},568 L{x + 40},590 V700 Z" {W}/>' for x in range(5, 600, 52))
svg("nature_sunflower", 600, 800, f"""
{cloud(50, 110, .55)}{cloud(420, 70, .45)}{bird(260, 80)}{bird(290, 100, .7)}
<path d="M90,700 V520 M510,700 V540" stroke-width="14"/><path d="M90,700 V520 M510,700 V540" stroke="#fff" stroke-width="4"/>
{sunflower(90, 470, 40, "s1", 14)}{sunflower(510, 490, 36, "s2", 14)}
<rect x="0" y="610" width="600" height="18" {W}/><rect x="0" y="660" width="600" height="18" {W}/>
{pickets}
{limb("M300,800 C290,660 320,520 300,360", 28)}
{leaf(302, 610, 170, -25, width=.42, veins=4)}{leaf(298, 520, 150, -155, width=.42, veins=4)}{leaf(300, 700, 120, -150, width=.4, veins=3)}
{sunflower(300, 290, 92, "big", 16)}
<!-- ladybug on leaf -->
<circle cx="405" cy="560" r="10" {W}/>
<circle cx="420" cy="572" r="17" {W}/><path d="M412,558 L428,586" {D}/>
<circle cx="415" cy="575" r="3" fill="#000"/><circle cx="426" cy="568" r="3" fill="#000"/>
{grass_band(0, 600, 800, 12, 30, 9)}
""", "Sunflower")

# ================= Rainbow (landscape) =================
bands = "".join(f'<path d="M{400 - r},500 A{r},{r} 0 0,1 {400 + r},500" {W}/>' for r in (340, 310, 280, 250, 220, 190))
svg("nature_rainbow", 800, 600, f"""
{fancy_sun(90, 85, 34)}
{cloud(560, 125, .7)}
{drop(585, 170, 14)}{drop(625, 200, 14)}{drop(660, 165, 14)}{drop(700, 195, 14)}{drop(610, 240, 12)}
{bands}
{bird(380, 400)}{bird(415, 420, .7)}
<path d="M0,520 Q200,470 400,505 Q600,545 800,495 V600 H0 Z" {W}/>
{tree(400, 515, 150, 5, apples=3)}
{cloud(20, 520, 1.5)}{cloud(540, 520, 1.5)}
{grass_band(0, 800, 590, 14, 24, 12)}
{stem_flower(160, 600, 60, 18, "daisy")}{stem_flower(300, 600, 50, 16, "tulip")}{stem_flower(520, 600, 55, 18, "round")}{stem_flower(660, 600, 65, 20, "daisy", -1)}
""", "Rainbow")

# ================= Ladybug (landscape) =================
svg("nature_ladybug", 800, 600, f"""
{fancy_sun(720, 70, 30)}{cloud(60, 90, .5)}
{stem_flower(90, 600, 200, 40, "daisy")}{stem_flower(700, 600, 170, 34, "tulip", -1)}
{big_clipped_leaf(60, 470, 700, -14, .36, 6, "bl")}
{drop(640, 290, 14)}{drop(220, 470, 12)}
<!-- legs and antennae -->
<path d="M300,280 L262,262 M290,340 L250,345 M300,400 L262,425 M500,280 L538,262 M510,340 L550,345 M500,400 L538,425"/>
<path d="M382,150 C370,110 345,100 330,108 M418,150 C430,110 455,100 470,108"/>
<circle cx="327" cy="108" r="10" {W}/><circle cx="473" cy="108" r="10" {W}/>
<!-- head -->
<circle cx="400" cy="200" r="66" {W}/>
<!-- body -->
<clipPath id="lb"><circle cx="400" cy="330" r="125"/></clipPath>
<circle cx="400" cy="330" r="125" {W}/>
<g clip-path="url(#lb)">{"".join(f'<circle cx="{x}" cy="{y}" r="{r}" {W}/>' for x, y, r in [(340, 270, 24), (460, 270, 24), (325, 350, 28), (475, 350, 28), (360, 420, 20), (440, 420, 20), (290, 300, 14), (510, 300, 14)])}</g>
<path d="M400,205 V455"/>
<path d="M300,250 Q400,200 500,250" {D}/>
{eye(378, 168, 11)}{eye(422, 168, 11)}
<path d="M384,188 Q400,198 416,188" {D}/>
<circle cx="360" cy="185" r="8" {D}/><circle cx="440" cy="185" r="8" {D}/>
{grass_band(0, 800, 600, 14, 26, 4)}
""", "Ladybug")

# ================= Bee (landscape) =================
hive = "".join(f'<ellipse cx="240" cy="{y}" rx="{rx}" ry="{ry}" {W}/>' for y, rx, ry in [(326, 74, 20), (290, 96, 26), (250, 100, 26), (210, 88, 24), (174, 66, 20), (146, 40, 16)])
svg("nature_bee", 800, 600, f"""
{fancy_sun(720, 70, 30)}{cloud(480, 90, .5)}
{limb("M0,85 Q200,60 400,105", 30)}
{leaf(330, 92, 90, -60, veins=2)}{leaf(120, 72, 80, -120, veins=2)}{leaf(370, 102, 70, 30, veins=2)}
<path d="M240,80 V132"/>
{hive}
<ellipse cx="240" cy="300" rx="20" ry="13" fill="#000"/>
<path d="M190,340 C195,365 205,368 208,352 C212,370 225,372 228,350" {W} {D}/>
<path d="{" ".join(f"M{f(x)},{f(y)} h.1" for x, y in [(285 + i * 18, 330 - 18 * math.sin(i / 2.2)) for i in range(7)])}" stroke-width="7"/>
<!-- bee -->
<ellipse cx="505" cy="205" rx="44" ry="72" transform="rotate(-25 505 205)" {W}/>
<ellipse cx="505" cy="210" rx="26" ry="46" transform="rotate(-25 505 210)" {D}/>
<ellipse cx="565" cy="205" rx="40" ry="64" transform="rotate(25 565 205)" {W}/>
<ellipse cx="565" cy="210" rx="24" ry="40" transform="rotate(25 565 210)" {D}/>
<path d="M480,355 L470,380 M520,360 L515,388 M565,355 L572,382" />
<path d="M612,290 L645,298 L612,310 Z" {W}/>
<clipPath id="bee"><ellipse cx="525" cy="295" rx="95" ry="68"/></clipPath>
<ellipse cx="525" cy="295" rx="95" ry="68" {W}/>
<g clip-path="url(#bee)"><path d="M470,220 Q490,295 470,370 L505,370 Q525,295 505,220 Z M545,220 Q565,295 545,370 L580,370 Q600,295 580,220 Z" {W}/></g>
<path d="M410,225 C400,185 385,170 368,172 M440,220 C445,180 460,165 478,168"/>
<circle cx="366" cy="172" r="10" {W}/><circle cx="480" cy="168" r="10" {W}/>
<circle cx="425" cy="280" r="58" {W}/>
{eye(405, 270, 11)}{eye(445, 270, 11)}
<path d="M408,298 Q425,312 442,298" />
<circle cx="390" cy="295" r="9" {D}/><circle cx="460" cy="295" r="9" {D}/>
<!-- flowers -->
<path d="M0,560 Q400,540 800,560"/>
{stem_flower(100, 600, 170, 44, "daisy")}{stem_flower(330, 600, 120, 30, "round")}{stem_flower(560, 600, 150, 34, "tulip", -1)}{stem_flower(720, 600, 110, 32, "daisy")}
{grass_band(0, 800, 600, 14, 26, 6)}
""", "Bee")

# ================= Hedgehog (landscape) =================
pts = []
N = 26
for i in range(N + 1):
    a = math.radians(165 + (330 - 165) * i / N)
    rr = 1.13 if i % 2 else 1.0
    pts.append(f"{f(400 + 190 * rr * math.cos(a))},{f(410 + 135 * rr * math.sin(a))}")
spines = f"M215,445 L{' L'.join(pts)} L565,455 Q400,485 215,445 Z"
chevrons = []
for ring, n0 in ((.78, 0), (.56, 1)):
    for i in range(n0, 14, 2):
        a = math.radians(175 + 150 * i / 13)
        x, y = 400 + 190 * ring * math.cos(a), 410 + 135 * ring * math.sin(a)
        ox, oy = math.cos(a) * 14, math.sin(a) * 14
        chevrons.append(f"M{f(x - oy * .6)},{f(y + ox * .6)} L{f(x + ox)},{f(y + oy)} L{f(x + oy * .6)},{f(y - ox * .6)}")
svg("nature_hedgehog", 800, 600, f"""
<!-- tree -->
<path d="M30,0 C40,150 30,350 15,480 H150 C130,350 120,150 130,0 Z" {W}/>
<path d="M60,60 Q70,120 62,180 M100,220 Q110,280 100,340 M55,300 Q60,360 50,420" {D}/>
<ellipse cx="82" cy="250" rx="18" ry="26" fill="#000"/>
{cloud(300, 90, .55)}{fancy_sun(720, 70, 30)}
<path d="M0,470 Q400,450 800,470 V600 H0 Z" {W}/>
{"".join(leaf(x, y, 60, a, width=.45, veins=2) for x, y, a in [(180, 540, -20), (520, 560, 200), (640, 520, -150), (280, 580, 10), (720, 580, -40), (60, 560, 30)])}
{acorn(600, 470)}{acorn(240, 520, .9)}{acorn(760, 520)}
{small_mush(745, 482, 60, 42)}{small_mush(178, 484, 36, 24)}
<!-- hedgehog -->
<ellipse cx="300" cy="474" rx="26" ry="12" {W}/><ellipse cx="360" cy="482" rx="26" ry="12" {W}/><ellipse cx="490" cy="480" rx="26" ry="12" {W}/>
<path d="{spines}" {W}/>
<path d="{" ".join(chevrons)}" {D}/>
{apple(360, 268, 30)}
{leaf(300, 300, 50, -130, width=.45, veins=2)}
<circle cx="518" cy="322" r="18" {W}/><circle cx="518" cy="322" r="9" {D}/>
<path d="M490,320 C560,310 610,350 655,395 C668,408 662,425 645,425 C600,440 540,465 490,452 C468,410 468,350 490,320 Z" {W}/>
<circle cx="660" cy="404" r="12" fill="#000"/>
{eye(568, 366, 10)}
<path d="M598,418 Q618,430 640,420" />
<circle cx="560" cy="400" r="12" {D}/>
{grass_band(0, 800, 600, 14, 24, 7)}
""", "Hedgehog")

# ================= Waterfall (landscape) =================
fall = "M285,135 Q390,118 490,140 L482,430 H298 Z"
svg("nature_waterfall", 800, 600, f"""
{fancy_sun(400, 55, 26)}{cloud(170, 60, .45)}{cloud(560, 50, .4)}
{pine(60, 128, 120)}{pine(140, 115, 90)}{pine(220, 125, 70)}{pine(690, 112, 120)}{pine(760, 118, 90)}
<path d="M0,125 L150,108 L285,135 L300,440 H0 Z" {W}/>
<path d="M800,115 L640,95 L490,140 L478,440 H800 Z" {W}/>
<path d="M60,200 L90,240 L70,290 M190,180 L220,230 M120,330 L160,370 L150,410 M240,260 L265,300 M600,190 L570,240 L590,280 M700,250 L740,300 M560,330 L600,380 M720,360 L690,400" {D}/>
<clipPath id="fall"><path d="{fall}"/></clipPath>
<path d="{fall}" {W}/>
{inside("fall", "".join(f'<path d="M{x},120 C{x - 8},220 {x + 8},330 {x},440"/>' for x in range(305, 480, 22)))}
<path d="M90,450 Q400,410 710,450 Q780,500 660,545 Q400,585 140,545 Q20,500 90,450 Z" {W}/>
<ellipse cx="390" cy="470" rx="150" ry="22" {D}/><ellipse cx="390" cy="495" rx="230" ry="34" {D}/>
{"".join(f'<circle cx="{x}" cy="{y}" r="{r}" {W}/>' for x, y, r in [(300, 432, 18), (330, 440, 22), (365, 436, 20), (400, 442, 24), (440, 436, 20), (475, 432, 18)])}
{fishy(600, 500, .8, True, 0)}
{rock(80, 520, 70, 45, 2)}{rock(690, 520, 80, 50, 4)}{rock(220, 560, 50, 30, 6)}
{grass_band(0, 140, 600, 10, 22, 2)}{grass_band(660, 800, 600, 10, 22, 3)}
{stem_flower(30, 600, 50, 16, "daisy")}{stem_flower(770, 600, 55, 16, "tulip")}
""", "Waterfall")

# ================= Frog (landscape) =================
svg("nature_frog", 800, 600, f"""
{fancy_sun(80, 70, 30)}{cloud(260, 80, .45)}
<path d="M0,290 Q400,270 800,290"/>
{waves(0, 320, 800, 600, 34, 5, 70)}
<!-- cattails -->
{"".join(blade(x, 600, h, a, width=.07) for x, h, a in [(40, 330, -95), (70, 280, -80), (110, 250, -100), (720, 300, -85), (760, 260, -100)])}
{"".join(f'<path d="M{x},600 L{x + dx},{t}"/><rect x="{x + dx - 11}" y="{t + 8}" width="22" height="70" rx="11" {W}/>' for x, dx, t in [(55, 5, 230), (95, -5, 270), (740, 6, 220)])}
<!-- dragonfly -->
<ellipse cx="610" cy="150" rx="52" ry="14" transform="rotate(-20 610 150)" {W} {D}/><ellipse cx="610" cy="190" rx="52" ry="14" transform="rotate(20 610 190)" {W} {D}/>
<ellipse cx="640" cy="152" rx="46" ry="12" transform="rotate(-40 640 152)" {W} {D}/><ellipse cx="640" cy="188" rx="46" ry="12" transform="rotate(40 640 188)" {W} {D}/>
<rect x="600" y="165" width="130" height="10" rx="5" {W}/>
<path d="M640,165 V175 M670,165 V175 M700,165 V175" {D}/>
<ellipse cx="590" cy="170" rx="18" ry="11" {W}/><circle cx="566" cy="170" r="12" {W}/><circle cx="562" cy="166" r="3" fill="#000"/>
<!-- pads -->
{lily_pad(400, 480, 240, 72)}
{lily_pad(650, 400, 90, 26, -120)}{lily_pad(150, 380, 80, 22, -40)}
{"".join(f'<ellipse cx="{f(650 + 26 * math.cos(math.radians(a)))}" cy="{f(380 + 10 * math.sin(math.radians(a)))}" rx="22" ry="9" transform="rotate({a} {f(650 + 26 * math.cos(math.radians(a)))} {f(380 + 10 * math.sin(math.radians(a)))})" {W}/>' for a in (-150, -30, 200, -10))}
{"".join(f'<path d="M650,385 L{f(650 + 30 * math.cos(math.radians(a)))},{f(385 + 40 * math.sin(math.radians(a)))} L{f(650 + 14 * math.cos(math.radians(a + 25)))},{f(385 + 8 * math.sin(math.radians(a + 25)))} Z" {W}/>' for a in (-150, -120, -90, -60, -30))}
<circle cx="650" cy="382" r="10" {W} {D}/>
<!-- frog -->
<ellipse cx="300" cy="440" rx="75" ry="48" {W}/><ellipse cx="500" cy="440" rx="75" ry="48" {W}/>
{"".join(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="8" transform="rotate({a} {x} {y})" {W}/>' for x, y, a in [(232, 478, -30), (250, 492, 0), (272, 496, 30), (568, 478, 30), (550, 492, 0), (528, 496, -30)])}
<ellipse cx="400" cy="400" rx="112" ry="92" {W}/>
<ellipse cx="400" cy="420" rx="66" ry="62" {W} {D}/>
{limb("M350,420 Q340,450 345,478", 28)}{limb("M450,420 Q460,450 455,478", 28)}
{"".join(f'<circle cx="{x}" cy="490" r="9" {W}/>' for x in (330, 346, 362, 438, 454, 470))}
<ellipse cx="400" cy="300" rx="118" ry="72" {W}/>
<circle cx="340" cy="245" r="38" {W}/><circle cx="460" cy="245" r="38" {W}/>
{eye(340, 248, 16)}{eye(460, 248, 16)}
<path d="M322,318 Q400,365 478,318" />
<circle cx="390" cy="290" r="3" fill="#000"/><circle cx="410" cy="290" r="3" fill="#000"/>
<circle cx="315" cy="300" r="14" {D}/><circle cx="485" cy="300" r="14" {D}/>
""", "Frog")

# ================= Snail (landscape) =================
foot = ("M160,470 C160,445 190,440 230,440 H520 C540,420 545,360 560,320 C568,290 590,278 610,278 "
        "C635,278 650,295 652,325 C656,380 650,430 660,455 C665,470 650,478 630,478 H180 C168,478 160,476 160,470 Z")
cells = []
for i in range(10, 70, 4):
    t = i / 72
    a = math.radians(90 + t * 2.4 * 360)
    r1 = 128 * (1 - t * .85)
    r2 = 128 * (1 - (t + 1 / 2.4) * .85)
    if r2 > 8:
        cells.append(f"M{f(370 + r1 * math.cos(a))},{f(310 + r1 * math.sin(a))} L{f(370 + r2 * math.cos(a))},{f(310 + r2 * math.sin(a))}")
svg("nature_snail", 800, 600, f"""
{cloud(40, 120, .7)}{drop(80, 160, 12)}{drop(120, 190, 12)}{drop(160, 155, 12)}{drop(60, 220, 10)}
{fancy_sun(720, 75, 30)}
{bird(420, 70)}{bird(450, 90, .7)}
<path d="M0,480 Q400,460 800,480"/>
{small_mush(720, 488, 90, 54)}{small_mush(215, 486, 45, 28)}
{stem_flower(60, 480, 150, 32, "tulip")}{stem_flower(140, 480, 110, 26, "daisy")}
<path d="M592,282 L565,200 M628,282 L645,195" stroke-width="8"/>
<circle cx="563" cy="195" r="17" {W}/><circle cx="647" cy="190" r="17" {W}/>
{eye(566, 196, 8)}{eye(650, 191, 8)}
<path d="{foot}" {W}/>
<path d="M600,350 Q622,368 642,348" />
<circle cx="588" cy="330" r="10" {D}/>
<path d="M240,455 H500" {D}/>
<circle cx="370" cy="310" r="135" {W}/>
<path d="{spiral(370, 310, 128, 2.4, 90)}"/>
<path d="{" ".join(cells)}" {D}/>
<ellipse cx="300" cy="540" rx="120" ry="24" {W}/><ellipse cx="300" cy="540" rx="70" ry="12" {D}/>
<ellipse cx="640" cy="560" rx="80" ry="18" {W}/><ellipse cx="640" cy="560" rx="40" ry="8" {D}/>
{grass_band(0, 800, 600, 14, 24, 5)}
""", "Snail")
