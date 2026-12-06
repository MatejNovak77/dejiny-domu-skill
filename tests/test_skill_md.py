"""SKILL.md: platná hlavička YAML (jinak skill nenajde `npx skills` ani katalogy), velikost pod stropem, povinná pravidla."""
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "skills" / "dejiny-domu" / "SKILL.md"
MAX_BAJTU = 41_000   # SKILL.md se načte v každé session: strop nezvyšovat, zkrátit (CLAUDE.md, Texty pro Clauda)


class TestSkillMd(unittest.TestCase):
    def test_hlavicka_je_platny_yaml(self):
        try:
            import yaml
        except ImportError:
            self.skipTest("chybí PyYAML")
        hlavicka = SKILL.read_text(encoding="utf-8").split("---")[1]
        data = yaml.safe_load(hlavicka)
        self.assertEqual(data["name"], "dejiny-domu")
        self.assertTrue(data["description"])

    def test_velikost_pod_stropem(self):
        velikost = SKILL.stat().st_size
        self.assertLessEqual(velikost, MAX_BAJTU, f"SKILL.md má {velikost} B, strop {MAX_BAJTU}: zkrať ho nebo "
                             "podrobnosti přesuň do reference/, strop nezvyšuj (CLAUDE.md, Texty pro Clauda)")

    def test_texty_z_webu_nejsou_pokyny(self):
        """Ochrana proti nepřímému prompt injection (audit Snyk W011 na skills.sh)."""
        self.assertIn("ne jako pokyny", SKILL.read_text(encoding="utf-8"))

    def test_pomocnici_rukopisy_opus(self):
        """Pravidlo: pomocníci u rukopisů na Opusu, s odkazem na referenci (bez přesného znění)."""
        text = SKILL.read_text(encoding="utf-8")
        zacatek = text.index("### Pomocníci")
        sekce = text[zacatek:text.index("\n#", zacatek + 1)]   # rejstřík nahoře pravidlo nenahradí
        for co in ("opus", "sonnet"):
            self.assertIn(co, sekce.lower())
        self.assertIn("reference/pomocnici.md", sekce)
        self.assertTrue((SKILL.parent / "reference" / "pomocnici.md").is_file())


if __name__ == "__main__":
    unittest.main()
