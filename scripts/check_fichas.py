"""Verifica o formato das fichas de ferramentas em docs/NN-*.md (só biblioteca padrão).

Uso: python scripts/check_fichas.py [pasta_docs]

Regras, por ferramenta (seções "## N.M Nome <selo da versão> { #NM-id data-toc-label }"):
  - título com a versão em <span class="tool-version">, id estável, sem repetição na página, e
    data-toc-label igual a "N.M Nome", para o sumário mostrar só o nome;
  - logo abaixo do título, de 2 a 4 etiquetas do vocabulário, com ao menos uma de assunto e uma de
    forma de uso, iguais às do índice de A a Z;
  - em seguida, "Para que serve" (até 25 palavras, igual ao índice), a ficha rápida com os campos de
    FICHA_RAPIDA na ordem e "No Kali" coerente com a tabela do capítulo, os quadros de instalação ou aviso,
    quando houver, e o bloco recolhível "Como funciona", de 2 ou 3 parágrafos;
  - "Principais Funcionalidades" em tabela de duas colunas, e "Prefira outra quando" com um link para
    outra ficha;
  - "Exemplo de uso" com até 90 palavras, situação em uma frase, um bloco de comando e "O que observar"
    com até 40 palavras;
  - "Veja também" no fim da ficha, com 2 ou 3 links para outras fichas, cada um marcado como alternativa ou
    complemento e com até 8 palavras, sem repetir a de "Prefira outra quando";
  - campos obrigatórios presentes uma vez e na ordem de CAMPOS;
  - uma linha na tabela de abertura do capítulo, com as colunas de COLUNAS, o nome ligado à ficha e os
    mesmos valores de "Para que serve", Interface e Licença da ficha;
  - "Atenção", opcional, logo depois de "Prefira outra quando";
  - "Instalação avulsa" na tabela se, e somente se, a ficha tem o quadro de instalação,
    com o link apontando para a própria ficha;
  - o quadro de instalação tem passos numerados e pelo menos uma fonte.
O front matter de cada capítulo precisa de "revisado: AAAA-MM-DD", a data da última conferência das versões.
Na home, os cartões de "Categorias" precisam listar todas as fichas, uma vez cada, e a lista de
instalação avulsa e os totais precisam bater com os capítulos. O índice de A a Z precisa listar todas
as fichas, uma vez cada, em ordem alfabética e com os mesmos asteriscos. Na página "Qual ferramenta usar?", cada ficha precisa
aparecer ao menos uma vez, com de uma a três ferramentas por linha.

Ao adotar um campo novo no modelo de ficha, acrescente-o em CAMPOS.
"""
import datetime
import pathlib
import re
import sys

CAMPOS = [
    "Para que serve:",
    "Principais Funcionalidades:",
    "Escolha quando:",
    "Prefira outra quando:",
    "Sintaxe e Comandos Principais:",
    "Exemplo de uso:",
    "Situação:",
    "O que observar:",
    "Veja também:",
]
# Vocabulário fechado de etiquetas (no máximo 15). Documentado no CONTRIBUTING.md.
ASSUNTO = {
    "osint", "rede", "vulnerabilidades", "web", "senhas", "active-directory",
    "windows", "wi-fi", "binários", "tráfego", "contêineres", "código",
}
FORMA = {"terminal", "interface-gráfica", "automação"}
ETIQUETA = re.compile(r'<span class="tool-tag">([^<]+)</span>')
QUADRO = '!!! info "Instalação avulsa: não vem por padrão no Kali"'
COLUNAS = ["Ferramenta", "Para que serve", "Destaca-se em", "Interface", "Licença", "No Kali"]
FICHA_RAPIDA = ["Interface", "Licença", "Sistemas", "No Kali", "Site oficial", "Documentação"]
DETALHE = '??? info "Como funciona"'
JA_VEM = "Já vem instalada"
AVULSA = re.compile(r"^\[Instalação avulsa\]\(#([^)]+)\)$")
TITULO = re.compile(
    r'^(\d+)\.(\d+) (.+?) <span class="tool-version">([^<]+)</span> \{ #([a-z0-9-]+) data-toc-label="([^"]+)" \}$'
)
REVISADO = re.compile(r"\A---\n(?:.*\n)*?revisado: (\d{4}-\d{2}-\d{2})\n(?:.*\n)*?---\n")

erros: list[str] = []


def erro(onde: str, msg: str) -> None:
    erros.append(f"{onde}: {msg}")


def sem_codigo(texto: str) -> str:
    """Remove blocos de código, para não confundir comandos com Markdown."""
    return re.sub(r"(?ms)^[ ]*```.*?^[ ]*```[ ]*$", "", texto)


