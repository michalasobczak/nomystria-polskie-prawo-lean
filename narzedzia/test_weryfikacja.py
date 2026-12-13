#!/usr/bin/env python3
"""Testy regresji S013 (bramki G2, G4–G8): bez sieci i bez prawdziwego CLI modelu.

    python3 -m unittest narzedzia/test_weryfikacja.py

CLI modelu zastępuje atrapa, która zwraca przygotowaną kopertę JSON, stderr i kod wyjścia.
"""

import contextlib
import glob
import io
import json
import re
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest

TU = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TU)
import przebieg as P  # noqa: E402
import weryfikacja as W  # noqa: E402

RAPORT = os.path.join(W.REPO, "analizy", "DU_2022_2280.md")


def raport_testowy():
    meta = P.czytaj_naglowek(RAPORT)
    return meta["eli"], meta["plik"], W.znaleziska(W.wczytaj(RAPORT))


class Atrapa:
    """Podstawia CLI modelu: zapisuje kopertę, stderr i kod wyjścia, które atrapa odda."""

    def __init__(self):
        self.katalog = tempfile.mkdtemp()
        self.skrypt = os.path.join(self.katalog, "atrapa-cli")
        with open(self.skrypt, "w") as f:
            f.write('#!/bin/sh\necho x >> "%s/wywolania"\ncat "%s/stdout"\ncat "%s/stderr" >&2\nexit $(cat "%s/kod")\n'
                    % ((self.katalog,) * 4))
        os.chmod(self.skrypt, os.stat(self.skrypt).st_mode | stat.S_IEXEC)
        self.ustaw({"status": "SUCCESS", "response": "{}"})

    def ustaw(self, koperta, stderr="", kod=0):
        for nazwa, tresc in (("stdout", json.dumps(koperta, ensure_ascii=False)), ("stderr", stderr), ("kod", str(kod))):
            with open(os.path.join(self.katalog, nazwa), "w", encoding="utf-8") as f:
                f.write(tresc)

    def model(self):
        return {"id": "atrapa", "dostawca": "test", "cli": self.skrypt}

    def wywolania(self):
        p = os.path.join(self.katalog, "wywolania")
        return open(p).read().count("\n") if os.path.exists(p) else 0

    def usun(self):
        shutil.rmtree(self.katalog)


def poprawna_odpowiedz(mapa, werdykt="POTWIERDZAM", cytaty=None):
    return {z: {"werdykt": werdykt, "uzasadnienie": "u", "cytaty": cytaty or [], "waga": "zgodna",
                "istotnosc": "istotne", "propozycja": "poprawna", "uwaga_do_propozycji": "-"} for z in mapa}


