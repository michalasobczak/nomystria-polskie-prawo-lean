#!/usr/bin/env python3
"""S014: generator lokalnej strony katalogu pojęć.

Czyta przyjęte wpisy `katalog-pojec/katalog.csv`, dopasowuje je do fragmentów korpusu tą samą
metodą co `katalog-pojec/pokrycie.py`, liczy rozkłady, a wynik wpisuje jako JSON
do `szablon.html`. Powstaje jeden plik `katalog-pojec.html`, który działa z dysku, bez serwera
i bez sieci. Tylko biblioteka standardowa; nic nie zapisuje poza `strona/`.

    python3 strona/buduj.py            # buduje strona/katalog-pojec.html
    python3 strona/buduj.py --dane X   # zapisuje same dane (JSON) do pliku X, do testów
"""
import collections
import csv
import json
import os
import re
import sys

TU = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TU)
sys.path.insert(0, os.path.join(REPO, "katalog-pojec"))
import pokrycie as P  # noqa: E402

SZABLON = os.path.join(TU, "szablon.html")
WYNIK = os.path.join(TU, "katalog-pojec.html")
INDEKS = os.path.join(REPO, "dane", "indeks.csv")
ZNACZNIK = "/*__DANE__*/"

DEKADY = ["przed 1990", "1990–1999", "2000–2009", "2010–2019", "od 2020"]
WARSTWY = {
    "W1": "stałe zwroty", "W2": "czasowniki modalne", "W3": "czasowniki: stosuje|stosują",
    "W4": "być + imiesłów", "W5": "„… się”", "W6": "przeczenia", "W7": "początki zdań",
    "W8": "terminy i czas", "W9": "przed odesłaniem", "W10": "koniec elementu wyliczenia",
    "W11": "przed dwukropkiem", "W12": "tytuły jednostek",
}
# Pełniejszy opis warstwy: co łapie i przykłady (karta zwrotu, zakładka „O katalogu”).
WARSTWY_OPIS = {
    "W1": "Wielowyrazowe formuły (3–6 słów) powtarzane w wielu ustawach – język techniki prawodawczej. "
          "Np. „o których mowa w”, „należy przez to rozumieć”, „stosuje się odpowiednio”, „wchodzi w życie po upływie”.",
    "W2": "Pojedyncze słowa nadające przepisowi moc: można, trzeba, wolno, przysługuje. "
          "Np. „może”, „mogą”, „obowiązany”, „należy”, „przysługuje”.",
    "W3": "Czasowniki w 3. osobie zapisane jako para: liczba pojedyncza|liczba mnoga. "
          "Np. „stosuje|stosują”, „podlega|podlegają”, „przekazuje|przekazują”, „wykreśla|wykreślają”.",
    "W4": "Konstrukcja „być + imiesłów” (strona bierna i stany powinności), bez względu na formę „być”. "
          "Np. „jest obowiązany”, „są obowiązane”, „jest niezbędne”, „są prowadzone”.",
    "W5": "Czasownik z „się” – bezosobowe polecenia i definicje. "
          "Np. „stosuje się”, „rozumie się”, „składa się”, „ustala się”, „uważa się”.",
    "W6": "„nie” + następny wyraz – zakazy, wyłączenia, granice. "
          "Np. „nie stosuje”, „nie może”, „nie później”, „nie można”.",
    "W7": "Pierwsze 1–3 słowa zdania lub punktu – jak przepis się zaczyna. "
          "Np. „Jeżeli”, „W przypadku”, „Kto”, „Ilekroć”, „Chyba że”.",
    "W8": "Wyrażenia czasu i terminów. "
          "Np. „od dnia”, „w terminie”, „co najmniej”, „niezwłocznie”, „nie później niż”, „w okresie”.",
    "W9": "Słowa tuż przed adresem innego przepisu („art.”, „ust.”, „pkt”, „ustawy z dnia”). "
          "Np. „o którym mowa w”, „z zastrzeżeniem”, „w rozumieniu”, „zmienianej w”.",
    "W10": "Ostatni znak lub spójnik przedostatniego elementu wyliczenia – mówi, czy wyliczenie jest łączne czy rozłączne. "
           "Np. „spójnik: lub”, „spójnik: albo”, „spójnik: oraz”, „znak: ;”.",
    "W11": "Ostatnie słowa wprowadzenia przed dwukropkiem, za którym idzie wyliczenie. "
           "Np. „zawiera:”, „w drodze rozporządzenia:”, „jeżeli:”, „w przypadku:”, „jest mowa o:” (z „Ilekroć w ustawie jest mowa o:”).",
    "W12": "Tytuły rozdziałów, działów i oddziałów oraz słowo „(uchylony)”. "
           "Np. „Przepisy ogólne”, „Przepisy karne”, „Przepisy przejściowe i końcowe”, „Zmiany w przepisach obowiązujących”.",
}
ROLE = {
    "typ:definicja": "wyjaśnia znaczenie pojęcia", "typ:zakres": "określa, do czego ustawa lub przepis się stosuje",
    "typ:obowiązek": "nakazuje coś zrobić", "typ:uprawnienie": "pozwala coś zrobić albo przyznaje prawo",
    "typ:zakaz": "zabrania", "typ:skutek": "mówi, co następuje z mocy prawa",
    "typ:właściwość": "wskazuje organ i jego zadania", "typ:odesłanie": "każe stosować inny przepis",
    "typ:delegacja": "upoważnia do wydania rozporządzenia lub aktu", "typ:sankcja": "przewiduje karę",
    "typ:przejściowy": "reguluje przejście ze starego stanu prawnego", "typ:zmieniający": "zmienia inną ustawę",
    "typ:wejście_w_życie": "mówi, kiedy przepis zaczyna obowiązywać", "typ:uchylony": "przepis uchylony",
    "typ:ustrojowy": "tworzy instytucję albo opisuje jej budowę", "typ:wartość": "podaje kwotę, stawkę, próg",
    "typ:cecha": "opisuje formę albo tryb działania",
    "skladnik:warunek": "kiedy przepis ma zastosowanie", "skladnik:wyjątek": "kiedy przepisu się nie stosuje",
    "skladnik:termin": "do kiedy albo w jakim czasie", "skladnik:modalność": "musi, może, powinien",
    "skladnik:skutek": "co z tego wynika", "skladnik:odesłanie": "wskazanie innego przepisu",
    "skladnik:podmiot": "kto: organ, osoba, instytucja", "skladnik:spójnik_wyliczenia": "i, oraz, lub, albo w wyliczeniu",
}


