"""Testes de confere_versoes.py, sem rede. Uso: python -m unittest discover scripts"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from confere_versoes import IGNORADAS, conferir, fonte, mais_nova
from gera_paginas import ler_fichas

FICHAS = ler_fichas(pathlib.Path(__file__).parent.parent / "docs")


class ConfereVersoes(unittest.TestCase):
    def test_compara_os_formatos_usados_no_guia(self):
        for atual, nova in [("v1.9.9", "1.10.0"), ("v12.2", "Ghidra_12.2.1_build"), ("v0.13.1", "impacket_0_14_0"),
                            ("2025-09-R1", "2026.10.R1"), ("GVM v26.43", "v26.48.0"), ("v4.23.1 (Kali: v2.24)", "autopsy-4.23.2")]:
            self.assertTrue(mais_nova(atual, nova), (atual, nova))
        for atual, nova in [("v2.2.0", "2.2.0-20220919"), ("v1.9.0-Jumbo-1", "1.9.0"), ("2026-10-R1", "2026_10_R1"),
                            ("v7.993", "7.993.0"), ("v3.0.0", "2.8.2"), ("v4.0", "v4.0")]:
            self.assertFalse(mais_nova(atual, nova), (atual, nova))

    def test_toda_ficha_tem_fonte(self):
        for f in FICHAS:
            if f["nome"] not in IGNORADAS:
                self.assertRegex(fonte(f), r"^(repology:[\w-]+|[\w.-]+/[\w.-]+)$")

    def test_tudo_em_dia_nao_gera_issue(self):
        self.assertEqual(conferir(FICHAS, lambda origem: "0"), "")

    def test_lista_so_o_que_venceu_e_o_que_nao_deu_para_conferir(self):
        def buscar(origem):
            if origem == "ffuf/ffuf":
                raise OSError
            return "999.0" if origem == "repology:nmap" else "0"
        corpo = conferir(FICHAS, buscar)
        self.assertEqual(corpo.count("[versões]"), 1)
        self.assertIn("| Nmap |", corpo)
        self.assertIn("Não foi possível conferir: ffuf.", corpo)

    def test_queda_geral_da_rede_falha_em_vez_de_fechar_a_issue(self):
        def buscar(origem):
            raise OSError
        with self.assertRaises(RuntimeError):
            conferir(FICHAS, buscar)


if __name__ == "__main__":
    unittest.main()
