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
<h1 style="margin:0;{HG};font-weight:700;font-size:96px;line-height:1;letter-spacing:-3px">2026 no <span style="color:{YEL}">gemba</span></h1>
<div style="font-size:32px;line-height:1.4;color:#E2E2E2">Presentes nos nossos clientes, do Brasil a Portugal.</div>
</div>''', bg=CAPA)

# 02 os grandes números
page(2, "dark", f'''
<div style="display:flex;flex-direction:column;gap:22px">
{kicker("O ANO EM NÚMEROS")}
<div style="display:flex;gap:16px">{stat("18", "empresas atendidas")}{stat("2", "países: Brasil e Portugal")}</div>
<div style="display:flex;gap:16px">{stat("+1.800", "horas de presença no gemba", size=96)}</div>
<div style="display:flex;gap:16px">{stat("18", "atendimentos individuais a empresários")}{stat("6", "especialistas no time Produlean", size=110)}</div>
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

# 05 destaques: cases já publicados (Plascin e Moldemaq) + treinamentos (Trello)
res = [("+198,9%", "de produtividade por operador no kaizen do acabamento", "Indústria de plásticos"),
       ("+52%", "de capacidade na montagem: de 520 para 792 máquinas por ano", "Fabricante de máquinas"),
       ("−67%", "de mão de obra no início do processo de capas e lâminas, depois de um kaizen", "Indústria de base florestal"),
       ("+50", "treinamentos e turmas: GD, 5S, kanban, kaizen, A3, Lean Thinking", "Em 2026")]
cards = "".join(
    f'<div style="background:#FFFFFF;border-radius:18px;padding:20px 26px;display:flex;flex-direction:column;gap:4px">'
    f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:16px"><div style="{HG};font-weight:700;font-size:56px;letter-spacing:-1px;line-height:1.05">{n}</div>'
    f'<div style="font-size:19px;font-weight:700;letter-spacing:1px;color:#5E5E5E;white-space:nowrap">{tag.upper()}</div></div>'
    f'<div style="font-size:25px;line-height:1.35;color:#3F3F3F">{t}</div></div>' for n, t, tag in res)
page(5, "yellow", f'''
<div style="display:flex;flex-direction:column;gap:18px">
{kicker("DESTAQUES DO ANO", DARK, YEL)}
<div style="display:flex;flex-direction:column;gap:12px">{cards}</div>
<div style="font-size:20px;color:#3A3A3A">Resultados de clientes, apresentados sem identificação.</div>
</div>''')

# 06 o time
time = [("Maicon Oliveira", "t-maicon.jpg", "Sócio · Lean Manufacturing", "Kaizens em mais de 60 empresas, no Brasil e em Portugal", ""),
        ("Gislaine Teixeira", "t-gislaine.jpg", "Sócia · Custos e gestão financeira", "MBA pela FGV e mais de 50 empresas assessoradas", ""),
        ("Vitor Hugo", "t-vitor.jpg", "Analista · Lean, SGQ e Six Sigma", "Master Black Belt Lean Seis Sigma; pós em Produção, Qualidade e Segurança do Trabalho", ""),
        ("Milton Sakahara", "t-milton.jpg", "Gestão de estoques e PCP Lean", "33 anos de experiência, Toyota do Brasil; instrutor certificado pela Toyota do Japão", ""),
        ("Rogério Glaser", "t-rogerio.jpg", "TPM", "Instrutor internacional formado no Japão; mestre pela FGV-SP; autor de A Fantástica Revolução dos 100 Dias", ""),
        ("Sidney Satake", "t-sidney.jpg", "Consultor sênior · Lean", "Toyota do Brasil e Hyundai-CAOA; Sistema Toyota de Produção desde 2001", "NOVO MEMBRO")]
def avatar(n, f):
    if f:
        return f'<div style="flex:0 0 104px;height:104px;border-radius:50%;background:#555 url({IMG}/{f}) 50% 30%/cover;border:3px solid {YEL}"></div>'
    ini = "".join(w[0] for w in n.split()[:2])
    return f'<div style="flex:0 0 104px;height:104px;border-radius:50%;background:{YEL};color:{DARK};{HG};font-weight:700;font-size:40px;display:flex;align-items:center;justify-content:center">{ini}</div>'
