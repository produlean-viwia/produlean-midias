import os
from playwright.sync_api import sync_playwright

BASE = "/home/claude/angel"
IMG = f"file://{BASE}/img"
OUT = f"{BASE}/png"
os.makedirs(OUT, exist_ok=True)
W, H, N = 1080, 1350, 7
DARK, CREAM, YEL = "#282829", "#F3F1EC", "#FFF212"
HG = "font-family:'Space Grotesk',sans-serif"
F = "/home/claude/render/node_modules/@fontsource"
FF = ""
for w in (500, 700):
    FF += f"@font-face{{font-family:'Space Grotesk';font-weight:{w};src:url(file://{F}/space-grotesk/files/space-grotesk-latin-{w}-normal.woff2)}}"
for w in (400, 500, 600, 700):
    FF += f"@font-face{{font-family:Inter;font-weight:{w};src:url(file://{F}/inter/files/inter-latin-{w}-normal.woff2)}}"

slides = []


def page(n, theme, body, swipe=True, bgimg=None, bgpos="center"):
    n = len(slides) + 1
    bg, fg, muted = {"dark": (DARK, "#FFFFFF", "#A3A3A3"), "light": (CREAM, DARK, "#5E5E5E"), "yellow": (YEL, DARK, "#3A3A3A")}[theme]
    logo = f"{IMG}/logo-produlean-branco.png" if theme == "dark" else f"{IMG}/logo-produlean.png"
    back = ""
    if bgimg:
        back = (f'<div style="position:absolute;inset:0;background:url({bgimg}) {bgpos}/cover"></div>'
                f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,40,41,.45) 0%,rgba(40,40,41,.05) 22%,rgba(40,40,41,.55) 48%,rgba(40,40,41,.97) 66%)"></div>')
    foot = (f'<div style="display:flex;justify-content:space-between;align-items:center;font-size:24px;font-weight:600;color:{muted}">'
            f'<div>@produlean_oficial</div><div>{"Arraste para o lado &#8594;" if swipe else ""}</div></div>')
    html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{FF}body{{margin:0}}b{{font-weight:700}}</style></head><body>
<div style="position:relative;width:{W}px;height:{H}px;background:{bg};overflow:hidden">{back}
<div style="position:relative;width:{W}px;height:{H}px;box-sizing:border-box;padding:88px 88px 80px;color:{fg};font-family:Inter,sans-serif;display:flex;flex-direction:column;justify-content:space-between;gap:32px">
<div style="display:flex;justify-content:space-between;align-items:center">
<img src="{logo}" style="height:66px;width:auto;display:block">
<div style="font-size:26px;font-weight:600;color:{muted}">{n:02d}/{N:02d}</div></div>
{body}
{foot}
</div></div></body></html>'''
    slides.append(html)


def kicker(t, color=YEL, text=DARK):
    return f'<div style="align-self:flex-start;background:{color};color:{text};font-weight:700;font-size:22px;letter-spacing:2px;padding:10px 18px;border-radius:999px">{t}</div>'


def photo(src, h, label=None, lab_bg=DARK, lab_fg="#FFFFFF", pos="center", size="cover"):
    lab = f'<div style="position:absolute;left:16px;top:16px;background:{lab_bg};color:{lab_fg};font-weight:700;font-size:19px;letter-spacing:1.5px;padding:8px 14px;border-radius:999px">{label}</div>' if label else ""
    return f'<div style="position:relative;flex:1;height:{h}px;border-radius:18px;background:url({IMG}/{src}) {pos}/{size}">{lab}</div>'


def bullets(items, color="#3F3F3F", size=27, dot=DARK):
    return '<div style="display:flex;flex-direction:column;gap:14px">' + "".join(
        f'<div style="display:flex;gap:18px;align-items:flex-start"><div style="flex:0 0 12px;height:12px;margin-top:13px;background:{dot};border-radius:3px"></div><div style="font-size:{size}px;line-height:1.4;color:{color}">{t}</div></div>'
        for t in items) + '</div>'


H1 = f"margin:0;{HG};font-weight:700;letter-spacing:-1px;line-height:1.05"

# 01 capa
page(1, "dark", f'''
<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;gap:28px">
{kicker("PROGRAMA +IDEIAS · ANGELGRES")}
<h1 style="{H1};font-size:88px;line-height:1.02;letter-spacing:-2px">Ideia de chão de fábrica <span style="color:{YEL}">vira resultado. E vira prêmio.</span></h1>
<p style="margin:0;font-size:32px;line-height:1.4;color:#D8D8D8">Encerramento do 4º ciclo do programa de melhorias da Angelgres.</p>
</div>''', bgimg=f"{IMG}/p1-blur.jpg", bgpos="center 30%")

# 02 numeros
tiles = "".join(
    f'<div style="background:{bg};border-radius:20px;padding:28px 30px;display:flex;flex-direction:column;gap:6px">'
    f'<div style="{HG};font-weight:700;font-size:104px;line-height:1;letter-spacing:-3px;color:{DARK}">{a}</div>'
    f'<div style="font-size:26px;font-weight:600;color:#3F3F3F">{b}</div></div>'
    for a, b, bg in [("24", "ideias cadastradas", "#FFFFFF"), ("20", "aprovadas pelo comitê", "#FFFFFF"),
                     ("12", "já implantadas", YEL), ("5", "em implantação", "#FFFFFF")])
page(2, "light", f'''
<div style="display:flex;flex-direction:column;gap:28px">
{kicker("O 4º CICLO EM NÚMEROS", DARK, YEL)}
<h2 style="{H1};font-size:64px">Seis meses de ideias saindo do papel</h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">{tiles}</div>
<div style="display:flex">{photo("abertura.jpg", 300, "10/12/2026 · EVENTO DE RECONHECIMENTO", pos="center 38%")}</div>
</div>''')

# 04 melhorias
page(4, "light", f'''
<div style="display:flex;flex-direction:column;gap:26px">
{kicker("IDEIAS IMPLANTADAS", DARK, YEL)}
<h2 style="{H1};font-size:62px">Melhorias que nasceram de quem faz</h2>
<div style="display:flex;gap:18px">{photo("feltro.jpg", 400, pos="center 40%")}{photo("antequebras.jpg", 400, pos="center 40%")}</div>
{bullets(["Carrinho para a troca de feltro da máquina Nano",
          "Sistema anti-quebras na entrada da retífica",
          "Sistema para levantar as cabeças da polidora",
          "Tração e alinhamento entre trenos da retífica da linha 02"], size=27)}
