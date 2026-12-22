import unittest

from gera_pdf import adaptar

SITE = "https://exemplo.test/guia/"


class Adaptar(unittest.TestCase):
    def test_enderecos_viram_ancoras_do_documento_unico(self):
        html = (
            '<h2 id="21-nmap">Nmap</h2><a href="#21-nmap">1</a><a href="../01-osint/#13-amass">2</a><a href="../01-osint/">3</a>'
            '<a href="..">4</a><a href="../comparar/">5</a><a href="https://nmap.org/">6</a><img src="../assets/a.png">'
            '<details class="info"><code>id="x" &lt;a href="y"&gt;</code></details>'
        )
        saida = adaptar(html, "02-redes/", {"", "01-osint/", "02-redes/"}, SITE)
        self.assertEqual(
            saida,
            '<section id="p-02-redes"><h2 id="p-02-redes-21-nmap">Nmap</h2><a href="#p-02-redes-21-nmap">1</a>'
            '<a href="#p-01-osint-13-amass">2</a><a href="#p-01-osint">3</a><a href="#p">4</a>'
            f'<a href="{SITE}comparar/">5</a><a href="https://nmap.org/">6</a><img src="assets/a.png">'
            '<details open class="info"><code>id="x" &lt;a href="y"&gt;</code></details></section>',
        )


if __name__ == "__main__":
    unittest.main()
