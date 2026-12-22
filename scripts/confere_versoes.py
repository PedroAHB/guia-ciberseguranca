"""Compara a versão de cada ficha com a mais nova publicada e escreve o corpo da issue em Markdown.

Uso: python scripts/confere_versoes.py [pasta_docs]   (GH_TOKEN opcional, para o limite da API do GitHub)

A fonte é o repositório do GitHub em "Site oficial". Para as demais ferramentas, veja FONTES.
Sai vazio se tudo estiver em dia, e com erro se a maior parte das fontes falhar.
"""
import itertools
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from gera_paginas import ler_fichas

# Ferramentas cujo "Site oficial" não é o GitHub, ou que lá não marcam a versão mais nova como release.
# "repology:X" consulta repology.org, que reúne as versões publicadas por centenas de distribuições.
FONTES = {
    "Aircrack-ng": "aircrack-ng/aircrack-ng",
    "Amass": "owasp-amass/amass",
    "Autopsy": "sleuthkit/autopsy",
    "Burp Suite": "repology:burpsuite",
    "CeWL": "digininja/CeWL",
    "Checkov": "bridgecrewio/checkov",
    "Hashcat": "hashcat/hashcat",
    "John the Ripper": "repology:john",
    "Kismet": "repology:kismet",
    "Maltego": "repology:maltego",
    "Metasploit Framework": "repology:metasploit",
    "Nessus": "repology:nessus",
    "Nmap": "repology:nmap",
    "Nuclei": "projectdiscovery/nuclei",
    "OpenVAS/GVM": "greenbone/gvmd",
    "Radare2": "radareorg/radare2",
    "SQLmap": "repology:sqlmap",
    "Semgrep": "semgrep/semgrep",
    "Trivy": "aquasecurity/trivy",
    "WPScan": "wpscanteam/wpscan",
    "Wireshark": "repology:wireshark",
    "ZAP": "zaproxy/zaproxy",
    "mitmproxy": "mitmproxy/mitmproxy",
    "socat": "repology:socat",
}
# Sem conferência: as duas primeiras publicam quase todo dia; o Crunch não tem versão nova desde 2014.
IGNORADAS = {"SearchSploit", "PEASS-ng", "Crunch"}
VERSAO = re.compile(r"20\d\d[-._]\d+[-._]R\d+|\d+(?:[._]\d+)*")


def fonte(ficha: dict) -> str:
    if ficha["nome"] in FONTES:
        return FONTES[ficha["nome"]]
    m = re.search(r"\(https://github\.com/([\w.-]+/[\w.-]+)", ficha["rapida"]["Site oficial"])
    if not m:
        raise KeyError(f"{ficha['nome']}: sem fonte de versão; acrescente em FONTES ou IGNORADAS")
    return m.group(1)


def numero(versao: str) -> list[int]:
    m = VERSAO.search(versao)
    return [int(n) for n in re.findall(r"\d+", m.group(0))] if m else []


def mais_nova(atual: str, publicada: str) -> bool:
    pares = list(itertools.zip_longest(numero(atual), numero(publicada), fillvalue=0))
    return [b for _, b in pares] > [a for a, _ in pares]


def ler_json(url: str):
    cabecalho = {"User-Agent": "confere-versoes/1.0"}
    if url.startswith("https://api.github.com/") and os.environ.get("GH_TOKEN"):
        cabecalho["Authorization"] = f"Bearer {os.environ['GH_TOKEN']}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=cabecalho), timeout=30) as resposta:
        return json.load(resposta)


def publicada(origem: str) -> str:
    """Devolve só o trecho numérico da versão: o texto vem de terceiros e vai para uma issue."""
    if origem.startswith("repology:"):
        time.sleep(1)  # o Repology pede no máximo uma consulta por segundo
        pacotes = ler_json(f"https://repology.org/api/v1/project/{origem.removeprefix('repology:')}")
        versoes = [p["version"] for p in pacotes if p["status"] == "newest"]
    else:
        try:
            versoes = [ler_json(f"https://api.github.com/repos/{origem}/releases/latest")["tag_name"]]
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            tags = [t["name"] for t in ler_json(f"https://api.github.com/repos/{origem}/tags?per_page=100")]
            versoes = [t for t in tags if re.fullmatch(r"v?\d+(\.\d+)+", t)]
    return VERSAO.search(max(versoes, key=numero)).group(0)


def conferir(fichas: list[dict], buscar=publicada) -> str:
    alvos = [(f, fonte(f)) for f in fichas if f["nome"] not in IGNORADAS]

    def tentar(alvo):
        try:
            return buscar(alvo[1])
        except (OSError, ValueError, KeyError, AttributeError):  # rede, lista vazia ou resposta inesperada
            return None

    rapidas = [a for a in alvos if not a[1].startswith("repology:")]
    lentas = [a for a in alvos if a[1].startswith("repology:")]
    with ThreadPoolExecutor(8) as executor:
        resultados = list(zip(rapidas, executor.map(tentar, rapidas))) + [(a, tentar(a)) for a in lentas]
    falhas = sorted(f["nome"] for (f, _), v in resultados if v is None)
    if len(falhas) * 2 > len(alvos):
        raise RuntimeError(f"{len(falhas)} de {len(alvos)} fontes falharam; nada a concluir")

    linhas = []
    for (f, origem), nova in sorted(resultados, key=lambda r: (r[0][0]["capitulo"], r[0][0]["id"])):
        if nova and mais_nova(f["versao"], nova):
            projeto = origem.removeprefix("repology:")
            url = f"https://github.com/{origem}/releases" if projeto == origem else f"https://repology.org/project/{projeto}/versions"
            linhas.append(f"| {f['nome']} | {f['versao']} | {nova} | [versões]({url}) | `docs/{f['arquivo']}` |\n")
    if not linhas and not falhas:
        return ""
    corpo = f"{len(linhas)} de {len(alvos)} ferramentas conferidas têm versão mais nova que a da ficha.\n\n"
    if linhas:
        corpo += "| Ferramenta | No guia | Publicada | Fonte | Arquivo |\n| --- | --- | --- | --- | --- |\n" + "".join(linhas)
        corpo += "\nAntes de trocar a versão, confira se os comandos da ficha ainda valem. Depois, atualize `revisado` no capítulo.\n"
    if falhas:
        corpo += f"\nNão foi possível conferir: {', '.join(falhas)}.\n"
    return corpo + "\nEsta issue é atualizada toda semana por `scripts/confere_versoes.py` e fechada quando tudo estiver em dia.\n"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print(conferir(ler_fichas(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "docs"))), end="")
