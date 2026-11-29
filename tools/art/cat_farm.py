import math
from lib import W, f, star, eye, cloud
from lib2 import *


def meadow(w, ground, seed=1, flowers=()):
    out = [f'<path d="M0,{ground} Q{w / 2},{ground - 18} {w},{ground}"/>', grass_band(0, w, ground + 50, 15, 24, seed)]
    for x, h, r, kind in flowers:
        out.append(stem_flower(x, ground + 50, h, r, kind))
    return "".join(out)


def fence(x0, x1, ground, h=80, step=55):
    posts = "".join(f'<path d="M{x},{ground} V{ground - h} L{x + 10},{ground - h - 13} L{x + 20},{ground - h} V{ground} Z" {W}/>' for x in range(x0, x1, step))
    return posts + f'<rect x="{x0 - 10}" y="{ground - h + 15}" width="{x1 - x0 + 10}" height="13" {W}/><rect x="{x0 - 10}" y="{ground - 35}" width="{x1 - x0 + 10}" height="13" {W}/>'


def sky(w, sun=(720, 75), clouds=((140, 90, .6), (420, 70, .5)), birds=((560, 60),)):
    out = [fancy_sun(sun[0], sun[1], 32)] if sun else []
    out += [cloud(x, y, s) for x, y, s in clouds]
    out += [bird(x, y) + bird(x + 35, y + 22, .7) for x, y in birds]
    return "".join(out)


# ================= Pig =================
def pig(cid):
    return f"""
<rect x="270" y="410" width="36" height="70" rx="12" {W}/><rect x="460" y="410" width="36" height="70" rx="12" {W}/>
<path d="M210,330 C185,320 180,295 200,290 C215,288 215,305 203,308" stroke-width="5"/>
<clipPath id="{cid}"><ellipse cx="380" cy="360" rx="175" ry="115"/></clipPath>
<ellipse cx="380" cy="360" rx="175" ry="115" {W}/>
<g clip-path="url(#{cid})">
<path d="M250,420 C280,390 330,400 340,440 C345,470 280,490 250,460 Z M420,260 C450,240 500,255 495,285 C490,310 440,310 425,295 Z"/>
<path d="M300,300 Q310,290 320,300 M380,330 Q390,320 400,330 M330,380 Q340,370 350,380" {D}/>
</g>
<rect x="240" y="420" width="38" height="72" rx="12" {W}/><rect x="430" y="420" width="38" height="72" rx="12" {W}/>
<path d="M240,476 H278 M430,476 H468 M259,492 V478 M449,492 V478" {D}/>
<path d="M500,220 L520,165 L560,215 Z M600,215 L640,165 L655,225 Z" {W}/>
<path d="M515,205 L522,180 L542,208 M613,208 L635,182 L640,212" {D}/>
<circle cx="580" cy="295" r="88" {W}/>
<ellipse cx="655" cy="320" rx="42" ry="32" {W}/>
<ellipse cx="644" cy="320" rx="7" ry="11" fill="#000"/><ellipse cx="668" cy="320" rx="7" ry="11" fill="#000"/>
{eye(560, 270, 12)}{eye(615, 262, 11)}
<path d="M540,245 Q558,235 575,245 M600,238 Q615,230 630,240" {D}/>
<path d="M590,360 Q615,378 640,362"/>
<circle cx="535" cy="320" r="16" {D}/>
"""


svg("farm_pig", 800, 600, f"""
{sky(800)}
{hills(800, 300, 40, 4)}
<!-- fence with planks -->
<clipPath id="planks"><rect x="0" y="230" width="800" height="150"/></clipPath>
{"".join(f'<path d="M{x},380 V250 Q{x + 22},228 {x + 44},250 V380 Z" {W}/>' for x in range(0, 800, 50))}
<g {D}>{"".join(f'<circle cx="{x + 22}" cy="{y}" r="4"/>' for x in range(0, 800, 50) for y in (275, 345))}</g>
<!-- trough -->
<path d="M30,420 L50,470 H210 L230,420 Z" {W}/>
<rect x="20" y="408" width="220" height="16" {W}/>
<path d="M60,470 V495 M200,470 V495" stroke-width="9"/>
{"".join(f'<circle cx="{x}" cy="402" r="16" {W}/><path d="M{x},386 Q{x + 4},376 {x + 10},374" {D}/>' for x in (80, 120, 165, 200))}
<!-- mud puddle -->
<path d="M220,520 C200,480 300,465 400,470 C520,465 640,480 620,515 C600,550 250,555 220,520 Z" {W}/>
<path d="M280,505 Q300,495 320,505 M470,500 Q490,490 510,500" {D}/>
{"".join(f'<circle cx="{x}" cy="{y}" r="{r}" {W} {D}/>' for x, y, r in [(205, 470, 8), (640, 470, 7), (190, 495, 5), (660, 495, 5)])}
<g transform="translate(0,-10)">{pig("pigbody")}</g>
<!-- piglet -->
<g transform="translate(560,330) scale(.42)">{pig("pigletbody")}</g>
{meadow(800, 540, 3, [(80, 55, 16, "daisy"), (720, 60, 16, "tulip"), (150, 45, 14, "round")])}
""", "Pig")

