"""Colored category thumbnails: assets/categories/<category>.svg (200 x 200)."""
import math
import os
from lib import f, star, scallop_circle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../app/src/main/assets/categories")
INK = "#263238"


def icon(name, body):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f"{name}.svg"), "w") as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" stroke="{INK}" stroke-width="6" '
                 f'stroke-linecap="round" stroke-linejoin="round">\n{body.strip()}\n</svg>\n')


def fill(c):
    return f'fill="{c}"'


icon("farm", f"""
<path d="M20,175 Q100,160 180,175 V190 H20 Z" {fill("#8BC34A")}/>
<path d="M40,175 V95 L70,55 H130 L160,95 V175 Z" {fill("#E53935")}/>
<path d="M32,100 L70,48 H130 L168,100" fill="none" stroke-width="9"/>
<rect x="80" y="70" width="40" height="28" {fill("#FFF8E1")}/>
<path d="M80,70 L120,98 M120,70 L80,98" fill="none" stroke-width="4"/>
<rect x="70" y="115" width="60" height="60" {fill("#FFF8E1")}/>
<path d="M70,115 L130,175 M130,115 L70,175" fill="none"/>
""")

icon("wild", f"""
{scallop_circle(100, 100, 72, 14, 10).replace('fill="#fff"', fill("#FB8C00"))}
<circle cx="55" cy="58" r="16" {fill("#FFB74D")}/><circle cx="145" cy="58" r="16" {fill("#FFB74D")}/>
<circle cx="100" cy="105" r="58" {fill("#FFCA28")}/>
<circle cx="78" cy="95" r="8" fill="{INK}"/><circle cx="122" cy="95" r="8" fill="{INK}"/>
<ellipse cx="88" cy="128" rx="18" ry="14" {fill("#FFF3E0")}/><ellipse cx="112" cy="128" rx="18" ry="14" {fill("#FFF3E0")}/>
<path d="M88,110 Q100,104 112,110 Q108,122 100,124 Q92,122 88,110 Z" fill="{INK}"/>
<path d="M90,145 Q100,152 110,145" fill="none" stroke-width="4"/>
""")

icon("ocean", f"""
<path d="M10,160 Q35,145 60,160 T110,160 T160,160 T210,160 V195 H10 Z" {fill("#4FC3F7")}/>
<path d="M140,100 L185,65 C178,90 178,110 185,135 Z" {fill("#FF7043")}/>
<path d="M20,100 C50,40 130,40 150,100 C130,160 50,160 20,100 Z" {fill("#FFA726")}/>
<path d="M85,55 C70,80 70,120 85,145 C100,120 100,80 85,55 Z" {fill("#FFF3E0")}/>
<circle cx="52" cy="90" r="9" fill="{INK}"/>
<circle cx="160" cy="40" r="10" {fill("#E1F5FE")} stroke-width="4"/><circle cx="178" cy="18" r="6" {fill("#E1F5FE")} stroke-width="4"/>
""")

icon("dinosaurs", f"""
<path d="M20,180 Q100,168 180,180 V192 H20 Z" {fill("#8BC34A")}/>
<path d="M45,120 C20,140 10,160 5,175 C30,170 55,160 70,150 Z" {fill("#66BB6A")}/>
<rect x="70" y="140" width="22" height="40" rx="8" {fill("#66BB6A")}/><rect x="118" y="140" width="22" height="40" rx="8" {fill("#66BB6A")}/>
<ellipse cx="105" cy="125" rx="58" ry="40" {fill("#66BB6A")}/>
<path d="M130,105 C135,70 150,55 170,55 C192,55 195,80 185,90 C175,100 160,100 150,115 Z" {fill("#66BB6A")}/>
<circle cx="172" cy="70" r="6" fill="{INK}"/>
<path d="M70,92 L80,75 L92,88 L105,70 L118,86 L130,72" fill="none" stroke-width="5"/>
<circle cx="90" cy="125" r="9" {fill("#A5D6A7")} stroke-width="4"/><circle cx="118" cy="118" r="7" {fill("#A5D6A7")} stroke-width="4"/>
""")

icon("vehicles", f"""
<path d="M10,170 H190" fill="none"/>
<path d="M20,140 V110 Q20,95 38,93 L60,90 L82,58 Q88,52 98,52 H140 Q150,52 156,60 L178,92 Q190,96 190,112 V140 Q190,148 182,148 H28 Q20,148 20,140 Z" {fill("#E53935")}/>
<path d="M80,88 L96,64 H117 V88 Z" {fill("#B3E5FC")}/><path d="M127,88 V64 H140 L156,88 Z" {fill("#B3E5FC")}/>
<circle cx="58" cy="148" r="22" {fill("#455A64")}/><circle cx="58" cy="148" r="9" {fill("#CFD8DC")}/>
<circle cx="152" cy="148" r="22" {fill("#455A64")}/><circle cx="152" cy="148" r="9" {fill("#CFD8DC")}/>
<ellipse cx="182" cy="112" rx="6" ry="9" {fill("#FFEB3B")} stroke-width="4"/>
""")

