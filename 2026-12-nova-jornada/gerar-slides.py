exec(open("/home/claude/jornada/base_head.py").read())

# 01 capa
BG = (f'<div style="position:absolute;inset:0;background:url({IMG}/capa-motor.jpg) 60% 30%/cover"></div>'
      f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,40,41,.85) 0%,rgba(40,40,41,.3) 14%,rgba(40,40,41,0) 26%,rgba(40,40,41,.3) 42%,rgba(40,40,41,.94) 57%,rgba(40,40,41,.99) 72%)"></div>')
page(1, "dark", f'''
<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;gap:26px">
{selo("dark", big=True)}
<h1 style="margin:0;{HG};font-weight:700;font-size:84px;line-height:1.02;letter-spacing:-2px">Menos horas, mesma produção: <span style="color:{YEL}">3 alavancas Lean para a nova jornada</span></h1>
<p style="margin:0;font-size:30px;line-height:1.4;color:#D8D8D8">A jornada de 42 horas começou em 16/12. A capacidade que falta já está dentro da fábrica.</p>
</div>''', bg=BG)

# 02 o que mudou
cards = "".join(
    f'<div style="background:#FFFFFF;border-radius:18px;padding:22px 26px;display:flex;gap:22px;align-items:center">'
    f'<div style="flex:0 0 200px;{HG};font-weight:700;font-size:{fs}px;line-height:1;color:{DARK}">{n}</div>'
    f'<div style="font-size:26px;line-height:1.38;color:#3F3F3F">{d}</div></div>'
    for n, fs, d in [("42 h", 64, "por semana desde 16/12/2026, sem redução de salário"),
                     ("2 folgas", 46, "de repouso semanal remunerado"),
                     ("8h24", 64, "por dia em 5 dias, sem hora extra, até 15/12/2027 (decisão do STF de 15/12)"),
                     ("40 h", 64, "por semana a partir de 16/12/2027")])
page(2, "light", f'''
<div style="display:flex;flex-direction:column;gap:22px">
{kicker("O QUE MUDOU", DARK, YEL)}
{h2("A regra, em 4 números", 64)}
<div style="display:flex;flex-direction:column;gap:12px">{cards}</div>
<div style="font-size:23px;line-height:1.4;color:#5E5E5E">Detalhes por setor, convenção coletiva e escalas especiais: veja nosso carrossel de 26/11 e fale com a sua contabilidade.</div>
</div>''')

# 03 a conta
page(3, "dark", f'''
<div style="display:flex;flex-direction:column;gap:26px">
{kicker("A CONTA DA CAPACIDADE")}
{h2(f"Se o processo não muda, <span style='color:{YEL}'>a produção cai junto com as horas.</span>", 58)}
<div style="display:flex;gap:16px">
<div style="flex:1;border:2px solid #3A3A3A;border-radius:18px;padding:24px 26px;display:flex;flex-direction:column;gap:8px">
<div style="font-size:21px;font-weight:700;letter-spacing:2px;color:{YEL}">AGORA: 44 → 42 H</div>
<div style="{HG};font-weight:700;font-size:78px;line-height:1">−4,5%</div>
<div style="font-size:24px;color:#C9C9C9">de horas por pessoa</div></div>
<div style="flex:1;border:2px solid #3A3A3A;border-radius:18px;padding:24px 26px;display:flex;flex-direction:column;gap:8px">
<div style="font-size:21px;font-weight:700;letter-spacing:2px;color:{YEL}">DEZ/2027: 44 → 40 H</div>
<div style="{HG};font-weight:700;font-size:78px;line-height:1">−9,1%</div>
<div style="font-size:24px;color:#C9C9C9">de horas por pessoa</div></div></div>
<div style="background:{YEL};color:{DARK};border-radius:18px;padding:22px 26px;display:flex;flex-direction:column;gap:6px">
<div style="font-size:21px;font-weight:700;letter-spacing:2px">E A HORA FICOU MAIS CARA</div>
<div style="font-size:27px;line-height:1.4">O divisor do salário-hora passou de 220 para 210. Num salário de R$ 3.000, a hora vai de <b>R$ 13,64 para R$ 14,29 (+4,8%)</b>, e a hora extra sobe junto.</div></div>
<div style="font-size:22px;color:#A3A3A3">Exemplo ilustrativo.</div>
</div>''')

