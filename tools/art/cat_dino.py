import math
from lib import W, f, star, eye, cloud, scallop_circle
from lib2 import *


def prehistoric(w=800, ground=520, volcano_x=120, seed=1):
    vx = volcano_x
    return (f'<path d="M{vx - 110},{ground - 180} L{vx - 30},{ground - 320} Q{vx},{ground - 335} {vx + 30},{ground - 320} L{vx + 110},{ground - 180} Z" {W}/>'
            f'<path d="M{vx - 30},{ground - 320} Q{vx},{ground - 305} {vx + 30},{ground - 320}" {D}/>'
            f'<path d="M{vx - 20},{ground - 314} Q{vx - 28},{ground - 280} {vx - 15},{ground - 255} Q{vx - 5},{ground - 280} {vx - 5},{ground - 310} '
            f'M{vx + 10},{ground - 312} Q{vx + 15},{ground - 270} {vx + 25},{ground - 250} Q{vx + 32},{ground - 280} {vx + 22},{ground - 316}" {W} {D}/>'
            f'<circle cx="{vx - 10}" cy="{ground - 355}" r="20" {W} {D}/><circle cx="{vx + 20}" cy="{ground - 380}" r="26" {W} {D}/><circle cx="{vx - 5}" cy="{ground - 410}" r="18" {W} {D}/>'
            + hills(w, ground - 180, 30, seed))


def ground_cover(w, ground, seed=1):
    return (f'<path d="M0,{ground} Q{w / 2},{ground - 15} {w},{ground}"/>' + grass_band(0, w, ground + 70, 15, 26, seed)
            + leaf(30, ground + 70, 80, -110, .3, 4) + leaf(30, ground + 70, 70, -70, .3, 4) + leaf(w - 30, ground + 70, 80, -70, .3, 4) + leaf(w - 30, ground + 70, 70, -120, .3, 4))


def footprint(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" {D}><ellipse cx="0" cy="0" rx="10" ry="13" {W}/>'
            f'<ellipse cx="-12" cy="-16" rx="4" ry="7" transform="rotate(-25 -12 -16)" {W}/><ellipse cx="0" cy="-21" rx="4" ry="7" {W}/>'
            f'<ellipse cx="12" cy="-16" rx="4" ry="7" transform="rotate(25 12 -16)" {W}/></g>')


def column_leg(x, top, bottom, w=50):
    return (f'<rect x="{x}" y="{top}" width="{w}" height="{bottom - top}" rx="16" {W}/>'
            f'<path d="M{x + 6},{bottom} a7,7 0 0,1 13,0 M{x + w / 2 - 6},{bottom} a7,7 0 0,1 13,0 M{x + w - 19},{bottom} a7,7 0 0,1 13,0" {D}/>')


# ================= Triceratops =================
frill = scallop_circle(560, 300, 95, 14, 10)
svg("dinosaurs_triceratops", 800, 600, f"""
{cloud(330, 80, .5)}{cloud(560, 60, .45)}
{prehistoric(800, 520, 110, 4)}
{palm(760, 520, 260, -30)}
{column_leg(280, 400, 520)}{column_leg(470, 400, 520)}
{tube((230, 340), (160, 370), (110, 420), (50, 470), 90, 10)[0]}
<clipPath id="tb"><ellipse cx="380" cy="370" rx="175" ry="110"/></clipPath>
<ellipse cx="380" cy="370" rx="175" ry="110" {W}/>
{inside("tb", "".join(f'<path d="{bubble_crown(x, y, 22, 16, 6, x)}"/>' for x, y in [(300, 300), (380, 285), (460, 300), (340, 350), (420, 345), (260, 360), (500, 360)]))}
<path d="M240,420 Q380,470 520,420" {D}/>
{column_leg(240, 410, 530)}{column_leg(430, 410, 530)}
<clipPath id="frill"><path d="{frill[9:frill.index('" ')]}"/></clipPath>
{frill}
{inside("frill", "".join(f'<circle cx="{f(560 + 80 * math.cos(math.radians(a)))}" cy="{f(300 + 80 * math.sin(math.radians(a)))}" r="9"/>' for a in range(0, 360, 26)))}
<circle cx="560" cy="300" r="62" {D}/>
<path d="M545,300 C545,250 610,240 640,270 L700,330 C720,350 715,385 690,390 L620,395 C570,395 545,350 545,300 Z" {W}/>
<path d="M590,255 C600,200 620,170 650,150 C640,190 635,225 630,260 Z" {W}/>
<path d="M625,265 C645,215 670,190 700,175 C685,215 675,245 662,280 Z" {W}/>
<path d="M690,330 C700,305 715,290 735,285 C728,305 722,320 712,345 Z" {W}/>
<path d="M690,390 L730,370 L700,360" {W}/>
{eye(640, 300, 12)}
<path d="M650,365 Q675,378 700,370" {D}/>
<circle cx="610" cy="340" r="12" {D}/>
{ground_cover(800, 530, 3)}
{footprint(120, 575, .9)}{footprint(180, 560, .9)}
""", "Triceratops")

