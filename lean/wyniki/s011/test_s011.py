#!/usr/bin/env python3
"""Testy regresji kodu i specyfikacji S011 (Rondo B12/B20/E6).

Uruchomienie (biblioteka standardowa, bez sieci):
    python3 -m unittest lean/wyniki/s011/test_s011.py
"""

import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

TU = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(TU)))
SKRYPT = os.path.join(TU, "zestaw_skutkow.py")
WERDYKTY = os.path.join(TU, "werdykty.jsonl")
SPEC = os.path.join(REPO, "specs", "S011-skutki-i-poprawki-martwych-odeslan.md")

sys.path.insert(0, TU)
import zestaw_skutkow as Z  # noqa: E402


def wczytaj_werdykty():
    with open(WERDYKTY, encoding="utf-8") as f:
        return [json.loads(l) for l in f]


def uruchom_sprawdz(wiersze):
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", encoding="utf-8", delete=False) as tf:
        for w in wiersze:
            tf.write(json.dumps(w, ensure_ascii=False) + "\n")
        sciezka = tf.name
    try:
        return subprocess.run(
            [sys.executable, SKRYPT, "--sprawdz", "--werdykty", sciezka],
            capture_output=True,
            text=True,
            check=False,
        )
    finally:
        os.unlink(sciezka)


class TestBramkiS011(unittest.TestCase):
    """Bramki pozytywne i negatywne G1-G4, G8 oraz integralność SHA-256."""

    def test_dane_glowne_przechodza_sprawdz(self):
        r = subprocess.run([sys.executable, SKRYPT, "--sprawdz"], capture_output=True, text=True, check=False)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("208 pozycji, 0 błędów", r.stdout)

    def test_sha256_zamrozonych_wejsc(self):
        for rel, oczekiwany in Z.SHA256_WEJSC.items():
            aktualny = Z.sha256_pliku(os.path.join(REPO, rel))
            self.assertEqual(aktualny, oczekiwany, f"Zmieniony plik wejściowy: {rel}")

    def test_g1_negatywny_brakujaca_pozycja(self):
        w = wczytaj_werdykty()
        r = uruchom_sprawdz(w[:-1])
        self.assertEqual(r.returncode, 1)
        self.assertIn("208 potwierdzonych", r.stdout)

    def test_g2_negatywny_niezgodny_rodzaj_poprawki(self):
        w = wczytaj_werdykty()
        cel = next(x for x in w if x["skutek"] == "wykladnia" and x["poprawka"])
        cel["poprawka"]["rodzaj"] = "konieczna"
        r = uruchom_sprawdz(w)
        self.assertEqual(r.returncode, 1)
        self.assertIn("rodzaj poprawki niezgodny ze skutkiem", r.stdout)

    def test_g2_negatywny_pusta_poprawka_bez_pominiety_projekt(self):
        w = wczytaj_werdykty()
        cel = next(x for x in w if x.get("pominiety_projekt"))
        del cel["pominiety_projekt"]
        r = uruchom_sprawdz(w)
        self.assertEqual(r.returncode, 1)
        self.assertIn("rodzaj poprawki niezgodny ze skutkiem", r.stdout)

    def test_g2_negatywny_pominiety_projekt_z_poprawka(self):
        w = wczytaj_werdykty()
        cel = next(x for x in w if x["poprawka"])
        cel["pominiety_projekt"] = "test"
        r = uruchom_sprawdz(w)
        self.assertEqual(r.returncode, 1)
        self.assertIn("pominiety_projekt dopuszczalny tylko", r.stdout)

    def test_g3_negatywny_zmyslony_cytat_i_za_krotki_cytat(self):
        w = wczytaj_werdykty()
        w[0]["cytat"] = "nieistniejacy ciag czterech wyrazow"
        r = uruchom_sprawdz(w)
        self.assertEqual(r.returncode, 1)
        self.assertIn("cytatu nie ma w przepisie", r.stdout)

        w2 = wczytaj_werdykty()
        w2[0]["cytat"] = "art."
        r2 = uruchom_sprawdz(w2)
        self.assertEqual(r2.returncode, 1)
        self.assertIn("cytatu nie ma w przepisie", r2.stdout)

    def test_g4_negatywny_zly_artykul_i_nieistniejace_wyrazy(self):
        w = wczytaj_werdykty()
        cel = next(x for x in w if x["poprawka"] and "zastępuje się" in x["poprawka"]["zmiana"])
        cel["poprawka"]["zmiana"] = "w art. 999999 " + cel["poprawka"]["zmiana"]
        r = uruchom_sprawdz(w)
        self.assertEqual(r.returncode, 1)
        self.assertIn("nie zaczyna się od artykułu", r.stdout)

        w2 = wczytaj_werdykty()
        cel2 = next(x for x in w2 if x["poprawka"] and "zastępuje się" in x["poprawka"]["zmiana"])
        cel2["poprawka"]["zmiana"] = re.sub(r"„([^”]+)”", "„nieistniejaca fraza w przepisie”", cel2["poprawka"]["zmiana"], count=1)
        r2 = uruchom_sprawdz(w2)
        self.assertEqual(r2.returncode, 1)
        self.assertIn("wyrazów nie ma w przepisie", r2.stdout)

    def test_g8_negatywny_brak_artykulu_i_powielony_dowod(self):
        w = wczytaj_werdykty()
        cel = next(x for x in w if x["poprawka"])
        cel["poprawka"]["dowod"] = "Dz. U. z 2020 r. poz. 100 bez wskazania przepisu"
        r = uruchom_sprawdz(w)
        self.assertEqual(r.returncode, 1)
        self.assertIn("dowód projektu nie wskazuje aktu", r.stdout)

        # Regresja błędu wykrytego w przeglądzie: powtórzone fragmenty dowodu oddzielone średnikiem
        w2 = wczytaj_werdykty()
        cel2 = next(x for x in w2 if x["poprawka"])
        cel2["poprawka"]["dowod"] = cel2["poprawka"]["dowod"] + "; " + cel2["poprawka"]["dowod"]
        r2 = uruchom_sprawdz(w2)
        self.assertEqual(r2.returncode, 1)
        self.assertIn("dowód powtarza ten sam fragment", r2.stdout)

        # Dowód wymagany również dla pominiętego projektu
        w3 = wczytaj_werdykty()
        cel3 = next(x for x in w3 if x.get("pominiety_projekt"))
        cel3["dowod"] = "brak podstawy"
        r3 = uruchom_sprawdz(w3)
        self.assertEqual(r3.returncode, 1)
        self.assertIn("dowód projektu nie wskazuje aktu", r3.stdout)


