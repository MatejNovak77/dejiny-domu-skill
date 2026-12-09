"""Testy nástrojů, které sahají na data uživatele: zapis.py, kontrola.py, export_web.py (a novy_projekt.py).

Spuštění z kořene repa:  python3 -m unittest discover tests
Bez sítě a bez závislostí (jen standardní knihovna). Každý test si založí projekt ze šablony skillu v dočasné
složce a pracuje se smyšlenými daty (Horní Lhota).
"""
import json, os, re, shutil, subprocess, sys, tempfile, time, unittest

SKILL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "skills", "dejiny-domu")
# nejmenší platný JPEG (1×1 px) – export ho kopíruje a u fotek čte jeho rozměry
JPEG = bytes.fromhex(
    "ffd8ffe000104a46494600010100000100010000ffdb004300080606070605080707070909080a0c140d0c0b0b0c1912130f141d1a1f1e1d1a1c1c"
    "20242e2720222c231c1c2837292c30313434341f27393d38323c2e333432ffc0000b080001000101011100ffc4001f00000105010101010101000000"
    "00000000000102030405060708090a0bffc400b5100002010303020403050504040000017d01020300041105122131410613516107227114328191a1"
    "082342b1c11552d1f02433627282090a161718191a25262728292a3435363738393a434445464748494a535455565758595a636465666768696a7374"
    "75767778797a838485868788898a92939495969798999aa2a3a4a5a6a7a8a9aab2b3b4b5b6b7b8b9bac2c3c4c5c6c7c8c9cad2d3d4d5d6d7d8d9dae1"
    "e2e3e4e5e6e7e8e9eaf1f2f3f4f5f6f7f8f9faffda0008010100003f00fbd3ffd9")

DOMY = '''
OBEC = dict(nazev="Horní Lhota", jine_nazvy="Ober-Lhotta", obec="Horní Lhota, okres Pelhřimov",
            farnost="Dolní Lhota", panstvi="Kamenice", popis="Ves na kopci.", lat=49.4, lon=15.2)
OBEC_UDALOSTI = [
    dict(rok="1352", text="První zmínka o vsi.", st="lit", zdroj="vlastivěda, s. 12"),
]
D = {
    "12": dict(nazev="U Nováků", druh="chalupa", st="doc", popis="Chalupa u návsi.", lat=49.41, lon=15.21,
               udalosti=[dict(rok="1890", text="Sčítání lidu: 7 osob.", st="doc", r=["lhota_scitani_cp12_1890"])],
               drzitele=[dict(od="1820", do="1850", n="Josef Novák", st="doc", r=["lhota_scitani_cp12_1890"]),
                         dict(od="?", do="1820", n="Jan Novák", st="fam"),
                         dict(od="1786", do="1800", n="Matěj Dvořák", st="lit", zdroj="kronika, s. 3")],
               obyvatele=[dict(n="Josef Novák", y="1795–1860", role="hospodář", st="doc", r=["lhota_scitani_cp12_1890"])]),
}
ISSUES = [("Kdo byl držitel před 1786?", "Otevřené: gruntovní kniha není online.")]
'''

ZAZNAM = {"klic": "lhota_scitani_cp12_1890", "druh": "S", "datum": "1890", "nazev": "Sčítání lidu 1890, čp. 12",
          "shrnuti": "Domácnost Josefa Nováka, 7 osob.", "svazek": "trebon_4250", "snimek": "5",
          "odkaz": "https://digi.ceskearchivy.cz/4250/5"}
SVAZEK = {"archiv": "SOA Třeboň", "portal": "digi.ceskearchivy.cz", "svazek": "Sčítání lidu 1890",
          "popis": "Horní Lhota", "snimku": 40, "url": "https://digi.ceskearchivy.cz/4250"}


