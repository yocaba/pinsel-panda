import math
from lib import W, f, star, eye, cloud
from lib2 import *


# ---------- space helpers ----------
def sky_bits(stars=(), sparkles=(), specks=()):
    return ("".join(star(x, y, r) for x, y, r in stars)
            + "".join(sparkle(x, y, r) for x, y, r in sparkles)
            + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#000"/>' for x, y in specks))


def crater(cx, cy, rx, ry=None):
    ry = ry or rx * .42
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{f(ry)}" {W}/>'
            f'<path d="M{f(cx - rx * .7)},{f(cy + ry * .1)} Q{cx},{f(cy - ry * .9)} {f(cx + rx * .7)},{f(cy + ry * .1)}" {D}/>')


def crater_moon(cx, cy, r):
    out = [f'<circle cx="{cx}" cy="{cy}" r="{r}" {W}/>']
    for dx, dy, cr in [(-.35, -.3, .24), (.32, .25, .18), (.28, -.38, .12), (-.28, .4, .12), (.05, .05, .08)]:
        out.append(f'<circle cx="{f(cx + dx * r)}" cy="{f(cy + dy * r)}" r="{f(cr * r)}" {W} {D}/>')
    return "".join(out)


def earth(cx, cy, r, cid):
    def p(x, y):
        return f"{f(cx + x * r / 100)},{f(cy + y * r / 100)}"
    land = [f"M{p(-70, -60)} C{p(-40, -95)} {p(5, -70)} {p(-10, -40)} C{p(-20, -10)} {p(-50, 0)} {p(-45, 30)} C{p(-40, 60)} {p(-80, 55)} {p(-95, 20)} Z",
            f"M{p(20, -30)} C{p(50, -55)} {p(95, -30)} {p(80, 10)} C{p(70, 40)} {p(40, 30)} {p(38, 60)} C{p(30, 92)} {p(0, 82)} {p(5, 50)} C{p(10, 20)} {p(0, 0)} {p(20, -30)} Z",
            f"M{p(-45, 78)} C{p(-20, 66)} {p(15, 90)} {p(-5, 110)} L{p(-50, 105)} Z"]
    return (f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" {W}/>'
            f'<g clip-path="url(#{cid})">' + "".join(f'<path d="{d}" {W} {D}/>' for d in land) + '</g>')


def ring_half(cx, cy, R, r, k, front):
    so, si = (0, 1) if front else (1, 0)
    m = (R + r) / 2
    return (f'<path d="M{f(cx - R)},{cy} A{R},{f(R * k)} 0 0,{so} {f(cx + R)},{cy} L{f(cx + r)},{cy} '
            f'A{r},{f(r * k)} 0 0,{si} {f(cx - r)},{cy} Z" {W}/>'
            f'<path d="M{f(cx - m)},{cy} A{f(m)},{f(m * k)} 0 0,{so} {f(cx + m)},{cy}" {D}/>')


def ringed(cx, cy, r, R, Ri, k, tilt, cid, bands=(), extra=""):
    lines = "".join(f'<path d="M{f(cx - r - 5)},{f(cy + dy)} Q{cx},{f(cy + dy + r * .18)} {f(cx + r + 5)},{f(cy + dy)}"/>' for dy in bands)
    return (f'<g transform="rotate({tilt} {cx} {cy})">' + ring_half(cx, cy, R, Ri, k, False)
            + f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" {W}/>'
            + f'<g clip-path="url(#{cid})" {D}>{lines}</g>' + extra + ring_half(cx, cy, R, Ri, k, True) + '</g>')


def banded(cx, cy, r, cid, bands, curve=.15):
    lines = "".join(f'<path d="M{f(cx - r - 5)},{f(cy + dy)} Q{cx},{f(cy + dy + r * curve)} {f(cx + r + 5)},{f(cy + dy)}"/>' for dy in bands)
    return (f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" {W}/>'
            f'<g clip-path="url(#{cid})" {D}>{lines}</g>')


def mini_rocket(x, y, rot):
    return (f'<g transform="translate({x},{y}) rotate({rot})">'
            f'<path d="M-14,40 C-12,64 -4,76 0,88 C4,76 12,64 14,40 Z" {W}/>'
            f'<path d="M-6,42 C-5,58 -2,66 0,72 C2,66 5,58 6,42 Z" {W} {D}/>'
            f'<path d="M-22,0 L-42,46 L-20,40 Z" {W}/><path d="M22,0 L42,46 L20,40 Z" {W}/>'
            f'<path d="M0,-62 C32,-32 32,10 24,44 H-24 C-32,10 -32,-32 0,-62 Z" {W}/>'
            f'<path d="M-20,-28 Q0,-20 20,-28" {D}/>'
            f'<circle cx="0" cy="0" r="12" {W}/><circle cx="0" cy="0" r="7" {D}/></g>')


