"""Testy aron_search.py scitani (sčítací operáty obce v ARONu). Bez internetu."""
import contextlib, io, os, sys, unittest
from unittest import mock

TOOLS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "skills", "dejiny-domu", "tools")
sys.path.insert(0, TOOLS)
import aron_search  # noqa: E402

FOND = "Státní okresní archiv Ústí nad Orlicí: Okresní úřad Žamberk"
# zkrácené skutečné záznamy (8. 12. 2026)
ZAZNAMY = {
    "1890": [{"id": "a1890", "name": f"{FOND}, 1890", "description": "Žamberk (Senftenberg) čp. 1-31"},
             {"id": "les", "name": "Archivní oddělení Zámrsk: Velkostatek Žamberk, inv. č.: 1, 1890",
              "description": "Rejstřík dřeva - polesí Žamberk"}],
    "1921": [{"id": "a1921", "name": f"{FOND}, 1921", "description": "Žamberk: obvod č. I, II"}],
}


def listview(path, telo, navic=0):
    rok = next(f["value"] for f in telo["filters"] if f["field"] == "name")
    items = ZAZNAMY.get(rok, [])
    return {"items": items[telo["offset"]:telo["offset"] + telo["size"]], "count": len(items) + navic}


def detail(apu_id):
    rok = apu_id.removeprefix("a")
    return {"parent": {"description": "Soudní okres Žamberk",
                       "parent": {"description": f"Sčítání lidu {rok}", "parent": {"description": "Sčítací operáty"}}},
            "digitalObjects": [{"files": [{"type": "TILE"}] * 3}]}


def vystup(funkce, *argumenty):
    with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
        funkce(*argumenty)
    return out.getvalue(), err.getvalue()


class ScitaniTest(unittest.TestCase):

    def test_dotaz_po_rocich_najde_i_1921_s_obvody(self):
        with mock.patch.object(aron_search, "post", side_effect=listview) as volani, \
             mock.patch.object(aron_search, "detail", side_effect=detail):
            out, err = vystup(aron_search.scitani, "Žamberk")
        self.assertEqual(volani.call_count, len(aron_search.ROKY_SCITANI))   # jeden dotaz na rok, ne celá obec
        self.assertIn("a1890 | 1890 |", out)
        self.assertIn("a1921 | 1921 |", out)
        self.assertIn("Žamberk: obvod č. I, II | snímků 3", out)
        self.assertNotIn("polesí", out)
        self.assertEqual(err, "")

    def test_neuplny_rok_hlasi_varovani(self):
        def plny(path, telo):   # ARON hlásí víc záznamů, než vrátil (strop)
            return listview(path, telo, navic=1)
        with mock.patch.object(aron_search, "post", side_effect=plny), \
             mock.patch.object(aron_search, "detail", side_effect=detail):
            out, err = vystup(aron_search.scitani, "Žamberk")
        self.assertIn("výpis není úplný", err)
        self.assertIn("1890 (2 z 3)", err)


if __name__ == "__main__":
    unittest.main()
