"""Testy S019 bez sieci i bez modelu: odrzucanie zmyślonych orzeczeń i cytatów, warunki ocen."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kontrola_orzecznictwa as O  # noqa: E402
import weryfikacja as W  # noqa: E402

SAD = "Naczelny Sąd Administracyjny"
ORZ = [{"ref": "O1", "sad": SAD, "rodzaj": "Wyrok NSA"}, {"ref": "O2", "sad": "Wojewódzki Sąd", "rodzaj": "Wyrok WSA"},
       {"ref": "O3", "sad": "Wojewódzki Sąd", "rodzaj": "Wyrok WSA"}, {"ref": "O4", "sad": SAD, "rodzaj": "Uchwała NSA"}]
ZDANIE = "Sąd stwierdza, że ustawa nie określa terminu na podjęcie tej czynności."
ROZW = {o["ref"]: "zważył, co następuje:\n" + ZDANIE for o in ORZ}


def odp(ocena, *refy, stanowisko="potwierdza", cytat=ZDANIE, **reszta):
    return dict({"ocena": ocena, "waga": "wysoka", "brzmienie": "aktualne", "uzasadnienie": "x",
                 "orzeczenia": [{"ref": r, "stanowisko": stanowisko, "cytat": cytat, "sens": "y"} for r in refy]}, **reszta)


class Sprawdzanie(unittest.TestCase):
    def zle(self, o):
        with self.assertRaises(W.BladWeryfikacji):
            O.sprawdz(o, ORZ, ROZW)

    def test_poprawna(self):
        self.assertEqual(O.sprawdz(odp("potwierdzone", "O1"), ORZ, ROZW)["ocena"], "potwierdzone")
        self.assertEqual(O.sprawdz(odp("brak"), ORZ, ROZW)["orzeczenia"], [])

    def test_orzeczenie_spoza_listy(self):
        self.zle(odp("potwierdzone", "O9"))

    def test_zmyslony_cytat(self):
        self.zle(odp("potwierdzone", "O1", cytat="Sąd stwierdza, że ustawa określa termin bardzo dokładnie."))

    def test_brak_z_orzeczeniami_i_odwrotnie(self):
        self.zle(odp("brak", "O1"))
        self.zle(odp("potwierdzone"))

    def test_rozwiazane_wymaga_linii_albo_uchwaly(self):
        self.zle(odp("rozwiazane", "O1", stanowisko="rozwiazuje"))
        self.zle(odp("rozwiazane", "O2", "O3", "O2", stanowisko="rozwiazuje"))
        O.sprawdz(odp("rozwiazane", "O1", "O2", "O3", stanowisko="rozwiazuje"), ORZ, ROZW)
        O.sprawdz(odp("rozwiazane", "O4", stanowisko="rozwiazuje"), ORZ, ROZW)
        self.zle(odp("rozwiazane", "O4", stanowisko="rozwiazuje", brzmienie="zmienione"))

    def test_rozbiezne_wymaga_dwoch(self):
        self.zle(odp("rozbiezne", "O1"))


if __name__ == "__main__":
    unittest.main()