def wheel(cx, cy, r=58, spokes=5):
    sp = " ".join(f"M{f(cx + r * .24 * math.cos(math.radians(a)))},{f(cy + r * .24 * math.sin(math.radians(a)))} "
                  f"L{f(cx + r * .62 * math.cos(math.radians(a)))},{f(cy + r * .62 * math.sin(math.radians(a)))}" for a in range(-90, 270, 360 // spokes))
    tread = " ".join(f"M{f(cx + r * .82 * math.cos(math.radians(a)))},{f(cy + r * .82 * math.sin(math.radians(a)))} "
                     f"L{f(cx + r * math.cos(math.radians(a)))},{f(cy + r * math.sin(math.radians(a)))}" for a in range(0, 360, 30))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" {W}/><path d="{tread}" {D}/>'
            f'<circle cx="{cx}" cy="{cy}" r="{f(r * .66)}" {W}/>'
            f'<path d="{sp}" {D}/><circle cx="{cx}" cy="{cy}" r="{f(r * .22)}" {W}/>')


def comet(x, y, r, dx, dy):
    """Comet head at (x, y); tail streams towards (x + dx, y + dy)."""
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * r, dx / L * r
    tail = " ".join(f"M{f(x + nx * k)},{f(y + ny * k)} L{f(x + dx * s + nx * k)},{f(y + dy * s + ny * k)}" for k, s in [(-.7, .7), (0, 1), (.7, .8)])
    return f'<path d="{tail}" {D}/><circle cx="{x}" cy="{y}" r="{r}" {W}/>'


def tiny_astronaut(x, y, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot})">'
            f'<rect x="-20" y="-4" width="40" height="36" rx="6" {W}/>'
            f'{limb("M-12,8 Q-30,4 -36,-14", 16)}{limb("M12,8 Q32,14 38,28", 16)}'
            f'{limb("M-8,30 L-14,54", 18)}{limb("M8,30 L18,52", 18)}'
            f'<circle cx="-37" cy="-18" r="8" {W}/><circle cx="39" cy="31" r="8" {W}/>'
            f'<rect x="-15" y="0" width="30" height="38" rx="8" {W}/><rect x="-8" y="10" width="16" height="10" rx="3" {W} {D}/>'
            f'<circle cx="0" cy="-16" r="20" {W}/><ellipse cx="3" cy="-16" rx="12" ry="9" {W}/>'
            f'<path d="M-2,-21 Q2,-25 7,-22" {D}/></g>')