def dekada(rok):
    return 0 if rok < 1990 else 1 if rok < 2000 else 2 if rok < 2010 else 3 if rok < 2020 else 4


def krotki_tytul(t):
    t = re.sub(r"^Ustawa z dnia .+? r\.\s*[-–]?\s*", "", t).strip().rstrip(".")
    return t[:1].upper() + t[1:]


def wczytaj_akty():
    with open(INDEKS, encoding="utf-8") as f:
        return {a["eli"]: a for a in csv.DictReader(f)}


def wczytaj_wpisy():
    with open(P.PLIK_KATALOGU, encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r["status"] == "przyjęty"]


def zbierz():
    akty = wczytaj_akty()
    wpisy = wczytaj_wpisy()
    frs, _, kat = P.przebieg()
    frag_dek = [0] * 5
    ile_rol = {"typy": [0] * 5, "skladniki": [0] * 5}
    # mapy cieplne: ile fragmentów z ustaw danej dekady ma sygnał roli / trafienie z warstwy
    mapy = {"fragmenty": [0] * 5, "fragmenty_z_tytulami": frag_dek,
            "role": {r: [0] * 5 for r in ROLE}, "warstwy": {w: [0] * 5 for w in WARSTWY}}
    licz = collections.defaultdict(lambda: [0, [0] * 5, collections.Counter()])
    for f in frs:
        d = dekada(int(akty[f["eli"]]["data_aktu"][:4]))
        frag_dek[d] += 1
        for w in {w for w, _ in f["trafienia"]}:  # warstwy liczone także na tytułach (W12)
            mapy["warstwy"][w][d] += 1
        if f["rola"] != "tytul":
            mapy["fragmenty"][d] += 1
            for r in f["role"]:
                mapy["role"][r][d] += 1
        if f["rola"] != "tytul":  # ile typów i ile składników ma fragment (0, 1, 2, 3, 4+)
            for klucz, prefiks in (("typy", "typ:"), ("skladniki", "skladnik:")):
                ile_rol[klucz][min(4, sum(1 for r in f["role"] if r.startswith(prefiks)))] += 1
        for w, k in set(f["trafienia"]):
            x = licz[(w, k)]
            x[0] += 1
            x[1][d] += 1
            x[2][f["eli"]] += 1
    uzyte_akty = set()
    out = []
    for r in sorted(wpisy, key=lambda r: r["id"]):
        n, dek, wg_aktu = licz.get((r["warstwa"], r["wzorzec"]), (0, [0] * 5, collections.Counter()))
        top = sorted(wg_aktu.items(), key=lambda x: (-x[1], x[0]))[:3]
        eli_przykladu = r["przyklad_adres"].split(" ", 1)[0]
        uzyte_akty.update([e for e, _ in top] + [eli_przykladu])
        out.append({
            "id": r["id"], "w": r["warstwa"], "z": r["wzorzec"],
            "r": [x for x in r["rola"].split(";") if x],
            "n": int(r["wystapienia"]), "u": int(r["ustawy"]), "f": n, "d": dek,
            "t": [[e, c] for e, c in top],
            "pa": r["przyklad_adres"], "p": r["przyklad"], "uw": r["uwagi"],
        })
    with open(os.path.join(REPO, "katalog-pojec", "wyniki", "pokrycie.json"), encoding="utf-8") as f:
        pokrycie = json.load(f)
    return {
        "wersja": 1,
        "warstwy": WARSTWY, "warstwy_opis": WARSTWY_OPIS, "role": ROLE, "dekady": DEKADY, "fragmenty_dekady": frag_dek,
        "akty": {e: [krotki_tytul(akty[e]["tytul"]), akty[e]["data_aktu"][:4], akty[e]["isap"]]
                 for e in sorted(uzyte_akty) if e in akty},
        "wpisy": out,
        "pokrycie": {"fragmenty": pokrycie["fragmenty"], "reszta": pokrycie["reszta"],
                     "sciezka": pokrycie["poziomy"]["razem"]["odsetek_sciezka"],
                     "role_fragmentow": dict(sorted(pokrycie["role_fragmentow"].items())),
                     "ile_rol": ile_rol},
        "mapy": mapy,
    }


def json_do_html(dane):
    """JSON bezpieczny wewnątrz <script type="application/json">: bez zamknięcia znacznika."""
    s = json.dumps(dane, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return s.replace("<", "\\u003c")  # każdy „<” tylko w napisach JSON, więc bez zmiany znaczenia


def zbuduj(dane, sciezka=WYNIK):
    with open(SZABLON, encoding="utf-8") as f:
        szablon = f.read()
    assert szablon.count(ZNACZNIK) == 1
    with open(sciezka, "w", encoding="utf-8") as f:
        f.write(szablon.replace(ZNACZNIK, json_do_html(dane)))
    return sciezka


def main():
    dane = zbierz()
    if len(sys.argv) > 2 and sys.argv[1] == "--dane":
        with open(sys.argv[2], "w", encoding="utf-8") as f:
            json.dump(dane, f, ensure_ascii=False, sort_keys=True)
        return
    print("strona: %s (%d wpisów)" % (zbuduj(dane), len(dane["wpisy"])))


if __name__ == "__main__":
    main()