class Projekt(unittest.TestCase):
    """Nový projekt ze šablony v dočasné složce; pomocné funkce na spouštění nástrojů a čtení dat."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="dejiny_test_")
        self.root = os.path.join(self.tmp, "Horni-Lhota-12")
        p = subprocess.run([sys.executable, "-I", os.path.join(SKILL, "tools", "novy_projekt.py"), self.root],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def path(self, *p):
        return os.path.join(self.root, *p)

    def nastroj(self, nazev, *args, vstup=None):
        return subprocess.run([sys.executable, "-I", "-X", "utf8", self.path("tools", nazev), *args], cwd=self.root,
                              input=vstup, capture_output=True, text=True, encoding="utf-8")

    def zapis(self, soubor, klic, obj, *volby):
        vstup = self.path("pracovni", "vstup.json")
        with open(vstup, "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False)
        return self.nastroj("zapis.py", soubor, klic, vstup, *volby)

    def text(self, *p):
        with open(self.path(*p), encoding="utf-8", newline="") as f:
            return f.read()

    def data(self, soubor):
        return json.loads(self.text("data", soubor + ".json"))

    def napln(self):
        """Malý úplný projekt: jeden dům, jeden zápis se svazkem, výřezem, rámečkem a přepisem."""
        with open(self.path("data", "domy.py"), "w", encoding="utf-8") as f:
            f.write(DOMY)
        for args in (("zaznamy", ZAZNAM["klic"], ZAZNAM), ("svazky", "trebon_4250", SVAZEK),
                     ("prepisy", ZAZNAM["klic"], {"orig": "Novak Josef", "cs": "Novák Josef"}),
                     ("zvyrazneni", ZAZNAM["klic"], {"boxes": [[0.1, 0.1, 0.9, 0.5]]})):
            p = self.zapis(*args)
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        for d in ("vyrezy", "zdroje"):
            with open(self.path(d, ZAZNAM["klic"] + ".jpg"), "wb") as f:
                f.write(JPEG)


class TestZapis(Projekt):

    def test_pridani_do_prazdneho_seznamu(self):
        p = self.zapis("zaznamy", "a_1", {"druh": "N", "nazev": "Křest Jana Nováka"})
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("přidáno", p.stdout)
        self.assertEqual(self.data("zaznamy"), [{"druh": "N", "nazev": "Křest Jana Nováka", "klic": "a_1"}])

    def test_format_ceske_znaky_a_lf(self):
        self.zapis("zaznamy", "a_1", {"nazev": "Křest Jana Nováka"})
        t = self.text("data", "zaznamy.json")
        self.assertIn("Křest", t)            # ne Ř
        self.assertNotIn("\r\n", t)
        self.assertTrue(t.endswith("\n"))

    def test_nahrazeni_meni_jen_tu_polozku(self):
        self.zapis("zaznamy", "a_1", {"nazev": "první"})
        self.zapis("zaznamy", "a_2", {"nazev": "druhá"})
        pred = self.text("data", "zaznamy.json")
        p = self.zapis("zaznamy", "a_1", {"nazev": "první opravená"})
        self.assertIn("změněno", p.stdout)
        po = self.text("data", "zaznamy.json")
        self.assertEqual([z["nazev"] for z in self.data("zaznamy")], ["první opravená", "druhá"])
        zmenene = [(a, b) for a, b in zip(pred.splitlines(), po.splitlines()) if a != b]
        self.assertEqual(len(pred.splitlines()), len(po.splitlines()))
        self.assertEqual(len(zmenene), 1, zmenene)   # zbytek souboru doslova stejný

    def test_nahrada_bez_pole_nic_nezmeni(self):
        self.zapis("zaznamy", "a_1", {"nazev": "x", "datum": "1890"})
        p = self.zapis("zaznamy", "a_1", {"nazev": "y"})
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("datum", p.stderr)
        self.assertEqual(self.data("zaznamy")[0]["nazev"], "x")

    def test_prepsat_nahradi_celou_polozku(self):
        self.zapis("zaznamy", "a_1", {"nazev": "x", "datum": "1890"})
        self.zapis("zaznamy", "a_1", {"nazev": "y"}, "--prepsat")
        self.assertEqual(self.data("zaznamy")[0], {"nazev": "y", "klic": "a_1"})

    def test_sloucit_a_prepsat_nejdou_spolu(self):
        p = self.zapis("zaznamy", "a_1", {"nazev": "x"}, "--sloucit", "--prepsat")
        self.assertNotEqual(p.returncode, 0)

    def test_sloucit_doplni_pole(self):
        self.zapis("zaznamy", "a_1", {"nazev": "x", "datum": "1890"})
        self.zapis("zaznamy", "a_1", {"shrnuti": "doplněno"}, "--sloucit")
        self.assertEqual(self.data("zaznamy")[0], {"nazev": "x", "datum": "1890", "klic": "a_1", "shrnuti": "doplněno"})

    def test_slovnik_pridani_a_nahrazeni(self):
        self.zapis("svazky", "trebon_1", {"svazek": "A"})
        self.zapis("svazky", "trebon_2", {"svazek": "B"})
        self.zapis("svazky", "trebon_1", {"svazek": "A2"})
        self.assertEqual(self.data("svazky"), {"trebon_1": {"svazek": "A2"}, "trebon_2": {"svazek": "B"}})
        self.assertEqual(list(self.data("svazky")), ["trebon_1", "trebon_2"])   # pořadí zůstane

    def test_web_textova_hodnota_ze_vstupu(self):
        p = self.nastroj("zapis.py", "web", "nazev", "-", vstup='"Dějiny Horní Lhoty"')
        self.assertEqual(p.returncode, 0, p.stderr)
        web = self.data("web")
        self.assertEqual(web["nazev"], "Dějiny Horní Lhoty")
        self.assertIn("prihlaseni", web)   # ostatní nastavení zůstalo

    def test_jinde_nez_web_musi_byt_objekt(self):
        p = self.nastroj("zapis.py", "svazky", "x", "-", vstup='"text"')
        self.assertNotEqual(p.returncode, 0)

    def test_spatny_json_nezmeni_soubor(self):
        self.zapis("zaznamy", "a_1", {"nazev": "x"})
        pred = self.text("data", "zaznamy.json")
        p = self.nastroj("zapis.py", "zaznamy", "a_1", "-", vstup='{"nazev": ')
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("není platný JSON", p.stdout + p.stderr)
        self.assertEqual(self.text("data", "zaznamy.json"), pred)

    def test_rozbity_soubor_dat_neprepise(self):
        with open(self.path("data", "zaznamy.json"), "w", encoding="utf-8") as f:
            f.write('[{"klic": "a_1",')
        p = self.zapis("zaznamy", "a_2", {"nazev": "y"})
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(self.text("data", "zaznamy.json"), '[{"klic": "a_1",')

    def test_klic_nesouhlasi_se_vstupem(self):
        p = self.zapis("zaznamy", "a_1", {"klic": "a_2"})
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(self.data("zaznamy"), [])

    def test_neznamy_soubor(self):
        p = self.zapis("domy", "12", {})
        self.assertNotEqual(p.returncode, 0)

    def test_odmitne_bezet_ze_slozky_skillu(self):
        p = subprocess.run([sys.executable, "-I", os.path.join(SKILL, "tools", "zapis.py"), "svazky", "x", "-"],
                           input="{}", capture_output=True, text=True, encoding="utf-8")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("není složka projektu", p.stdout + p.stderr)
        self.assertFalse(os.path.exists(os.path.join(SKILL, "data")))


class TestSoubeh(Projekt):
    """Souběžní pomocníci: zámek v zapis.py a nástroje, které do data/ zapisují přes něj."""

    def py(self, kod, cekat=True):
        cmd = [sys.executable, "-I", "-X", "utf8", "-c", "import sys; sys.path.insert(0, 'tools')\n" + kod]
        if not cekat:
            return subprocess.Popen(cmd, cwd=self.root, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return subprocess.run(cmd, cwd=self.root, capture_output=True, text=True, encoding="utf-8")

    def test_zapis_pocka_na_zamek_a_cizi_zmenu_neprepise(self):
        drzi = self.py("import zapis, time\nwith zapis.zamek('svazky'):\n    print('mam', flush=True)\n    time.sleep(1)\n"
                       "    zapis.zamek = lambda n: __import__('contextlib').nullcontext()\n"
                       "    zapis.zapis('svazky', 'prvni', {'svazek': 'A'})", cekat=False)
        self.assertEqual(drzi.stdout.readline().strip(), "mam")
        druhy = subprocess.Popen([sys.executable, "-I", self.path("tools", "zapis.py"), "svazky", "druhy", "-"], cwd=self.root,
                                 stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        druhy.stdin.write(b'{"svazek": "B"}')
        druhy.stdin.close()
        time.sleep(0.4)
        self.assertIsNone(druhy.poll(), "zapis.py nečekal na zámek")
        self.assertEqual(drzi.wait(), 0, drzi.stderr.read())
        self.assertEqual(druhy.wait(), 0, druhy.stderr.read())
        self.assertEqual(sorted(self.data("svazky")), ["druhy", "prvni"])

    def test_drzeny_zamek_skonci_hlaskou(self):
        drzi = self.py("import zapis, time\nwith zapis.zamek('svazky'):\n    print('mam', flush=True)\n    time.sleep(5)",
                       cekat=False)
        self.assertEqual(drzi.stdout.readline().strip(), "mam")
        p = self.py("import zapis; zapis.CEKANI_NA_ZAMEK = 0.3; zapis.zapis('svazky', 's1', {})")
        drzi.kill()
        drzi.communicate()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("zapisuje jiný proces", p.stderr)

    def test_denik_cislo_prideli_sam(self):
        log = self.path("data", "research_log.md")
        with open(log, "a", encoding="utf-8") as f:   # ručně dopsaný řádek s vyšším číslem
            f.write("| 7 | 1. 11. 2026 | Matriky | 1800 | křest | nic | M 1 |\n")
        for zdroj in ("Sčítání 1890", "Kronika"):
            p = self.nastroj("zapis.py", "denik", zdroj, "celé", "Novák", "nalezeno a|b", "inv. 1")
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        p = self.nastroj("zapis.py", "denik", "Gruntovnice", "1700–1800", "?", "nic", "GK 1", "--datum", "9. 11. 2026")
        self.assertIn("řádek 10", p.stdout)
        radky = [r for r in self.text("data", "research_log.md").splitlines() if r.startswith("| ") and r[2].isdigit()]
        self.assertEqual([r.split(" | ")[0] for r in radky[-3:]], ["| 8", "| 9", "| 10"])
        self.assertIn("nalezeno a\\|b", radky[-2])
        self.assertTrue(radky[-1].startswith("| 10 | 9. 11. 2026 | Gruntovnice |"))

    def test_denik_bez_sloupce_citace_da_citaci_k_vysledku(self):
        with open(self.path("data", "research_log.md"), "w", encoding="utf-8") as f:
            f.write("| # | datum | zdroj | rozsah | hledáno | výsledek |\n|---|---|---|---|---|---|\n")
        for citace in ("GK 1", "–"):
            p = self.nastroj("zapis.py", "denik", "Gruntovnice", "celá", "Novák", "nic", citace)
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        radky = self.text("data", "research_log.md").splitlines()[-2:]
        self.assertTrue(radky[0].endswith("| Novák | nic (GK 1) |"))
        self.assertTrue(radky[1].endswith("| Novák | nic |"))

    def test_svazek_z_nastroje_necha_ostatni_svazky_doslova(self):
        with open(self.path("data", "svazky.json"), "w", encoding="utf-8") as f:
            f.write('{"rucni": {"svazek": "Gruntovní kniha", "popis": "zapsal uživatel"}}\n')
        p = self.py("import ebadatelna; ebadatelna.zapis_svazek('ebad_1', {'svazek': 'Matrika N 1800–1850'})")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(self.text("data", "svazky.json").startswith('{"rucni": {"svazek": "Gruntovní kniha", "popis": "zapsal uživatel"}'))
        self.assertEqual(self.data("svazky")["ebad_1"], {"svazek": "Matrika N 1800–1850"})

    def test_neplatny_unicode_odmitne_bez_zmeny_souboru(self):
        self.zapis("svazky", "a", {"svazek": "Gruntovní kniha"})
        pred = self.text("data", "svazky.json")
        vstup = self.path("pracovni", "vstup.json")
        with open(vstup, "w", encoding="utf-8") as f:
            f.write('{"svazek": "Grunt\\ud800"}')   # osamělá polovina páru UTF-16
        p = self.nastroj("zapis.py", "svazky", "a", vstup)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("neplatný znak", p.stderr)
        self.assertNotIn("Traceback", p.stderr)
        self.assertEqual(self.text("data", "svazky.json"), pred)

    def test_mista_zapise_jen_zmenene_misto(self):
        self.zapis("mista", "Kaple", {"lat": 49.1, "lon": 15.1, "popis": "barokní"})
        p = self.py("import mista; mista.geocode = lambda q: (49.2, 15.2, 'osm/1')\n"
                    "sys.argv = ['mista.py', 'pridej', 'Mlýn']; mista.main()")
        self.assertEqual(p.returncode, 0, p.stderr)
        d = self.data("mista")
        self.assertEqual(d["Kaple"], {"lat": 49.1, "lon": 15.1, "popis": "barokní"})
        self.assertEqual((d["Mlýn"]["lat"], d["Mlýn"]["osm"]), (49.2, "osm/1"))


class TestKontrola(Projekt):

    def kontrola(self):
        p = self.nastroj("kontrola.py")
        return p.returncode, p.stdout + p.stderr

    def test_prazdna_sablona_bez_chyb(self):
        rc, out = self.kontrola()
        self.assertEqual(rc, 0, out)
        self.assertNotIn("CHYBA", out)

    def test_uplny_projekt_bez_chyb(self):
        self.napln()
        rc, out = self.kontrola()
        self.assertEqual(rc, 0, out)
        self.assertIn("1 domů", out)
        self.assertIn("1 zápisů", out)
        self.assertNotIn(f"zápis {ZAZNAM['klic']}:", out)   # zápis má všechno (výřez, rámeček, přepis, citaci)

    def test_zapis_se_svazkem_bez_cisla_snimku(self):
        self.napln()
        p = self.zapis("zaznamy", ZAZNAM["klic"], {k: v for k, v in ZAZNAM.items() if k != "snimek"}, "--prepsat")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        _, out = self.kontrola()
        self.assertIn(f"zápis {ZAZNAM['klic']}: chybí číslo snímku", out)

    def test_menu_navic_skupina_a_adresa(self):
        navic = [{"url": "/sousede/", "nazev": "Sousedé", "skupina": 1}, {"url": "/kaple/", "nazev": "Kaple", "skupina": 3},
                 {"url": "/mlyn/", "nazev": "Mlýn", "skupina": 0}, {"url": "/pole/", "nazev": "Pole", "skupina": 4},
                 {"url": "/les/", "nazev": "Les", "skupina": "1"}, {"url": "sousede/", "nazev": "Bez lomítka", "skupina": 2},
                 {"url": "/luh/", "skupina": 2}, {"url": "/haj/", "nazev": "Háj", "skupina": True}, None]
        p = self.nastroj("zapis.py", "web", "menu", "-", vstup=json.dumps({"navic": navic}))
        self.assertEqual(p.returncode, 0, p.stderr)
        rc, out = self.kontrola()
        self.assertEqual(rc, 1, out)
        for h in ("menu.navic /mlyn/: skupina", "menu.navic /pole/: skupina", "menu.navic /les/: skupina", "menu.navic /haj/: skupina",
                  "menu.navic Bez lomítka: adresa", "menu.navic /luh/: chybí nazev", "menu.navic None: položka musí být objekt"):
            self.assertIn(h, out)
        self.assertNotIn("menu.navic /sousede/", out)
        self.assertNotIn("menu.navic /kaple/", out)
        p = self.nastroj("zapis.py", "web", "menu", "-", vstup='{"navic": {}}')
        self.assertEqual(p.returncode, 0, p.stderr)
        rc, out = self.kontrola()
        self.assertEqual(rc, 1, out)
        self.assertIn("menu.navic musí být seznam", out)

    def test_odstavec_pribehu_bez_dokladu(self):
        with open(self.path("data", "pribeh_cp12.md"), "w", encoding="utf-8") as f:
            f.write("---\ntitle: Příběh čp. 12\nlead: Roku 1650 …\n---\n## Novákovi (1786–1870)\n\n"
                    "Roku 1786 koupil dům Jan Novák.[^1]\n\nRoku 1801 vyhořel. [Zápis](/zdroj/k1/)\n\n"
                    "V kraji se roku 1805 pěstoval len.\n\nDům stál na kraji vsi.\n\n<!-- roku 1900 -->\n\n"
                    "[^1]: Gruntovní kniha 1786, fol. 12.\n")
        _, out = self.kontrola()
        self.assertIn("pribeh_cp12.md: 1 odstavců s letopočtem bez poznámky", out)
        self.assertIn("„V kraji se roku 1805", out)

    def test_poznamky_pod_carou_bez_protejsku(self):
        with open(self.path("data", "pribeh_cp12.md"), "w", encoding="utf-8") as f:
            f.write("---\ntitle: Příběh\n---\nKoupil.[^1] Prodal.[^2] Znovu.[^1]\n\n"
                    "[^1]: Gruntovní kniha.\n[^3]: Navíc.\n[^1]: Podruhé.\n<!-- [^4] -->\n")
        rc, out = self.kontrola()
        self.assertEqual(rc, 1, out)
        for h in ("odkaz [^2] nemá text poznámky", "na poznámku [^3] nic neodkazuje", "poznámka [^1] je definovaná víckrát"):
            self.assertIn(f"pribeh_cp12.md: {h}", out)
        self.assertNotIn("[^4]", out)

    def test_pojmy_jen_jeden_tvar(self):
        for pojmy, hlaska in (({"misto": "enkláva"}, "pojmy.misto je vyplněné, pojmy.misto_2 ne"),
                              ({"misto_2": "enklávy"}, "pojmy.misto_2 je vyplněné, pojmy.misto ne"),
                              ({"misto": "enkláva", "misto_2": "enklávy"}, None), ({"stred": "náměstí"}, None)):
            p = self.nastroj("zapis.py", "web", "pojmy", "-", "--prepsat", vstup=json.dumps(pojmy, ensure_ascii=False))
            self.assertEqual(p.returncode, 0, p.stderr)
            _, out = self.kontrola()
            if hlaska:
                self.assertIn(hlaska, out)
            else:
                self.assertNotIn("web bude míchat tvary", out)

    def test_citace_neexistujiciho_zapisu(self):
        self.napln()
        with open(self.path("data", "domy.py"), "a", encoding="utf-8") as f:
            f.write('D["12"]["udalosti"].append(dict(rok="1900", text="x", st="doc", r=["neni_takovy"]))\n')
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("cituje neexistující zápis 'neni_takovy'", out)

    def test_duplicitni_klic_zapisu(self):
        with open(self.path("data", "zaznamy.json"), "w", encoding="utf-8") as f:
            json.dump([{"klic": "a", "druh": "N", "datum": "1", "nazev": "x", "shrnuti": "y"}] * 2, f)
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("zápisy se stejným klíčem", out)

    def test_neznamy_stav_a_druh(self):
        self.napln()
        with open(self.path("data", "domy.py"), "a", encoding="utf-8") as f:
            f.write('D["12"]["drzitele"][0]["st"] = "jiste"\n')
        self.zapis("zaznamy", ZAZNAM["klic"], {"druh": "X"}, "--sloucit")
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("neznámý stav 'jiste'", out)
        self.assertIn("neznámý druh 'X'", out)

    def test_svazek_chybi_v_svazky(self):
        self.napln()
        self.zapis("zaznamy", ZAZNAM["klic"], {"svazek": "trebon_9999"}, "--sloucit")
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("svazek 'trebon_9999' není v data/svazky.json", out)

    def test_svazky_se_stejnym_odkazem(self):
        self.napln()
        self.zapis("svazky", "trebon_4251", dict(SVAZEK, svazek="Sčítání lidu 1900"))
        rc, out = self.kontrola()
        self.assertIn("svazky trebon_4250, trebon_4251 mají stejný odkaz", out)

    def test_hlavni_dum_neexistuje(self):
        self.napln()
        self.nastroj("zapis.py", "web", "hlavni_dum", "-", vstup='"99"')
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("hlavni_dum '99' není v domy.py", out)

    def test_cislo_domu_jako_cislo(self):
        with open(self.path("data", "domy.py"), "w", encoding="utf-8") as f:
            f.write("D = {12: dict(st='doc')}\n")
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("klíč domu piš jako text", out)

    def test_soukromi_zijici_lide(self):
        self.napln()
        with open(self.path("data", "domy.py"), "a", encoding="utf-8") as f:
            f.write('D["12"]["obyvatele"].append(dict(n="Eva Nová", y="1990", f=["* 1990 Horní Lhota 12"], st="fam"))\n')
        rc, out = self.kontrola()
        self.assertIn("SOUKROMÍ", out)

    def test_nebezpecny_odkaz_mista(self):
        with open(self.path("data", "mista.json"), "w", encoding="utf-8") as f:
            json.dump({"Kaple": {"lat": 49.4, "lon": 15.2, "odkaz": "javascript:void(0)"},
                       "Mlýn": {"lat": 49.4, "lon": 15.2, "odkaz": "https://cs.wikipedia.org/wiki/Ml%C3%BDn (s. 5)"}}, f)
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("místo Kaple: odkaz", out)
        self.assertNotIn("místo Mlýn", out)

    def test_odkaz_zapisu_s_cislem_snimku(self):
        self.napln()
        with open(self.path("data", "zaznamy.json"), encoding="utf-8") as f:
            z = json.load(f)
        z[0]["odkaz"] = "https://www.mza.cz/actapublica/matrika/detail/3888 (snímek 166)"   # Hlína 9. 11.: v PDF nikam nevedl
        with open(self.path("data", "zaznamy.json"), "w", encoding="utf-8") as f:
            json.dump(z, f)
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn(f"zápis {ZAZNAM['klic']}: odkaz obsahuje mezeru", out)

    def test_poloha_bez_lon(self):
        self.napln()
        with open(self.path("data", "domy.py"), "a", encoding="utf-8") as f:
            f.write('del D["12"]["lon"]\nOBEC["lat"] = "49,4"\n')
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("dům 12: má jen lat", out)
        self.assertIn("OBEC: lat '49,4' není číslo", out)

    def test_kolize_adres_domu(self):
        with open(self.path("data", "domy.py"), "w", encoding="utf-8") as f:
            f.write("D = {'12a': dict(st='doc'), '12á': dict(st='doc')}\n")
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("stejná adresa stránky /dum/12a/", out)

    def test_stejne_cp_ve_dvou_castech_obce(self):
        with open(self.path("data", "domy.py"), "w", encoding="utf-8") as f:
            f.write("D = {'12': dict(st='doc'), 'lhota-12': dict(cp='12', cast='Horní Lhota', st='doc'),"
                    " 'mlyn': dict(cp='5', st='doc'), '5': dict(st='doc'), 'x': dict(cp=7, st='doc')}\n")
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertNotIn("domy 12, lhota-12", out)        # jiná část obce = jiný dům
        self.assertIn("domy mlyn, 5: stejné čp. 5", out)  # bez 'cisla' s obdobím nejde poznat, který je který
        self.assertIn("dům x: pole 'cp' piš jako text", out)

    def mapy(self, *vyrezy):
        """Mapy jedné skupiny s danými výřezy (None = bez pole vyrez), obrázky 1×1 px."""
        polozky = []
        for i, v in enumerate(vyrezy):
            polozky.append({"img": f"mapa_{i}", "rok": "1900", "zdroj": "ČÚZK", "skupina": "ves", **({"vyrez": v} if v else {})})
            with open(self.path("vyrezy", f"mapa_{i}.jpg"), "wb") as f:
                f.write(JPEG)
        with open(self.path("data", "mapy.json"), "w", encoding="utf-8") as f:
            json.dump(polozky, f)

    def test_mapy_se_stejnym_vyrezem_bez_upozorneni(self):
        v = {"crs": "EPSG:5514", "bbox": [0, 0, 300, 300]}
        self.mapy(v, dict(v, bbox=[1, 1, 301, 301]))   # 1 m z 300 m = zaokrouhlení
        rc, out = self.kontrola()
        self.assertNotIn("mapy skupiny", out)

    def test_mapy_bez_vyrezu_nebo_s_jinym_vedle_sebe(self):
        v = {"crs": "EPSG:5514", "bbox": [0, 0, 300, 300]}
        for vyrezy, duvod in (((v, None), "bez pole 'vyrez': mapa_1"),
                              ((v, dict(v, bbox=[50, 0, 350, 300])), "mapa_1 má jiný výřez"),
                              ((v, dict(v, crs="EPSG:3857")), "mapa_1 má jiný výřez"),
                              ((dict(v, bbox=[0, 0, 600, 300]),) * 2, "nemá poměr stran výřezu")):
            self.mapy(*vyrezy)
            rc, out = self.kontrola()
            self.assertIn("mapy skupiny ves: web je ukáže vedle sebe", out)
            self.assertIn(duvod, out)

    def test_neplatny_vyrez_je_chyba(self):
        self.mapy({"crs": "EPSG:5514", "bbox": [300, 0, 0, 300]})
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("mapa mapa_0: vyrez", out)

    def test_nemozne_datum_a_obraceny_interval(self):
        self.napln()
        with open(self.path("data", "domy.py"), "a", encoding="utf-8") as f:
            f.write('D["12"]["drzitele"].append(dict(od="1900", do="1800", n="Petr Nový", st="fam"))\n'
                    'D["12"]["udalosti"].append(dict(rok="31. 2. 1900", text="Požár.", st="fam"))\n'
                    'D["12"]["drzitele"].append(dict(od="asi 1900", do="1800", n="Nejistý", st="fam"))\n'
                    'D["12"]["obyvatele"].append(dict(n="Anna Nová", y="1860–1795", st="fam"))\n')
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("držitel Petr Nový: 'od' 1900 je po 'do' 1800", out)
        self.assertIn("datum 31. 2. 1900 v kalendáři není", out)
        self.assertIn("obyvatel Anna Nová: roky 1860–1795 jsou pozpátku", out)
        self.assertNotIn("Nejistý: 'od'", out)   # nejistou mez nechá být

    def test_odpoved_jen_z_jinych_pisem(self):
        self.nastroj("zapis.py", "web", "prihlaseni", "-", "--sloucit", vstup='{"otazka": "Heslo?", "odpoved": "漢字"}')
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("nemá žádné písmeno a–z ani číslici", out)

    def test_jistota_cteni_a_domu(self):
        self.napln()
        with open(self.path("data", "domy.py"), "a", encoding="utf-8") as f:
            f.write('D["12"]["drzitele"][0].update(cteni="nejiste", dum="nejiste")\n'
                    'D["12"]["obyvatele"][0]["cteni"] = "asi"\n')
        rc, out = self.kontrola()
        self.assertEqual(rc, 1)
        self.assertIn("obyvatel Josef Novák: pole 'cteni' smí být jen \"nejiste\"", out)
        self.assertIn("držitel Josef Novák: dum=\"nejiste\" bez 'note'", out)

    def test_rodinny_dokument_bez_odkazu(self):
        self.napln()
        self.zapis("svazky", "rodina", {"archiv": "u rodiny Novákových", "svazek": "Kupní smlouva 1923", "soukrome": True})
        self.zapis("zaznamy", "lhota_smlouva_cp12_1923", {"druh": "J", "datum": "1923", "nazev": "Kupní smlouva",
                                                          "shrnuti": "Prodej domu.", "svazek": "rodina"})
        rc, out = self.kontrola()
        self.assertNotIn("lhota_smlouva_cp12_1923: chybí odkaz", out)

    def test_rozbity_domy_py(self):
        with open(self.path("data", "domy.py"), "w", encoding="utf-8") as f:
            f.write("D = {\n")
        rc, out = self.kontrola()
        self.assertNotEqual(rc, 0)
        self.assertIn("domy.py nejde načíst", out)

    def rozbij(self, soubor, stary, novy, kodovani="utf-8"):
        """Projekt z napln() s jednou chybou v datovém souboru (stary → novy)."""
        self.napln()
        text = self.text("data", soubor)
        self.assertIn(stary, text)
        with open(self.path("data", soubor), "w", encoding=kodovani, newline="") as f:
            f.write(text.replace(stary, novy, 1))

    def test_domy_py_chybi_carka(self):
        self.rozbij("domy.py", 'nazev="U Nováků", druh', 'nazev="U Nováků" druh')
        for nastroj in ("kontrola.py", "export_web.py"):
            p = self.nastroj(nastroj)
            self.assertEqual(p.returncode, 1, p.stdout + p.stderr)
            self.assertIn("CHYBA: data/domy.py nejde načíst – řádek 8, sloupec 22: chybí čárka", p.stderr)
            self.assertIn('      8 |     "12": dict(nazev="U Nováků" druh="chalupa"', p.stderr)   # ukázka řádku
            self.assertNotIn("Traceback", p.stderr)

    def test_domy_py_text_bez_uvozovek(self):
        self.rozbij("domy.py", 'st="lit", zdroj="vlastivěda', 'st=lit, zdroj="vlastivěda')
        rc, out = self.kontrola()
        self.assertEqual(rc, 1, out)
        self.assertIn("řádek 5", out)   # sloupec až od Pythonu 3.11
        self.assertIn("nechybí kolem textu uvozovky? (NameError: name 'lit' is not defined)", out)
        self.assertNotIn("Traceback", out)

    def test_domy_py_ne_utf8(self):
        self.rozbij("domy.py", "", "", kodovani="cp1250")
        rc, out = self.kontrola()
        self.assertEqual(rc, 1, out)
        self.assertIn("řádek 2, sloupec 24: soubor není v kódování UTF-8", out)   # „í“ v Horní Lhota

    def test_rozbity_json_ukaze_radek_a_sloupec(self):
        self.rozbij("svazky.json", '"archiv": "SOA Třeboň",', '"archiv": "SOA Třeboň"')
        for nastroj in ("kontrola.py", "export_web.py"):
            p = self.nastroj(nastroj)
            self.assertEqual(p.returncode, 1, p.stdout + p.stderr)
            self.assertRegex(p.stderr, r"CHYBA: data/svazky\.json nejde načíst – řádek \d+, sloupec \d+: chybí čárka")
            self.assertRegex(p.stderr, r'\n +\d+ \| +"archiv": "SOA Třeboň"\n +\d+ \| +"portal"')   # předchozí a chybný řádek
            self.assertRegex(p.stderr, r"\n +\| +\^")
            self.assertNotIn("Traceback", p.stderr)


class TestExport(Projekt):

    def export(self, *args):
        p = self.nastroj("export_web.py", *args)
        return p.returncode, p.stdout + p.stderr

    def site(self):
        return json.loads(self.text("web", "src", "data", "site.json"))

    def test_prazdna_sablona(self):
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        s = self.site()
        self.assertEqual(s["houses"], {})
        self.assertIsNone(s["mainHouse"])

    def test_klic_mimo_vyrezy_export_odmitne_a_nic_nezverejni(self):
        with open(self.path("soukromy.jpg"), "wb") as f:   # vedle vyrezy/: ../soukromy by vedl sem
            f.write(JPEG)
        with open(self.path("data", "zaznamy.json"), "w", encoding="utf-8") as f:
            json.dump([{"klic": "../soukromy", "nazev": "podvržený"}], f)
        rc, out = self.export()
        self.assertNotEqual(rc, 0)
        self.assertIn("data/zaznamy.json", out)
        verejne = [f for _, _, soubory in os.walk(self.path("web", "public")) for f in soubory]
        self.assertNotIn("soukromy.jpg", verejne)

    def test_obrazek_pribehu_mimo_vyrezy_export_odmitne(self):
        with open(self.path("data", "pribeh_mlyn.md"), "w", encoding="utf-8") as f:
            f.write("---\ntitle: Mlýn\nobrazek: ../../soukromy\n---\nText.\n")
        rc, out = self.export()
        self.assertNotEqual(rc, 0)
        self.assertIn("pribeh_*.md obrazek", out)

    def test_nebezpecny_odkaz_export_odmitne(self):
        with open(self.path("data", "mista.json"), "w", encoding="utf-8") as f:
            json.dump({"Kaple": {"lat": 49.4, "lon": 15.2, "odkaz": " JavaScript:alert(1)"}}, f)
        rc, out = self.export()
        self.assertNotEqual(rc, 0)
        self.assertIn("data/mista.json Kaple", out)

    def test_misto_bez_lon_export_odmitne_srozumitelne(self):
        with open(self.path("data", "mista.json"), "w", encoding="utf-8") as f:
            json.dump({"Kaple": {"lat": 49.4}}, f)
        rc, out = self.export()
        self.assertNotEqual(rc, 0)
        self.assertNotIn("KeyError", out)
        self.assertIn("Kaple: má jen lat", out)

    def test_kolize_adres_domu_export_odmitne(self):
        with open(self.path("data", "domy.py"), "w", encoding="utf-8") as f:
            f.write("D = {'12a': dict(st='doc'), '12á': dict(st='doc')}\n")
        rc, out = self.export()
        self.assertNotEqual(rc, 0)
        self.assertIn("/dum/12a/", out)

    def test_klic_domu_jiny_nez_cp(self):
        with open(self.path("data", "domy.py"), "w", encoding="utf-8") as f:
            f.write("D = {'lhota-12': dict(cp='12', cast='Horní Lhota', st='doc'), '30': dict(st='doc'), '12': dict(st='doc')}\n")
        with open(self.path("data", "web.json"), "w", encoding="utf-8") as f:
            json.dump({"hlavni_dum": "lhota-12", "prihlaseni": {"otevreny": True}}, f)
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        s = self.site()
        self.assertEqual(list(s["houses"]), ["12", "30", "lhota-12"])   # hlavní část obce první
        self.assertEqual((s["houses"]["lhota-12"]["cp"], s["houses"]["lhota-12"]["part"]), ("12", "Horní Lhota"))
        self.assertEqual((s["houses"]["12"]["cp"], s["houses"]["12"]["part"]), ("12", ""))
        self.assertEqual(s["mainHouse"], "lhota-12")

    def test_hlavni_dum_false_prazdny_a_vyplneny(self):   # #26: projekt bez hlavního domu
        with open(self.path("data", "domy.py"), "w", encoding="utf-8") as f:
            f.write("D = {'12': dict(st='doc'), '30': dict(st='doc')}\n")
        for hodnota, cekam in ((False, None), ("", "12"), ("30", "30")):
            with open(self.path("data", "web.json"), "w", encoding="utf-8") as f:
                json.dump({"hlavni_dum": hodnota, "prihlaseni": {"otevreny": True}}, f)
            rc, out = self.export()
            self.assertEqual(rc, 0, out)
            self.assertEqual(self.site()["mainHouse"], cekam, hodnota)
            p = self.nastroj("kontrola.py")
            self.assertNotIn("hlavni_dum", p.stdout + p.stderr, hodnota)

    def test_otevreny_web_bez_snimku_ktere_archiv_nedovoli(self):
        self.napln()   # zápis ze SOA Třeboň: zveřejnit snímek jen se souhlasem
        klic = ZAZNAM["klic"]
        for otevreny, zverejnen in ((False, True), (True, False)):
            with open(self.path("data", "web.json"), "w", encoding="utf-8") as f:
                json.dump({"prihlaseni": {"otevreny": True} if otevreny else {"odpoved": "lipa"}}, f)
            rc, out = self.export("--nasazeni")
            self.assertEqual(rc, 0, out)
            zapis = next(r for r in self.site()["records"] if r["key"] == klic)
            self.assertEqual((zapis["img"], zapis["full"]), (zverejnen, zverejnen))
            self.assertEqual(os.path.exists(self.path("web", "public", "img", klic + ".jpg")), zverejnen)
            self.assertEqual(os.path.exists(self.path("web", "public", "zdroje", klic + ".jpg")), zverejnen)
        rc, out = self.nastroj("kontrola.py").returncode, self.nastroj("kontrola.py").stdout
        self.assertEqual(rc, 0, out)
        self.assertIn("Na otevřeném webu je u nich jen přepis a odkaz", out)

    def test_poradi_domu_pribeh_a_licence(self):
        self.napln()
        with open(self.path("data", "domy.py"), "a", encoding="utf-8") as f:
            f.write('D["30"] = dict(st="doc")\nD["12a"] = dict(st="doc")\nD["2"] = dict(st="doc", poradi=-1, '
                    'pribeh=["První odstavec.", "Druhý."], pribeh_nadpis="Jak se tu žilo")\n')
        svazky = self.data("svazky")
        svazky["trebon_4250"].update(licence="CC BY 4.0", licence_url="https://creativecommons.org/licenses/by/4.0/")
        with open(self.path("data", "svazky.json"), "w", encoding="utf-8") as f:
            json.dump(svazky, f)
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        domy = self.site()["houses"]
        self.assertEqual(sorted(domy, key=lambda k: domy[k]["order"]), ["2", "12", "12a", "30"])
        self.assertEqual(domy["2"]["story"], {"title": "Jak se tu žilo", "paras": ["První odstavec.", "Druhý."]})
        self.assertIsNone(domy["12"]["story"])
        self.assertEqual(self.site()["records"][0]["licence"], "CC BY 4.0")

    def test_prolinani_jen_se_stejnym_vyrezem(self):
        v = {"crs": "EPSG:5514", "bbox": [0, 0, 300, 300]}
        polozky = [{"img": "a", "rok": "1900", "zdroj": "x", "skupina": "ves", "vyrez": v},
                   {"img": "b", "rok": "1950", "zdroj": "x", "skupina": "ves", "vyrez": v},
                   {"img": "c", "rok": "1900", "zdroj": "x", "skupina": "dum", "vyrez": v},
                   {"img": "d", "rok": "1950", "zdroj": "x", "skupina": "dum"}]
        for m in polozky:
            with open(self.path("vyrezy", m["img"] + ".jpg"), "wb") as f:
                f.write(JPEG)
        with open(self.path("data", "mapy.json"), "w", encoding="utf-8") as f:
            json.dump(polozky, f)
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.site()["mapGroups"], {"ves": {"overlay": True}, "dum": {"overlay": False}})

    def test_neplatny_vyrez_export_odmitne(self):
        with open(self.path("data", "mapy.json"), "w", encoding="utf-8") as f:
            json.dump([{"img": "a", "vyrez": {"crs": "EPSG:5514", "bbox": "0,0,300,300"}}], f)
        rc, out = self.export()
        self.assertNotEqual(rc, 0)
        self.assertIn("data/mapy.json a: vyrez", out)

    def test_odpoved_jen_z_jinych_pisem_export_odmitne(self):
        self.nastroj("zapis.py", "web", "prihlaseni", "-", "--sloucit", vstup='{"otazka": "Heslo?", "odpoved": "漢字"}')
        rc, out = self.export()
        self.assertNotEqual(rc, 0)
        self.assertIn("prihlaseni.odpoved", out)

    def test_vyhrady_jistoty_na_webu(self):
        self.napln()
        with open(self.path("data", "domy.py"), "a", encoding="utf-8") as f:
            f.write('D["12"]["drzitele"][0].update(cteni="nejiste", dum="nejiste", note="jen jméno a doba")\n')
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        majitele = {o["name"]: o["caveats"] for o in self.site()["houses"]["12"]["owners"]}
        self.assertEqual(majitele["Josef Novák"], ["nejisté čtení", "k domu přiřazeno nejistě"])
        self.assertEqual(majitele["Jan Novák"], [])

    def test_uplny_projekt(self):
        self.napln()
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        s = self.site()
        self.assertEqual(s["village"]["name"], "Horní Lhota")
        dum = s["houses"]["12"]
        self.assertEqual(dum["name"], "U Nováků")
        self.assertEqual(s["mainHouse"], "12")   # bez hlavni_dum první dům
        self.assertEqual([o["name"] for o in dum["owners"]], ["Matěj Dvořák", "Jan Novák", "Josef Novák"])
        self.assertEqual(dum["records"], [ZAZNAM["klic"]])
        r = s["records"][0]
        self.assertEqual((r["houses"], r["cs"], r["volume"], r["img"]), (["12"], "Novák Josef", "Sčítání lidu 1890", True))
        self.assertEqual(s["stats"]["oldest"], 1352)
        self.assertEqual(s["issues"][0]["title"], "Kdo byl držitel před 1786?")
        self.assertTrue(os.path.exists(self.path("web", "public", "img", ZAZNAM["klic"] + ".jpg")))
        self.assertTrue(os.path.exists(self.path("web", "public", "zdroje", ZAZNAM["klic"] + ".jpg")))

    def test_skryty_a_smazany_obrazek_zmizi_z_webu(self):
        self.napln()
        with open(self.path("vyrezy", "lhota_foto.jpg"), "wb") as f:
            f.write(JPEG)
        p = self.zapis("dokumenty", "lhota_foto", {"img": "lhota_foto", "popis": "Chalupa 1930", "domy": ["12"]})
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        foto = self.path("web", "public", "img", "lhota_foto.jpg")
        self.assertTrue(os.path.exists(foto))
        dok = self.data("dokumenty")
        dok[0]["skryt"] = True
        with open(self.path("data", "dokumenty.json"), "w", encoding="utf-8") as f:
            json.dump(dok, f, ensure_ascii=False)
        os.remove(self.path("zdroje", ZAZNAM["klic"] + ".jpg"))
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        self.assertIn("odebráno 2", out)
        self.assertFalse(os.path.exists(foto))
        self.assertFalse(os.path.exists(self.path("web", "public", "zdroje", ZAZNAM["klic"] + ".jpg")))
        self.assertTrue(os.path.exists(self.path("web", "public", "img", ZAZNAM["klic"] + ".jpg")))

    def dokumenty(self, *dok):
        for d in dok:
            with open(self.path("vyrezy", d["img"] + ".jpg"), "wb") as f:
                f.write(JPEG)
        with open(self.path("data", "dokumenty.json"), "w", encoding="utf-8") as f:
            json.dump(list(dok), f, ensure_ascii=False)

    def test_udaje_snimku_v_site_json(self):
        self.napln()
        self.dokumenty(
            {"img": "lhota_foto", "popis": "Chalupa", "domy": ["12"], "autor": " Jan Smyšlený ", "rok": 1935,
             "zdroj": "Rodinné album", "url": "https://example.org/foto/1", "licence": "CC BY 4.0",
             "licence_url": "https://creativecommons.org/licenses/by/4.0/"},
            {"img": "lhota_bez", "popis": "Bez údajů", "domy": ["12"]},
            {"img": "lhota_prazdne", "popis": "Prázdné", "autor": "", "rok": "  ", "url": "", "licence": " ",
             "licence_url": "  "})
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        docs = {d["img"]: d for d in self.site()["docs"]}
        self.assertEqual({k: docs["lhota_foto"].get(k) for k in ("author", "year", "source", "url", "licence", "licenceUrl")},
                         dict(author="Jan Smyšlený", year="1935", source="Rodinné album", url="https://example.org/foto/1",
                              licence="CC BY 4.0", licenceUrl="https://creativecommons.org/licenses/by/4.0/"))
        zaklad = {"img", "caption", "houses", "group", "order", "pair", "wide", "full", "w", "h"}
        self.assertEqual((docs["lhota_bez"]["w"], docs["lhota_bez"]["h"]), (1, 1))   # poměr rámečku v prohlížeči
        self.assertEqual(set(docs["lhota_bez"]), zaklad)
        self.assertEqual(set(docs["lhota_prazdne"]), zaklad)
        self.assertNotIn("dokument lhota_prazdne", self.nastroj("kontrola.py").stdout)   # prázdný odkaz není chyba

    def test_nebezpecny_odkaz_snimku_vynecha(self):
        for pole, klic in (("url", "url"), ("licence_url", "licenceUrl")):
            with self.subTest(pole=pole):
                self.napln()
                self.dokumenty({"img": "lhota_foto", "popis": "Chalupa", "autor": "Jan Smyšlený", pole: "javascript:alert(1)"})
                rc, out = self.export()
                self.assertEqual(rc, 0, out)
                self.assertIn(f"POZOR: data/dokumenty.json lhota_foto: {pole}", out)
                d = self.site()["docs"][0]
                self.assertNotIn(klic, d)
                self.assertEqual(d["author"], "Jan Smyšlený")
                self.assertNotIn("javascript:", self.text("web", "src", "data", "site.json"))
                self.assertIn(f"dokument lhota_foto: {pole}:", self.nastroj("kontrola.py").stdout)
                dok = self.data("dokumenty")
                dok[0]["skryt"] = True
                with open(self.path("data", "dokumenty.json"), "w", encoding="utf-8") as f:
                    json.dump(dok, f, ensure_ascii=False)
                rc, out = self.export()
                self.assertEqual(rc, 0, out)
                self.assertNotIn("POZOR: data/dokumenty.json", out)

    def web(self, **cfg):
        with open(self.path("data", "web.json"), "w", encoding="utf-8") as f:
            json.dump(cfg, f, ensure_ascii=False)

    def test_verejne_false_jen_za_prihlasenim(self):
        self.napln()
        self.dokumenty({"img": "lhota_soukroma", "popis": "Od pamětnice", "domy": ["12"], "verejne": False},
                       {"img": "lhota_verejna", "popis": "Pohlednice", "domy": ["12"], "verejne": True},
                       {"img": "lhota_nerozhodnuta", "popis": "Chalupa", "domy": ["12"]})
        with open(self.path("zdroje", "lhota_soukroma.jpg"), "wb") as f:
            f.write(JPEG)
        with open(self.path("data", "pribeh_mlyn.md"), "w", encoding="utf-8") as f:
            f.write("---\ntitle: Mlýn\nobrazek: lhota_soukroma\n---\nText.\n")
        # za přihlášením je; pak otevřený a bez odpovědi zmizí všude – i soubor z předchozího exportu a úvodní foto
        for prihlaseni, videt in (({"odpoved": "lipa"}, True), ({"otevreny": True}, False), ({}, False)):
            with self.subTest(prihlaseni=prihlaseni):
                self.web(prihlaseni=prihlaseni, uvod={"foto": "lhota_soukroma"})
                rc, out = self.export()
                self.assertEqual(rc, 0, out)
                s = self.site()
                self.assertEqual("lhota_soukroma" in {d["img"] for d in s["docs"]}, videt)
                for sub in ("img", "zdroje"):
                    self.assertEqual(os.path.exists(self.path("web", "public", sub, "lhota_soukroma.jpg")), videt)
                self.assertEqual({d["img"] for d in s["docs"]} >= {"lhota_verejna", "lhota_nerozhodnuta"}, True)
                self.assertEqual("verejne: false se nezveřejní" in out, not videt)
                self.assertEqual(s["config"]["uvod"].get("foto"), "lhota_soukroma" if videt else None)
                self.assertEqual(s["config"]["dalsiPribehy"][0]["obrazek"], "lhota_soukroma" if videt else "")

    def test_verejne_false_i_pri_jine_velikosti_pismen(self):
        self.napln()
        # klíč dokumentu a úvodní foto liší jen velikost písmen – na macOS a Windows je to týž soubor
        for dok, foto in (("Lhota_Foto", "lhota_foto"), ("lhota_foto", "Lhota_Foto")):
            for verejne, videt in ((True, True), (False, False)):   # True = kontrola, že se jinak zveřejní
                with self.subTest(dok=dok, verejne=verejne):
                    shutil.rmtree(self.path("web", "public", "img"), ignore_errors=True)
                    self.dokumenty({"img": dok, "popis": "Od pamětnice", "verejne": verejne})
                    with open(self.path("vyrezy", foto + ".jpg"), "wb") as f:
                        f.write(JPEG)
                    self.web(prihlaseni={"otevreny": True}, uvod={"foto": foto})
                    rc, out = self.export()
                    self.assertEqual(rc, 0, out)
                    img = [f.casefold() for f in os.listdir(self.path("web", "public", "img"))]
                    self.assertEqual("lhota_foto.jpg" in img, videt)
                    self.assertEqual(any(d["img"].casefold() == "lhota_foto" for d in self.site()["docs"]), videt)
                    for f in os.listdir(self.path("vyrezy")):
                        if f.casefold() == "lhota_foto.jpg":
                            os.remove(self.path("vyrezy", f))

    def test_verejne_false_skryje_i_zapis_a_mapu_se_stejnym_klicem(self):
        for verejne, videt in ((True, True), (False, False)):   # True = kontrola, že zápis obrázek jinak má
            with self.subTest(verejne=verejne):
                with open(self.path("data", "zaznamy.json"), "w", encoding="utf-8") as f:
                    json.dump([{"klic": "Lhota_Zapis", "nazev": "Zápis"}], f)
                with open(self.path("data", "mapy.json"), "w", encoding="utf-8") as f:
                    json.dump([{"img": "Lhota_Mapa", "rok": "1840", "zdroj": "smyšlený archiv"}], f)
                for d, k in (("vyrezy", "Lhota_Zapis"), ("vyrezy", "Lhota_Mapa"), ("zdroje", "Lhota_Zapis")):
                    with open(self.path(d, k + ".jpg"), "wb") as f:
                        f.write(JPEG)
                self.dokumenty({"img": "lhota_zapis", "popis": "Fotka listiny", "verejne": verejne},
                               {"img": "lhota_mapa", "popis": "Fotka mapy", "verejne": verejne})
                self.web(prihlaseni={"otevreny": True})
                rc, out = self.export()
                self.assertEqual(rc, 0, out)
                self.assertEqual((self.site()["records"][0]["img"], self.site()["records"][0]["full"]), (videt, videt))
                self.assertEqual(len(self.site()["maps"]), 1 if videt else 0)

    def test_kontrola_verejne_u_otevreneho_webu(self):
        self.napln()
        self.dokumenty({"img": "lhota_ano", "popis": "a", "verejne": True},
                       {"img": "lhota_ne", "popis": "b", "verejne": False},
                       {"img": "lhota_nevim", "popis": "c"},
                       {"img": "lhota_skryta", "popis": "d", "skryt": True},
                       {"img": "lhota_spatne", "popis": "e", "verejne": "ne"})
        self.web(prihlaseni={"otevreny": True})
        out = self.nastroj("kontrola.py").stdout
        self.assertIn("Web bez přihlášení: 1 fotek bez verejne (lhota_nevim)", out)
        self.assertIn("dokument lhota_spatne: verejne = 'ne' – má být true nebo false", out)
        rc, vystup = self.export()
        self.assertEqual(rc, 0, vystup)
        self.assertEqual({d["img"] for d in self.site()["docs"]}, {"lhota_ano", "lhota_nevim"})
        self.web(prihlaseni={"odpoved": "lipa"})
        out = self.nastroj("kontrola.py").stdout
        self.assertNotIn("fotek bez verejne", out)
        self.assertIn("dokument lhota_spatne: verejne = 'ne'", out)
        rc, vystup = self.export()
        self.assertEqual(rc, 0, vystup)
        self.assertEqual({d["img"] for d in self.site()["docs"]}, {"lhota_ano", "lhota_ne", "lhota_nevim", "lhota_spatne"})
        self.web()   # bez přihlášení vůbec = web bez brány
        self.assertIn("Web bez přihlášení: 1 fotek bez verejne (lhota_nevim)", self.nastroj("kontrola.py").stdout)

    def test_odpoved_prihlaseni_neni_na_webu(self):
        self.nastroj("zapis.py", "web", "prihlaseni", "-",
                     vstup='{"uvod": "Jen pro známé.", "otazka": "Jak se říká chalupě?", "odpoved": "U Nováků"}')
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        self.assertIn("přihlášení zapnuté", out)
        self.assertNotIn("prihlaseni", self.site()["config"])
        for f in (("web", "src", "data", "site.json"), ("web", "public", "prihlaseni.html"), ("web", "nginx.conf"),
                  ("web", "netlify", "edge-functions", "brana.js")):
            self.assertNotIn("Nováků", self.text(*f), f)   # odpověď jen jako otisk
        self.assertIn("Jak se říká chalupě?", self.text("web", "public", "prihlaseni.html"))
        nginx = self.text("web", "nginx.conf")
        self.assertEqual(nginx.count("default 0;"), 1)
        self.assertIn("map_hash_bucket_size 128;", nginx)   # 64znakový otisk se do výchozí velikosti nevejde

    def test_bez_odpovedi_otevreny_web_a_nasazeni_odmitne(self):
        rc, out = self.export()
        self.assertIn("VYPNUTÉ", out)
        self.assertFalse(os.path.exists(self.path("web", "netlify", "edge-functions", "brana.js")))
        self.assertEqual(self.text("web", "nginx.conf").count("default"), 1)   # dvě default nginx nespustí
        rc, out = self.export("--nasazeni")
        self.assertNotEqual(rc, 0)
        self.assertIn("web by byl otevřený", out)

    def test_nefunkcni_odkaz(self):
        self.napln()
        with open(self.path("data", "zajimavosti.md"), "a", encoding="utf-8") as f:
            f.write("\nViz [dům 99](/dum/99/) a [sčítání](/zdroj/lhota_scitani_cp12_1890/).\n"
                    "Soused z [čp. 78](https://jina-ves.cz/dum/78/).\n")
        rc, out = self.export()
        self.assertIn("nefunkční odkaz /dum/99/", out)
        self.assertNotIn("/dum/78/", out)
        self.assertNotIn("/zdroj/lhota_scitani_cp12_1890/", out)

    def test_pribehy_a_poznamky_pro_clauda(self):
        with open(self.path("data", "pribeh_mlyn.md"), "w", encoding="utf-8") as f:
            f.write("---\ntitle: Mlýn\nporadi: 2\n---\nText <!-- jen pro Clauda -->příběhu.\n")
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        s = self.site()
        self.assertTrue(s["config"]["maPribeh"])
        self.assertEqual(s["config"]["dalsiPribehy"][0]["title"], "Mlýn")
        pribeh = self.text("web", "src", "generated", "pribehy", "mlyn.md")
        self.assertNotIn("jen pro Clauda", pribeh)

    def test_pojmy_a_popisky_menu_projdou_exportem_i_aktualizaci(self):
        pojmy = {"misto": "osada", "misto_2": "osady", "stred": "kapličky"}
        menu = {"popisky": {"/obec/": "Osada Horní Lhota", "/zapisy/": "Zápisy"}}
        for klic, obj in (("pojmy", pojmy), ("menu", menu)):
            p = self.nastroj("zapis.py", "web", klic, "-", vstup=json.dumps(obj, ensure_ascii=False))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        self.assertEqual((self.site()["config"]["pojmy"], self.site()["config"]["menu"]), (pojmy, menu))
        pred = self.text("data", "web.json")
        p = subprocess.run([sys.executable, "-I", os.path.join(SKILL, "tools", "novy_projekt.py"), self.root],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(self.text("data", "web.json"), pred)   # aktualizace šablony nastavení nepřepíše
        rc, out = self.export()
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.site()["config"]["pojmy"], pojmy)


class TestKopieObrazku(Projekt):
    """kopiruj_obrazek: klon, kde to jde, jinak kopie; originál ve vyrezy/ se nikdy nezmění."""

    def kod(self, kod):
        p = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c",
                            "import os, sys; sys.path.insert(0, 'tools'); import export_web as e\n" + kod],
                           cwd=self.root, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        return p.stdout

    def setUp(self):
        super().setUp()
        self.data_obr = os.urandom(200_000)
        self.src = self.path("vyrezy", "a.jpg")
        self.dst = self.path("web", "public", "img", "a.jpg")
        os.makedirs(os.path.dirname(self.dst), exist_ok=True)
        with open(self.src, "wb") as f:
            f.write(self.data_obr)
        os.utime(self.src, (1_000_000_000, 1_000_000_000))

    def obsah(self, cesta):
        with open(cesta, "rb") as f:
            return f.read()

    def test_stejny_obsah_a_cas_prepis_nezmeni_original(self):
        with open(self.dst, "wb") as f:   # starý soubor v public se přepíše
            f.write(b"stary")
        self.kod(f"e.kopiruj_obrazek({self.src!r}, {self.dst!r})")
        self.assertEqual(self.obsah(self.dst), self.data_obr)
        self.assertEqual(os.path.getmtime(self.dst), os.path.getmtime(self.src))   # jinak by export kopíroval pořád
        with open(self.dst, "r+b") as f:   # úprava na místě (jako odstranění metadat)
            f.write(b"XXXX")
        self.assertEqual(self.obsah(self.src), self.data_obr)

    def test_klon_selze_pouzije_se_kopie(self):
        for chyba in ("raise OSError(95, 'nejde')",
                      "open(d, 'wb').write(b'pul'); raise OSError(18, 'jiny disk')"):
            with self.subTest(chyba=chyba):
                if os.path.exists(self.dst):
                    os.remove(self.dst)
                self.kod(f"def k(s, d):\n    {chyba}\ne._klonuj = k\ne.kopiruj_obrazek({self.src!r}, {self.dst!r})")
                self.assertEqual(self.obsah(self.dst), self.data_obr)
                self.assertEqual(os.path.getmtime(self.dst), os.path.getmtime(self.src))

    @unittest.skipIf(os.name == "nt", "symlink na Windows potřebuje práva")
    def test_zdroj_je_odkaz(self):
        jinde = os.path.join(self.tmp, "jinde.jpg")
        shutil.move(self.src, jinde)
        os.symlink(jinde, self.src)
        self.kod(f"e.kopiruj_obrazek({self.src!r}, {self.dst!r})")
        self.assertFalse(os.path.islink(self.dst))
        self.assertEqual(self.obsah(self.dst), self.data_obr)


@unittest.skipUnless(shutil.which("node"), "bez Node.js")
class TestUklid(Projekt):

    def soubor(self, *p, obsah=JPEG):
        os.makedirs(os.path.dirname(self.path(*p)), exist_ok=True)
        with open(self.path(*p), "wb") as f:
            f.write(obsah)

    def uklid(self):
        p = subprocess.run(["node", self.path("web", "scripts", "uklid.mjs")], capture_output=True, text=True,
                           encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        return p.stdout

    def setUp(self):
        super().setUp()
        self.soubor("web", "dist", "index.html", obsah=b"<html>")
        for sub, zdroj in (("img", "vyrezy"), ("zdroje", "zdroje")):
            self.soubor("web", "public", sub, "a.jpg")
            self.soubor(zdroj, "a.jpg")
        self.soubor("web", "public", "prihlaseni.html", obsah=b"<html>")

    def test_smaze_dist_a_obrazky(self):
        self.uklid()
        self.assertFalse(os.path.exists(self.path("web", "dist")))
        self.assertFalse(os.path.exists(self.path("web", "public", "img")))
        self.assertFalse(os.path.exists(self.path("web", "public", "zdroje")))
        self.assertTrue(os.path.exists(self.path("web", "public", "prihlaseni.html")))
        self.assertTrue(os.path.exists(self.path("vyrezy", "a.jpg")))
        self.assertTrue(os.path.exists(self.path("zdroje", "a.jpg")))

    def test_vlastni_soubor_v_public_zustane(self):
        self.soubor("web", "public", "img", "logo.png", obsah=b"png")
        self.uklid()
        self.assertTrue(os.path.exists(self.path("web", "public", "img", "logo.png")))
        self.assertFalse(os.path.exists(self.path("web", "public", "img", "a.jpg")))

    def test_chybi_original_obrazky_zustanou(self):
        os.remove(self.path("zdroje", "a.jpg"))   # např. nepřipojený disk
        out = self.uklid()
        self.assertIn("zdroje/a.jpg", out)
        self.assertFalse(os.path.exists(self.path("web", "dist")))
        self.assertTrue(os.path.exists(self.path("web", "public", "img", "a.jpg")))
        self.assertTrue(os.path.exists(self.path("web", "public", "zdroje", "a.jpg")))

    def test_skript_v_package_json(self):
        with open(self.path("web", "package.json"), encoding="utf-8") as f:
            self.assertEqual(json.load(f)["scripts"]["uklid"], "node scripts/uklid.mjs")


class TestDnnt(Projekt):
    """dnnt.py bez sítě: Kramerius NK i Česká digitální knihovna (CDK) jsou nahrazené."""

    NK = [dict(PID="uuid:dnnt-shoda", root_title="Adresář Brna", datum_str="1932", details=["48 ##NormalPage"],
               dostupnost="private", dnnt=True),
          dict(PID="uuid:dnnt-jen-nk", root_title="Adresář Brna", datum_str="1933", details=["50 ##NormalPage"],
               dostupnost="private", dnnt=True)]
    CDK = [{"pid": "uuid:mzk-kopie", "root.title": "Adresář Brna", "date.str": "1932", "page.number": "48",
            "cdk.collection": ["mzk"], "licenses.facet": ["public"]},
           {"pid": "uuid:vkol-navic", "root.title": "Svoboda", "date.str": "1936", "page.number": "7",
            "cdk.collection": ["vkol"], "licenses.facet": ["public"]},
           {"pid": "uuid:vkol-onsite", "root.title": "Svoboda", "date.str": "1937", "page.number": "3",
            "cdk.collection": ["vkol"], "licenses.facet": ["onsite"]}]   # accessibility v ČDK lže, platí licence

    def py(self, kod):
        p = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", "import sys; sys.path.insert(0, 'tools'); import dnnt\n" + kod],
                           cwd=self.root, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        return p.stdout

    def test_hledej_najde_verejnou_kopii_a_zbytek_da_do_cteciho_listu(self):
        out = self.py(f"""
