"""Testy pribeh_stranka.py: příběh z markdownu jako jedna stránka (poznámky pod čarou, obrázky, odkazy). Bez sítě."""
import os, shutil, subprocess, sys, tempfile, unittest

TESTS = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.join(os.path.dirname(TESTS), "skills", "dejiny-domu")
sys.path.insert(0, os.path.join(SKILL, "tools"))
sys.path.insert(0, TESTS)
import pribeh_stranka as ps  # noqa: E402
from test_nastroje import JPEG  # noqa: E402

PRIBEH = """---
title: Příběh čp. 12
lead: Chalupa u návsi a *tři* rodiny.
obdobi: 1786–dnes
---
<!-- poznámka pro Clauda: na stránku nepatří -->
## Novákovi (1786–1870)

Josef Novák koupil chalupu roku 1820[^kup] za 300 zlatých[^kup]. Žil tu s <b>rodinou</b>[^scit].

![Chalupa kolem roku 1935[^foto]](/img/foto_cp12_1935.jpg)
![Náves na pohlednici](vyrezy/pohlednice.jpg)

> „Joseph Nowak, Bauer“ – zápis v gruntovní knize.

| Rok | Držitel |
|---|---|
| 1820 | Josef Novák |

Víc na [webu obce](https://www.example.cz/obec), [Wikipedii](https://cs.wikipedia.org/wiki/Lhota_(okres_Pelhřimov)) a [stránce domu](/dum/12/), ne [tady](javascript:alert(1)).

[^kup]: [Gruntovní kniha, 1820](/zdroj/lhota_grunt_cp12_1820/) – cena čtená nejistě.
[^scit]: [Sčítání lidu, 1890](/zdroj/lhota_scitani_cp12_1890/)
[^foto]: Rodinné album majitele.
[^nic]: Poznámka, na kterou nic neodkazuje.
"""


class TestPrevod(unittest.TestCase):
    def setUp(self):
        self.obrazky = []
        def obrazek(cesta):
            self.obrazky.append(cesta)
            return None if "chybi" in cesta else "img/" + os.path.basename(cesta)
        self.doc, self.st = ps.stranka(PRIBEH, obrazek, "Dějiny čp. 12")

    def test_hlavicka(self):
        self.assertIn("<title>Příběh čp. 12</title>", self.doc)
        self.assertIn("<h1>Příběh čp. 12</h1>", self.doc)
        self.assertIn("Chalupa u návsi a <em>tři</em> rodiny.", self.doc)
        self.assertIn("Dějiny čp. 12 · 1786–dnes", self.doc)

    def test_poznamky_pod_carou_cislovane_podle_poradi(self):
        self.assertEqual(self.st.poradi, ["kup", "scit", "foto"])
        self.assertIn('href="#pozn-1" id="ref-1-1"', self.doc)
        self.assertIn('href="#pozn-1" id="ref-1-2"', self.doc)   # druhý odkaz na stejnou poznámku
        self.assertIn('<li id="pozn-2">Sčítání lidu, 1890 <a class="zpet" href="#ref-2-1"', self.doc)
        self.assertIn("<h2>Zdroje</h2>", self.doc)
        self.assertEqual(self.st.nepouzite, ["nic"])
        self.assertNotIn("[^", self.doc)

    def test_odkazy_na_web_jen_jako_text(self):
        self.assertNotIn('href="/zdroj/', self.doc)
        self.assertNotIn('href="/dum/', self.doc)
        self.assertIn("stránce domu", self.doc)
        self.assertIn('<a href="https://www.example.cz/obec">webu obce</a>', self.doc)
        self.assertIn('<a href="https://cs.wikipedia.org/wiki/Lhota_(okres_Pelhřimov)">Wikipedii</a>', self.doc)
        self.assertNotIn("javascript:", self.doc)
        self.assertIn("ne tady.</p>", self.doc)

    def test_obrazky_pod_sebou_jako_mrizka(self):
        self.assertEqual(self.obrazky, ["/img/foto_cp12_1935.jpg", "vyrezy/pohlednice.jpg"])
        self.assertIn('<div class="mrizka"><figure><img src="img/foto_cp12_1935.jpg" alt="Chalupa kolem roku 1935"', self.doc)
        self.assertEqual(self.doc.count("<figure>"), 2)

    def test_bez_html_z_textu_a_bez_komentaru(self):
        self.assertIn("&lt;b&gt;rodinou&lt;/b&gt;", self.doc)
        self.assertNotIn("poznámka pro Clauda", self.doc)

    def test_citace_a_tabulka(self):
        self.assertIn("<blockquote><p>„Joseph Nowak, Bauer“", self.doc)
        self.assertIn("<th>Rok</th><th>Držitel</th>", self.doc)
        self.assertIn("<td>Josef Novák</td>", self.doc)

    def test_chybejici_obrazek_vynecha(self):
        doc, _ = ps.stranka("![Nic](vyrezy/chybi.jpg)\n\nText.", lambda c: None)
        self.assertNotIn("<figure>", doc)
        self.assertIn("<p>Text.</p>", doc)


