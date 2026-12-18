exec(open("/home/claude/retro/base_head.py").read())

# Retrospectiva 2026 · Produlean (Maicon, Gislaine e Vitor)
# Fontes: Trello "Projetos Maicon" e "Projetos Vitor" (2026) + lista de faturamento da Gislaine.
# Sem nome de cliente. Resultados citados de forma anônima.


def stat(n, label, dark=True, size=110):
    bd = "#3A3A3A" if dark else "rgba(40,40,41,.18)"
    c = YEL if dark else DARK
    sub = "#C9C9C9" if dark else "#3F3F3F"
    return (f'<div style="flex:1;border:2px solid {bd};border-radius:20px;padding:26px 28px;display:flex;flex-direction:column;gap:6px">'
            f'<div style="{HG};font-weight:700;font-size:{size}px;line-height:1;letter-spacing:-3px;color:{c}">{n}</div>'
            f'<div style="font-size:26px;line-height:1.35;color:{sub}">{label}</div></div>')


# 01 capa com foto
CAPA = (f'<div style="position:absolute;inset:0;background:#000 url({IMG}/palestra.jpg) 50% 30%/cover no-repeat"></div>'
        f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,40,41,.55) 0%,rgba(40,40,41,.15) 30%,rgba(40,40,41,.80) 62%,{DARK} 88%)"></div>'
        f'<div style="position:absolute;left:0;top:0;bottom:0;width:18px;background:{YEL}"></div>')
page(1, "dark", f'''
<div style="display:flex;flex-direction:column;gap:26px;margin-top:auto">
{selo("dark", big=True)}
<h1 style="margin:0;{HG};font-weight:700;font-size:96px;line-height:1;letter-spacing:-3px">2026 no <span style="color:{YEL}">chão de fábrica</span></h1>
<div style="font-size:32px;line-height:1.4;color:#E2E2E2">O ano da Produlean em números, do Brasil a Portugal.</div>
</div>''', bg=CAPA)

# 02 os grandes números
page(2, "dark", f'''
<div style="display:flex;flex-direction:column;gap:22px">
{kicker("O ANO EM NÚMEROS")}
<div style="display:flex;gap:16px">{stat("19", "empresas atendidas em consultoria")}{stat("2", "países: Brasil e Portugal")}</div>
<div style="display:flex;gap:16px">{stat("+1.800", "horas de consultoria nas empresas", size=96)}</div>
<div style="display:flex;gap:16px">{stat("18", "consultorias individuais para empresários")}{stat("3", "consultores: Maicon, Gislaine e Vitor", size=110)}</div>
</div>''')

# 03 no gemba
itens = [("+25", "kaizens conduzidos ou acompanhados"), ("10", "mapas de fluxo de valor"),
         ("9+", "empresas com gerenciamento diário implantado ou reformulado"),
         ("10+", "empresas com 5S implantado ou auditado"), ("5", "programas de ideias e kaizen rodando")]
linhas = "".join(
    f'<div style="display:flex;gap:22px;align-items:center;background:#FFFFFF;border-radius:16px;padding:16px 24px">'
    f'<div style="flex:0 0 130px;{HG};font-weight:700;font-size:54px;letter-spacing:-1px">{n}</div>'
    f'<div style="font-size:26px;line-height:1.35;color:#3F3F3F">{t}</div></div>' for n, t in itens)
page(3, "light", f'''
<div style="display:flex;flex-direction:column;gap:20px">
{kicker("O QUE ACONTECEU NO GEMBA", DARK, YEL)}
{h2("Melhoria se faz onde o trabalho acontece", 56)}
<div style="display:flex;flex-direction:column;gap:11px">{linhas}</div>
</div>''')

# 04 foto gemba + setores
setores = ["Madeira e móveis", "Alimentos", "Sensores", "Máquinas agrícolas", "Eletrônica", "Plásticos", "Forjaria",
           "Embalagens", "Têxtil", "Rebites", "Fechaduras", "Painéis elétricos", "Cerâmica", "Serviços"]
chips = "".join(f'<div style="border:2px solid #4A4A4B;border-radius:999px;padding:9px 20px;font-size:24px;font-weight:600;color:#FFFFFF">{s}</div>' for s in setores)
page(4, "dark", f'''
<div style="display:flex;flex-direction:column;gap:22px">
{kicker("14 SETORES")}
{h2(f"Desperdício não escolhe segmento. <span style='color:{YEL}'>O Lean também não.</span>", 54)}
{foto("gemba.jpg", 360, "50% 62%", "Gemba walk numa indústria de alimentos, em Portugal")}
<div style="display:flex;flex-wrap:wrap;gap:10px">{chips}</div>
</div>''')