def solr(params, api=dnnt.API):
    if api == dnnt.CDK:
        assert "licenses.facet:public" in params["q"] and "model:page" in params["q"], params["q"]
        return {{"response": {{"numFound": 2, "docs": {self.CDK!r}}}}}
    return {{"response": {{"numFound": 2, "docs": {self.NK!r}}},
            "highlighting": {{"uuid:dnnt-jen-nk": {{"text_ocr": ["<script>x</script> <em>Dlouhá</em> 14"]}}}}}}
dnnt.solr = solr
dnnt.hledej(['text_ocr:"Dlouhá 14"', "--ulozit", "dl14"])
""")
        self.assertIn("1 neveřejných stránek NK, 1 nálezů navíc", out)
        tsv = self.text("pracovni", "dnnt", "dl14.tsv")
        self.assertIn("uuid:dnnt-shoda\t1932\t48\tDNNT\tAdresář Brna\tuuid:mzk-kopie\tmzk", tsv)
        self.assertIn("uuid:vkol-navic\t1936\t7\tpublic\tSvoboda\tuuid:vkol-navic\tvkol", tsv)
        self.assertNotIn("vkol-onsite", tsv)
        lst = self.text("pracovni", "dnnt", "dl14.html")
        self.assertIn('href="https://ndk.cz/uuid/uuid:dnnt-jen-nk"', lst)
        self.assertNotIn("dnnt-shoda", lst)   # veřejnou kopii přečte nástroj, uživatel ji číst nemusí
        self.assertIn("&lt;script&gt;", lst)

    def test_hledej_od_do_bere_v_nk_i_rok_periodik(self):
        out = self.py("""
