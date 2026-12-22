"""Gera, a partir das fichas, as tabelas dos capítulos, o índice de A a Z, as listas da home e o catalogo.json.

Uso: python scripts/gera_paginas.py [--check] [pasta_docs]

Reescreve só o que está entre "<!-- gerado: NOME -->" e "<!-- /gerado -->", além dos totais de ferramentas.
O catalogo.json é gerado por inteiro.
Com --check, não grava: falha se algum arquivo estiver diferente do que as fichas geram.
"""
import json
import pathlib
import re
import sys

from check_fichas import COLUNAS, ETIQUETA, FICHA_RAPIDA, JA_VEM, QUADRO, TITULO, celulas

SITE = "https://pedroahb.github.io/guia-ciberseguranca/"


def ler_fichas(docs: pathlib.Path) -> list[dict]:
    fichas = []
    for arquivo in sorted(docs.glob("[0-9][0-9]-*.md")):
        texto = arquivo.read_text(encoding="utf-8")
        categoria = re.search(r"(?m)^# (.+?)(?: \{.*\})?$", texto).group(1)
        revisado = re.search(r"(?m)^revisado: (\S+)", texto).group(1)
        for secao in re.split(r"(?m)^## ", texto)[1:]:
            titulo = secao.partition("\n")[0].strip()
            m = TITULO.match(titulo)
            uso = re.search(r"(?m)^\*\*Para que serve:\*\* (.+)$", secao)
            quando = re.search(r"(?m)^\*\*Escolha quando:\*\* (.+)$", secao)
            rapida = dict(c for l in secao.splitlines() if len(c := celulas(l)) == 2 and c[0] in FICHA_RAPIDA)
            if not m or not uso or not quando or set(rapida) != set(FICHA_RAPIDA):
                raise ValueError(f"{arquivo.name}: ficha fora do formato, rode scripts/check_fichas.py: {titulo}")
            fichas.append({
                "arquivo": arquivo.name, "capitulo": arquivo.name[:2], "categoria": categoria, "id": m.group(5),
                "nome": m.group(6).partition(" ")[2], "versao": m.group(4), "uso": uso.group(1), "quando": quando.group(1), "rapida": rapida,
                "etiquetas": " ".join(e.group(0) for e in ETIQUETA.finditer(secao)), "avulsa": QUADRO in secao, "revisado": revisado, "texto": secao,
            })
    return fichas


def link(f: dict) -> str:
    return f"[{f['nome']}]({f['arquivo']}#{f['id']})" + ("\\*" if f["avulsa"] else "")


def tabela(cabecalho: list[str], linhas: list[list[str]]) -> str:
    return "".join(f"| {' | '.join(l)} |\n" for l in [cabecalho, ["---"] * len(cabecalho), *linhas])


def instalada_por(f: dict) -> str:
    como = f["rapida"]["No Kali"]
    return "`pipx`" if "`pipx " in como else "Pacote `.deb` do fabricante" if "`.deb`" in como else "Repositório do Kali (`apt`)"


def trocar(nome: str, texto: str, padrao: str, novo, vezes: int = 1) -> str:
    """Substitui e falha se o trecho sumiu, para uma marca apagada não passar despercebida."""
    texto, n = re.subn(padrao, novo, texto)
    if n != vezes:
        raise ValueError(f"{nome}: esperado {vezes} trecho(s) para {padrao!r}, achado(s) {n}")
    return texto


def marcado(nome: str, texto: str, marca: str, conteudo: str) -> str:
    padrao = rf"(?s)( *<!-- gerado: {re.escape(marca)} -->\n\n)(?:(?!<!-- ).)*?(\n *<!-- /gerado -->)"
    return trocar(nome, texto, padrao, lambda m: m.group(1) + conteudo + m.group(2))