# ================= Stegosaurus =================
plates = "".join(
    f'<path d="M{x - w},{y + 10} L{x - w * .7},{y - h} L{x},{y - h * 1.25} L{x + w * .7},{y - h} L{x + w},{y + 10} Z" {W}/><path d="M{x},{y - h * 1.1} V{y}" {D}/>'
    for x, y, w, h in [(250, 290, 26, 40), (300, 262, 32, 55), (355, 248, 36, 66), (410, 248, 36, 66), (465, 262, 32, 55), (515, 290, 26, 40), (200, 320, 20, 30)])
svg("dinosaurs_stegosaurus", 800, 600, f"""
{fancy_sun(700, 70, 30)}{cloud(330, 80, .5)}
{prehistoric(800, 520, 120, 6)}
{plates}
{column_leg(300, 380, 515)}{column_leg(470, 380, 515)}
{tube((230, 360), (160, 380), (110, 400), (60, 380), 80, 18)[0]}
<path d="M70,375 L40,340 L80,368 M70,385 L40,420 L82,392 M95,372 L80,330 L105,366 M95,390 L82,432 L108,394" {W}/>
<path d="M210,370 C210,280 300,240 390,240 C480,240 580,280 590,360 C595,410 550,430 470,430 L300,430 C240,430 210,410 210,370 Z" {W}/>
<path d="M240,400 Q390,440 560,400" {D}/>
<g {D}>{dots(260, 300, 560, 380, 40, 8)}</g>
{column_leg(260, 390, 528)}{column_leg(440, 390, 528)}
{tube((570, 360), (620, 360), (650, 380), (680, 390), 60, 50)[0]}
<ellipse cx="700" cy="392" rx="45" ry="30" {W}/>
{eye(705, 382, 9)}
<path d="M710,405 Q725,410 740,402" {D}/>
{ground_cover(800, 530, 5)}
<path d="M600,520 C600,500 640,495 650,510 C670,495 700,505 700,520" {W} {D}/>
""", "Stegosaurus")

# ================= Brachiosaurus (portrait) =================
svg("dinosaurs_brachiosaurus", 600, 800, f"""
{cloud(380, 70, .5)}{cloud(90, 120, .45)}{bird(220, 60)}{bird(260, 80, .7)}
{palm(520, 650, 480, -20)}{palm(80, 650, 300, 25)}
{hills(600, 580, 30, 3)}
{column_leg(150, 590, 740, 46)}{column_leg(330, 590, 740, 46)}
{tube((140, 600), (80, 620), (50, 680), (20, 700), 70, 10)[0]}
{tube((350, 560), (390, 420), (400, 260), (440, 180), 80, 60)[0]}
<path d="M120,600 C120,520 200,490 290,490 C380,490 420,540 420,610 C420,650 380,670 320,670 L200,670 C150,670 120,650 120,600 Z" {W}/>
<g {D}>{"".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [(200, 540, 14), (260, 525, 10), (320, 540, 12), (240, 590, 9), (300, 600, 11)])}</g>
<path d="M370,480 Q385,470 395,485 M380,420 Q394,410 404,425 M390,360 Q404,350 412,365 M400,300 Q412,290 420,305" {D}/>
{column_leg(120, 600, 755, 48)}{column_leg(290, 600, 755, 48)}
<path d="M410,190 C410,150 450,130 490,140 C530,150 545,175 540,195 C535,215 500,222 470,220 C440,218 410,212 410,190 Z" {W}/>
<path d="M440,150 C450,120 480,115 495,140" {W}/>
{eye(480, 170, 9)}
<ellipse cx="530" cy="180" rx="4" ry="3" fill="#000"/>
<path d="M495,205 Q515,210 530,202" {D}/>
<path d="M530,190 L560,170 M540,198 L572,195" {D}/>
{leaf(555, 165, 40, -30, .4, 2)}{leaf(570, 195, 35, 20, .4, 2)}
<path d="M0,740 Q300,725 600,740"/>
{grass_band(0, 600, 800, 14, 26, 8)}
{leaf(30, 800, 80, -100, .3, 4)}{leaf(570, 800, 80, -80, .3, 4)}
{footprint(450, 770, .9)}
""", "Brachiosaurus")

