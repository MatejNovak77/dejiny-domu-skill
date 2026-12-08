"""Testy kramerius.py: autoři z MODS a konec ochrany díla, překlad dotazu pro ČDK, licence po stránkách. Bez internetu."""
import contextlib, io, json, os, sys, time, unittest, urllib.error, urllib.parse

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


KVK = kramerius.MIMO_CDK["kvkli"][0]
STRANKA = {"pid": "uuid:00000000-0000-0000-0000-000000000001", "root.title": "Reichenberger Zeitung",
           "date.str": "1885", "page.number": "3", "licenses.facet": ["public"]}


class DekodujTest(unittest.TestCase):
    """OCR v UTF-16 se nesmí rozsypat na znaky s mezerami (Paměti žamberské, NK 8. 12. 2026)."""

    def test_utf16_s_bom_i_bez(self):
        t = "Jan Novák, Dlouhá 12, čís. 24"
        for b in (t.encode("utf-16"), t.encode("utf-16-le"), t.encode("utf-16-be"), t.encode("utf-8"),
                  "\ufeff".encode("utf-8") + t.encode("utf-8")):
            self.assertEqual(kramerius.dekoduj(b), t)


class JinaKnihovnaTest(unittest.TestCase):
    """Výpadek ČDK a knihovny mimo ni (KVK Liberec): bez sítě, get() nahrazený."""

    def setUp(self):
        self.puvodni, self.dotazy = kramerius.get, []
        self.addCleanup(setattr, kramerius, "get", self.puvodni)

    def nahrad(self, odpovedi):
        """odpovedi: [(začátek adresy, odpověď nebo HTTP kód)] – první shoda vyhraje."""
        def get(url):
            self.dotazy.append(url)
            for zacatek, o in odpovedi:
                if url.startswith(zacatek):
                    if isinstance(o, int):
                        raise urllib.error.HTTPError(url, o, "x", {}, None)
                    return o if isinstance(o, bytes) else json.dumps(o).encode()
            raise AssertionError(url)
        kramerius.get = get

    def spust(self, f, *a):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            vysledek = f(*a)
        return vysledek, out.getvalue(), err.getvalue()

    def test_knihy_podle_kmene_nazvu(self):   # místní dějiny, které fulltext podle jmen mine
        self.nahrad([(kramerius.CDK, {"response": {"numFound": 1, "docs": [
            {"pid": "uuid:1", "title.search": "Paměti žamberské.", "licenses.facet": ["public"]}]}})])
        ok, out, _ = self.spust(kramerius.knihy, ["Žamber", "senftenb"], "50")
        self.assertTrue(ok)
        self.assertIn("titles.search:žamber* OR titles.search:senftenb*", urllib.parse.unquote_plus(self.dotazy[0]))
        self.assertIn("Paměti žamberské. | uuid:1 | public", out)

    def test_vypadek_cdk_hlasi_neprohledane(self):   # dřív traceback, uživatel nevěděl, co zůstalo neprohledané
        self.nahrad([(kramerius.CDK, 500)])
        ok, _, err = self.spust(kramerius.hledej_jinde, "text_ocr:Gablonz", "5", "vkol")
        self.assertFalse(ok)
        self.assertIn("NEPROHLEDANÉ", err)
        self.assertIn("--knihovna kvkli", err)

    def test_vse_hleda_i_mimo_cdk_pri_vypadku(self):
        self.nahrad([(kramerius.CDK, 500)] + [(api, {"response": {"numFound": 1, "docs": [STRANKA]}})
                                              for api, _ in kramerius.MIMO_CDK.values()])
        ok, out, err = self.spust(kramerius.hledej_jinde, "text_ocr:Gablonz", "5", "vse")
        self.assertFalse(ok)
        self.assertIn(STRANKA["pid"], out)
        self.assertIn("https://kramerius.kvkli.cz/uuid/<pid>", out)
        self.assertIn("NEPROHLEDANÉ", err)

    def test_kvkli_primo_bez_filtru_sbirky(self):
        self.nahrad([(KVK, {"response": {"numFound": 0, "docs": []}})])
        ok, _, _ = self.spust(kramerius.hledej_jinde, "text_ocr:Gablonz", "5", "kvkli")
        self.assertTrue(ok)
        self.assertEqual(len(self.dotazy), 1)
        self.assertNotIn("cdk.collection%3A", self.dotazy[0])

    def test_text_neverejny_v_nk_cte_z_kvk(self):   # stejný pid: NK jen DNNT (403), KVK veřejně
        pid = STRANKA["pid"]
        self.nahrad([(kramerius.CDK, {"response": {"docs": [{"pid": pid, "cdk.collection": ["nkp"]}]}}),
                     (kramerius.NK_API, 403), (KVK + f"items/{pid}/ocr/text", "Gablonz am Neisse".encode())])
        _, out, _ = self.spust(kramerius.text, pid, "Gablonz")
        self.assertIn("1 nálezů", out)

    def test_stranky_verejne_v_neverejne_knize(self):   # kniha bez licence, strany „public“ (KVK Liberec)
        kniha = "uuid:00000000-0000-0000-0000-00000000000a"
        strany = [{"pid": f"uuid:p{i}", "page.number": str(i + 1), "rels_ext_index.sort": i,
                   "own_parent.pid": kniha, "own_parent.title": "Seznam požárů"} for i in (0, 1, 2, 5)]
        pocty = {"response": {"numFound": 6}, "facet_counts": {"facet_queries": {kramerius.VEREJNE: 4, kramerius.DNNT: 0}}}
        self.nahrad([(KVK + "search?q=root.pid%3A%22" + kniha.replace(":", "%3A") + "%22+AND+model%3Apage&rows=0", pocty),
                     (KVK, {"response": {"docs": strany}})])
        kramerius.najdi_pid, puvodni = (lambda pid, fl: (KVK, {"pid": kniha, "root.pid": kniha})), kramerius.najdi_pid
        self.addCleanup(setattr, kramerius, "najdi_pid", puvodni)
        _, out, _ = self.spust(kramerius.stranky, kniha)
        self.assertIn("stran 6: veřejných 4, po přihlášení na ndk.cz (DNNT) 0, jen v knihovně 2", out)
        self.assertIn("Seznam požárů: s. 1–3, 6", out)
        self.assertIn(f"root.pid:\"{kniha}\" AND text_ocr:Slovo' 50 --knihovna kvkli", out)

    def test_rozsahy_dvakrat_naskenovany_dil(self):   # page.index se opakuje, pořadí dává rels_ext_index.sort
        strany = [{"page.number": n, "rels_ext_index.sort": i, "page.index": i % 2 + 1, "own_parent.pid": "d",
                   "own_parent.title": "Kniha"} for i, n in enumerate(["1", "2", "1", "2"])]
        self.assertEqual(kramerius.rozsahy(strany), [("Kniha", [("1", "2")])])

    def test_tituly_po_poctu(self):
        self.nahrad([(kramerius.CDK, {"response": {"numFound": 393}, "facet_counts": {"facet_fields": {"root.title":
                      ["Amtsblatt zur Prager Zeitung", 274, "Prager Zeitung", 96]}}})])
        ok, out, _ = self.spust(kramerius.tituly, "text_ocr:Gablonz", "30")
        self.assertTrue(ok)
        self.assertIn("    274 | Amtsblatt zur Prager Zeitung", out)
        self.assertIn("facet.field=root.title", self.dotazy[0])

    def test_tituly_vypadek_cdk(self):
        self.nahrad([(kramerius.CDK, 500)])
        ok, _, err = self.spust(kramerius.tituly, "text_ocr:Gablonz", "30")
        self.assertFalse(ok)
        self.assertIn("NEPROHLEDANÉ", err)

    def test_trvaly_odkaz(self):
        self.assertEqual(kramerius.trvaly_odkaz(KVK, "uuid:x"), "https://kramerius.kvkli.cz/uuid/uuid:x")
        self.assertEqual(kramerius.trvaly_odkaz(kramerius.CDK, "uuid:x"), "https://www.ceskadigitalniknihovna.cz/uuid/uuid:x")


if __name__ == "__main__":
    unittest.main()
