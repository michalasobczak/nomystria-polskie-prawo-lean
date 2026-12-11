"""Testy S014 (bramki G1, G3–G6). G2 (determinizm całej strony) sprawdza polecenie z sekcji 9
specyfikacji: dwa przebiegi `buduj.py` i porównanie SHA-256. Dane liczone raz, około 2–3 minut."""
import csv
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

TU = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TU)
import buduj as B  # noqa: E402

SZABLON = open(B.SZABLON, encoding="utf-8").read()
DANE = None


def dane():
    global DANE
    if DANE is None:
        DANE = B.zbierz()
    return DANE


class TestG1Katalog(unittest.TestCase):
    def test_wpisy_i_role_rowne_katalogowi(self):
        with open(B.P.PLIK_KATALOGU, encoding="utf-8") as f:
            przyjete = {r["id"]: r for r in csv.DictReader(f) if r["status"] == "przyjęty"}
        wpisy = {w["id"]: w for w in dane()["wpisy"]}
        self.assertEqual(set(wpisy), set(przyjete))
        for i, r in przyjete.items():
            w = wpisy[i]
            self.assertEqual((w["w"], w["z"], w["r"], w["n"], w["u"], w["p"]),
                             (r["warstwa"], r["wzorzec"], [x for x in r["rola"].split(";") if x],
                              int(r["wystapienia"]), int(r["ustawy"]), r["przyklad"]), i)

    def test_role_i_warstwy_kompletne(self):
        role = {r for w in dane()["wpisy"] for r in w["r"]}
        self.assertEqual(role, set(B.ROLE))
        self.assertEqual({w["w"] for w in dane()["wpisy"]}, set(B.WARSTWY))
        self.assertEqual(set(B.WARSTWY_OPIS), set(B.WARSTWY))


class TestG3G4Szablon(unittest.TestCase):
    def test_g3_bez_zasobow_z_sieci(self):
        for wzorzec in (r"\bsrc\s*=", r"<link\b", r"\bfetch\s*\(", r"\bimport\s*\(", r"XMLHttpRequest", r"@import", r"url\s*\("):
            self.assertIsNone(re.search(wzorzec, SZABLON), wzorzec)
        self.assertEqual(re.findall(r"https?://[^\s\"'<]+", SZABLON), ["http://www.w3.org/2000/svg"])

    def test_g4_bez_wstawiania_html(self):
        for wzorzec in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(", "new Function"):
            self.assertNotIn(wzorzec, SZABLON)

    def test_dane_nie_zamykaja_skryptu(self):
        s = B.json_do_html({"x": "</script><script>alert(1)</script><!-- a"})
        self.assertNotIn("</", s)
        self.assertNotIn("<!--", s)
        self.assertEqual(json.loads(s)["x"], "</script><script>alert(1)</script><!-- a")
        self.assertNotIn("</", B.json_do_html(dane()))

    def test_jeden_znacznik_danych(self):
        self.assertEqual(SZABLON.count(B.ZNACZNIK), 1)


class TestG5Liczby(unittest.TestCase):
    def test_dekady_sumuja_sie_do_fragmentow(self):
        for w in dane()["wpisy"]:
            self.assertEqual(sum(w["d"]), w["f"], w["id"])
            self.assertGreater(w["f"], 0, w["id"])
            self.assertLessEqual(sum(c for _, c in w["t"]), w["f"], w["id"])

    def test_akty_z_przykladow_i_trafien_maja_opis(self):
        akty = dane()["akty"]
        for w in dane()["wpisy"]:
            for e in [w["pa"].split(" ", 1)[0]] + [e for e, _ in w["t"]]:
                self.assertIn(e, akty, w["id"])

    def test_pokrycie_zgodne_z_s009(self):
        with open(os.path.join(B.REPO, "katalog-pojec", "wyniki", "pokrycie.json"), encoding="utf-8") as f:
            p = json.load(f)
        self.assertEqual(dane()["pokrycie"]["reszta"], p["reszta"])
        self.assertEqual(dane()["pokrycie"]["role_fragmentow"], p["role_fragmentow"])

    def test_budowa_z_tych_samych_danych_jest_powtarzalna(self):
        a, b = tempfile.mktemp(suffix=".html"), tempfile.mktemp(suffix=".html")
        try:
            B.zbuduj(dane(), a)
            B.zbuduj(json.loads(json.dumps(dane())), b)
            self.assertEqual(open(a, "rb").read(), open(b, "rb").read())
        finally:
            for p in (a, b):
                if os.path.exists(p):
                    os.remove(p)


class TestG6Wejscie(unittest.TestCase):
    def test_wejscie_bez_zmian(self):
        zmiany = subprocess.run(["git", "status", "--porcelain", "--", "dane", "katalog-pojec", "lean/generator"],
                                cwd=B.REPO, capture_output=True, text=True).stdout.strip()
        self.assertEqual(zmiany, "")


if __name__ == "__main__":
    unittest.main()
