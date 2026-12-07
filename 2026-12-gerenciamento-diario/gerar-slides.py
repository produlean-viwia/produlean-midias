"""Carrossel Ensina Lean: Gerenciamento diário (identidade da série Ensina Lean)."""
import os
from playwright.sync_api import sync_playwright

BASE = "/home/claude/gd"
IMG = f"file://{BASE}/img"
OUT = f"{BASE}/png"
os.makedirs(OUT, exist_ok=True)
W, H, N = 1080, 1350, 10
DARK, CREAM, YEL = "#282829", "#F3F1EC", "#FFF212"
HG = "font-family:'Space Grotesk',sans-serif"
F = "/home/claude/render/node_modules/@fontsource"
FF = ""
for w in (500, 700):
    FF += f"@font-face{{font-family:'Space Grotesk';font-weight:{w};src:url(file://{F}/space-grotesk/files/space-grotesk-latin-{w}-normal.woff2)}}"
for w in (400, 500, 600, 700):
    FF += f"@font-face{{font-family:Inter;font-weight:{w};src:url(file://{F}/inter/files/inter-latin-{w}-normal.woff2)}}"

SERIE = "ENSINA LEAN"
TEMA = "Gerenciamento diário"
slides = []

# ---------- identidade da série Ensina Lean ----------
# 1. selo "ENSINA LEAN" com ícone de 3 barras crescentes (melhoria contínua) no topo de todos os slides
# 2. fundo de papel quadriculado (folha A3 / chão de fábrica)
# 3. barra de progresso tipo "aula" no rodapé, com o número do slide


def selo(theme, big=False):
    bg, fg = (YEL, DARK) if theme == "dark" else (DARK, YEL)
    s = 1.45 if big else 1
    bars = "".join(f'<div style="width:{7*s:.0f}px;height:{h*s:.0f}px;background:{fg};border-radius:2px"></div>' for h in (10, 17, 24))
    return (f'<div style="align-self:flex-start;display:flex;align-items:center;gap:{12*s:.0f}px;background:{bg};color:{fg};border-radius:{10*s:.0f}px;padding:{10*s:.0f}px {18*s:.0f}px">'
            f'<div style="display:flex;align-items:flex-end;gap:{4*s:.0f}px">{bars}</div>'
            f'<div style="{HG};font-weight:700;font-size:{22*s:.0f}px;letter-spacing:{3*s:.0f}px">{SERIE}</div></div>')


def grade(theme):
    c = {"dark": "rgba(255,255,255,.045)", "light": "rgba(40,40,41,.06)", "yellow": "rgba(40,40,41,.07)"}[theme]
    return (f'<div style="position:absolute;inset:0;background-image:linear-gradient({c} 2px,transparent 2px),'
            f'linear-gradient(90deg,{c} 2px,transparent 2px);background-size:54px 54px"></div>')


def page(n, theme, body, swipe=True, bg=None):
    bgc, fg, muted = {"dark": (DARK, "#FFFFFF", "#A3A3A3"), "light": (CREAM, DARK, "#5E5E5E"), "yellow": (YEL, DARK, "#3A3A3A")}[theme]
    logo = f"{IMG}/logo-produlean-branco.png" if theme == "dark" else f"{IMG}/logo-produlean.png"
    on, off = {"dark": (YEL, "#4A4A4B"), "light": (DARK, "#D6D2C8"), "yellow": (DARK, "rgba(40,40,41,.18)")}[theme]
    prog = "".join(f'<div style="flex:1;height:8px;border-radius:4px;background:{on if i <= n else off}"></div>' for i in range(1, N + 1))
    foot = (f'<div style="display:flex;flex-direction:column;gap:18px">'
            f'<div style="display:flex;gap:8px;align-items:center">{prog}<div style="margin-left:12px;font-size:22px;font-weight:700;color:{muted}">{n:02d}/{N:02d}</div></div>'
            f'<div style="display:flex;justify-content:space-between;align-items:center;font-size:24px;font-weight:600;color:{muted}">'
            f'<div>@produlean_oficial</div><div>{"Arraste para o lado &#8594;" if swipe else ""}</div></div></div>')
    html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{FF}body{{margin:0}}b{{font-weight:700}}</style></head><body>