# ================= Horse =================
svg("farm_horse", 800, 600, f"""
{sky(800, sun=(80, 75), clouds=((300, 80, .55), (560, 60, .5)), birds=((420, 110),))}
<!-- stable -->
<path d="M560,400 V200 L680,130 L800,200 V400 Z" {W}/>
<clipPath id="stable"><path d="M560,400 V200 L680,130 L800,200 V400 Z"/></clipPath>
{inside("stable", stripes(560, 130, 800, 400, 18, 0))}
<path d="M550,206 L680,120 L810,206" stroke-width="10"/><path d="M550,206 L680,120 L810,206" stroke="#fff" stroke-width="3"/>
<rect x="625" y="270" width="110" height="130" {W}/>
<path d="M625,335 H735 M625,270 L735,335 M735,270 L625,335"/>
<circle cx="680" cy="210" r="22" {W}/><path d="M680,188 V232 M658,210 H702" {D}/>
{fence(20, 560, 420, 75, 60)}
<!-- tail -->
<path d="M240,290 C190,300 170,360 180,440 C200,420 205,450 225,430 C230,400 240,360 255,320 Z" {W}/>
<path d="M230,310 C205,340 195,380 195,420 M245,320 C228,350 220,390 222,420" {D}/>
<!-- far legs -->
<path d="M300,380 L298,505 H332 L334,380 Z M512,380 L514,505 H548 L546,380 Z" {W}/>
<!-- body -->
<path d="M240,300 C240,250 290,232 360,232 L500,232 C560,232 590,258 590,308 C590,358 560,392 500,392 L320,392 C270,392 240,360 240,300 Z" {W}/>
<!-- blanket and saddle -->
<clipPath id="blanket"><path d="M330,232 H470 V330 Q400,350 330,330 Z"/></clipPath>
<path d="M330,232 H470 V330 Q400,350 330,330 Z" {W}/>
{inside("blanket", "".join(f'<path d="{zigzag(320, 480, y, 7, 12)}"/>' for y in range(250, 345, 20)))}
<path d="M350,232 C350,200 450,200 450,232 Z" {W}/>
<path d="M400,232 V300" {D}/><rect x="390" y="300" width="20" height="26" rx="4" {W} {D}/>
<!-- near legs -->
<path d="M270,380 L268,512 H304 L306,380 Z M480,380 L482,512 H518 L516,380 Z" {W}/>
<path d="M268,492 H304 M482,492 H518 M298,485 H332 M514,485 H548"/>
<!-- neck and head -->
<path d="M515,250 L578,140 C588,118 622,113 642,130 L662,172 L592,292 Z" {W}/>
<path d="M612,118 L606,82 L634,110 Z" {W}/>
<path d="M600,122 C620,96 662,100 692,140 L732,200 C748,226 732,252 706,250 C690,249 680,242 670,232 L622,182 C602,162 590,142 600,122 Z" {W}/>
<ellipse cx="714" cy="228" rx="27" ry="23" {W}/>
<ellipse cx="722" cy="222" rx="6" ry="4" fill="#000"/>
<path d="M700,244 Q712,250 724,246" {D}/>
{eye(642, 152, 11)}
<path d="M628,138 Q642,130 656,140" {D}/>
<path d="M650,180 L700,205 M640,195 L680,235" {D}/>
<!-- mane -->
<path d="M606,112 C580,110 570,135 580,150 C555,155 548,180 560,195 C535,200 528,225 540,240 C518,248 515,270 530,280 L560,250 L595,180 L615,128 Z" {W}/>
<path d="M600,125 C590,135 585,145 586,150 M575,165 C566,175 562,185 563,195 M552,215 C545,225 542,235 544,240" {D}/>
<path d="M620,112 C630,95 650,95 655,110 C640,108 630,112 625,125 Z" {W}/>
{meadow(800, 520, 6, [(60, 50, 16, "daisy"), (420, 55, 15, "round"), (760, 50, 14, "tulip")])}
{tuft(200, 545)}{tuft(620, 545)}
""", "Horse")

