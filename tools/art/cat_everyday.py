import math
from lib import W, f, star, eye, cloud
from lib2 import *


# ---------- helpers ----------
def scoop(cx, cy, r, n=6):
    d = [f"M{cx - r},{cy} C{cx - r},{f(cy - r * 1.35)} {cx + r},{f(cy - r * 1.35)} {cx + r},{cy}"]
    step = 2 * r / n
    for i in range(n):
        xa, xb = cx + r - i * step, cx + r - (i + 1) * step
        dd = r * (.35 if i % 2 == 0 else .15)
        d.append(f"C{f(xa)},{f(cy + dd)} {f(xb)},{f(cy + dd)} {f(xb)},{cy}")
    return f'<path d="{" ".join(d)} Z" {W}/>'


def duck(x, y, s=1.0):
    p = lambda dx, dy: f"{f(x + dx * s)},{f(y + dy * s)}"
    return (f'<path d="M{p(-46, -14)} L{p(-34, -4)} C{p(-40, 22)} {p(30, 30)} {p(44, 0)} C{p(30, -6)} {p(10, -6)} {p(0, -6)} Z" {W}/>'
            f'<path d="M{p(-16, 0)} Q{p(0, 14)} {p(18, 2)}" {D}/>'
            f'<circle cx="{f(x + 22 * s)}" cy="{f(y - 26 * s)}" r="{f(20 * s)}" {W}/>'
            f'<path d="M{p(38, -30)} L{p(60, -24)} L{p(38, -18)} Z" {W}/>'
            f'<circle cx="{f(x + 28 * s)}" cy="{f(y - 32 * s)}" r="{f(3 * s)}" fill="#000"/>')


def boot(x, y):
    return (f'<path d="M{x},{y - 120} H{x + 56} V{y - 36} Q{x + 56},{y - 18} {x + 84},{y - 16} Q{x + 106},{y - 14} {x + 106},{y} H{x} Z" {W}/>'
            f'<rect x="{x - 4}" y="{y - 128}" width="64" height="20" rx="5" {W}/>'
            f'<path d="M{x},{y - 10} H{x + 106}" {D}/>{heart(x + 28, y - 70, 12)}')


def pencil(x, y, length, rot):
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x}" y="{y - 12}" width="{length}" height="24" {W}/>'
            f'<path d="M{x + length},{y - 12} L{x + length + 36},{y} L{x + length},{y + 12} Z" {W}/>'
            f'<path d="M{x + length + 24},{y - 4} L{x + length + 36},{y} L{x + length + 24},{y + 4} Z" fill="#000"/>'
            f'<rect x="{x - 22}" y="{y - 12}" width="24" height="24" rx="6" {W}/><path d="M{x},{y - 4} H{x + length} M{x},{y + 4} H{x + length}" {D}/></g>')


def small_bow(cx, cy, s=1.0):
    return (f'<path d="M{cx},{cy} C{f(cx - 44 * s)},{f(cy - 38 * s)} {f(cx - 54 * s)},{f(cy + 20 * s)} {cx},{cy} Z" {W}/>'
            f'<path d="M{cx},{cy} C{f(cx + 44 * s)},{f(cy - 38 * s)} {f(cx + 54 * s)},{f(cy + 20 * s)} {cx},{cy} Z" {W}/>'
            f'<path d="M{cx},{cy} L{f(cx - 22 * s)},{f(cy + 46 * s)} M{cx},{cy} L{f(cx + 24 * s)},{f(cy + 44 * s)}" stroke-width="6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{f(9 * s)}" {W}/>')


def ball(cx, cy, r, cid):
    return (f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" {W}/>'
            f'<g clip-path="url(#{cid})"><path d="M{cx},{cy - r} C{f(cx - r * .9)},{f(cy - r * .4)} {f(cx - r * .9)},{f(cy + r * .4)} {cx},{cy + r} '
            f'M{cx},{cy - r} C{f(cx + r * .9)},{f(cy - r * .4)} {f(cx + r * .9)},{f(cy + r * .4)} {cx},{cy + r} M{cx - r},{cy} H{cx + r}"/></g>')


