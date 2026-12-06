"""Úrovně Zoomify v soal_zoomify.py: zmenšení na dlaždice bez sítě."""
import os, sys, unittest

TOOLS = os.path.join(os.path.dirname(__file__), "..", "skills", "dejiny-domu", "tools")
sys.path.insert(0, TOOLS)
import soal_zoomify as sz  # noqa: E402


class Urovne(unittest.TestCase):
    def test_matrika_od_nahledu_po_plne(self):
        # dvojstrana matriky 4542 × 2128 px: nejmenší úroveň je jedna dlaždice 142 × 67
        dims = sz.urovne(4542, 2128, 256)
        self.assertEqual(dims[0], (142, 67))
        self.assertEqual(dims[-1], (4542, 2128))
        self.assertEqual(dims[sz.uroven(dims, 3)], (568, 266))

    def test_zmenseni_vetsi_nez_kniha_da_nejmensi_nahled(self):
        dims = sz.urovne(4542, 2128, 256)
        self.assertEqual(sz.uroven(dims, 5), 0)
        self.assertEqual(sz.uroven(dims, 9), 0)   # dřív záporný index = plné rozlišení se špatnými dlaždicemi

    def test_zmenseni_nula_je_plne_rozliseni(self):
        dims = sz.urovne(4542, 2128, 256)
        self.assertEqual(sz.uroven(dims, 0), len(dims) - 1)


if __name__ == "__main__":
    unittest.main()
