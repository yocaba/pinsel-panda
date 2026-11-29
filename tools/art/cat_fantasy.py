import math
import re
from lib import W, f, star, eye, cloud
from lib2 import *


# ---------- helpers ----------
def arch_window(x, y, w, h):
    return f'<path d="{arch(x, y, w, h)}" {W}/><path d="M{f(x + w / 2)},{y} V{y + h} M{x},{f(y + h * .55)} H{x + w}" {D}/>'


def roof(cx, top, half, h, cid):
    d = f"M{cx - half},{top} L{cx},{top - h} L{cx + half},{top} Q{cx},{top + 14} {cx - half},{top} Z"
    return (f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" {W}/>'
            + inside(cid, scales(cx - half, top - h, cx + half, top + 14, 14)))


def snail(cx, gy):
    return (f'<path d="M{cx - 45},{gy} Q{cx - 52},{gy - 14} {cx - 30},{gy - 14} H{cx + 30} C{cx + 40},{gy - 30} {cx + 38},{gy - 50} {cx + 48},{gy - 54} '
            f'C{cx + 62},{gy - 54} {cx + 64},{gy - 30} {cx + 56},{gy} Z" {W}/>'
            f'<path d="M{cx + 46},{gy - 52} L{cx + 50},{gy - 78} M{cx + 56},{gy - 52} L{cx + 70},{gy - 74}" {D}/>'
            f'<circle cx="{cx + 50}" cy="{gy - 80}" r="5" {W} {D}/><circle cx="{cx + 71}" cy="{gy - 76}" r="5" {W} {D}/>'
            f'<circle cx="{cx - 2}" cy="{gy - 42}" r="32" {W}/><path d="{spiral(cx - 2, gy - 42, 26, 2.2, 90)}" {D}/>'
            f'<circle cx="{cx + 52}" cy="{gy - 40}" r="2.5" fill="#000"/>')


def gem(cx, cy, s):
    return (f'<path d="M{f(cx - s)},{f(cy - s * .4)} L{f(cx - s * .5)},{f(cy - s)} H{f(cx + s * .5)} L{f(cx + s)},{f(cy - s * .4)} L{cx},{f(cy + s)} Z" {W}/>'
            f'<path d="M{f(cx - s)},{f(cy - s * .4)} H{f(cx + s)} M{f(cx - s * .4)},{f(cy - s * .4)} L{cx},{f(cy + s)} L{f(cx + s * .4)},{f(cy - s * .4)}" {D}/>')