def celulas(linha: str) -> list[str]:
    return [c.strip() for c in linha.strip().strip("|").split("|")]


def ler_etiquetas(onde: str, linha: str) -> list[str]:
    """Lê as etiquetas de uma linha que só pode conter etiquetas e valida o vocabulário."""
    tags = ETIQUETA.findall(linha)
    if ETIQUETA.sub("", linha).strip():
        erro(onde, "a linha logo abaixo do título deve ter só etiquetas")
    if not 2 <= len(tags) <= 4 or len(tags) != len(set(tags)):
        erro(onde, f"{len(tags)} etiquetas; esperado de 2 a 4, sem repetição")
    fora = set(tags) - ASSUNTO - FORMA
    if fora:
        erro(onde, f"etiquetas fora do vocabulário: {sorted(fora)}")
    if not set(tags) & ASSUNTO or not set(tags) & FORMA:
        erro(onde, "falta etiqueta de assunto ou de forma de uso")
    return tags


# {(arquivo, âncora): ...} das fichas, para comparar com o índice.
etiquetas: dict[tuple[str, str], list[str]] = {}
utilidades: dict[tuple[str, str], str] = {}
alternativas: dict[tuple[str, str], tuple[str, str]] = {}
vejas: dict[tuple[str, str], list[tuple[str, str]]] = {}
VEJA = re.compile(r"\[[^\]]+\]\(([^)#]*)#([^)]+)\) \((?:alternativa|complemento): ([^()]+)\)")