# ================= Astronaut (portrait) =================
svg("space_astronaut", 600, 800, f"""
{sky_bits(stars=[(60, 80, 20), (530, 60, 18), (70, 470, 16), (540, 380, 16), (560, 200, 12), (330, 750, 14)],
          sparkles=[(150, 90, 14), (470, 140, 12), (50, 300, 10), (545, 480, 10), (120, 690, 12)],
          specks=[(30, 200), (250, 40), (400, 50), (580, 290), (30, 600), (220, 770), (580, 560)])}
{earth(490, 690, 100, "earth")}
<path d="M215,470 C130,520 160,610 70,640 C30,652 10,640 -10,660" {D}/>
<!-- backpack -->
<rect x="190" y="345" width="220" height="205" rx="30" {W}/>
<!-- legs -->
{limb("M262,540 Q255,610 232,655", 66)}{limb("M338,540 Q352,605 382,645", 66)}
<rect x="186" y="645" width="88" height="46" rx="20" {W} transform="rotate(12 230 668)"/>
<path d="M190,676 L268,692" {D} transform="rotate(12 230 668)"/>
<rect x="345" y="630" width="88" height="46" rx="20" {W} transform="rotate(-28 389 653)"/>
<path d="M349,661 L427,677" {D} transform="rotate(-28 389 653)"/>
<!-- arms -->
{limb("M228,400 Q160,392 142,315", 60)}{limb("M372,400 Q440,430 460,500", 60)}
<path d="M118,318 H166" stroke-width="22"/><path d="M118,318 H166" stroke="#fff" stroke-width="12"/>
<ellipse cx="114" cy="278" rx="10" ry="16" transform="rotate(-30 114 278)" {W}/><circle cx="140" cy="290" r="30" {W}/>
<path d="M440,498 H482" stroke-width="22" transform="rotate(20 461 498)"/><path d="M440,498 H482" stroke="#fff" stroke-width="12" transform="rotate(20 461 498)"/>
<circle cx="464" cy="526" r="30" {W}/>
<!-- suit -->
<path d="M222,372 Q222,350 248,346 H352 Q378,350 378,372 V548 Q378,562 362,562 H238 Q222,562 222,548 Z" {W}/>
<rect x="222" y="500" width="156" height="24" {W}/><rect x="285" y="497" width="30" height="30" rx="6" {W}/>
{star(300, 512, 9, attrs='fill="#fff" stroke-width="3"')}
<rect x="252" y="398" width="96" height="70" rx="10" {W}/>
<circle cx="275" cy="420" r="9" {W} {D}/><circle cx="300" cy="420" r="9" {W} {D}/><circle cx="325" cy="420" r="9" {W} {D}/>
<rect x="266" y="442" width="68" height="12" rx="6" {W} {D}/>
<path d="M232,540 H368" {D}/>
<!-- helmet -->
<circle cx="182" cy="250" r="20" {W}/><circle cx="418" cy="250" r="20" {W}/>
<path d="M370,165 L395,118" {D}/><circle cx="398" cy="112" r="9" {W}/>
<circle cx="300" cy="248" r="115" {W}/>
<ellipse cx="300" cy="256" rx="84" ry="74" {W}/>
<path d="M240,215 Q252,192 278,186" {D}/><path d="M236,240 Q236,232 239,226" {D}/>
{eye(270, 250, 13)}{eye(330, 250, 13)}
<path d="M276,284 Q300,304 324,284" />
<circle cx="250" cy="282" r="12" {D}/><circle cx="350" cy="282" r="12" {D}/>
<rect x="232" y="352" width="136" height="28" rx="14" {W}/>
<path d="M252,352 V380 M276,352 V380 M300,352 V380 M324,352 V380 M348,352 V380" {D}/>
""", "Astronaut")

# ================= UFO (landscape) =================
dome = "M300,195 C300,70 500,70 500,195 Z"
svg("space_ufo", 800, 600, f"""
{sky_bits(stars=[(250, 60, 18), (600, 70, 16), (720, 160, 20), (40, 230, 14), (560, 300, 12)],
          sparkles=[(190, 150, 12), (660, 230, 12), (300, 300, 10), (760, 60, 10)],
          specks=[(330, 30), (480, 40), (120, 30), (700, 320), (150, 300), (770, 260), (20, 120)])}
{crater_moon(105, 100, 50)}
<!-- house and trees -->
<rect x="40" y="390" width="130" height="100" {W}/>
<path d="M25,395 L105,320 L185,395 Z" {W}/>
<rect x="140" y="330" width="22" height="40" {W}/>
<rect x="60" y="415" width="40" height="40" {W}/><path d="M80,415 V455 M60,435 H100" {D}/>
<rect x="118" y="420" width="34" height="70" rx="4" {W}/><circle cx="144" cy="455" r="3" fill="#000"/>
{pine(660, 495, 170)}{pine(745, 490, 120)}
<path d="M0,480 Q200,452 400,485 Q600,518 800,475 V600 H0 Z" {W}/>
{grass_band(0, 230, 560, 9, 22, 3)}{grass_band(570, 800, 565, 9, 22, 5)}
{stem_flower(70, 590, 50, 16, "daisy")}{stem_flower(730, 595, 55, 16, "daisy", -1)}
<!-- beam -->
<path d="M350,238 L270,505 A130,22 0 0,0 530,505 L450,238 Z" {W}/>
<path d="M270,505 A130,22 0 0,1 530,505" {D}/>
{sparkle(360, 330, 14)}{sparkle(440, 395, 12)}{sparkle(370, 450, 10)}{sparkle(425, 290, 9)}
{star(410, 460, 14)}{star(350, 390, 10)}
<!-- saucer -->
<ellipse cx="400" cy="235" rx="82" ry="22" {W}/>
<path d="M330,240 Q400,262 470,240" {D}/>
<path d="{dome}" {W}/>
<clipPath id="dome"><path d="{dome}"/></clipPath>
<g clip-path="url(#dome)">
<path d="M368,195 V180 Q368,168 400,168 Q432,168 432,180 V195 Z" {W}/>
{limb("M375,180 Q345,170 340,140", 16)}<circle cx="338" cy="136" r="9" {W}/>
{limb("M392,126 Q385,118 382,112", 10)}{limb("M408,126 Q415,118 418,112", 10)}
<circle cx="381" cy="110" r="5" {W}/><circle cx="419" cy="110" r="5" {W}/>
<ellipse cx="400" cy="148" rx="32" ry="26" {W}/>
{eye(388, 145, 8)}{eye(412, 145, 8)}
<path d="M388,160 Q400,170 412,160" {D}/>
</g>
<path d="M322,175 Q318,140 338,120" {D}/>
<ellipse cx="400" cy="205" rx="178" ry="42" {W}/>
<path d="M226,200 Q400,236 574,200" {D}/>
{"".join(f'<circle cx="{x}" cy="{y}" r="9" {W} {D}/>' for x, y in [(270, 222), (322, 227), (374, 229), (426, 229), (478, 227), (530, 222)])}
""", "UFO")

