# Gera o diagrama de caso de uso (UML) em SVG: docs/casos-de-uso.svg
cols = [("Cliente", "cliente", 330), ("Produto", "produto", 590), ("Pedido", "pedido", 850)]
rows = [
    ("Cadastrar {e}", None, 175),
    ("Consultar {e}", "por ID", 265),
    ("Listar {e}s", "(todos)", 355),
    ("Atualizar {e}", "(opcional)", 445),
    ("Apagar {e}", None, 535),
]
AX, AY = 70, 355          # posicao do ator
RX, RY = 100, 31          # raio das elipses
out = []
W, H = 1000, 620
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Arial, Helvetica, sans-serif">')
out.append('<rect width="1000" height="620" fill="#fff"/>')
# fronteira do sistema
out.append('<rect x="175" y="15" width="810" height="585" rx="6" fill="#fafafa" stroke="#333" stroke-width="1.5"/>')
out.append('<text x="190" y="38" font-size="15" font-weight="bold" fill="#222">Baozi Store API REST</text>')

ellipses = []
for nome, e, cx in cols:
    for tpl, extra, cy in rows:
        l1 = tpl.format(e=e)
        ellipses.append((l1, extra, cx, cy))
inc = ("Validar cliente e produto", "existentes", 850, 80)

# linhas do ator (desenhadas antes, ficam atras das elipses)
for l1, extra, cx, cy in ellipses:
    out.append(f'<line x1="{AX+18}" y1="{AY-10}" x2="{cx}" y2="{cy}" stroke="#555" stroke-width="1"/>')

# include
out.append(f'<line x1="850" y1="175" x2="850" y2="{80+RY+1}" stroke="#333" stroke-width="1.2" stroke-dasharray="6,4" marker-end="url(#seta)"/>')
out.append('<text x="858" y="140" font-size="12" font-style="italic" fill="#222">&lt;&lt;include&gt;&gt;</text>')
out.insert(1, '<defs><marker id="seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto"><path d="M0,0 L10,5 L0,10" fill="none" stroke="#333" stroke-width="1.4"/></marker></defs>')

def ell(l1, extra, cx, cy, fill="#fff"):
    s = f'<ellipse cx="{cx}" cy="{cy}" rx="{RX}" ry="{RY}" fill="{fill}" stroke="#222" stroke-width="1.4"/>'
    if extra:
        s += f'<text x="{cx}" y="{cy-3}" text-anchor="middle" font-size="13" fill="#111">{l1}</text>'
        s += f'<text x="{cx}" y="{cy+13}" text-anchor="middle" font-size="12" fill="#444">{extra}</text>'
    else:
        s += f'<text x="{cx}" y="{cy+5}" text-anchor="middle" font-size="13" fill="#111">{l1}</text>'
    return s

for l1, extra, cx, cy in ellipses:
    out.append(ell(l1, extra, cx, cy, "#fff"))
out.append(ell(*inc, fill="#eef4ff"))

# ator (bonequinho)
out.append(f'''<g stroke="#222" stroke-width="2" fill="none">
<circle cx="{AX}" cy="{AY-60}" r="14" fill="#fff"/>
<line x1="{AX}" y1="{AY-46}" x2="{AX}" y2="{AY+10}"/>
<line x1="{AX-26}" y1="{AY-28}" x2="{AX+26}" y2="{AY-28}"/>
<line x1="{AX}" y1="{AY+10}" x2="{AX-22}" y2="{AY+50}"/>
<line x1="{AX}" y1="{AY+10}" x2="{AX+22}" y2="{AY+50}"/></g>
<text x="{AX}" y="{AY+72}" text-anchor="middle" font-size="14" font-weight="bold" fill="#111">Usuário da API</text>''')
out.append('</svg>')
open("casos-de-uso.svg", "w", encoding="utf-8").write("\n".join(out))
print("ok")
