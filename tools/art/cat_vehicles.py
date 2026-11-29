import math
from lib import W, f, star, eye, cloud
from lib2 import *


def wheel(cx, cy, r=58, spokes=5):
    sp = " ".join(f"M{f(cx + r * .24 * math.cos(math.radians(a)))},{f(cy + r * .24 * math.sin(math.radians(a)))} "
                  f"L{f(cx + r * .62 * math.cos(math.radians(a)))},{f(cy + r * .62 * math.sin(math.radians(a)))}" for a in range(-90, 270, 360 // spokes))
    tread = " ".join(f"M{f(cx + r * .86 * math.cos(math.radians(a)))},{f(cy + r * .86 * math.sin(math.radians(a)))} "
                     f"L{f(cx + r * math.cos(math.radians(a)))},{f(cy + r * math.sin(math.radians(a)))}" for a in range(0, 360, 20))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" {W}/><path d="{tread}" {D}/>'
            f'<circle cx="{cx}" cy="{cy}" r="{f(r * .69)}" {W}/><circle cx="{cx}" cy="{cy}" r="{f(r * .59)}" {D}/>'
            f'<path d="{sp}"/><circle cx="{cx}" cy="{cy}" r="{f(r * .22)}" {W}/><circle cx="{cx}" cy="{cy}" r="{f(r * .07)}" fill="#000"/>')


def road(w, top, bottom, dash_y):
    return (f'<path d="M0,{top} H{w}"/>' + f'<path d="M0,{bottom} H{w}"/>' +
            f'<path d="' + " ".join(f"M{x},{dash_y} H{x + 90}" for x in range(30, w, 200)) + '" stroke-width="8"/>')


def window_grid(x, y, cols, rows, w=30, h=36, gx=20, gy=20):
    out = []
    for r in range(rows):
        for c in range(cols):
            wx, wy = x + c * (w + gx), y + r * (h + gy)
            out.append(f'<rect x="{wx}" y="{wy}" width="{w}" height="{h}" {W} {D}/><path d="M{wx + w / 2},{wy} V{wy + h} M{wx},{wy + h / 2} H{wx + w}" {P}/>')
    return "".join(out)


def cone(x, y, s=1.0):
    return (f'<path d="M{f(x - 22 * s)},{y} L{f(x - 8 * s)},{f(y - 60 * s)} H{f(x + 8 * s)} L{f(x + 22 * s)},{y} Z" {W}/>'
            f'<path d="M{f(x - 16 * s)},{f(y - 20 * s)} H{f(x + 16 * s)} M{f(x - 12 * s)},{f(y - 38 * s)} H{f(x + 12 * s)}" stroke-width="7"/>'
            f'<rect x="{f(x - 30 * s)}" y="{y}" width="{f(60 * s)}" height="10" {W}/>')


# ================= Fire truck =================
svg("vehicles_fire_truck", 800, 600, f"""
{cloud(150, 70, .5)}{cloud(420, 60, .45)}{fancy_sun(720, 65, 28)}
<!-- fire station -->
<path d="M20,330 V140 H400 V330 Z" {W}/>
<clipPath id="station"><path d="M20,330 V140 H400 V330 Z"/></clipPath>
{inside("station", bricks(20, 140, 400, 330, 40, 20))}
<path d="M10,140 L210,80 L410,140 Z" {W}/>
<circle cx="210" cy="115" r="16" {W} {D}/><path d="M210,104 V115 L218,120" {D}/>
{"".join(f'<path d="M{x},330 V220 Q{x + 50},180 {x + 100},220 V330 Z" {W}/><path d="M{x + 8},260 H{x + 92} M{x + 8},295 H{x + 92}" {D}/>' for x in (50, 160, 270))}
<!-- tree with cat -->
{tree(620, 330, 230, 21)}
<path d="M650,230 C640,215 655,205 665,212 L670,200 L677,212 C690,212 695,228 685,236 C680,250 655,250 650,230 Z" {W} {D}/>
<circle cx="662" cy="222" r="2" fill="#000"/><circle cx="676" cy="222" r="2" fill="#000"/>
<!-- hydrant -->
<path d="M740,400 V350 C740,330 780,330 780,350 V400 Z" {W}/><rect x="732" y="400" width="56" height="12" {W}/>
<rect x="728" y="360" width="16" height="16" {W} {D}/><rect x="776" y="360" width="16" height="16" {W} {D}/>
{road(800, 330, 600, 560)}
<!-- truck -->
<g transform="translate(0,40)">
<rect x="90" y="300" width="400" height="150" rx="8" {W}/>
{"".join(f'<rect x="{x}" y="320" width="80" height="80" rx="6" {W}/><rect x="{x + 30}" y="355" width="20" height="8" rx="4" {W} {D}/>' for x in (105, 195, 285))}
<path d="M90,415 H490" {D}/><path d="M90,428 H490" {D}/>
<path d="M490,450 V280 Q490,260 510,260 H600 L660,330 Q690,340 690,370 V450 Z" {W}/>
<path d="M515,280 H590 L640,335 H515 Z" {W}/>
<path d="M535,320 L560,290 M555,325 L580,295" {D}/>
<rect x="520" y="355" width="30" height="8" rx="4" {W} {D}/>
<ellipse cx="682" cy="380" rx="10" ry="14" {W} {D}/>
<rect x="670" y="425" width="34" height="18" rx="6" {W} {D}/>
<rect x="530" y="245" width="40" height="18" rx="6" {W}/><path d="M540,245 L535,230 M560,245 L565,230" {D}/>
<!-- ladder -->
<path d="M110,280 L470,250 M110,300 L470,270" stroke-width="6"/>
<path d="{" ".join(f"M{x},{280 - (x - 110) * .083} V{300 - (x - 110) * .083}" for x in range(130, 470, 30))}" {D}/>
<rect x="420" y="250" width="40" height="55" {W}/>
<!-- hose reel -->
<circle cx="440" cy="370" r="0" />
{wheel(180, 455, 55)}{wheel(400, 455, 55)}{wheel(600, 455, 55)}
</g>
""", "Fire truck")

# ================= Police car =================
car_body = "M100,385 L100,325 Q100,292 140,287 L235,280 L305,198 Q318,185 342,185 L515,185 Q540,185 555,200 L630,280 L700,290 Q730,295 730,330 L730,385 Q730,400 715,400 L115,400 Q100,400 100,385 Z"
svg("vehicles_police_car", 800, 600, f"""
{cloud(150, 60, .5)}{cloud(560, 50, .45)}
{"".join(f'<rect x="{x}" y="{t}" width="{w}" height="{300 - t}" {W}/>' + window_grid(x + 15, t + 20, int((w - 15) // 50), int((280 - t) // 56)) for x, w, t in [(10, 170, 110), (200, 140, 70), (360, 200, 130), (580, 210, 90)])}
<path d="M0,300 H800"/>
<clipPath id="walk"><rect x="0" y="300" width="800" height="50"/></clipPath>
<rect x="0" y="300" width="800" height="50" {W}/>
{inside("walk", bricks(0, 300, 800, 350, 60, 25))}
{road(800, 350, 600, 575)}
<g transform="translate(0,90)">
<rect x="365" y="160" width="100" height="26" rx="10" {W}/>
<path d="M385,160 V186 M445,160 V186" {D}/>
<path d="M390,155 L380,140 M440,155 L450,140 M415,152 V135" {D}/>
<clipPath id="pbody"><path d="{car_body}"/></clipPath>
<path d="{car_body}" {W}/>
<g clip-path="url(#pbody)">
<rect x="90" y="320" width="660" height="40" {W}/>
{"".join(f'<rect x="{x}" y="{320 + (i % 2) * 20}" width="20" height="20" fill="#000"/>' for i, x in enumerate(range(90, 750, 20)))}
</g>
<path d="M320,275 L357,212 H425 V275 Z" {W}/>
<path d="M445,275 V212 H512 Q526,212 534,222 L578,275 Z" {W}/>
<path d="M340,262 L370,222 M470,262 L490,225" {D}/>
<path d="M435,285 V395 M270,285 V395"/>
{star(350, 300, 16)}
<ellipse cx="712" cy="318" rx="15" ry="19" {W}/>
<rect x="96" y="302" width="22" height="30" rx="6" {W}/>
<rect x="88" y="378" width="40" height="14" rx="6" {W} {D}/><rect x="700" y="382" width="42" height="14" rx="6" {W} {D}/>
{wheel(230, 400)}{wheel(600, 400)}
</g>
{cone(60, 560, .9)}{cone(760, 560, .9)}
<!-- traffic light -->
<rect x="770" y="190" width="12" height="110" {W}/>
<rect x="752" y="110" width="48" height="90" rx="10" {W}/>
<circle cx="776" cy="132" r="10" {W} {D}/><circle cx="776" cy="156" r="10" {W} {D}/><circle cx="776" cy="180" r="10" {W} {D}/>
""", "Police car")

# ================= Train =================
def wagon(x, w, cid):
    return (f'<rect x="{x}" y="300" width="{w}" height="110" rx="8" {W}/>'
            f'<rect x="{x - 8}" y="288" width="{w + 16}" height="16" rx="6" {W}/>'
            + "".join(f'<rect x="{x + 15 + i * 55}" y="318" width="40" height="40" rx="6" {W} {D}/>' for i in range(int((w - 15) // 55)))
            + f'<path d="M{x},380 H{x + w}" {D}/>'
            + wheel(x + 35, 425, 26, 4) + wheel(x + w - 35, 425, 26, 4))


svg("vehicles_train", 800, 600, f"""
{fancy_sun(80, 70, 28)}{cloud(330, 70, .45)}
<!-- smoke -->
<circle cx="640" cy="210" r="20" {W} {D}/><circle cx="610" cy="170" r="26" {W} {D}/><circle cx="560" cy="135" r="32" {W} {D}/><circle cx="495" cy="115" r="28" {W} {D}/>
{hills(800, 300, 70, 31)}
<!-- tunnel -->
<path d="M0,450 V250 C40,190 120,190 160,250 V450 Z" {W}/>
<path d="M30,450 V280 C55,235 105,235 130,280 V450 Z" fill="#000"/>
<clipPath id="tunnel"><path d="M0,450 V250 C40,190 120,190 160,250 V450 Z"/></clipPath>
{inside("tunnel", bricks(0, 190, 160, 450, 40, 22))}
<path d="M30,450 V280 C55,235 105,235 130,280 V450 Z" {W}/>
{pine(720, 300, 120)}{pine(770, 300, 90)}
<!-- tracks -->
<path d="M0,455 H800 M0,470 H800"/>
<path d="{" ".join(f"M{x},450 L{x - 8},490" for x in range(10, 800, 40))}" stroke-width="7"/>
<!-- wagons -->
{wagon(140, 170, "w1")}
<path d="M310,400 H330" stroke-width="8"/>
<rect x="330" y="330" width="120" height="80" rx="6" {W}/>
<path d="M330,330 C350,300 430,300 450,330" {W}/>
<g {D}>{"".join(f'<circle cx="{x}" cy="{y}" r="9" {W}/>' for x, y in [(350, 318), (372, 312), (395, 314), (418, 312), (438, 320)])}</g>
{wheel(365, 425, 26, 4)}{wheel(420, 425, 26, 4)}
<path d="M450,400 H470" stroke-width="8"/>
<!-- locomotive -->
<rect x="470" y="250" width="100" height="160" rx="6" {W}/>
<rect x="485" y="270" width="70" height="55" rx="6" {W}/><path d="M520,270 V325" {D}/>
<rect x="455" y="232" width="130" height="22" rx="8" {W}/>
<path d="M570,300 H690 C710,300 720,320 720,340 V410 H570 Z" {W}/>
<path d="{" ".join(f"M{x},300 V410" for x in range(600, 700, 30))}" {D}/>
<path d="M640,300 L630,230 H670 L660,300 Z" {W}/><rect x="622" y="218" width="56" height="16" rx="5" {W}/>
<path d="M590,300 V270 C590,255 615,255 615,270 V300" {W}/>
<path d="M720,390 L760,420 H720 Z" {W}/>
<ellipse cx="718" cy="320" rx="10" ry="14" {W} {D}/>
{wheel(510, 420, 34, 6)}{wheel(600, 425, 26, 4)}{wheel(670, 425, 26, 4)}
<path d="M510,420 L670,425" stroke-width="7"/>
<path d="M0,500 Q400,490 800,500"/>
{grass_band(0, 800, 590, 15, 26, 33)}
{stem_flower(90, 590, 50, 16, "daisy")}{stem_flower(420, 590, 45, 14, "round")}{stem_flower(710, 590, 55, 16, "tulip")}
""", "Train")

# ================= Airplane =================
plane = "M90,300 C90,270 140,255 220,255 L620,255 C680,255 730,275 740,300 C730,325 680,345 620,345 L220,345 C140,345 90,330 90,300 Z"
svg("vehicles_airplane", 800, 600, f"""
{fancy_sun(700, 70, 30)}{cloud(120, 110, .7)}{cloud(450, 90, .5)}{cloud(600, 470, .6)}
{bird(330, 70)}{bird(370, 90, .7)}
<!-- hot air balloon -->
<clipPath id="balloon"><path d="M60,430 C10,430 10,340 60,330 C110,340 110,430 60,430 Z"/></clipPath>
<path d="M60,430 C10,430 10,340 60,330 C110,340 110,430 60,430 Z" {W}/>
{inside("balloon", '<path d="M40,330 C30,370 35,410 50,430 M80,330 C90,370 85,410 70,430 M10,380 H110" stroke-width="3"/>')}
<path d="M45,428 L50,455 M75,428 L70,455" {D}/><rect x="45" y="455" width="30" height="22" rx="4" {W} {D}/>
<!-- city below -->
<path d="M120,600 V530 H170 V600 M190,600 V500 H240 V600 M260,600 V545 H320 V600 M500,600 V520 H560 V600 M580,600 V490 H630 V600 M650,600 V540 H720 V600" {W} {D}/>
<path d="{" ".join(f"M{x},{y} h10" for x, y in [(135, 550), (150, 570), (205, 520), (220, 545), (205, 570), (280, 565), (515, 540), (535, 565), (595, 510), (610, 535), (595, 560), (670, 560)])}" {D}/>
<path d="M0,600 H800"/>
<!-- plane -->
<path d="M380,300 L250,470 L310,470 L480,305 Z" {W}/>
<path d="M380,290 L300,160 L350,160 L470,290 Z" {W}/>
<ellipse cx="330" cy="430" rx="30" ry="16" transform="rotate(-50 330 430)" {W}/>
<path d="M110,280 L60,170 L120,170 L190,265 Z" {W}/>
<path d="{plane}" {W}/>
<path d="M90,300 C150,320 400,330 740,300" {D}/>
<path d="M660,265 C690,268 715,280 725,295 H660 Z" {W}/>
{"".join(f'<circle cx="{x}" cy="285" r="11" {W} {D}/>' for x in range(200, 620, 40))}
<path d="M560,270 V330 H600 V270 Z" {W} {D}/>
{star(90, 210, 22)}
<path d="M150,330 H220 M150,320 H200" {D}/>
""", "Airplane")

# ================= Ship =================
hull = "M90,380 H720 L670,480 H150 Z"
svg("vehicles_ship", 800, 600, f"""
{cloud(330, 70, .5)}{cloud(580, 100, .45)}{fancy_sun(90, 70, 28)}
{bird(450, 60)}{bird(490, 80, .7)}{bird(220, 120, .8)}
<!-- lighthouse -->
<path d="M690,380 L710,180 H760 L780,380 Z" {W}/>
<clipPath id="lh"><path d="M690,380 L710,180 H760 L780,380 Z"/></clipPath>
{inside("lh", '<rect x="680" y="220" width="110" height="35" stroke-width="3"/><rect x="680" y="290" width="110" height="35" stroke-width="3"/>')}
<rect x="705" y="140" width="60" height="42" {W}/><path d="M700,140 L735,110 L770,140 Z" {W}/>
<path d="M720,140 V182 M750,140 V182" {D}/>
<path d="M670,380 C690,360 780,360 800,380 Z" {W}/>
<!-- funnels and cabins -->
<clipPath id="f1"><path d="M290,250 L300,150 H360 L370,250 Z"/></clipPath>
<path d="M290,250 L300,150 H360 L370,250 Z" {W}/>{inside("f1", '<rect x="280" y="170" width="100" height="25" stroke-width="3"/>')}
<clipPath id="f2"><path d="M420,250 L430,150 H490 L500,250 Z"/></clipPath>
<path d="M420,250 L430,150 H490 L500,250 Z" {W}/>{inside("f2", '<rect x="410" y="170" width="100" height="25" stroke-width="3"/>')}
<circle cx="340" cy="120" r="16" {W} {D}/><circle cx="365" cy="95" r="22" {W} {D}/><circle cx="470" cy="120" r="14" {W} {D}/>
<rect x="200" y="250" width="380" height="60" {W}/>
{"".join(f'<rect x="{x}" y="265" width="30" height="30" rx="4" {W} {D}/>' for x in range(215, 570, 45))}
<rect x="160" y="310" width="480" height="70" {W}/>
{"".join(f'<circle cx="{x}" cy="345" r="14" {W}/><circle cx="{x}" cy="345" r="8" {D}/>' for x in range(190, 640, 50))}
<path d="M520,250 V200 L580,215 L520,230" {W}/>
<path d="M150,310 V250 M150,250 L130,265 M150,250 L170,265" {D}/>
<path d="{hull}" {W}/>
<path d="M100,400 H710 M110,420 H700" {D}/>
<circle cx="600" cy="445" r="20" {W}/><circle cx="600" cy="445" r="10" {W} {D}/>
<!-- sea -->
<path d="M0,470 C40,450 80,450 120,470 C160,490 200,490 240,470 C280,450 320,450 360,470 C400,490 440,490 480,470 C520,450 560,450 600,470 C640,490 680,490 720,470 C760,450 800,460 800,470"/>
{waves(0, 500, 800, 590, 30, 8, 80)}
{fishy(120, 560, .6, False, 0)}{fishy(700, 540, .6, True, 1)}
""", "Ship")

# ================= Excavator =================
svg("vehicles_excavator", 800, 600, f"""
{fancy_sun(700, 70, 28)}{cloud(260, 70, .5)}
<!-- crane in background -->
<path d="M90,450 V100 M120,450 V100" {D}/>
<path d="{" ".join(f"M90,{y} L120,{y + 30} M120,{y} L90,{y + 30}" for y in range(100, 450, 30))}" {P}/>
<path d="M60,100 H330 M60,90 H330" {D}/><path d="M300,100 V180" {D}/><path d="M290,180 H310 V195 H290 Z" {W} {D}/>
<!-- fence -->
<path d="M0,450 H800"/>
{"".join(f'<rect x="{x}" y="380" width="120" height="60" {W} {D}/><path d="M{x},380 L{x + 120},440 M{x + 120},380 L{x},440" {P}/>' for x in range(150, 700, 130))}
<!-- dirt pile -->
<path d="M560,520 C580,430 700,420 780,520 Z" {W}/>
<g {P}>{dots(580, 450, 770, 515, 22, 3)}</g>
{rock(620, 520, 40, 20, 2)}
<!-- tracks -->
<path d="M120,470 C120,440 140,430 170,430 H400 C430,430 450,440 450,470 C450,500 430,515 400,515 H170 C140,515 120,500 120,470 Z" {W}/>
{"".join(f'<circle cx="{x}" cy="472" r="{r}" {W}/><circle cx="{x}" cy="472" r="{r * .35}" {D}/>' for x, r in [(165, 30), (235, 22), (285, 22), (335, 22), (405, 30)])}
<path d="{" ".join(f"M{x},430 V440 M{x},505 V515" for x in range(180, 400, 22))}" {D}/>
<!-- body -->
<rect x="140" y="370" width="300" height="60" rx="8" {W}/>
<path d="M150,390 H260 M150,405 H260" {D}/>
<path d="M290,370 V250 Q290,230 310,230 H390 L430,290 V370 Z" {W}/>
<path d="M305,250 H385 L415,300 H305 Z" {W}/>
<path d="M320,290 L350,258 M340,295 L370,260" {D}/>
<circle cx="337" cy="320" r="0"/>
<rect x="190" y="320" width="16" height="50" {W}/>
<!-- arm -->
{limb("M420,330 L540,210 L650,300", 36)}
<circle cx="540" cy="210" r="14" {W} {D}/><circle cx="420" cy="330" r="14" {W} {D}/>
<path d="M630,300 C640,350 690,370 720,350 L700,300 Z" {W}/>
<path d="M650,350 L640,365 M675,360 L670,377 M700,356 L702,372" stroke-width="7"/>
{limb("M470,280 L560,260", 14)}
{cone(90, 560, .8)}{cone(500, 560, .8)}
<path d="M0,540 Q400,530 800,540"/>
<g {P}>{dots(20, 555, 780, 590, 34, 3)}</g>
""", "Excavator")

# ================= Bicycle in the park =================
def bike_wheel(cx, cy, r):
    sp = " ".join(f"M{cx},{cy} L{f(cx + r * math.cos(math.radians(a)))},{f(cy + r * math.sin(math.radians(a)))}" for a in range(0, 360, 20))
    return f'<circle cx="{cx}" cy="{cy}" r="{r + 8}" {W} stroke-width="8"/><circle cx="{cx}" cy="{cy}" r="{r}"/><path d="{sp}" {P}/><circle cx="{cx}" cy="{cy}" r="9" {W}/>'


svg("vehicles_bicycle", 800, 600, f"""
{fancy_sun(90, 70, 28)}{cloud(330, 70, .5)}{cloud(560, 100, .45)}
{tree(120, 420, 260, 41)}{tree(700, 400, 230, 42, apples=0)}
<!-- bench -->
<rect x="500" y="330" width="160" height="14" {W}/><rect x="500" y="352" width="160" height="14" {W}/>
<rect x="490" y="380" width="180" height="16" {W}/>
<path d="M510,396 V430 M650,396 V430 M520,366 V380 M640,366 V380" stroke-width="7"/>
<!-- balloons -->
<path d="M580,330 C570,250 560,200 540,180 M580,330 C585,250 600,200 610,170" {D}/>
<ellipse cx="535" cy="155" rx="24" ry="30" {W}/><ellipse cx="612" cy="145" rx="24" ry="30" {W}/>
<path d="M530,186 L540,186 L535,178 Z M607,176 L617,176 L612,168 Z" {W} {D}/>
<!-- path -->
<path d="M0,430 Q400,410 800,430"/>
<path d="M0,580 Q400,560 800,580"/>
<g {P}>{"".join(f'<ellipse cx="{x}" cy="{y}" rx="18" ry="8"/>' for x, y in [(60, 470), (180, 520), (300, 460), (450, 540), (560, 470), (700, 520), (760, 465)])}</g>
<!-- bicycle -->
{bike_wheel(250, 470, 75)}{bike_wheel(530, 470, 75)}
<path d="M250,470 L340,360 L480,360 L530,470 M340,360 L390,470 L480,360 M390,470 L250,470" stroke-width="9"/>
<path d="M330,345 L360,345 M345,345 L340,360" stroke-width="8"/>
<path d="M310,335 C310,320 370,320 375,335 C370,345 320,345 310,335 Z" {W}/>
<path d="M480,360 L470,320 L500,310" stroke-width="8"/>
<circle cx="390" cy="470" r="20" {W}/><path d="M390,470 L410,500 M400,500 H420" stroke-width="6"/>
<!-- basket with flowers -->
<path d="M500,330 L515,390 H585 L600,330 Z" {W}/>
<path d="{" ".join(f"M{x},330 L{x + 5},390" for x in range(515, 600, 15))} M505,350 H595 M510,370 H590" {P}/>
<g {D}>{daisy(525, 315, 22, 9)}{daisy(560, 300, 22, 9)}{daisy(590, 318, 20, 8)}</g>
<path d="M210,490 C200,460 210,430 240,420" stroke-width="8"/>
<path d="M500,470 C510,430 540,420 570,430" stroke-width="8"/>
{grass_band(0, 800, 600, 15, 20, 43)}
""", "Bicycle")

# ================= Helicopter =================
heli = "M250,300 C250,220 320,190 400,190 C500,190 560,240 560,300 C560,350 520,370 460,370 L320,370 C270,370 250,340 250,300 Z"
svg("vehicles_helicopter", 800, 600, f"""
{fancy_sun(700, 70, 28)}{cloud(120, 90, .55)}{cloud(560, 160, .5)}
{bird(150, 200)}{bird(190, 220, .7)}
<!-- mountains and helipad -->
<path d="M0,480 L150,330 L230,400 L330,290 L480,480 Z" {W}/>
<path d="M300,330 L330,290 L360,330 L345,325 L330,340 L315,325 Z M125,355 L150,330 L175,355 L160,352 L150,362 L140,352 Z" {W} {D}/>
{pine(500, 480, 120)}{pine(560, 480, 90)}
<path d="M0,480 H800"/>
<ellipse cx="660" cy="520" rx="120" ry="34" {W}/>
<ellipse cx="660" cy="520" rx="95" ry="25" {D}/>
<path d="M640,505 V535 M680,505 V535 M640,520 H680" stroke-width="6"/>
<!-- helicopter -->
<path d="M540,280 L700,250 L705,280 L560,310 Z" {W}/>
<path d="M690,215 L710,255 L725,252 L715,212 Z" {W}/>
<circle cx="712" cy="262" r="22" {W} {D}/><path d="M712,240 V284 M690,262 H734" {D}/>
<path d="M290,400 H520 M320,370 V400 M480,370 V400" stroke-width="8"/>
<path d="M280,400 C270,400 270,385 280,385" stroke-width="8"/>
<clipPath id="heli"><path d="{heli}"/></clipPath>
<path d="{heli}" {W}/>
{inside("heli", '<path d="M250,320 C350,340 450,340 570,315 L570,330 C450,355 350,355 250,335 Z" stroke-width="3"/>')}
<path d="M270,280 C270,230 320,210 370,212 L380,290 L280,300 Z" {W}/>
<path d="M290,280 L330,230 M305,290 L345,240" {D}/>
<rect x="400" y="230" width="70" height="60" rx="8" {W}/>
<path d="M435,230 V290 M400,260 H470" {D}/>
<rect x="380" y="165" width="50" height="25" rx="6" {W}/>
<path d="M405,165 V150" stroke-width="8"/>
<path d="M150,145 H660" stroke-width="12"/><path d="M150,145 H660" stroke="#fff" stroke-width="4"/>
<circle cx="405" cy="146" r="12" {W}/>
<circle cx="330" cy="255" r="16" {W} {D}/><circle cx="325" cy="252" r="2" fill="#000"/><circle cx="337" cy="252" r="2" fill="#000"/><path d="M325,262 Q331,266 337,262" {D}/>
""", "Helicopter")

# ================= Bus =================
svg("vehicles_bus", 800, 600, f"""
{cloud(150, 70, .5)}{cloud(450, 60, .45)}{fancy_sun(720, 65, 28)}
{tree(80, 330, 210, 51)}{tree(560, 330, 180, 52)}
<!-- bus stop -->
<rect x="700" y="200" width="10" height="200" {W}/>
<circle cx="705" cy="190" r="30" {W}/><circle cx="705" cy="190" r="22" {D}/>
<path d="M694,178 V202 H716 M694,190 H710" {D}/>
<path d="M0,330 H800"/>
<clipPath id="walk"><rect x="0" y="330" width="800" height="50"/></clipPath>
<rect x="0" y="330" width="800" height="50" {W}/>{inside("walk", bricks(0, 330, 800, 380, 60, 25))}
{road(800, 380, 600, 580)}
<!-- bus -->
<g transform="translate(0,40)">
<path d="M70,460 V230 Q70,200 100,200 H600 Q640,200 655,240 L690,340 Q700,370 700,400 V460 Z" {W}/>
<path d="M70,330 H700 M70,350 H700" {D}/>
{"".join(f'<rect x="{x}" y="225" width="70" height="80" rx="8" {W}/><path d="M{x + 10},295 L{x + 30},240 M{x + 25},298 L{x + 45},245" {P}/>' for x in range(90, 500, 85))}
<!-- passengers -->
{"".join(f'<circle cx="{x}" cy="270" r="16" {W} {D}/><circle cx="{x - 5}" cy="267" r="2" fill="#000"/><circle cx="{x + 5}" cy="267" r="2" fill="#000"/><path d="M{x - 6},276 Q{x},281 {x + 6},276" {D}/>' for x in (125, 295, 465))}
<path d="M520,225 H610 Q630,225 640,250 L670,320 H520 Z" {W}/>
<path d="M540,305 L570,240 M560,310 L590,250" {P}/>
<rect x="520" y="345" width="80" height="110" rx="6" {W}/><path d="M560,345 V455" {D}/>
<ellipse cx="685" cy="400" rx="10" ry="16" {W} {D}/>
<rect x="60" y="440" width="40" height="16" rx="6" {W} {D}/><rect x="670" y="440" width="40" height="16" rx="6" {W} {D}/>
<rect x="100" y="180" width="200" height="22" rx="8" {W}/>
<rect x="100" y="380" width="140" height="40" rx="6" {W} {D}/>
{wheel(170, 460, 52)}{wheel(600, 460, 52)}
</g>
""", "Bus")
