"""Confere, dentro de um Kali, se os programas e as opções citados nas fichas existem. Escreve o corpo da issue.

Uso: python scripts/confere_comandos.py [--pacotes] [pasta_docs]
Com --pacotes, só lista o que instalar: a primeira linha é do apt e a segunda, do pipx.

Nunca executa os comandos das fichas: consulta apenas a ajuda e o manual de cada programa.
Não confere valores (como o modo do hashcat) nem o que se digita dentro de um console, como o do Metasploit.
Sai vazio se tudo existir, e com erro se a maior parte dos programas faltar.
"""
import os
import pathlib
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

from gera_paginas import ler_fichas

BLOCO = re.compile(r"(?ms)^( *)```bash[^\n]*\n(.*?)^\1```")
MARCADOR = re.compile(r"<[^<>\s]+>")
# Comandos do sistema, usados só como apoio nas fichas.
SISTEMA = {"apt", "curl", "dpkg", "java", "nano", "pip", "pipx", "python", "python3", "sh", "source", "systemctl"}
PREFIXOS = {"sudo", "proxychains"}  # o comando de verdade vem depois
SUBCOMANDOS = {"amass", "chisel", "gitleaks", "nxc", "trivy"}
# Instalados fora do apt e do pipx, por passos que a conferência não repete.
FORA_DO_KALI = {"maltego-transforms", "/opt/nessus/sbin/nessuscli"}
# O comando `amass` do Kali é um script que baixa dados antes de responder; aqui não há rede.
BINARIO = {"amass": "/usr/lib/amass/amass"}
# Programas cuja ajuda completa não sai com --help nem -h.
AJUDA = {"masscan": ["--nmap"], "nikto": ["-H"], "semgrep": ["scan", "--help"], "sqlmap": ["-hh"], "wpscan": ["--hh"]}
# Opções que existem, mas a ajuda não mostra. Conferidas no código da versão do Kali em dezembro de 2026.
SEM_AJUDA = {
    "amass enum": {"-d", "-active", "-brute", "-asn"},  # liga um serviço, que exige rede, antes da ajuda
    "masscan": {"--top-ports"},
    "nikto": {"-h"},  # abreviação de -host
    "vol": {"--pid", "--dump"},  # opções do plugin windows.pslist, que tem ajuda própria
}


def linhas(texto: str) -> list[str]:
    todas = (l.strip() for _, bloco in BLOCO.findall(texto) for l in bloco.splitlines())
    return list(dict.fromkeys(l for l in todas if l and not l.startswith("#")))


def programas(linha: str) -> list[tuple[str, str, list[str]]]:
    """Separa a linha em (programa, subcomando, opções), sem redirecionamentos nem comandos do sistema."""
    lexico = shlex.shlex(MARCADOR.sub("X", linha), posix=True, punctuation_chars="|;&<>")
    lexico.whitespace_split = True
    comandos, pular = [[]], False
    for t in lexico:
        if re.fullmatch(r"[|;&]+", t):
            comandos.append([])
        elif re.fullmatch(r"[<>]+", t):
            pular = True
        elif pular:
            pular = False
        else:
            comandos[-1].append(t)
    achados = []
    for c in comandos:
        while c and c[0] in PREFIXOS:
            achados.append((c.pop(0), "", []))
        if not c or c[0] == "X" or c[0] in SISTEMA | FORA_DO_KALI or c[0].startswith("./"):
            continue
        sub = c[1] if c[0] in SUBCOMANDOS and len(c) > 1 and not c[1].startswith("-") else ""
        achados.append((c[0], sub, [t.partition("=")[0] for t in c[1:] if re.match(r"--?\w", t)]))
    return [a for a in achados if a[0] != "sudo"]


def citada(opcao: str, ajuda: str) -> bool:
    formas = {opcao}
    if m := re.match(r"(-[A-Za-z])[\dX-]", opcao):  # valor colado, como em -p22 e -p-
        formas.add(m.group(1))
    return any(re.search(rf"(?<![\w-]){re.escape(f)}(?![\w-])", ajuda) for f in formas)