# ================= Chicken =================
def chick(x, y, s=1.0, cid=""):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="34" ry="28" {W}/><circle cx="26" cy="-30" r="22" {W}/>'
            f'<path d="M45,-33 L62,-28 L45,-22 Z" {W} {D}/><circle cx="30" cy="-35" r="4" fill="#000"/>'
            f'<path d="M-20,-5 Q-5,10 12,-5" {D}/><path d="M-8,28 L-12,42 M10,28 L12,42 M-16,42 H-6 M6,42 H18" {D}/>'
            f'<path d="M20,-52 Q26,-62 30,-52" {D}/></g>')


hen_body = 'cx="280" cy="470" rx="160" ry="125"'
svg("farm_chicken", 600, 800, f"""
{fancy_sun(520, 70, 30)}{cloud(90, 90, .55)}
<!-- coop -->
<path d="M20,520 V300 L130,220 L240,300 V520 Z" {W}/>
<clipPath id="coop"><path d="M20,520 V300 L130,220 L240,300 V520 Z"/></clipPath>
{inside("coop", bricks(20, 220, 240, 520, 60, 30))}
<path d="M5,310 L130,210 L255,310" stroke-width="12"/><path d="M5,310 L130,210 L255,310" stroke="#fff" stroke-width="4"/>
<path d="M95,520 V420 Q130,380 165,420 V520 Z" {W}/>
<circle cx="130" cy="320" r="26" {W}/><path d="M130,294 V346 M104,320 H156" {D}/>
<path d="M165,520 L240,600 L260,590 L185,510" {W}/>
<path d="M190,530 L180,540 M205,548 L195,558 M220,565 L210,575 M235,582 L225,592" {D}/>
<!-- tail feathers -->
<path d="M150,430 C90,380 80,300 120,270 C140,320 160,360 190,390 Z" {W}/>
<path d="M140,450 C70,440 30,370 50,330 C90,370 130,400 175,420 Z" {W}/>
<path d="M170,410 C150,330 170,260 210,250 C215,310 220,350 230,390 Z" {W}/>
<path d="M125,300 Q140,350 175,395 M65,350 Q100,390 160,425 M205,275 Q205,330 220,385" {D}/>
<!-- legs -->
<path d="M240,585 V650 M320,585 V650" stroke-width="7"/>
<path d="M240,650 L215,665 M240,650 L240,670 M240,650 L262,664 M320,650 L295,665 M320,650 L320,670 M320,650 L342,664" {D}/>
<!-- neck -->
<path d="M372,320 C365,360 360,390 345,440 L465,440 C455,390 462,360 468,320 Z" {W}/>
<!-- body -->
<clipPath id="hen"><ellipse {hen_body}/></clipPath>
<ellipse {hen_body} {W}/>
{inside("hen", scales(140, 520, 440, 600, 18))}
<!-- wing -->
<clipPath id="wing"><path d="M200,430 C230,380 330,390 360,440 C370,500 300,540 230,520 C200,505 190,465 200,430 Z"/></clipPath>
<path d="M200,430 C230,380 330,390 360,440 C370,500 300,540 230,520 C200,505 190,465 200,430 Z" {W}/>
{inside("wing", "".join(f'<path d="M{x},380 C{x - 10},450 {x - 20},500 {x - 30},560"/>' for x in range(230, 380, 26)))}
<!-- head -->
<circle cx="420" cy="320" r="62" {W}/>
<path d="M378,268 C370,240 395,232 402,255 C405,225 435,222 432,252 C445,232 470,245 455,272 Z" {W}/>
<path d="M478,310 L515,322 L478,338 Z" {W}/>
<path d="M478,324 H500" {D}/>
<path d="M470,345 C490,350 490,385 470,385 C455,380 458,352 470,345 Z" {W}/>
{eye(440, 305, 11)}
<path d="M395,350 Q410,362 425,352" {D}/>
<!-- chicks and eggs -->
{chick(450, 650, .9)}
{chick(120, 690, .8)}
{chick(530, 560, .65)}
<path d="M330,700 C330,760 500,760 500,700 Z" {W}/>
<path d="M340,715 L490,712 M345,730 L485,728 M360,744 L470,742 M355,705 L375,740 M415,708 L410,748 M460,706 L470,740" {D}/>
<ellipse cx="380" cy="690" rx="24" ry="30" {W}/><ellipse cx="440" cy="692" rx="24" ry="30" {W}/>
<path d="M0,630 H200 M520,630 H600"/>
{grass_band(0, 600, 800, 14, 26, 4)}
<g {D}>{"".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3"/>' for x, y in [(60, 760), (90, 775), (250, 770), (300, 780), (540, 770), (570, 785), (200, 745)])}</g>
""", "Chicken")