# ================= Pterodactyl =================
wing = "M380,260 L120,190 C150,230 160,260 150,300 C190,290 220,300 240,330 C270,310 310,310 340,330 Z"
svg("dinosaurs_pterodactyl", 800, 600, f"""
{fancy_sun(700, 80, 32)}{cloud(140, 80, .5)}{cloud(450, 60, .45)}
<!-- cliff and sea -->
<path d="M0,600 V360 C40,330 90,330 120,350 L160,600 Z" {W}/>
<path d="M30,400 L60,440 L40,470 M90,380 L110,430 M60,520 L90,560" {D}/>
<path d="M30,355 C40,320 110,320 115,350 Z" {W}/>
{"".join(f'<ellipse cx="{x}" cy="335" rx="12" ry="16" {W} {D}/>' for x in (55, 85))}
<path d="M160,470 H800"/>
{waves(160, 500, 800, 590, 30, 8, 70)}
<path d="M600,470 C630,420 700,410 740,470 Z" {W}/>{palm(670, 450, 120, 10)}
<!-- pterodactyl -->
<path d="{wing}" {W}/>
<path d="M380,260 L150,300 M380,260 L240,330 M380,260 L170,220" {D}/>
<g transform="translate(800,0) scale(-1,1)"><path d="{wing}" {W}/><path d="M380,260 L150,300 M380,260 L240,330 M380,260 L170,220" {D}/></g>
<path d="M360,260 C360,230 440,230 440,260 C440,320 420,350 400,350 C380,350 360,320 360,260 Z" {W}/>
<path d="M380,270 Q400,280 420,270 M382,295 Q400,305 418,295 M385,320 Q400,330 415,320" {D}/>
<path d="M385,345 L375,370 M415,345 L425,370" stroke-width="6"/>
<path d="M370,240 C360,200 380,180 410,180 C440,180 455,200 445,225 L520,230 L440,250 C420,255 380,255 370,240 Z" {W}/>
<path d="M380,195 L330,160 L395,185 Z" {W}/>
{eye(415, 205, 9)}
<path d="M445,228 L515,231" {D}/>
""", "Pterodactyl")

# ================= Baby dino hatching (portrait) =================
def egg(cx, cy, rx, ry, kind, cid):
    pat = {"dots": dots(cx - rx, cy - ry, cx + rx, cy + ry, 22, 5),
           "zig": "".join(f'<path d="{zigzag(cx - rx, cx + rx, yy, 7, 10)}"/>' for yy in range(int(cy - ry) + 20, int(cy + ry), 26)),
           "stripes": stripes(cx - rx, cy - ry, cx + rx, cy + ry, 18, 30)}[kind]
    return f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" {W}/>' + inside(cid, pat)