# ================= Teddy bear (portrait) =================
svg("everyday_teddy_bear", 600, 800, f"""
<!-- window and picture -->
<rect x="50" y="70" width="160" height="180" {W}/>
<path d="M130,70 V250 M50,160 H210" {D}/>
<path d="M30,55 Q60,150 38,265 H70 Q90,150 66,55 Z M194,55 Q170,150 190,265 H222 Q200,150 230,55 Z" {W}/>
<rect x="24" y="44" width="212" height="14" rx="5" {W}/>
<rect x="410" y="90" width="140" height="110" {W}/><rect x="424" y="104" width="112" height="82" {D}/>
{heart(480, 148, 22)}
<path d="M0,560 H600"/>
<!-- rug and toys -->
<ellipse cx="300" cy="705" rx="285" ry="62" {W}/><ellipse cx="300" cy="705" rx="235" ry="46" {D}/><ellipse cx="300" cy="705" rx="175" ry="32" {D}/>
{ball(85, 650, 50, "ball")}
<rect x="455" y="612" width="84" height="76" rx="6" {W}/>{heart(497, 652, 18)}
<rect x="470" y="540" width="62" height="72" rx="6" {W}/>{star(501, 576, 20)}
<!-- teddy -->
<circle cx="205" cy="165" r="44" {W}/><circle cx="205" cy="165" r="24" {D}/>
<circle cx="395" cy="165" r="44" {W}/><circle cx="395" cy="165" r="24" {D}/>
<ellipse cx="300" cy="480" rx="125" ry="135" {W}/>
<ellipse cx="300" cy="505" rx="78" ry="85" {W}/>
<g transform="rotate(12 338 488)"><rect x="320" y="470" width="36" height="36" {W}/>
<path d="M326,476 l6,6 M350,476 l-6,6 M326,500 l6,-6 M350,500 l-6,-6" {D}/></g>
{"".join(f'<ellipse cx="{x}" cy="615" rx="62" ry="70" {W}/><ellipse cx="{x}" cy="632" rx="32" ry="36" {D}/>'
         f'<circle cx="{x - 25}" cy="586" r="9" {D}/><circle cx="{x}" cy="576" r="9" {D}/><circle cx="{x + 25}" cy="586" r="9" {D}/>' for x in (205, 395))}
<ellipse cx="180" cy="440" rx="40" ry="82" transform="rotate(28 180 440)" {W}/>
<ellipse cx="420" cy="440" rx="40" ry="82" transform="rotate(-28 420 440)" {W}/>
<circle cx="300" cy="255" r="108" {W}/>
<ellipse cx="300" cy="302" rx="50" ry="38" {W}/>
<ellipse cx="300" cy="285" rx="16" ry="11" fill="#000"/>
<path d="M300,296 V312 M300,312 Q288,326 276,316 M300,312 Q312,326 324,316"/>
{eye(260, 238, 12)}{eye(340, 238, 12)}
<circle cx="236" cy="292" r="13" {D}/><circle cx="364" cy="292" r="13" {D}/>
<path d="M300,366 L254,340 V392 Z" {W}/><path d="M300,366 L346,340 V392 Z" {W}/><circle cx="300" cy="366" r="12" {W}/>
""", "Teddy bear")

