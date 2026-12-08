"""Walidacja instancji korpusu: rekonstrukcja Markdowna, unikalność ID, JSON Schema."""

import json
import os
import re

SCIEZKA_SCHEMATU = os.path.join("korpus", "schema", "akt.schema.json")


def odtworz(jednostka):
    tekst = jednostka["tekst"]
    wynik = []
    kursor = 0
    for wpis in jednostka["dzieci"]:
        od, do = wpis["zakres"]["od"], wpis["zakres"]["do"]
        if not (kursor <= od <= do <= len(tekst)):
            raise ValueError("zły zakres %d–%d w %s" % (od, do, jednostka["id"]))
        dziecko = odtworz(wpis["jednostka"])
        if tekst[od:do] != dziecko:
            raise ValueError("wycinek nie odpowiada dziecku %s" % wpis["jednostka"]["id"])
        wynik.extend((tekst[kursor:od], dziecko))
        kursor = do
    wynik.append(tekst[kursor:])
    return "".join(wynik)


def odtworz_dokument(dokument):
    return "".join(e if isinstance(e, str) else odtworz(e) for e in dokument["tresc"])


def jednostki(dokument):
    def rek(j):
        yield j
        for w in j["dzieci"]:
            for x in rek(w["jednostka"]):
                yield x
    for e in dokument["tresc"]:
        if not isinstance(e, str):
            for x in rek(e):
                yield x


def sprawdz_semantyke(dokument, bajty_zrodla):
    """Lista błędów: rekonstrukcja bajt w bajt, unikalne ID z prefiksem aktu, zakres zerowy tylko dla pominięć."""
    bledy = []
    try:
        if odtworz_dokument(dokument).encode("utf-8") != bajty_zrodla:
            bledy.append("rekonstrukcja: tekst złożony z jednostek różni się od pliku źródłowego")
    except ValueError as e:
        bledy.append("rekonstrukcja: %s" % e)
    prefiks = dokument["akt"]["id"]
    widziane = set()
    for j in jednostki(dokument):
        if j["id"] in widziane:
            bledy.append("id: powtórzone %s" % j["id"])
        widziane.add(j["id"])
        if not j["id"].startswith(prefiks + "."):
            bledy.append("id: %s bez prefiksu aktu" % j["id"])
        if j["tekst"] == "" and j["status"] != "pominieta":
            bledy.append("tekst: pusty tekst jednostki %s" % j["id"])
    data = dokument["akt"]["data_stanu"]
    if data is not None and not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])", data):
        bledy.append("data_stanu: niepoprawna data %s" % data)
    return bledy


def walidator_schematu(katalog_repo):
    """Walidator JSON Schema albo None, gdy biblioteka `jsonschema` nie jest zainstalowana."""
    try:
        import jsonschema
    except ImportError:
        return None
    with open(os.path.join(katalog_repo, SCIEZKA_SCHEMATU), encoding="utf-8") as f:
        schemat = json.load(f)
    klasa = jsonschema.validators.validator_for(schemat)
    klasa.check_schema(schemat)
    return klasa(schemat, format_checker=klasa.FORMAT_CHECKER)


def bledy_schematu(walidator, dokument, limit=5):
    wynik = []
    for e in walidator.iter_errors(dokument):
        wynik.append("schemat: %s w %s" % (e.message[:200], "/".join(str(p) for p in e.absolute_path)[:200]))
        if len(wynik) >= limit:
            break
    return wynik
