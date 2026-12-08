"""Budowa korpusu: metadane aktu, zapis `korpus/akty/*.json`, indeks i raport parsera."""

import collections
import csv
import json
import os

from . import walidacja
from .identyfikatory import id_aktu, skrot_aktu
from .parser import do_json, parsuj

WERSJA_FORMATU = "1.0"
PROG_POKRYCIA = 0.98

BRZMIENIA = {
    "ujednolicone": "ujednolicone",
    "jednolite": "jednolite",
    "pierwotne": "pierwotne",
    "pierwotne (zmieniana)": "pierwotne",
}
ZRODLA = {
    "PDF U": "U",
    "OCR (tesseract) PDF U": "U",
    "PDF T": "T",
    "tekst jednolity, PDF T": "T",
    "PDF O": "O",
    "tekst jednolity, PDF O": "O",
    "HTML (API ELI)": "HTML",
}


def metryczka(tekst):
    """Prosty odczyt YAML z nagłówka pliku (pary klucz: wartość w zapisie JSON)."""
    wynik = {}
    linie = tekst.lstrip("﻿").split("\n")
    if not linie or linie[0].strip() != "---":
        return wynik
    for linia in linie[1:]:
        if linia.strip() == "---":
            break
        if ":" not in linia:
            continue
        klucz, wartosc = linia.split(":", 1)
        wartosc = wartosc.strip()
        try:
            wynik[klucz.strip()] = json.loads(wartosc)
        except ValueError:
            wynik[klucz.strip()] = wartosc
    return wynik


def metadane_aktu(wiersz, meta):
    """Pole `akt` według SPEC-KORPUS-JSON.md (metadane pliku, indeks jako źródło zastępcze)."""
    adres = meta.get("eli") or wiersz["eli"]
    prefiks, skrot = id_aktu(adres), skrot_aktu(adres)
    brzmienie_zr = meta.get("brzmienie") or wiersz["brzmienie"]
    brzmienie = BRZMIENIA[brzmienie_zr]
    zrodlo = ZRODLA[meta.get("zrodlo_tekstu") or wiersz["zrodlo_tekstu"]]
    if brzmienie == "ujednolicone":
        data = meta.get("tekst_ujednolicony_z_dnia") or wiersz["tekst_ujednolicony_z_dnia"] or None
    elif brzmienie == "jednolite":
        data = meta.get("tekst_jednolity_z_dnia") or wiersz["tekst_jednolity_z_dnia"] or None
    else:
        data = None
    return {
        "id": prefiks,
        "adres_du": adres,
        "tytul": meta.get("tytul") or wiersz["tytul"],
        "skrot": skrot,
        "brzmienie": brzmienie,
        "zrodlo_brzmienia": zrodlo,
        "data_stanu": data,
        "plik_zrodlowy": wiersz["plik"],
    }


def wynik_linia(wynik, jednostka):
    if jednostka is None:
        return None
    return wynik.tekst.count("\n", 0, jednostka.start) + 1


def zbuduj_akt(katalog_repo, wiersz):
    """Zwraca (dokument JSON, bajty źródła, wynik parsera, kolizje)."""
    with open(os.path.join(katalog_repo, wiersz["plik"]), "rb") as f:
        bajty = f.read()
    tekst = bajty.decode("utf-8")
    akt = metadane_aktu(wiersz, metryczka(tekst))
    wynik = parsuj(tekst)
    tresc, kolizje = do_json(wynik, akt["id"])
    dokument = {"wersja_formatu": WERSJA_FORMATU, "akt": akt, "tresc": tresc}
    return dokument, bajty, wynik, kolizje


def _liczniki(dokument):
    typy = collections.Counter()
    statusy = collections.Counter()
    for j in walidacja.jednostki(dokument):
        typy[j["typ"]] += 1
        if j["status"] != "obecna":
            statusy[j["status"]] += 1
    return dict(sorted(typy.items())), dict(sorted(statusy.items()))