def wheel_svg(cx, cy, r, spokes=8):
    sp = " ".join(f"M{f(cx + r * .2 * math.cos(math.radians(a)))},{f(cy + r * .2 * math.sin(math.radians(a)))} "
                  f"L{f(cx + r * .8 * math.cos(math.radians(a)))},{f(cy + r * .8 * math.sin(math.radians(a)))}" for a in range(0, 360, 360 // spokes))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" {W}/><circle cx="{cx}" cy="{cy}" r="{f(r * .8)}" {W}/>'
            f'<path d="{sp}" stroke-width="7"/><circle cx="{cx}" cy="{cy}" r="{f(r * .2)}" {W}/><circle cx="{cx}" cy="{cy}" r="{f(r * .08)}" fill="#000"/>')


def coin(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" {W}/><circle cx="{cx}" cy="{cy}" r="{f(r * .62)}" {D}/>'


# ================= Castle (landscape) =================
wall = crenel(250, 550, 290, 440)
svg("fantasy_castle", 800, 600, f"""
{sky(800, sun=(720, 70), clouds=((60, 120, .55), (500, 90, .45)), birds=((540, 30),))}
<path d="M0,470 Q200,410 400,430 Q600,450 800,400 V600 H0 Z" {W}/>
<!-- keep -->
<clipPath id="keep"><rect x="345" y="170" width="110" height="140"/></clipPath>
<rect x="345" y="170" width="110" height="140" {W}/>
{inside("keep", bricks(345, 170, 455, 310, 36, 20))}
{arch_window(380, 200, 40, 58)}
{roof(400, 170, 70, 95, "rk")}{flag(400, 75, 44)}
<!-- wall -->
<clipPath id="wall"><path d="{wall}"/></clipPath>
<path d="{wall}" {W}/>
{inside("wall", bricks(250, 268, 550, 440, 40, 20))}
{arch_window(285, 325, 32, 46)}{arch_window(483, 325, 32, 46)}
<clipPath id="gate"><path d="{arch(355, 345, 90, 95)}"/></clipPath>
<path d="{arch(355, 345, 90, 95)}" {W}/>
<g clip-path="url(#gate)" {D}><path d="{" ".join(f"M{x},340 V440" for x in range(368, 445, 18))} {" ".join(f"M350,{y} H450" for y in range(362, 440, 22))}"/></g>
<path d="{arch(345, 335, 110, 105)}" {D}/>
<!-- towers -->
{"".join(f'''<clipPath id="t{x0}"><rect x="{x0}" y="210" width="100" height="230"/></clipPath>
<rect x="{x0}" y="210" width="100" height="230" {W}/>
{inside(f"t{x0}", bricks(x0, 210, x0 + 100, 440, 34, 20))}
{arch_window(x0 + 30, 250, 40, 56)}
<path d="{arch(x0 + 40, 345, 20, 40)}" {W}/>
{roof(x0 + 50, 210, 64, 100, f"r{x0}")}{flag(x0 + 50, 110, 44)}''' for x0 in (160, 540))}
<!-- path -->
<path d="M368,440 C350,500 300,550 270,600 H560 C520,550 460,500 432,440 Z" {W}/>
{"".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{f(rx * .5)}" {W} {D}/>' for x, y, rx in [(400, 460, 16), (385, 492, 20), (425, 505, 18), (380, 540, 24), (440, 555, 22), (360, 585, 26), (470, 588, 28)])}
{tree(80, 480, 190, 4, apples=4)}
{pine(690, 440, 140)}{pine(750, 450, 110)}
{grass_band(0, 270, 590, 12, 22, 8)}{grass_band(560, 800, 590, 12, 22, 9)}
{stem_flower(150, 600, 60, 18, "daisy")}{stem_flower(620, 600, 50, 16, "tulip")}{stem_flower(720, 600, 70, 20, "round")}
""", "Castle")

# ================= Dragon (landscape) =================
def spikes(cx, cy, rx, ry, angles, size):
    out = []
    for a in angles:
        r = math.radians(a)
        px, py = cx + rx * math.cos(r), cy + ry * math.sin(r)
        nx, ny = math.cos(r) / rx, math.sin(r) / ry
        L = math.hypot(nx, ny)
        nx, ny = nx / L, ny / L
        tx, ty = -ny, nx
        out.append(f'<path d="M{f(px + tx * size * .6 - nx * 6)},{f(py + ty * size * .6 - ny * 6)} L{f(px + nx * size)},{f(py + ny * size)} '
                   f'L{f(px - tx * size * .6 - nx * 6)},{f(py - ty * size * .6 - ny * 6)} Z" {W}/>')
    return "".join(out)


tail_shape, tail_pts, tail_n = tube((310, 470), (200, 540), (110, 510), (90, 420), 64, 18)
tail_spikes = []
for i in range(6, len(tail_pts) - 2, 5):
    (x, y), (nx, ny, w) = tail_pts[i], tail_n[i]
    tail_spikes.append(f'<path d="M{f(x + nx * w * .2 - ny * 9)},{f(y + ny * w * .2 + nx * 9)} L{f(x + nx * (w + 20))},{f(y + ny * (w + 20))} '
                       f'L{f(x + nx * w * .2 + ny * 9)},{f(y + ny * w * .2 - nx * 9)} Z" {W}/>')
svg("fantasy_dragon", 800, 600, f"""
{fancy_sun(80, 75, 30)}{cloud(240, 90, .5)}
<!-- mountains -->
<path d="M420,380 L560,170 L650,300 L700,230 L800,360 V540 H420 Z" {W}/>
<path d="M525,222 L560,170 L595,222 L578,212 L560,228 L542,212 Z M685,252 L700,230 L716,252 L700,246 Z" {W} {D}/>
<path d="M0,520 Q300,480 800,525 V600 H0 Z" {W}/>
{grass_band(0, 800, 585, 14, 22, 11)}
{stem_flower(60, 600, 60, 18, "daisy")}{stem_flower(720, 600, 55, 18, "round")}
<!-- smoke -->
<circle cx="585" cy="215" r="14" {W}/><circle cx="615" cy="185" r="19" {W}/><circle cx="655" cy="150" r="25" {W}/>
<path d="M645,140 Q655,132 665,140" {D}/>
<!-- tail -->
{"".join(tail_spikes)}
{tail_shape}
<path d="M90,430 C60,420 55,385 70,360 C78,380 90,385 92,372 C98,385 110,390 120,375 C130,400 115,425 92,428 Z" {W}/>
<!-- wings -->
<path d="M330,330 C280,240 220,200 150,190 C175,230 165,262 140,282 C185,280 205,300 212,332 C240,322 270,332 292,352 Z" {W}/>
<path d="M300,320 L170,215 M290,335 L160,275 M280,345 L212,330" {D}/>
<path d="M430,315 C460,215 530,170 600,160 C580,200 590,230 610,250 C570,255 548,282 543,308 C512,302 478,312 458,338 Z" {W}/>
<path d="M452,312 L585,178 M462,322 L598,248 M472,330 L543,308" {D}/>
<!-- body -->
{spikes(380, 405, 110, 120, range(200, 266, 16), 24)}
<ellipse cx="380" cy="405" rx="110" ry="120" {W}/>
<clipPath id="belly"><ellipse cx="392" cy="425" rx="64" ry="90"/></clipPath>
<ellipse cx="392" cy="425" rx="64" ry="90" {W}/>
{inside("belly", "".join(f'<path d="M320,{y} Q392,{y + 14} 460,{y}"/>' for y in range(355, 520, 26)))}
<circle cx="310" cy="478" r="46" {W}/><circle cx="462" cy="478" r="46" {W}/>
<ellipse cx="300" cy="522" rx="50" ry="20" {W}/><ellipse cx="472" cy="524" rx="50" ry="20" {W}/>
{"".join(f'<path d="M{x - 8},{y} L{x},{y + 14} L{x + 8},{y}" {W} {D}/>' for x, y in [(268, 522), (292, 532), (316, 532), (456, 534), (480, 534), (504, 524)])}
{limb("M330,375 Q322,420 352,436", 28)}{limb("M450,370 Q462,415 432,436", 28)}
<circle cx="356" cy="438" r="14" {W}/><circle cx="428" cy="438" r="14" {W}/>
<!-- neck and head -->
<path d="M402,186 C392,150 372,132 348,128 C365,150 368,168 375,194 Z" {W}/>
<path d="M446,176 C446,140 460,118 482,108 C478,132 476,152 474,184 Z" {W}/>
<path d="M370,218 L338,210 L362,236 M372,250 L340,256 L370,268" {W}/>
<ellipse cx="430" cy="232" rx="78" ry="64" {W}/>
<ellipse cx="500" cy="258" rx="52" ry="38" {W}/>
<ellipse cx="520" cy="244" rx="5" ry="3" fill="#000"/><ellipse cx="540" cy="250" rx="5" ry="3" fill="#000"/>
<path d="M466,282 Q500,298 538,276" />
<path d="M486,288 L490,298 L496,291" {W} {D}/>
{eye(440, 216, 13)}
<path d="M418,190 Q440,180 462,192" {D}/>
<circle cx="410" cy="252" r="13" {D}/>
""", "Dragon")

# ================= Fairy (portrait) =================
skirt = ("M300,420 C250,430 210,500 198,562 Q222,545 246,567 Q266,545 286,570 Q300,552 314,570 "
         "Q334,545 354,567 Q378,545 402,562 C390,500 350,430 300,420 Z")
wings = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({a} {cx} {cy})" {W}/>'
                f'<ellipse cx="{cx}" cy="{cy}" rx="{f(rx * .6)}" ry="{f(ry * .5)}" transform="rotate({a} {cx} {cy})" {D}/>'
                for cx, cy, rx, ry, a in [(190, 300, 115, 62, -35), (410, 300, 115, 62, 35), (210, 430, 78, 40, 30), (390, 430, 78, 40, -30)])
svg("fantasy_fairy", 600, 800, f"""
{"".join(star(x, y, r) for x, y, r in [(70, 80, 22), (530, 70, 20), (560, 520, 16), (50, 470, 16)])}
{"".join(sparkle(x, y, r) for x, y, r in [(180, 60, 12), (520, 300, 12), (70, 330, 12), (500, 440, 10), (440, 120, 10)])}
{heart(110, 180, 18)}{heart(510, 620, 14)}
{wings}
<!-- legs -->
{limb("M284,540 Q278,600 266,648", 24)}{limb("M316,540 Q326,598 342,640", 24)}
<ellipse cx="258" cy="656" rx="20" ry="11" transform="rotate(-15 258 656)" {W}/><ellipse cx="350" cy="648" rx="20" ry="11" transform="rotate(25 350 648)" {W}/>
<!-- skirt -->
<path d="{skirt}" {W}/>
<path d="M300,430 V560 M275,440 L246,560 M325,440 L354,560 M260,452 L222,548 M340,452 L378,548" {D}/>
<!-- body and arms -->
{limb("M276,372 Q240,410 228,452", 22)}<circle cx="226" cy="458" r="12" {W}/>
<path d="M270,362 Q300,350 330,362 L324,438 H276 Z" {W}/>
<path d="M272,425 Q300,435 328,425" {D}/>
{heart(300, 392, 10)}
<rect x="290" y="340" width="20" height="20" {W}/>
<!-- head -->
<circle cx="300" cy="232" r="26" {W}/>
<path d="M248,300 C236,350 250,380 262,392 C250,360 255,330 262,312 Z M352,300 C364,350 350,380 338,392 C350,360 345,330 338,312 Z" {W}/>
<circle cx="300" cy="298" r="55" {W}/>
<path d="M244,306 C232,240 368,240 356,306 C342,280 322,268 300,270 C292,286 268,292 244,306 Z" {W}/>
<g {D}>{daisy(338, 254, 20, 8)}</g>
{eye(282, 310, 7)}{eye(318, 310, 7)}
<path d="M288,330 Q300,340 312,330" />
<circle cx="270" cy="326" r="8" {D}/><circle cx="330" cy="326" r="8" {D}/>
<!-- wand arm -->
{limb("M324,372 Q368,352 392,312", 22)}
<path d="M396,306 L452,222" stroke-width="12"/><path d="M396,306 L452,222" stroke="#fff" stroke-width="4"/>
<circle cx="396" cy="308" r="12" {W}/>
{star(458, 210, 28)}
{sparkle(500, 180, 10)}{sparkle(490, 240, 8)}{sparkle(470, 160, 7)}
<!-- flowers -->
<path d="M0,790 Q300,770 600,790"/>
{stem_flower(110, 790, 170, 42, "daisy")}{stem_flower(470, 790, 140, 34, "tulip", -1)}{stem_flower(300, 790, 80, 26, "round")}
{grass_band(0, 600, 790, 14, 26, 4)}
""", "Fairy")

# ================= Mermaid (portrait) =================
tail_shape, _, _ = tube((300, 498), (335, 590), (230, 650), (150, 578), 120, 30)
tail_d = re.search(r'd="([^"]+)"', tail_shape).group(1)
hair = ("M252,300 C232,232 368,232 348,300 C380,350 360,420 402,470 C372,482 340,462 332,420 L268,420 "
        "C260,462 228,482 198,470 C240,420 220,350 252,300 Z")
front_water = "M0,660 " + " ".join(f"Q{x + 37},{645 if i % 2 == 0 else 675} {x + 75},660" for i, x in enumerate(range(0, 600, 75))) + " V800 H0 Z"
svg("fantasy_mermaid", 600, 800, f"""
{fancy_sun(500, 80, 32)}{cloud(60, 120, .55)}{bird(260, 90)}{bird(300, 115, .7)}
<path d="M0,470 H600"/>
{waves(0, 500, 600, 640, 40, 6, 60)}
<!-- rock -->
<path d="M110,670 C100,560 170,520 250,530 C330,500 430,520 470,570 C500,600 495,640 490,670 Z" {W}/>
<path d="M420,560 Q440,590 430,620 M160,590 Q150,620 170,650" {D}/>
<!-- fin and tail -->
{leaf(152, 578, 90, -168, width=.45, veins=3)}{leaf(152, 578, 90, -112, width=.45, veins=3)}
<clipPath id="tail"><path d="{tail_d}"/></clipPath>
<!-- hair behind -->
<path d="{hair}" {W}/>
<path d="M240,340 C230,390 240,430 222,462 M360,340 C370,390 360,430 380,462" {D}/>
<!-- arms -->
{limb("M266,410 Q222,456 230,518", 22)}<circle cx="232" cy="524" r="12" {W}/>
<path d="M262,400 Q300,385 338,400 L345,510 Q300,524 255,510 Z" {W}/>
{tail_shape}
{inside("tail", scales(120, 480, 360, 680, 14))}
<path d="M246,508 Q300,528 354,508" stroke-width="5"/>
{"".join(f'<path d="M{x - 16},{y} Q{x},{y - 28} {x + 16},{y} Z" {W}/><path d="M{x},{y} L{x - 8},{y - 18} M{x},{y} V{y - 22} M{x},{y} L{x + 8},{y - 18}" {D}/>' for x, y in [(283, 436), (317, 436)])}
{limb("M334,410 Q382,384 394,334", 22)}<circle cx="396" cy="326" r="13" {W}/>
<rect x="290" y="380" width="20" height="20" {W}/>
<circle cx="300" cy="338" r="52" {W}/>
<path d="M248,334 C238,268 362,268 352,334 C336,306 310,296 292,304 C274,300 256,314 248,334 Z" {W}/>
{starfish(342, 290, 16)}
{eye(282, 344, 7)}{eye(318, 344, 7)}
<path d="M288,364 Q300,374 312,364" />
<circle cx="270" cy="360" r="8" {D}/><circle cx="330" cy="360" r="8" {D}/>
<!-- water in front -->
<path d="{front_water}" {W}/>
{waves(0, 700, 600, 780, 40, 6, 60)}
{fishy(470, 720, .9, True, 0)}{fishy(110, 750, .7, False, 1)}
{"".join(f'<circle cx="{x}" cy="{y}" r="{r}" {W} {D}/>' for x, y, r in [(530, 610, 10), (548, 582, 7), (90, 640, 8), (420, 680, 6)])}
""", "Mermaid")

# ================= Wizard (portrait) =================
robe = "M300,330 C360,330 390,420 410,520 L450,722 H150 L190,520 C210,420 240,330 300,330 Z"
hat = "M214,206 C240,140 272,62 340,20 C322,82 360,150 386,206 Z"
svg("fantasy_wizard", 600, 800, f"""
{moon(520, 80, 42)}
{"".join(star(x, y, r) for x, y, r in [(70, 70, 20), (430, 60, 14), (60, 380, 16), (560, 330, 14), (40, 580, 14)])}
{"".join(sparkle(x, y, r) for x, y, r in [(170, 40, 12), (100, 230, 10), (560, 450, 10)])}
<path d="M0,725 H600"/>
{"".join(f'<rect x="{x}" y="{y}" width="70" height="30" rx="8" {W} {D}/>' for x, y in [(10, 740), (90, 740), (170, 740), (250, 740), (330, 740), (410, 740), (490, 740), (50, 775), (130, 775), (210, 775), (290, 775), (370, 775), (450, 775), (530, 775)])}
<!-- cauldron -->
{"".join(f'<circle cx="{x}" cy="{y}" r="{r}" {W}/>' for x, y, r in [(500, 600, 14), (540, 580, 10), (520, 548, 8), (560, 610, 9)])}
<path d="M462,640 C455,700 495,724 528,724 C561,724 600,700 594,640 Z" {W}/>
<ellipse cx="528" cy="640" rx="74" ry="14" {W}/>
<path d="M470,720 L462,730 M586,720 L594,730" stroke-width="8"/>
<!-- shoes and robe -->
<path d="M210,722 C210,705 260,705 268,722 C285,722 290,708 296,712 C296,728 270,730 260,728 Z" {W}/>
<path d="M332,722 C340,705 390,705 392,722 C380,728 330,732 314,722 C318,714 326,712 332,722 Z" {W}/>
<clipPath id="robe"><path d="{robe}"/></clipPath>
<path d="{robe}" {W}/>
<g clip-path="url(#robe)">{"".join(star(x, y, r) for x, y, r in [(220, 600, 16), (380, 640, 18), (300, 680, 12), (230, 690, 10), (390, 560, 12)])}{moon(250, 560, 20)}</g>
<path d="M170,690 Q300,705 432,690" {D}/>
<!-- staff -->
{limb("M172,296 L168,726", 18)}
<circle cx="172" cy="268" r="28" {W}/><path d="M158,256 Q164,248 174,248" {D}/>
{sparkle(130, 240, 10)}{sparkle(214, 236, 8)}
<circle cx="172" cy="526" r="20" {W}/>
<path d="M252,370 C200,400 160,450 140,505 Q170,524 202,514 C212,480 232,452 262,432 Z" {W}/>
<!-- casting arm -->
<circle cx="460" cy="292" r="20" {W}/>
<path d="M340,365 C390,360 420,330 432,288 Q460,294 476,314 C456,362 410,400 352,410 Z" {W}/>
{sparkle(492, 238, 16)}{star(530, 196, 14)}{sparkle(466, 190, 10)}{sparkle(540, 262, 8)}
<path d="M478,262 Q500,220 470,214 Q450,214 458,232" {D}/>
<!-- head -->
<circle cx="300" cy="262" r="70" {W}/>
<path d="{hat}" {W}/>
<clipPath id="hat"><path d="{hat}"/></clipPath>
<g clip-path="url(#hat)">{star(300, 150, 16)}{star(330, 80, 10)}{moon(265, 185, 14)}{star(345, 190, 9)}</g>
<ellipse cx="300" cy="206" rx="118" ry="24" {W}/>
{eye(278, 258, 8)}{eye(322, 258, 8)}
<path d="M262,240 Q278,230 292,240 M308,240 Q322,230 338,240" stroke-width="7"/>
<path d="M235,285 C225,380 260,470 300,540 C340,470 375,380 365,285 Q300,325 235,285 Z" {W}/>
<path d="M270,330 Q260,390 285,450 M330,330 Q340,390 315,450 M300,340 V470" {D}/>
<path d="M300,296 C272,288 244,300 240,322 C262,316 284,312 300,306 C316,312 338,316 360,322 C356,300 328,288 300,296 Z" {W}/>
<circle cx="300" cy="284" r="16" {W}/>
""", "Wizard")

# ================= Gnome (portrait) =================
coat = "M300,330 C390,330 430,450 440,600 Q300,630 160,600 C170,450 210,330 300,330 Z"
svg("fantasy_gnome", 600, 800, f"""
{sky(600, sun=(510, 80), clouds=((50, 130, .55),), birds=((250, 70),))}
<path d="M0,690 Q300,670 600,690"/>
{grass_band(0, 600, 740, 12, 26, 6)}
{small_mush(510, 700, 90, 60)}{small_mush(80, 700, 60, 38)}
{stem_flower(40, 790, 90, 22, "daisy")}{stem_flower(560, 790, 70, 20, "round", -1)}
{snail(150, 780)}
<!-- legs and boots -->
<rect x="228" y="595" width="56" height="85" {W}/><rect x="316" y="595" width="56" height="85" {W}/>
<path d="M205,700 C205,670 230,665 280,668 Q298,672 296,700 Z" {W}/>
<path d="M304,700 Q302,672 320,668 C370,665 395,670 395,700 Z" {W}/>
<!-- coat -->
<path d="{coat}" {W}/>
<path d="M166,532 Q300,560 432,532 L436,572 Q300,600 164,572 Z" {W}/>
<rect x="278" y="540" width="44" height="40" rx="6" {W}/><rect x="290" y="552" width="20" height="16" rx="3" {D}/>
<path d="M300,600 V612" {D}/>
<!-- arms -->
{limb("M222,420 Q172,480 186,540", 46)}{limb("M378,420 Q432,450 448,500", 46)}
<circle cx="188" cy="550" r="23" {W}/>
<path d="M452,524 Q460,510 470,524" {D}/>
<path d="M436,530 H476 L470,544 H442 Z" {W}/>
<rect x="440" y="544" width="32" height="42" rx="4" {W}/>
<path d="M456,578 C444,568 452,556 456,550 C460,556 468,568 456,578 Z" {W} {D}/>
<rect x="436" y="586" width="40" height="9" rx="3" {W}/>
<circle cx="452" cy="510" r="23" {W}/>
<!-- head -->
<circle cx="212" cy="282" r="18" {W}/><circle cx="388" cy="282" r="18" {W}/>
<circle cx="300" cy="270" r="85" {W}/>
<circle cx="250" cy="290" r="11" {D}/><circle cx="350" cy="290" r="11" {D}/>
{eye(270, 272, 9)}{eye(330, 272, 9)}
<path d="M200,232 C205,150 265,65 365,35 C335,85 390,160 400,232 Z" {W}/>
<path d="M262,150 L300,140 L296,175 L258,182 Z" {W} {D}/>
<path d="M190,225 Q300,250 410,225 L407,248 Q300,274 193,248 Z" {W}/>
<path d="M205,290 C195,390 250,470 300,520 C350,470 405,390 395,290 Q300,330 205,290 Z" {W}/>
<path d="M240,340 Q245,400 280,460 M360,340 Q355,400 320,460 M300,345 V490" {D}/>
<path d="M300,312 C270,302 236,316 230,340 C255,336 280,330 300,322 C320,330 345,336 370,340 C364,316 330,302 300,312 Z" {W}/>
<circle cx="300" cy="298" r="25" {W}/>
""", "Gnome")

# ================= Treasure chest (landscape) =================
mound = "M275,332 Q290,292 318,300 Q340,268 375,282 Q400,258 430,278 Q462,266 482,296 Q510,290 525,332 Z"
svg("fantasy_treasure_chest", 800, 600, f"""
{sky(800, sun=(700, 70), clouds=((120, 90, .55), (420, 70, .45)), birds=((560, 120),))}
<path d="M0,300 H800"/>
{waves(0, 320, 800, 380, 30, 5, 60)}
<path d="M0,395 Q400,350 800,395 V600 H0 Z" {W}/>
{palm(110, 470, 270, 40)}
{shell(640, 540)}{starfish(700, 470, 26)}{shell(160, 560, .8)}{starfish(90, 530, 28, -70)}
<!-- lid -->
<clipPath id="lid"><path d="M270,332 L258,212 Q400,168 542,212 L530,332 Z"/></clipPath>
<path d="M270,332 L258,212 Q400,168 542,212 L530,332 Z" {W}/>
<g clip-path="url(#lid)" {D}><path d="M250,250 Q400,215 550,250 M250,290 Q400,255 550,290"/></g>
<path d="M296,320 L288,205 M504,320 L512,205" stroke-width="20"/><path d="M296,320 L288,205 M504,320 L512,205" stroke="#fff" stroke-width="10"/>
<!-- treasure -->
<path d="{mound}" {W}/>
{"".join(coin(x, y, 15) for x, y in [(300, 312), (340, 298), (380, 300), (420, 296), (460, 306), (500, 318), (360, 320), (440, 322)])}
{gem(320, 280, 16)}{gem(480, 282, 14)}
<path d="M360,282 L350,226 L378,250 L400,214 L422,250 L450,226 L440,282 Z" {W}/>
<path d="M356,266 H444" {D}/>
{"".join(f'<circle cx="{x}" cy="{y}" r="7" {W}/>' for x, y in [(350, 222), (400, 210), (450, 222)])}
<circle cx="400" cy="262" r="8" {W} {D}/>
<!-- chest -->
<clipPath id="box"><rect x="262" y="330" width="276" height="150" rx="10"/></clipPath>
<rect x="262" y="330" width="276" height="150" rx="10" {W}/>
<g clip-path="url(#box)" {D}><path d="M262,380 H538 M262,430 H538"/></g>
<rect x="292" y="330" width="26" height="150" {W}/><rect x="482" y="330" width="26" height="150" {W}/>
<rect x="262" y="330" width="276" height="20" {W}/>
<rect x="380" y="350" width="40" height="52" rx="6" {W}/>
<circle cx="400" cy="368" r="7" {W} {D}/><path d="M400,374 V388" {D}/>
<!-- necklace and spilled coins -->
<path d="M520,336 C560,380 540,430 575,470" {D}/>
{"".join(f'<circle cx="{x}" cy="{y}" r="7" {W} {D}/>' for x, y in [(528, 346), (542, 366), (548, 390), (548, 414), (556, 438), (568, 458)])}
{"".join(f'<ellipse cx="{x}" cy="{y}" rx="18" ry="8" {W}/>' for x, y in [(300, 505), (350, 520), (470, 512), (520, 535), (420, 540)])}
{gem(250, 500, 13)}{gem(600, 505, 12)}
""", "Treasure chest")

# ================= Mushroom house (landscape) =================
cap = "M180,272 C180,80 620,80 620,272 Q400,306 180,272 Z"
svg("fantasy_mushroom_house", 800, 600, f"""
{sky(800, sun=(720, 70), clouds=((70, 90, .5),), birds=((620, 160),))}
<!-- chimney and smoke -->
<rect x="500" y="110" width="36" height="70" {W}/><rect x="494" y="100" width="48" height="16" rx="4" {W}/>
<circle cx="530" cy="78" r="12" {W} {D}/><circle cx="555" cy="55" r="16" {W} {D}/><circle cx="592" cy="40" r="20" {W} {D}/>
{meadow(800, 480, 3)}
<!-- stem house -->
<path d="M290,270 C280,350 270,420 262,482 H538 C530,420 520,350 510,270 Z" {W}/>
<clipPath id="door"><path d="{arch(363, 375, 74, 107)}"/></clipPath>
<path d="{arch(363, 375, 74, 107)}" {W}/>
<g clip-path="url(#door)" {D}><path d="M388,370 V482 M412,370 V482"/></g>
<circle cx="425" cy="432" r="5" {W}/>
{"".join(f'<circle cx="{x}" cy="350" r="28" {W}/><circle cx="{x}" cy="350" r="20" {W} {D}/><path d="M{x - 20},350 H{x + 20} M{x},330 V370" {D}/>' for x in (318, 482))}
<rect x="284" y="386" width="68" height="18" rx="4" {W}/><rect x="448" y="386" width="68" height="18" rx="4" {W}/>
<g {D}>{daisy(300, 378, 14, 8)}{daisy(336, 376, 12, 8)}{daisy(466, 376, 12, 8)}{daisy(500, 378, 14, 8)}</g>
<!-- cap -->
<clipPath id="cap"><path d="{cap}"/></clipPath>
<path d="{cap}" {W}/>
<g clip-path="url(#cap)">{"".join(f'<circle cx="{x}" cy="{y}" r="{r}" {W}/>' for x, y, r in [(290, 190, 30), (405, 150, 24), (510, 210, 32), (230, 250, 17), (395, 240, 20), (585, 250, 16), (340, 120, 12)])}</g>
<path d="M210,272 Q400,316 590,272" {D}/>
<!-- path and garden -->
{"".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{f(rx * .45)}" {W} {D}/>' for x, y, rx in [(400, 500, 26), (385, 530, 30), (412, 562, 34), (390, 592, 38)])}
{"".join(f'<rect x="{x}" y="430" width="16" height="70" rx="4" {W}/>' for x in (40, 100, 160, 220))}
<path d="M40,450 H236 M40,478 H236" stroke-width="10"/><path d="M40,450 H236 M40,478 H236" stroke="#fff" stroke-width="2"/>
{"".join(f'<rect x="{x}" y="430" width="16" height="70" rx="4" {W}/>' for x in (40, 100, 160, 220))}
{small_mush(620, 505, 60, 40)}{small_mush(690, 500, 40, 26)}
{snail(560, 592)}
{stem_flower(740, 590, 80, 24, "tulip")}{stem_flower(260, 590, 60, 18, "daisy")}{stem_flower(120, 590, 70, 22, "round")}
""", "Mushroom house")

# ================= Pumpkin coach (landscape) =================
body = "M218,300 C218,150 582,150 582,300 C582,420 470,440 400,440 C330,440 218,420 218,300 Z"
cobbles = "".join(f'<rect x="{x + (25 if r % 2 else 0)}" y="{528 + r * 26}" width="44" height="20" rx="7" {W} {D}/>' for r in range(3) for x in range(-20, 800, 52))
svg("fantasy_pumpkin_coach", 800, 600, f"""
{moon(80, 80, 44)}
{"".join(star(x, y, r) for x, y, r in [(220, 60, 16), (600, 50, 18), (760, 140, 14), (40, 250, 14)])}
{"".join(sparkle(x, y, r) for x, y, r in [(330, 40, 12), (640, 300, 10), (150, 180, 10), (480, 80, 10)])}
<!-- castle far away -->
<path d="{crenel(660, 800, 330, 520, 16, 3)}" {W}/>
<rect x="700" y="250" width="56" height="90" {W}/>
<path d="M692,250 L728,190 L764,250 Z" {W}/>{flag(728, 190, 36)}
<path d="{arch(718, 280, 20, 30)}" {W}/><path d="{arch(710, 450, 36, 70)}" {W}/>
<path d="M0,520 H800"/>
{cobbles}
<!-- frame -->
{limb("M180,428 C260,478 540,478 628,430", 22)}
<path d="{spiral(170, 412, 22, 1.6, 90)}"/><path d="{spiral(640, 414, 22, 1.6, -270)}"/>
<!-- pumpkin -->
<clipPath id="pump"><path d="{body}"/></clipPath>
<path d="{body}" {W}/>
<g clip-path="url(#pump)">{"".join(f'<path d="M{400 + d * .5},160 C{400 + d * 1.05},240 {400 + d * 1.05},360 {400 + d * .5},445"/>' for d in (-215, -135, 135, 215))}</g>
<path d="M392,170 C386,128 400,108 430,104 L436,120 C412,124 406,140 412,170 Z" {W}/>
{leaf(416, 130, 72, -20, veins=3)}
<path d="M424,118 C452,86 486,114 466,130 C450,142 442,124 456,118" {D}/>
<path d="M322,412 V272 C322,212 478,212 478,272 V412 Z" {W}/>
<clipPath id="win"><path d="M344,306 V272 C344,238 456,238 456,272 V306 Z"/></clipPath>
<path d="M344,306 V272 C344,238 456,238 456,272 V306 Z" {W}/>
<g clip-path="url(#win)"><path d="M344,240 C360,270 380,280 370,306 H344 Z M456,240 C440,270 420,280 430,306 H456 Z" {W} {D}/></g>
<path d="M340,330 H460 M340,360 H460" {D}/>
<circle cx="456" cy="384" r="7" {W}/>
{star(400, 205, 13)}
<!-- wheels -->
{wheel_svg(240, 444, 74)}{wheel_svg(566, 462, 56)}
{sparkle(170, 300, 14)}{sparkle(620, 250, 12)}
""", "Pumpkin coach")