# ================= Moon rover (landscape) =================
svg("space_moon_rover", 800, 600, f"""
{sky_bits(stars=[(60, 60, 18), (380, 50, 16), (520, 150, 14), (250, 160, 12), (760, 260, 14)],
          sparkles=[(160, 120, 12), (470, 80, 10), (560, 230, 10), (720, 30, 9)],
          specks=[(30, 160), (230, 40), (560, 40), (780, 140), (420, 200), (110, 260), (600, 260)])}
{earth(650, 120, 62, "earth")}
<path d="M0,450 Q200,432 420,452 Q620,470 800,446 V600 H0 Z" {W}/>
{crater(110, 530, 70)}{crater(640, 545, 85)}{crater(380, 560, 40)}{crater(730, 480, 30)}{crater(260, 480, 24)}
<path d="{" ".join(f"M{x},{f(454 - x * .01)} h14 M{x + 4},{f(466 - x * .01)} h14" for x in range(0, 230, 30))}" {D}/>
<!-- lander -->
<path d="M85,425 L52,447 M155,425 L188,444" stroke-width="8"/>
<ellipse cx="52" cy="447" rx="16" ry="5" {W}/><ellipse cx="188" cy="444" rx="16" ry="5" {W}/>
<path d="M80,360 H160 L175,395 L160,430 H80 L65,395 Z" {W}/>
<path d="M70,395 H170" {D}/>
<rect x="95" y="318" width="50" height="44" rx="6" {W}/>
<circle cx="120" cy="338" r="10" {W} {D}/>
<path d="M145,325 L165,300" {D}/><circle cx="168" cy="296" r="6" {W}/>
<!-- flag -->
<ellipse cx="690" cy="455" rx="20" ry="6" {W}/>
<path d="M690,455 V320"/>
<rect x="690" y="322" width="80" height="50" {W}/>
{star(730, 347, 15)}
<!-- rover -->
<path d="M258,355 V262"/>
<path d="M222,232 Q240,288 302,256 Z" {W}/>
<path d="M262,248 L284,226" {D}/><circle cx="287" cy="222" r="6" {W}/>
<rect x="320" y="285" width="22" height="75" rx="6" {W}/>
<path d="M350,358 V312 Q350,296 366,296 H396 Q412,296 412,312 V358 Z" {W}/>
<path d="M355,330 H408" {D}/>
{limb("M398,318 Q430,322 446,302", 20)}
<path d="M458,355 V302"/><circle cx="458" cy="296" r="9" {W}/>
<circle cx="446" cy="302" r="10" {W}/>
<circle cx="381" cy="266" r="34" {W}/>
<path d="M360,262 Q381,238 404,256 Q407,284 381,288 Q360,286 360,262 Z" {W}/>
{eye(375, 267, 4)}{eye(391, 266, 4)}
<path d="M376,277 Q384,283 392,276" {D}/>
<path d="M545,355 V306"/>
<rect x="525" y="282" width="44" height="26" rx="6" {W}/><circle cx="569" cy="295" r="8" {W}/>
<rect x="470" y="322" width="62" height="34" rx="6" {W}/><rect x="480" y="330" width="30" height="18" rx="3" {W} {D}/>
<rect x="226" y="354" width="350" height="32" rx="8" {W}/>
<path d="M240,370 H560" {D}/>
{wheel(280, 415, 38)}{wheel(400, 415, 38)}{wheel(520, 415, 38)}
""", "Moon rover")