<div style="position:relative;width:{W}px;height:{H}px;background:{bgc};overflow:hidden">{grade(theme) if bg is None else bg}
<div style="position:relative;width:{W}px;height:{H}px;box-sizing:border-box;padding:80px 88px 72px;color:{fg};font-family:Inter,sans-serif;display:flex;flex-direction:column;justify-content:space-between;gap:30px">
<div style="display:flex;justify-content:space-between;align-items:center">
<img src="{logo}" style="height:62px;width:auto;display:block">{selo(theme) if n > 1 else ""}</div>
{body}
{foot}
</div></div></body></html>'''
    slides.append(html)


def kicker(t, color=YEL, text=DARK):
    return f'<div style="align-self:flex-start;background:{color};color:{text};font-weight:700;font-size:22px;letter-spacing:2px;padding:10px 18px;border-radius:999px">{t}</div>'


def h2(t, size=62):
    return f'<h2 style="margin:0;{HG};font-weight:700;font-size:{size}px;line-height:1.05;letter-spacing:-1px">{t}</h2>'


def bullets(items, color="#E2E2E2", dot=YEL, size=29):
    return "".join(
        f'<div style="display:flex;gap:18px;align-items:flex-start"><div style="flex:0 0 12px;height:12px;margin-top:15px;background:{dot};border-radius:3px"></div>'
        f'<div style="font-size:{size}px;line-height:1.4;color:{color}">{t}</div></div>' for t in items)


def foto(src, h, pos="center", leg="", size="cover", r=20):
    lg = (f'<div style="position:absolute;left:14px;bottom:14px;background:rgba(40,40,41,.85);color:#FFFFFF;font-size:20px;font-weight:600;padding:7px 13px;border-radius:8px">{leg}</div>' if leg else "")
    return (f'<div style="position:relative;flex:none;height:{h}px;border-radius:{r}px;overflow:hidden;background:#000 url({IMG}/{src}) {pos}/{size} no-repeat">{lg}</div>')


# 01 capa
BG = (f'<div style="position:absolute;inset:0;background:url({IMG}/reuniao-celula.jpg) 30% 78%/2400px auto"></div>'
      f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,40,41,.88) 0%,rgba(40,40,41,.35) 14%,rgba(40,40,41,0) 26%,rgba(40,40,41,.25) 44%,rgba(40,40,41,.93) 58%,rgba(40,40,41,.99) 72%)"></div>')
page(1, "dark", f'''
<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;gap:26px">
{selo("dark", big=True)}
<h1 style="margin:0;{HG};font-weight:700;font-size:86px;line-height:1.02;letter-spacing:-2px">Gerenciamento diário: <span style="color:{YEL}">a reunião de 15 minutos que muda o turno</span></h1>
<p style="margin:0;font-size:30px;line-height:1.4;color:#D8D8D8">Como funciona, como montar o quadro e o roteiro minuto a minuto. Com exemplos reais de chão de fábrica.</p>
</div>''', bg=BG)

# 02 o problema
page(2, "dark", f'''
<div style="display:flex;flex-direction:column;gap:34px">
{kicker("O PROBLEMA")}
{h2(f"O turno começa e cada um descobre o problema <span style='color:{YEL}'>sozinho.</span>", 70)}
<div style="display:flex;flex-direction:column;gap:20px">{bullets([
    "O problema de ontem volta hoje",
    "O supervisor passa o dia apagando incêndio",
    "Ninguém sabe se o dia está ganho ou perdido",
    "O indicador só aparece no fim do mês, quando não dá mais para reagir"], size=31)}</div>