def wczytaj_indeks(katalog_repo):
    with open(os.path.join(katalog_repo, "dane", "indeks.csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def zbuduj_korpus(katalog_repo, katalog_wyjscia, tylko=None, log=print):
    """Buduje korpus dla całego indeksu (albo dla adresów z `tylko`). Zwraca raport."""
    wiersze = wczytaj_indeks(katalog_repo)
    if tylko:
        wiersze = [w for w in wiersze if w["eli"] in tylko]
    katalog_aktow = os.path.join(katalog_wyjscia, "akty")
    os.makedirs(katalog_aktow, exist_ok=True)
    walidator = walidacja.walidator_schematu(katalog_repo)
    if walidator is None:
        log("UWAGA: brak biblioteki jsonschema, walidacja schematu pominięta")
    indeks = []
    raport = []
    for n, wiersz in enumerate(wiersze, 1):
        bledy = []
        ostrzezenia = []
        try:
            dokument, bajty, wynik, kolizje = zbuduj_akt(katalog_repo, wiersz)
        except Exception as e:  # noqa: BLE001 — błąd jednego aktu nie zatrzymuje budowy
            raport.append({"adres_du": wiersz["eli"], "plik_zrodlowy": wiersz["plik"],
                           "bledy": ["wyjatek: %s: %s" % (type(e).__name__, e)], "ostrzezenia": []})
            log("[%d/%d] %s BŁĄD %s" % (n, len(wiersze), wiersz["eli"], e))
            continue
        ostrzezenia.extend(wynik.ostrzezenia)
        for bazowe, nowe, jednostka in kolizje:
            typ = bazowe.rsplit(".", 1)[-1].split("_", 1)[0]
            kod = "powtorzona_numeracja" if typ in ("pkt", "lit") else "kolizja_id"
            ostrzezenia.append({"kod": kod, "linia": wynik_linia(wynik, jednostka),
                                "komunikat": "%s już użyte, nadano %s" % (bazowe, nowe)})
        if wynik.pokrycie < PROG_POKRYCIA:
            ostrzezenia.append({"kod": "niskie_pokrycie", "linia": None,
                                "komunikat": "pokrycie struktury %.1f%% (próg %.0f%%)" % (100 * wynik.pokrycie, 100 * PROG_POKRYCIA)})
        bledy.extend(walidacja.sprawdz_semantyke(dokument, bajty))
        if walidator is not None:
            bledy.extend(walidacja.bledy_schematu(walidator, dokument))
        akt = dokument["akt"]
        plik = "akty/%s.json" % akt["id"]
        with open(os.path.join(katalog_wyjscia, plik), "w", encoding="utf-8", newline="\n") as f:
            json.dump(dokument, f, ensure_ascii=False, separators=(",", ":"))
            f.write("\n")
        typy, statusy = _liczniki(dokument)
        wpis = dict(akt)
        wpis.update({
            "plik_korpusu": "korpus/" + plik,
            "liczba_jednostek": typy,
            "jednostki_nieobecne": statusy,
            "pokrycie_struktury": wynik.pokrycie,
            "ostrzezenia": len(ostrzezenia),
            "bledy": len(bledy),
        })
        indeks.append(wpis)
        raport.append({"adres_du": akt["adres_du"], "id": akt["id"], "plik_zrodlowy": akt["plik_zrodlowy"],
                       "pokrycie_struktury": wynik.pokrycie, "bledy": bledy, "ostrzezenia": ostrzezenia})
        if n % 100 == 0 or bledy:
            log("[%d/%d] %s %s" % (n, len(wiersze), akt["adres_du"], "BŁĘDY: %s" % bledy[:2] if bledy else "ok"))
    with open(os.path.join(katalog_wyjscia, "index.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"wersja_formatu": WERSJA_FORMATU, "liczba_aktow": len(indeks), "akty": indeks},
                  f, ensure_ascii=False, indent=1)
        f.write("\n")
    with open(os.path.join(katalog_wyjscia, "raport-parsera.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(raport, f, ensure_ascii=False, indent=1)
        f.write("\n")
    with open(os.path.join(katalog_wyjscia, "RAPORT-PARSERA.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(raport_md(raport, walidator is not None))
    return raport


def raport_md(raport, ze_schematem=True):
    kody = collections.Counter()
    akty_kod = collections.defaultdict(set)
    for r in raport:
        for o in r["ostrzezenia"]:
            kody[o["kod"]] += 1
            akty_kod[o["kod"]].add(r["adres_du"])
    z_bledami = [r for r in raport if r["bledy"]]
    z_ostrz = [r for r in raport if r["ostrzezenia"] and not r["bledy"]]
    czyste = len(raport) - len(z_bledami) - len(z_ostrz)
    pokrycia = [r.get("pokrycie_struktury", 0) for r in raport if not r["bledy"]]
    L = []
    L.append("# Raport parsera `nomystria.korpus`\n")
    L.append("Wygenerowano poleceniem `python3 -m nomystria.korpus build`. Format: SPEC-KORPUS-JSON.md 1.0.\n")
    L.append("| Miara | Wartość |\n|---|---:|")
    L.append("| akty w indeksie | %d |" % len(raport))
    L.append("| akty z błędami (rekonstrukcja, schemat, wyjątek) | %d |" % len(z_bledami))
    L.append("| akty tylko z ostrzeżeniami | %d |" % len(z_ostrz))
    L.append("| akty bez ostrzeżeń | %d |" % czyste)
    L.append("| akty z pokryciem struktury 100%% | %d |" % sum(1 for p in pokrycia if p >= 1.0))
    L.append("| akty z pokryciem ≥ %.0f%% | %d |" % (100 * PROG_POKRYCIA, sum(1 for p in pokrycia if p >= PROG_POKRYCIA)))
    L.append("| walidacja JSON Schema | %s |" % ("tak" if ze_schematem else "pominięta (brak jsonschema)"))
    L.append("")
    L.append("## Ostrzeżenia według rodzaju\n")
    L.append("| Kod | Wystąpień | Aktów | Znaczenie |\n|---|---:|---:|---|")
    opisy = {
        "etykieta_poza_kolejnoscia": "linia wygląda jak etykieta, ale numer nie pasuje do kolejności; zostaje tekstem rodzica",
        "art_nierozpoznany": "linia zaczyna się od „Art”, ale zapis etykiety jest nietypowy (zwykle OCR)",
        "kolejnosc_art": "numer artykułu nie rośnie (powtórzenie, cytat lub błąd konwersji)",
        "kolizja_id": "dwie jednostki o tym samym adresie bazowym (art., ust., §, nagłówek); druga dostaje ~2",
        "powtorzona_numeracja": "drugie wyliczenie od 1) w tym samym rodzicu; punkty dostają ~2 (reguła 6)",
        "kolejnosc_jednostek": "ustęp lub paragraf w źródle stoi poza kolejnością numerów; przyjęty w kolejności źródła",
        "cudzyslow_niezamkniety": "niezamknięty cudzysłów „ wstrzymał rozpoznawanie etykiet",
        "niskie_pokrycie": "część tekstu po pierwszym artykule leży poza artykułami i załącznikami",
        "brak_artykulow": "w pliku nie rozpoznano artykułów",
    }
    for kod, n in kody.most_common():
        L.append("| `%s` | %d | %d | %s |" % (kod, n, len(akty_kod[kod]), opisy.get(kod, "")))
    L.append("")
    L.append("## Akty z błędami\n")
    if not z_bledami:
        L.append("Brak.\n")
    for r in z_bledami:
        L.append("- `%s` (%s): %s" % (r["adres_du"], r["plik_zrodlowy"], "; ".join(r["bledy"][:3])))
    L.append("")
    L.append("## Akty z istotnymi ostrzeżeniami\n")
    L.append("Istotne to: brak artykułów, pokrycie poniżej progu, kolizja ID, niezamknięty cudzysłów, nierosnący numer artykułu. Pełna lista ostrzeżeń z numerami linii jest w `raport-parsera.json`.\n")
    L.append("| Akt | Pokrycie | Ostrzeżenia istotne | Wszystkie ostrzeżenia |\n|---|---:|---|---:|")
    istotne_kody = ("brak_artykulow", "niskie_pokrycie", "kolizja_id", "cudzyslow_niezamkniety", "kolejnosc_art")
    for r in sorted(raport, key=lambda r: r.get("pokrycie_struktury", 0)):
        istotne = collections.Counter(o["kod"] for o in r["ostrzezenia"] if o["kod"] in istotne_kody)
        if not istotne or r["bledy"]:
            continue
        L.append("| `%s` | %.1f%% | %s | %d |" % (
            r["adres_du"], 100 * r.get("pokrycie_struktury", 0),
            ", ".join("%s×%d" % kv for kv in sorted(istotne.items())), len(r["ostrzezenia"])))
    L.append("")
    return "\n".join(L)
