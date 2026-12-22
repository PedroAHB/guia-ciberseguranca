"""Hook do MkDocs: junta as páginas do guia em um único PDF, impresso pelo Chrome.

Só roda se a variável PDF_CHROME indicar o Chrome (o comando ou o caminho). Para gerar no seu computador:
  PDF_CHROME=google-chrome mkdocs build
"""
import os
import re
import subprocess
from html import escape
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ARQUIVO = "guia-ciberseguranca.pdf"
FORA = {"comparar/"}  # depende de JavaScript; os links para ela levam ao site
CSS = Path(__file__).with_name("pdf.css")
paginas = {}  # endereço da página -> (conteúdo, data de revisão), na ordem do menu


def adaptar(html, url, urls, site):
    """Troca os endereços do site por âncoras do documento único. Cada id ganha o nome da página como prefixo."""
    def ancora(pagina, id_=""):
        return "-".join(filter(None, ["p", pagina.strip("/"), id_]))

    def atributo(m):
        nome, valor = m.groups()
        if nome == "id":
            return f'id="{ancora(url, valor)}"'
        if nome == "srcset":
            return f'srcset="{valor.replace("../", "")}"'
        partes = urlsplit(urljoin("http://guia/" + url, valor))
        if partes.netloc != "guia":
            return m[0]
        destino = partes.path.lstrip("/")
        if nome == "src":
            return f'src="{destino}"'
        return f'href="#{ancora(destino, partes.fragment)}"' if destino in urls else f'href="{urljoin(site, destino)}"'

    html = re.sub(r"<[a-zA-Z][^>]*>", lambda tag: re.sub(r'\b(id|href|src|srcset)="([^"]*)"', atributo, tag[0]), html)
    return f'<section id="{ancora(url)}">{html.replace("<details ", "<details open ")}</section>'


def on_nav(nav, **_):
    paginas.clear()
    paginas.update((p.url, None) for p in nav.pages if p.url not in FORA)


def on_page_content(html, page, **_):
    if page.url in paginas:
        revisado = page.meta.get("revisado")
        if revisado:
            html += f'<p class="revisado">Revisado em {revisado:%d/%m/%Y}</p>'
        paginas[page.url] = html, revisado


def on_post_build(config, **_):
    chrome = os.environ.get("PDF_CHROME")
    if not chrome:
        return
    site = config["site_url"]
    corpo = "".join(adaptar(html, url, paginas, site) for url, (html, _) in paginas.items())
    quebrados = set(re.findall(r'href="#([^"]+)"', corpo)) - set(re.findall(r'\bid="([^"]+)"', corpo))
    if quebrados:
        raise RuntimeError(f"PDF: links internos sem destino: {sorted(quebrados)}")
    revisado = max(data for _, data in paginas.values() if data)
    aviso = f'<p class="aviso">Conteúdo revisado em {revisado:%d/%m/%Y}. A versão mais recente está em <a href="{site}">{site}</a>. {config["copyright"]}.</p>'

    pasta = Path(config["site_dir"]).resolve()
    fonte, pdf = pasta / "pdf.html", pasta / ARQUIVO
    fonte.write_text(
        f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{escape(config["site_name"])}</title>'
        f"<style>{CSS.read_text(encoding='utf-8')}</style>{aviso}{corpo}", encoding="utf-8")
    try:
        subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer", "--generate-pdf-document-outline",
                        f"--print-to-pdf={pdf}", fonte.as_uri()], check=True, capture_output=True, timeout=120)
    finally:
        fonte.unlink()
    if not pdf.is_file():
        raise RuntimeError("PDF: o Chrome terminou sem gerar o arquivo")
    # Troca a hora da geração pela data de revisão: sem mudança no conteúdo, o arquivo sai idêntico e não pesa no Git.
    pdf.write_bytes(re.sub(rb"\(D:\d{14}", f"(D:{revisado:%Y%m%d}000000".encode(), pdf.read_bytes()))