def catalogo(fichas: list[dict]) -> str:
    """Os dados das fichas para outros programas, sem a marcação de Markdown."""
    def puro(texto: str) -> str:
        return re.sub(r"[*`\\]", "", texto)

    def endereco(texto: str) -> str:
        return re.search(r"\]\((\S+)\)", texto).group(1)

    ferramentas = [{
        "id": f["id"],
        "nome": f["nome"],
        "pagina": f"{SITE}{f['arquivo'].removesuffix('.md')}/#{f['id']}",
        "capitulo": int(f["capitulo"]),
        "categoria": puro(f["categoria"].partition(" ")[2]),
        "para_que_serve": puro(f["uso"]),
        "escolha_quando": puro(f["quando"]),
        "destaca_se_em": puro(f["rapida"]["Destaca-se em"]),
        "versao": f["versao"],
        "interface": puro(f["rapida"]["Interface"]),
        "licenca": puro(f["rapida"]["Licença"]),
        "sistemas": puro(f["rapida"]["Sistemas"]),
        "vem_no_kali": not f["avulsa"],
        "instalacao_no_kali": puro(f["rapida"]["No Kali"]),
        "site_oficial": endereco(f["rapida"]["Site oficial"]),
        "documentacao": endereco(f["rapida"]["Documentação"]),
        "etiquetas": re.findall(r">([^<\s]+)<", f["etiquetas"]),
        "revisado": f["revisado"],
    } for f in fichas]
    return json.dumps({
        "formato": 1,
        "fonte": SITE,
        "licenca_dos_dados": "CC BY 4.0",
        "total": len(ferramentas),
        "ferramentas": ferramentas,
    }, ensure_ascii=False, indent=2) + "\n"


def gerar(docs: pathlib.Path) -> dict[pathlib.Path, str]:
    """Devolve {arquivo: texto novo} de tudo que é gerado, sem gravar."""
    fichas = ler_fichas(docs)
    avulsas = [f for f in fichas if f["avulsa"]]
    total = len(fichas)
    home, indice = docs / "index.md", docs / "indice-ferramentas.md"
    saida = {home: home.read_text(encoding="utf-8"), indice: indice.read_text(encoding="utf-8")}
    for capitulo in dict.fromkeys(f["capitulo"] for f in fichas):
        do_capitulo = [f for f in fichas if f["capitulo"] == capitulo]
        linhas = [[
            f"[{f['nome']}](#{f['id']})", f["uso"], f["rapida"]["Destaca-se em"], f["rapida"]["Interface"], f["rapida"]["Licença"],
            f"[Instalação avulsa](#{f['id']})" if f["avulsa"] else JA_VEM,
        ] for f in do_capitulo]
        arquivo = docs / do_capitulo[0]["arquivo"]
        saida[arquivo] = marcado(arquivo.name, arquivo.read_text(encoding="utf-8"), "tabela", tabela(COLUNAS, linhas))
        cartao = " ·\n".join("    " + link(f) for f in do_capitulo) + "\n"
        saida[home] = marcado(home.name, saida[home], f"cartão {capitulo}", cartao)

    saida[home] = marcado(home.name, saida[home], "instalação", tabela(
        ["Instalação avulsa", "Capítulo", "Como é instalada"],
        [[link(f).removesuffix("\\*"), str(int(f["capitulo"])), instalada_por(f)] for f in avulsas],
    ))
    saida[home] = trocar(home.name, saida[home], r"Das \d+ ferramentas do guia, \d+ já vêm", f"Das {total} ferramentas do guia, {total - len(avulsas)} já vêm")
    saida[home] = trocar(home.name, saida[home], r"As outras \d+ ", f"As outras {len(avulsas)} ")
    saida[indice] = marcado(indice.name, saida[indice], "índice", tabela(
        ["Ferramenta", "Categoria", "Para que serve", "Etiquetas"],
        [[link(f), f"[{f['categoria']}]({f['arquivo']})", f["uso"], f["etiquetas"]] for f in sorted(fichas, key=lambda f: f["nome"].lower())],
    ))
    saida[indice] = trocar(indice.name, saida[indice], r"\b([Dd]?[Aa]s) \d+ ferramentas do guia", rf"\1 {total} ferramentas do guia", 2)
    saida[docs / "catalogo.json"] = catalogo(fichas)
    return saida


def main(argv: list[str]) -> int:
    conferir = "--check" in argv
    pastas = [a for a in argv if a != "--check"]
    try:
        saida = gerar(pathlib.Path(pastas[0] if pastas else "docs"))
    except ValueError as e:
        print(f"FALHA {e}")
        return 1
    mudou = [a for a, texto in saida.items() if not a.exists() or a.read_text(encoding="utf-8") != texto]
    for arquivo in mudou:
        if not conferir:
            arquivo.write_text(saida[arquivo], encoding="utf-8")
        print(f"{'desatualizado' if conferir else 'atualizado'}: {arquivo.name}")
    if conferir and mudou:
        print("Rode: python scripts/gera_paginas.py")
        return 1
    print(f"{len(saida)} arquivos conferidos, {len(mudou)} com mudança")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