def solr(params, api=dnnt.API):
    print(api == dnnt.CDK, params["q"])
    return {"response": {"numFound": 0, "docs": []}}
dnnt.solr = solr
dnnt.hledej(["text_ocr:Saubernitz", "--od", "1920", "--do", "1945"])
""")
        self.assertIn("False (text_ocr:Saubernitz) AND fedora.model:page AND (datum_begin:[1920 TO 1945] OR rok:[1920 TO 1945])", out)
        self.assertIn("True (text_ocr:Saubernitz) AND model:page AND date_range_start.year:[1920 TO 1945]", out)   # ČDK rok má

    def test_bez_neverejnych_stranek_smaze_stary_cteci_list(self):
        os.makedirs(self.path("pracovni", "dnnt"), exist_ok=True)
        with open(self.path("pracovni", "dnnt", "dl14.html"), "w", encoding="utf-8") as f:
            f.write("starý list")
        self.py('dnnt.uloz("dl14", [dict(pid="uuid:a", datum="1930", strana="1", pristup="public", titul="T", '
                'verejne="", knihovna="", uryvky=[])])')
        self.assertFalse(os.path.exists(self.path("pracovni", "dnnt", "dl14.html")))

    def test_ocr_cte_verejnou_kopii_z_cdk_a_po_chybe_nenecha_prazdny_soubor(self):
        os.makedirs(self.path("pracovni", "dnnt"), exist_ok=True)
        with open(self.path("pracovni", "dnnt", "s.tsv"), "w", encoding="utf-8") as f:
            f.write("pid\tdatum\tstrana\tpristup\ttitul\tverejne\tknihovna\n"
                    "uuid:dnnt-shoda\t1932\t48\tDNNT\tAdresář Brna\tuuid:mzk-kopie\tmzk\n"
                    "uuid:dnnt-jen-nk\t1933\t50\tDNNT\tAdresář Brna\t\t\n")
        kod = """
