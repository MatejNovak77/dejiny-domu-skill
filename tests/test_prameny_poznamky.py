"""export_web.prameny_do_poznamek: odkaz na pramen za větou → poznámka pod čarou, odkaz uprostřed věty zůstane."""
import ast, os, re, unittest

# export_web.py se při importu hned ptá na složku projektu, proto jen ty dvě definice ze zdrojáku.
ZDROJ = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "skills", "dejiny-domu", "tools", "export_web.py")
_strom = ast.parse(open(ZDROJ, encoding="utf-8").read())
_uzly = [n for n in _strom.body if (isinstance(n, ast.FunctionDef) and n.name == "prameny_do_poznamek")
         or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "ODKAZ_NA_PRAMEN" for t in n.targets))]
_ns = {"re": re}
exec(compile(ast.Module(body=_uzly, type_ignores=[]), ZDROJ, "exec"), _ns)
f = _ns["prameny_do_poznamek"]


class PramenyDoPoznamek(unittest.TestCase):
    def test_odkaz_za_vetou(self):
        out = f("Ves vyhořela. [Noviny](/zdroj/pozar/) Pak ji obnovili. [Kniha](https://ndk.cz/x)\n")
        self.assertIn("Ves vyhořela.[^pramen-1] Pak ji obnovili.[^pramen-2]", out)
        self.assertIn("[^pramen-1]: [Noviny](/zdroj/pozar/)", out)
        self.assertIn("[^pramen-2]: [Kniha](https://ndk.cz/x)", out)

    def test_vic_pramenu_za_sebou_bez_oddelovace(self):
        out = f("Text. [A](/zdroj/a/) · [B](/zdroj/b/)\n")
        self.assertIn("Text.[^pramen-1][^pramen-2]", out)

    def test_uprostred_vety_a_stranky_webu_zustanou(self):
        md = "Podle [zápisu](/zdroj/a/) z roku 1900 stál [dům čp. 3](/dum/3/). [Celý příběh →](/pribehy/obec/)\n"
        self.assertEqual(f(md), md)

    def test_poznamky_nadpisy_a_obrazky_se_nemeni(self):
        md = "---\ntitle: X\n---\n# Nadpis [A](/zdroj/a/)\nText.[^1]\n\n[^1]: [Mapa](/zdroj/m/)\n![obr](https://x/y.jpg)\n"
        self.assertEqual(f(md), md)


if __name__ == "__main__":
    unittest.main()