# ================= Sheep =================
def sheep(cid, curls=True):
    wool = bubble_crown(380, 330, 170, 105, 16, 7)
    c = ""
    if curls:
        c = inside(cid, "".join(f'<path d="M{x - 10},{y} C{x - 10},{y - 14} {x + 10},{y - 14} {x + 10},{y} C{x + 10},{y + 8} {x - 2},{y + 8} {x - 2},{y}"/>'
                                for x in range(240, 540, 42) for y in range(255, 420, 38)))
    return f"""
<rect x="270" y="400" width="30" height="105" rx="10" {W}/><rect x="460" y="400" width="30" height="105" rx="10" {W}/>
<rect x="300" y="405" width="30" height="110" rx="10" {W}/><rect x="430" y="405" width="30" height="110" rx="10" {W}/>
<path d="M270,488 H300 M300,498 H330 M430,498 H460 M460,488 H490"/>
<clipPath id="{cid}"><path d="{wool}"/></clipPath>
<path d="{wool}" {W}/>
{c}
<ellipse cx="540" cy="250" rx="30" ry="13" transform="rotate(-30 540 250)" {W}/>
<ellipse cx="650" cy="250" rx="30" ry="13" transform="rotate(30 650 250)" {W}/>
<path d="M545,280 C545,230 645,230 645,280 L635,340 C628,370 562,370 555,340 Z" {W}/>
<path d="{bubble_crown(595, 238, 48, 22, 8, 2)}" {W}/>
{eye(575, 290, 10)}{eye(615, 290, 10)}
<path d="M585,335 Q595,342 605,335 M595,325 V335" {D}/>
<ellipse cx="585" cy="320" rx="4" ry="3" fill="#000"/><ellipse cx="605" cy="320" rx="4" ry="3" fill="#000"/>
"""


svg("farm_sheep", 800, 600, f"""
{sky(800, clouds=((120, 80, .6), (380, 60, .5), (560, 110, .45)))}
{hills(800, 300, 60, 5)}
{tree(720, 360, 220, 4, apples=0)}
<g transform="translate(60,170) scale(.3)">{sheep("sheepfar", False)}</g>
<g transform="translate(250,190) scale(.25)">{sheep("sheepfar2", False)}</g>
{fence(0, 800, 380, 70, 60)}
<g transform="translate(-40,0)">{sheep("sheepbody")}</g>
<!-- bell -->
<path d="M535,365 L532,395 H570 L567,365 Z" {W}/><circle cx="551" cy="400" r="6" {W}/>
<!-- lamb -->
<g transform="translate(500,300) scale(.5)">{sheep("lambbody")}</g>
{meadow(800, 530, 8, [(70, 55, 16, "daisy"), (180, 45, 13, "round"), (760, 60, 16, "tulip"), (650, 45, 14, "daisy")])}
""", "Sheep")

# ================= Goat on the mountain =================
svg("farm_goat", 600, 800, f"""
{cloud(80, 90, .55)}{cloud(380, 60, .5)}{bird(250, 110)}{bird(290, 130, .7)}
<path d="M0,420 L130,200 L180,260 L270,150 L380,320 L460,230 L600,420 Z" {W}/>
<path d="M95,260 L130,200 L165,245 L145,240 L130,255 L115,245 Z M235,205 L270,150 L310,210 L290,205 L270,220 L250,205 Z M440,262 L460,230 L485,265 L470,262 L460,270 Z" {W} {D}/>
{pine(60, 470, 160)}{pine(540, 470, 180)}{pine(490, 470, 120)}
<path d="M0,470 H600"/>
<!-- rocks -->
<path d="M120,700 C110,620 150,590 220,590 L400,585 C470,585 500,630 490,700 Z" {W}/>
<path d="M180,600 L200,640 L185,670 M380,595 L360,630 L375,660 M280,610 L300,650" {D}/>
<!-- goat -->
{"".join(f'<rect x="{x - 13}" y="510" width="26" height="92" rx="8" {W}/><path d="M{x - 13},588 H{x + 13}"/>' for x in (225, 262, 380, 412))}
<path d="M210,450 C175,440 168,410 185,405" stroke-width="5"/>
<clipPath id="goat"><path d="M200,450 C200,400 240,385 300,385 L400,385 C440,385 450,420 445,460 C440,520 410,545 360,545 L260,545 C215,545 200,500 200,450 Z"/></clipPath>
<path d="M200,450 C200,400 240,385 300,385 L400,385 C440,385 450,420 445,460 C440,520 410,545 360,545 L260,545 C215,545 200,500 200,450 Z" {W}/>
<g clip-path="url(#goat)"><path d="M250,380 C290,420 280,470 240,480 C210,470 200,420 215,390 Z M340,460 C370,440 410,460 405,500 C400,530 350,540 335,515 Z"/></g>
<path d="M400,400 L430,300 L470,300 L455,410 Z" {W}/>
<path d="M415,260 C380,230 360,190 380,175 C390,205 410,225 432,240" {W}/>
<path d="M470,260 C470,220 490,190 512,195 C500,215 490,240 485,262" {W}/>
<path d="M410,262 C405,240 480,235 480,262 L475,330 C470,350 420,350 415,330 Z" {W}/>
<ellipse cx="400" cy="275" rx="28" ry="11" transform="rotate(20 400 275)" {W}/>
<ellipse cx="492" cy="275" rx="28" ry="11" transform="rotate(-20 492 275)" {W}/>
{eye(432, 285, 9)}{eye(462, 285, 9)}
<ellipse cx="440" cy="322" rx="4" ry="3" fill="#000"/><ellipse cx="455" cy="322" rx="4" ry="3" fill="#000"/>
<path d="M440,338 Q448,344 456,338" {D}/>
<path d="M435,345 L445,385 L455,345 Z" {W}/>
<path d="M425,350 Q445,365 465,350" {D}/>
<rect x="420" y="355" width="50" height="12" rx="5" {W} {D}/>
<path d="M438,367 L436,390 H456 L454,367 Z" {W}/>
<!-- foreground -->
<path d="M0,700 H600"/>
{grass_band(0, 600, 800, 14, 28, 6)}
{stem_flower(70, 800, 80, 22, "daisy")}{stem_flower(540, 800, 90, 24, "round")}{stem_flower(300, 800, 60, 18, "tulip")}
<path d="M40,660 C30,630 60,615 80,640 C100,615 130,630 120,660 Z" {W} {D}/>
""", "Goat")