# ================= Playground (landscape) =================
rungs = " ".join(f"M{f(560 + (480 - y) / 230 * 15)},{y} H{f(610 + (480 - y) / 230 * 15)}" for y in range(300, 470, 40))
sand = "M58,530 H302 L322,572 H32 Z"
svg("everyday_playground", 800, 600, f"""
{sky(800, sun=(720, 70), clouds=((90, 90, .55), (420, 70, .45)), birds=((560, 140),))}
{tree(40, 480, 210, 3)}
<path d="M0,480 Q400,465 800,480 V600 H0 Z" {W}/>
<!-- swings -->
<path d="M235,198 V380 M285,198 V380 M335,198 V360 M385,198 V360" stroke-width="4"/>
<rect x="222" y="378" width="76" height="14" rx="5" {W}/><rect x="322" y="358" width="76" height="14" rx="5" {W}/>
{limb("M110,480 L170,190", 18)}{limb("M230,480 L170,190", 18)}{limb("M390,480 L450,190", 18)}{limb("M510,480 L450,190", 18)}
{limb("M158,190 H462", 22)}
<!-- slide -->
{limb("M560,480 L575,250", 14)}{limb("M610,480 L625,250", 14)}
<path d="{rungs}" stroke-width="6"/>
<path d="M565,238 V196 H650 V238" stroke-width="6"/>
<rect x="558" y="236" width="96" height="16" rx="4" {W}/>
<path d="M648,246 C705,250 722,460 792,466 L794,490 C700,490 690,292 648,272 Z" {W}/>
<path d="M650,259 C700,268 708,470 792,478" {D}/>
<!-- sandbox -->
<path d="M40,520 H320 L350,586 H10 Z" {W}/>
<clipPath id="sand"><path d="{sand}"/></clipPath><path d="{sand}" {W}/>
<g clip-path="url(#sand)">{dots(30, 530, 330, 575, 22, 2)}</g>
<path d="{crenel(82, 132, 520, 556, 12, 2)}" {W}/>{flag(107, 508, 30)}
<path d="M180,518 H234 L227,562 H187 Z" {W}/><path d="M184,520 Q207,490 230,520" {D}/>
{limb("M262,556 L300,508", 10)}<ellipse cx="256" cy="562" rx="14" ry="9" {W}/>
{grass_band(360, 800, 596, 12, 22, 4)}
{stem_flower(420, 600, 60, 18, "daisy")}{stem_flower(520, 600, 50, 16, "tulip")}{stem_flower(740, 600, 60, 18, "round")}
""", "Playground")

# ================= Ice cream (portrait) =================
cone = "M215,445 L300,772 L385,445 Z"
sprinkles = "".join(f'<rect x="{x}" y="{y}" width="16" height="6" rx="3" transform="rotate({a} {x + 8} {y + 3})" {W} {D}/>'
                    for x, y, a in [(250, 200, 30), (290, 180, -20), (330, 200, 60), (270, 225, -50), (320, 228, 10), (350, 222, -35)])
svg("everyday_ice_cream", 600, 800, f"""
{fancy_sun(510, 80, 30)}
{heart(80, 90, 20)}{heart(520, 320, 16)}{heart(70, 300, 14)}
{"".join(sparkle(x, y, r) for x, y, r in [(170, 60, 12), (440, 170, 12), (500, 480, 10), (110, 200, 10)])}
<clipPath id="cone"><path d="{cone}"/></clipPath>
<path d="{cone}" {W}/>
{inside("cone", stripes(200, 440, 400, 780, 26, 60) + stripes(200, 440, 400, 780, 26, 120))}
{scoop(300, 445, 105)}
{"".join(f'<circle cx="{x}" cy="{y}" r="7" {W} {D}/>' for x, y in [(240, 400), (290, 410), (340, 395), (365, 425), (265, 430)])}
<rect x="368" y="300" width="26" height="96" rx="4" transform="rotate(28 381 348)" {W}/>
<path d="M372,318 L392,322 M368,340 L388,344 M364,362 L384,366" {D} transform="rotate(28 381 348)"/>
{scoop(300, 338, 95)}
<path d="M240,300 Q260,290 270,305 M320,290 Q335,280 345,296" {D}/>
{scoop(300, 242, 80)}
{sprinkles}
<path d="M300,122 Q306,96 328,86" stroke-width="5"/>
<circle cx="300" cy="146" r="25" {W}/><path d="M288,138 Q292,130 300,130" {D}/>
<!-- popsicle -->
<rect x="95" y="600" width="30" height="96" rx="10" {W}/>
<path d="M58,612 V470 C58,410 162,410 162,470 V612 Z" {W}/>
<path d="M58,520 Q110,535 162,520 M58,560 Q110,575 162,560" {D}/>
<path d="M80,450 Q86,432 100,428" {D}/>
<!-- cup -->
{scoop(490, 628, 60, 4)}
<path d="M555,596 L590,540" stroke-width="10"/><path d="M555,596 L590,540" stroke="#fff" stroke-width="2"/>
<ellipse cx="594" cy="532" rx="10" ry="16" transform="rotate(32 594 532)" {W}/>
<path d="M425,628 H555 L538,710 H442 Z" {W}/>
<path d="M432,660 H548" {D}/>
""", "Ice cream")

