"""Posts de Natal e Ano Novo 2026/2027 - Produlean (imagem única 1080x1350)."""
import os
from playwright.sync_api import sync_playwright
BASE = os.path.dirname(os.path.abspath(__file__))
IMG = f"file://{BASE}/img"
W, H = 1080, 1350
DARK, CREAM, YEL = "#282829", "#F3F1EC", "#FFF212"
HG = "font-family:'Space Grotesk',sans-serif"
F = "/home/claude/render/node_modules/@fontsource"
FF = "".join(f"@font-face{{font-family:'Space Grotesk';font-weight:{w};src:url(file://{F}/space-grotesk/files/space-grotesk-latin-{w}-normal.woff2)}}" for w in (500, 700))
FF += "".join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(file://{F}/inter/files/inter-latin-{w}-normal.woff2)}}" for w in (400, 500, 600, 700))

def spark(x, y, s, c, o=1):
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px;opacity:{o}" width="{s}" height="{s}" viewBox="0 0 24 24">'
            f'<path d="M12 0C12.8 7 17 11.2 24 12 17 12.8 12.8 17 12 24 11.2 17 7 12.8 0 12 7 11.2 11.2 7 12 0z" fill="{c}"/></svg>')

def selo(t, bg, fg):
    star = f'<svg width="24" height="24" viewBox="0 0 24 24"><path d="M12 2l2.9 6.6 7.1.6-5.4 4.7 1.6 7-6.2-3.7-6.2 3.7 1.6-7L2 9.2l7.1-.6z" fill="{fg}"/></svg>'
    return (f'<div style="display:flex;align-items:center;gap:12px;background:{bg};color:{fg};border-radius:10px;padding:10px 18px">{star}'
            f'<div style="{HG};font-weight:700;font-size:22px;letter-spacing:3px">{t}</div></div>')

def wrap(bg, inner):
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{FF}body{{margin:0}}</style></head><body>'
            f'<div style="position:relative;width:{W}px;height:{H}px;background:{bg};overflow:hidden;font-family:Inter,sans-serif">{inner}</div></body></html>')

NIGHT = "#1F2433"
# estrela de Belém com raios e um presépio em traço simples (desenho original)
estrela = f"""<svg style="position:absolute;left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{YEL}" stop-opacity=".55"/><stop offset="1" stop-color="{YEL}" stop-opacity="0"/></radialGradient></defs>
<circle cx="540" cy="300" r="220" fill="url(#g)"/>
<g stroke="{YEL}" stroke-linecap="round" opacity=".35" stroke-width="2">
<line x1="540" y1="300" x2="540" y2="110"/><line x1="540" y1="300" x2="380" y2="180"/><line x1="540" y1="300" x2="700" y2="180"/>
<line x1="540" y1="300" x2="330" y2="300"/><line x1="540" y1="300" x2="750" y2="300"/></g>
<line x1="540" y1="300" x2="540" y2="560" stroke="{YEL}" stroke-width="3" opacity=".5" stroke-dasharray="2 14" stroke-linecap="round"/>
<path d="M540 246 C546 286 554 294 594 300 554 306 546 314 540 354 534 314 526 306 486 300 526 294 534 286 540 246z" fill="{YEL}"/>
<g fill="none" stroke="#F3F1EC" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
<path d="M400 690 L540 590 L680 690"/><path d="M425 672 L425 800"/><path d="M655 672 L655 800"/>
<path d="M470 800 L496 744 L584 744 L610 800"/><path d="M500 744 Q540 712 580 744"/>
<path d="M340 800 L740 800"/></g>
<circle cx="540" cy="730" r="14" fill="#F3F1EC"/>
</svg>"""
natal = wrap(NIGHT, f"""{estrela}
<div style="position:absolute;left:88px;right:88px;top:80px;display:flex;justify-content:space-between;align-items:center">
<img src="{IMG}/logo-produlean-branco.png" style="height:62px">{selo("FELIZ NATAL", YEL, DARK)}</div>
<div style="position:absolute;left:96px;right:96px;top:850px;color:#FFFFFF;text-align:center">
<h1 style="margin:0;{HG};font-weight:700;font-size:62px;line-height:1.05;letter-spacing:-1px">O maior presente chegou em silêncio, numa manjedoura.</h1>
<p style="margin:26px auto 0;font-size:28px;line-height:1.45;color:#D9D9DE;max-width:820px">Neste Natal, celebramos o nascimento de Jesus e o que Ele nos ensina: servir, cuidar das pessoas e começar pelo simples.</p>
<p style="margin:26px 0 0;font-size:24px;font-style:italic;color:{YEL}">&ldquo;Glória a Deus nas alturas, e paz na terra aos homens de boa vontade.&rdquo;<br><span style="font-style:normal;font-size:20px;color:#A9ABB5">Lucas 2,14</span></p>
<div style="margin-top:34px;font-size:23px;font-weight:600;color:#A9ABB5">Maicon, Gislaine e todo o time Produlean</div></div>""")


