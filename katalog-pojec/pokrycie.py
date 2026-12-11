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

    python3 katalog-pojec/pokrycie.py                 # katalog-pojec/wyniki/pokrycie.json
    python3 katalog-pojec/pokrycie.py probka          # próba 200 z reszty; ziarno z katalog-pojec/wyniki/ziarno.txt
    python3 katalog-pojec/pokrycie.py reszta          # klucze spoza katalogu obecne w ≥100 fragmentach reszty
    python3 katalog-pojec/pokrycie.py uzupelnij PLIK  # (warstwa,wzorzec) z PLIK → kandydaci/uzupelnienia.csv
"""

import collections
import csv
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import dopasowanie as D  # noqa: E402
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


def klucze_dopasowania(f, pary):
    """{warstwa: zbiór kluczy} według `dopasowanie.klucze_dopasowania`."""
    out = collections.defaultdict(set)
    for w, k, _, _ in D.klucze_dopasowania(f, pary):
        out[w].add(k)
    return out


def dopasuj(frs, slownik, kat):
    """Dla każdego fragmentu: zbiór ról i lista (warstwa, wzorzec) trafień."""
    pary = D.Pary(slownik, kat.get("W3", {}).keys())
    for f in frs:
        trafienia = []
        klucze = klucze_dopasowania(f, pary)
        for warstwa in sorted(klucze):
            wpisy = kat.get(warstwa, {})
            for k in sorted(klucze[warstwa]):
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
    """Typy ze ścieżki odczytu (wprowadzenia i części wspólne przodków) i z tytułów nadrzędnych."""
    po_akcie = collections.defaultdict(list)
    for f in frs:
        po_akcie[f["eli"]].append(f)
    for eli, lista in po_akcie.items():
        wprowadzenia = {f["adres"]: typy(f["role"]) for f in lista if f["rola"] == "wprowadzenie"}
        wspolne = collections.defaultdict(set)
        for f in lista:
            if f["rola"] == "czesc_wspolna":
                wspolne[f["adres"]] |= typy(f["role"])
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
            if f["rola"] in ("wprowadzenie", "miedzy"):
                sciezka |= wspolne.get(f["adres"], set())
            adres = f["adres_rodzica"]
            while adres:
                sciezka |= wprowadzenia.get(adres, set()) | wspolne.get(adres, set())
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


PROG_NASYCENIA = 100


def klucze_reszty(frs, slownik):
    """Klucze wszystkich warstw, których nie ma w katalogu (ani przyjętych, ani odrzuconych),
    obecne w co najmniej PROG_NASYCENIA fragmentach reszty → wyniki/reszta_klucze.csv."""
    znane = set()
    with open(PLIK_KATALOGU, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            znane.add((r["warstwa"], r["wzorzec"]))
    pary = D.Pary(slownik, D.pary_rozszerzone(slownik))
    licz, akty, przyklad = collections.Counter(), collections.defaultdict(set), {}
    for f in reszta(frs):
        klucze = klucze_dopasowania(f, pary)
        for w, lista in klucze.items():
            for k in set(lista):
                if (w, k) in znane:
                    continue
                licz[(w, k)] += 1
                akty[(w, k)].add(f["eli"])
                przyklad.setdefault((w, k), f)
    wiersze = [(w, k, n, len(akty[(w, k)])) for (w, k), n in licz.items() if n >= PROG_NASYCENIA]
    wiersze.sort(key=lambda x: (-x[2], x[0], x[1]))
    sciezka = os.path.join(WYNIKI, "reszta_klucze.csv")
    with open(sciezka, "w", encoding="utf-8", newline="") as f:
        pis = csv.writer(f, lineterminator="\n")
        pis.writerow(["warstwa", "wzorzec", "fragmenty_reszty", "ustawy", "przyklad_adres", "przyklad"])
        for w, k, n, u in wiersze:
            fr = przyklad[(w, k)]
            pis.writerow([w, k, n, u, "%s %s" % (fr["eli"], fr["adres"]), K.okno(fr["czysty"], k)])
    print("klucze spoza katalogu w ≥%d fragmentach reszty: %d → %s" % (PROG_NASYCENIA, len(wiersze), sciezka))


def uzupelnij(frs, slownik, plik):
    """Dopisuje do `kandydaci/uzupelnienia.csv` klucze z pliku (kolumny warstwa, wzorzec) ze
    statystyką z całego korpusu i przykładem, tak jak `kandydaci.py`. Klucz musi być kluczem,
    który warstwa wydobywa, inaczej nie trafi w żaden fragment i zostanie zgłoszony."""
    with open(plik, encoding="utf-8") as f:
        nowe = [(r["warstwa"], r["wzorzec"]) for r in csv.DictReader(f)]
    sciezka = os.path.join(K.WYJSCIE, "uzupelnienia.csv")
    istniejace = []
    if os.path.exists(sciezka):
        with open(sciezka, encoding="utf-8") as f:
            istniejace = list(csv.DictReader(f))
    znane = {(r["warstwa"], r["wzorzec"]) for r in istniejace}
    with open(PLIK_KATALOGU, encoding="utf-8") as f:
        znane |= {(r["warstwa"], r["wzorzec"]) for r in csv.DictReader(f)}
    szukane = {k for k in nowe if k not in znane}
    pary = D.Pary(slownik, [k for w, k in szukane if w == "W3"])
    lic = {w: K.Licznik() for w in {w for w, _ in szukane}}
    for f in frs:
        kotwice = {}
        klucze = collections.defaultdict(list)
        for w, k, i, _ in D.klucze_dopasowania(f, pary):
            klucze[w].append(k)
            kotwice.setdefault(k, f["toks"][i])
        for w in lic:
            traf = [k for k in klucze.get(w, []) if (w, k) in szukane]
            if traf:
                lic[w].dodaj(traf, f, kotwice)
    for f, klucz in K.zakonczenia_wyliczen(frs):
        if "W10" in lic and ("W10", klucz) in szukane:
            lic["W10"].dodaj([klucz], f)
    wiersze = list(istniejace)
    for w, k in nowe:
        if (w, k) not in szukane:
            continue
        if not lic[w].wystapienia.get(k):
            print("pominięty (nie jest kluczem warstwy albo nie występuje):", w, k)
            continue
        fr, kot = lic[w].przyklad[k]
        wiersze.append({"warstwa": w, "wzorzec": k, "wystapienia": lic[w].wystapienia[k], "ustawy": lic[w].ustawy[k],
                        "przyklad_adres": "%s %s" % (fr["eli"], fr["adres"]), "przyklad": K.okno(fr["czysty"], kot or k)})
    with open(sciezka, "w", encoding="utf-8", newline="") as f:
        pis = csv.DictWriter(f, fieldnames=K.KOLUMNY, lineterminator="\n")
        pis.writeheader()
        pis.writerows(wiersze)
    print("uzupełnienia: %d wierszy → %s" % (len(wiersze), sciezka))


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
    elif len(sys.argv) > 2 and sys.argv[1] == "uzupelnij":
        uzupelnij(frs, slownik, sys.argv[2])
    elif len(sys.argv) > 1 and sys.argv[1] == "reszta":
        klucze_reszty(frs, slownik)
    else:
        wynik = policz(frs)
        wynik["reszta"] = len(reszta(frs))
        zapisz_json(os.path.join(WYNIKI, "pokrycie.json"), wynik)
        for p, c in sorted(wynik["poziomy"].items()):
            print("%-14s %7d  własne %5.1f%%  ścieżka %5.1f%%  z tytułem %5.1f%%  jakakolwiek rola %5.1f%%" % (
                p, c["fragmenty"], 100 * c["odsetek_wlasne"], 100 * c["odsetek_sciezka"],
                100 * c["odsetek_z_tytulem"], 100 * c["odsetek_jakakolwiek_rola"]))
        print("reszta:", wynik["reszta"])
