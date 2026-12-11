"""S009: testy bramek G1, G3, G4, G5 i G8.

    python3 -m unittest katalog-pojec/test_katalog.py

G2 (determinizm) sprawdzamy osobno, przez dwukrotne uruchomienie `kandydaci.py` i
`pokrycie.py` i porównanie SHA-256 plików wynikowych (wynik w `wyniki/raport.md`).
"""

import collections
import csv
import os
import re
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import drzewo  # noqa: E402
import normalizacja as N  # noqa: E402
import przeglad  # noqa: E402

KATALOG = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(KATALOG)
PRZENIESIENIE = re.compile(r"(?<=\w)-\s?(?=\w)")


def wiersze_katalogu():
    with open(os.path.join(KATALOG, "katalog.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def zlacz(tekst):
    return PRZENIESIENIE.sub("", tekst)


class TestG1Drzewo(unittest.TestCase):
    def test_teksty_wlasne_bez_brakow_i_nakladek(self):
        braki = nakladki = 0
        for w in drzewo.akty():
            b, n = drzewo.luki(w["eli"], drzewo.wczytaj(w))
            braki += len(b)
            nakladki += len(n)
        self.assertEqual((braki, nakladki), (0, 0))


class TestKatalog(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.wiersze = wiersze_katalogu()

    def test_g3_przyklad_wystepuje_pod_adresem(self):
        po_akcie = collections.defaultdict(list)
        for r in self.wiersze:
            eli, adres = r["przyklad_adres"].split(" ", 1)
            po_akcie[eli].append((r, adres))
        akty = {w["eli"]: w for w in drzewo.akty()}
        bledy = []
        for eli, lista in po_akcie.items():
            teksty = collections.defaultdict(str)
            for f in drzewo.fragmenty(eli, drzewo.wczytaj(akty[eli])):
                teksty[f["adres"]] += " " + f["tekst"]
            for r, adres in lista:
                self.assertGreaterEqual(int(r["wystapienia"]), 1, r["id"])
                czysty = zlacz(N.oczysc(teksty.get(adres, "")))
                if zlacz(r["przyklad"].strip(" -")) not in czysty:
                    bledy.append(r["id"])
        self.assertEqual(bledy, [])

    def test_g4_kazdy_kandydat_przejrzany(self):
        w_katalogu = {(r["warstwa"], r["wzorzec"]): r["status"] for r in self.wiersze}
        for k in przeglad.kandydaci():
            self.assertIn((k["warstwa"], k["wzorzec"]), w_katalogu, k["id"])
        self.assertEqual([s for s in w_katalogu.values() if s not in ("przyjęty", "odrzucony")], [])

    def test_g5_przyjety_ma_role_z_listy(self):
        for r in self.wiersze:
            role = [x for x in r["rola"].split(";") if x]
            if r["status"] == "przyjęty":
                self.assertTrue(role, r["id"])
                self.assertTrue(set(role) <= przeglad.ROLE, (r["id"], role))
            else:
                self.assertEqual(role, [], r["id"])


class TestG8BrakIngerencji(unittest.TestCase):
    def test_dane_i_parser_bez_zmian_roboczych(self):
        wynik = subprocess.run(["git", "status", "--porcelain", "--", "dane", "lean/generator/nomystria/korpus"],
                               cwd=REPO, capture_output=True, text=True, check=True)
        self.assertEqual(wynik.stdout.strip(), "")


if __name__ == "__main__":
    unittest.main()