# 05 resultados (anônimos)
res = [("1h20 → 54 min", "no tempo de montagem de um conjunto, depois de um kaizen"),
       ("20–30% → 8%", "de desperdício numa linha de produção de alimentos"),
       ("1 linha nova", "de montagem entregue e rodando com gerenciamento diário"),
       ("10 procedimentos", "estruturados para a certificação de produto de um cliente")]
cards = "".join(
    f'<div style="background:#FFFFFF;border-radius:18px;padding:22px 26px;display:flex;flex-direction:column;gap:4px">'
    f'<div style="{HG};font-weight:700;font-size:52px;letter-spacing:-1px;line-height:1.05">{n}</div>'
    f'<div style="font-size:25px;line-height:1.35;color:#3F3F3F">{t}</div></div>' for n, t in res)
page(5, "yellow", f'''
<div style="display:flex;flex-direction:column;gap:18px">
{kicker("ALGUNS RESULTADOS DO ANO", DARK, YEL)}
<div style="display:flex;flex-direction:column;gap:12px">{cards}</div>
<div style="font-size:20px;color:#3A3A3A">Resultados de clientes, apresentados sem identificação.</div>
</div>''')

# 06 além dos clientes
proj = [("Trilha Analista de Melhoria Contínua", "Formação com a SATC, lançada em agosto, com turmas em 2027"),
        ("Plataforma de OEE da Produlean", "Software próprio de OEE e paradas, testado em clientes"),
        ("Palestras e formações abertas", "Kaizen, produtividade e 5S levados a times inteiros")]
pc = "".join(
    f'<div style="display:flex;gap:20px;align-items:flex-start"><div style="flex:0 0 14px;height:14px;margin-top:14px;background:{YEL};border-radius:3px"></div>'
    f'<div style="display:flex;flex-direction:column;gap:4px"><div style="{HG};font-weight:700;font-size:36px">{t}</div>'
    f'<div style="font-size:26px;line-height:1.4;color:#C9C9C9">{d}</div></div></div>' for t, d in proj)
page(6, "dark", f'''
<div style="display:flex;flex-direction:column;gap:30px">
{kicker("ALÉM DOS PROJETOS")}
{h2("2026 também foi ano de construir o que vem a seguir", 58)}
<div style="display:flex;flex-direction:column;gap:26px">{pc}</div>
</div>''')

# 07 pessoas
page(7, "light", f'''
<div style="display:flex;flex-direction:column;gap:24px">
{kicker("O MAIS IMPORTANTE", DARK, YEL)}
{h2("Nenhum desses números é nosso. É das pessoas que fizeram acontecer.", 54)}
{foto("equipe-portugal.jpg", 430, "50% 55%", "Formação de líderes, Portugal, outubro de 2026")}
<div style="font-size:28px;line-height:1.45;color:#3F3F3F">Obrigado a cada líder, operador e diretor que abriu a porta da fábrica para a melhoria contínua.</div>
</div>''')

# 08 2027
page(8, "dark", f'''
<div style="display:flex;flex-direction:column;gap:28px">
{kicker("E 2027?")}
{h2(f"Os primeiros clientes <span style='color:{YEL}'>já renovaram.</span>", 72)}
<div style="font-size:30px;line-height:1.5;color:#E2E2E2">Começamos o ano com contratos renovados, novas turmas de formação e a plataforma de OEE ganhando forma. A agenda de 2027 já está aberta.</div>
</div>''')

# 09 CTA
page(9, "yellow", f'''
<div style="display:flex;flex-direction:column;gap:30px">
<h2 style="margin:0;{HG};font-weight:700;font-size:80px;line-height:1.02;letter-spacing:-2px">A sua fábrica vai estar na retrospectiva de 2027?</h2>
<p style="margin:0;font-size:32px;line-height:1.4;color:{DARK}">Conte para a gente onde está o desafio. Chame no direct.</p>
<div style="align-self:flex-start;background:{DARK};color:#FFFFFF;border-radius:999px;padding:22px 40px;font-size:31px;font-weight:700">Chame no direct <span style="color:{YEL}">&#8594;</span></div>
<div style="font-size:26px;font-weight:600">Maicon Oliveira · Gislaine Teixeira · Vitor Hugo</div>
</div>''', swipe=False)

exec(open("/home/claude/retro/base_tail.py").read())