import urllib.error
def get(url):
    if "dnnt-jen-nk" in url:
        raise urllib.error.HTTPError(url, 403, "zakázáno", {}, None)
    print("URL", url)
    return b"text"
dnnt.get = get
dnnt.ocr(["pracovni/dnnt/s.tsv"])
"""
        out = self.py(kod)
        self.assertIn("URL " + "https://api.ceskadigitalniknihovna.cz/search/api/client/v7.0/items/uuid:mzk-kopie/ocr/text", out)
        self.assertIn("neveřejných 1", out)
        self.assertEqual(sorted(os.listdir(self.path("pracovni", "dnnt", "ocr"))), ["1932_48_dnnt_sho.txt"])

    def test_ocr_nezapise_mimo_slozku_ani_nepouzije_divny_pid(self):
        os.makedirs(self.path("pracovni", "dnnt"), exist_ok=True)
        with open(self.path("pracovni", "dnnt", "s.tsv"), "w", encoding="utf-8") as f:
            f.write("pid\tdatum\tstrana\tpristup\ttitul\tverejne\tknihovna\n"
                    "uuid:../../item/x\t1932\t48\tpublic\tAdresář\t\t\n"
                    "uuid:dobry\t1932\t49\tDNNT\tAdresář\tuuid:a/../b\tmzk\n")
        out = self.py("""
def get(url):
    print("URL", url)
    return b"text"
dnnt.get = get
dnnt.ocr(["pracovni/dnnt/s.tsv", "../../venku=uuid:abc"])
""")
        self.assertNotIn("..", "".join(r for r in out.splitlines() if r.startswith("URL")))
        self.assertEqual(os.listdir(self.path("pracovni", "dnnt", "ocr")), ["venku.txt"])
        self.assertFalse(os.path.exists(self.path("venku.txt")))


class TestMza(Projekt):
    """mza.py snimek bez sítě: curl i stránka knihy jsou nahrazené."""

    def snimek(self, data, kod=0):
        """Stáhne snímek do pracovni/x.jpg; podvržený curl zapíše `data` a vrátí `kod`."""
        p = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", f"""
