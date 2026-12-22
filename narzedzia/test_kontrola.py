"""Testy S018 bez sieci i bez modelu: spójność decyzji, ślad pierwszej kontroli, kolumna README."""
import json
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kontrola as K  # noqa: E402
import przebieg as P  # noqa: E402

PLIK = "dane/konstytucja.md"


def ocena(**zmiany):
    o = {"zasadna": "TAK", "pokrycie": "brak", "waga": "srednia", "decyzja": "ROZPATRZYC", "powod": "realny_skutek",
         "kontrola_pierwsza": "trafna", "uzasadnienie": "x", "cytaty": []}
    o.update(zmiany)
    return {"Z1": o}


class Kontrola(unittest.TestCase):
    def setUp(self):
        mock.patch.object(P, "korpus", return_value="").start()
        self.addCleanup(mock.patch.stopall)

    def sprawdz(self, **zmiany):
        return K.sprawdz_odpowiedz(ocena(**zmiany), ["Z1"], PLIK)["Z1"]

    def test_spojne_decyzje_przechodza(self):
        self.assertEqual(self.sprawdz()["decyzja"], "ROZPATRZYC")
        self.sprawdz(decyzja="DROBNA", waga="niska", powod="mala_waga")
        self.sprawdz(decyzja="ODRZUCIC", pokrycie="pelne", powod="pokryte_innym_przepisem")
        self.sprawdz(decyzja="SPRAWDZIC", zasadna="NIEROZSTRZYGNIETE", do_sprawdzenia="rozporządzenie")

    def test_niespojne_decyzje_sa_odrzucane(self):
        for zle in ({"waga": "niska"}, {"pokrycie": "pelne"}, {"zasadna": "NIE"}, {"decyzja": "DROBNA"},
                    {"decyzja": "ODRZUCIC"}, {"decyzja": "SPRAWDZIC"}, {"decyzja": "INNA"}):
            with self.assertRaises(K.W.BladWeryfikacji, msg=str(zle)):
                self.sprawdz(**zle)

    def test_brakujace_znalezisko_to_blad(self):
        with self.assertRaises(K.W.BladWeryfikacji):
            K.sprawdz_odpowiedz(ocena(), ["Z1", "Z2"], PLIK)

    def test_zmyslony_cytat_nie_dokumentuje_decyzji(self):
        self.assertFalse(self.sprawdz(cytaty=[{"tekst": "takiego zdania nie ma w żadnej ustawie"}])["udokumentowana"])
        self.assertTrue(self.sprawdz(cytaty=[{"tekst": "Rzeczpospolita Polska jest dobrem wspólnym"}])["udokumentowana"])

    def test_zapytanie_zawiera_werdykt_i_ustalenie(self):
        v = {"Z1": {"werdykt": "ODRZUCAM", "uzasadnienie": "bo tak", "waga": "zgodna", "istotnosc": "istotne", "propozycja": "poprawna"}}
        t = K.zapytanie("DU/1/1", PLIK, [("Z1", "### Z1. Tytuł [LUKA, waga: niska, pewność: niska]")], v, {"Z1": "źródło"})
        self.assertIn("Werdykt: ODRZUCAM. bo tak", t)
        self.assertIn("źródło", t)

    def test_kolumna_readme(self):
        with mock.patch.object(P, "kontrola_koncowa", return_value={"ROZPATRZYC": 1, "DROBNA": 2}):
            self.assertEqual(P.komorka_kontroli({"znaleziska": 3, "eli": "DU/2000/1"}), "[1/3](analizy/kontrola/DU_2000_1.md)")
        with mock.patch.object(P, "kontrola_koncowa", return_value={}):
            self.assertEqual(P.komorka_kontroli({"znaleziska": 3, "eli": "DU/2000/1"}), "czeka")
        self.assertEqual(P.komorka_kontroli({"znaleziska": 0, "eli": "DU/2000/1"}), "–")


class Silniki(unittest.TestCase):
    def test_odpowiedz_vibe(self):
        wpisy = [{"type": "message", "role": "assistant", "content": [{"type": "text", "text": "stara"}]},
                 {"type": "message", "role": "assistant", "content": [{"type": "text", "text": "{\"a\": 1}"}]},
                 {"type": "message", "role": "user", "content": "nie ta"}]
        self.assertEqual(K.odpowiedz_vibe("uwaga\n" + json.dumps(wpisy)), '{"a": 1}')
        self.assertEqual(K.odpowiedz_vibe("brak"), "")


if __name__ == "__main__":
    unittest.main()
