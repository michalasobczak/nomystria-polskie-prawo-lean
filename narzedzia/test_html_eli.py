"""S006: testy reguły wersji, porównania słów i zgodności kodu ze specyfikacją.

    python3 -m unittest narzedzia/test_html_eli.py
"""

import csv
import hashlib
import os
import re
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import html_eli  # noqa: E402

SPEC = os.path.join(html_eli.REPO, "specs", "S006-html-obok-md.md")

USTAWA = "\n".join(
    "Art. %d. 1. Minister właściwy do spraw %s wydaje decyzję w terminie %d dni od dnia złożenia wniosku." % (i, s, i + 7)
    for i, s in enumerate(["budżetu", "zdrowia", "pracy", "transportu", "kultury", "rolnictwa"] * 5, 1))


def wiersz(**pola):
    w = {"eli": "DU/2000/1", "brzmienie": "ujednolicone", "tekst_jednolity_eli": "",
         "zmian_po_tekscie_jednolitym": "", "tekst_ujednolicony_z_dnia": "2026-01-01",
         "tekst_jednolity_z_dnia": "", "liczba_ustaw_zmieniajacych": "3"}
    w.update(pola)
    return w


def jako_html(tekst):
    akapity = "".join("<p>%s</p>" % linia for linia in tekst.split("\n"))
    return ("<html><head><title>Ustawa</title><style>p{}</style></head><body>%s</body></html>" % akapity).encode()


class RegulaWersji(unittest.TestCase):
    def test_pierwotne_to_tekst_aktu(self):
        for b in ("pierwotne", "pierwotne (zmieniana)"):
            self.assertEqual(html_eli.kandydat(wiersz(brzmienie=b)), ("DU/2000/1", ""))

    def test_jednolite_to_obwieszczenie(self):
        w = wiersz(brzmienie="jednolite", tekst_jednolity_eli="DU/2020/5", zmian_po_tekscie_jednolitym="1")
        self.assertEqual(html_eli.kandydat(w), ("DU/2020/5", ""))

    def test_ujednolicone_bez_zmian_po_tj_to_obwieszczenie(self):
        w = wiersz(tekst_jednolity_eli="DU/2020/5", zmian_po_tekscie_jednolitym="0", tekst_jednolity_z_dnia="2025-06-01")
        self.assertEqual(html_eli.kandydat(w), ("DU/2020/5", ""))

    def test_ujednolicone_ze_zmianami_po_tj_bez_html(self):
        w = wiersz(tekst_jednolity_eli="DU/2020/5", zmian_po_tekscie_jednolitym="2", tekst_jednolity_z_dnia="2025-06-01")
        eli, przyczyna = html_eli.kandydat(w)
        self.assertIsNone(eli)
        self.assertIn("2 zmian ogłoszonych po tekście jednolitym", przyczyna)

    def test_ujednolicone_starsze_niz_tj_bez_html(self):
        w = wiersz(tekst_jednolity_eli="DU/2020/5", zmian_po_tekscie_jednolitym="0", tekst_jednolity_z_dnia="2026-06-01")
        self.assertIsNone(html_eli.kandydat(w)[0])

    def test_ujednolicone_bez_daty_bez_html(self):
        w = wiersz(tekst_jednolity_eli="DU/2020/5", zmian_po_tekscie_jednolitym="0",
                   tekst_jednolity_z_dnia="2025-06-01", tekst_ujednolicony_z_dnia="")
        eli, przyczyna = html_eli.kandydat(w)
        self.assertIsNone(eli)
        self.assertIn("brak daty", przyczyna)

    def test_ujednolicone_bez_tj_to_nie_tekst_aktu(self):
        self.assertIsNone(html_eli.kandydat(wiersz())[0])

    def test_ujednolicone_bez_zmian_to_tekst_aktu(self):
        self.assertEqual(html_eli.kandydat(wiersz(liczba_ustaw_zmieniajacych="0"))[0], "DU/2000/1")