class TestProjekt(unittest.TestCase):
    """Nástroj v projektu ze šablony: jeden soubor s vloženými obrázky i složka s obrázky zvlášť."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="dejiny_test_")
        self.root = os.path.join(self.tmp, "Horni-Lhota-12")
        p = subprocess.run([sys.executable, "-I", os.path.join(SKILL, "tools", "novy_projekt.py"), self.root, "--bez-webu"],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        with open(os.path.join(self.root, "data", "pribeh.md"), "w", encoding="utf-8") as f:
            f.write(PRIBEH)
        with open(os.path.join(self.root, "vyrezy", "foto_cp12_1935.jpg"), "wb") as f:
            f.write(JPEG)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def spust(self, *args):
        return subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(self.root, "tools", "pribeh_stranka.py"), *args],
                              cwd=self.root, capture_output=True, text=True, encoding="utf-8")

    def test_jeden_soubor(self):
        p = self.spust()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        with open(os.path.join(self.root, "vystup", "pribeh.html"), encoding="utf-8") as f:
            doc = f.read()
        self.assertIn('src="data:image/', doc)
        self.assertIn("vyrezy/pohlednice.jpg v projektu není", p.stdout)
        self.assertIn("[^nic] má text", p.stdout)
        with open(os.path.join(self.root, "vystup", ".gitignore"), encoding="utf-8") as f:
            self.assertEqual(f.read(), "*\n")

    def test_slozka(self):
        p = self.spust("--slozka")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertTrue(os.path.isfile(os.path.join(self.root, "vystup", "pribeh", "index.html")))
        self.assertTrue(os.path.isfile(os.path.join(self.root, "vystup", "pribeh", "img", "foto_cp12_1935.jpg")))

    def test_obrazek_bez_souhlasu_archivu_varuje(self):
        with open(os.path.join(self.root, "data", "zaznamy.json"), "w", encoding="utf-8") as f:
            f.write('[{"klic": "foto_cp12_1935", "odkaz": "https://digi.ceskearchivy.cz/1/2"}]')
        p = self.spust("--slozka")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("obrázek foto_cp12_1935 – SOA Třeboň", p.stdout)
        self.assertIn("jen rodině, ne na veřejný web", p.stdout)

    def test_chybejici_pribeh(self):
        p = self.spust("statek")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Chybí data/pribeh_statek.md", p.stderr)

    def test_obrazek_jen_z_projektu(self):
        ps_root = ps.ROOT
        try:
            ps.ROOT = self.root
            self.assertTrue(ps.soubor_obrazku("/img/foto_cp12_1935.jpg").endswith(os.path.join("vyrezy", "foto_cp12_1935.jpg")))
            self.assertIsNone(ps.soubor_obrazku("../../etc/passwd"))
            self.assertIsNone(ps.soubor_obrazku("vyrezy/neni.jpg"))
        finally:
            ps.ROOT = ps_root


if __name__ == "__main__":
    unittest.main()
