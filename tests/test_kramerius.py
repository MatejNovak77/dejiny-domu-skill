"""Testy kramerius.py: autoři z MODS a konec ochrany díla, překlad dotazu pro ČDK. Bez internetu."""
import os, sys, time, unittest

TOOLS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "skills", "dejiny-domu", "tools")
sys.path.insert(0, TOOLS)
import kramerius  # noqa: E402

# zkrácené MODS plánu Olomouce 1946 z ČDK (VKOL, 10. 11. 2026)
MODS = """<modsCollection xmlns="http://www.loc.gov/mods/v3"><mods>
<name type="personal"><namePart>Dubový, Ladislav</namePart><role><roleTerm type="code">aut</roleTerm></role></name>
<name type="personal"><namePart>Promberger, Romuald</namePart><namePart type="date">1893-1974</namePart></name>
<originInfo><dateIssued>[1946]</dateIssued></originInfo></mods></modsCollection>"""


class AutoriTest(unittest.TestCase):

    def test_autori_z_mods(self):
        autori, vydano = kramerius.autori_z_mods(MODS)
        self.assertEqual(autori, [("Dubový, Ladislav", "", "aut"), ("Promberger, Romuald", "1893-1974", "")])
        self.assertEqual(vydano, "[1946]")

    def test_rok_umrti(self):
        self.assertEqual(kramerius.rok_umrti("1843-1903"), 1903)
        self.assertIsNone(kramerius.rok_umrti("1907-"))
        self.assertIsNone(kramerius.rok_umrti(""))
        self.assertEqual(kramerius.rok_umrti("zemř. 1932"), 1932)

    def test_konec_ochrany(self):
        self.assertEqual(kramerius.konec_ochrany([("Sitte", "1843-1903", "")], "1899")[0], 1974)
        rok, proc = kramerius.konec_ochrany(*kramerius.autori_z_mods(MODS))   # † 1974 = chráněné i bez dat kresliče
        self.assertEqual(rok, 2045)
        self.assertIn("chybí", proc)
        self.assertIsNone(kramerius.konec_ochrany([("A", "", ""), ("B", "1800-1850", "")], None)[0])
        self.assertEqual(kramerius.konec_ochrany([], "1890")[0], 1961)   # anonymní: od zveřejnění

    def test_cdk_dotaz(self):
        self.assertEqual(kramerius.cdk_dotaz('text_ocr:"Ostružnická 7" AND datum_begin:[1900 TO 1940] AND dostupnost:public'),
                         'text_ocr:"Ostružnická 7" AND date_range_start.year:[1900 TO 1940] AND accessibility:public')

    def test_nk_dotaz_bere_i_rok_periodik(self):   # stránky periodik mají v NK datum_begin 0
        self.assertEqual(kramerius.nk_dotaz("text_ocr:Saubernitz AND datum_begin:[1850 TO 1945]"),
                         "text_ocr:Saubernitz AND (datum_begin:[1850 TO 1945] OR rok:[1850 TO 1945])")
        self.assertEqual(kramerius.nk_dotaz("datum_begin:1911"), "(datum_begin:1911 OR rok:1911)")
        self.assertEqual(kramerius.nk_dotaz("text_ocr:Saubernitz~1"), "text_ocr:Saubernitz~1")

    def test_adresa_textu(self):   # stránka i v NK → z NK přímo, ČDK by řídila přístup kopií MZK (403)
        pid = "uuid:46a59f60-b54f-4e45-a437-1e97a96ee41b"
        self.assertEqual(kramerius.adresa_textu(pid, ["mzk", "nkp"]),
                         f"https://kramerius5.nkp.cz/search/api/v5.0/item/{pid}/streams/TEXT_OCR")
        self.assertEqual(kramerius.adresa_textu(pid, ["vkol"]),
                         f"https://api.ceskadigitalniknihovna.cz/search/api/client/v7.0/items/{pid}/ocr/text")


if __name__ == "__main__":
    unittest.main()
