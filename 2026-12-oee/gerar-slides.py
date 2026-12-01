import os
from playwright.sync_api import sync_playwright

BASE = "/home/claude/oee"
IMG = f"file://{BASE}/img"
OUT = f"{BASE}/png"
os.makedirs(OUT, exist_ok=True)
W, H, N = 1080, 1350, 9
DARK, CREAM, YEL = "#282829", "#F3F1EC", "#FFF212"
HG = "font-family:'Space Grotesk',sans-serif"
F = "/home/claude/render/node_modules/@fontsource"
FF = ""
for w in (500, 700):
    FF += f"@font-face{{font-family:'Space Grotesk';font-weight:{w};src:url(file://{F}/space-grotesk/files/space-grotesk-latin-{w}-normal.woff2)}}"
for w in (400, 500, 600, 700):
    FF += f"@font-face{{font-family:Inter;font-weight:{w};src:url(file://{F}/inter/files/inter-latin-{w}-normal.woff2)}}"

slides = []


def page(n, theme, body, swipe=True, bg=""):
    bgc, fg, muted = {"dark": (DARK, "#FFFFFF", "#A3A3A3"), "light": (CREAM, DARK, "#5E5E5E"), "yellow": (YEL, DARK, "#3A3A3A")}[theme]
    logo = f"{IMG}/logo-produlean-branco.png" if theme == "dark" else f"{IMG}/logo-produlean.png"
    foot = (f'<div style="display:flex;justify-content:space-between;align-items:center;font-size:24px;font-weight:600;color:{muted}">'
            f'<div>@produlean_oficial</div><div>{"Arraste para o lado &#8594;" if swipe else ""}</div></div>')
    html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{FF}body{{margin:0}}b{{font-weight:700}}</style></head><body>