icon("space", f"""
{star(35, 40, 14, attrs=fill("#FFEB3B"))}{star(165, 60, 10, attrs=fill("#FFEB3B"))}{star(160, 160, 12, attrs=fill("#FFEB3B"))}
<path d="M80,150 C82,175 92,188 100,198 C108,188 118,175 120,150 Z" {fill("#FF9800")}/>
<path d="M70,115 L45,165 L75,150 Z M130,115 L155,165 L125,150 Z" {fill("#E53935")}/>
<path d="M100,15 C135,45 140,95 132,155 H68 C60,95 65,45 100,15 Z" {fill("#ECEFF1")}/>
<path d="M76,55 Q100,64 124,55 C116,38 108,25 100,15 C92,25 84,38 76,55 Z" {fill("#E53935")}/>
<circle cx="100" cy="95" r="18" {fill("#4FC3F7")}/>
""")

icon("fantasy", f"""
<path d="M20,185 H180" fill="none"/>
<rect x="30" y="80" width="40" height="105" {fill("#CE93D8")}/><rect x="130" y="80" width="40" height="105" {fill("#CE93D8")}/>
<path d="M24,82 L50,30 L76,82 Z M124,82 L150,30 L176,82 Z" {fill("#7E57C2")}/>
<rect x="70" y="100" width="60" height="85" {fill("#E1BEE7")}/>
<path d="M66,102 L100,50 L134,102 Z" {fill("#7E57C2")}/>
<path d="M88,185 V155 Q100,138 112,155 V185 Z" {fill("#8D6E63")}/>
<path d="M50,30 V12 L66,18 L50,24 M150,30 V12 L166,18 L150,24" {fill("#FFEB3B")} stroke-width="4"/>
<rect x="42" y="110" width="16" height="20" rx="6" {fill("#FFF9C4")} stroke-width="4"/><rect x="142" y="110" width="16" height="20" rx="6" {fill("#FFF9C4")} stroke-width="4"/>
""")

petals = "".join(f'<circle cx="{f(100 + 34 * math.cos(math.radians(a)))}" cy="{f(78 + 34 * math.sin(math.radians(a)))}" r="22" {fill("#F06292")}/>' for a in range(0, 360, 60))
icon("nature", f"""
<path d="M20,185 Q100,170 180,185 V195 H20 Z" {fill("#8BC34A")}/>
<path d="M100,110 C95,140 105,160 100,185" fill="none" stroke-width="7"/>
<path d="M100,150 C80,130 55,135 50,150 C65,165 90,165 100,150 Z" {fill("#66BB6A")}/>
<path d="M100,140 C120,120 145,125 150,140 C135,155 110,155 100,140 Z" {fill("#66BB6A")}/>
{petals}
<circle cx="100" cy="78" r="22" {fill("#FFEB3B")}/>
""")

icon("holidays", f"""
<rect x="35" y="85" width="130" height="100" rx="6" {fill("#42A5F5")}/>
<rect x="25" y="65" width="150" height="30" rx="6" {fill("#64B5F6")}/>
<rect x="88" y="65" width="24" height="120" {fill("#FFEB3B")}/>
<path d="M100,65 C80,25 45,35 60,60 Z M100,65 C120,25 155,35 140,60 Z" {fill("#FFEB3B")}/>
<circle cx="100" cy="62" r="10" {fill("#FDD835")}/>
<circle cx="60" cy="130" r="8" {fill("#E3F2FD")} stroke-width="4"/><circle cx="140" cy="150" r="8" {fill("#E3F2FD")} stroke-width="4"/><circle cx="140" cy="115" r="6" {fill("#E3F2FD")} stroke-width="4"/>
""")

icon("everyday", f"""
<path d="M70,95 L100,190 L130,95 Z" {fill("#FFB74D")}/>
<path d="M78,110 L122,110 M84,130 L116,130 M90,150 L110,150 M85,100 L115,165 M115,100 L85,165" fill="none" stroke-width="3"/>
<circle cx="100" cy="72" r="38" {fill("#F48FB1")}/>
<path d="M62,85 Q70,100 80,88 Q90,102 100,88 Q110,102 120,88 Q130,100 138,85" {fill("#F48FB1")}/>
<circle cx="100" cy="30" r="10" {fill("#E53935")}/>
<path d="M100,20 Q104,8 112,6" fill="none" stroke-width="4"/>
<path d="M84,55 l4,6 M110,60 l5,3 M96,74 l-3,6" fill="none" stroke-width="4"/>
""")