# ================= Umbrella (landscape) =================
pts = [170 + i * 92 for i in range(6)]
canopy = "M170,270 A230,180 0 0,1 630,270 " + " ".join(f"Q{(pts[5 - i] + pts[4 - i]) / 2},246 {pts[4 - i]},270" for i in range(5)) + " Z"
ribs = " ".join(f"M400,92 Q{f((400 + x) / 2 + (x - 400) * .25)},140 {x},270" for x in pts[1:5])
svg("everyday_umbrella", 800, 600, f"""
{cloud(30, 110, .85)}{cloud(560, 90, .7)}
{"".join(drop(x, y, 12) for x, y in [(60, 160), (110, 205), (160, 150), (90, 250), (660, 150), (700, 195), (745, 140), (640, 215), (760, 250)])}
{drop(165, 300, 10)}{drop(640, 312, 10)}
<rect x="394" y="70" width="12" height="24" rx="4" {W}/>
<path d="{canopy}" {W}/>
<path d="{ribs}"/>
{limb("M400,266 V470 Q400,510 368,510 Q340,510 340,482", 16)}
<path d="M0,520 Q400,505 800,520"/>
<ellipse cx="430" cy="540" rx="170" ry="32" {W}/><ellipse cx="430" cy="540" rx="100" ry="16" {D}/><ellipse cx="430" cy="540" rx="40" ry="7" {D}/>
{drop(280, 500, 9)}{drop(580, 498, 9)}
{duck(470, 532, .9)}
{boot(685, 515)}{boot(610, 528)}
{grass_band(0, 240, 600, 12, 24, 3)}{stem_flower(60, 600, 70, 20, "tulip")}{stem_flower(180, 600, 55, 18, "daisy")}
""", "Umbrella")