svg("dinosaurs_baby", 600, 800, f"""
{fancy_sun(500, 80, 30)}{cloud(110, 90, .55)}
{palm(80, 470, 260, 30)}{palm(540, 470, 220, -25)}
{hills(600, 470, 30, 2)}
<!-- butterflies -->
{"".join(f'<path d="M{x},{y} C{x - 20},{y - 25} {x - 40},{y - 15} {x - 30},{y + 5} C{x - 40},{y + 25} {x - 15},{y + 30} {x},{y + 10} Z M{x},{y} C{x + 20},{y - 25} {x + 40},{y - 15} {x + 30},{y + 5} C{x + 40},{y + 25} {x + 15},{y + 30} {x},{y + 10} Z" {W} {D}/><path d="M{x},{y - 5} V{y + 15}" {D}/>' for x, y in [(300, 160), (420, 260)])}
<!-- nest -->
<path d="M60,640 C80,760 520,760 540,640 Z" {W}/>
<path d="M80,660 L520,655 M90,690 L510,685 M120,720 L480,716 M100,650 L150,730 M200,660 L180,740 M300,660 L310,745 M400,660 L420,740 M500,650 L460,730" {D}/>
{egg(150, 600, 55, 72, "dots", "e1")}
{egg(450, 600, 55, 72, "zig", "e2")}
<!-- baby in egg -->
<path d="M200,660 C190,560 230,470 300,470 C370,470 410,560 400,660 Z" {W}/>
<clipPath id="eggbottom"><path d="M200,660 C190,560 230,470 300,470 C370,470 410,560 400,660 Z"/></clipPath>
<g clip-path="url(#eggbottom)">
<path d="M190,560 L230,540 L260,575 L300,545 L340,580 L375,545 L410,560 V480 H190 Z" {W}/>
</g>
<!-- baby dino -->
<path d="M230,560 C210,470 240,380 300,360 C360,340 400,380 395,440 C392,480 370,520 370,560 Z" {W}/>
<path d="M275,365 L265,335 L292,358 L300,325 L315,356 L340,335 L332,368" {W}/>
<path d="M250,470 Q300,500 350,470" {D}/>
{eye(285, 420, 13)}{eye(345, 415, 13)}
<path d="M300,455 Q320,470 340,455"/>
<circle cx="265" cy="455" r="10" {D}/><circle cx="365" cy="448" r="10" {D}/>
{limb("M250,530 C220,520 215,500 225,485", 20)}{limb("M360,530 C390,520 395,500 385,485", 20)}
<path d="M190,560 L230,540 L260,575 L300,545 L340,580 L375,545 L410,560 L400,660 L200,660 Z" {W}/>
<clipPath id="egg3"><path d="M190,560 L230,540 L260,575 L300,545 L340,580 L375,545 L410,560 L400,660 L200,660 Z"/></clipPath>
{inside("egg3", stripes(190, 540, 410, 660, 20, 30))}
<!-- shell pieces -->
<path d="M110,770 L140,750 L160,775 Z M470,770 L500,752 L515,778 Z" {W}/>
{grass_band(0, 600, 800, 14, 26, 9)}
{footprint(40, 760, .8)}{footprint(560, 770, .8)}
""", "Baby dinosaur")

# ================= Ankylosaurus =================
anky = "M180,400 C180,300 280,260 400,260 C520,260 620,300 620,400 Z"
svg("dinosaurs_ankylosaurus", 800, 600, f"""
{cloud(560, 70, .5)}{cloud(300, 90, .45)}{fancy_sun(80, 75, 30)}
{prehistoric(800, 520, 690, 8)}
{column_leg(250, 380, 510)}{column_leg(510, 380, 510)}
{tube((200, 380), (140, 380), (100, 360), (70, 350), 50, 22)[0]}
<path d="M90,350 C60,310 10,330 20,360 C10,390 60,400 85,370 Z" {W}/>
<path d="M30,345 L45,360 L30,372" {D}/>
<clipPath id="anky"><path d="{anky}"/></clipPath>
<path d="{anky}" {W}/>
{inside("anky", "".join(f'<polygon points="{" ".join(f"{f(cx + 26 * math.cos(math.radians(a)))},{f(cy + 26 * math.sin(math.radians(a)))}" for a in range(0, 360, 60))}"/>' for cx in range(200, 640, 46) for cy in (280, 320, 360, 400)))}
<path d="{anky}"/>
{"".join(f'<path d="M{x - 12},{400} L{x},{425} L{x + 12},{400} Z" {W}/>' for x in range(200, 620, 40))}
{"".join(f'<path d="M{x - 10},{y} L{x},{y - 26} L{x + 10},{y} Z" {W}/>' for x, y in [(260, 290), (320, 272), (400, 266), (480, 272), (540, 290)])}
<rect x="200" y="400" width="400" height="30" {W}/>
{column_leg(210, 410, 530)}{column_leg(470, 410, 530)}
<path d="M600,330 C640,300 700,310 720,340 C735,365 720,395 690,395 C650,395 620,380 600,370 Z" {W}/>
<path d="M610,320 L620,295 L640,315 M690,320 L705,300 L712,330" {W}/>
{eye(670, 340, 10)}
<path d="M690,375 Q705,380 718,372" {D}/>
{ground_cover(800, 530, 11)}
{rock(330, 590, 80, 30, 4)}
""", "Ankylosaurus")