# ================= Space station (landscape) =================
def panel(x, y, w, h, cid):
    grid = "".join(f"M{gx},{y} V{y + h} " for gx in range(x + 20, x + w, 20)) + f"M{x},{y + h / 2} H{x + w}"
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {W}/>' + inside(cid, f'<path d="{grid}"/>'))


svg("space_station", 800, 600, f"""
{fancy_sun(80, 80, 34)}
{crater_moon(720, 80, 38)}
{sky_bits(stars=[(250, 60, 16), (560, 50, 14), (60, 330, 14), (740, 330, 16), (330, 420, 12)],
          sparkles=[(180, 170, 10), (620, 160, 12), (130, 410, 10), (700, 210, 9)],
          specks=[(330, 30), (460, 90), (20, 200), (780, 180), (250, 380), (560, 410), (480, 30)])}
<!-- earth -->
<clipPath id="earth"><path d="M0,520 Q400,400 800,520 V600 H0 Z"/></clipPath>
<path d="M0,520 Q400,400 800,520 V600 H0 Z" {W}/>
<g clip-path="url(#earth)" {D}>
<path d="M120,600 C110,540 190,500 250,510 C300,520 290,560 330,570 C360,580 350,600 350,610 Z" {W}/>
<path d="M480,480 C520,460 600,470 640,500 C680,525 620,560 580,545 C540,532 500,540 470,520 C450,505 460,490 480,480 Z" {W}/>
<path d="M680,600 C690,570 740,555 790,565 L800,600 Z" {W}/>
<path d="M40,560 Q70,545 95,560 M390,500 Q420,485 445,500 M600,590 Q630,575 655,590" />
</g>
<!-- tether and astronaut -->
<path d="M470,250 C560,300 620,360 672,398" {D}/>
{tiny_astronaut(700, 415, 25)}
<!-- truss and panels -->
<rect x="120" y="222" width="560" height="16" {W}/>
<clipPath id="truss"><rect x="120" y="222" width="560" height="16"/></clipPath>
{inside("truss", f'<path d="{zigzag(120, 680, 230, 8, 16)}"/>')}
<path d="M210,210 V222 M210,238 V250 M590,210 V222 M590,238 V250" {D}/>
{panel(130, 110, 160, 100, "p1")}{panel(130, 250, 160, 100, "p2")}{panel(510, 110, 160, 100, "p3")}{panel(510, 250, 160, 100, "p4")}
<!-- modules -->
<path d="M400,120 V88"/><path d="M380,82 Q400,108 422,78 Z" {W}/>
<rect x="375" y="118" width="50" height="84" rx="12" {W}/>
<path d="M375,140 H425 M375,180 H425" {D}/>
<rect x="430" y="132" width="56" height="26" {W}/>
<clipPath id="rad"><rect x="430" y="132" width="56" height="26"/></clipPath>
{inside("rad", stripes(430, 132, 486, 158, 10, 90))}
<path d="M425,145 H430" {D}/>
<rect x="320" y="195" width="160" height="72" rx="16" {W}/>
<path d="M352,195 V267 M448,195 V267" {D}/>
<circle cx="382" cy="231" r="11" {W} {D}/><circle cx="418" cy="231" r="11" {W} {D}/>
<circle cx="400" cy="296" r="28" {W}/><circle cx="400" cy="296" r="14" {D}/>
<!-- capsule -->
<rect x="385" y="322" width="30" height="12" {W}/>
<path d="M380,334 H420 L440,392 Q400,402 360,392 Z" {W}/>
<circle cx="400" cy="358" r="9" {W} {D}/>
<path d="M368,378 Q400,386 432,378" {D}/>
""", "Space station")

# ================= Saturn (portrait) =================
face = (f'{eye(250, 385, 14)}{eye(350, 385, 14)}<path d="M265,425 Q300,452 335,425"/>'
        f'<circle cx="222" cy="418" r="15" {D}/><circle cx="378" cy="418" r="15" {D}/>')
svg("space_saturn", 600, 800, f"""
{sky_bits(stars=[(60, 60, 20), (300, 90, 16), (540, 250, 14), (50, 620, 18), (540, 560, 16), (260, 730, 14)],
          sparkles=[(200, 60, 12), (420, 180, 12), (60, 300, 10), (380, 640, 12), (560, 740, 10)],
          specks=[(130, 200), (360, 30), (570, 120), (20, 450), (150, 560), (580, 420), (100, 770), (440, 770)])}
{crater_moon(130, 170, 45)}
<circle cx="230" cy="120" r="14" {W}/>
{comet(470, 100, 18, 90, -55)}
{ringed(300, 400, 150, 258, 188, .3, -18, "sat", bands=(-118, -82, 100, 126), extra=face)}
{mini_rocket(470, 680, 35)}
""", "Saturn")