</div>''')

# 05 autores apresentam
page(5, "dark", f'''
<div style="display:flex;flex-direction:column;gap:28px">
{kicker("O DIA DO RECONHECIMENTO")}
<h2 style="{H1};font-size:62px">Quem fez a melhoria <span style="color:{YEL}">apresentou o resultado</span></h2>
<div style="display:flex;gap:16px">{photo("apres1.jpg", 520, pos="66% 58%", size="auto 165%")}{photo("apres2.jpg", 520, pos="70% 62%", size="auto 165%")}{photo("apres3.jpg", 520, pos="76% 62%", size="auto 165%")}</div>
<p style="margin:0;font-size:29px;line-height:1.45;color:#E2E2E2">Antes e depois na tela, microfone na mão e a fábrica ouvindo. <b style="color:#FFFFFF">É assim que uma ideia vira cultura.</b></p>
</div>''')

# 06 premiacao
page(6, "yellow", f'''
<div style="display:flex;flex-direction:column;gap:24px">
{kicker("PREMIAÇÃO", DARK, YEL)}
<h2 style="{H1};font-size:62px">Reconhecer fecha o ciclo e puxa o próximo</h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">
<div style="height:330px;border-radius:18px;background:url({IMG}/p1-blur.jpg) center 55%/cover"></div>
<div style="height:330px;border-radius:18px;background:url({IMG}/p2-blur.jpg) center 55%/cover"></div>
<div style="height:330px;border-radius:18px;background:url({IMG}/p3-blur.jpg) center 50%/cover"></div>
<div style="height:330px;border-radius:18px;background:url({IMG}/p4-blur.jpg) center 50%/cover"></div>
</div>
<div style="font-size:27px;line-height:1.4;color:{DARK}">Parabéns aos premiados e a todos que colocaram uma ideia no quadro.</div>
</div>''')

# 07 olhar produlean
page(7, "dark", f'''
<div style="display:flex;flex-direction:column;gap:28px">
{kicker("O OLHAR DA PRODULEAN")}
<h2 style="{H1};font-size:62px">Kaizen não é evento. <span style="color:{YEL}">É sistema.</span></h2>
<div style="display:flex;gap:18px">{photo("banner.jpg", 330, pos="center 45%")}{photo("numeros.jpg", 330, pos="center 45%")}</div>
{bullets(["A ideia nasce de quem executa o trabalho todos os dias",
          "Critério claro diz o que vale e quanto vale",
          "O quadro de gestão à vista mostra o que está andando",
                    "Reconhecimento público mantém o programa vivo ciclo após ciclo"], color="#E2E2E2", size=26, dot=YEL)}
</div>''')

# 08 CTA
page(8, "yellow", f'''
<div style="display:flex;flex-direction:column;gap:36px">
<h2 style="margin:0;{HG};font-weight:700;font-size:84px;line-height:1.02;letter-spacing:-2px">Quantas ideias da sua equipe estão paradas na cabeça de alguém?</h2>
<p style="margin:0;font-size:33px;line-height:1.4;color:{DARK}">A Produlean estrutura programas de ideias e Kaizen com a sua equipe: regras, comitê, gestão à vista e <b>reconhecimento</b>.</p>
<div style="align-self:flex-start;background:{DARK};color:#FFFFFF;border-radius:999px;padding:26px 44px;font-size:34px;font-weight:700;display:flex;gap:18px;align-items:center">Chame no direct <span style="color:{YEL}">&#8594;</span></div>
<div style="font-size:26px;font-weight:600;color:{DARK}">Parabéns, equipe Angelgres!</div>
</div>''', swipe=False)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": W, "height": H})
    for i, html in enumerate(slides, 1):
        path = f"{BASE}/tmp{i}.html"
        open(path, "w").write(html)
        pg.goto("file://" + path)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        ov = pg.evaluate("(()=>{const r=document.body.firstElementChild.lastElementChild;return r.scrollHeight})()")
        pg.screenshot(path=f"{OUT}/produlean-angelgres-ideias-{i:02d}.png", clip={"x": 0, "y": 0, "width": W, "height": H})
        print(i, "altura", ov, "OVERFLOW" if ov > H else "")
    b.close()
