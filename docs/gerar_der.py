# Gera o DER (modelo de dados) em SVG: docs/der.svg
W, H = 1000, 400
LH = 26          # altura de cada linha de atributo
HDR = 30         # altura do cabecalho da caixa

entidades = [
    ("Cliente", "cliente", 40, 30, 260,
     [("id", "BIGINT", "PK"), ("nome", "VARCHAR", ""), ("cliente_desde", "DATE", "")]),
    ("Produto", "produto", 700, 30, 260,
     [("id", "BIGINT", "PK"), ("nome", "VARCHAR", ""), ("preco", "DECIMAL", ""), ("estoque", "BOOLEAN", "")]),
    ("Pedido", "pedido", 370, 240, 260,
     [("id", "BIGINT", "PK"), ("cliente_id", "BIGINT", "FK"), ("produto_id", "BIGINT", "FK"),
      ("quantidade", "INT", "")]),
]

out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
       'font-family="Arial, Helvetica, sans-serif">' % (W, H, W, H),
       '<rect width="%d" height="%d" fill="#fff"/>' % (W, H)]


def caixa(titulo, tabela, x, y, w, attrs):
    h = HDR + LH * len(attrs)
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#fff" stroke="#222" stroke-width="1.6"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{HDR}" rx="4" fill="#f1e3e3" stroke="#222" stroke-width="1.6"/>',
         f'<rect x="{x}" y="{y+HDR-6}" width="{w}" height="6" fill="#f1e3e3" stroke="none"/>',
         f'<line x1="{x}" y1="{y+HDR}" x2="{x+w}" y2="{y+HDR}" stroke="#222" stroke-width="1.6"/>',
         f'<text x="{x+w/2}" y="{y+20}" text-anchor="middle" font-size="15" font-weight="bold" fill="#111">{titulo}</text>']
    for i, (nome, tipo, chave) in enumerate(attrs):
        ty = y + HDR + LH * i + 18
        peso = "bold" if chave else "normal"
        s.append(f'<text x="{x+12}" y="{ty}" font-size="12.5" font-weight="{peso}" fill="#111">{nome}</text>')
        s.append(f'<text x="{x+w-12}" y="{ty}" text-anchor="end" font-size="11" fill="#666">{tipo}</text>')
        if chave:
            s.append(f'<text x="{x+w-74}" y="{ty}" text-anchor="end" font-size="10" font-weight="bold" fill="#8a1c1c">{chave}</text>')
        if i:
            ly = y + HDR + LH * i
            s.append(f'<line x1="{x}" y1="{ly}" x2="{x+w}" y2="{ly}" stroke="#ddd" stroke-width="1"/>')
    return "\n".join(s), h


alturas = {}
corpo = []
for t, tab, x, y, w, attrs in entidades:
    svg, h = caixa(t, tab, x, y, w, attrs)
    corpo.append(svg)
    alturas[t] = (x, y, w, h)

# ligacoes: Cliente 1 --- N Pedido   e   Produto 1 --- N Pedido
cx, cy, cw, ch = alturas["Cliente"]
px, py, pw, ph = alturas["Produto"]
dx, dy, dw, dh = alturas["Pedido"]

lig = []
ly = dy + 40                       # altura do trecho horizontal das ligacoes
ce, pe = cx + cw / 2, px + pw / 2  # de onde cada linha desce

# Cliente (1) ----< (N) Pedido
lig.append(f'<path d="M {ce} {cy+ch} L {ce} {ly} L {dx} {ly}" fill="none" stroke="#222" stroke-width="1.6"/>')
lig.append(f'<text x="{ce+8}" y="{cy+ch+20}" font-size="13" font-weight="bold" fill="#111">1</text>')
lig.append(f'<text x="{dx-20}" y="{ly+5}" font-size="13" font-weight="bold" fill="#111">N</text>')
lig.append(f'<text x="{(ce+dx)/2}" y="{ly-9}" text-anchor="middle" font-size="12.5" font-style="italic" fill="#555">realiza</text>')

# Produto (1) ----< (N) Pedido
lig.append(f'<path d="M {pe} {py+ph} L {pe} {ly} L {dx+dw} {ly}" fill="none" stroke="#222" stroke-width="1.6"/>')
lig.append(f'<text x="{pe+8}" y="{py+ph+20}" font-size="13" font-weight="bold" fill="#111">1</text>')
lig.append(f'<text x="{dx+dw+8}" y="{ly+5}" font-size="13" font-weight="bold" fill="#111">N</text>')
lig.append(f'<text x="{(pe+dx+dw)/2}" y="{ly-9}" text-anchor="middle" font-size="12.5" font-style="italic" fill="#555">contém</text>')

out += lig + corpo
out.append('</svg>')
open("der.svg", "w", encoding="utf-8").write("\n".join(out))
print("ok")