# ================= Solar system (landscape) =================
rays = []
for i in range(14):
    a0, a1, am = math.radians(-90 + i * 13), math.radians(-90 + (i + 1) * 13), math.radians(-90 + (i + .5) * 13)
    rays.append(f"M{f(-40 + 158 * math.cos(a0))},{f(300 + 158 * math.sin(a0))} L{f(-40 + 200 * math.cos(am))},{f(300 + 200 * math.sin(am))} L{f(-40 + 158 * math.cos(a1))},{f(300 + 158 * math.sin(a1))} Z")
planets = [(190, 300, 11), (245, 270, 17), (305, 325, 19), (362, 285, 14), (455, 305, 50), (585, 290, 38), (690, 320, 26), (760, 270, 24)]
orbits = "".join(f'<circle cx="-40" cy="300" r="{f(math.hypot(x + 40, y - 300))}" {D}/>' for x, y, r in planets)
svg("space_solar_system", 800, 600, f"""
{sky_bits(stars=[(250, 60, 16), (520, 80, 18), (700, 120, 14), (320, 530, 16), (620, 520, 14), (760, 450, 12)],
          sparkles=[(400, 120, 12), (180, 470, 10), (470, 470, 12), (740, 40, 9)],
          specks=[(330, 40), (600, 30), (420, 560), (540, 380), (150, 110), (230, 380), (680, 420), (780, 560)])}
{comet(640, 190, 14, 80, -40)}
{orbits}
<path d="{" ".join(rays)}" {W}/>
<circle cx="-40" cy="300" r="150" {W}/>
<circle cx="-40" cy="300" r="118" {D}/>
{eye(34, 270, 9)}{eye(78, 285, 9)}
<path d="M28,320 Q52,345 74,330"/>
<circle cx="190" cy="300" r="11" {W}/>
<circle cx="245" cy="270" r="17" {W}/><path d="M232,265 Q245,258 258,266 M234,279 Q246,284 256,277" {D}/>
{earth(305, 325, 19, "e")}<circle cx="332" cy="350" r="6" {W}/>
<circle cx="362" cy="285" r="14" {W}/><circle cx="357" cy="281" r="4" {D}/><circle cx="368" cy="291" r="3" {D}/>
{banded(455, 305, 50, "jup", (-34, -18, -2, 22, 38))}
<ellipse cx="472" cy="318" rx="13" ry="7" {W} {D}/>
{ringed(585, 290, 38, 72, 50, .32, -15, "sat", bands=(-20, 12))}
<g transform="rotate(80 690 320)">{ring_half(690, 320, 46, 34, .25, False)}<circle cx="690" cy="320" r="26" {W}/>{ring_half(690, 320, 46, 34, .25, True)}</g>
<circle cx="760" cy="270" r="24" {W}/><path d="M745,262 Q760,252 775,264 M748,280 Q760,286 772,278" {D}/>
""", "Solar system")