# ================= Duck family on the pond =================
def duck(x, y, s, flip=False, cid="d"):
    sx = -s if flip else s
    return (f'<g transform="translate({x},{y}) scale({sx},{s})">'
            f'<path d="M-110,0 C-120,-50 -80,-80 -20,-75 C30,-72 60,-50 70,-20 C75,0 60,20 30,25 L-80,25 C-100,22 -108,12 -110,0 Z" {W}/>'
            f'<path d="M-110,-10 L-140,-40 L-100,-35 Z" {W}/>'
            f'<path d="M-60,-40 C-30,-55 20,-50 30,-20 C0,-5 -40,-10 -60,-40 Z" {W}/>'
            f'<path d="M-40,-35 Q-20,-30 0,-38 M-30,-25 Q-10,-20 10,-28" {D}/>'
            f'<path d="M30,-60 C30,-120 110,-120 110,-70 C110,-40 80,-35 60,-40 Z" {W}/>'
            f'<path d="M105,-80 C130,-85 150,-75 150,-65 C140,-58 120,-60 105,-65 Z" {W}/>'
            f'<path d="M110,-70 H140" {D}/>'
            f'<circle cx="80" cy="-85" r="7" fill="#000"/><circle cx="82" cy="-88" r="2.5" fill="#fff" stroke="none"/></g>')


svg("farm_duck", 800, 600, f"""
{sky(800, sun=(90, 80), clouds=((330, 90, .55), (600, 70, .5)), birds=((470, 120),))}
{hills(800, 260, 40, 9)}
{tree(700, 300, 200, 12)}{tree(140, 290, 160, 13)}
<!-- pond -->
<path d="M20,330 C60,290 740,290 780,330 C800,420 760,560 400,570 C40,560 0,420 20,330 Z" {W}/>
<clipPath id="pond"><path d="M20,330 C60,290 740,290 780,330 C800,420 760,560 400,570 C40,560 0,420 20,330 Z"/></clipPath>
{inside("pond", waves(0, 340, 800, 560, 36, 5, 80))}
<!-- lily pads -->
{"".join(f'<path d="M{x},{y} m-45,0 a45,18 0 1,0 90,0 a45,18 0 1,0 -90,0 M{x},{y} L{x + 40},{y - 8}" {W}/>' for x, y in [(640, 500), (150, 520), (700, 410)])}
{daisy(640, 488, 22, 9)}
<!-- frog -->
<ellipse cx="160" cy="505" rx="30" ry="20" {W}/>
<circle cx="145" cy="485" r="11" {W}/><circle cx="175" cy="485" r="11" {W}/>
<circle cx="145" cy="485" r="4" fill="#000"/><circle cx="175" cy="485" r="4" fill="#000"/>
<path d="M145,508 Q160,518 175,508" {D}/>
<!-- ducks -->
{duck(330, 430, 1.0)}
{duck(470, 470, .45)}{duck(560, 450, .42)}{duck(640, 470, .4)}
<!-- reeds -->
{"".join(f'<path d="M{x},590 C{x - 5},520 {x + 5},470 {x},{y}"/><rect x="{x - 8}" y="{y}" width="16" height="45" rx="8" {W}/>' for x, y in [(40, 420), (70, 400), (95, 440), (745, 410), (770, 430)])}
{"".join(leaf(x, 590, 110, a, .18, 0) for x, a in [(55, -100), (60, -70), (755, -110), (760, -80)])}
<!-- dragonfly -->
<path d="M430,250 L500,250" stroke-width="6"/>
<ellipse cx="455" cy="232" rx="12" ry="26" transform="rotate(-60 455 232)" {W} {D}/><ellipse cx="455" cy="268" rx="12" ry="26" transform="rotate(60 455 268)" {W} {D}/>
<ellipse cx="478" cy="234" rx="10" ry="22" transform="rotate(-60 478 234)" {W} {D}/><ellipse cx="478" cy="266" rx="10" ry="22" transform="rotate(60 478 266)" {W} {D}/>
<circle cx="425" cy="250" r="8" {W}/>
""", "Duck")

