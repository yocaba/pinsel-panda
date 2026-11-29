import math
from lib import W, f, star, eye, cloud
from lib2 import *


def sparkle(x, y, r):
    return (f'<path d="M{x},{f(y - r)} Q{x},{y} {f(x + r)},{y} Q{x},{y} {x},{f(y + r)} Q{x},{y} {f(x - r)},{y} Q{x},{y} {x},{f(y - r)} Z" {W} {D}/>')


# ================= T-Rex (landscape) =================
body = 'cx="380" cy="385" rx="142" ry="115" transform="rotate(-20 380 385)"'
svg("dinosaurs_trex", 800, 600, f"""
{cloud(330, 95, .5)}{cloud(420, 60, .4)}
<!-- pterodactyl -->
<path d="M520,85 Q555,55 595,80 Q640,50 680,78 Q650,82 625,100 L600,96 L578,102 Q555,85 520,85 Z" {W} {D}/>
<path d="M595,80 L618,70 L640,76 L618,84 Z M600,74 L590,62" {W} {D}/>
<circle cx="610" cy="75" r="2" fill="#000"/>
{hills(800, 330, 30, 3)}
<!-- volcano -->
<path d="M30,330 L150,150 Q185,130 220,150 L340,330 Z" {W}/>
<path d="M150,150 Q185,170 220,150" />
<path d="M160,158 Q150,200 165,230 Q175,205 178,165 M195,165 Q200,215 212,240 Q222,205 210,160" {W} {D}/>
<path d="M90,330 L130,270 M260,300 L290,330 M250,250 L270,280" {D}/>
<circle cx="175" cy="115" r="22" {W} {D}/><circle cx="205" cy="95" r="28" {W} {D}/><circle cx="185" cy="65" r="20" {W} {D}/>
{palm(765, 545, 290, -35)}
<path d="M0,545 Q400,535 800,545"/>
<!-- far leg -->
<path d="M440,450 L448,535 Q442,550 458,550 L522,550 Q534,546 526,532 L505,455 Z" {W}/>
<path d="M470,550 L474,538 M495,550 L499,538" {D}/>
<!-- tail -->
<clipPath id="tail"><path d="M300,320 C230,360 150,430 75,500 C62,512 75,524 92,518 C170,492 260,472 330,452 Z"/></clipPath>
<path d="M300,320 C230,360 150,430 75,500 C62,512 75,524 92,518 C170,492 260,472 330,452 Z" {W}/>
{inside("tail", "".join(f'<path d="M{x},{300} C{x + 15},{400} {x + 20},{450} {x + 15},{540}"/>' for x in range(120, 330, 35)))}
<!-- neck -->
<path d="M395,300 C400,250 440,215 485,220 L560,245 C540,300 500,330 470,345 Z" {W}/>
<!-- body -->
<clipPath id="body"><ellipse {body}/></clipPath>
<ellipse {body} {W}/>
<g clip-path="url(#body)">
<ellipse cx="465" cy="400" rx="58" ry="110" transform="rotate(-20 465 400)" {W}/>
<clipPath id="belly"><ellipse cx="465" cy="400" rx="58" ry="110" transform="rotate(-20 465 400)"/></clipPath>
{inside("belly", "".join(f'<path d="M380,{y} L560,{y - 60}"/>' for y in range(300, 560, 22)))}
</g>
{"".join(f'<circle cx="{x}" cy="{y}" r="{r}" {W}/><circle cx="{x}" cy="{y}" r="{r * .5}" {D}/>' for x, y, r in [(330, 315, 16), (285, 365, 12), (378, 285, 10), (255, 420, 10), (405, 335, 8)])}
<!-- near leg -->
<path d="M300,470 L290,532 Q284,548 300,548 L378,548 Q392,545 384,532 L372,480 Z" {W}/>
<path d="M290,548 L298,534 L306,548 M318,548 L326,534 L334,548 M346,548 L354,534 L362,548" {W} {D}/>
<clipPath id="thigh"><ellipse cx="335" cy="440" rx="72" ry="60"/></clipPath>
<ellipse cx="335" cy="440" rx="72" ry="60" {W}/>
{inside("thigh", dots(270, 395, 405, 500, 30, 6))}
<!-- arm -->
<path d="M492,340 C520,336 538,350 542,370 C530,372 520,362 498,362 Z" {W}/>
<path d="M542,370 L556,366 M540,374 L548,386" {D}/>
<!-- head -->
<clipPath id="head"><path d="M440,190 C440,120 510,95 590,100 C668,105 712,135 712,185 C712,230 672,250 612,252 L510,255 C465,255 440,230 440,190 Z"/></clipPath>
<path d="M440,190 C440,120 510,95 590,100 C668,105 712,135 712,185 C712,230 672,250 612,252 L510,255 C465,255 440,230 440,190 Z" {W}/>
<g clip-path="url(#head)"><path d="M560,215 Q635,238 705,200 L720,260 L540,270 Z" {W}/></g>
<path d="M600,226 L606,242 L614,228 M645,226 L651,242 L659,224 M680,214 L686,228 L694,210" {W} {D}/>
<path d="M610,232 Q630,246 660,236" {D}/>
<ellipse cx="600" cy="158" rx="24" ry="20" {W} {D}/>
{eye(602, 160, 13)}
<path d="M570,128 Q600,114 630,130"/>
<ellipse cx="690" cy="160" rx="6" ry="4" fill="#000"/>
<circle cx="530" cy="200" r="15" {D}/>
<path d="M480,140 Q492,130 504,140 M500,118 Q512,108 524,118 M535,108 Q547,98 559,108" {D}/>
<!-- nest -->
<ellipse cx="640" cy="500" rx="28" ry="36" transform="rotate(-10 640 500)" {W}/>
<circle cx="632" cy="488" r="5" {D}/><circle cx="646" cy="510" r="4" {D}/>
<ellipse cx="690" cy="505" rx="25" ry="32" transform="rotate(12 690 505)" {W}/>
<circle cx="682" cy="492" r="5" {D}/><circle cx="696" cy="512" r="4" {D}/>
<path d="M590,505 C600,560 730,560 740,505 Z" {W}/>
<path d="M600,520 L730,515 M605,535 L725,530 M615,548 L715,545 M610,512 L630,545 M660,515 L650,552 M700,512 L715,545" {D}/>
<!-- plants -->
{leaf(60, 545, 90, -110, .3, 4)}{leaf(60, 545, 80, -70, .3, 4)}{leaf(60, 545, 70, -150, .3, 3)}
{grass_band(0, 800, 590, 16, 26, 11)}
{rock(180, 590, 70, 30, 3)}
""", "T-Rex")

