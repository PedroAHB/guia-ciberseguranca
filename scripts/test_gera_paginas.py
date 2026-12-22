"""Testes de gera_paginas.py sobre uma cópia do conteúdo real. Uso: python -m unittest discover scripts"""
import contextlib
import io
import json
import pathlib
import re
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from gera_paginas import main

DOCS = pathlib.Path(__file__).parent.parent / "docs"
CAP = "08-criptoanalise-senhas.md"


class GeraPaginas(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.addCleanup(self.pasta.cleanup)
        self.docs = pathlib.Path(self.pasta.name)
        for arquivo in DOCS.glob("*.md"):
            shutil.copy(arquivo, self.docs)

    def ler(self, nome):
        return (self.docs / nome).read_text(encoding="utf-8")

    def editar(self, nome, antigo, novo):
        texto = self.ler(nome)
        self.assertIn(antigo, texto)
        (self.docs / nome).write_text(texto.replace(antigo, novo, 1), encoding="utf-8")

    def rodar(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as saida:
            codigo = main([*args, str(self.docs)])
        return codigo, saida.getvalue()

    def test_mudanca_na_ficha_chega_a_todas_as_paginas_e_estabiliza(self):
        self.editar(CAP, "**Para que serve:** Gerar listas de palavras com tamanho", "**Para que serve:** Criar listas com tamanho")
        self.assertEqual(self.rodar("--check")[0], 1)
        self.assertEqual(self.rodar()[0], 0)
        self.assertIn("(#83-crunch) | Criar listas com tamanho", self.ler(CAP))
        self.assertIn("| Criar listas com tamanho", self.ler("indice-ferramentas.md"))
        self.assertEqual(self.rodar("--check")[0], 0)

    def test_ferramenta_nova_entra_em_tudo(self):
        antes = self.ler("index.md").count("\n    [")
        inicio = self.ler(CAP).index("## 8.4 CeWL")
        nova = self.ler(CAP)[inicio:].replace("8.4 CeWL", "8.5 Nova").replace("#84-cewl", "#85-nova")
        (self.docs / CAP).write_text(self.ler(CAP) + "\n" + nova, encoding="utf-8")
        self.assertEqual(self.rodar()[0], 0)
        self.assertIn("| [Nova](#85-nova) |", self.ler(CAP))
        self.assertIn(f"| [Nova]({CAP}#85-nova) |", self.ler("indice-ferramentas.md"))
        self.assertEqual(self.ler("index.md").count("\n    ["), antes + 1)
        self.assertIn(f"[Nova]({CAP}#85-nova)\n", self.ler("index.md"))

    def test_ferramenta_que_vira_avulsa_ganha_asterisco_e_lista(self):
        self.editar(CAP, "| No Kali | Já vem instalada (pacote `crunch`) |", "| No Kali | Instalação avulsa (pacote `crunch`) |")
        self.editar(CAP, '!!! warning "Projeto sem', '!!! info "Instalação avulsa: não vem por padrão no Kali"\n\n    1. Instale.\n\n!!! warning "Projeto sem')
        self.assertEqual(self.rodar()[0], 0)
        self.assertIn(f"[Crunch]({CAP}#83-crunch)\\* ·", self.ler("index.md"))
        self.assertIn(f"| [Crunch]({CAP}#83-crunch) | 8 | Repositório do Kali (`apt`) |", self.ler("index.md"))
        self.assertIn("| [Instalação avulsa](#83-crunch) |", self.ler(CAP))

    def test_marca_apagada_falha_sem_gravar(self):
        self.editar("index.md", "<!-- gerado: cartão 08 -->", "")
        self.editar(CAP, "**Para que serve:** Gerar listas", "**Para que serve:** Criar listas")
        antes = {a.name: a.read_bytes() for a in self.docs.iterdir()}
        codigo, saida = self.rodar()
        self.assertEqual(codigo, 1)
        self.assertIn("cartão", saida)
        self.assertEqual(antes, {a.name: a.read_bytes() for a in self.docs.iterdir()})

    def test_ficha_fora_do_formato_falha_em_vez_de_sumir(self):
        self.editar(CAP, "\n| Destaca-se em |", "\n| Destaque |")
        codigo, saida = self.rodar()
        self.assertEqual(codigo, 1)
        self.assertIn("8.1 Hashcat", saida)

    def test_catalogo_acompanha_as_fichas_sem_markdown(self):
        self.assertEqual(self.rodar()[0], 0)
        dados = json.loads(self.ler("catalogo.json"))
        self.assertEqual(dados["total"], len(dados["ferramentas"]))
        self.assertEqual(len({f["id"] for f in dados["ferramentas"]}), dados["total"])
        self.assertFalse([v for f in dados["ferramentas"] for v in f.values() if isinstance(v, str) and re.search(r"[*`\\<]|\]\(", v)])
        crunch = next(f for f in dados["ferramentas"] if f["nome"] == "Crunch")
        self.assertTrue(crunch["pagina"].endswith("/08-criptoanalise-senhas/#83-crunch"))
        self.assertEqual((crunch["capitulo"], crunch["vem_no_kali"]), (8, True))
        self.assertEqual(crunch["instalacao_no_kali"], "Já vem instalada (pacote crunch)")
        self.assertEqual(crunch["etiquetas"], ["senhas", "terminal"])
        self.assertIn(f"**Escolha quando:** {crunch['escolha_quando']}", self.ler(CAP))
        self.editar(CAP, "**Para que serve:** Gerar listas", "**Para que serve:** Criar listas")
        self.assertIn("desatualizado: catalogo.json", self.rodar("--check")[1])


if __name__ == "__main__":
    unittest.main()