import subprocess, sys; sys.path.insert(0, 'tools'); import mza
mza.scan = lambda mid, n: ({{"stavy": ["0"], "dzi": ["https://x/Deepzoom=a.dzi"], "jmena": ["a"]}}, 1)
def curl(args, **kw):
    open(args[args.index("-o") + 1], "wb").write({data!r})
    return subprocess.CompletedProcess(args, {kod}, "", "")
mza.slusne.curl = curl
mza.snimek(1, 1, "pracovni/x.jpg")
"""], cwd=self.root, capture_output=True, text=True, encoding="utf-8")
        return p.returncode

    def setUp(self):
        super().setUp()
        os.makedirs(self.path("pracovni"), exist_ok=True)
        with open(self.path("pracovni", "x.jpg"), "wb") as f:
            f.write(b"stary snimek")

    def obsah(self):
        with open(self.path("pracovni", "x.jpg"), "rb") as f:
            return f.read()

    def test_chyba_curl_necha_stary_snimek(self):
        self.assertNotEqual(self.snimek(b"", 22), 0)
        self.assertEqual(self.obsah(), b"stary snimek")

    def test_html_misto_obrazku_necha_stary_snimek(self):
        self.assertNotEqual(self.snimek(b"<html>chyba</html>"), 0)
        self.assertEqual(self.obsah(), b"stary snimek")

    def test_uspech_prepise_snimek_a_neuklada_docasny_soubor(self):
        self.assertEqual(self.snimek(JPEG), 0)
        self.assertEqual(self.obsah(), JPEG)
        self.assertEqual(os.listdir(self.path("pracovni")), ["x.jpg"])


class TestTrebon(Projekt):
    """trebon.py snimek bez sítě: podvržený server dlaždic, ImageMagick nahrazený (jen se počítá)."""

    def snimek(self, dlazdice):
        """`dlazdice(t, x, y)` vrací tělo odpovědi; vrátí (návratový kód, počet dotazů na dlaždice, výstup)."""
        p = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", f"""
import subprocess, sys; sys.path.insert(0, 'tools'); import trebon
JPEG = {JPEG!r}
dotazy = []
def get(path, referer=None, binary=False):
    if "isrv8.cgi" not in path:
        return ('showImage("x","tok")', path)
    t, x, y = (int(v) for v in path.rsplit(".", 1)[1].split("-"))
    dotazy.append(1)
    return ({dlazdice}), path
trebon.get = get
trebon.magick = lambda: "magick"
trebon.subprocess.run = lambda *a, **k: subprocess.CompletedProcess(a, 0, "", "")
try:
    trebon.snimek(1, 1, "pracovni/x.jpg")
finally:
    print("DOTAZU", len(dotazy))
"""], cwd=self.root, capture_output=True, text=True, encoding="utf-8")
        return p.returncode, int(re.search(r"DOTAZU (\d+)", p.stdout).group(1)), p.stdout + p.stderr

    def test_snimek_slepi_existujici_dlazdice(self):
        rc, n, out = self.snimek("JPEG if t <= 3 and x < 2 and y < 2 else b''")
        self.assertEqual(rc, 0, out)
        self.assertEqual(n, 3 + 2 * 3 + 1)   # úrovně 2–4, dva řádky po 2 + konec řádku, prázdný třetí řádek

    def test_html_misto_dlazdice_zastavi_hned(self):
        rc, n, out = self.snimek("b'<html>chyba</html>' if t > 2 else JPEG")
        self.assertNotEqual(rc, 0)
        self.assertLess(n, 5)
        self.assertIn("něco jiného než obrázek", out)

    def test_nekonecne_urovne_maji_strop(self):
        rc, n, out = self.snimek("JPEG")
        self.assertNotEqual(rc, 0)
        self.assertLessEqual(n, 13)
        self.assertNotIn("Traceback", out)


@unittest.skipUnless(shutil.which("bash"), "chybí bash")
class TestMatricula(Projekt):
    """matricula_dl.sh a matricula_batch.sh bez sítě: curl v PATH je podvržený a vrací obsah souboru VRAT."""
    URL = "https://img.data.matricula-online.eu/x.jpg?csrf=abc&ctrl=1"

    def setUp(self):
        super().setUp()
        self.bin = self.path("bin")
        os.makedirs(self.bin)
        with open(os.path.join(self.bin, "curl"), "w") as f:
            f.write('#!/bin/bash\nwhile [ "$1" ]; do [ "$1" = -o ] && cp "$VRAT" "$2"; shift; done\nexit $KOD\n')
        os.chmod(os.path.join(self.bin, "curl"), 0o755)
        os.makedirs(self.path("pracovni"), exist_ok=True)

    def spust(self, data, kod, *args):
        with open(self.path("vrat"), "wb") as f:
            f.write(data)
        env = dict(os.environ, PATH=self.bin + os.pathsep + os.environ["PATH"], VRAT=self.path("vrat"), KOD=str(kod),
                   SLUSNE_DIR=self.path("slusne"))
        return subprocess.run(["bash", *args], cwd=self.root, env=env, capture_output=True, text=True, encoding="utf-8")

    def test_chyba_curl_vrati_chybu_a_necha_stary_snimek(self):
        with open(self.path("pracovni", "x.jpg"), "wb") as f:
            f.write(b"stary snimek")
        p = self.spust(b"", 22, "tools/matricula_dl.sh", self.URL, "pracovni/x.jpg")
        self.assertEqual(p.returncode, 1, p.stderr)
        with open(self.path("pracovni", "x.jpg"), "rb") as f:
            self.assertEqual(f.read(), b"stary snimek")
        self.assertEqual(os.listdir(self.path("pracovni")), ["x.jpg"])

    def test_html_misto_obrazku_se_neulozi(self):
        p = self.spust(b"<html>Forbidden</html>", 0, "tools/matricula_dl.sh", self.URL, "pracovni/x.jpg")
        self.assertEqual(p.returncode, 1, p.stderr)
        self.assertEqual(os.listdir(self.path("pracovni")), [])

    def test_obrazek_se_ulozi(self):
        p = self.spust(JPEG, 0, "tools/matricula_dl.sh", self.URL, "pracovni/x.jpg")
        self.assertEqual(p.returncode, 0, p.stderr)
        with open(self.path("pracovni", "x.jpg"), "rb") as f:
            self.assertEqual(f.read(), JPEG)

    def test_davka_skonci_chybou_u_prvniho_nestazeneho_snimku(self):
        with open(self.path("urls.txt"), "w") as f:
            f.write(f"1 {self.URL}\n2 {self.URL}\n")
        p = self.spust(b"", 22, "tools/matricula_batch.sh", "urls.txt", "pracovni/kniha")
        self.assertEqual(p.returncode, 1, p.stderr)
        self.assertEqual(p.stderr.count("nevrátila obrázek"), 1, p.stderr)
        self.assertEqual(os.listdir(self.path("pracovni")), [])


class TestIpr(Projekt):
    """ipr_praha.py serie bez sítě: služba IPR, převod souřadnic i volání vyrez.py a zapis.py jsou nahrazené."""

    def serie(self, odpoved, *args, zapis_kod=0):
        """Pustí `serie` s podvrženou odpovědí služby; vrací (kód, výstup)."""
        p = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", f"""
import subprocess, sys; sys.path.insert(0, 'tools'); import ipr_praha
ipr_praha.get = lambda url, binary=False: {odpoved!r}
ipr_praha.sjtsk = lambda lat, lon: (-740000 - lat, -1040000 - lon)
def run(cmd, **kw):
    if "zapis.py" in cmd[2]:
        print("ZAPIS", kw.get("input"))
    return subprocess.CompletedProcess(cmd, {zapis_kod} if "zapis.py" in cmd[2] else 0, "", "chyba zápisu")
ipr_praha.subprocess.run = run
sys.argv = ["ipr_praha.py", "serie", *{list(args)!r}, "--jen", "herget_1791"]
ipr_praha.main()
"""], cwd=self.root, capture_output=True, text=True, encoding="utf-8")
        return p.returncode, p.stdout + p.stderr

    def soubory(self):
        return sorted(os.listdir(self.path("pracovni", "ipr")))

    def test_ruzne_stredy_se_neprepisi(self):
        self.assertEqual(self.serie(JPEG, "1,1", "80", "1")[0], 0)
        self.assertEqual(self.serie(JPEG, "2,2", "80", "1")[0], 0)
        self.assertEqual(self.soubory(), ["herget_1791_r80_1px_740001_1040001.jpg", "herget_1791_r80_1px_740002_1040002.jpg"])

    def test_chybova_odpoved_neni_obrazek(self):
        kod, out = self.serie(b'{"error": {"code": 500, "message": "' + b"x" * 500 + b'"}}', "1,1", "80", "1")
        self.assertEqual(kod, 1, out)
        self.assertIn("CHYBA", out)
        self.assertEqual(self.soubory(), [])

    def test_obrazek_jine_velikosti_je_chyba(self):
        kod, out = self.serie(JPEG, "1,1", "80", "2")
        self.assertEqual(kod, 1, out)
        self.assertIn("1×1 px místo 2×2", out)
        self.assertEqual(self.soubory(), [])

    def test_zapsana_mapa_ma_vyrez(self):
        kod, out = self.serie(JPEG, "1,1", "80", "1", "--zapsat", "dum")
        self.assertEqual(kod, 0, out)
        polozka = json.loads(out.split("ZAPIS ", 1)[1].splitlines()[0])
        self.assertEqual(polozka["vyrez"], {"crs": "EPSG:5514", "bbox": [-740081.0, -1040081.0, -739921.0, -1039921.0]})

    def test_selhany_zapis_do_map_vrati_chybu(self):
        kod, out = self.serie(JPEG, "1,1", "80", "1", "--zapsat", "dum", zapis_kod=1)
        self.assertEqual(kod, 1, out)
        self.assertIn("mapy.json selhal", out)


class TestCuzkRady(Projekt):
    """cuzk_archiv.py rady bez sítě: klady a hledání rastrů jsou podvržené."""

    def test_vojenska_sekce_a_list_bez_skenu(self):
        klady = {"results": [
            {"layerId": 5, "layerName": "archiv_nespojene_toposekce_klady", "attributes": {
                "NAZEV_JEDNOTKY": "Topografická sekce 1 : 25 000", "KLD75": "4453", "KLD25no": "5|6"}},
            {"layerId": 9, "layerName": "archiv_nespojene_kultury_klady", "attributes": {"SKENY": "Null"}}]}
        p = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", f"""
import sys; sys.path.insert(0, 'tools'); import cuzk_archiv
cuzk_archiv.mista.stred = lambda m: (49.0, 15.0)
cuzk_archiv.klady = lambda lat, lon: {klady!r}
def archiv(cesta, params, binary=False):
    vzor = params["where"].split("%")[1]
    return {{"features": [{{"attributes": {{"OBJECTID": 1, "Name": vzor}}}}]}}
cuzk_archiv.archiv = archiv
cuzk_archiv.rady("x")
"""], cwd=self.root, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("→ export nonstable 1 D1_21__4453-5 | 1 D1_21__4453-6", p.stdout)
        self.assertIn("mapa kultur:\n   → list není naskenovaný", p.stdout)

    def test_odkaz_na_list_podle_rady(self):
        p = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", """
import sys; sys.path.insert(0, 'tools'); import cuzk_archiv
for n in ("D6-1_Trhove_Sviny_9-1_1953", "B2_a_6C_570-1_1", "BUD286018270A01A"):
    print(cuzk_archiv.odkaz_listu(n))
"""], cwd=self.root, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(p.stdout.split(), [
            "https://ags.cuzk.gov.cz/archiv/openmap.html?typ=sm5&idrastru=D6-1_Trhove_Sviny_9-1_1953",
            "https://ags.cuzk.gov.cz/archiv/openmap.html?typ=cioc&idrastru=B2_a_6C_570-1_1",
            "https://ags.cuzk.gov.cz/archiv/"])


class TestCuzkLms(Projekt):
    """cuzk_archiv.py lms --nahled bez sítě: katalog a export snímků jsou podvržené."""

    def test_snimek_nejblize_stredu_a_okraj_filmu_preskoci(self):
        p = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", """
import io, json, sys; sys.path.insert(0, 'tools'); import cuzk_archiv
from PIL import Image
def jpeg(jas):
    b = io.BytesIO(); Image.new("L", (10, 10), jas).save(b, "JPEG"); return b.getvalue()
def ctverec(cx, oid, rok):   # snímek 1000 m široký se středem v cx
    return {"attributes": {"OBJECTID": oid, "Name": f"M.{rok}.R.{oid}"},
            "geometry": {"rings": [[[cx - 500, -500], [cx + 500, -500], [cx + 500, 500], [cx - 500, 500]]]}}
cuzk_archiv.mista.stred = lambda m: (49.0, 15.0)
cuzk_archiv.mista.sjtsk = lambda lat, lon: (0.0, 0.0)
CERNY = {2}   # snímek 2 má místo jen na okraji filmu
def archiv(cesta, params, binary=False):
    if cesta.endswith("query"):
        return {"features": [ctverec(400, 1, 1949), ctverec(100, 2, 1952), ctverec(300, 3, 1952),
                             ctverec(450, 4, 1966)]}
    oid = json.loads(params["mosaicRule"])["lockRasterIds"][0]
    print("export", oid)
    return jpeg(0 if oid in CERNY else 128)
cuzk_archiv.archiv = archiv
cuzk_archiv.lms("x", nahled=True)
"""], cwd=self.root, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(re.findall(r"export (\d)", p.stdout), ["1", "2", "3", "4"])   # 1952: nejdřív bližší 2, pak 3
        ulozene = sorted(os.listdir(os.path.join(self.root, "pracovni", "lms")))
        self.assertEqual(ulozene, ["lms_1949_M.1949.R.1.jpg", "lms_1952_M.1952.R.3.jpg", "lms_1966_M.1966.R.4.jpg"])
        self.assertIn("do PDF ani na web ne", p.stdout)


class TestOrtofota(Projekt):
    """ortofota.py serie bez sítě: služby ČÚZK a krajů, RÚIAN i volání vyrez.py a zapis.py jsou nahrazené.
    Snímek = JPEG doplněný nulami nad práh prázdného obrázku, prázdný = holý JPEG."""

    def serie(self, snimky, *args, kraj=35, chyba=None, neuplne=()):
        """snimky = klíče vrstev (cuzk_2004, jc_2003, …), které u domu mají snímek, neuplne = z nich ty, které pokrývají
        jen část výřezu (zbytek černý); vrací (kód, výstup)."""
        p = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", f"""