class Porownanie(unittest.TestCase):
    def test_ta_sama_wersja_przechodzi(self):
        md = "---\ntytul: \"x\"\n---\n\n# Ustawa\n\n" + USTAWA.replace("Art. 1.", "**Art. 1.**")
        self.assertEqual(html_eli.ocena(md, jako_html(USTAWA))[2], "")

    def test_html_bez_tresci_odpada(self):
        html = jako_html("Ustawa z dnia 1 stycznia 2000 r. Tekst aktu: patrz oryginał.")
        self.assertIn("bez tekstu aktu", html_eli.ocena(USTAWA, html)[2])

    def test_wersja_z_uchylonymi_artykulami_odpada(self):
        zmieniona = "\n".join(linia if i % 3 else "Art. %d. (uchylony)" % (i + 1)
                               for i, linia in enumerate(USTAWA.split("\n")))
        self.assertIn("poniżej progu", html_eli.ocena(zmieniona, jako_html(USTAWA))[2])

    def test_naglowek_yaml_nie_jest_tekstem(self):
        self.assertEqual(html_eli.slowa_md("---\neli: \"DU/1/1\"\n---\n\nArt. 1."), ["art", "1"])

    def test_glowa_i_style_nie_sa_tekstem(self):
        self.assertEqual(html_eli.slowa_html(jako_html("Art. 1.")), ["art", "1"])


class Specyfikacja(unittest.TestCase):
    def test_progi_jak_w_specyfikacji(self):
        with open(SPEC, encoding="utf-8") as f:
            spec = f.read()
        for nazwa in ("DLUGOSC_CIAGU", "PROG_MD", "PROG_HTML"):
            m = re.search(r"%s = ([0-9.]+)" % nazwa, spec)
            self.assertIsNotNone(m, nazwa)
            self.assertEqual(float(m.group(1)), getattr(html_eli, nazwa), nazwa)


class BramkaPada(unittest.TestCase):
    def test_zly_adres_i_obcy_tekst_sa_bledami(self):
        with tempfile.TemporaryDirectory() as repo:
            os.makedirs(os.path.join(repo, "dane", "ustawy", "2000"))
            md, html = "dane/ustawy/2000/a.md", "dane/ustawy/2000/a.html"
            with open(os.path.join(repo, md), "w", encoding="utf-8") as f:
                f.write(USTAWA)
            dane = jako_html("Zupełnie inna ustawa o czymś innym. " * 40)
            with open(os.path.join(repo, html), "wb") as f:
                f.write(dane)
            w = wiersz(brzmienie="pierwotne", plik=md)
            with open(os.path.join(repo, "dane", "indeks.csv"), "w", encoding="utf-8", newline="") as f:
                z = csv.DictWriter(f, list(w))
                z.writeheader()
                z.writerow(w)
            r = {k: "" for k in html_eli.POLA}
            r.update(eli=w["eli"], plik=md, brzmienie="pierwotne", html_eli=w["eli"], html=html,
                     url="https://isap.sejm.gov.pl/x", sha256=hashlib.sha256(dane).hexdigest(), bajty=str(len(dane)))
            with open(os.path.join(repo, "dane", "html.csv"), "w", encoding="utf-8", newline="") as f:
                z = csv.DictWriter(f, html_eli.POLA)
                z.writeheader()
                z.writerow(r)
            with mock.patch.multiple(html_eli, REPO=repo, INDEKS=os.path.join(repo, "dane", "indeks.csv"),
                                     ZESTAWIENIE=os.path.join(repo, "dane", "html.csv")):
                bledy = html_eli.sprawdz()
        self.assertTrue(any(b.startswith("G3") and "adres" in b for b in bledy), bledy)
        self.assertTrue(any(b.startswith("G2") and "poniżej progu" in b for b in bledy), bledy)


class Dane(unittest.TestCase):
    def test_bramki_g1_g3_na_danych(self):
        self.assertEqual(html_eli.sprawdz(), [])


if __name__ == "__main__":
    unittest.main()
