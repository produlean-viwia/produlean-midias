import os, random
from playwright.sync_api import sync_playwright
BASE=os.path.dirname(os.path.abspath(__file__)); IMG=f"file://{BASE}/img"
W,H=1080,1350; F="/home/claude/render/node_modules/@fontsource"
FF="".join(f"@font-face{{font-family:'Space Grotesk';font-weight:{w};src:url(file://{F}/space-grotesk/files/space-grotesk-latin-{w}-normal.woff2)}}" for w in (500,700))
FF+="".join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(file://{F}/inter/files/inter-latin-{w}-normal.woff2)}}" for w in (400,500,600))
FF+=f"@font-face{{font-family:'Great Vibes';src:url(file://{F}/great-vibes/files/great-vibes-latin-400-normal.woff2)}}"
random.seed(7)
def spark(x,y,s,o):
    return f'<path transform="translate({x},{y}) scale({s/24})" d="M12 0C12.8 7 17 11.2 24 12 17 12.8 12.8 17 12 24 11.2 17 7 12.8 0 12 7 11.2 11.2 7 12 0z" fill="url(#gold)" opacity="{o}"/>'
deco=[]
# bokeh e brilhos concentrados nos cantos superiores e inferiores
for _ in range(70):
    zone=random.choice(["tl","tr","bl","br"])
    x=random.uniform(0,330) if zone in("tl","bl") else random.uniform(750,1080)
    y=random.uniform(0,380) if zone in("tl","tr") else random.uniform(1060,1350)
    r=random.choice([3,4,5,7,10,14]); deco.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="url(#gold)" opacity="{random.uniform(.25,.8):.2f}"/>')
for x,y,s,o in [(120,140,46,.9),(250,70,22,.7),(60,300,26,.6),(930,120,40,.9),(840,260,20,.6),(990,330,28,.7),(150,1180,30,.7),(900,1200,36,.8),(1000,1080,18,.6)]:
    deco.append(spark(x,y,s,o))
ribbons=('<path d="M-40 230 C120 120 200 300 360 160 S560 40 620 -30" fill="none" stroke="url(#gold)" stroke-width="5" opacity=".55"/>'
         '<path d="M1120 260 C960 170 900 330 760 200 S560 60 520 -30" fill="none" stroke="url(#gold)" stroke-width="4" opacity=".45"/>'
         '<path d="M-40 1250 C140 1150 260 1320 420 1230 S620 1300 700 1400" fill="none" stroke="url(#gold)" stroke-width="4" opacity=".4"/>')
svg=(f'<svg style="position:absolute;inset:0" width="{W}" height="{H}"><defs><linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">'
     '<stop offset="0" stop-color="#B8862B"/><stop offset=".45" stop-color="#E9C46A"/><stop offset=".7" stop-color="#C99A3A"/><stop offset="1" stop-color="#F3DB8E"/></linearGradient></defs>'
     + ribbons + "".join(deco) + '</svg>')
GOLDTXT="background:linear-gradient(135deg,#A97B22 0%,#E3BC5C 40%,#C08E2E 65%,#EED384 100%);-webkit-background-clip:text;background-clip:text;color:transparent"
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{FF}body{{margin:0}}</style></head><body>
<div style="position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:Inter,sans-serif;background:radial-gradient(ellipse at 50% 45%,#FFFFFF 0%,#FBF8F2 55%,#F1EBDF 100%)">
{svg}
<img src="{IMG}/logo-produlean-limpo.png" style="position:absolute;left:50%;top:150px;transform:translateX(-50%);height:60px">
<div style="position:absolute;left:0;right:0;top:330px;text-align:center">
<div style="font-family:'Great Vibes';font-size:170px;line-height:1;color:#3A332A;position:relative;z-index:2;margin-bottom:-70px">Feliz</div>
<div style="font-family:'Space Grotesk';font-weight:700;font-size:300px;line-height:1;letter-spacing:-10px;{GOLDTXT};filter:drop-shadow(0 6px 14px rgba(169,123,34,.25))">2027</div>
</div>
<div style="position:absolute;left:130px;right:130px;top:790px;text-align:center;color:#5A5045">
<p style="margin:0;font-size:31px;line-height:1.45;font-weight:500">Obrigado a cada cliente, parceiro e profissional que caminhou com a gente em 2026.</p>
<div style="margin:30px auto;width:90px;height:2px;background:linear-gradient(90deg,transparent,#C99A3A,transparent)"></div>
<p style="margin:0;font-size:31px;line-height:1.45;font-weight:500">Que Deus abençoe o seu novo ano com saúde, paz e muitas conquistas!</p>
<div style="margin-top:40px;font-size:22px;font-weight:600;letter-spacing:1px;color:#A0896A">MAICON, GISLAINE E TODO O TIME PRODULEAN</div></div>
</div></body></html>'''
open(f"{BASE}/ano3.html","w").write(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"]); pg=b.new_page(viewport={"width":W,"height":H})
    pg.goto(f"file://{BASE}/ano3.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    pg.screenshot(path=f"{BASE}/produlean-ano-novo-2027-dourado.png"); b.close()