import os, subprocess, sys; sys.path.insert(0, 'tools'); import ortofota
JPEG = {JPEG!r}
SNIMKY = {sorted(snimky)!r}
ortofota.PRAZDNY_B_NA_PX = len(JPEG) + 1
ortofota.mista.stred = lambda m: (49.0, 15.0)
ortofota.mista.sjtsk = lambda lat, lon: (-740000.0, -1040000.0)
ortofota.kraj = lambda lat, lon: {kraj!r}
def get(url, params, binary=False):
    if {chyba!r} and {chyba!r} in url + str(params.get("LAYERS")):
        return b'<ServiceExceptionReport>chyba</ServiceExceptionReport>'
    print("DOTAZ", url, params.get("LAYERS", ""))
    klic = [k for k, v in ortofota.vrstvy().items()
            if (v.adresy == url.removesuffix("/export") or url.removesuffix("/export") in v.adresy)
            and (url != ortofota.CUZK_WMS or str(v.rok) == params["LAYERS"])]
    plny = klic and klic[0] in SNIMKY and (klic[0] != "jmk_2000" or "Vyskov" in url)
    return JPEG + bytes(len(JPEG) + 10) if plny else JPEG
ortofota.get = get
def run(cmd, **kw):
    if cmd[-1] == "info:":   # podíl černé v ImageMagicku
        neuplny = any(os.path.basename(cmd[1]).startswith(k + "_") for k in {sorted(neuplne)!r})
        return subprocess.CompletedProcess(cmd, 0, "0.6" if neuplny else "0", "")
    if "zapis.py" in cmd[2]:
        print("ZAPIS", kw.get("input"))
    return subprocess.CompletedProcess(cmd, 0, "", "")
