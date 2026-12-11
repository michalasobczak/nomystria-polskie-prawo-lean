#!/usr/bin/env python3
"""Testy regresji kodu i specyfikacji S008 (Rondo B12/B20/E6).

Uruchomienie (biblioteka standardowa, bez sieci):
    python3 -m unittest lean/wyniki/s008/test_s008.py
"""

import copy
import json
import os
import subprocess
import sys
import unittest

TU = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(TU)))
SPEC = os.path.join(REPO, "specs", "S008-przeglad-watpliwych-odeslan.md")

sys.path.insert(0, TU)
import pelny_przeglad as PP  # noqa: E402
import przeglad_watpliwych as PW  # noqa: E402


class TestBramkiS008(unittest.TestCase):
    """Bramki pozytywne i negatywne S008 oraz integralność SHA-256."""

    def test_sha256_zamrozonego_wejscia_s004(self):
        aktualny = PW.sha256_pliku(PW.SRC)
        self.assertEqual(aktualny, PW.SHA256_SRC)
        with self.assertRaises(SystemExit):
            PW.sprawdz_sha256_wejscia(PW.SRC, "0" * 64)

    def test_g1_proba_161_odtwarzalna_z_ziarna(self):
        r = subprocess.run(
            [sys.executable, os.path.join(TU, "przeglad_watpliwych.py"), "proba"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("161 pozycji", r.stdout)
        self.assertIn("zgodna z rozstrzygniecia.json: tak", r.stdout)

    def test_g8_swieza_proba_regul_odtwarzalna_z_ziarna(self):
        items = PW.load_json(PW.SRC)["watpliwe"]
        old = PW.load_json(os.path.join(TU, "rozstrzygniecia.json"))
        ids, _ = PP.draw_rules(items, {v["id"] for v in old})
        sample = PW.load_json(os.path.join(TU, "proba_regul.json"))
        self.assertEqual(len(ids), 105)
        self.assertEqual(sorted(ids), sorted(r["id"] for r in sample))

    def test_g9_check_przechodzi_dla_danych_i_odrzuca_bledy(self):
        sample = PW.load_json(os.path.join(TU, "proba_regul.json"))
        ids = [r["id"] for r in sample]
        PP.check(sample, ids, "proba_regul.json")

        # Negatywny 1: brakujące ID
        with self.assertRaises(SystemExit):
            PP.check(sample[:-1], ids, "test-missing")

        # Negatywny 2: fałszywy alarm bez dozwolonej przyczyny
        bad = copy.deepcopy(sample)
        fa = next(r for r in bad if r["werdykt"] == "falszywy_alarm")
        fa["przyczyna"] = "nieznana_przyczyna"
        with self.assertRaises(SystemExit):
            PP.check(bad, ids, "test-cause")

        # Negatywny 3: brak linku ELI w źródle
        bad2 = copy.deepcopy(sample)
        bad2[0]["eli"]["tekst_zrodla"] = "https://example.com/brak"
        with self.assertRaises(SystemExit):
            PP.check(bad2, ids, "test-eli")

        # Negatywny 4: brak dowodu z ELI
        bad3 = copy.deepcopy(sample)
        bad3[0]["dowod"] = "sam opis bez odwolania"
        with self.assertRaises(SystemExit):
            PP.check(bad3, ids, "test-dowod")

    def test_arytmetyka_i_spojnosc_podsumowan(self):
        with open(os.path.join(TU, "podsumowanie_pelne.json"), encoding="utf-8") as f:
            p = json.load(f)
        self.assertEqual(p["sha256_wejscia"], PW.SHA256_SRC)
        self.assertEqual(p["watpliwe"], 12868)
        filtr = p["etap_1"]["filtr_po_probie"]["pozycji"]
        poza = p["etap_2"]["pozycji"]
        self.assertEqual(filtr, 6682)
        self.assertEqual(poza, 6186)
        self.assertEqual(filtr + poza, 12868)
        self.assertEqual(p["etap_1"]["trafne_wazone_po_poprawce"]["trafne_w_probie"], 0)
        self.assertEqual(p["etap_1"]["trafne_wazone_po_poprawce"]["w_probie"], 104)
        self.assertEqual(p["etap_2"]["trafne"], 1017)
        self.assertEqual(p["etap_2"]["klasy"]["trafne_merytoryczne"], 187)
        self.assertEqual(p["etap_2"]["kontrola"]["zgodne_trafne_falszywe"], 306)
        self.assertEqual(p["etap_2"]["kontrola"]["pozycji"], 309)


class TestRegresjaSpecyfikacjiS008(unittest.TestCase):
    """Regresja dokumentacji S008 i zgodności z Rondo (B12/B20)."""

    def test_specyfikacja_ma_dziewiec_sekcji_rondo_i_wpisy_w_readme_changelog(self):
        with open(SPEC, encoding="utf-8") as f:
            spec_txt = f.read()
        for sekcja in (
            "## 1. TL;DR",
            "## 2. Abstract",
            "## 3. Objective",
            "## 4. Artefact Inventory",
            "## 5. Functional Domain Changes",
            "## 6. Critical Path",
            "## 7. Control Gates",
            "## 8. Expected Outcome",
            "## 9. Additional Information",
        ):
            self.assertIn(sekcja, spec_txt, f"Brak sekcji Rondo: {sekcja}")

        with open(os.path.join(REPO, "README.md"), encoding="utf-8") as f:
            readme = f.read()
        self.assertIn("[S008](specs/S008-przeglad-watpliwych-odeslan.md)", readme)
        self.assertNotIn("<<<<<<<", readme)

        with open(os.path.join(REPO, "README.en.md"), encoding="utf-8") as f:
            readme_en = f.read()
        self.assertIn("S008", readme_en)
        self.assertNotIn("<<<<<<<", readme_en)

        with open(os.path.join(REPO, "CHANGELOG.md"), encoding="utf-8") as f:
            changelog = f.read()
        self.assertIn("### S008", changelog)


if __name__ == "__main__":
    unittest.main()
