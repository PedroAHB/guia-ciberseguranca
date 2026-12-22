"""Testes de confere_comandos.py, sem Kali. Uso: python -m unittest discover scripts"""
import contextlib
import io
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from confere_comandos import citada, conferir, linhas, pacotes, programas
from gera_paginas import ler_fichas

FICHAS = ler_fichas(pathlib.Path(__file__).parent.parent / "docs")
TODAS_AS_OPCOES = " ".join(o for f in FICHAS for l in linhas(f["texto"]) for p in programas(l) for o in p[2])


class ConfereComandos(unittest.TestCase):
    def conferir(self, existe=lambda p: True, ajuda=lambda p, s: TODAS_AS_OPCOES, tem_pacote=lambda p: True):
        with contextlib.redirect_stderr(io.StringIO()):
            return conferir(FICHAS, existe, ajuda, tem_pacote)

    def test_separa_programa_subcomando_e_opcoes(self):
        for linha, esperado in [
            ("sudo nmap -sS -p- <alvo> -oA <arquivo>", [("nmap", "", ["-sS", "-p-", "-oA"])]),
            ("proxychains nmap -sT <rede>", [("proxychains", "", []), ("nmap", "", ["-sT"])]),
            ("crunch 6 8 abc | hashcat -m <modo> <hashes>", [("crunch", "", []), ("hashcat", "", ["-m"])]),
            ("trivy image --exit-code 1 <imagem:tag>", [("trivy", "image", ["--exit-code"])]),
            ("sslyze --json_out=<r.json> <servidor>:<porta>", [("sslyze", "", ["--json_out"])]),
            ("socat - TCP:<alvo>:<porta>", [("socat", "", [])]),
            ('hydra <alvo> http-post-form "/l:u=^USER^&s=^PASS^:F=-x"', [("hydra", "", [])]),
            ("ssh2john <chave> > <arquivo>", [("ssh2john", "", [])]),
            ("sudo apt install -y zaproxy", []),
            ("proxychains <comando>", [("proxychains", "", [])]),
        ]:
            self.assertEqual(programas(linha), esperado, linha)

    def test_opcao_precisa_aparecer_inteira(self):
        for opcao, ajuda in [("-p22,3389", "-p <ports>"), ("-p-", "-p <port ranges>"), ("--dbs", "  --dbs   Enumerate"), ("-u", "-u URL, --url=URL")]:
            self.assertTrue(citada(opcao, ajuda), opcao)
        for opcao, ajuda in [("--db", "--dbs"), ("-names", "-n"), ("-s", "--s -sV"), ("--web", "web interface")]:
            self.assertFalse(citada(opcao, ajuda), opcao)

    def test_tudo_existente_nao_gera_issue(self):
        self.assertEqual(self.conferir(), "")

    def test_lista_programa_opcao_e_pacote_que_sumiram(self):
        corpo = self.conferir(lambda p: p != "cewl", lambda p, s: "" if p in {"legion", "nikto"} else TODAS_AS_OPCOES, lambda p: p != "mimikatz")
        self.assertIn("| CeWL | programa `cewl` não encontrado |", corpo)
        self.assertIn("| Legion | `--web` não aparece na ajuda de `legion` |", corpo)
        self.assertIn("| Mimikatz | pacote `mimikatz` não existe no Kali |", corpo)
        self.assertIn("| Nikto | `-Tuning` não aparece", corpo)
        self.assertNotIn("| Nikto | `-h` ", corpo)  # está em SEM_AJUDA
        self.assertNotIn("| Nmap |", corpo)

    def test_instalacao_que_falhou_nao_vira_issue(self):
        with self.assertRaises(RuntimeError):
            self.conferir(existe=lambda p: False)

    def test_toda_ficha_tem_pacote_menos_o_nessus(self):
        self.assertEqual([f["nome"] for f in FICHAS if not any(pacotes([f]))], ["Nessus"])


if __name__ == "__main__":
    unittest.main()