# ================= Bathtub (landscape) =================
tub = "M120,300 H680 Q690,300 690,312 Q680,470 560,490 H240 Q120,470 110,312 Q110,300 120,300 Z"
svg("everyday_bathtub", 800, 600, f"""
<clipPath id="wall"><rect x="0" y="0" width="800" height="520"/></clipPath>
<g clip-path="url(#wall)" {D}><path d="{" ".join(f"M{x},0 V520" for x in range(60, 800, 80))} {" ".join(f"M0,{y} H800" for y in range(60, 520, 80))}"/></g>
<path d="M0,520 H800"/>
<path d="M0,560 H800 M200,520 L180,600 M420,520 L420,600 M640,520 L660,600" {D}/>
<!-- towel -->
<path d="M690,150 H784" stroke-width="10"/>
<rect x="702" y="150" width="70" height="150" rx="4" {W}/><path d="M702,262 H772 M702,276 H772" {D}/>
<!-- faucet -->
<circle cx="80" cy="190" r="13" {W}/><circle cx="122" cy="190" r="13" {W}/>
{limb("M50,214 H150 Q176,214 176,240 V262", 20)}
{drop(176, 282, 9)}
<!-- tub -->
<ellipse cx="220" cy="502" rx="24" ry="15" {W}/><ellipse cx="580" cy="502" rx="24" ry="15" {W}/>
<path d="{tub}" {W}/>
<path d="M150,340 Q400,360 650,340" {D}/>
{"".join(f'<circle cx="{x}" cy="{y}" r="{r}" {W}/>' for x, y, r in [(160, 290, 26), (205, 278, 32), (255, 286, 26), (300, 272, 34), (350, 284, 28), (400, 270, 32), (450, 282, 28), (500, 272, 30), (550, 284, 26), (600, 276, 30), (645, 290, 24), (240, 250, 20), (350, 246, 22), (470, 248, 18)])}
<rect x="100" y="292" width="600" height="24" rx="12" {W}/>
{duck(560, 250, 1.1)}
{"".join(f'<circle cx="{x}" cy="{y}" r="{r}" {W}/><path d="M{x - r * .5},{y - r * .2} Q{x - r * .45},{y - r * .55} {x - r * .1},{y - r * .6}" {D}/>' for x, y, r in [(300, 160, 22), (370, 110, 14), (430, 175, 18), (240, 90, 12), (620, 140, 16), (200, 180, 10)])}
<rect x="260" y="540" width="280" height="38" rx="12" {W}/>
<path d="{" ".join(f"M{x},542 V576" for x in range(290, 540, 30))}" {D}/>
""", "Bathtub")

# ================= School cone (portrait) =================
cone = "M150,265 L300,775 L450,265 Z"
svg("everyday_school_cone", 600, 800, f"""
{"".join(star(x, y, r) for x, y, r in [(70, 80, 20), (530, 90, 22), (60, 400, 16), (540, 420, 14), (90, 600, 12)])}
{"".join(sparkle(x, y, r) for x, y, r in [(170, 50, 12), (450, 60, 10), (520, 260, 12), (70, 250, 10)])}
<clipPath id="cone"><path d="{cone}"/></clipPath>
<path d="{cone}" {W}/>
<g clip-path="url(#cone)">
{"".join(star(x, y, r) for x, y, r in [(225, 350, 24), (370, 380, 20), (300, 560, 26), (250, 640, 14), (340, 680, 12), (300, 330, 10)])}
<path d="{zigzag(140, 460, 450, 14, 24)} {zigzag(140, 460, 490, 14, 24)}"/>
{dots(150, 600, 460, 600, 30, 6)}
</g>
<path d="M160,265 C140,200 190,130 270,108 L300,98 L330,108 C410,130 460,200 440,265 Z" {W}/>
<path d="M220,252 C215,200 240,150 280,115 M300,252 V112 M380,252 C385,200 360,150 320,115" {D}/>
<path d="M286,92 C268,52 300,36 300,36 C300,36 332,52 314,92 Z" {W}/>
<rect x="274" y="86" width="52" height="18" rx="6" {W}/>
{small_bow(300, 96, .9)}
<path d="M140,258 Q300,290 460,258 L455,292 Q300,326 145,292 Z" {W}/>
<path d="M144,276 Q300,308 457,276" {D}/>
<path d="M0,775 H600"/>
{pencil(40, 740, 140, -8)}{pencil(340, 758, 100, 4)}
{apple(545, 735, 28)}
""", "School cone")

