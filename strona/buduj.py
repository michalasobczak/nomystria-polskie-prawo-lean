#!/usr/bin/env python3
"""S014: generator lokalnej strony katalogu pojęć.

Czyta przyjęte wpisy `katalog-pojec/katalog.csv`, dopasowuje je do fragmentów korpusu tą samą
metodą co `katalog-pojec/pokrycie.py`, liczy rozkłady i ciekawostki, a wynik wpisuje jako JSON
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
    "W1": "stałe zwroty", "W2": "czasowniki modalne", "W3": "czasowniki (lp | lm)",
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
    "W3": "Czasowniki w 3. osobie, liczba pojedyncza i mnoga zapisane jako para „lp|lm”. "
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
TRENDY = [  # (etykieta, wzorzec) – liczone na pełnym tekście ustaw, na 10 tys. słów
    ("„może / mogą”", r"\bmoż[ea]\b|\bmogą\b"),
    ("„nie może / nie mogą”", r"\bnie moż[ea]\b|\bnie mogą\b"),
    ("„powinien”", r"\bpowin(?:ien|na|no|ni)\b"),
    ("„obowiązany”", r"\bobowiązan[yaei]\b"),
    ("„o którym mowa”", r"o któr\w+ mowa"),
    ("„stosuje się odpowiednio”", r"stosuje się odpowiednio"),
    ("„minister właściwy do spraw”", r"minist\w+ właściw\w+ do spraw"),
    ("„elektroniczny”", r"\belektroniczn\w+"),
    ("„Unii Europejskiej”", r"Unii Europejskiej"),
    ("„niezwłocznie”", r"\bniezwłocznie\b"),
]
SANKCJE = [("kara pieniężna", r"\bkar\w* pieniężn\w*"), ("grzywna", r"\bgrzywn\w*"),
           ("pozbawienie wolności", r"pozbawienia wolności"), ("ograniczenie wolności", r"ograniczenia wolności")]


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


def tekst_ustawy(a):
    with open(os.path.join(REPO, a["plik"]), encoding="utf-8") as f:
        t = f.read()
    if t.startswith("---\n"):
        t = t[t.index("\n---\n", 4) + 5:]
    return t


def ciekawostki(akty):
    """Statystyki pełnego tekstu ustaw (bez Konstytucji), liczone wzorcami."""
    ustawy = [a for a in akty.values() if a["plik"].startswith("dane/ustawy")]
    slowa = [0] * 5
    trendy = {n: [0] * 5 for n, _ in TRENDY}
    dni, miesiace = collections.Counter(), collections.Counter()
    sankcje = collections.Counter()
    wiezienie = collections.Counter()
    oznaczenia = []
    for a in sorted(ustawy, key=lambda a: a["eli"]):
        t = tekst_ustawy(a)
        d = dekada(int(a["data_aktu"][:4]))
        slowa[d] += len(t.split())
        for n, p in TRENDY:
            trendy[n][d] += len(re.findall(p, t))
        for m in re.finditer(r"\bw terminie (\d+) (dni|miesięcy|miesiąca|miesiące)\b", t):
            (dni if m.group(2) == "dni" else miesiace)[int(m.group(1))] += 1
        for n, p in SANKCJE:
            sankcje[n] += len(re.findall(p, t))
        for m in re.finditer(r"pozbawienia wolności(?: od [^,;]{1,30}?)? do (?:lat (\d+)|(\d+) lat|roku\b)", t):
            lata = m.group(1) or m.group(2)
            wiezienie["do roku" if not lata else "do %s lat" % lata] += 1
        for x in re.findall(r"(?m)^(?:\*\*)?Art\. (\d+[a-z]*)\.", t):
            oznaczenia.append((len(re.sub(r"\d", "", x)), x, a["eli"]))
    zmiany = sorted(ustawy, key=lambda a: (-int(a["liczba_ustaw_zmieniajacych"] or 0), a["eli"]))
    najstarsza = min(ustawy, key=lambda a: (a["data_aktu"], a["eli"]))
    oznaczenie = max(oznaczenia)
    return {
        "dekady": DEKADY,
        "slowa": slowa,
        "trendy": [{"nazwa": n, "na10k": [round(10000 * trendy[n][i] / slowa[i], 1) for i in range(5)],
                    "razem": sum(trendy[n])} for n, _ in TRENDY],
        "dni": [[k, v] for k, v in dni.most_common(10)],
        "dni_razem": sum(dni.values()),
        "miesiace": [[k, v] for k, v in miesiace.most_common(6)],
        "sankcje": [[n, sankcje[n]] for n, _ in SANKCJE],
        "wiezienie": [[k, v] for k, v in sorted(wiezienie.items(), key=lambda x: (-x[1], x[0]))[:8]],
        "najczesciej_zmieniane": [[a["eli"], krotki_tytul(a["tytul"]), int(a["liczba_ustaw_zmieniajacych"] or 0)]
                                  for a in zmiany[:5]],
        "bez_zmian": sum(1 for a in ustawy if not int(a["liczba_ustaw_zmieniajacych"] or 0)),
        "najstarsza": [najstarsza["eli"], krotki_tytul(najstarsza["tytul"]), najstarsza["data_aktu"]],
        "najdluzsze_oznaczenie": [oznaczenie[1], oznaczenie[2], krotki_tytul(akty[oznaczenie[2]]["tytul"])],
        "liczba_ustaw": len(ustawy),
    }


def zbierz():
    akty = wczytaj_akty()
    wpisy = wczytaj_wpisy()
    frs, _, kat = P.przebieg()
    frag_dek = [0] * 5
    licz = collections.defaultdict(lambda: [0, [0] * 5, collections.Counter()])
    for f in frs:
        d = dekada(int(akty[f["eli"]]["data_aktu"][:4]))
        frag_dek[d] += 1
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
                     "role_fragmentow": dict(sorted(pokrycie["role_fragmentow"].items()))},
        "ciekawostki": ciekawostki(akty),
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