ortofota.subprocess.run = run
sys.argv = ["ortofota.py", "serie", "Horní Lhota 12", "80", "1", *{list(args)!r}]
ortofota.main()
"""], cwd=self.root, capture_output=True, text=True, encoding="utf-8")
        return p.returncode, p.stdout + p.stderr

    def soubory(self):
        return sorted(f.split("_r80")[0] for f in os.listdir(self.path("pracovni", "ortofota")))

    def test_kraj_jen_roky_ktere_cuzk_nema(self):
        kod, out = self.serie({"cuzk_2004", "jc_2003", "jc_2004", "jc_2008"})
        self.assertEqual(kod, 0, out)
        self.assertEqual(self.soubory(), ["cuzk_2004", "jc_2003", "jc_2008"])
        self.assertNotIn("orto2004", out)   # rok, který má ČÚZK, se kraje vůbec neptá
        self.assertNotIn("kr-plzensky", out)   # jiný kraj taky ne

    def test_rok_s_vice_okresy_zkusi_dalsi(self):
        kod, out = self.serie({"jmk_2000"}, kraj=116)
        self.assertEqual(kod, 0, out)
        self.assertEqual(self.soubory(), ["jmk_2000"])
        self.assertIn("Blansko_2000", out)

    def test_zapise_jen_cuzk_s_citaci(self):
        kod, out = self.serie({"cuzk_2004", "jc_2003"}, "--zapsat", "dum")
        self.assertEqual(kod, 0, out)
        zapisy = [json.loads(r.split("ZAPIS ", 1)[1]) for r in out.splitlines() if r.startswith("ZAPIS ")]
        self.assertEqual([z["img"] for z in zapisy], ["mapa_dum_cuzk_2004"])
        self.assertEqual(zapisy[0]["zdroj"], "ČÚZK, 2004, archivní ortofoto ČR (CC BY 4.0)")
        self.assertEqual(zapisy[0]["vyrez"], {"crs": "EPSG:5514", "bbox": [-740080.0, -1040080.0, -739920.0, -1039920.0]})
        self.assertIn("nezapsáno jc_2003", out)

    def test_neuplny_snimek_nezapise(self):
        kod, out = self.serie({"cuzk_2004", "cuzk_2007"}, "--zapsat", "Ves z letadla 1952–dnes", neuplne={"cuzk_2004"})
        self.assertEqual(kod, 0, out)
        zapisy = [json.loads(r.split("ZAPIS ", 1)[1]) for r in out.splitlines() if r.startswith("ZAPIS ")]
        self.assertEqual([z["img"] for z in zapisy], ["mapa_ves_z_letadla_1952_dnes_cuzk_2007"])
        self.assertEqual(zapisy[0]["skupina"], "Ves z letadla 1952–dnes")
        self.assertIn("neúplné cuzk_2004", out)

    def test_chyba_sluzby_konci_kodem_1(self):
        kod, out = self.serie({"cuzk_2004"}, chyba="2005")
        self.assertEqual(kod, 1, out)
        self.assertIn("CHYBA   cuzk_2005", out)
        self.assertEqual(self.soubory(), ["cuzk_2004"])


class TestMista(Projekt):
    """mista.py okoli/parcely bez sítě: odpovědi RÚIAN podstrčené místo urlopen."""

    def spust(self, kod):
        return subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", "import sys; sys.path.insert(0, 'tools')\n" + kod],
                              cwd=self.root, capture_output=True, text=True, encoding="utf-8")

    def okoli(self, adresy, rucne):
        kod = (f"import mista, sys\nADR = {adresy!r}\n"
               "mista.adresni_mista = lambda d, p, o='': [{'attributes': {'adresa': a}, 'geometry': {'y': y, 'x': x}}"
               " for a, y, x, _ in ADR[:2 if d == 'Dvojí 1' else 1]]\n"
               "mista.v_obdelniku = lambda *a: [{'attributes': {'adresa': a, 'stavebniobjekt': so}, 'geometry': {'y': y, 'x': x}} for a, y, x, so in ADR]\n"
               f"sys.argv = ['mista.py', 'okoli', {rucne!r}, '80']; mista.main()")
        return self.spust(kod)

    ADRESY = [("Dlouhá 12/3, Lhota", 49.0, 15.0, 7), ("Krátká 12/1, Lhota", 49.0001, 15.0, 7),
              ("Polní 14, Lhota", 49.0002, 15.0, 8), ("Daleká 99, Lhota", 49.00096, 15.0, 9)]   # 107 m na sever

    def test_okoli_jen_do_polomeru_a_roh_podle_budovy(self):
        p = self.okoli(self.ADRESY, "Dlouhá 12/3")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertNotIn("Daleká", p.stdout)
        self.assertIn("3 adres do 80 m", p.stdout)
        self.assertRegex(p.stdout, r"Krátká 12/1 +11 m +← víc adres jedné budovy")
        self.assertRegex(p.stdout, r"Polní 14 +22 m\n")   # jiná budova: bez značky

    def test_vic_mist_se_stejnou_adresou_nevybere_nahodne(self):
        p = self.okoli(self.ADRESY, "Dvojí 1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("RÚIAN má 2 míst", p.stderr)
        self.assertIn("49.00010,15.00000", p.stderr)

    def stred(self, adresy, dotaz):
        """mista.stred s podstrčeným RÚIAN: adresy = [(adresa, lat, lon)], adresní místo „dotaz“ RÚIAN nezná."""
        kod = (f"import mista\nADR = {adresy!r}\nmista.adresni_mista = lambda d, p, o='': []\n"
               "mista.ruian_q = lambda v, w, p, g=False: [{'attributes': {'adresa': a}, 'geometry': {'y': y, 'x': x} if y else None}"
               " for a, y, x in ADR]\n"
               f"print(mista.stred({dotaz!r}))")
        return self.spust(kod)

    OBCE = [("Záhumenní 334, 74791 Štítina", 49.0, 18.0), ("Havlíčkova 297, 74791 Štítina", 49.2, 18.2),
            ("Opavská 5, 74791 Štítina", 49.1, 18.1),
            ("Polní 2, 74791 Horní Štítina", 50.0, 15.0),                # jiná obec, končí stejně
            ("Štítina 7, 53825 Miřetice", 50.5, 15.5),                   # část bez ulic pod jinou obcí
            ("Hlavní 1, Štítina, 12345 Velkov", 50.7, 15.7)]             # část obce s ulicemi

    def test_evidencni_cislo_jen_mezi_ev_cisly(self):
        """„Osada ev. 5“ najde „č.ev. 5, PSČ Osada“, ne čp. 5; dotaz bez značky dál jen čp."""
        kod = ("import mista\n"
               "for d in ('Kružberk ev. 8', 'Strachaly č. ev. 12', 'Petrov ev. č. 5', 'Petrov č.ev.5', 'Petrov 5'):\n"
               "    print(mista.vzory_adresy(d))\n")
        p = self.spust(kod)
        self.assertEqual(p.returncode, 0, p.stderr)
        kruzberk, strachaly, ev_c, bez_mezery, cp = p.stdout.splitlines()
        self.assertIn("'č.ev. 8, % Kružberk'", kruzberk)
        self.assertIn("'Strachaly č.ev. 12,%'", strachaly)
        self.assertEqual(ev_c, bez_mezery)
        self.assertNotIn("č.p.", ev_c)
        self.assertNotIn("č.ev.", cp)
        self.assertIn("'č.p. 5, % Petrov'", cp)

    def test_stred_obce_podle_adresnich_bodu(self):
        p = self.stred(self.OBCE[:4], "Štítina")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("střed obce: Štítina, 74791 Štítina", p.stdout)
        self.assertIn("(49.1, 18.1)", p.stdout)   # medián, Horní Štítina se nepočítá

    def test_stejnojmenne_obce_a_casti_nevybere_nahodne(self):
        p = self.stred(self.OBCE, "Štítina")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("RÚIAN má 3 obcí nebo částí", p.stderr)
        self.assertIn("Štítina, 53825 Miřetice   50.50000,15.50000", p.stderr)
        self.assertIn("Štítina, 12345 Velkov", p.stderr)

    def test_obec_s_vice_psc_je_jedna_a_bod_bez_polohy_nevadi(self):
        p = self.stred(self.OBCE[:3] + [("Lesní 1, 74792 Štítina", 49.12, 18.12), ("Polní 9, 74791 Štítina", None, None)],
                       "Štítina")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("střed obce: Štítina, 74791/74792 Štítina", p.stdout)

    def test_adresa_s_obci_za_carkou_a_velikost_pismen(self):
        dotazy = ("import mista\nW = []\n"
                  "def q(v, w, p, g=False):\n    W.append(w)\n    return [] if 'UPPER' not in w else ["
                  "{'attributes': {'adresa': 'Na kopečku 1283/4, Libeň, 18000 Praha 8'}, 'geometry': {'y': 50.1, 'x': 14.5}},"
                  "{'attributes': {'adresa': 'Na Kopečku 4, 47101 Bílá Praha'}, 'geometry': {'y': 49.0, 'x': 15.0}}]\n"
                  "mista.ruian_q = q\nprint(mista.stred('Na Kopečku 4, Praha'))\nprint(any('UPPER' in w for w in W))")
        p = self.spust(dotazy)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("střed: Na kopečku 1283/4, Libeň, 18000 Praha 8", p.stdout)   # „Bílá Praha“ není Praha
        self.assertIn("True", p.stdout)

    def test_osada_bez_ulic_patri_k_obci_podle_nazvu_pred_cislem(self):
        p = self.spust("import mista\n"
                       "print(mista.v_obci('Levín 19, 26701 Králův Dvůr', 'Levín'), mista.v_obci('č.p. 1, 29501 Bílá Hlína', 'Hlína'),"
                       " mista.v_obci('Dlouhá 12, Beroun-Zavadilka, 26601 Beroun', 'Beroun'))")
        self.assertEqual(p.stdout.split(), ["True", "False", "True"], p.stderr)

    def test_neznama_adresa_s_cislem_neni_obec(self):
        p = self.stred(self.OBCE, "Štítina 999")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("RÚIAN „Štítina 999“ nezná", p.stderr)


class TestNovyProjekt(Projekt):

    def test_projekt_ma_tabulku_podminek(self):
        self.assertEqual(self.text("tools", "podminky.json"), open(os.path.join(SKILL, "tools", "podminky.json"), encoding="utf-8").read())
        self.napln()
        os.remove(self.path("tools", "podminky.json"))   # bez tabulky nesmí nástroje potichu pustit všechno
        p = self.nastroj("podminky.py", "obrazky")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Tabulka podmínek archivů", p.stderr)

    def test_aktualizace_neprepise_data(self):
        self.napln()
        pred = self.text("data", "domy.py"), self.text("data", "zaznamy.json")
        p = subprocess.run([sys.executable, "-I", os.path.join(SKILL, "tools", "novy_projekt.py"), self.root],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual((self.text("data", "domy.py"), self.text("data", "zaznamy.json")), pred)

    def test_aktualizace_zazalohuje_upraveny_nastroj(self):
        with open(self.path("tools", "vyrez.py"), "a", encoding="utf-8") as f:
            f.write("# vlastní úprava\n")
        p = self.aktualizuj()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("Nástroje aktualizovány (1)", p.stdout)
        zalohy = [d for d in os.listdir(self.path("pracovni")) if d.startswith("zaloha_tools_")]
        self.assertEqual(len(zalohy), 1)
        self.assertTrue(self.text("pracovni", zalohy[0], "vyrez.py").endswith("# vlastní úprava\n"))
        self.assertNotIn("vlastní úprava", self.text("tools", "vyrez.py"))   # nástroj je zase ze skillu

    def test_sablony_webu_dostanou_spravne_jmeno(self):
        """package.json a .npmrc jsou ve skillu pod jiným jménem (adresář pluginů), v projektu pod původním."""
        sablona = os.path.join(SKILL, "template", "web", "package.sablona.json")
        self.assertEqual(self.text("web", "package.json"), open(sablona, encoding="utf-8", newline="").read())
        self.assertTrue(os.path.isfile(self.path("web", ".npmrc")))
        self.assertFalse(os.path.lexists(self.path("web", "package.sablona.json")))
        self.assertFalse(os.path.lexists(self.path("web", "npmrc.sablona")))
        with open(self.path("web", "package.json"), "a", encoding="utf-8") as f:
            f.write("\n")   # starší verze v projektu → aktualizace ji zazálohuje pod jménem package.json
        p = self.aktualizuj()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        zalohy = [d for d in os.listdir(self.path("pracovni")) if d.startswith("zaloha_web_")]
        self.assertTrue(os.path.isfile(self.path("pracovni", zalohy[0], "package.json")))
        self.assertEqual(self.text("web", "package.json"), open(sablona, encoding="utf-8", newline="").read())

    def test_aktualizace_neprepise_vlastni_stranku_doplnek_ani_menu(self):
        vlastni = {("web", "src", "pages", "sousede.astro"): "---\nimport Base from '../layouts/Base.astro';\n---\n<Base title=\"Sousedé\"><h1>Sousedé</h1></Base>\n",
                   ("web", "src", "doplnky", "tlacitko.astro"): "{Astro.props.misto === 'paticka' && <> · <a href=\"/sousede/\">Sousedé</a></>}\n",
                   ("web", "src", "doplnky", "sousede.json"): '[{"cp": "12", "rok": 1850}]\n'}
        for cesta, obsah in vlastni.items():
            os.makedirs(self.path(*cesta[:-1]), exist_ok=True)
            with open(self.path(*cesta), "w", encoding="utf-8", newline="") as f:
                f.write(obsah)
        p = self.nastroj("zapis.py", "web", "menu", "-", vstup='{"navic": [{"url": "/sousede/", "nazev": "Sousedé", "skupina": 1}]}')
        self.assertEqual(p.returncode, 0, p.stderr)
        web = self.text("data", "web.json")
        with open(self.path("web", "src", "layouts", "Base.astro"), "a", encoding="utf-8") as f:
            f.write("<!-- starší verze -->\n")   # starší projekt: šablona se od skillu liší
        p = self.aktualizuj()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("Web aktualizován na novou šablonu (1 souborů)", p.stdout)
        for cesta, obsah in vlastni.items():
            self.assertEqual(self.text(*cesta), obsah)
        self.assertEqual(self.text("data", "web.json"), web)
        sablona = os.path.join(SKILL, "template", "web", "src", "layouts", "Base.astro")
        with open(sablona, encoding="utf-8", newline="") as f:
            self.assertEqual(self.text("web", "src", "layouts", "Base.astro"), f.read())
        zaloha = [d for d in os.listdir(self.path("pracovni")) if d.startswith("zaloha_web_")]
        zalohovano = [os.path.relpath(os.path.join(k, f), self.path("pracovni", zaloha[0]))
                      for k, _, soubory in os.walk(self.path("pracovni", zaloha[0])) for f in soubory]
        self.assertEqual(zalohovano, [os.path.join("src", "layouts", "Base.astro")])

    def test_aktualizace_beze_zmen_nezalohuje(self):
        p = self.aktualizuj()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertNotIn("Nástroje aktualizovány", p.stdout)

    def aktualizuj(self, cil=None):
        return subprocess.run([sys.executable, "-I", os.path.join(SKILL, "tools", "novy_projekt.py"), cil or self.root],
                              capture_output=True, text=True, encoding="utf-8")

    def venku(self):
        """Složka mimo projekt, kam by zápis přes odkaz utekl."""
        d = os.path.join(self.tmp, "venku")
        os.makedirs(d, exist_ok=True)
        return d

    @unittest.skipIf(os.name == "nt", "symlinky na Windows chtějí práva správce")
    def test_slozka_data_jako_odkaz_projekt_nezmeni(self):
        novy = os.path.join(self.tmp, "Novy")
        os.makedirs(novy)
        os.symlink(self.venku(), os.path.join(novy, "data"))
        p = self.aktualizuj(novy)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("data → ", p.stderr)
        self.assertEqual(os.listdir(self.venku()), [])
        self.assertEqual(os.listdir(novy), ["data"])

    @unittest.skipIf(os.name == "nt", "symlinky na Windows chtějí práva správce")
    def test_skill_verze_jako_odkaz_se_nahradi_souborem(self):
        cizi = os.path.join(self.venku(), "cizi.txt")
        with open(cizi, "w") as f:
            f.write("nedotknutelné")
        os.remove(self.path(".skill_verze"))
        os.symlink(cizi, self.path(".skill_verze"))
        self.assertEqual(self.aktualizuj().returncode, 0)
        self.assertFalse(os.path.islink(self.path(".skill_verze")))
        with open(cizi) as f:
            self.assertEqual(f.read(), "nedotknutelné")

    @unittest.skipIf(os.name == "nt", "symlinky na Windows chtějí práva správce")
    def test_odkazy_v_pracovni_a_skills_jsou_v_poradku(self):
        os.symlink(self.venku(), self.path("pracovni", "dum_sousedu"))
        os.makedirs(self.path(".claude", "skills"), exist_ok=True)
        os.symlink(SKILL, self.path(".claude", "skills", "dejiny-domu"))
        p = self.aktualizuj()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(os.listdir(self.venku()), [])

    @unittest.skipIf(os.name == "nt", "symlinky na Windows chtějí práva správce")
    def test_settings_jako_odkaz_se_neprepise(self):
        cizi = os.path.join(self.venku(), "settings.json")
        with open(cizi, "w") as f:
            f.write("{}")
        os.remove(self.path(".claude", "settings.json"))
        os.symlink(cizi, self.path(".claude", "settings.json"))
        p = self.aktualizuj()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("hook hlidac.py nepřidán", p.stdout)
        self.assertEqual(open(cizi).read(), "{}")

    def test_nastroje_zkopirovane(self):
        for f in ("zapis.py", "kontrola.py", "export_web.py", "mza.py", "zdravi.py"):
            self.assertTrue(os.path.exists(self.path("tools", f)), f)


class TestOcrHledej(Projekt):
    """ocr_hledej.py v projektu: zápis pravidel data/ocr_zameny.json (pridej / odeber) a hledání podle nich."""

    def pravidla(self):
        return self.path("data", "ocr_zameny.json")

    def bajty(self):
        with open(self.pravidla(), "rb") as f:
            return f.read()

    def test_pridej_zalozi_soubor_a_hledej_ho_pouzije(self):
        with open(self.path("pracovni", "ocr.txt"), "w", encoding="utf-8") as f:
            f.write("Wenzel aus Gansbauben\n")
        p = self.nastroj("ocr_hledej.py", "hledej", "Gansbauden")
        self.assertNotIn("Gansbauben", p.stdout)   # bez pravidla nic (ſ by našla už výchozí rovnocennost)
        p = self.nastroj("ocr_hledej.py", "pridej", "zamena", "d", "b")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("přidáno", p.stdout)
        self.assertEqual(self.data("ocr_zameny"), {"zameny": {"d": ["b"]}})
        p = self.nastroj("ocr_hledej.py", "hledej", "Gansbauden")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("Gansbauden\tGansbauben\t1×\tpracovni/ocr.txt:1", p.stdout.replace(os.sep, "/"))

    def test_rovnocennost_pridej_odeber(self):
        p = self.nastroj("ocr_hledej.py", "odeber", "rovnocennost", "prehlasky")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(self.data("ocr_zameny"), {"volby": {"rovnocennosti": {"prehlasky": False}}})
        p = self.nastroj("ocr_hledej.py", "pravidla")
        self.assertIn("Volby: deleni_slova=ano, chybi_prvni_pismeno=ne", p.stdout)   # výchozí, i bez zápisu
        self.assertIn("- prehlasky", p.stdout)
        self.assertIn("+ dlouhe_s", p.stdout)
        p = self.nastroj("ocr_hledej.py", "pridej", "rovnocennost", "prehlasky")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(self.data("ocr_zameny"), {})
        p = self.nastroj("ocr_hledej.py", "odeber", "rovnocennost", "vse")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(self.data("ocr_zameny"), {"volby": {"rovnocennosti": False}})
        with open(self.path("pracovni", "ocr.txt"), "w", encoding="utf-8") as f:
            f.write("x\n")
        p = self.nastroj("ocr_hledej.py", "hledej", "Gansbauden")
        self.assertIn("rovnocennosti: žádné", p.stderr)
        pred = self.bajty()
        p = self.nastroj("ocr_hledej.py", "pridej", "rovnocennost", "nesmysl")
        self.assertNotEqual(p.returncode, 0)
        self.assertNotIn("Traceback", p.stderr)
        self.assertEqual(self.bajty(), pred)

    def test_pridej_zamena_pokryta_rovnocennosti(self):
        p = self.nastroj("ocr_hledej.py", "pridej", "zamena", "s", "ſ")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("už pokryto výchozí rovnocenností dlouhe_s, uloženo pro případ vypnutí", p.stdout)
        self.assertEqual(self.data("ocr_zameny"), {"zameny": {"s": ["ſ"]}})
        self.nastroj("ocr_hledej.py", "odeber", "rovnocennost", "dlouhe_s")
        with open(self.path("pracovni", "ocr.txt"), "w", encoding="utf-8") as f:
            f.write("Wenzel aus Ganſbauden\n")
        p = self.nastroj("ocr_hledej.py", "hledej", "Gansbauden")
        self.assertIn("Gansbauden\tGanſbauden", p.stdout)   # uložené pravidlo platí i po vypnutí
        self.nastroj("ocr_hledej.py", "odeber", "zamena", "s", "ſ")
        p = self.nastroj("ocr_hledej.py", "hledej", "Gansbauden")
        self.assertIn("Ganſbauden", p.stdout)   # ſ = s platí vždy (velikost se nerozlišuje, ſ je malé s)

    def test_pridej_znovu_nic_nezmeni(self):
        self.nastroj("ocr_hledej.py", "pridej", "zamena", "s", "ſ")
        pred = self.bajty()
        p = self.nastroj("ocr_hledej.py", "pridej", "zamena", "s", "ſ")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("už tam je", p.stdout)
        self.assertEqual(self.bajty(), pred)

    def test_chybne_pravidlo_soubor_nezalozi(self):
        for args in (("zamena", "ab", "x"), ("skupina", "c", "x"), ("volba", "nesmysl"), ("volba", "tvary", "nic")):
            with self.subTest(args=args):
                p = self.nastroj("ocr_hledej.py", "pridej", *args)
                self.assertNotEqual(p.returncode, 0)
                self.assertNotIn("Traceback", p.stderr)
                self.assertFalse(os.path.exists(self.pravidla()))

    def test_odeber_smaze_cteni_i_prazdny_klic(self):
        self.nastroj("ocr_hledej.py", "pridej", "zamena", "s", "ſ", "f")
        self.nastroj("ocr_hledej.py", "pridej", "skupina", "ck", "&")
        p = self.nastroj("ocr_hledej.py", "odeber", "zamena", "s", "ſ")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(self.data("ocr_zameny"), {"zameny": {"s": ["f"]}, "skupiny": {"ck": ["&"]}})
        self.nastroj("ocr_hledej.py", "odeber", "zamena", "s", "f")
        self.assertEqual(self.data("ocr_zameny"), {"skupiny": {"ck": ["&"]}})

    def test_rozbity_soubor_pridej_neprepise(self):
        with open(self.pravidla(), "w", encoding="utf-8") as f:
            f.write('{"zameny": {"s": ["f",]}}')
        pred = self.bajty()
        p = self.nastroj("ocr_hledej.py", "pridej", "zamena", "s", "ſ")
        self.assertNotEqual(p.returncode, 0)
        self.assertNotIn("Traceback", p.stderr)
        self.assertEqual(self.bajty(), pred)

    def test_rozbity_soubor_hledej_skonci_hlaskou(self):
        with open(self.pravidla(), "w", encoding="utf-8") as f:
            f.write('{"zameny": {"s": "f"}}')
        p = self.nastroj("ocr_hledej.py", "hledej", "Gansbauden")
        self.assertEqual(p.returncode, 1)
        self.assertIn("data/ocr_zameny.json", p.stderr.replace(os.sep, "/"))
        self.assertNotIn("Traceback", p.stderr)

    def test_kandidati_nic_nezapise(self):
        with open(self.path("pracovni", "ocr.txt"), "w", encoding="utf-8") as f:
            f.write("Gan&bauden\n")
        p = self.nastroj("ocr_hledej.py", "kandidati", "Gansbauden")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("zamena s &", p.stdout)
        self.assertIn("nic jsem nezapsal", p.stderr)
        self.assertFalse(os.path.exists(self.pravidla()))

    def test_novy_projekt_pravidla_neprepise(self):
        self.nastroj("ocr_hledej.py", "pridej", "zamena", "s", "ſ")
        pred = self.bajty()
        p = subprocess.run([sys.executable, "-I", os.path.join(SKILL, "tools", "novy_projekt.py"), self.root],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(self.bajty(), pred)

    def test_vyloucit_a_volby(self):
        for args in (("vyloucit", "hald", "--proc", "Gänshalde: b→h"), ("volba", "deleni_slova"),
                     ("volba", "tvary", "presne")):
            p = self.nastroj("ocr_hledej.py", "pridej", *args)
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(self.data("ocr_zameny"), {"vyloucit": {"hald": "Gänshalde: b→h"},
                                                   "volby": {"deleni_slova": True, "tvary": "presne"}})
        p = self.nastroj("ocr_hledej.py", "pravidla")
        self.assertIn("Gänshalde", p.stdout)

    def test_soubezne_pridej_cekaji_na_zamek(self):
        drzi = subprocess.Popen([sys.executable, "-I", "-c", "import sys; sys.path.insert(0, 'tools')\n"
                                 "import zapis, time\nwith zapis.zamek('ocr_zameny'):\n    print('mam', flush=True)\n"
                                 "    time.sleep(1)"], cwd=self.root, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        self.assertEqual(drzi.stdout.readline().strip(), "mam")
        dalsi = [subprocess.Popen([sys.executable, "-I", self.path("tools", "ocr_hledej.py"), "pridej", "zamena", "s", c],
                                  cwd=self.root, stdout=subprocess.PIPE, stderr=subprocess.PIPE) for c in ("ſ", "f")]
        time.sleep(0.4)
        for d in dalsi:
            self.assertIsNone(d.poll(), "ocr_hledej.py nečekal na zámek")
        self.assertEqual(drzi.wait(), 0, drzi.stderr.read())
        for d in dalsi:
            self.assertEqual(d.wait(), 0, d.stderr.read())
        self.assertEqual(sorted(self.data("ocr_zameny")["zameny"]["s"]), ["f", "ſ"])


if __name__ == "__main__":
    unittest.main()