# ================= Breakfast (landscape) =================
svg("everyday_breakfast", 800, 600, f"""
<!-- window -->
<rect x="300" y="40" width="200" height="160" {W}/><path d="M400,40 V200 M300,120 H500" {D}/>
{cloud(330, 100, .3)}{cloud(420, 160, .25)}
<path d="M280,30 Q310,120 290,215 H322 Q338,120 316,30 Z M520,30 Q490,120 510,215 H478 Q462,120 484,30 Z" {W}/>
<rect x="272" y="22" width="256" height="12" rx="5" {W}/>
<!-- table -->
<rect x="0" y="430" width="800" height="18" {W}/>
<clipPath id="cloth"><rect x="0" y="448" width="800" height="152"/></clipPath>
<rect x="0" y="448" width="800" height="152" {W}/>
<g clip-path="url(#cloth)" {D}><path d="{" ".join(f"M{x},448 V600" for x in range(20, 800, 40))} {" ".join(f"M0,{y} H800" for y in range(468, 600, 40))}"/></g>
<!-- cup -->
<path d="M150,295 C140,275 165,262 152,242 M180,295 C170,275 195,262 182,242 M210,295 C200,275 225,262 212,242"/>
<ellipse cx="170" cy="428" rx="88" ry="12" {W}/>
{limb("M226,334 C278,334 278,398 220,394", 18)}
<path d="M110,310 H230 L222,412 Q170,428 118,412 Z" {W}/>
{heart(170, 360, 20)}
<!-- plate -->
<ellipse cx="390" cy="422" rx="150" ry="20" {W}/>
{"".join(f'<path d="M{x},418 V{t + 30} C{x - 12},{t} {x + 20},{t - 18} {x + 46},{t} C{x + 72},{t - 18} {x + 104},{t} {x + 92},{t + 30} V418 Z" {W}/>'
         f'<path d="M{x + 12},418 V{t + 34} C{x + 6},{t + 14} {x + 26},{t + 6} {x + 46},{t + 14} C{x + 66},{t + 6} {x + 86},{t + 14} {x + 80},{t + 34} V418" {D}/>' for x, t in [(282, 305), (318, 326)])}
<path d="M420,418 C414,398 446,390 466,398 C490,388 520,400 514,418 Z" {W}/>
<ellipse cx="466" cy="407" rx="18" ry="9" {W}/>
<!-- juice -->
{limb("M612,300 L644,226", 10)}
<path d="M565,270 H635 L626,420 H574 Z" {W}/><path d="M567,300 H633" {D}/>
<path d="M548,272 A22,22 0 0,1 592,272 Z" {W}/><path d="M570,272 V252 M570,272 L555,258 M570,272 L585,258" {D}/>
<!-- jam -->
<rect x="672" y="350" width="58" height="72" rx="10" {W}/>
<rect x="668" y="330" width="66" height="22" rx="5" {W}/>
<rect x="682" y="370" width="38" height="32" rx="4" {W} {D}/>{heart(701, 386, 9)}
""", "Breakfast")

# ================= Sandcastle (landscape) =================
svg("everyday_sandcastle", 800, 600, f"""
{fancy_sun(720, 70, 30)}{cloud(230, 80, .5)}{bird(470, 70)}{bird(500, 92, .7)}
<path d="M0,300 H800"/>
{waves(0, 320, 800, 370, 25, 5, 60)}
<path d="M0,385 Q400,355 800,385 V600 H0 Z" {W}/>
<!-- umbrella -->
<path d="M120,580 L150,240"/>
<path d="M30,280 C50,170 250,150 275,250 Z" {W}/>
<path d="M150,180 Q110,220 95,272 M150,180 Q170,220 185,262 M150,180 Q220,200 238,255" {D}/>
<!-- castle -->
<path d="M296,525 Q296,482 330,480 H560 Q594,482 594,525 Z" {W}/>
<path d="{crenel(405, 485, 290, 410, 18, 2)}" {W}/>{flag(445, 272, 40)}
<path d="{crenel(350, 540, 400, 484, 18, 3)}" {W}/>
<path d="{crenel(318, 382, 340, 484, 16, 2)}" {W}/>{flag(350, 324, 40)}
<path d="{crenel(508, 572, 340, 484, 16, 2)}" {W}/>{flag(540, 324, 40)}
<path d="{arch(335, 380, 30, 40)}" {W}/><path d="{arch(525, 380, 30, 40)}" {W}/><path d="{arch(430, 320, 30, 44)}" {W}/>
<path d="{arch(422, 432, 46, 52)}" {W}/>
{shell(395, 455, .6)}{shell(500, 455, .6)}
{"".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#000"/>' for x, y in [(330, 510), (370, 500), (520, 505), (560, 512), (360, 440), (530, 450)])}
<!-- toys -->
{ball(240, 530, 42, "bb")}
<path d="M650,560 H730 L718,500 H662 Z" {W}/>
<path d="M650,500 H730" {D}/><path d="M656,502 Q690,450 724,502" {D}/>
{limb("M760,560 L780,440", 12)}<path d="M748,560 L772,560 L776,600 L744,600 Z" {W}/>
{starfish(330, 572, 24)}{shell(600, 580, .8)}{starfish(720, 410, 18, -60)}
""", "Sandcastle")