# 04 onde está a capacidade
page(4, "light", f'''
<div style="display:flex;flex-direction:column;gap:24px">
{kicker("ONDE ESTÁ A CAPACIDADE", DARK, YEL)}
{h2("Antes de contratar ou fazer hora extra, olhe para as perdas", 56)}
<p style="margin:0;font-size:29px;line-height:1.45;color:#3F3F3F">Em muitas fábricas, uma parte grande do turno não vira peça boa: paradas, setups longos, espera e retrabalho. <b style="color:{DARK}">É ali que estão as 2 horas que a jornada tirou.</b></p>
<div style="display:flex;flex-direction:column;gap:12px">
''' + "".join(
    f'<div style="display:flex;gap:20px;align-items:center;background:#FFFFFF;border-radius:16px;padding:18px 24px">'
    f'<div style="flex:0 0 64px;height:64px;border-radius:14px;background:{DARK};color:{YEL};{HG};font-weight:700;font-size:34px;display:flex;align-items:center;justify-content:center">{i}</div>'
    f'<div style="display:flex;flex-direction:column;gap:2px"><div style="{HG};font-weight:700;font-size:32px">{t}</div><div style="font-size:24px;color:#4A4A4A">{d}</div></div></div>'
    for i, t, d in [(1, "OEE no gargalo", "Menos paradas e pequenas paradas"),
                    (2, "SMED", "Setups mais curtos"),
                    (3, "Balanceamento e trabalho padronizado", "O turno novo, redistribuído pelo takt")]) + '''
</div></div>''')

# 05 alavanca 1 OEE
page(5, "dark", f'''
<div style="display:flex;flex-direction:column;gap:26px">
{kicker("ALAVANCA 1 · OEE NO GARGALO")}
{h2(f"Poucos pontos de OEE <span style='color:{YEL}'>pagam as 2 horas.</span>", 64)}
<div style="display:flex;align-items:center;gap:22px">
<div style="flex:1;border:2px solid #3A3A3A;border-radius:18px;padding:22px;text-align:center"><div style="font-size:21px;color:#C9C9C9">OEE hoje</div><div style="{HG};font-weight:700;font-size:80px">71%</div><div style="font-size:21px;color:#C9C9C9">em 44 h</div></div>
<div style="{HG};font-weight:700;font-size:56px;color:{YEL}">&#8594;</div>
<div style="flex:1;background:{YEL};color:{DARK};border-radius:18px;padding:22px;text-align:center"><div style="font-size:21px;font-weight:600">mesma produção</div><div style="{HG};font-weight:700;font-size:80px">74,4%</div><div style="font-size:21px;font-weight:600">em 42 h</div></div></div>
<div style="font-size:28px;line-height:1.45;color:#E2E2E2">No exemplo do nosso post de OEE, <b style="color:#FFFFFF">+3,4 pontos</b> compensam a jornada nova. Em 2027, com 40 h, serão +7 pontos.</div>
<div style="display:flex;flex-direction:column;gap:12px">{bullets(["Pareto das paradas do gargalo, toda semana", "Atacar as pequenas paradas, que ninguém anota", "TPM nas máquinas que mais quebram"], size=27)}</div>
<div style="font-size:21px;color:#A3A3A3">Exemplo ilustrativo.</div>
</div>''')

# 06 alavanca 2 SMED
page(6, "light", f'''
<div style="display:flex;flex-direction:column;gap:26px">
{kicker("ALAVANCA 2 · SMED", DARK, YEL)}
{h2("Cada minuto de setup cortado volta para a produção", 58)}
<div style="background:{DARK};color:#FFFFFF;border-radius:18px;padding:26px 28px;display:flex;flex-direction:column;gap:10px">
<div style="font-size:21px;font-weight:700;letter-spacing:2px;color:{YEL}">EXEMPLO</div>
<div style="font-size:28px;line-height:1.45">2 setups de 60 min por dia. Cortando 30 min de cada, a máquina ganha <b style="color:{YEL}">5 horas por semana</b>: mais que as 2 horas que a jornada tirou.</div></div>
<div style="display:flex;flex-direction:column;gap:12px">{bullets(["Filme um setup e separe o que dá para fazer com a máquina rodando", "Prepare ferramentas e materiais antes de parar", "Padronize e treine a nova sequência"], color="#3F3F3F", dot=DARK, size=27)}</div>
</div>''')