# ================= Car in the street (landscape) =================
def wheel(cx, cy):
    spokes = " ".join(f"M{f(cx + 14 * math.cos(math.radians(a)))},{f(cy + 14 * math.sin(math.radians(a)))} "
                      f"L{f(cx + 36 * math.cos(math.radians(a)))},{f(cy + 36 * math.sin(math.radians(a)))}" for a in range(-90, 270, 72))
    tread = " ".join(f"M{f(cx + 50 * math.cos(math.radians(a)))},{f(cy + 50 * math.sin(math.radians(a)))} "
                     f"L{f(cx + 58 * math.cos(math.radians(a)))},{f(cy + 58 * math.sin(math.radians(a)))}" for a in range(0, 360, 20))
    return (f'<circle cx="{cx}" cy="{cy}" r="58" {W}/><path d="{tread}" {D}/>'
            f'<circle cx="{cx}" cy="{cy}" r="40" {W}/><circle cx="{cx}" cy="{cy}" r="34" {D}/>'
            f'<path d="{spokes}"/><circle cx="{cx}" cy="{cy}" r="13" {W}/><circle cx="{cx}" cy="{cy}" r="4" fill="#000"/>')


def building(x, w, top, roof="flat", seed=0):
    out = [f'<rect x="{x}" y="{top}" width="{w}" height="{330 - top}" {W}/>']
    if roof == "gable":
        out.append(f'<path d="M{x - 10},{top} L{x + w / 2},{top - 60} L{x + w + 10},{top} Z" {W}/>')
    else:
        out.append(f'<rect x="{x - 8}" y="{top - 14}" width="{w + 16}" height="14" {W}/>')
    cols = max(2, int(w // 55))
    gap = w / cols
    y = top + 20
    while y + 40 < 320:
        for c in range(cols):
            wx = x + c * gap + gap / 2 - 15
            out.append(f'<rect x="{f(wx)}" y="{y}" width="30" height="36" {W} {D}/><path d="M{f(wx + 15)},{y} V{y + 36} M{f(wx)},{y + 18} H{f(wx + 30)}" {P}/>')
        y += 58
    return "".join(out)


svg("vehicles_car", 800, 600, f"""
{fancy_sun(720, 60, 28)}
{cloud(250, 60, .55)}{cloud(480, 45, .45)}
{bird(400, 70)}{bird(430, 90, .7)}
{building(20, 150, 150, "gable")}
{building(190, 120, 110)}
{tree(370, 330, 190, 6)}
{building(450, 170, 140)}
{building(640, 110, 180, "gable")}
<!-- traffic light -->
<rect x="765" y="240" width="14" height="140" {W}/>
<rect x="745" y="150" width="54" height="110" rx="10" {W}/>
<circle cx="772" cy="175" r="12" {W} {D}/><circle cx="772" cy="205" r="12" {W} {D}/><circle cx="772" cy="235" r="12" {W} {D}/>
<!-- sidewalk -->
<clipPath id="walk"><rect x="0" y="330" width="800" height="50"/></clipPath>
<rect x="-10" y="330" width="820" height="50" {W}/>
{inside("walk", bricks(0, 330, 800, 380, 60, 25))}
<path d="M0,380 H800" />
<path d="M30,585 H130 M230,585 H330 M430,585 H530 M630,585 H730" stroke-width="8"/>
<g transform="translate(0,85)">
<!-- car -->
<path d="M70,395 C50,385 40,370 55,360 M60,405 C35,410 25,395 35,385" {D}/>
<circle cx="45" cy="372" r="14" {W} {D}/><circle cx="25" cy="350" r="10" {W} {D}/>
<path d="M100,385 L100,325 Q100,292 140,287 L235,280 L305,198 Q318,185 342,185 L515,185 Q540,185 555,200 L630,280 L700,290 Q730,295 730,330 L730,385 Q730,400 715,400 L115,400 Q100,400 100,385 Z" {W}/>
<path d="M320,275 L357,212 H425 V275 Z" {W}/>
<path d="M445,275 V212 H512 Q526,212 534,222 L578,275 Z" {W}/>
<path d="M340,262 L370,222 M360,265 L385,232 M470,262 L490,225 M490,265 L508,236" {D}/>
<path d="M435,285 V395 M270,285 V395 M600,290 Q610,330 600,395"/>
<path d="M105,335 H725 M105,352 H725" {D}/>
<rect x="295" y="300" width="36" height="10" rx="5" {W} {D}/><rect x="460" y="300" width="36" height="10" rx="5" {W} {D}/>
<path d="M580,262 L600,250 L612,268 L590,276 Z" {W} {D}/>
<ellipse cx="712" cy="318" rx="15" ry="19" {W}/><ellipse cx="712" cy="318" rx="7" ry="10" {D}/>
<clipPath id="grille"><rect x="690" y="356" width="40" height="26"/></clipPath>
<rect x="690" y="356" width="40" height="26" {W} {D}/>
{inside("grille", stripes(690, 356, 730, 382, 7, 90))}
<rect x="96" y="302" width="22" height="30" rx="6" {W}/>
<rect x="88" y="378" width="40" height="14" rx="6" {W} {D}/><rect x="700" y="382" width="42" height="14" rx="6" {W} {D}/>
<circle cx="390" cy="240" r="14" {W} {D}/><path d="M384,238 h1 M396,238 h1 M384,246 Q390,250 396,246" {D}/>
{wheel(230, 400)}
{wheel(600, 400)}
</g>
{grass_band(0, 60, 330, 10, 18, 2)}
""", "Car")

# ================= Rocket in space (portrait) =================
rocket_body = "M300,80 C385,165 405,290 392,525 L208,525 C195,290 215,165 300,80 Z"
svg("space_rocket", 600, 800, f"""
{"".join(star(x, y, r) for x, y, r in [(520, 60, 20), (470, 520, 22), (90, 470, 18), (545, 330, 14), (60, 640, 16), (540, 690, 18)])}
{"".join(sparkle(x, y, r) for x, y, r in [(250, 40, 14), (440, 240, 12), (150, 380, 12), (520, 450, 10), (80, 300, 10)])}
{"".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#000"/>' for x, y in [(30, 60), (180, 30), (420, 120), (570, 160), (40, 380), (560, 580), (170, 700), (440, 760)])}
<!-- saturn -->
<path d="M30,265 C10,240 160,190 200,215" />
<clipPath id="sat"><circle cx="115" cy="225" r="58"/></clipPath>
<circle cx="115" cy="225" r="58" {W}/>
{inside("sat", "".join(f'<path d="M40,{y} Q115,{y + 20} 190,{y - 15}"/>' for y in range(185, 290, 22)))}
<path d="M195,213 C225,235 60,300 30,266" stroke-width="12"/>
<path d="M195,213 C225,235 60,300 30,266" stroke="#fff" stroke-width="3"/>
<!-- moon -->
<circle cx="490" cy="150" r="55" {W}/>
<circle cx="470" cy="130" r="14" {D}/><circle cx="510" cy="175" r="10" {D}/><circle cx="505" cy="125" r="7" {D}/><circle cx="465" cy="175" r="6" {D}/>
<!-- comet -->
<circle cx="80" cy="120" r="16" {W}/>
<path d="M95,112 L180,60 M98,124 L190,90 M90,104 L150,45" {D}/>
<!-- smoke -->
<path d="M150,800 C100,780 110,720 160,725 C170,690 230,690 245,720 L355,720 C370,690 430,690 440,725 C490,720 500,780 450,800 Z" {W}/>
<!-- flames -->
<path d="M240,570 C245,650 270,700 300,760 C330,700 355,650 360,570 Z" {W}/>
<path d="M262,578 C266,630 282,665 300,705 C318,665 334,630 338,578 Z" {W}/>
<path d="M282,585 C284,615 292,635 300,655 C308,635 316,615 318,585 Z" {W}/>
<!-- fins -->
<clipPath id="finl"><path d="M218,400 L130,565 L222,535 Z"/></clipPath>
<path d="M218,400 L130,565 L222,535 Z" {W}/>
{inside("finl", stripes(120, 400, 230, 570, 18, 60))}
<clipPath id="finr"><path d="M382,400 L470,565 L378,535 Z"/></clipPath>
<path d="M382,400 L470,565 L378,535 Z" {W}/>
{inside("finr", stripes(370, 400, 480, 570, 18, 120))}
<!-- nozzle -->
<path d="M235,520 L222,582 H378 L365,520 Z" {W}/>
<path d="M230,545 H370 M226,565 H374" {D}/>
<!-- body -->
<clipPath id="rb"><path d="{rocket_body}"/></clipPath>
<path d="{rocket_body}" {W}/>
<g clip-path="url(#rb)">
<path d="M200,190 Q300,215 400,190 L400,60 L200,60 Z" {W}/>
<clipPath id="nose"><path d="M200,190 Q300,215 400,190 L400,60 L200,60 Z"/></clipPath>
{inside("nose", "".join(f'<circle cx="{x}" cy="{y}" r="8"/>' for x, y in [(270, 150), (330, 160), (300, 115), (250, 185), (350, 185)]))}
<path d="M195,445 Q300,470 405,445 L405,540 L195,540 Z" {W}/>
<clipPath id="band"><path d="M195,445 Q300,470 405,445 L405,540 L195,540 Z"/></clipPath>
{inside("band", stripes(190, 445, 410, 540, 24, 50))}
</g>
<path d="M215,215 Q300,238 385,215" {D}/>
<path d="M212,420 Q300,442 388,420" {D}/>
{"".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#000"/>' for x, y in [(225, 230), (255, 240), (345, 240), (375, 230), (222, 405), (260, 415), (340, 415), (378, 405)])}
<circle cx="300" cy="320" r="62" {W}/>
<circle cx="300" cy="320" r="48" {W}/>
<!-- astronaut -->
<circle cx="300" cy="328" r="30" {W} {D}/>
<rect x="282" y="314" width="36" height="20" rx="10" {W} {D}/>
<circle cx="292" cy="324" r="3" fill="#000"/><circle cx="308" cy="324" r="3" fill="#000"/>
<path d="M293,342 Q300,348 307,342" {D}/>
<path d="M265,358 Q300,345 335,358 L340,368 H260 Z" {W} {D}/>
<path d="M262,300 Q275,282 295,278" {D}/>
""", "Rocket")

# ================= Unicorn with rainbow (portrait) =================
bands = "".join(
    f'<path d="M{300 - r},560 A{r},{r} 0 0,1 {300 + r},560" stroke-width="5"/>' for r in (270, 240, 210, 180, 150))
mane = "M310,238 C250,228 205,262 215,312 C165,322 150,382 180,422 C135,452 135,522 175,552 C130,592 140,662 180,692 C165,712 165,730 175,748 L252,748 C232,702 237,652 257,612 C242,562 247,512 272,472 C257,422 267,372 297,332 C292,292 302,262 310,238 Z"
svg("fantasy_unicorn", 600, 800, f"""
{bands}
<path d="M30,560 C5,560 0,520 30,515 C30,480 80,470 95,500 C120,480 160,500 150,530 C175,535 170,565 150,565 Z" {W}/>
<path d="M450,580 C425,580 420,540 450,535 C450,500 500,490 515,520 C540,500 585,515 575,545 C600,550 598,582 575,582 Z" {W}/>
{star(80, 90, 28)}{star(530, 150, 24)}{star(540, 640, 20)}
{"".join(sparkle(x, y, r) for x, y, r in [(170, 60, 14), (460, 70, 12), (560, 420, 12), (60, 360, 12), (500, 740, 12)])}
{heart(470, 690, 22)}{heart(60, 640, 16)}
<!-- horn and ear -->
<clipPath id="horn"><path d="M335,248 L398,82 L380,262 Z"/></clipPath>
<path d="M335,248 L398,82 L380,262 Z" {W}/>
{inside("horn", "".join(f'<path d="M320,{y} Q360,{y - 8} 410,{y - 30}"/>' for y in range(105, 280, 24)))}
<path d="M300,262 L282,170 L350,245 Z" {W}/>
<path d="M302,245 L292,200 L328,240" {D}/>
<!-- head -->
<path d="M170,740 C160,580 190,430 260,305 C282,268 305,250 335,245 C385,240 425,275 452,322 L508,402 C530,435 518,478 478,484 C442,488 410,474 386,468 C362,474 346,502 341,545 C336,605 350,670 372,740 Z" {W}/>
<path d="M350,328 Q380,354 410,328" />
<path d="M356,338 L346,352 M370,345 L366,360 M386,347 L388,362 M402,340 L410,353" {D}/>
<path d="M352,312 Q380,298 408,312" {D}/>
<circle cx="420" cy="398" r="17" {D}/>
<ellipse cx="490" cy="432" rx="7" ry="10" fill="#000"/>
<path d="M452,466 Q470,482 488,468" />
<path d="M455,420 Q470,400 495,405" {D}/>
<!-- necklace -->
<path d="M200,640 Q270,690 360,660" {D}/>
{"".join(f'<circle cx="{x}" cy="{y}" r="9" {W} {D}/>' for x, y in [(215, 650), (240, 665), (268, 674), (298, 676), (328, 670)])}
{heart(345, 685, 14)}
<!-- mane -->
<clipPath id="mane"><path d="{mane}"/></clipPath>
<path d="{mane}" {W}/>
<g clip-path="url(#mane)">
<path d="M310,238 C260,270 240,300 215,312 M297,332 C250,360 210,390 180,422 M272,472 C230,500 200,520 175,552 M257,612 C220,640 200,670 180,692" />
<path d="M280,260 C255,285 240,300 228,310 M265,360 C240,385 215,400 195,410 M245,520 C225,535 205,545 190,548 M240,660 C220,670 205,680 195,688" {D}/>
</g>
<path d="M330,250 C350,285 345,310 318,328 C352,322 382,300 388,270 C370,275 350,262 330,250 Z" {W}/>
<path d="M340,268 C355,285 352,300 340,312" {D}/>
<g {D}>{daisy(235, 340, 32, 10)}{daisy(195, 590, 30, 10)}{daisy(235, 470, 26, 9)}</g>
""", "Unicorn")

# ================= Butterfly in the garden (portrait) =================
up = "M292,330 C230,200 120,140 70,190 C30,240 70,330 140,370 C190,395 250,390 292,372 Z"
lo = "M292,385 C230,392 150,420 140,490 C135,560 200,582 245,542 C275,512 290,462 295,412 Z"
wing = f"""
<clipPath id="UPID"><path d="{up}"/></clipPath>
<path d="{up}" {W}/>
<g clip-path="url(#UPID)">
<path d="{up}" transform="translate(292,350) scale(.72) translate(-292,-350)" {W}/>
<path d="M292,350 L60,170 M292,350 L120,140 M292,350 L40,260 M292,350 L80,370 M292,350 L190,130" />
<path d="{up}" transform="translate(292,350) scale(.72) translate(-292,-350)"/>
<path d="{up}" transform="translate(292,350) scale(.38) translate(-292,-350)" {W}/>
{"".join(f'<circle cx="{x}" cy="{y}" r="9" {W}/>' for x, y in [(80, 200), (105, 170), (150, 160), (60, 250), (85, 320), (130, 355), (195, 375)])}
</g>
<clipPath id="LOID"><path d="{lo}"/></clipPath>
<path d="{lo}" {W}/>
<g clip-path="url(#LOID)">
<path d="{lo}" transform="translate(292,395) scale(.7) translate(-292,-395)" {W}/>
<path d="M292,395 L130,470 M292,395 L160,560 M292,395 L230,580" />
<path d="{lo}" transform="translate(292,395) scale(.7) translate(-292,-395)"/>
{"".join(f'<circle cx="{x}" cy="{y}" r="8" {W}/>' for x, y in [(150, 450), (148, 500), (170, 545), (215, 560)])}
<circle cx="230" cy="470" r="18" {W}/><circle cx="230" cy="470" r="7" fill="#000"/>
</g>
<path d="M270,280 C250,215 235,180 205,168"/>
<circle cx="200" cy="162" r="11" {W}/>
"""
svg("nature_butterfly", 600, 800, f"""
{fancy_sun(80, 80, 30)}
{cloud(420, 90, .6)}
<!-- bee -->
<ellipse cx="300" cy="120" rx="22" ry="16" transform="rotate(-20 300 120)" {W} {D}/>
<ellipse cx="290" cy="100" rx="12" ry="18" transform="rotate(-30 290 100)" {W} {D}/>
<ellipse cx="310" cy="98" rx="10" ry="16" transform="rotate(20 310 98)" {W} {D}/>
<clipPath id="bee"><ellipse cx="300" cy="120" rx="22" ry="16" transform="rotate(-20 300 120)"/></clipPath>
<g clip-path="url(#bee)" {D}><path d="M292,100 V145 M304,98 V145" stroke-width="5"/></g>
<circle cx="280" cy="128" r="3" fill="#000"/>
<path d="M325,112 L336,108" {D}/>
{wing.replace("UPID", "ul").replace("LOID", "ll")}
<g transform="translate(600,0) scale(-1,1)">{wing.replace("UPID", "ur").replace("LOID", "lr")}</g>
<ellipse cx="300" cy="410" rx="20" ry="115" {W}/>
<path d="M281,350 H319 M280,380 H320 M280,410 H320 M281,440 H319 M283,470 H317 M287,500 H313" {D}/>
<circle cx="300" cy="285" r="30" {W}/>
<circle cx="290" cy="280" r="4" fill="#000"/><circle cx="310" cy="280" r="4" fill="#000"/>
<path d="M289,294 Q300,304 311,294" {D}/>
<!-- garden -->
<path d="M0,790 Q300,770 600,790"/>
{stem_flower(90, 790, 170, 44, "daisy")}
{stem_flower(220, 790, 120, 26, "tulip", -1)}
{stem_flower(370, 790, 150, 30, "round")}
{stem_flower(510, 790, 180, 46, "daisy", -1)}
{stem_flower(450, 790, 90, 20, "tulip")}
{leaf(300, 790, 90, -60, .35, 4)}{leaf(300, 790, 80, -120, .35, 3)}
<!-- ladybug on leaf -->
<ellipse cx="342" cy="725" rx="26" ry="20" transform="rotate(-60 342 725)" {W} {D}/>
<path d="M330,744 L356,706" {D}/>
<circle cx="332" cy="748" r="9" {W} {D}/>
<circle cx="350" cy="718" r="4" fill="#000"/><circle cx="335" cy="722" r="4" fill="#000"/><circle cx="352" cy="736" r="4" fill="#000"/>
{grass_band(0, 600, 800, 14, 24, 4)}
""", "Butterfly")

# ================= Christmas tree (portrait) =================
def bauble(x, y, r, kind, cid):
    pat = {"stripes": stripes(x - r, y - r, x + r, y + r, 8, 0),
           "dots": dots(x - r, y - r, x + r, y + r, 10, 2),
           "zigzag": f'<path d="{zigzag(x - r, x + r, y - 4, 4, 5)} {zigzag(x - r, x + r, y + 6, 4, 5)}"/>'}[kind]
    return (f'<rect x="{x - 6}" y="{y - r - 9}" width="12" height="10" {W} {D}/>'
            f'<clipPath id="{cid}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>'
            f'<circle cx="{x}" cy="{y}" r="{r}" {W}/>' + inside(cid, pat))


def beads(path_pts, n):
    (x0, y0), (cx, cy), (x1, y1) = path_pts
    out = [f'<path d="M{x0},{y0} Q{cx},{cy} {x1},{y1}" {D}/>']
    for i in range(1, n):
        t = i / n
        bx = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1
        by = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1
        out.append(f'<circle cx="{f(bx)}" cy="{f(by)}" r="5" {W} {D}/>')
    return "".join(out)


def present(x, y, w, h, kind, cid):
    pat = {"dots": dots(x, y, x + w, y + h, 22, 4),
           "stripes": stripes(x, y, x + w, y + h, 20, 45),
           "zigzag": "".join(f'<path d="{zigzag(x, x + w, yy, 6, 10)}"/>' for yy in range(int(y) + 14, int(y + h), 22))}[kind]
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {W}/>' + inside(cid, pat) +
            f'<rect x="{x + w / 2 - 10}" y="{y}" width="20" height="{h}" {W}/>'
            f'<path d="M{x + w / 2},{y} C{x + w / 2 - 25},{y - 40} {x + w / 2 - 55},{y - 25} {x + w / 2 - 30},{y - 5} Z M{x + w / 2},{y} C{x + w / 2 + 25},{y - 40} {x + w / 2 + 55},{y - 25} {x + w / 2 + 30},{y - 5} Z" {W}/>'
            f'<circle cx="{x + w / 2}" cy="{y - 4}" r="8" {W}/>')


svg("holidays_christmas_tree", 600, 800, f"""
<!-- window -->
<rect x="30" y="40" width="150" height="190" {W}/>
<rect x="42" y="52" width="126" height="166" {W}/>
<path d="M105,52 V218 M42,135 H168"/>
{snowflake(75, 90, 16)}{snowflake(140, 175, 14)}{snowflake(138, 85, 10)}
<path d="M60,200 A20,20 0 1,0 80,170 A15,15 0 1,1 60,200 Z" {W} {D}/>
<!-- garland on the wall -->
<path d="M380,40 Q470,100 570,40" />
{"".join(leaf(x, y, 30, a, .4, 1) for x, y, a in [(400, 52, 60), (430, 68, 120), (470, 78, 70), (510, 72, 110), (545, 58, 60)])}
<!-- floor -->
<path d="M0,690 H600" />
<path d="M0,730 H600 M0,770 H600 M120,690 V730 M330,690 V730 M520,690 V730 M60,730 V770 M250,730 V770 M440,730 V770 M160,770 V800 M380,770 V800" {D}/>
<!-- stand -->
<path d="M245,615 L230,690 H370 L355,615 Z" {W}/>
<clipPath id="stand"><path d="M245,615 L230,690 H370 L355,615 Z"/></clipPath>
{inside("stand", f'<path d="{zigzag(220, 380, 645, 8, 12)}"/><path d="{zigzag(220, 380, 668, 8, 12)}"/>')}
<rect x="275" y="590" width="50" height="30" {W}/>
<!-- tree -->
<path d="M300,330 L118,600 Q164,620 210,600 Q255,625 300,600 Q345,625 390,600 Q436,620 482,600 Z" {W}/>
<path d="M300,215 L158,440 Q194,460 230,440 Q265,462 300,440 Q335,462 370,440 Q406,460 442,440 Z" {W}/>
<path d="M300,115 L198,295 Q232,313 266,295 Q300,315 334,295 Q368,313 402,295 Z" {W}/>
{beads([(185, 515), (300, 570), (420, 500)], 14)}
{beads([(225, 345), (300, 385), (368, 325)], 10)}
{beads([(250, 215), (300, 238), (350, 205)], 7)}
{bauble(260, 262, 15, "stripes", "b1")}
{bauble(342, 250, 14, "dots", "b2")}
{bauble(215, 405, 17, "zigzag", "b3")}
{bauble(305, 412, 16, "stripes", "b4")}
{bauble(390, 405, 15, "dots", "b5")}
{bauble(185, 565, 18, "dots", "b6")}
{bauble(290, 545, 17, "zigzag", "b7")}
{bauble(380, 560, 18, "stripes", "b8")}
<!-- candy canes -->
{"".join(f'<path d="M{x},{y} V{y - 30} A10,10 0 0,0 {x - 20},{y - 30}" stroke-width="11"/><path d="M{x},{y} V{y - 30} A10,10 0 0,0 {x - 20},{y - 30}" stroke="#fff" stroke-width="4"/>' for x, y in [(445, 580), (250, 480)])}
{star(300, 100, 50)}
{star(300, 104, 24)}
<!-- presents -->
{present(60, 620, 130, 110, "dots", "p1")}
{present(400, 650, 150, 90, "stripes", "p2")}
{present(220, 700, 120, 80, "zigzag", "p3")}
""", "Christmas tree")

# ================= House with garden (landscape) =================
wall = 'x="195" y="280" width="330" height="240"'
roof = "M165,295 L360,130 L555,295 Z"
svg("everyday_house", 800, 600, f"""
{fancy_sun(80, 75, 32)}
{cloud(560, 90, .7)}{cloud(300, 60, .45)}
{bird(220, 110)}{bird(250, 130, .7)}
<!-- chimney -->
<clipPath id="chim"><rect x="440" y="140" width="44" height="100"/></clipPath>
<rect x="440" y="140" width="44" height="100" {W}/>
{inside("chim", bricks(440, 140, 484, 240, 22, 14))}
<rect x="434" y="128" width="56" height="14" {W}/>
<circle cx="470" cy="105" r="12" {W} {D}/><circle cx="485" cy="78" r="16" {W} {D}/><circle cx="510" cy="50" r="20" {W} {D}/>
<!-- walls -->
<clipPath id="wall"><rect {wall}/></clipPath>
<rect {wall} {W}/>
{inside("wall", bricks(195, 280, 525, 520, 44, 22))}
<!-- roof -->
<clipPath id="roof"><path d="{roof}"/></clipPath>
<path d="{roof}" {W}/>
{inside("roof", scales(165, 150, 555, 300, 16))}
<path d="M155,300 L360,122 L565,300" stroke-width="12"/>
<path d="M155,300 L360,122 L565,300" stroke="#fff" stroke-width="3"/>
<circle cx="360" cy="230" r="30" {W}/>
<circle cx="360" cy="230" r="22" {W}/>
<path d="M338,230 H382 M360,208 V252" {D}/>
<!-- door -->
<path d="M315,520 V430 Q355,382 395,430 V520 Z" {W}/>
<path d="M330,505 V460 H380 V505 Z M330,445 Q355,412 380,445 Z" {W} {D}/>
<circle cx="385" cy="478" r="5" fill="#000"/>
<rect x="300" y="520" width="110" height="14" {W}/>
<rect x="290" y="534" width="130" height="14" {W}/>
<!-- windows -->
{"".join(f'''<rect x="{x - 24}" y="315" width="20" height="80" {W}/><rect x="{x + 74}" y="315" width="20" height="80" {W}/>
<path d="M{x - 20},325 H{x - 8} M{x - 20},340 H{x - 8} M{x - 20},355 H{x - 8} M{x - 20},370 H{x - 8} M{x - 20},385 H{x - 8} M{x + 78},325 H{x + 90} M{x + 78},340 H{x + 90} M{x + 78},355 H{x + 90} M{x + 78},370 H{x + 90} M{x + 78},385 H{x + 90}" {D}/>
<rect x="{x}" y="315" width="70" height="80" {W}/><path d="M{x + 35},315 V395 M{x},355 H{x + 70}" {D}/>
<path d="M{x + 8},325 L{x + 22},341" {D}/>
<rect x="{x - 6}" y="398" width="82" height="22" {W}/>
<circle cx="{x + 10}" cy="392" r="9" {W} {D}/><circle cx="{x + 35}" cy="388" r="11" {W} {D}/><circle cx="{x + 60}" cy="392" r="9" {W} {D}/>''' for x in (230, 420))}
<!-- path stones -->
{"".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" {W} {D}/>' for x, y in [(355, 560), (335, 580), (375, 582)] for rx, ry in [(16, 7)])}
<path d="M0,550 H290 M420,550 H800"/>
<!-- apple tree -->
{tree(680, 550, 290, 9, apples=7)}
<!-- birdhouse -->
<rect x="707" y="395" width="6" height="50" {W}/>
<rect x="690" y="350" width="40" height="45" {W} {D}/>
<path d="M684,352 L710,330 L736,352 Z" {W} {D}/>
<circle cx="710" cy="370" r="7" fill="#000"/>
<!-- fence -->
{"".join(f'<path d="M{x},550 V478 L{x + 11},464 L{x + 22},478 V550 Z" {W}/>' for x in range(20, 180, 32))}
<rect x="10" y="492" width="180" height="12" {W}/>
<rect x="10" y="522" width="180" height="12" {W}/>
<!-- bushes and mailbox -->
<path d="{bubble_crown(250, 525, 45, 28, 7, 2)}" {W}/>
<path d="{bubble_crown(570, 525, 50, 30, 8, 5)}" {W}/>
<rect x="132" y="555" width="8" height="45" {W}/>
<path d="M110,520 H155 Q170,520 170,540 V560 H110 Z" {W}/>
<path d="M155,520 Q140,520 140,540 V560" {D}/>
<path d="M165,510 V530 H178 V518 Z" {W} {D}/>
{grass_band(0, 800, 600, 15, 24, 8)}
{stem_flower(470, 600, 45, 14, "daisy")}{stem_flower(520, 600, 55, 14, "tulip")}{stem_flower(230, 600, 40, 13, "round")}
""", "House")
