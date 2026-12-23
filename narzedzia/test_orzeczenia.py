"""Testy S019 bez sieci i bez danych: dopasowanie ustawy, rozważania sądu, wybór kandydatów, nazwiska w wynikach.

    uv run --no-project --with duckdb python narzedzia/test_orzeczenia.py
"""
import glob
import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orzeczenia as Z  # noqa: E402

SEDZIA = re.compile(r"\b[Ss]ędzi(?:a|ego|owie) (?:NSA|WSA|SN|del\.)")


def orz(nr, nsa=False, uchwala=False):
    return {"nr": nr, "court_name": "Naczelny Sąd Administracyjny" if nsa else "Wojewódzki Sąd Administracyjny",
            "judgment_type": "Uchwała NSA" if uchwala else "Wyrok"}


class Wyszukiwanie(unittest.TestCase):
    def test_ustawa_po_dacie_i_tytule(self):
        data, wz = Z.wzorzec_ustawy("Ustawa z dnia 7 lipca 1994 r. - Prawo budowlane.")
        self.assertEqual(data, "7 lipca 1994")
        self.assertTrue(re.search(wz, "ustawy z dnia 7 lipca 1994 r. Prawo budowlane (Dz.U.)", re.I))
        self.assertFalse(re.search(wz, "ustawy z dnia 7 lipca 1994 r. o zagospodarowaniu przestrzennym", re.I))
        self.assertFalse(re.search(wz, "ustawy z dnia 17 lipca 1994 r. Prawo budowlane", re.I))

    def test_artykuly_tylko_wlasnej_ustawy(self):
        self.assertEqual(Z.przepisy("**Przepisy:** art. 15 ust. 1, art. 14 ust. 3; art. 3 PPSA"), ["15", "14"])

    def test_rozwazania_po_ostatnim_zwazyl(self):
        t = "Strona podniosła.\nSąd zważył, co następuje: ocena sądu."
        self.assertTrue(t[Z.rozwazania(t):].startswith("zważył"))
        self.assertEqual(Z.rozwazania("bez tego słowa"), -1)

    def test_wybor(self):
        r = [orz(i) for i in range(20)] + [orz(20, nsa=True), orz(21, nsa=True, uchwala=True)]
        w = [x["nr"] for x in Z.wybierz(r)]
        self.assertEqual(w, [0, 1, 2, 3, 4, 5, 21, 20, 6, 7, 8, 9])
        self.assertEqual(len(Z.wybierz(r[:3])), 3)


class Repozytorium(unittest.TestCase):
    def test_brak_pelnych_tekstow_i_sedziow(self):
        k = os.path.join(Z.REPO, "analizy", "orzecznictwo")
        for p in glob.glob(os.path.join(k, "**", "DU_*-Z*.json"), recursive=True):
            with open(p, encoding="utf-8") as f:
                for o in json.load(f)["orzeczenia"]:
                    self.assertLess(len(o["cytat"]), 1000, p)
                    self.assertIsNone(SEDZIA.search(o["cytat"]), p)
        with open(os.path.join(Z.REPO, ".gitignore"), encoding="utf-8") as f:
            self.assertIn("/orzeczenia/", f.read().split())


if __name__ == "__main__":
    unittest.main()