<div style="position:relative;width:{W}px;height:{H}px;background:{bgc};overflow:hidden">{bg}
<div style="position:relative;width:{W}px;height:{H}px;box-sizing:border-box;padding:88px 88px 80px;color:{fg};font-family:Inter,sans-serif;display:flex;flex-direction:column;justify-content:space-between;gap:36px">
<div style="display:flex;justify-content:space-between;align-items:center">
<img src="{logo}" style="height:66px;width:auto;display:block">
<div style="font-size:26px;font-weight:600;color:{muted}">{n:02d}/{N:02d}</div></div>
{body}
{foot}
</div></div></body></html>'''
    slides.append(html)


def kicker(t, color=YEL, text=DARK):
    return f'<div style="align-self:flex-start;background:{color};color:{text};font-weight:700;font-size:22px;letter-spacing:2px;padding:10px 18px;border-radius:999px">{t}</div>'


def h2(t, size=64):
    return f'<h2 style="margin:0;{HG};font-weight:700;font-size:{size}px;line-height:1.05;letter-spacing:-1px">{t}</h2>'


# 01 capa
BG = (f'<div style="position:absolute;inset:0;background:url({IMG}/capa-gemba.jpg) center/cover"></div>'
      f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,40,41,.75) 0%,rgba(40,40,41,.35) 12%,rgba(40,40,41,.05) 24%,rgba(40,40,41,.35) 45%,rgba(40,40,41,.93) 62%,rgba(40,40,41,.99) 75%)"></div>')
page(1, "dark", f'''
<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;gap:28px">
{kicker("OEE NA PRÁTICA")}
<h1 style="margin:0;{HG};font-weight:700;font-size:84px;line-height:1.02;letter-spacing:-2px">Sua máquina fica ligada 8 horas.<br><span style="color:{YEL}">Quantas delas produzem peça boa?</span></h1>
<p style="margin:0;font-size:31px;line-height:1.4;color:#D8D8D8">O OEE mostra quanto da sua capacidade se perde sem que ninguém perceba.</p>
</div>''', bg=BG)

# 02 o que é
cards = "".join(
    f'<div style="background:#FFFFFF;border-radius:20px;padding:28px 32px;display:flex;flex-direction:column;gap:10px">'
    f'<div style="display:flex;justify-content:space-between;align-items:baseline"><div style="{HG};font-weight:700;font-size:38px">{t}</div>'
    f'<div style="font-size:24px;font-weight:600;color:#5E5E5E">{f}</div></div>'
    f'<div style="font-size:25px;line-height:1.4;color:#3F3F3F">{d}</div></div>'
    for t, f, d in [("Disponibilidade", "tempo rodando ÷ tempo planejado", "Perde com quebras, setup, falta de material ou de operador."),
                    ("Performance", "produção real ÷ produção ideal", "Perde com pequenas paradas e ritmo abaixo do ciclo ideal."),
                    ("Qualidade", "peças boas ÷ peças produzidas", "Perde com refugo e retrabalho.")])
page(2, "light", f'''
<div style="display:flex;flex-direction:column;gap:28px">
{kicker("O QUE É", DARK, YEL)}
{h2("OEE é a eficiência global do equipamento")}
<div style="align-self:flex-start;background:{DARK};color:#FFFFFF;border-radius:16px;padding:20px 28px;{HG};font-weight:700;font-size:34px">OEE = Disponibilidade <span style="color:{YEL}">×</span> Performance <span style="color:{YEL}">×</span> Qualidade</div>
<div style="display:flex;flex-direction:column;gap:16px">{cards}</div>
</div>''')

# 03 exemplo
rows = "".join(
    f'<div style="display:grid;grid-template-columns:1.1fr 1.6fr 0.8fr;align-items:center;padding:22px 0;border-bottom:2px solid #3A3A3A">'
    f'<div style="{HG};font-weight:700;font-size:32px">{a}</div><div style="font-size:25px;line-height:1.35;color:#C9C9C9">{b}</div>'
    f'<div style="text-align:right;{HG};font-weight:700;font-size:40px">{c}</div></div>'
    for a, b, c in [("Disponibilidade", "60 min de paradas: rodou 420 de 480 min", "87,5%"),
                    ("Performance", "ciclo ideal de 1 min, fez 360 peças em 420 min", "85,7%"),
                    ("Qualidade", "342 peças boas de 360", "95,0%")])
page(3, "dark", f'''
<div style="display:flex;flex-direction:column;gap:26px">
{kicker("EXEMPLO DE UM TURNO")}
{h2("Três números bons. Um resultado nem tanto.")}
<div style="font-size:24px;color:#A3A3A3">Exemplo ilustrativo: turno de 8 h (480 min), ciclo ideal de 1 min por peça.</div>
<div style="display:flex;flex-direction:column">{rows}</div>
<div style="background:{YEL};color:{DARK};border-radius:18px;padding:26px 30px;display:flex;justify-content:space-between;align-items:center">
<div style="font-size:28px;font-weight:600;line-height:1.35">OEE = 87,5% × 85,7% × 95,0%</div>
<div style="{HG};font-weight:700;font-size:72px;letter-spacing:-2px">71%</div></div>
</div>''')

# 04 para onde foi o tempo
seg = [("Paradas", 60, "#8A8A8A"), ("Ritmo e pequenas paradas", 60, "#B5B5B5"), ("Refugo", 18, "#D6D2C8"), ("Peça boa", 342, YEL)]
bar = "".join(f'<div style="width:{v/480*100:.2f}%;background:{c};height:100%"></div>' for _, v, c in seg)
leg = "".join(
    f'<div style="display:flex;align-items:center;gap:16px;padding:14px 0;border-bottom:2px solid #D6D2C8">'
    f'<div style="width:26px;height:26px;border-radius:6px;background:{c};{"border:2px solid "+DARK if c==YEL else ""}"></div>'
    f'<div style="flex:1;font-size:27px">{t}</div><div style="{HG};font-weight:700;font-size:32px">{v} min</div></div>'
    for t, v, c in seg)
page(4, "light", f'''
<div style="display:flex;flex-direction:column;gap:28px">
{kicker("PARA ONDE FOI O TEMPO", DARK, YEL)}
{h2("Das 8 horas, só 5h42 viraram peça boa")}
<div style="display:flex;height:90px;border-radius:14px;overflow:hidden;border:2px solid {DARK}">{bar}</div>
<div style="display:flex;flex-direction:column">{leg}</div>
<div style="font-size:30px;line-height:1.4"><b>2h18 por turno</b> se perdem sem aparecer no relatório de produção. É a mesma conta do OEE: 342 ÷ 480 = 71%.</div>
</div>''')

# 05 seis grandes perdas
grp = "".join(
    f'<div style="flex:1;border:2px solid #3A3A3A;border-radius:18px;padding:24px 26px;display:flex;flex-direction:column;gap:14px">'
    f'<div style="font-size:20px;font-weight:700;letter-spacing:2px;color:{YEL}">{g}</div>'
    + "".join(f'<div style="{HG};font-weight:700;font-size:30px;line-height:1.15">{i}</div>' for i in its)
    + '</div>'
    for g, its in [("DISPONIBILIDADE", ["Quebras", "Setup e ajustes"]),
                   ("PERFORMANCE", ["Pequenas paradas", "Velocidade reduzida"]),
                   ("QUALIDADE", ["Refugo e retrabalho", "Perdas na partida"])])
page(5, "dark", f'''
<div style="display:flex;flex-direction:column;gap:30px">
{kicker("AS 6 GRANDES PERDAS")}
{h2("Cada perda tem um nome. E cada nome tem uma ferramenta.")}
<div style="display:flex;gap:16px">{grp}</div>
<div style="font-size:27px;line-height:1.45;color:#E2E2E2">Quebras pedem <b style="color:#FFFFFF">TPM</b>. Setup longo pede <b style="color:#FFFFFF">SMED</b>. Pequenas paradas e refugo pedem <b style="color:#FFFFFF">trabalho padronizado</b> e análise de causa. O OEE mostra por onde começar.</div>
</div>''')

# 06 referência
page(6, "light", f'''
<div style="display:flex;flex-direction:column;gap:30px">
{kicker("QUANTO É UM BOM OEE?", DARK, YEL)}
{h2("85% é a referência clássica. Mas o seu número mais importante é o de ontem.")}
<p style="margin:0;font-size:30px;line-height:1.45;color:#3F3F3F">A referência de classe mundial do TPM, definida por Seiichi Nakajima, é de 85% de OEE.</p>
<p style="margin:0;font-size:30px;line-height:1.45;color:#3F3F3F">Comparar a sua fábrica com outra raramente ajuda, porque cada uma mede de um jeito. O que muda o jogo é <b style="color:{DARK}">medir sempre do mesmo jeito</b> e ver a curva subir.</p>
<div style="border-left:8px solid {DARK};padding:8px 0 8px 26px;{HG};font-weight:700;font-size:38px;line-height:1.2">Medir para melhorar, não para punir o operador.</div>
</div>''')

# 07 checklist salvável
items = ["Escolha <b>uma máquina</b>: de preferência o gargalo",
         "Anote o <b>tempo planejado</b> do turno (sem intervalos)",
         "Registre <b>cada parada</b>, com duração e motivo",
         "Conte as <b>peças produzidas</b> e as <b>peças boas</b>",
         "Use o <b>ciclo ideal</b> (da engenharia ou o melhor ciclo observado)",
         "Calcule no fim do turno e <b>discuta na reunião diária</b>"]
chk = "".join(
    f'<div style="display:flex;gap:20px;align-items:center;background:#FFFFFF;border-radius:16px;padding:20px 24px">'
    f'<div style="flex:0 0 52px;height:52px;border-radius:12px;background:{DARK};color:{YEL};{HG};font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center">{i}</div>'
    f'<div style="font-size:27px;line-height:1.35;color:{DARK}">{t}</div></div>'
    for i, t in enumerate(items, 1))
page(7, "yellow", f'''
<div style="display:flex;flex-direction:column;gap:22px">
{kicker("SALVE E USE NO PRÓXIMO TURNO", DARK, YEL)}
{h2("Como começar a medir amanhã", 62)}
<div style="display:flex;flex-direction:column;gap:12px">{chk}</div>
</div>''')

# 08 olhar Produlean
page(8, "dark", f'''
<div style="display:flex;flex-direction:column;gap:30px">
{kicker("O OLHAR DA PRODULEAN")}
{h2(f"O número não melhora sozinho. <span style='color:{YEL}'>A rotina em volta dele, sim.</span>", 60)}
<div style="display:flex;flex-direction:column;gap:16px">
''' + "".join(
    f'<div style="display:flex;gap:18px;align-items:flex-start"><div style="flex:0 0 12px;height:12px;margin-top:14px;background:{YEL};border-radius:3px"></div><div style="font-size:28px;line-height:1.4;color:#E2E2E2">{t}</div></div>'
    for t in ["Medir junto com a equipe do turno, não só no escritório",
              "Pareto das paradas para atacar a maior perda primeiro",
              "TPM, SMED e trabalho padronizado para eliminar a causa",
              "Gerenciamento diário para o OEE virar conversa de todo dia"]) + '''
</div></div>''')

# 09 CTA
page(9, "yellow", f'''
<div style="display:flex;flex-direction:column;gap:36px">
<h2 style="margin:0;{HG};font-weight:700;font-size:88px;line-height:1.02;letter-spacing:-2px">Qual é o OEE da sua máquina gargalo hoje?</h2>
<p style="margin:0;font-size:34px;line-height:1.4;color:{DARK}">Se a resposta foi "não sei", comece pelo checklist do slide 7. Em uma semana você vai saber.</p>
<div style="align-self:flex-start;background:{DARK};color:#FFFFFF;border-radius:999px;padding:26px 44px;font-size:34px;font-weight:700;display:flex;gap:18px;align-items:center">Salve este post <span style="color:{YEL}">&#8594;</span></div>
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
        pg.screenshot(path=f"{OUT}/produlean-oee-{i:02d}.png", clip={"x": 0, "y": 0, "width": W, "height": H})
        print(i, "altura", ov, "OVERFLOW" if ov > H else "")
    b.close()