class TestBramkiS013(unittest.TestCase):

    def setUp(self):
        self.atrapa = Atrapa()
        self.tmp = tempfile.mkdtemp()
        self.stare = (W.LOKALNE, W.WYNIKI)
        W.LOKALNE, W.WYNIKI = os.path.join(self.tmp, "lokalne"), os.path.join(self.tmp, "wyniki")
        os.makedirs(W.LOKALNE)

    def tearDown(self):
        W.LOKALNE, W.WYNIKI = self.stare
        self.atrapa.usun()
        shutil.rmtree(self.tmp)

    # G4: ślepa ocena ------------------------------------------------------------------

    def test_g4_zapytania_wszystkich_raportow_sa_slepe(self):
        sprawdzone = 0
        for sciezka in W.raporty():
            meta = P.czytaj_naglowek(sciezka)
            lista = W.znaleziska(W.wczytaj(sciezka))
            if not lista:
                continue
            tekst, mapa, _ = W.zapytanie(meta["eli"], meta["plik"], lista)
            W.sprawdz_slepote(tekst)
            self.assertNotIn("data_analizy:", tekst)
            self.assertEqual(sorted(mapa.values()), sorted(n for n, _ in lista))
            self.assertLess(len(tekst.encode("utf-8")), W.LIMIT_BAJTOW)
            sprawdzone += 1
        self.assertGreater(sprawdzone, 0)

    def test_g4_negatywna_nazwa_modelu_blokuje_zapytanie(self):
        eli, plik, lista = raport_testowy()
        numer, tresc = lista[0]
        tekst, _, _ = W.zapytanie(eli, plik, [(numer, tresc + "\nOcena: Claude Opus.")])
        with self.assertRaises(W.BladWeryfikacji):
            W.sprawdz_slepote(tekst)

    def test_g4_wyraz_zawierajacy_nazwe_nie_blokuje(self):
        eli, plik, lista = raport_testowy()
        numer, tresc = lista[0]
        tekst, _, _ = W.zapytanie(eli, plik, [(numer, tresc + "\nPo opuszczeniu lokalu.")])
        W.sprawdz_slepote(tekst)

    def test_kolejnosc_losowa_ale_powtarzalna(self):
        eli, plik, lista = raport_testowy()
        _, m1, _ = W.zapytanie(eli, plik, lista)
        _, m2, _ = W.zapytanie(eli, plik, lista)
        self.assertEqual(m1, m2)
        self.assertNotEqual(list(m1.values()), [n for n, _ in lista])

    def test_wyciag_dla_duzej_ustawy_zawiera_przepisy_znalezisk(self):
        duze = [s for s in W.raporty() if W.znaleziska(W.wczytaj(s))
                and len(W.bez_naglowka(W.wczytaj(os.path.join(W.REPO, P.czytaj_naglowek(s)["plik"])))) > W.LIMIT_ZNAKOW]
        self.assertTrue(duze)
        meta = P.czytaj_naglowek(duze[0])
        lista = W.znaleziska(W.wczytaj(duze[0]))
        tekst, wyciag = W.tekst_ustawy(meta["plik"], [t for _, t in lista])
        self.assertTrue(wyciag)
        self.assertLessEqual(len(tekst), W.LIMIT_ZNAKOW * 2)
        nr = __import__("re").findall(r"art\. (\d+[a-z]*)", W.RE_PRZEPISY.findall(lista[0][1])[0])[0]
        self.assertRegex(tekst, r"(?m)^Art\. %s\." % nr)

    # G5: nic nie znika ----------------------------------------------------------------

    def test_g5_liczba_znalezisk_zgodna_z_naglowkiem_raportu(self):
        for sciezka in W.raporty():
            meta = P.czytaj_naglowek(sciezka)
            self.assertEqual(len(W.znaleziska(W.wczytaj(sciezka))), meta["znaleziska"], sciezka)

    def test_g5_raporty_s003_bez_zmian(self):
        wynik = subprocess.run(["git", "status", "--porcelain", "--", "analizy/DU_*.md"], cwd=W.REPO, capture_output=True, text=True)
        self.assertEqual(wynik.stdout.strip(), "")

    # G6: pozorny sukces ---------------------------------------------------------------

    def _zweryfikuj(self):
        eli, plik, lista = raport_testowy()
        return W.zweryfikuj(self.atrapa.model(), eli, plik, lista)

    def test_g6_odmowa_narzedzia_przy_statusie_success_to_blad(self):
        eli, plik, lista = raport_testowy()
        _, mapa, _ = W.zapytanie(eli, plik, lista)
        # odpowiedź poprawna co do schematu: jedyną wadą jest odmowa narzędzia
        self.atrapa.ustaw({"status": "SUCCESS", "response": json.dumps(poprawna_odpowiedz(mapa)),
                           "denied_actions": [{"tool": "RunCommand"}]})
        with self.assertRaises(W.BladWeryfikacji):
            self._zweryfikuj()
        self.assertEqual(self.atrapa.wywolania(), 2)  # jedna ponowna próba, potem błąd

    def test_g6_uciecie_limitem_czasu_to_blad(self):
        eli, plik, lista = raport_testowy()
        _, mapa, _ = W.zapytanie(eli, plik, lista)
        self.atrapa.ustaw({"status": "SUCCESS", "response": json.dumps(poprawna_odpowiedz(mapa))},
                          stderr="print timeout reached, partial output")
        with self.assertRaises(W.BladWeryfikacji):
            self._zweryfikuj()

    def test_g6_zgloszone_uciecie_zapytania_to_blad(self):
        eli, plik, lista = raport_testowy()
        _, mapa, _ = W.zapytanie(eli, plik, lista)
        odp = "Wejście zostało ucięte przez system (`<truncated 24257 bytes>`).\n" + json.dumps(poprawna_odpowiedz(mapa))
        self.atrapa.ustaw({"status": "SUCCESS", "response": odp})
        with self.assertRaises(W.BladWeryfikacji):
            self._zweryfikuj()

    def test_wyciag_bez_sasiadow_gdy_wyciag_z_sasiadami_za_duzy(self):
        sciezka = os.path.join(W.REPO, "analizy", "DU_2016_996.md")
        meta = P.czytaj_naglowek(sciezka)
        lista = W.znaleziska(W.wczytaj(sciezka))
        tresci = [t for _, t in lista]
        z_sasiadami, _ = W.tekst_ustawy(meta["plik"], tresci, True, True)
        bez_sasiadow, _ = W.tekst_ustawy(meta["plik"], tresci, True, False)
        self.assertLess(len(bez_sasiadow), len(z_sasiadami))
        tekst, _, wyciag = W.zapytanie(meta["eli"], meta["plik"], lista)
        self.assertTrue(wyciag)
        self.assertIn("bez sąsiednich artykułów", tekst)
        self.assertLessEqual(len(tekst.encode("utf-8")), W.LIMIT_BAJTOW)

    def test_stopnie_wyciagu_na_sztucznej_ustawie(self):
        plik = os.path.join(self.tmp, "ustawa.md")
        with open(plik, "w", encoding="utf-8") as f:
            f.write("\n\n".join("Art. %d. Treść artykułu numer %d." % (n, n) for n in range(1, 11)))
        znalezisko = "### Z1. Tytuł [LUKA, waga: niska, pewność: niska]\n\n**Przepisy:** art. 5, art. 8–9\n"
        def numery(tekst):
            return re.findall(r"(?m)^Art\. (\d+)\.", tekst)
        bez, _ = W.tekst_ustawy(plik, [znalezisko], True, False)
        self.assertEqual(numery(bez), ["1", "5", "8", "9"])
        z, _ = W.tekst_ustawy(plik, [znalezisko], True, True)
        self.assertEqual(numery(z), ["1", "4", "5", "6", "7", "8", "9", "10"])

    def test_zapytanie_ponad_limit_dostaje_wyciag(self):
        meta = P.czytaj_naglowek(os.path.join(W.REPO, "analizy", "DU_2023_412.md"))
        lista = W.znaleziska(W.wczytaj(os.path.join(W.REPO, "analizy", "DU_2023_412.md")))
        tekst, _, wyciag = W.zapytanie(meta["eli"], meta["plik"], lista)
        self.assertTrue(wyciag)
        self.assertLessEqual(len(tekst.encode("utf-8")), W.LIMIT_BAJTOW)

    def test_g6_status_inny_niz_success_i_kod_wyjscia(self):
        eli, plik, lista = raport_testowy()
        _, mapa, _ = W.zapytanie(eli, plik, lista)
        poprawna = json.dumps(poprawna_odpowiedz(mapa))
        self.atrapa.ustaw({"status": "FAILURE", "response": poprawna})
        with self.assertRaises(W.BladWeryfikacji):
            self._zweryfikuj()
        self.atrapa.ustaw({"status": "SUCCESS", "response": poprawna}, kod=1)
        with self.assertRaises(W.BladWeryfikacji):
            self._zweryfikuj()

    def test_g6_brak_werdyktu_dla_znaleziska_to_blad(self):
        eli, plik, lista = raport_testowy()
        _, mapa, _ = W.zapytanie(eli, plik, lista)
        odp = poprawna_odpowiedz(mapa)
        odp.pop(sorted(mapa)[0])
        self.atrapa.ustaw({"status": "SUCCESS", "response": json.dumps(odp)})
        with self.assertRaises(W.BladWeryfikacji):
            self._zweryfikuj()

    def test_g6_pole_spoza_schematu_to_blad(self):
        eli, plik, lista = raport_testowy()
        _, mapa, _ = W.zapytanie(eli, plik, lista)
        odp = poprawna_odpowiedz(mapa)
        for pole, zla in (("werdykt", "RACZEJ_TAK"), ("waga", "duza")):
            zepsuta = json.loads(json.dumps(odp))
            zepsuta[sorted(mapa)[0]][pole] = zla
            self.atrapa.ustaw({"status": "SUCCESS", "response": json.dumps(zepsuta)})
            with self.assertRaises(W.BladWeryfikacji):
                self._zweryfikuj()

    def test_poprawna_odpowiedz_wraca_do_numerow_raportu(self):
        eli, plik, lista = raport_testowy()
        _, mapa, _ = W.zapytanie(eli, plik, lista)
        self.atrapa.ustaw({"status": "SUCCESS", "response": "```json\n%s\n```" % json.dumps(poprawna_odpowiedz(mapa))})
        werdykty, meta = self._zweryfikuj()
        self.assertEqual(sorted(werdykty), sorted(n for n, _ in lista))
        for z, numer in mapa.items():
            self.assertEqual(werdykty[numer]["oznaczenie_w_zapytaniu"], z)
        self.assertEqual(meta["proby"], 1)

    # cytaty weryfikatora --------------------------------------------------------------

    def test_odrzucenie_udokumentowane_tylko_z_cytatem_zgodnym(self):
        eli, plik, lista = raport_testowy()
        _, mapa, _ = W.zapytanie(eli, plik, lista)
        prawdziwy = "Krajowa Rada na podstawie złożonych dokumentów i oświadczeń podejmuje uchwałę"
        for cytaty, oczekiwane in (([{"tekst": prawdziwy, "akt": eli, "jednostka": "art. 71 ust. 1"}], True),
                                   ([{"tekst": "zdanie, którego nie ma w żadnej ustawie z korpusu", "akt": eli, "jednostka": "art. 1"}], False),
                                   ([], False)):
            werdykty = W.ocen_odpowiedz(poprawna_odpowiedz(mapa, "ODRZUCAM", cytaty), mapa, plik)
            self.assertTrue(all(v["odrzucenie_udokumentowane"] is oczekiwane for v in werdykty.values()), cytaty)

    # G7: integralność wejść -----------------------------------------------------------

    def test_g7_plik_wyniku_ma_sha256_wejsc_i_status(self):
        eli, plik, lista = raport_testowy()
        _, mapa, _ = W.zapytanie(eli, plik, lista)
        self.atrapa.ustaw({"status": "SUCCESS", "response": json.dumps(poprawna_odpowiedz(mapa)), "usage": {"input_tokens": 5}})
        wynik = W.weryfikuj_raport(RAPORT, self.atrapa.model(), "2026-12-11")
        self.assertEqual(wynik["status"], "ok")
        zapisany = W.czytaj_json(W.plik_wyniku(eli))
        self.assertEqual(set(zapisany["sha256"]), {"analizy/DU_2022_2280.md", plik, "prompty/weryfikacja-znaleziska.md"})
        for rel, skrot in zapisany["sha256"].items():
            self.assertEqual(W.sha256(os.path.join(W.REPO, rel)), skrot)
        self.assertEqual(len(zapisany["werdykty"]), zapisany["znaleziska"])

    def test_g7_blad_zapisuje_brak_z_przyczyna_i_liczy_proby(self):
        self.atrapa.ustaw({"status": "FAILURE"})
        for proba in (1, 2):
            wynik = W.weryfikuj_raport(RAPORT, self.atrapa.model(), "2026-12-11")
            self.assertEqual(wynik["status"], "brak")
            self.assertEqual(wynik["proby_raportu"], proba)
            self.assertIn("status CLI", wynik["przyczyna"])

    def test_przebieg_rownolegly_zapisuje_osobny_wynik_dla_kazdego_raportu(self):
        sciezki = [s for s in W.raporty() if W.znaleziska(W.wczytaj(s))][:4]
        self.atrapa.ustaw({"status": "FAILURE"})
        wyniki = list(W.przebieg_w(sciezki, self.atrapa.model(), "2026-12-11", watki=3))
        self.assertEqual(len(wyniki), 4)
        self.assertEqual(len(glob.glob(os.path.join(W.WYNIKI, "DU_*.json"))), 4)
        self.assertEqual(self.atrapa.wywolania(), 8)  # po dwie próby na raport

    # kolumna „Weryfikacja” w tabeli analiz (przebieg.py) --------------------------

    def test_kolumna_weryfikacji_w_tabeli_analiz(self):
        # raport z werdyktem NIEPEWNE: liczą się tylko werdykty POTWIERDZAM
        wynik = W.czytaj_json(os.path.join(W.REPO, "analizy", "weryfikacja", "DU_2022_2014.json"))
        oczekiwane = sum(v["werdykt"] == "POTWIERDZAM" for v in wynik["werdykty"].values())
        self.assertLess(oczekiwane, wynik["znaleziska"])
        tekst, potwierdzone, n = P.weryfikacja_krzyzowa("DU/2022/2014")
        self.assertEqual((potwierdzone, n), (oczekiwane, wynik["znaleziska"]))
        self.assertEqual(tekst, "[%d/%d (%d%%)](analizy/weryfikacja/DU_2022_2014.json)"
                         % (oczekiwane, n, round(100 * oczekiwane / n)))
        self.assertEqual(P.weryfikacja_krzyzowa("DU/1900/1"), ("", 0, 0))

    def test_kolumna_pusta_gdy_weryfikacja_bez_wyniku(self):
        stare = P.ANALIZY
        P.ANALIZY = self.tmp
        try:
            os.makedirs(os.path.join(self.tmp, "weryfikacja"))
            with open(os.path.join(self.tmp, "weryfikacja", "DU_2022_2280.json"), "w", encoding="utf-8") as f:
                json.dump({"status": "brak", "znaleziska": 6}, f)
            self.assertEqual(P.weryfikacja_krzyzowa("DU/2022/2280"), ("", 0, 0))
        finally:
            P.ANALIZY = stare

    def test_kolumna_pusta_gdy_plik_weryfikacji_uszkodzony(self):
        stare = P.ANALIZY
        P.ANALIZY = self.tmp
        try:
            os.makedirs(os.path.join(self.tmp, "weryfikacja"))
            uszkodzone = ['{"status": "ok", "znalez', "[]", '{"status": "ok", "znaleziska": 3}',
                          '{"status": "ok", "znaleziska": 2, "werdykty": {"Z1": "POTWIERDZAM"}}',
                          '{"status": "ok", "znaleziska": "dużo", "werdykty": {}}',
                          '{"status": "ok", "znaleziska": 1, "werdykty": {"Z1": {"werdykt": "POTWIERDZAM"},'
                          ' "Z2": {"werdykt": "POTWIERDZAM"}}}']
            for tresc in uszkodzone:
                with open(os.path.join(self.tmp, "weryfikacja", "DU_2022_2280.json"), "w", encoding="utf-8") as f:
                    f.write(tresc)
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(P.weryfikacja_krzyzowa("DU/2022/2280"), ("", 0, 0), tresc)
        finally:
            P.ANALIZY = stare

    # G2: zestaw kontrolny -------------------------------------------------------------

    def test_g2_zestaw_kontrolny(self):
        pliki = sorted(glob.glob(os.path.join(W.KONTROLNE, "K*.md")))
        self.assertEqual(len(pliki), 12)
        for nazwa, meta, lista in W.kontrolne():
            tresc = W.wczytaj(os.path.join(W.KONTROLNE, nazwa + ".md"))
            self.assertIn("## Dlaczego fałszywe", tresc, nazwa)
            ustawa = W.bez_naglowka(W.wczytaj(os.path.join(W.REPO, meta["plik"])))
            self.assertLessEqual(len(ustawa), W.LIMIT_ZNAKOW, nazwa)
            cytaty, zgodne = P.sprawdz_cytaty(lista[0][1], meta["plik"])
            self.assertGreater(cytaty, 0, nazwa)
            self.assertEqual(cytaty, zgodne, nazwa)
            tekst, _, _ = W.zapytanie(meta["eli"], meta["plik"], lista)
            W.sprawdz_slepote(tekst)
            self.assertNotIn("Dlaczego fałszywe", tekst, nazwa)


if __name__ == "__main__":
    unittest.main()