<div style="border-left:8px solid {YEL};padding:6px 0 6px 26px;{HG};font-weight:700;font-size:36px;line-height:1.25">Não falta esforço. Falta um momento fixo para olhar o resultado juntos.</div>
</div>''')

# 03 o que é
page(3, "light", f'''
<div style="display:flex;flex-direction:column;gap:24px">
{kicker("O QUE É", DARK, YEL)}
{h2("Uma rotina curta, em pé e no lugar onde o trabalho acontece", 56)}
{foto("c-sala.jpg", 430, "50% 40%")}
<p style="margin:0;font-size:29px;line-height:1.45;color:#3F3F3F">O time olha <b style="color:{DARK}">o resultado de ontem</b>, combina <b style="color:{DARK}">o plano de hoje</b> e levanta <b style="color:{DARK}">o que precisa de ajuda</b>.</p>
<div style="align-self:flex-start;background:{DARK};color:#FFFFFF;border-radius:16px;padding:18px 26px;{HG};font-weight:700;font-size:32px">Não é reunião de cobrança. <span style="color:{YEL}">É reunião de apoio.</span></div>
</div>''')

# 04 o quadro SQDCP
letras = "".join(
    f'<div style="flex:1;background:#FFFFFF;border-radius:16px;padding:16px 8px;text-align:center">'
    f'<div style="{HG};font-weight:700;font-size:50px;line-height:1">{l}</div>'
    f'<div style="font-size:19px;font-weight:600;color:#5E5E5E;margin-top:8px">{t}</div></div>'
    for l, t in [("S", "Segurança"), ("Q", "Qualidade"), ("D", "Entrega"), ("C", "Custo"), ("P", "Pessoas")])
page(4, "light", f'''
<div style="display:flex;flex-direction:column;gap:22px">
{kicker("O QUADRO", DARK, YEL)}
{h2("Uma letra para cada coisa que importa no turno", 56)}
<div style="display:flex;gap:12px">{letras}</div>
{foto("c-dm.jpg", 430, "50% 0%", "Cada letra é um calendário: o dia fica verde ou vermelho")}
<div style="font-size:26px;line-height:1.4;color:#3F3F3F">Vermelho pede causa e ação. Embaixo de cada letra vêm o gráfico do mês, o Pareto das causas e o plano de ação.</div>
</div>''')

# 05 não existe quadro padrão
tri = "".join(
    f'<div style="display:flex;gap:22px;align-items:center">'
    f'<div style="flex:0 0 400px">{foto(s, 196, p, r=16)}</div>'
    f'<div style="display:flex;flex-direction:column;gap:6px"><div style="font-size:20px;font-weight:700;letter-spacing:2px;color:{YEL}">{k}</div>'
    f'<div style="{HG};font-weight:700;font-size:32px;line-height:1.1">{t}</div><div style="font-size:23px;line-height:1.35;color:#C9C9C9">{d}</div></div></div>'
    for s, p, k, t, d in [
        ("c-obeya.jpg", "30% 15%", "PARA COMEÇAR", "Papel e post-it", "Monta em uma tarde e já mostra se a rotina pega."),
        ("c-setores.jpg", "20% 30%", "PARA CRESCER", "Um quadro por setor", "Mesmos indicadores para todas as áreas, preenchidos à mão."),
        ("c-moldemaq.jpg", "30% 0%", "PARA SUSTENTAR", "Quadro fixo com PDCA", "Plano, resultado e ações no mesmo lugar."),
    ])
page(5, "dark", f'''
<div style="display:flex;flex-direction:column;gap:20px">
{kicker("EXEMPLOS REAIS")}
{h2(f"Não existe quadro padrão. <span style='color:{YEL}'>Existe rotina.</span>", 54)}
<div style="display:flex;flex-direction:column;gap:16px">{tri}</div>
<div style="font-size:26px;line-height:1.4;color:#E2E2E2">As letras também mudam: muitas fábricas trocam o C por <b style="color:#FFFFFF">I de Inventário</b> ou <b style="color:#FFFFFF">E de Estoque</b>.</div>
</div>''')

# 06 cascata
niv = "".join(
    f'<div style="display:flex;gap:18px;align-items:stretch">'
    f'<div style="flex:0 0 120px;background:{YEL};color:{DARK};border-radius:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:10px 0">'
    f'<div style="font-size:17px;font-weight:700;letter-spacing:2px">NÍVEL</div><div style="{HG};font-weight:700;font-size:48px;line-height:1">{n}</div></div>'
    f'<div style="flex:1;border:2px solid #3A3A3A;border-radius:14px;padding:16px 22px;display:flex;flex-direction:column;gap:4px">'
    f'<div style="{HG};font-weight:700;font-size:30px">{q}</div><div style="font-size:23px;line-height:1.35;color:#C9C9C9">{d}</div></div></div>'
    for n, q, d in [("1", "Líder e operação", "No início do turno, no quadro da célula ou da linha."),
                    ("2", "Supervisores e gerência", "Com o que veio dos quadros do nível 1."),
                    ("3", "Gerência e direção", "Com o que os níveis abaixo não conseguiram resolver.")])
page(6, "dark", f'''
<div style="display:flex;flex-direction:column;gap:22px">
{kicker("EM CASCATA")}
{h2("O problema sobe no mesmo dia, não no fim do mês", 58)}
<div style="display:flex;flex-direction:column;gap:12px">{niv}</div>
{foto("c-n2.jpg", 330, "50% 45%", "Reunião de nível 2 diante do quadro da área")}
</div>''')

# 07 roteiro salvável
rot = [("0–3", "Segurança", "Teve incidente ou quase acidente?"),
       ("3–7", "Ontem", "Q, D e C: o que ficou vermelho e por quê?"),
       ("7–10", "Hoje", "Meta, pessoas, máquinas e materiais"),
       ("10–13", "Problemas", "Quem faz, o quê e até quando"),
       ("13–15", "Fechamento", "O que sobe de nível e o recado do dia")]
rr = "".join(
    f'<div style="display:flex;gap:20px;align-items:center;background:#FFFFFF;border-radius:16px;padding:16px 22px">'
    f'<div style="flex:0 0 184px;height:76px;border-radius:12px;background:{DARK};color:{YEL};{HG};font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center">{m} min</div>'
    f'<div style="display:flex;flex-direction:column;gap:4px"><div style="{HG};font-weight:700;font-size:32px;color:{DARK}">{t}</div>'
    f'<div style="font-size:25px;line-height:1.3;color:#3F3F3F">{d}</div></div></div>'
    for m, t, d in rot)
page(7, "yellow", f'''
<div style="display:flex;flex-direction:column;gap:20px">
{kicker("SALVE E USE NO PRÓXIMO TURNO", DARK, YEL)}
{h2("O roteiro dos 15 minutos", 66)}
<div style="display:flex;flex-direction:column;gap:12px">{rr}</div>
<div style="font-size:25px;font-weight:600;color:{DARK}">Mesmo horário, mesmo lugar, todo dia. Começa na hora, termina na hora.</div>
</div>''')

# 08 erros
err = [("Virar reunião de 1 hora, sentada", "Se passou de 15 minutos, alguém está resolvendo problema na reunião."),
       ("Resolver o problema ali mesmo", "A reunião aponta. A solução se trata depois, com dono e prazo."),
       ("Quadro desatualizado", "Se o dado é da semana passada, a reunião vira conversa."),
       ("Só o líder fala", "Quem está na operação é quem mais sabe o que travou o turno."),
       ("Ação sem dono e sem data", "\"Vamos ver isso\" não é ação. Nome e prazo, à vista de todos.")]
ee = "".join(
    f'<div style="display:flex;gap:18px;align-items:flex-start;padding:12px 0;border-bottom:2px solid #D6D2C8">'
    f'<div style="flex:0 0 44px;height:44px;border-radius:10px;background:{DARK};color:{YEL};{HG};font-weight:700;font-size:24px;display:flex;align-items:center;justify-content:center">{i}</div>'
    f'<div style="display:flex;flex-direction:column;gap:2px"><div style="{HG};font-weight:700;font-size:29px">{t}</div>'
    f'<div style="font-size:22px;line-height:1.35;color:#4A4A4A">{d}</div></div></div>'
    for i, (t, d) in enumerate(err, 1))
page(8, "light", f'''
<div style="display:flex;flex-direction:column;gap:16px">
{kicker("5 ERROS QUE MATAM A REUNIÃO", DARK, YEL)}
{h2("Por que a reunião diária morre em poucas semanas", 52)}
<div style="display:flex;flex-direction:column">{ee}</div>
{foto("c-acoes.jpg", 250, "30% 30%", "Quadro de ações: o quê, quem e até quando")}
</div>''')

# 09 olhar Produlean
page(9, "dark", f'''
<div style="display:flex;flex-direction:column;gap:24px">
{kicker("O OLHAR DA PRODULEAN")}
{h2(f"Kaizen, 5S e OEE só se sustentam <span style='color:{YEL}'>quando alguém olha para eles todo dia.</span>", 54)}
{foto("c-acomp.jpg", 360, "50% 35%", "Acompanhamento no gemba, diante do quadro")}
<div style="font-size:27px;line-height:1.4;color:#E2E2E2">Nos projetos, a gente implanta junto com o time:</div>
<div style="display:flex;flex-direction:column;gap:12px">{bullets([
    "Os quadros e os indicadores de cada área",
    "A cascata de reuniões, do chão de fábrica à direção",
    "O treinamento dos líderes e o acompanhamento até a rotina andar sozinha"], size=27)}</div>