def card(n, f, r, d, tag):
    t = f'<div style="align-self:flex-start;background:{YEL};color:{DARK};border-radius:6px;padding:2px 10px;font-size:16px;font-weight:800;letter-spacing:1.5px">{tag}</div>' if tag else ""
    dd = f'<div style="font-size:18px;line-height:1.35;color:#BDBDBD">{d}</div>' if d else ""
    return (f'<div style="width:calc(50% - 7px);box-sizing:border-box;border:2px solid #3A3A3A;border-radius:18px;padding:16px 16px;display:flex;gap:14px;align-items:center">'
            f'{avatar(n, f)}<div style="display:flex;flex-direction:column;gap:5px">{t}'
            f'<div style="{HG};font-weight:700;font-size:27px;line-height:1.1">{n}</div>'
            f'<div style="font-size:19px;font-weight:700;line-height:1.3;color:{YEL}">{r}</div>{dd}</div></div>')
tc = "".join(card(*x) for x in time)
page(6, "dark", f'''
<div style="display:flex;flex-direction:column;gap:20px">
{kicker("UM TIME QUE CRESCEU")}
{h2(f"Seis especialistas <span style='color:{YEL}'>presentes no gemba</span>", 54)}
<div style="display:flex;flex-wrap:wrap;gap:14px">{tc}</div>
</div>''')

# 07 pessoas (colagem de equipes)
def cell(f, pos="50% 50%"):
    return f'<div style="border-radius:14px;background:#ccc url({IMG}/{f}) {pos}/cover"></div>'
grid = (f'<div style="display:grid;grid-template-columns:1fr 1fr 1fr;grid-template-rows:330px 330px;gap:10px">'
        f'<div style="grid-column:1 / span 2;border-radius:14px;background:#ccc url({IMG}/e-roda.jpg) 50% 40%/cover"></div>'
        + cell("e-selfie.jpg", "35% 40%") + cell("e-kaizen2.jpg", "60% 50%") + cell("equipe-portugal.jpg", "45% 60%") + cell("e-vsm.jpg", "25% 60%")
        + '</div>')
page(7, "light", f'''
<div style="display:flex;flex-direction:column;gap:20px">
{kicker("O MAIS IMPORTANTE", DARK, YEL)}
{h2("Nenhum desses números é nosso. É das pessoas que fizeram acontecer.", 48)}
{grid}
<div style="font-size:24px;line-height:1.4;color:#3F3F3F">Obrigado a cada líder, operador e diretor que abriu a porta da fábrica para a melhoria contínua.</div>
</div>''')

# 08 2027
fr = [("Plataforma de OEE Produlean", "Software próprio para enxergar paradas e perdas em tempo real"),
      ("Mais parcerias", "Um time maior para atender com excelência em mais frentes"),
      ("Trilha Analista de Melhoria Contínua", "Primeiras turmas com a SATC")]
fc = "".join(
    f'<div style="display:flex;gap:20px;align-items:flex-start"><div style="flex:0 0 14px;height:14px;margin-top:14px;background:{YEL};border-radius:3px"></div>'
    f'<div style="display:flex;flex-direction:column;gap:2px"><div style="{HG};font-weight:700;font-size:33px">{t}</div>'
    f'<div style="font-size:24px;line-height:1.4;color:#C9C9C9">{d}</div></div></div>' for t, d in fr)
chips = "".join(f'<div style="background:{YEL};color:{DARK};border-radius:999px;padding:9px 20px;font-size:23px;font-weight:700">{c}</div>' for c in ["Redução de estoques", "Redução de custos", "Aumento de produtividade", "Implantação de melhorias"])
page(8, "dark", f'''
<div style="display:flex;flex-direction:column;gap:24px">
{kicker("E 2027?")}
{h2(f"Um 2027 <span style='color:{YEL}'>ainda mais forte</span> pela frente", 66)}
<div style="display:flex;flex-direction:column;gap:20px">{fc}</div>
<div style="display:flex;flex-wrap:wrap;gap:10px">{chips}</div>
<div style="font-size:25px;line-height:1.45;color:#E2E2E2">Ajudando a indústria a produzir mais com menos, inclusive na nova jornada de trabalho.</div>
</div>''')

# 09 CTA
page(9, "yellow", f'''
<div style="display:flex;flex-direction:column;gap:30px">
<h2 style="margin:0;{HG};font-weight:700;font-size:80px;line-height:1.02;letter-spacing:-2px">A sua fábrica vai estar na retrospectiva de 2027?</h2>
<p style="margin:0;font-size:32px;line-height:1.4;color:{DARK}">Conte para a gente onde está o desafio. Chame no direct.</p>
<div style="align-self:flex-start;background:{DARK};color:#FFFFFF;border-radius:999px;padding:22px 40px;font-size:31px;font-weight:700">Chame no direct <span style="color:{YEL}">&#8594;</span></div>
<div style="font-size:26px;font-weight:600">Time Produlean · Gestão em Manufatura</div>
</div>''', swipe=False)

exec(open("/home/claude/retro/base_tail.py").read())