# ================= Dog with doghouse =================
svg("farm_dog", 600, 800, f"""
{cloud(90, 80, .55)}{fancy_sun(510, 80, 30)}{bird(260, 90)}
{fence(0, 600, 470, 80, 60)}
<!-- doghouse -->
<path d="M300,600 V360 H560 V600 Z" {W}/>
<clipPath id="house"><path d="M300,600 V360 H560 V600 Z"/></clipPath>
{inside("house", stripes(300, 360, 560, 600, 24, 0))}
<path d="M280,370 L430,250 L580,370 Z" {W}/>
<clipPath id="hroof"><path d="M280,370 L430,250 L580,370 Z"/></clipPath>
{inside("hroof", scales(280, 260, 580, 380, 15))}
<path d="M370,600 V500 Q430,440 490,500 V600 Z" {W}/>
<path d="M385,600 V505 Q430,460 475,505 V600" {D}/>
<rect x="385" y="388" width="90" height="34" rx="8" {W}/>
<path d="M398,405 H462" {D}/>
<!-- bowl and bone -->
<path d="M440,690 L455,730 H545 L560,690 Z" {W}/>
<rect x="430" y="680" width="140" height="14" rx="7" {W}/>
<path d="M465,712 Q500,725 535,712" {D}/>
<path d="M60,730 H150 M60,730 a12,12 0 1,1 -4,-18 a12,12 0 1,1 -4,22 M150,730 a12,12 0 1,0 4,-18 a12,12 0 1,0 4,22" {W}/>
<!-- dog -->
<path d="M90,640 C60,630 50,600 70,590" stroke-width="10"/><path d="M90,640 C60,630 50,600 70,590" stroke="#fff" stroke-width="3"/>
<clipPath id="dogb"><path d="M110,690 C90,600 120,500 190,480 C260,480 290,560 280,690 Z"/></clipPath>
<path d="M110,690 C90,600 120,500 190,480 C260,480 290,560 280,690 Z" {W}/>
<g clip-path="url(#dogb)"><path d="M90,560 C140,550 160,600 140,640 C120,670 90,660 85,640 Z M220,600 C260,590 300,620 290,660 C270,690 230,680 220,660 Z"/></g>
<path d="M170,560 C175,600 170,650 160,690 M230,560 C232,600 236,650 245,690"/>
<path d="M140,690 C130,670 185,665 185,690 Z M215,690 C215,665 270,670 262,690 Z" {W}/>
<path d="M155,690 V680 M170,690 V678 M232,690 V678 M247,690 V680" {D}/>
<path d="M140,485 Q195,505 250,485 L252,500 Q195,522 138,500 Z" {W}/>
<circle cx="195" cy="525" r="14" {W}/><path d="M188,525 H202" {D}/>
<path d="M115,370 C80,370 70,450 95,470 C110,480 125,460 128,430 Z" {W}/>
<path d="M275,370 C310,370 320,450 295,470 C280,480 265,460 262,430 Z" {W}/>
<circle cx="195" cy="410" r="85" {W}/>
<path d="M140,360 C160,340 190,350 195,380 C198,410 160,420 140,400 Z"/>
<ellipse cx="195" cy="450" rx="48" ry="34" {W}/>
<path d="M178,430 Q195,422 212,430 Q206,446 195,448 Q184,446 178,430 Z" fill="#000"/>
<path d="M195,448 V462 M175,462 Q195,480 215,462"/>
<path d="M188,472 C188,495 210,495 210,472" {W} {D}/>
{eye(165, 395, 12)}{eye(225, 395, 12)}
<!-- ball -->
<clipPath id="ball"><circle cx="350" cy="700" r="38"/></clipPath>
<circle cx="350" cy="700" r="38" {W}/>
{inside("ball", '<path d="M310,690 Q350,670 390,690 M310,712 Q350,732 390,712" stroke-width="5"/>')}
<path d="M0,690 H600"/>
{grass_band(0, 600, 800, 14, 28, 7)}
{stem_flower(560, 800, 70, 20, "daisy")}{stem_flower(30, 800, 60, 18, "tulip")}{stem_flower(270, 800, 50, 16, "round")}
""", "Dog")