# ================= Telescope (landscape) =================
svg("space_telescope", 800, 600, f"""
<path d="M300,140 L230,110 M302,152 L215,140 M296,128 L250,90" {D}/>{star(310, 145, 20)}
{moon(80, 90, 50)}
<path d="M560,60 L605,72 L645,95 L685,115 L695,160 L755,170 L765,120 L685,115" {D}/>
{"".join(star(x, y, 12) for x, y in [(560, 60), (605, 72), (645, 95), (685, 115), (695, 160), (755, 170), (765, 120)])}
{sky_bits(stars=[(200, 220, 14), (450, 60, 16), (600, 260, 12), (20, 250, 12)],
          sparkles=[(330, 50, 10), (160, 40, 10), (520, 160, 9), (760, 260, 10)],
          specks=[(400, 30), (500, 110), (60, 180), (240, 300), (700, 40), (780, 70), (460, 250), (130, 330)])}
<!-- house and tree -->
<rect x="630" y="380" width="120" height="90" {W}/>
<path d="M615,385 L690,320 L765,385 Z" {W}/>
<rect x="650" y="400" width="36" height="34" {W}/><path d="M668,400 V434 M650,417 H686" {D}/>
<rect x="705" y="410" width="30" height="60" rx="4" {W}/>
{pine(570, 470, 130)}
<path d="M0,460 Q400,430 800,470 V600 H0 Z" {W}/>
{grass_band(0, 800, 560, 16, 24, 7)}
{stem_flower(90, 590, 55, 16, "daisy")}{stem_flower(560, 590, 45, 14, "daisy", -1)}{stem_flower(720, 595, 60, 17, "daisy")}
<g transform="translate(0,-30)">
<!-- tripod -->
{limb("M412,255 L360,478", 16)}{limb("M412,255 L418,480", 16)}{limb("M412,255 L470,476", 16)}
<!-- telescope -->
<path d="M311.8,304.5 L552.7,207.2 L527.3,152.8 L298.2,275.5 Z" {W}/>
<path d="M384,275.3 L367,238.7 M468.4,241.2 L447.1,195.8" {D}/>
<ellipse cx="540" cy="180" rx="11" ry="32" transform="rotate(-25 540 180)" {W}/>
<rect x="288" y="280" width="18" height="24" rx="4" transform="rotate(-25 297 292)" {W}/>
<circle cx="412" cy="250" r="12" {W}/>
<!-- child -->
{limb("M238,425 V474", 28)}{limb("M266,425 V474", 28)}
<ellipse cx="246" cy="478" rx="20" ry="10" {W}/><ellipse cx="276" cy="478" rx="20" ry="10" {W}/>
<path d="M212,440 Q205,360 240,345 H262 Q295,360 290,440 Z" {W}/>
<path d="M210,420 H292" {D}/>
<path d="M228,345 Q251,365 274,345" {D}/>
{limb("M262,365 Q300,345 324,292", 26)}
<circle cx="326" cy="288" r="12" {W}/>
<circle cx="250" cy="300" r="42" {W}/>
<path d="M209,312 C196,252 256,240 287,272 C268,268 256,280 252,294 C238,286 224,296 222,318 Z" {W}/>
<path d="M236,300 Q228,306 236,314" {D}/>
<path d="M272,296 Q280,300 288,295" {D}/>
<path d="M268,322 Q279,330 289,320" {D}/>
</g>
""", "Telescope")

# ================= Alien (portrait) =================
svg("space_alien", 600, 800, f"""
{sky_bits(stars=[(300, 60, 18), (40, 260, 16), (560, 330, 14), (180, 40, 12), (560, 520, 12)],
          sparkles=[(380, 40, 12), (90, 420, 10), (520, 420, 10), (40, 560, 9)],
          specks=[(250, 110), (440, 30), (580, 230), (20, 160), (580, 620), (30, 470)])}
{crater_moon(110, 120, 40)}
<circle cx="200" cy="70" r="15" {W}/>
{ringed(500, 120, 48, 82, 62, .3, -20, "pl", bands=(-28, 22))}
<path d="M0,680 Q150,650 300,675 Q450,700 600,665 V800 H0 Z" {W}/>
{crater(90, 740, 48)}{crater(480, 752, 58)}{crater(300, 775, 26)}
<!-- plants -->
{limb("M68,672 Q58,600 90,560", 18)}
<circle cx="96" cy="548" r="28" {W}/>{"".join(f'<circle cx="{x}" cy="{y}" r="5" {D}/>' for x, y in [(88, 538), (106, 546), (94, 560), (104, 530)])}
{limb("M535,668 Q550,600 525,545", 18)}
<path d="M492,548 Q500,488 525,500 Q550,488 558,548 Q525,535 492,548 Z" {W}/>
<path d="M525,500 V540" {D}/>
<path d="M150,690 V660" stroke-width="16"/><path d="M150,690 V660" stroke="#fff" stroke-width="6"/>
<path d="M112,664 Q150,610 188,664 Z" {W}/><circle cx="140" cy="648" r="6" {D}/><circle cx="162" cy="652" r="5" {D}/>
<!-- antennae -->
{limb("M262,212 Q245,150 215,124", 14)}{limb("M338,212 Q355,150 385,124", 14)}
<circle cx="213" cy="120" r="16" {W}/><circle cx="387" cy="120" r="16" {W}/>
<!-- arms and legs -->
{limb("M212,470 Q150,440 132,372", 36)}{limb("M388,470 Q440,510 450,566", 36)}
<circle cx="130" cy="360" r="24" {W}/><ellipse cx="108" cy="340" rx="8" ry="13" transform="rotate(-30 108 340)" {W}/>
<ellipse cx="130" cy="330" rx="8" ry="13" {W}/><ellipse cx="152" cy="340" rx="8" ry="13" transform="rotate(30 152 340)" {W}/>
<circle cx="130" cy="360" r="24" {W}/>
<circle cx="452" cy="580" r="22" {W}/>
{limb("M262,600 V655", 40)}{limb("M338,600 V655", 40)}
<ellipse cx="252" cy="668" rx="40" ry="18" {W}/><ellipse cx="348" cy="668" rx="40" ry="18" {W}/>
<!-- body -->
<path d="M300,385 C380,385 410,480 410,560 C410,610 370,625 300,625 C230,625 190,610 190,560 C190,480 220,385 300,385 Z" {W}/>
<ellipse cx="300" cy="540" rx="62" ry="52" {W}/>
<circle cx="285" cy="525" r="8" {D}/><circle cx="318" cy="552" r="10" {D}/><circle cx="310" cy="515" r="5" {D}/>
<!-- head -->
<ellipse cx="300" cy="300" rx="125" ry="105" {W}/>
<circle cx="250" cy="225" r="12" {D}/><circle cx="352" cy="216" r="9" {D}/><circle cx="380" cy="242" r="6" {D}/>
<circle cx="300" cy="270" r="36" {W}/>{eye(300, 276, 16)}
<circle cx="224" cy="296" r="25" {W}/>{eye(226, 300, 11)}
<circle cx="376" cy="296" r="25" {W}/>{eye(374, 300, 11)}
<path d="M235,345 Q300,410 365,345 Q300,360 235,345 Z" {W}/>
<rect x="306" y="350" width="16" height="13" rx="3" {W} {D}/>
<circle cx="204" cy="345" r="13" {D}/><circle cx="396" cy="345" r="13" {D}/>
""", "Alien")