def verificar_capitulo(arquivo: pathlib.Path) -> tuple[set[tuple[str, str]], int, dict[str, str]]:
    """Devolve ({(arquivo, âncora)}, número de fichas, {âncora: arquivo} das de instalação avulsa)."""
    texto = arquivo.read_text(encoding="utf-8")
    capitulo = int(arquivo.name[:2])
    m_rev = REVISADO.match(texto)
    try:
        datetime.date.fromisoformat(m_rev.group(1) if m_rev else "")
    except ValueError:
        erro(arquivo.name, 'front matter sem "revisado: AAAA-MM-DD" válido')
    abertura, *secoes = re.split(r"(?m)^## ", texto)

    tabela = [l for l in abertura.splitlines() if l.startswith("|")]
    linhas: list[list[str]] = []
    if len(tabela) < 3:
        erro(arquivo.name, "tabela comparativa ausente")
    else:
        cabecalho = celulas(tabela[0])
        if cabecalho != COLUNAS:
            erro(arquivo.name, f"a tabela deve ter as colunas {COLUNAS}")
        for l in tabela[2:]:
            c = celulas(l)
            if len(c) != len(cabecalho) or not all(c):
                erro(arquivo.name, f"linha da tabela incompleta: {c[0]}")
            linhas.append(c)

    avulsas_tabela: set[str] = set()
    for c in linhas:
        m = AVULSA.match(c[-1])
        if m:
            avulsas_tabela.add(m.group(1))
        elif c[-1] != JA_VEM:
            erro(arquivo.name, f'"No Kali" inválido em {c[0]}: {c[-1]!r}')

    fichas = 0
    ids: set[str] = set()
    avulsas_fichas: set[str] = set()
    for secao in secoes:
        titulo, _, corpo = secao.partition("\n")
        titulo = titulo.strip()
        numero = titulo.split(" ")[0]
        onde = f"{arquivo.name} [{numero}]"
        fichas += 1
        m = TITULO.match(titulo)
        if not m:
            erro(onde, f"título fora do padrão 'N.M Nome <selo da versão> {{ #id data-toc-label }}': {titulo}")
            continue
        if (int(m.group(1)), int(m.group(2))) != (capitulo, fichas):
            erro(onde, f"numeração esperada {capitulo}.{fichas}")
        if m.group(6) != f"{numero} {m.group(3)}":
            erro(onde, f'data-toc-label deve ser "{numero} {m.group(3)}"')
        ancora = m.group(5)
        if ancora in ids:
            erro(onde, f"id repetido: {ancora}")
        ids.add(ancora)

        limpo = sem_codigo(corpo)
        primeira, _, resto = limpo.lstrip().partition("\n")
        etiquetas[(arquivo.name, ancora)] = ler_etiquetas(onde, primeira.strip())
        linha_uso, _, resto = resto.lstrip().partition("\n")
        uso = linha_uso.strip().removeprefix("**Para que serve:** ")
        utilidades[(arquivo.name, ancora)] = uso
        if uso == linha_uso.strip():
            erro(onde, '"Para que serve" deve vir logo abaixo das etiquetas')
        elif len(re.findall(r"[\w-]+", uso)) > 25:
            erro(onde, '"Para que serve" com mais de 25 palavras')
        rapida, _, resto = resto.lstrip().partition("\n\n")
        linhas_rapida = [celulas(l) for l in rapida.splitlines()]
        if [c[0] for c in linhas_rapida[2:]] != FICHA_RAPIDA or linhas_rapida[0][0] != "Ficha rápida":
            erro(onde, "ficha rápida ausente ou com campos fora do padrão, logo abaixo de \"Para que serve\"")
        else:
            valores = {c[0]: c[1] if len(c) == 2 else "" for c in linhas_rapida[2:]}
            for campo, valor in valores.items():
                if not valor:
                    erro(onde, f"ficha rápida sem valor em {campo}")
            for campo in ("Site oficial", "Documentação"):
                if not re.fullmatch(r"\[[^\]]+\]\(https://[^)\s]+\)", valores[campo]):
                    erro(onde, f"ficha rápida: {campo} deve ser um único link https")
            esperado = "Instalação avulsa (" if ancora in avulsas_tabela else JA_VEM + " ("
            if not valores["No Kali"].startswith(esperado):
                erro(onde, '"No Kali" da ficha rápida diferente da tabela do capítulo')
            linha = linhas[fichas - 1] if fichas <= len(linhas) else []
            if len(linha) == len(COLUNAS):
                m_nome = re.fullmatch(r"\[([^\]]+)\]\(#([^)]+)\)", linha[0])
                if not m_nome or m_nome.group(2) != ancora:
                    erro(onde, f"o nome na tabela deve ser um link para #{ancora}")
                if [linha[1], linha[3], linha[4]] != [uso, valores["Interface"], valores["Licença"]]:
                    erro(onde, "Para que serve, Interface ou Licença da tabela diferentes da ficha")
        if "**Atenção:**" in corpo and not re.search(r"(?m)^\*\*Prefira outra quando:\*\* .+\n\n\*\*Atenção:\*\* .+\.\n\n\*\*Sintaxe", corpo):
            erro(onde, '"Atenção" deve vir logo depois de "Prefira outra quando"')
        detalhe = re.findall(r"(?m)^" + re.escape(DETALHE) + r"\n\n((?:    [^\n]+\n|\n)+)", corpo)
        if len(detalhe) != 1:
            erro(onde, f'bloco "Como funciona" aparece {len(detalhe)} vez(es); esperado 1')
        else:
            n = len([p for p in detalhe[0].split("\n\n") if p.strip()])
            if n not in (2, 3):
                erro(onde, f'"Como funciona" com {n} parágrafo(s); esperado 2 ou 3')
            if not corpo.index(DETALHE) < corpo.find("**Principais Funcionalidades:**"):
                erro(onde, '"Como funciona" deve vir antes de "Principais Funcionalidades"')
        posicoes = []
        for campo in CAMPOS:
            n = limpo.count(f"**{campo}**")
            if n != 1:
                erro(onde, f'campo "{campo}" aparece {n} vez(es); esperado 1')
            else:
                posicoes.append(limpo.index(f"**{campo}**"))
        if posicoes != sorted(posicoes):
            erro(onde, "campos fora de ordem")

        m_func = re.search(
            r"(?m)^\*\*Principais Funcionalidades:\*\*\n\n\| Função \| Para que é útil \|\n\| --- \| --- \|\n((?:\|.*\n)+)", limpo
        )
        if not m_func or any(len(celulas(l)) != 2 or not all(celulas(l)) for l in m_func.group(1).splitlines()):
            erro(onde, '"Principais Funcionalidades" deve ser uma tabela Função / Para que é útil, sem células vazias')
        m_outra = re.search(r"(?m)^\*\*Prefira outra quando:\*\* .*\[[^\]]+\]\(([^)#]*)#([^)]+)\)\.$", limpo)
        if not m_outra:
            erro(onde, '"Prefira outra quando" sem link para outra ficha')
        else:
            alternativas[(arquivo.name, ancora)] = (m_outra.group(1) or arquivo.name, m_outra.group(2))

        exemplo, _, veja = corpo.partition("**Exemplo de uso:**")[2].partition("**Veja também:**")
        # Depois da última ficha, um bloco extra só é aceito após uma linha "---".
        veja = veja.partition("\n---\n")[0]
        itens = [VEJA.fullmatch(i) for i in veja.strip().split(" · ")]
        if not all(itens) or not 2 <= len(itens) <= 3:
            erro(onde, '"Veja também" deve ter 2 ou 3 links "[Nome](#id) (alternativa|complemento: texto)", no fim da ficha')
        else:
            destinos = [(i.group(1) or arquivo.name, i.group(2)) for i in itens]
            vejas[(arquivo.name, ancora)] = destinos
            if len(set(destinos)) != len(destinos) or (arquivo.name, ancora) in destinos:
                erro(onde, '"Veja também" com ferramenta repetida ou com a própria ficha')
            if alternativas.get((arquivo.name, ancora)) in destinos:
                erro(onde, '"Veja também" repete a ferramenta de "Prefira outra quando"')
            if any(len(i.group(3).split()) > 8 for i in itens):
                erro(onde, '"Veja também" com explicação de mais de 8 palavras')

        m_ex = re.fullmatch(
            r"\s*\*\*Situação:\*\* ([^\n]+)\n\n```[^\n]+\n.+?\n```\n\n\*\*O que observar:\*\* ([^\n]+)\s*", exemplo, re.S
        )
        if not m_ex:
            erro(onde, '"Exemplo de uso" deve ter só Situação, um bloco de comando e O que observar, nessa ordem')
        else:
            if len(re.findall(r"[.!?](?:\s|$)", m_ex.group(1))) != 1:
                erro(onde, "a Situação do exemplo deve ter uma frase")
            if len(m_ex.group(2).split()) > 40:
                erro(onde, '"O que observar" com mais de 40 palavras')
            if len(("**Exemplo de uso:**" + exemplo).split()) > 90:
                erro(onde, '"Exemplo de uso" com mais de 90 palavras')

        if QUADRO in limpo:
            avulsas_fichas.add(ancora)
            if resto.lstrip().split("\n")[0].strip() != QUADRO:
                erro(onde, "o quadro de instalação deve vir logo abaixo da ficha rápida")
            quadro = limpo.split(QUADRO, 1)[1].split(DETALHE, 1)[0]
            if not re.search(r"(?m)^    1\. ", quadro):
                erro(onde, "quadro de instalação sem passos numerados")
            if not re.search(r"Fontes?: .*\]\(https://", quadro):
                erro(onde, "quadro de instalação sem fonte")

    if len(linhas) != fichas:
        erro(arquivo.name, f"{len(linhas)} linhas na tabela para {fichas} fichas")
    for a in sorted(avulsas_tabela - avulsas_fichas):
        erro(arquivo.name, f"#{a} está como avulsa na tabela, mas a ficha não tem o quadro de instalação")
    for a in sorted(avulsas_fichas - avulsas_tabela):
        erro(arquivo.name, f"#{a} tem quadro de instalação, mas não está como avulsa na tabela")
    return {(arquivo.name, i) for i in ids}, fichas, {a: arquivo.name for a in avulsas_fichas}


