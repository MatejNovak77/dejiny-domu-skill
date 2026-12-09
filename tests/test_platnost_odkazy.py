"""Jedno pravidlo pro adresy odkazů (platnost.chyba_odkazu, chyba_adresy_menu) – #62 bod 1. Bez internetu.

Tvary, které prohlížeč čte jako cizí server, jsou změřené v Chrome 158 (a.href v dokumentu s <base>): „/\\x“, „\\/x“,
„\\\\x“ a „/<tab|LF|CR>/x“ vedou na x; ostatní řídicí a mezerové znaky uvnitř cesty zůstanou na vlastním webu."""
import os, sys, unittest

TOOLS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "skills", "dejiny-domu", "tools")
sys.path.insert(0, TOOLS)
from platnost import chyba_adresy_menu, chyba_odkazu  # noqa: E402

CIZI = ("//cizi.example/x", " //cizi.example/x", "/\\cizi.example/x", "\\/cizi.example/x", "\\\\cizi.example/x",
        "/\t/cizi.example/x", "/\n/cizi.example/x", "/\r/cizi.example/x", "/\r\n/cizi.example/x")
SKRIPT = ("javascript:alert(1)", "JaVaScRiPt:alert(1)", " javascript:alert(1)", "java\tscript:alert(1)",
          "\x01javascript:alert(1)", "data:text/html,x", "vbscript:x", "mailto:a@b.cz", "cizi.example/x")
DOBRE = ("https://cs.wikipedia.org/wiki/Ml%C3%BDn", "HTTP://example.org/", "/dum/12/", "#kotva",
         "/zajimavosti/#kaple-na-návsi", " /zdroj/lniste_1/ ", "https://example.org/a\\b", "/a\x0b/b", "/\xa0/x")


class Odkazy(unittest.TestCase):

    def test_cizi_server_odmitne_a_rekne_proc(self):
        for u in CIZI:
            c = chyba_odkazu(u)
            self.assertIsNotNone(c, repr(u))
            self.assertIn("cizí server", c, repr(u))

    def test_skript_a_jine_schema_odmitne(self):
        for u in SKRIPT:
            self.assertIsNotNone(chyba_odkazu(u), repr(u))

    def test_web_stranka_a_kotva_projdou(self):
        for u in DOBRE:
            self.assertIsNone(chyba_odkazu(u), repr(u))

    def test_prazdny_odkaz_neni_chyba(self):
        for u in (None, "", "   ", "\t"):
            self.assertIsNone(chyba_odkazu(u), repr(u))

    def test_menu_jen_stranka_webu(self):
        self.assertIsNone(chyba_adresy_menu("/sousede/"))
        self.assertIsNone(chyba_adresy_menu(" /sousede/"))
        for u in ("https://example.org/", "#x", "sousede/", "", None) + CIZI + SKRIPT:
            self.assertIsNotNone(chyba_adresy_menu(u), repr(u))
        self.assertIn("cizí server", chyba_adresy_menu("/\\cizi.example/"))


if __name__ == "__main__":
    unittest.main()