def rodar(comando: list[str]) -> str:
    ambiente = {**os.environ, "COLUMNS": "200", "LC_ALL": "C.UTF-8", "MANPAGER": "cat", "NO_COLOR": "1", "TERM": "dumb"}
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as pasta:
        try:
            r = subprocess.run(comando, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                               timeout=60, cwd=pasta, env=ambiente)
            saida = r.stdout
        except subprocess.TimeoutExpired as e:
            saida = e.stdout or b""
        except OSError:
            return ""
    texto = re.sub(r"\x1b\[[\d;]*m", "", saida.decode("utf-8", "replace"))
    return texto.replace("\u2010", "-").replace("\u2212", "-")


def ajuda_de(programa: str, sub: str) -> str:
    sub = [sub] if sub else []
    base = [BINARIO.get(programa, programa), *sub]
    pedidos = [[*base, "--help"], [*base, "-h"], ["man", "-".join([programa, *sub])], ["man", programa]]
    if programa in AJUDA:
        pedidos.append([programa, *AJUDA[programa]])
    return "\n".join(rodar(p) for p in pedidos).replace("--[no-]", "--")


def pacotes(fichas: list[dict]) -> tuple[list[str], list[str]]:
    no_kali = " ".join(f["rapida"]["No Kali"] for f in fichas)
    apt = re.findall(r"pacote `([a-z0-9][a-z0-9.+-]+)`", no_kali)
    for extras in re.findall(r"(?m)^ *sudo apt install -y ([a-z0-9 .+-]+)$", "\n".join(f["texto"] for f in fichas)):
        apt += extras.split()
    return list(dict.fromkeys(apt)), re.findall(r"`pipx install ([a-z0-9-]+)`", no_kali)


def instalado(pacote: str) -> bool:
    return "\nStatus: install ok installed" in rodar(["dpkg", "-s", pacote])


def conferir(fichas: list[dict], existe=shutil.which, ajuda=ajuda_de, tem_pacote=instalado) -> str:
    usos = [(f, l, p) for f in fichas for l in linhas(f["texto"]) for p in programas(l)]
    todos = {p for _, _, (p, _, _) in usos}
    faltam = {p for p in todos if not existe(p)}
    if len(faltam) * 2 > len(todos):
        raise RuntimeError(f"{len(faltam)} de {len(todos)} programas faltam; a instalação falhou, nada a concluir")
    consultas = sorted({(p, s) for _, _, (p, s, o) in usos if (o or s) and p not in faltam})
    with ThreadPoolExecutor(4) as executor:
        textos = dict(zip(consultas, executor.map(lambda c: ajuda(*c), consultas)))

    problemas = [(f, f"pacote `{p}` não existe no Kali", "") for f in fichas for p in pacotes([f])[0] if not tem_pacote(p)]
    for f, linha, (p, s, opcoes) in usos:
        if p in faltam:
            problemas.append((f, f"programa `{p}` não encontrado", linha))
        else:
            problemas += [(f, f"`{o}` não aparece na ajuda de `{f'{p} {s}'.strip()}`", linha)
                          for o in opcoes if o not in SEM_AJUDA.get(f"{p} {s}".strip(), ()) and not citada(o, textos[p, s])]
    conferidas = len({(f["id"], l) for f, l, _ in usos})
    print(f"{conferidas} comandos de {len({f['id'] for f, _, _ in usos})} fichas, {len(todos)} programas, "
          f"{len(problemas)} problema(s)", file=sys.stderr)
    if not problemas:
        return ""
    corpo = f"{len(problemas)} problema(s) em {conferidas} comandos conferidos no Kali atual.\n\n"
    corpo += "| Ferramenta | Problema | Comando | Arquivo |\n| --- | --- | --- | --- |\n"
    for f, problema, linha in problemas:
        comando = f"`{linha}`".replace("|", "\\|") if linha else ""
        corpo += f"| {f['nome']} | {problema} | {comando} | `docs/{f['arquivo']}` |\n"
    return corpo + "\nEsta issue é atualizada toda semana por `scripts/confere_comandos.py` e fechada quando tudo existir.\n"


def main(argv: list[str]) -> None:
    pastas = [a for a in argv if a != "--pacotes"]
    fichas = ler_fichas(pathlib.Path(pastas[0] if pastas else "docs"))
    if "--pacotes" in argv:
        print("\n".join(" ".join(p) for p in pacotes(fichas)))
    else:
        print(conferir(fichas), end="")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