# ================= Cat on the fence with sunflowers =================
def sunflower(x, ground, h, r):
    petals = "".join(f'<ellipse cx="{f(x + r * .85 * math.cos(math.radians(a)))}" cy="{f(ground - h + r * .85 * math.sin(math.radians(a)))}" rx="{f(r * .45)}" ry="{f(r * .18)}" '
                     f'transform="rotate({a} {f(x + r * .85 * math.cos(math.radians(a)))} {f(ground - h + r * .85 * math.sin(math.radians(a)))})" {W}/>' for a in range(0, 360, 24))
    cid = f"sf{x}"
    return (f'<path d="M{x},{ground} C{x - 10},{ground - h * .5} {x + 10},{ground - h * .7} {x},{ground - h}" stroke-width="9"/>'
            f'<path d="M{x},{ground} C{x - 10},{ground - h * .5} {x + 10},{ground - h * .7} {x},{ground - h}" stroke="#fff" stroke-width="2"/>'
            + leaf(x, ground - h * .4, h * .3, -30, .4, 3) + leaf(x, ground - h * .6, h * .28, -150, .4, 3) + petals +
            f'<clipPath id="{cid}"><circle cx="{x}" cy="{ground - h}" r="{f(r * .5)}"/></clipPath><circle cx="{x}" cy="{ground - h}" r="{f(r * .5)}" {W}/>'
            + inside(cid, dots(x - r, ground - h - r, x + r, ground - h + r, 11, 2.5)))


svg("farm_cat", 600, 800, f"""
{fancy_sun(90, 80, 30)}{cloud(380, 80, .6)}
<!-- barn in the distance -->
<path d="M380,470 V360 L440,320 L500,360 V470 Z" {W}/>
<path d="M420,470 V420 H460 V470 M420,420 L460,470 M460,420 L420,470" {D}/>
{hills(600, 470, 40, 6)}
{sunflower(80, 800, 420, 60)}
{sunflower(520, 800, 360, 55)}
{sunflower(460, 800, 250, 45)}
<!-- fence -->
{"".join(f'<path d="M{x},700 V520 L{x + 20},495 L{x + 40},520 V700 Z" {W}/>' for x in range(150, 400, 60))}
<rect x="140" y="545" width="270" height="18" {W}/><rect x="140" y="640" width="270" height="18" {W}/>
<!-- cat -->
<path d="M330,520 C380,520 400,460 370,430 C360,420 350,425 352,436 C370,460 360,500 325,500" {W}/>
<clipPath id="cat"><path d="M200,520 C190,460 210,400 270,395 C330,400 350,460 340,520 Z"/></clipPath>
<path d="M200,520 C190,460 210,400 270,395 C330,400 350,460 340,520 Z" {W}/>
{inside("cat", "".join(f'<path d="M180,{y} Q270,{y + 15} 360,{y}" stroke-width="6"/>' for y in range(420, 520, 26)))}
<path d="M225,520 C215,505 255,500 260,520 Z M285,520 C285,500 325,505 318,520 Z" {W}/>
<path d="M200,345 L195,270 L250,310 Z M340,345 L345,270 L290,310 Z" {W}/>
<path d="M207,320 L205,290 L232,312 M333,320 L335,290 L308,312" {D}/>
<ellipse cx="270" cy="350" rx="80" ry="68" {W}/>
<clipPath id="cathead"><ellipse cx="270" cy="350" rx="80" ry="68"/></clipPath>
{inside("cathead", '<path d="M255,282 L260,312 M270,282 V315 M285,282 L280,312" stroke-width="5"/>')}
<ellipse cx="240" cy="345" rx="14" ry="17" {W}/><ellipse cx="300" cy="345" rx="14" ry="17" {W}/>
<ellipse cx="240" cy="347" rx="5" ry="12" fill="#000"/><ellipse cx="300" cy="347" rx="5" ry="12" fill="#000"/>
<path d="M262,372 L278,372 L270,382 Z" fill="#000"/>
<path d="M270,382 Q260,395 250,388 M270,382 Q280,395 290,388" {D}/>
<path d="M235,375 L185,368 M235,382 L188,390 M305,375 L355,368 M305,382 L352,390" {D}/>
<!-- mouse -->
<ellipse cx="450" cy="740" rx="28" ry="18" {W}/><circle cx="478" cy="728" r="10" {W}/><circle cx="468" cy="716" r="9" {W}/>
<circle cx="482" cy="728" r="3" fill="#000"/><path d="M422,745 C400,750 395,770 410,775" {D}/>
<path d="M0,700 H600"/>
{grass_band(0, 600, 800, 14, 28, 9)}
{stem_flower(300, 800, 60, 16, "daisy")}
""", "Cat")

