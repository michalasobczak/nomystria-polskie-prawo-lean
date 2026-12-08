"""Bramki S001: zgodność README i opisu danych w specyfikacji S001 z `dane/`.

Uruchomienie:
    python3 -m unittest discover -s tests
    python3 tests/test_readme.py --blok   # wypisuje aktualny blok statystyk do wklejenia w S001
"""

from __future__ import annotations

import collections
import csv
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DANE = ROOT / "dane"
INDEKS = DANE / "indeks.csv"
README = ROOT / "README.md"
SPEC = ROOT / "specs" / "S001-readme-opis-danych.md"
ZASTRZEZENIE = "Wiążą wyłącznie teksty ogłoszone w Dzienniku Ustaw"
BLOK_RE = re.compile(r"<!-- STATYSTYKI:START -->\n(.*?)<!-- STATYSTYKI:END -->", re.S)
KOLEJNOSC_BRZMIEN = ["ujednolicone", "jednolite", "pierwotne", "pierwotne (zmieniana)"]


def wiersze_indeksu() -> list[dict]:
    with INDEKS.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def pola_front_matter(sciezka: Path) -> list[str]:
    tekst = sciezka.read_text(encoding="utf-8")
    if not tekst.startswith("---\n"):
        return []
    naglowek = tekst[4:].split("\n---\n", 1)[0]
    return re.findall(r"^([a-z_]+):", naglowek, re.M)


def blok_statystyk() -> str:
    w = wiersze_indeksu()
    konst = sum(1 for x in w if x["plik"] == "dane/konstytucja.md")
    lata = sorted(int(x["rok"]) for x in w)
    daty = sorted(x["tekst_ujednolicony_z_dnia"] for x in w if x["tekst_ujednolicony_z_dnia"])
    brzmienia = collections.Counter(x["brzmienie"] for x in w)
    zrodla = collections.Counter(x["zrodlo_tekstu"] for x in w)
    uwagi = sum(1 for x in w if x["uwagi"])
    linie = [
        "| Miara | Wartość |",
        "| --- | ---: |",
        f"| Akty w repozytorium | {len(w)} |",
        f"| ↳ Konstytucja RP | {konst} |",
        f"| ↳ ustawy | {len(w) - konst} |",
        f"| Lata ogłoszenia aktów | {lata[0]}–{lata[-1]} |",
        f"| Najnowszy tekst ujednolicony | {daty[-1]} |",
    ]
    for b in KOLEJNOSC_BRZMIEN + sorted(set(brzmienia) - set(KOLEJNOSC_BRZMIEN)):
        if brzmienia[b]:
            linie.append(f"| Brzmienie `{b}` | {brzmienia[b]} |")
    for z, n in sorted(zrodla.items(), key=lambda kv: (-kv[1], kv[0])):
        linie.append(f"| Źródło tekstu `{z}` | {n} |")
    linie.append(f"| Akty z adnotacją w `uwagi` | {uwagi} |")
    return "\n".join(linie) + "\n"


class TestReadme(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = README.read_text(encoding="utf-8")
        cls.spec = SPEC.read_text(encoding="utf-8")
        cls.wiersze = wiersze_indeksu()

    def test_g1_indeks_zgodny_z_plikami(self):
        z_indeksu = {x["plik"] for x in self.wiersze}
        z_dysku = {p.relative_to(ROOT).as_posix() for p in DANE.rglob("*.md")}
        self.assertEqual(len(self.wiersze), len(z_indeksu), "zdublowane ścieżki w indeksie")
        self.assertEqual(sorted(z_indeksu - z_dysku), [], "wiersze indeksu bez pliku")
        self.assertEqual(sorted(z_dysku - z_indeksu), [], "pliki spoza indeksu")
        self.assertEqual(len(z_dysku), 1177)

    def test_g2_statystyki_aktualne(self):
        m = BLOK_RE.search(self.spec)
        self.assertIsNotNone(m, "brak bloku STATYSTYKI w S001")
        self.assertEqual(m.group(1), blok_statystyk(), "odśwież blok: python3 tests/test_readme.py --blok")

    def test_g3_opis_pol_front_matter(self):
        pola = set()
        for p in DANE.rglob("*.md"):
            pola.update(pola_front_matter(p))
        self.assertEqual(len(pola), 19)
        brak = sorted(p for p in pola if f"`{p}` |" not in self.spec and f"`{p}`," not in self.spec)
        self.assertEqual(brak, [], "pola front matter bez opisu w S001")

    def test_g3_opis_kolumn_indeksu(self):
        kolumny = list(self.wiersze[0].keys())
        self.assertEqual(len(kolumny), 24)
        brak = [k for k in kolumny if f"`{k}` |" not in self.spec and f"`{k}`," not in self.spec and f"`{k}`." not in self.spec]
        self.assertEqual(brak, [], "kolumny indeksu bez opisu w S001")

    def test_g4_linki_wzgledne(self):
        dokumenty = [README, ROOT / "CHANGELOG.md", *sorted((ROOT / "specs").glob("*.md"))]
        zle = []
        for dok in dokumenty:
            for cel in re.findall(r"\]\(([^)\s]+)\)", dok.read_text(encoding="utf-8")):
                if re.match(r"^[a-z]+:", cel) or cel.startswith("#"):
                    continue
                if not (dok.parent / cel.split("#", 1)[0]).exists():
                    zle.append(f"{dok.relative_to(ROOT)} → {cel}")
        self.assertEqual(zle, [])

    def test_g5_zastrzezenie_prawne(self):
        self.assertIn(ZASTRZEZENIE, self.readme)


if __name__ == "__main__":
    if "--blok" in sys.argv:
        sys.stdout.write(blok_statystyk())
    else:
        unittest.main()
