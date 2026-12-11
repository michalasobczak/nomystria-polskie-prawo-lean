"""S009: pokrycie korpusu przez katalog, reszta i próba nasycenia.

Dopasowanie wpisów do fragmentów używa tych samych kluczy co wydobycie kandydatów
(`kandydaci.klucze_fragmentu`, `ngramy_w1`, `zakonczenia_wyliczen`), więc wpis katalogu
pasuje dokładnie tam, gdzie był liczony.

Pokrycie typem fragmentu liczymy na trzy sposoby:
- `wlasne`   — przyjęty wpis z rolą `typ:*` w tekście własnym fragmentu;
- `sciezka`  — jak wyżej albo we wprowadzeniu któregoś przodka (ścieżka odczytu S010:
               punkt czytamy razem z wprowadzeniem rodzica);
- `z_tytulem`— jak wyżej albo w tytule jednostki systematyzującej, pod którą leży fragment.

Reszta (do próby nasycenia) to fragmenty bez typu w wariancie `sciezka`: tytuł rozdziału
nie mówi, czym jest konkretny przepis, tylko czym są zwykle przepisy w rozdziale.

    python3 katalog/pokrycie.py                 # katalog/wyniki/pokrycie.json
    python3 katalog/pokrycie.py probka          # próba 200 z reszty; ziarno z katalog/wyniki/ziarno.txt
"""

import collections
import csv
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import kandydaci as K  # noqa: E402

KATALOG = os.path.dirname(os.path.abspath(__file__))
PLIK_KATALOGU = os.path.join(KATALOG, "katalog.csv")
WYNIKI = os.path.join(KATALOG, "wyniki")
POZIOMY_NAGLOWKOW = ("czesc", "ksiega", "tytul", "dzial", "rozdzial", "oddzial")
POZIOM = {"art": "art/ust/§", "ust": "art/ust/§", "par": "art/ust/§",
          "pkt": "pkt/lit/tiret", "lit": "pkt/lit/tiret", "tiret": "pkt/lit/tiret", "podtiret": "pkt/lit/tiret"}
ROZMIAR_PROBKI = 200


