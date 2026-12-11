"""S009: drzewo aktu z parsera S004 i fragmenty tekstu własnego węzłów.

Każdy węzeł drzewa (artykuł, ustęp, paragraf, punkt, litera, tiret) daje fragmenty
tekstu, który nie należy do jego dzieci:

- `tekst`: cały tekst liścia (węzła bez dzieci);
- `wprowadzenie`: tekst przed pierwszym dzieckiem (np. „Petycja powinna zawierać:”);
- `czesc_wspolna`: tekst po ostatnim dziecku (np. „– i poinformowania organu…”);
- `miedzy`: tekst między dziećmi (rzadki, zwykle artefakt konwersji);
- `tytul`: tytuł jednostki systematyzującej (rozdziału, działu…).

Fragmenty razem z etykietami węzłów i fragmentami dzieci pokrywają tekst każdej
jednostki bez braków i nakładania (bramka G1). Załączniki są pomijane.

    python3 katalog-pojec/drzewo.py DU/2014/1195          # wypisz fragmenty aktu
"""

import csv
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "lean", "generator"))

from nomystria.korpus.parser import TYPY_NAGLOWKOW, parsuj, ustal_status  # noqa: E402

INDEKS = os.path.join(REPO, "dane", "indeks.csv")
ETYKIETY = {
    "art": "art. %s", "ust": "ust. %s", "par": "§ %s", "pkt": "pkt %s",
    "lit": "lit. %s", "tiret": "tiret %s", "podtiret": "podtiret %s",
}
POMIJANE = ("zal",)


def akty(tylko=None):
    """Wiersze indeksu (eli, tytul, plik), opcjonalnie tylko wskazane ELI."""
    with open(INDEKS, encoding="utf-8") as f:
        for w in csv.DictReader(f):
            if tylko is None or w["eli"] in tylko:
                yield w


def wczytaj(wiersz):
    with open(os.path.join(REPO, wiersz["plik"]), encoding="utf-8") as f:
        return f.read()


def _oznaczenie(j, licznik):
    if j.typ in ("tiret", "podtiret"):
        return ETYKIETY[j.typ] % licznik
    return ETYKIETY[j.typ] % j.oznaczenie


def fragmenty(eli, tekst, wynik=None):
    """Fragmenty tekstu własnego wszystkich węzłów aktu, w kolejności tekstu.

    Każdy fragment to słownik: eli, adres, typ_wezla, rola, start, koniec, tekst,
    uchylona, tytul (najbliższej jednostki systematyzującej), adres_rodzica, ma_dzieci.
    """
    wynik = wynik or parsuj(tekst)
    t = wynik.tekst
    out = []

    def frag(j, adres, rola, a, b, uchylona, tytul, adres_rodzica):
        if b is None or a is None or b <= a or not t[a:b].strip():
            return
        out.append({
            "eli": eli, "adres": adres, "typ_wezla": j.typ, "rola": rola,
            "start": a, "koniec": b, "tekst": t[a:b], "uchylona": uchylona,
            "tytul": tytul, "adres_rodzica": adres_rodzica, "ma_dzieci": bool(j.dzieci),
        })

    def idz(j, sciezka, tytul, adres_rodzica, uchylony_przodek):
        if j.typ in POMIJANE:
            return
        status = ustal_status(t, j)
        uchylona = uchylony_przodek or status != "obecna"
        if j.typ in TYPY_NAGLOWKOW:
            koniec_tytulu = j.dzieci[0].start if j.dzieci else j.koniec
            tytul_tu = " ".join(t[j.koniec_etykiety:koniec_tytulu].replace("*", " ").split())
            frag(j, "%s %s" % (j.typ, j.oznaczenie), "tytul", j.koniec_etykiety, koniec_tytulu,
                 uchylona, tytul_tu, adres_rodzica)
            nowa_sciezka, nowy_tytul, nowy_adres = sciezka, tytul_tu, adres_rodzica
        else:
            nowa_sciezka = sciezka + [_oznaczenie(j, licznik.get(id(j), 1))]
            adres = " ".join(nowa_sciezka)
            if not j.dzieci:
                frag(j, adres, "tekst", j.koniec_etykiety, j.koniec, uchylona, tytul, adres_rodzica)
            else:
                frag(j, adres, "wprowadzenie", j.koniec_etykiety, j.dzieci[0].start,
                     uchylona, tytul, adres_rodzica)
                for x, y in zip(j.dzieci, j.dzieci[1:]):
                    frag(j, adres, "miedzy", x.koniec, y.start, uchylona, tytul, adres_rodzica)
                frag(j, adres, "czesc_wspolna", j.dzieci[-1].koniec, j.koniec,
                     uchylona, tytul, adres_rodzica)
            nowy_tytul, nowy_adres = tytul, adres
        tirety = {}
        for d in j.dzieci:
            if d.typ in ("tiret", "podtiret"):
                tirety[d.typ] = tirety.get(d.typ, 0) + 1
                licznik[id(d)] = tirety[d.typ]
            idz(d, nowa_sciezka, nowy_tytul, nowy_adres, uchylona)

    licznik = {}
    for d in wynik.korzen.dzieci:
        idz(d, [], "", "", False)
    return out


def luki(eli, tekst):
    """G1: sprawdza, że etykiety, fragmenty i dzieci pokrywają każdą jednostkę.

    Zwraca listę (adres, od, do) odcinków tekstu jednostek, których nic nie pokrywa,
    oraz listę nakładających się fragmentów.
    """
    wynik = parsuj(tekst)
    t = wynik.tekst
    braki, nakladki = [], []

    def idz(j):
        if j.typ in POMIJANE or j.koniec is None:
            return
        odcinki = [(j.start, j.koniec_etykiety)]
        if j.dzieci:
            odcinki.append((j.koniec_etykiety, j.dzieci[0].start))
            for x, y in zip(j.dzieci, j.dzieci[1:]):
                odcinki.append((x.koniec, y.start))
            odcinki.append((j.dzieci[-1].koniec, j.koniec))
            odcinki.extend((d.start, d.koniec) for d in j.dzieci)
        else:
            odcinki.append((j.koniec_etykiety, j.koniec))
        odcinki.sort()
        poz = j.start
        for a, b in odcinki:
            if a > poz and t[poz:a].strip():
                braki.append((j.typ, j.oznaczenie, poz, a))
            if a < poz:
                nakladki.append((j.typ, j.oznaczenie, a, poz))
            poz = max(poz, b)
        if poz < j.koniec and t[poz:j.koniec].strip():
            braki.append((j.typ, j.oznaczenie, poz, j.koniec))
        for d in j.dzieci:
            idz(d)

    for d in wynik.korzen.dzieci:
        idz(d)
    return braki, nakladki


if __name__ == "__main__":
    for w in akty(set(sys.argv[1:]) or None):
        for f in fragmenty(w["eli"], wczytaj(w)):
            flaga = " [uchylona]" if f["uchylona"] else ""
            print("%-28s %-14s%s | %s" % (f["adres"], f["rola"], flaga,
                                         " ".join(f["tekst"].split())[:100]))