# ================= Parasaurolophus =================
para = "M220,360 C200,280 260,230 340,230 L430,240 C490,250 520,300 520,350 C520,410 480,450 400,450 L300,450 C250,450 230,410 220,360 Z"
svg("dinosaurs_parasaurolophus", 800, 600, f"""
{fancy_sun(700, 75, 30)}{cloud(140, 80, .5)}{cloud(420, 60, .45)}
<!-- lake -->
<path d="M420,500 C440,470 760,465 790,500 C800,540 700,560 600,560 C480,560 400,540 420,500 Z" {W}/>
<path d="M480,515 Q510,505 540,515 M600,525 Q630,515 660,525 M700,505 Q725,497 750,505" {D}/>
{"".join(f'<path d="M{x},500 C{x - 5},440 {x + 5},400 {x},{y}"/><rect x="{x - 7}" y="{y}" width="14" height="40" rx="7" {W}/>' for x, y in [(740, 380), (765, 400), (440, 400)])}
{hills(800, 330, 30, 5)}
{tube((240, 350), (170, 360), (100, 400), (40, 440), 90, 10)[0]}
{limb("M300,440 L295,520", 40)}{limb("M440,440 L450,515", 40)}
<path d="M270,520 H330 M425,515 H480" stroke-width="8"/>
<clipPath id="para"><path d="{para}"/></clipPath>
<path d="{para}" {W}/>
{inside("para", "".join(blade(x, 225, 80, 80, .25) for x in range(260, 520, 40)))}
<path d="{para}"/>
<path d="M260,420 Q380,460 500,420" {D}/>
{limb("M480,320 C520,330 540,350 545,375", 24)}
{tube((470, 270), (520, 220), (540, 180), (560, 150), 80, 50)[0]}
<path d="M540,150 C540,120 600,110 630,130 C660,150 650,185 620,185 L560,185 C540,180 535,165 540,150 Z" {W}/>
<path d="M560,125 C520,90 470,70 420,70 C430,90 470,110 545,140 Z" {W}/>
<path d="M450,80 Q500,95 540,120" {D}/>
{eye(585, 150, 10)}
<path d="M615,172 Q630,176 645,168" {D}/>
{ground_cover(800, 530, 13)}
""", "Parasaurolophus")

# ================= Spinosaurus =================
sail = "M250,300 C280,170 340,120 400,130 C460,120 520,170 540,280 Z"
spino = "M200,330 C210,280 300,260 400,265 C500,270 560,290 580,330 C600,380 560,420 480,420 L320,420 C250,420 200,390 200,330 Z"
svg("dinosaurs_spinosaurus", 800, 600, f"""
{cloud(140, 80, .5)}{cloud(600, 70, .5)}
{prehistoric(800, 470, 690, 9)}
<!-- river -->
<path d="M0,470 C200,450 600,450 800,470 V600 H0 Z" {W}/>
<clipPath id="river"><path d="M0,470 C200,450 600,450 800,470 V600 H0 Z"/></clipPath>
{inside("river", waves(0, 490, 800, 600, 26, 6, 70))}
<clipPath id="sail"><path d="{sail}"/></clipPath>
<path d="{sail}" {W}/>
{inside("sail", "".join(f'<path d="M{x},300 L{x + (x - 395) * .15},120"/>' for x in range(270, 540, 30)))}
<g clip-path="url(#sail)"><path d="M250,250 C330,230 470,230 540,250" {D}/></g>
{tube((210, 330), (140, 330), (80, 360), (20, 380), 80, 14)[0]}
{limb("M300,410 L290,480", 40)}{limb("M470,410 L480,480", 40)}
<path d="{spino}" {W}/>
<path d="M240,390 Q400,430 560,380" {D}/>
<g {D}>{dots(260, 300, 540, 370, 36, 6)}</g>
{limb("M540,360 C570,370 585,390 590,410", 22)}
<path d="M560,300 C580,270 630,260 700,270 L770,285 C790,290 790,310 770,312 L680,320 C640,325 590,330 560,320 Z" {W}/>
<path d="M630,312 L770,300" {D}/>
<path d="M650,312 L655,322 L662,310 M690,308 L696,318 L702,306 M730,304 L735,314 L742,302" {W} {D}/>
{eye(640, 285, 10)}
<ellipse cx="765" cy="292" rx="5" ry="3" fill="#000"/>
{"".join(fishy(x, y, .6, flip, k) for x, y, flip, k in [(150, 540, False, 0), (420, 560, True, 1), (650, 540, True, 2)])}
{"".join(f'<rect x="{x - 7}" y="{y}" width="14" height="40" rx="7" {W}/><path d="M{x},{y + 40} V470"/>' for x, y in [(60, 390), (85, 410), (740, 395)])}
""", "Spinosaurus")