# ================= Tractor =================
def big_wheel(cx, cy, r, cid):
    lugs = " ".join(f"M{f(cx + (r - 2) * math.cos(math.radians(a)))},{f(cy + (r - 2) * math.sin(math.radians(a)))} "
                    f"L{f(cx + (r - 16) * math.cos(math.radians(a + 12)))},{f(cy + (r - 16) * math.sin(math.radians(a + 12)))}" for a in range(0, 360, 24))
    spokes = " ".join(f"M{f(cx + r * .25 * math.cos(math.radians(a)))},{f(cy + r * .25 * math.sin(math.radians(a)))} "
                      f"L{f(cx + r * .58 * math.cos(math.radians(a)))},{f(cy + r * .58 * math.sin(math.radians(a)))}" for a in range(0, 360, 60))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" {W}/><path d="{lugs}" {D}/>'
            f'<circle cx="{cx}" cy="{cy}" r="{f(r * .62)}" {W}/><circle cx="{cx}" cy="{cy}" r="{f(r * .55)}" {D}/>'
            f'<path d="{spokes}"/><circle cx="{cx}" cy="{cy}" r="{f(r * .25)}" {W}/>'
            + "".join(f'<circle cx="{f(cx + r * .15 * math.cos(math.radians(a)))}" cy="{f(cy + r * .15 * math.sin(math.radians(a)))}" r="2.5" fill="#000"/>' for a in range(0, 360, 72)))


svg("farm_tractor", 800, 600, f"""
{sky(800, sun=(90, 75), clouds=((330, 70, .55), (600, 60, .5)), birds=((450, 110),))}
<!-- field -->
<path d="M0,290 Q400,250 800,290"/>
<clipPath id="field"><path d="M0,290 Q400,250 800,290 V360 H0 Z"/></clipPath>
{inside("field", "".join(f'<path d="M{x},360 L{400 + (x - 400) * .4},270"/>' for x in range(-400, 1300, 60)))}
<path d="M0,360 H800"/>
<path d="M620,360 V260 L680,220 L740,260 V360 Z" {W}/><path d="M660,360 V310 H700 V360" {D}/>
<!-- smoke -->
<circle cx="505" cy="140" r="16" {W} {D}/><circle cx="525" cy="110" r="21" {W} {D}/><circle cx="555" cy="80" r="26" {W} {D}/>
<!-- tractor -->
<rect x="490" y="160" width="20" height="120" {W}/>
<rect x="484" y="155" width="32" height="12" {W}/>
<path d="M250,200 L250,330 L430,330 L430,200 Q430,170 400,170 L280,170 Q250,170 250,200 Z" {W}/>
<path d="M270,190 H340 V300 H270 Z M360,190 H410 V300 H360 Z" {W}/>
<path d="M285,280 L325,205 M372,280 L398,220" {D}/>
<path d="M235,165 H445" stroke-width="10"/>
<path d="M430,270 L620,270 Q660,270 660,310 L660,400 L430,400 Z" {W}/>
<clipPath id="hood"><path d="M430,270 L620,270 Q660,270 660,310 L660,400 L430,400 Z"/></clipPath>
{inside("hood", "".join(f'<path d="M{x},290 V340" stroke-width="5"/>' for x in range(470, 620, 22)))}
<rect x="640" y="330" width="40" height="60" rx="6" {W}/>
<path d="M650,340 H670 M650,355 H670 M650,370 H670" {D}/>
<circle cx="655" cy="300" r="12" {W} {D}/>
<path d="M150,400 L250,330 L430,330 V420 L180,420 Z" {W}/>
<rect x="300" y="345" width="70" height="16" rx="6" {W} {D}/>
{big_wheel(280, 440, 125, "w1")}
{big_wheel(600, 480, 75, "w2")}
<path d="M240,300 Q260,250 300,260" {D}/>
<!-- farmer -->
<circle cx="305" cy="230" r="22" {W} {D}/>
<path d="M280,218 Q305,190 330,218 Z M272,218 H338" {W} {D}/>
<circle cx="298" cy="232" r="2.5" fill="#000"/><circle cx="312" cy="232" r="2.5" fill="#000"/>
<path d="M298,242 Q305,248 312,242" {D}/>
<path d="M0,565 Q400,550 800,565"/>
{grass_band(0, 800, 600, 15, 26, 13)}
{stem_flower(60, 600, 55, 16, "daisy")}{stem_flower(740, 600, 60, 16, "tulip")}
""", "Tractor")