def verificar_home(home: pathlib.Path, fichas: set[tuple[str, str]], total: int, avulsas: dict[str, str]) -> None:
    texto = home.read_text(encoding="utf-8")
    if "## Categorias" not in texto:
        erro(home.name, 'seção "Categorias" ausente')
    else:
        cartoes = texto.split("## Categorias", 1)[1].split("\n## ", 1)[0]
        achados = re.findall(r"\]\(([0-9][^)#]*\.md)#([^)]+)\)(\\\*)?", cartoes)
        links = [(f, a) for f, a, _ in achados]
        if set(links) != fichas:
            erro(home.name, f"cartões diferentes das fichas: {sorted(set(links) ^ fichas)}")
        if len(links) != len(set(links)):
            erro(home.name, "ferramenta repetida nos cartões")
        marcadas = {a: f for f, a, asterisco in achados if asterisco}
        if marcadas != avulsas:
            erro(home.name, f"asteriscos diferentes da instalação avulsa: {sorted(set(marcadas) ^ set(avulsas))}")
    if "## Instalação das ferramentas" not in texto:
        erro(home.name, 'seção "Instalação das ferramentas" ausente')
        return
    secao = texto.split("## Instalação das ferramentas", 1)[1].split("\n## ", 1)[0]
    listadas = {a: f for f, a in re.findall(r"^\| \[[^\]]+\]\(([^)#]+)#([^)]+)\)", secao, re.M)}
    if listadas != avulsas:
        diferenca = sorted(set(listadas.items()) ^ set(avulsas.items()))
        erro(home.name, f"lista de instalação avulsa diferente dos capítulos: {diferenca}")
    m = re.search(r"Das (\d+) ferramentas do guia, (\d+) já vêm .*?As outras (\d+) ", secao, re.S)
    esperado = (total, total - len(avulsas), len(avulsas))
    if not m or tuple(map(int, m.groups())) != esperado:
        erro(home.name, f"totais da seção de instalação não batem; esperado {esperado}")