def natal_foto(img, pos):
    return wrap("#111", f"""<div style="position:absolute;inset:0;background:url({BASE and 'file://'+BASE}/ia/{img}) {pos}/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,12,22,.55) 0%,rgba(10,12,22,0) 18%,rgba(10,12,22,0) 52%,rgba(10,12,22,.88) 78%,rgba(10,12,22,.95) 100%)"></div>
<div style="position:absolute;left:88px;right:88px;top:80px;display:flex;justify-content:space-between;align-items:center">
<img src="{IMG}/logo-produlean-branco.png" style="height:62px">{selo("FELIZ NATAL", YEL, DARK)}</div>
<div style="position:absolute;left:88px;right:88px;bottom:80px;color:#FFFFFF;text-align:center">
<h1 style="margin:0;{HG};font-weight:700;font-size:60px;line-height:1.05;letter-spacing:-1px;text-shadow:0 2px 18px rgba(0,0,0,.5)">O maior presente chegou em silêncio, numa manjedoura.</h1>
<p style="margin:26px 0 0;font-size:25px;font-style:italic;color:{YEL}">&ldquo;Glória a Deus nas alturas, e paz na terra aos homens de boa vontade.&rdquo;<br><span style="font-style:normal;font-size:20px;color:#C9CAD2">Lucas 2,14</span></p>
<div style="margin-top:30px;font-size:23px;font-weight:600;color:#C9CAD2">Um santo e feliz Natal! · Maicon, Gislaine e todo o time Produlean</div></div>""")
natal_a = natal_foto("natal-a.jpg", "50% 30%")
GOLD = "#F5D27A"
natal_c = wrap("#0B0E1A", f"""<img src="file:///mnt/user-data/uploads/941e89a7-image.jpg" style="position:absolute;left:0;top:-20px;width:1080px;height:1080px">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,10,20,0) 0%,rgba(8,10,20,0) 58%,rgba(8,10,20,.8) 70%,#080A14 79%,#080A14 100%)"></div>
<div style="position:absolute;left:70px;right:70px;top:905px;text-align:center;color:#FFFFFF">
<div style="{HG};font-weight:700;font-size:136px;line-height:.95;letter-spacing:-4px;text-shadow:0 0 40px rgba(245,210,122,.55),0 0 90px rgba(245,210,122,.25)">Feliz Natal</div>
<div style="display:flex;align-items:center;justify-content:center;gap:18px;margin:22px 0 0">
<div style="width:150px;height:2px;background:linear-gradient(90deg,transparent,{GOLD})"></div>
<svg width="26" height="26" viewBox="0 0 24 24"><path d="M12 0C12.8 7 17 11.2 24 12 17 12.8 12.8 17 12 24 11.2 17 7 12.8 0 12 7 11.2 11.2 7 12 0z" fill="{GOLD}"/></svg>
<div style="width:150px;height:2px;background:linear-gradient(90deg,{GOLD},transparent)"></div></div>
<div style="margin-top:18px;{HG};font-weight:500;font-size:32px;line-height:1.25">O maior presente chegou em silêncio, numa manjedoura.</div>
<div style="margin-top:18px;font-size:22px;font-style:italic;color:{GOLD}">&ldquo;Glória a Deus nas alturas, e paz na terra aos homens de boa vontade.&rdquo; Lucas 2,14</div></div>
<div style="position:absolute;left:88px;right:88px;bottom:54px;display:flex;justify-content:center;align-items:center;gap:26px">
<img src="{IMG}/logo-produlean-branco.png" style="height:46px">
<div style="width:1px;height:40px;background:rgba(255,255,255,.35)"></div>
<div style="font-size:21px;font-weight:500;color:#C9CAD2">Maicon, Gislaine e todo o time Produlean</div></div>""")

# Ano Novo: escada de pequenos passos (melhoria contínua) subindo até 2027
steps = ""
x0, y0, sw, sh = 150, 1040, 92, 52
pts = []
for i in range(9):
    pts.append(f"{x0+i*sw},{y0-i*sh}"); pts.append(f"{x0+(i+1)*sw},{y0-i*sh}")
escada = f"""<svg style="position:absolute;left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<polyline points="{' '.join(pts)}" fill="none" stroke="{DARK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="{x0}" y1="{y0+70}" x2="{x0+9*sw+40}" y2="{y0+70}" stroke="#D6D2C8" stroke-width="3"/>
<circle cx="{x0+9*sw-30}" cy="{y0-8*sh-30}" r="22" fill="{YEL}" stroke="{DARK}" stroke-width="4"/>
<text x="{x0}" y="{y0+115}" font-family="Inter" font-size="24" font-weight="600" fill="#8A8780">2026</text>
<text x="{x0+9*sw-10}" y="{y0+115}" text-anchor="end" font-family="Inter" font-size="24" font-weight="600" fill="{DARK}">2027</text>
</svg>"""
ano = wrap(CREAM, f"""{escada}
<div style="position:absolute;left:88px;right:88px;top:80px;display:flex;justify-content:space-between;align-items:center">
<img src="{IMG}/logo-produlean.png" style="height:62px">
<div style="{HG};font-weight:700;font-size:22px;letter-spacing:3px;color:{DARK}">FELIZ 2027</div></div>
<div style="position:absolute;left:88px;right:88px;top:230px;color:{DARK}">
<h1 style="margin:0;{HG};font-weight:700;font-size:72px;line-height:1.04;letter-spacing:-1.5px">Um passo de cada vez.</h1>
<p style="margin:22px 0 0;font-size:30px;line-height:1.45;color:#4A4A4A;max-width:780px">Que 2027 seja feito de pequenas melhorias, todos os dias.</p></div>
<div style="position:absolute;left:88px;right:88px;bottom:70px;display:flex;justify-content:space-between;align-items:flex-end;color:#5E5E5E;font-size:23px;font-weight:600">
<div>Maicon, Gislaine e todo o time Produlean</div><div>@produlean_oficial</div></div>""")

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": W, "height": H})
    for name, html in (("produlean-natal-2026", natal), ("produlean-ano-novo-2027", ano), ("natal-opcao-1", natal_a), ("natal-opcao-3", natal_c)):
        path = f"{BASE}/{name}.html"; open(path, "w").write(html)
        pg.goto("file://" + path); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        pg.screenshot(path=f"{BASE}/{name}.png")
    b.close()