def wczytaj_katalog(sciezka=PLIK_KATALOGU):
    """{warstwa: {wzorzec: [role]}} dla wpisów przyjętych."""
    kat = collections.defaultdict(dict)
    with open(sciezka, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["status"] != "przyjęty":
                continue
            kat[r["warstwa"]][r["wzorzec"]] = [x for x in r["rola"].split(";") if x]
    return kat


def dopasuj(frs, slownik, kat):
    """Dla każdego fragmentu: zbiór ról i lista (warstwa, wzorzec) trafień."""
    pary, lp = K.pary_czasownikow(slownik)
    w1 = kat.get("W1", {})
    for f in frs:
        trafienia = []
        klucze, _ = K.klucze_fragmentu(f, pary, lp)
        klucze["W1"] = K.ngramy_w1(f)
        for warstwa in sorted(klucze):
            wpisy = w1 if warstwa == "W1" else kat.get(warstwa, {})
            for k in sorted(set(klucze[warstwa])):
                if k in wpisy:
                    trafienia.append((warstwa, k))
        f["trafienia"] = trafienia
        f["role"] = {r for w, k in trafienia for r in kat[w][k]}
    for f, klucz in K.zakonczenia_wyliczen(frs):
        if klucz in kat.get("W10", {}):
            f["trafienia"].append(("W10", klucz))
            f["role"] |= set(kat["W10"][klucz])


def typy(role):
    return {r for r in role if r.startswith("typ:")}


def dziedzicz(frs):
    """Typy ze ścieżki odczytu (wprowadzenia przodków) i z tytułów nadrzędnych."""
    po_akcie = collections.defaultdict(list)
    for f in frs:
        po_akcie[f["eli"]].append(f)
    for eli, lista in po_akcie.items():
        wprowadzenia = {f["adres"]: typy(f["role"]) for f in lista if f["rola"] == "wprowadzenie"}
        stos = []  # (poziom, typy tytułu)
        for f in sorted(lista, key=lambda f: f["start"]):
            if f["rola"] == "tytul":
                poz = POZIOMY_NAGLOWKOW.index(f["typ_wezla"]) if f["typ_wezla"] in POZIOMY_NAGLOWKOW else 0
                while stos and stos[-1][0] >= poz:
                    stos.pop()
                stos.append((poz, typy(f["role"])))
                continue
            sciezka = set()
            if f["rola"] in ("czesc_wspolna", "miedzy"):
                sciezka |= wprowadzenia.get(f["adres"], set())
            adres = f["adres_rodzica"]
            while adres:
                sciezka |= wprowadzenia.get(adres, set())
                adres = adres.rsplit(" ", 2)[0] if adres.count(" ") >= 2 else ""
            f["typy_wlasne"] = typy(f["role"])
            f["typy_sciezka"] = f["typy_wlasne"] | sciezka
            f["typy_tytul"] = set().union(*(t for _, t in stos)) if stos else set()


def policz(frs):
    wynik = {"fragmenty": 0, "poziomy": {}, "role_fragmentow": {}, "typy_wariant": {}}
    poziomy = collections.defaultdict(collections.Counter)
    role = collections.Counter()
    for f in frs:
        if f["rola"] == "tytul":
            continue
        wynik["fragmenty"] += 1
        p = POZIOM.get(f["typ_wezla"], "inne")
        c = poziomy[p]
        c["fragmenty"] += 1
        c["wlasne"] += bool(f["typy_wlasne"])
        c["sciezka"] += bool(f["typy_sciezka"])
        c["z_tytulem"] += bool(f["typy_sciezka"] | f["typy_tytul"])
        c["jakakolwiek_rola"] += bool(f["role"])
        for r in f["role"]:
            role[r] += 1
    razem = collections.Counter()
    for c in poziomy.values():
        razem.update(c)
    poziomy["razem"] = razem
    for p, c in sorted(poziomy.items()):
        n = c["fragmenty"]
        wynik["poziomy"][p] = {k: c[k] for k in ("fragmenty", "wlasne", "sciezka", "z_tytulem", "jakakolwiek_rola")}
        wynik["poziomy"][p].update({"odsetek_" + k: round(c[k] / n, 4) if n else 0.0
                                    for k in ("wlasne", "sciezka", "z_tytulem", "jakakolwiek_rola")})
    wynik["role_fragmentow"] = dict(sorted(role.items(), key=lambda kv: (-kv[1], kv[0])))
    tyt = [f for f in frs if f["rola"] == "tytul"]
    wynik["tytuly"] = {"fragmenty": len(tyt), "z_typem": sum(bool(typy(f["role"])) for f in tyt)}
    return wynik


def reszta(frs):
    return [f for f in frs if f["rola"] != "tytul" and not f["typy_sciezka"]]


def przebieg():
    frs, slownik = K.wczytaj_fragmenty()
    kat = wczytaj_katalog()
    dopasuj(frs, slownik, kat)
    dziedzicz(frs)
    return frs, slownik, kat


def zapisz_json(sciezka, dane):
    with open(sciezka, "w", encoding="utf-8") as f:
        json.dump(dane, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")


def probka(frs):
    plik = os.path.join(WYNIKI, "ziarno.txt")
    ziarno = int(open(plik, encoding="utf-8").read().split()[0])
    res = reszta(frs)
    los = random.Random(ziarno).sample(range(len(res)), min(ROZMIAR_PROBKI, len(res)))
    sciezka = os.path.join(WYNIKI, "probka_%d.csv" % ziarno)
    with open(sciezka, "w", encoding="utf-8", newline="") as f:
        pis = csv.writer(f, lineterminator="\n")
        pis.writerow(["nr", "adres", "typ_wezla", "rola", "role_skladnikow", "tekst"])
        for i, j in enumerate(sorted(los), 1):
            r = res[j]
            pis.writerow([i, "%s %s" % (r["eli"], r["adres"]), r["typ_wezla"], r["rola"],
                          ";".join(sorted(r["role"])), r["czysty"][:600]])
    print("próba: %s (%d z %d fragmentów reszty, ziarno %d)" % (sciezka, len(los), len(res), ziarno))


if __name__ == "__main__":
    os.makedirs(WYNIKI, exist_ok=True)
    frs, slownik, kat = przebieg()
    if len(sys.argv) > 1 and sys.argv[1] == "probka":
        probka(frs)
    else:
        wynik = policz(frs)
        wynik["reszta"] = len(reszta(frs))
        zapisz_json(os.path.join(WYNIKI, "pokrycie.json"), wynik)
        for p, c in sorted(wynik["poziomy"].items()):
            print("%-14s %7d  własne %5.1f%%  ścieżka %5.1f%%  z tytułem %5.1f%%  jakakolwiek rola %5.1f%%" % (
                p, c["fragmenty"], 100 * c["odsetek_wlasne"], 100 * c["odsetek_sciezka"],
                100 * c["odsetek_z_tytulem"], 100 * c["odsetek_jakakolwiek_rola"]))
        print("reszta:", wynik["reszta"])