# 07 alavanca 3 balanceamento
page(7, "dark", f'''
<div style="display:flex;flex-direction:column;gap:22px">
{kicker("ALAVANCA 3 · BALANCEAMENTO")}
{h2(f"O turno mudou de tamanho. <span style='color:{YEL}'>O balanceamento também precisa mudar.</span>", 54)}
{foto("reuniao-rotas.jpg", 340, "50% 45%", "Revisão de rotas e postos com o time")}
<div style="display:flex;flex-direction:column;gap:12px">{bullets(["Recalcule o takt com o tempo disponível novo", "Redistribua as tarefas entre os postos e elimine a espera", "Atualize o trabalho padronizado de cada posto"], size=27)}</div>
</div>''')

# 08 checklist salvável
items = ["Calcule a <b>capacidade nova</b> de cada gargalo (horas × OEE)",
         "Compare com a <b>demanda de janeiro</b>",
         "Faça o <b>Pareto das paradas</b> do gargalo",
         "<b>Cronometre os setups</b> das máquinas críticas",
         "Refaça o <b>takt e o balanceamento</b> para a escala 5×2",
         "<b>Hora extra só como plano B</b>: ela ficou 4,8% mais cara"]
chk = "".join(
    f'<div style="display:flex;gap:20px;align-items:center;background:#FFFFFF;border-radius:16px;padding:18px 22px">'
    f'<div style="flex:0 0 52px;height:52px;border-radius:12px;background:{DARK};color:{YEL};{HG};font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center">{i}</div>'
    f'<div style="font-size:26px;line-height:1.35;color:{DARK}">{t}</div></div>'
    for i, t in enumerate(items, 1))
page(8, "yellow", f'''
<div style="display:flex;flex-direction:column;gap:20px">
{kicker("SALVE E USE NA PRIMEIRA SEMANA", DARK, YEL)}
{h2("Checklist da nova jornada", 64)}
<div style="display:flex;flex-direction:column;gap:11px">{chk}</div>
</div>''')

# 09 olhar Produlean
page(9, "dark", f'''
<div style="display:flex;flex-direction:column;gap:26px">
{kicker("O OLHAR DA PRODULEAN")}
{h2(f"Reduzir jornada não precisa reduzir produção. <span style='color:{YEL}'>Precisa reduzir desperdício.</span>", 56)}
<div style="font-size:28px;line-height:1.45;color:#E2E2E2">A gente junta as duas pontas da conta:</div>
<div style="display:flex;flex-direction:column;gap:14px">{bullets([
    "<b style='color:#FFFFFF'>Operação</b>: OEE, SMED, balanceamento e trabalho padronizado, com o time no gemba",
    "<b style='color:#FFFFFF'>Custos</b>: quanto vale cada hora recuperada e qual alavanca paga mais rápido"], size=28)}</div>
</div>''')

# 10 CTA + base legal
page(10, "yellow", f'''
<div style="display:flex;flex-direction:column;gap:28px">
<h2 style="margin:0;{HG};font-weight:700;font-size:76px;line-height:1.02;letter-spacing:-2px">Sua fábrica já sabe de onde vêm as 2 horas?</h2>
<p style="margin:0;font-size:31px;line-height:1.4;color:{DARK}">Comece pelo checklist do slide 8. Quer fazer a conta e o plano com a gente? Chame no direct.</p>
<div style="align-self:flex-start;background:{DARK};color:#FFFFFF;border-radius:999px;padding:22px 40px;font-size:31px;font-weight:700">Salve este post <span style="color:{YEL}">&#8594;</span></div>
<div style="border-top:2px solid rgba(40,40,41,.25);padding-top:16px;font-size:20px;line-height:1.45;color:#3A3A3A"><b>Base legal:</b> Emenda Constitucional 141/2026; Decreto 13.173/2026; STF, ADIs 8.041 e 8.042 (liminar de 12/11/2026, referendada pelo Plenário em 15/12/2026). Conteúdo informativo. Consulte sua contabilidade ou assessoria jurídica.</div>
</div>''', swipe=False)

exec(open("/home/claude/jornada/base_tail.py").read())
