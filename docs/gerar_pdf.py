# Monta o PDF do trabalho a partir de relatorio.html.
# Uso:  python gerar_pdf.py  [link-do-repositorio]
#
# Faz duas passadas no Chrome: a primeira descobre em que pagina cada secao caiu,
# a segunda ja escreve esses numeros no sumario. No fim, carimba o rodape.
import os
import subprocess
import sys

import pymupdf

DOCS = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(DOCS, "relatorio.html")
TMP = os.path.join(DOCS, "_relatorio_tmp.html")
PDF = os.path.join(DOCS, "Trabalho-Baozi-Store-JacksonRamos5216686.pdf")
PDF_TMP = os.path.join(DOCS, "_passada1.pdf")

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PERFIL = os.path.join(os.environ.get("TEMP", "."), "chrome-pdf-baozi")

LINK = sys.argv[1] if len(sys.argv) > 1 else "(inserir aqui o link do reposit&oacute;rio GitHub)"
SECOES = ["1. Descri", "2. Diagrama de Caso de Uso", "3. Especifica",
          "4. Prints do Postman", "5. Reposit"]


def renderizar(html_texto, saida):
    with open(TMP, "w", encoding="utf-8") as f:
        f.write(html_texto)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={saida}", f"--user-data-dir={PERFIL}",
                    "file:///" + TMP.replace("\\", "/")],
                   check=True, capture_output=True)


def paginas_das_secoes(caminho_pdf):
    """Em que pagina (1-based) comeca cada secao. Ignora as ocorrencias do sumario."""
    doc = pymupdf.open(caminho_pdf)
    paginas = []
    for i, termo in enumerate(SECOES):
        minimo = 1 if i == 0 else 2          # secoes 2..5 nao podem cair na folha do sumario
        achou = None
        for n in range(minimo, len(doc)):
            if doc[n].search_for(termo):
                achou = n + 1
                break
        paginas.append(str(achou) if achou else "-")
    doc.close()
    return paginas


def carimbar_rodape(caminho_pdf):
    doc = pymupdf.open(caminho_pdf)
    cinza = (0.45, 0.45, 0.45)
    for n, pagina in enumerate(doc):
        if n == 0:                            # a capa nao leva rodape
            continue
        r = pagina.rect
        y = r.height - 24
        pagina.draw_line(pymupdf.Point(42, y - 11), pymupdf.Point(r.width - 42, y - 11),
                         color=(0.82, 0.82, 0.82), width=0.5)
        pagina.insert_text((42, y), "API REST Baozi Store  |  JACKSON RAMOS  -  RU 5216686",
                           fontname="helv", fontsize=7.5, color=cinza)
        texto = f"{n + 1} / {len(doc)}"
        largura = pymupdf.get_text_length(texto, fontname="helv", fontsize=7.5)
        pagina.insert_text((r.width - 42 - largura, y), texto,
                           fontname="helv", fontsize=7.5, color=cinza)
    doc.save(caminho_pdf, incremental=True, encryption=pymupdf.PDF_ENCRYPT_KEEP)
    doc.close()


def main():
    base = open(HTML, encoding="utf-8").read().replace("__LINK_REPOSITORIO__", LINK)

    primeira = base
    for i in range(len(SECOES)):
        primeira = primeira.replace(f"__P{i + 1}__", "0")
    renderizar(primeira, PDF_TMP)

    paginas = paginas_das_secoes(PDF_TMP)
    final = base
    for i, pg in enumerate(paginas):
        final = final.replace(f"__P{i + 1}__", pg)
    renderizar(final, PDF)
    carimbar_rodape(PDF)

    for lixo in (TMP, PDF_TMP):
        if os.path.exists(lixo):
            os.remove(lixo)

    doc = pymupdf.open(PDF)
    print(f"{PDF}\n{len(doc)} paginas | sumario: {dict(zip(SECOES, paginas))}")
    doc.close()


if __name__ == "__main__":
    main()