# ================= Fruit bowl (landscape) =================
front = "M180,380 Q400,412 620,380 Q610,560 400,568 Q190,560 180,380 Z"
svg("everyday_fruit_bowl", 800, 600, f"""
<path d="M0,520 H800"/>
<path d="M0,550 Q200,540 400,552 Q600,564 800,548 M0,580 Q250,572 500,584 Q650,590 800,578" {D}/>
<ellipse cx="400" cy="380" rx="220" ry="32" {W}/>
<!-- pear -->
<path d="M250,226 C228,228 232,260 238,275 C208,295 198,350 250,374 C302,350 292,295 262,275 C268,260 272,228 250,226 Z" {W}/>
<path d="M250,228 Q252,212 262,204" stroke-width="5"/>{leaf(256, 214, 34, -30, veins=1)}
<!-- grapes -->
{"".join(f'<circle cx="{x}" cy="{y}" r="19" {W}/>' for x, y in [(520, 300), (556, 298), (590, 304), (538, 330), (574, 332), (604, 336), (556, 362), (590, 364)])}
<path d="M556,282 Q560,262 574,256" stroke-width="5"/>{leaf(566, 266, 40, -10, veins=2)}
<!-- orange and apple -->
<circle cx="420" cy="330" r="54" {W}/>
{"".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#000"/>' for x, y in [(395, 310), (440, 305), (425, 340), (400, 355), (450, 345), (415, 290)])}
{leaf(420, 278, 40, -60, veins=2)}
{apple(320, 342, 42)}
<path d="M296,300 C336,246 440,236 502,272 C492,276 484,282 480,290 C430,264 350,272 310,312 Z" {W}/>
<path d="M502,272 L514,266 M310,312 L300,320" stroke-width="6"/>
<path d="M330,292 C370,262 430,258 472,270" {D}/>
<!-- bowl -->
<ellipse cx="400" cy="572" rx="80" ry="14" {W}/>
<clipPath id="bowl"><path d="{front}"/></clipPath>
<path d="{front}" {W}/>
<g clip-path="url(#bowl)" {D}><path d="M190,440 Q400,474 610,440 M200,480 Q400,512 600,480"/>{"".join(f'<circle cx="{x}" cy="{f(460 + 4 * math.sin(x / 30))}" r="6"/>' for x in range(230, 580, 40))}</g>
<!-- on the table -->
<path d="M632,470 C626,500 640,526 656,536 C672,526 686,500 680,470 Q656,460 632,470 Z" {W}/>
<path d="M632,470 L640,456 L650,468 L658,452 L666,468 L676,456 L680,470" {W} {D}/>
{"".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#000"/>' for x, y in [(645, 485), (665, 488), (655, 505), (643, 502), (668, 506), (656, 522)])}
<path d="M120,470 Q140,420 170,410 M160,474 Q160,430 170,410" stroke-width="5"/>
<circle cx="120" cy="490" r="22" {W}/><circle cx="162" cy="494" r="22" {W}/>
{leaf(170, 410, 40, -20, veins=2)}
""", "Fruit bowl")