# ================= Sleepy moon (portrait) =================
crescent = "M300,150 A230,230 0 0,0 300,610 A103.5,230 0 0,1 300,150 Z"
svg("space_moon", 600, 800, f"""
{sky_bits(stars=[(60, 60, 16), (560, 420, 16), (500, 560, 12), (60, 500, 14)],
          sparkles=[(200, 50, 12), (560, 640, 10), (30, 300, 10), (340, 220, 10)],
          specks=[(130, 120), (580, 40), (30, 420), (440, 470), (560, 300), (40, 620)])}
<!-- hanging stars -->
<path d="M470,0 V285 M545,0 V155 M415,0 V90"/>
{star(470, 330, 48)}{eye(456, 330, 4)}{eye(484, 330, 4)}<path d="M460,346 Q470,354 480,346" {D}/>
{star(545, 190, 36)}<path d="M534,190 Q539,195 544,190 M548,190 Q553,195 558,190 M540,202 Q546,207 552,202" {D}/>
{star(415, 120, 30)}{eye(407, 120, 3)}{eye(423, 120, 3)}
<!-- moon -->
<path d="{crescent}" {W}/>
<clipPath id="moon"><path d="{crescent}"/></clipPath>
<g clip-path="url(#moon)" {D}>
<circle cx="120" cy="300" r="14" {W}/><circle cx="100" cy="470" r="18" {W}/><circle cx="200" cy="540" r="11" {W}/><circle cx="160" cy="240" r="8" {W}/>
</g>
<path d="M150,342 Q172,360 196,342" stroke-width="5"/>
<path d="M156,352 L150,364 M172,358 V371 M188,352 L194,364" {D}/>
<path d="M170,420 Q195,445 222,416" stroke-width="5"/>
<circle cx="146" cy="395" r="15" {D}/>
<!-- nightcap -->
<path d="M125,240 C140,150 230,90 330,110 C380,120 400,160 392,190 C350,160 290,155 240,152 Z" {W}/>
<clipPath id="cap"><path d="M125,240 C140,150 230,90 330,110 C380,120 400,160 392,190 C350,160 290,155 240,152 Z"/></clipPath>
<g clip-path="url(#cap)" {D}>{"".join(f'<circle cx="{x}" cy="{y}" r="7"/>' for x, y in [(190, 170), (240, 130), (290, 120), (220, 185), (330, 140), (170, 215)])}</g>
{limb("M115,252 Q165,178 248,146", 32)}
<circle cx="394" cy="196" r="22" {W}/>
<!-- zzz -->
<path d="M322,420 h20 l-20,22 h20 M352,365 h26 l-26,28 h26 M386,300 h30 l-30,34 h30" {D}/>
<!-- clouds -->
{cloud(40, 720, 1.6)}{cloud(320, 770, 1.5)}{cloud(-40, 800, 1.2)}
""", "Moon")