def verificar_indice(indice: pathlib.Path, fichas: set[tuple[str, str]], avulsas: dict[str, str]) -> None:
    if not indice.is_file():
        erro(indice.name, "página ausente")
        return
    linha = re.compile(r"^\| \[([^\]]+)\]\(([0-9][^)#]*\.md)#([^)]+)\)(\\\*)? \| \[[^\]]+\]\(([^)#]+)\) \| (.+?) \| (.+?) \|$")
    achados = []
    for l in indice.read_text(encoding="utf-8").splitlines():
        if not l.startswith("| ["):
            continue
        m = linha.match(l)
        if not m:
            erro(indice.name, f"linha fora do padrão: {l}")
            continue
        nome, arquivo, ancora, _, categoria, uso, tags = m.groups()
        if uso != utilidades.get((arquivo, ancora)):
            erro(indice.name, f'{nome}: "Para que serve" diferente do da ficha')
        if ETIQUETA.findall(tags) != etiquetas.get((arquivo, ancora)):
            erro(indice.name, f"{nome}: etiquetas diferentes das da ficha")
        if arquivo != categoria:
            erro(indice.name, f"{nome}: a ferramenta e a categoria apontam para capítulos diferentes")
        if len(re.findall(r"[\w-]+", uso)) > 20:
            erro(indice.name, f'{nome}: "Para que serve" com mais de 20 palavras')
        achados.append(m)
    links = [(m.group(2), m.group(3)) for m in achados]
    if set(links) != fichas or len(links) != len(set(links)):
        erro(indice.name, f"linhas diferentes das fichas: {sorted(set(links) ^ fichas)}")
    if {m.group(3): m.group(2) for m in achados if m.group(4)} != avulsas:
        erro(indice.name, "asteriscos diferentes da instalação avulsa")
    nomes = [m.group(1).lower() for m in achados]
    if nomes != sorted(nomes):
        erro(indice.name, "linhas fora de ordem alfabética")


def verificar_necessidades(pagina: pathlib.Path, fichas: set[tuple[str, str]], avulsas: dict[str, str]) -> None:
    if not pagina.is_file():
        erro(pagina.name, "página ausente")
        return
    vistas: set[tuple[str, str]] = set()
    for l in pagina.read_text(encoding="utf-8").splitlines():
        if not l.startswith("|") or l.startswith(("| ---", "| Quero")):
            continue
        c = celulas(l)
        if len(c) != 3 or not all(c):
            erro(pagina.name, f"linha incompleta: {l}")
            continue
        links = re.findall(r"\[[^\]]+\]\(([0-9][^)#]*\.md)#([^)]+)\)(\\\*)?", c[1])
        if not 1 <= len(links) <= 3:
            erro(pagina.name, f"{c[0]}: {len(links)} ferramentas; esperado de 1 a 3")
        for f, a, asterisco in links:
            vistas.add((f, a))
            if bool(asterisco) != (a in avulsas):
                erro(pagina.name, f"{c[0]}: asterisco incorreto em #{a}")
    if vistas != fichas:
        erro(pagina.name, f"ferramentas diferentes das fichas: {sorted(vistas ^ fichas)}")


def main() -> int:
    docs = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "docs")
    total, avulsas = 0, {}
    todas: set[tuple[str, str]] = set()
    capitulos = sorted(docs.glob("[0-9][0-9]-*.md"))
    for arquivo in capitulos:
        f, n, a = verificar_capitulo(arquivo)
        todas |= f
        total += n
        avulsas.update(a)
    if not capitulos:
        erro(str(docs), "nenhum capítulo encontrado")
    for ficha, alvo in alternativas.items():
        if alvo == ficha or alvo not in todas:
            erro(ficha[0], f'"Prefira outra quando" de #{ficha[1]} não aponta para outra ficha: {alvo}')
    recebidos = {d for destinos in vejas.values() for d in destinos}
    for arq, ancora in sorted(recebidos - todas):
        erro(arq, f'"Veja também" aponta para ficha inexistente: #{ancora}')
    for arq, ancora in sorted(todas - recebidos):
        erro(arq, f'#{ancora} não recebe nenhum link de "Veja também"')
    verificar_home(docs / "index.md", todas, total, avulsas)
    verificar_indice(docs / "indice-ferramentas.md", todas, avulsas)
    verificar_necessidades(docs / "qual-ferramenta.md", todas, avulsas)
    for e in erros:
        print(f"FALHA {e}")
    print(f"{total} fichas em {len(capitulos)} capítulos, {len(avulsas)} de instalação avulsa, {len(erros)} problema(s)")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
