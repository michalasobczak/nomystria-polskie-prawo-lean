"""S010: testy bramek G1, G3, G4, G7 i G8 oraz zgodności dopasowania z katalogiem S009.

    python3 -m unittest klasyfikacja-zapisow/test_klasyfikacja.py

G1 (drzewo) jest testowane w `katalog-pojec/test_katalog.py`; tu sprawdzamy, że ścieżki odczytu
obejmują każdy fragment aktu dokładnie raz. G2 (determinizm) i G5 (test niezależny) sprawdzamy
przebiegiem `klasyfikuj.py korpus` dwukrotnie i historią git (raport).
"""

import collections
import os
import random
import subprocess
import sys
import unittest

TU = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TU)

import klasyfikuj as KL  # noqa: E402
import reguly as R  # noqa: E402
import sciezki as S  # noqa: E402
from reguly import K, N  # noqa: E402

import drzewo  # noqa: E402

AKTY_TESTOWE = ["DU/2014/1195", "DU/2018/1540"]
REPO = os.path.dirname(TU)


class Wspolne(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kl = KL.Klasyfikator()
        akty = list(drzewo.akty())
        cls.akty = [a for a in akty if a["eli"] in AKTY_TESTOWE] + random.Random(10).sample(akty, 15)
        cls.wyniki = {a["eli"]: cls.kl.akt(a) for a in cls.akty}


class TestSciezki(Wspolne):
    def test_kazdy_fragment_raz(self):
        for a in self.akty:
            frs = drzewo.fragmenty(a["eli"], drzewo.wczytaj(a))
            sc = S.sciezki_aktu(frs)
            oczekiwane = [(f["adres"], f["rola"], f["start"]) for f in frs if f["rola"] != "tytul"]
            self.assertEqual(sorted(oczekiwane), sorted((s["adres"], s["rola"], s["start"]) for s in sc), a["eli"])

    def test_dopasowanie_obejmuje_wydobycie(self):
        """Klucze wydobycia = kandydaci.py; dopasowanie jest ich nadzbiorem."""
        for a in self.akty:
            _, sc = self.wyniki[a["eli"]]
            for f in sc:
                if f["uchylona"]:
                    continue
                oczek, _ = K.klucze_fragmentu(f, self.kl.pary.pary, self.kl.pary.lp)
                oczek["W1"] = K.ngramy_w1(f)
                wyd, dop = collections.defaultdict(set), collections.defaultdict(set)
                for w, k, i, j in R.D.klucze_wydobycia(f, self.kl.pary.pary, self.kl.pary.lp):
                    wyd[w].add(k)
                for w, k, i, j in R.D.klucze_dopasowania(f, self.kl.pary):
                    dop[w].add(k)
                for w in set(oczek) | set(wyd):
                    self.assertEqual(set(oczek.get(w, [])), wyd.get(w, set()), (a["eli"], f["adres"], w))
                    self.assertTrue(wyd.get(w, set()) <= dop.get(w, set()), (a["eli"], f["adres"], w))


class TestG3Uzasadnienie(Wspolne):
    def test_typ_ma_regule_i_fragment_z_tekstu_sciezki(self):
        for a in self.akty:
            wyn, sc = self.wyniki[a["eli"]]
            for w, s in zip(wyn, sc):
                if w["typ"] in ("nieustalony", "uchylony"):
                    continue
                self.assertTrue(w["uzasadnienie"], (a["eli"], w["adres"]))
                teksty = [s["czysty"]] + [p["czysty"] for _, p in s["wprowadzenia"] + s["wspolne"]] + [t["czysty"] for t in s["tytuly"]]
                for u in w["uzasadnienie"]:
                    self.assertTrue(u["regula"])
                    self.assertTrue(any(u["fragment"] in t for t in teksty), (a["eli"], w["adres"], u))

    def test_skladnik_ma_zakres_w_tekscie(self):
        for a in self.akty:
            wyn, sc = self.wyniki[a["eli"]]
            for w, s in zip(wyn, sc):
                for x in w["skladniki"]:
                    self.assertEqual(s["czysty"][x["start"]:x["koniec"]], x["tekst"])
                    self.assertTrue(x["reguly"])


class TestG4BezZgadywania(unittest.TestCase):
    def test_brak_sygnalu_daje_nieustalony(self):
        f = {"eli": "TEST/0/0", "adres": "art. 1", "rola": "tekst", "typ_wezla": "art", "uchylona": False,
             "czysty": "Zielone jabłko.", "wprowadzenia": [], "wspolne": [], "tytuly": []}
        f["toks"] = N.tokeny(f["czysty"])
        pary = R.D.Pary({})
        wyn = R.klasyfikuj_akt([f], pary, {"W1": {}, "W2": {}})
        self.assertEqual(wyn[0]["typ"], "nieustalony")
        self.assertEqual(wyn[0]["typy_dodatkowe"], [])
        self.assertIsNone(wyn[0]["skad_typ"])


class TestG7BezAI(unittest.TestCase):
    def test_brak_importow_sieci_i_modeli(self):
        zakazane = ("urllib", "requests", "http.client", "socket", "anthropic", "openai")
        for plik in ("reguly.py", "klasyfikuj.py", "sciezki.py"):
            tekst = open(os.path.join(TU, plik), encoding="utf-8").read()
            for z in zakazane:
                self.assertNotIn("import %s" % z, tekst, plik)


class TestG8BrakIngerencji(unittest.TestCase):
    def test_parser_dane_lean_bez_zmian(self):
        wynik = subprocess.run(["git", "status", "--porcelain", "--", "dane", "lean"], cwd=REPO,
                               capture_output=True, text=True, check=True)
        self.assertEqual(wynik.stdout.strip(), "")


if __name__ == "__main__":
    unittest.main()