# ================= Fossil dig =================
bones = (
    '<path d="M180,430 C180,400 230,390 260,405 L300,420 C320,440 310,470 280,470 L210,470 C190,470 180,455 180,430 Z" {W}/>'
    '<circle cx="225" cy="425" r="12" {D}/><path d="M285,450 L295,462 M270,452 L278,465" {D}/>'
    '{spine}{ribs}{legs}{tail}'
)
spine = "".join(f'<rect x="{x}" y="{430 + (x - 310) * .02}" width="22" height="18" rx="6" {W} {D}/>' for x in range(310, 560, 26))
ribs = "".join(f'<path d="M{x},450 C{x - 10},480 {x - 5},510 {x + 5},530" stroke-width="11"/><path d="M{x},450 C{x - 10},480 {x - 5},510 {x + 5},530" stroke="#fff" stroke-width="4"/>' for x in range(345, 520, 30))
legs = (limb("M380,470 L360,560", 18) + limb("M500,470 L520,560", 18)
        + '<ellipse cx="358" cy="565" rx="20" ry="9" {W} {D}/><ellipse cx="522" cy="565" rx="20" ry="9" {W} {D}/>')
tail = "".join(f'<rect x="{x}" y="{440 + (x - 560) * .35}" width="{20 - (x - 560) / 10}" height="{15 - (x - 560) / 15}" rx="5" {W} {D}/>' for x in range(560, 720, 24))
bones = bones.replace("{spine}", spine).replace("{ribs}", ribs).replace("{legs}", legs).replace("{tail}", tail).replace("{W}", W).replace("{D}", D)
svg("dinosaurs_fossil", 800, 600, f"""
{fancy_sun(700, 70, 30)}{cloud(150, 70, .5)}
<!-- tent and tools above ground -->
<path d="M60,300 L160,170 L260,300 Z" {W}/>
<path d="M160,170 L130,300 M160,170 L190,300 M160,170 V140 L195,152 L160,162" {W}/>
<path d="M560,300 L600,180" stroke-width="8"/><path d="M580,185 L625,175 L620,190 Z" {W}/>
<path d="M640,300 L630,250 H690 L680,300 Z" {W}/><path d="M635,250 C635,225 685,225 685,250" {D}/>
<path d="M330,300 L380,240 M370,235 L395,250 L385,262" stroke-width="7"/>
<path d="M0,300 H800"/>
<!-- earth layers -->
<path d="M0,370 C150,355 300,385 450,368 C600,352 700,380 800,365" />
<path d="M0,590 C200,575 400,600 800,580"/>
<g {P}>{dots(20, 320, 780, 355, 34, 3)}</g>
<g {P}>{"".join(f'<path d="M{x},{y} l10,-6 l12,4 l-4,8 Z"/>' for x, y in [(60, 420), (130, 520), (600, 400), (720, 520), (100, 470), (660, 560), (250, 560)])}</g>
{rock(60, 560, 60, 30, 3)}{rock(700, 470, 70, 30, 6)}
<!-- skeleton -->
{bones}
<!-- shell fossil -->
<circle cx="120" cy="400" r="22" {W}/><path d="M120,400 m-5,0 a5,5 0 1,1 10,0 a10,10 0 1,1 -20,0 a15,15 0 1,1 30,0" {D}/>
<!-- brush -->
<path d="M620,560 L700,520" stroke-width="7"/><path d="M700,520 L730,500 L740,515 L708,532 Z" {W}/>
""", "Fossil dig")