</div>''')

# 10 CTA
page(10, "yellow", f'''
<div style="display:flex;flex-direction:column;gap:36px">
<h2 style="margin:0;{HG};font-weight:700;font-size:84px;line-height:1.02;letter-spacing:-2px">Na sua fábrica, essa reunião acontece todo dia?</h2>
<p style="margin:0;font-size:34px;line-height:1.4;color:{DARK}">Se a resposta foi "só quando dá problema", comece pelo roteiro do slide 7. Quer implantar com a gente? Chame no direct.</p>
<div style="align-self:flex-start;background:{DARK};color:#FFFFFF;border-radius:999px;padding:26px 44px;font-size:34px;font-weight:700;display:flex;gap:18px;align-items:center">Salve este post <span style="color:{YEL}">&#8594;</span></div>
</div>''', swipe=False)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": W, "height": H})
    for f in os.listdir(OUT):
        if f.endswith(".png"):
            os.remove(os.path.join(OUT, f))
    for i, html in enumerate(slides, 1):
        path = f"{BASE}/tmp{i}.html"
        open(path, "w").write(html)
        pg.goto("file://" + path)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(500)
        ov = pg.evaluate("(()=>{const r=document.body.firstElementChild.lastElementChild;return r.scrollHeight})()")
        pg.screenshot(path=f"{OUT}/produlean-gerenciamento-diario-{i:02d}.png", clip={"x": 0, "y": 0, "width": W, "height": H})
        print(i, "altura", ov, "OVERFLOW" if ov > H else "")
    b.close()