class TestRegresjaSpecyfikacjiS011(unittest.TestCase):
    """Regresja artefaktów S011 i zgodności z Rondo (B12/B20)."""

    def test_wszystkie_json_poprawne_i_spojne(self):
        with open(os.path.join(TU, "skutki.json"), encoding="utf-8") as f:
            skutki = json.load(f)
        self.assertEqual(skutki["specyfikacja"], "S011")
        self.assertEqual(skutki["sha256_wejsc"], Z.SHA256_WEJSC)
        self.assertEqual(skutki["podsumowanie"]["pozycji"], 208)
        self.assertEqual(skutki["podsumowanie"]["projektow_poprawek"], 154)
        self.assertEqual(skutki["podsumowanie"]["projektow_koniecznych"], 4)
        self.assertEqual(skutki["podsumowanie"]["pozycji_do_potwierdzenia"], 0)
        self.assertEqual(len(skutki["pozycje"]), 208)
        suma_skutkow = sum(v["pozycji"] for v in skutki["podsumowanie"]["skutki"].values())
        self.assertEqual(suma_skutkow, 208)

        for nazwa in ("proba-slepa.json", "proba-celow.json", "sprawdzenie-celow.json", "sprawdzenie-celow-27.json"):
            with open(os.path.join(TU, nazwa), encoding="utf-8") as f:
                dane = json.load(f)
            self.assertIn("pozycje", dane)

        with open(os.path.join(TU, "audyt-krzyzowy.json"), encoding="utf-8") as f:
            audyt = json.load(f)
        self.assertEqual(audyt["model_audytu"], "Gemini 4 Neon")
        self.assertIn("podsumowanie", audyt)

    def test_sto_procent_projektow_sprawdzonych_slepo(self):
        with open(os.path.join(TU, "skutki.json"), encoding="utf-8") as f:
            skutki = json.load(f)
        with open(os.path.join(TU, "proba-celow.json"), encoding="utf-8") as f:
            g9 = json.load(f)
        with open(os.path.join(TU, "sprawdzenie-celow.json"), encoding="utf-8") as f:
            g10 = json.load(f)
        with open(os.path.join(TU, "sprawdzenie-celow-27.json"), encoding="utf-8") as f:
            g10_27 = json.load(f)

        slepe_ids = set()
        for item in g9["pozycje"]:
            for i in item.get("ids") or [item.get("id")]:
                if i:
                    slepe_ids.add(i)
        for item in g10["pozycje"]:
            if not item.get("wycofany_z_projektow"):
                slepe_ids.update(item["ids"])
        for item in g10_27["pozycje"]:
            slepe_ids.update(item["ids"])

        proj = {}
        for p in skutki["pozycje"]:
            if p["poprawka"]:
                proj.setdefault((p["zrodlo"]["akt"], p["poprawka"]["zmiana"]), []).append(p["id"])
        self.assertEqual(len(proj), 154)
        niesprawdzone = [ids for ids in proj.values() if not any(i in slepe_ids for i in ids)]
        self.assertEqual(niesprawdzone, [], f"Projekty bez ślepej oceny: {niesprawdzone}")

    def test_brak_projektow_brzmienia_dla_art_4a_du_1993_78(self):
        with open(os.path.join(TU, "skutki.json"), encoding="utf-8") as f:
            skutki = json.load(f)
        du93 = [p for p in skutki["pozycje"] if p["zrodlo"]["akt"] == "DU/1993/78"]
        self.assertEqual(len(du93), 5)
        for p in du93:
            self.assertIsNone(p["poprawka"])
            self.assertTrue(p.get("pominiety_projekt"))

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
        self.assertIn("[S011](specs/S011-skutki-i-poprawki-martwych-odeslan.md)", readme)

        with open(os.path.join(REPO, "CHANGELOG.md"), encoding="utf-8") as f:
            changelog = f.read()
        self.assertIn("### S011", changelog)


if __name__ == "__main__":
    unittest.main()
