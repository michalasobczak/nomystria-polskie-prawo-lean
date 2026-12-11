"""S010: reguły leksykalne – typ i składniki ścieżki odczytu z sygnałów katalogu S009.

Sygnał to przyjęty wpis `katalog-pojec/katalog.csv`. Dopasowanie (`katalog-pojec/dopasowanie.py`) powtarza
wydobycie kandydatów z zapamiętaniem pozycji tokenów i dodaje rozszerzenia z pętli nasycenia
(szyk odwrócony W4, poprawione pary W3), więc składnik ma początek i koniec w tekście.

Typ ścieżki:
1. typy z sygnałów we własnym tekście fragmentu;
2. typy z wprowadzeń przodków (element wyliczenia czytany z wprowadzeniem), a gdy tekst
   i wprowadzenia nie mają sygnału – z części wspólnej wyliczenia;
3. typy ramowe z tytułów nadrzędnych (`przejściowy`, `zmieniający`, `sankcja`), gdy tekst
   nie ma własnego typu ramowego; pozostałe typy z tytułów tylko wtedy, gdy 1–2 nic nie dały;
4. typ główny: najwyższa suma wag sygnałów (waga warstwy dzielona przez liczbę typów wpisu,
   nakładające się trafienia tej samej warstwy i typu liczone raz); remis rozstrzyga kolejność
   pierwszeństwa z `slownik.md`; typ ramowy z tytułu albo z wprowadzenia „zmieniającego”
   wygrywa zawsze; pozostałe typy to `typy_dodatkowe`;
5. brak sygnału → `nieustalony` (bez typu domyślnego).
"""

import csv
import os
import sys

TU = os.path.dirname(os.path.abspath(__file__))
KATALOG = os.path.join(os.path.dirname(TU), "katalog-pojec")
sys.path.insert(0, KATALOG)
sys.path.insert(0, TU)

import dopasowanie as D  # noqa: E402
import kandydaci as K  # noqa: E402
import normalizacja as N  # noqa: E402

PIERWSZENSTWO = ["uchylony", "zmieniający", "wejście_w_życie", "przejściowy", "definicja", "delegacja",
                 "sankcja", "zakaz", "obowiązek", "uprawnienie", "właściwość", "skutek", "odesłanie",
                 "ustrojowy", "wartość", "zakres", "cecha"]
RAMOWE_Z_TYTULU = {"przejściowy", "zmieniający", "sankcja"}
RAMOWE = {"uchylony", "zmieniający", "wejście_w_życie", "przejściowy"}
# Waga warstwy: modalne i przeczenia oraz wprowadzenia do wyliczeń to najsilniejsze sygnały typu,
# formuły wielowyrazowe są silniejsze od pojedynczych predykatów i konstrukcji.
WAGI = {"W1": 2.0, "W2": 3.0, "W3": 1.0, "W4": 1.0, "W5": 1.5, "W6": 3.0, "W7": 1.5, "W8": 1.0,
        "W9": 1.0, "W10": 0.0, "W11": 3.0, "W12": 2.0}
WAGA_WPROWADZENIA = 1.2
# `cecha` opisuje formę i tryb; wygrywa tylko wtedy, gdy przepis nie ma sygnału normy.
WAGI_TYPU = {"cecha": 0.4}


def wczytaj_sygnaly(sciezka=os.path.join(KATALOG, "katalog.csv")):
    """{warstwa: {wzorzec: (id, [role])}} dla wpisów przyjętych."""
    syg = {}
    with open(sciezka, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["status"] == "przyjęty":
                syg.setdefault(r["warstwa"], {})[r["wzorzec"]] = (r["id"], [x for x in r["rola"].split(";") if x])
    return syg


def trafienia(f, pary, syg):
    """Przyjęte wpisy pasujące do fragmentu: dicty z id, warstwą, wzorcem, rolami i zakresem znaków."""
    poz = D.pozycje_tokenow(f["czysty"])
    out = []
    widziane = set()
    for warstwa, klucz, i, j in D.klucze_dopasowania(f, pary):
        wpis = syg.get(warstwa, {}).get(klucz)
        if not wpis or (warstwa, klucz, i) in widziane:
            continue
        widziane.add((warstwa, klucz, i))
        a, b = poz[i][0], poz[j - 1][1]
        out.append({"regula": wpis[0], "warstwa": warstwa, "wzorzec": klucz, "role": wpis[1],
                    "start": a, "koniec": b, "tekst": f["czysty"][a:b]})
    return out


def typy_z(trafy):
    return {r[4:] for t in trafy for r in t["role"] if r.startswith("typ:")}


def punkty(trafy, mnoznik=1.0):
    """Suma wag sygnałów dla każdego typu; nakładające się trafienia tej samej warstwy i typu liczone raz."""
    wynik = {}
    zajete = {}
    for t in sorted(trafy, key=lambda t: (-(t["koniec"] - t["start"]), t["start"])):
        typy = [r[4:] for r in t["role"] if r.startswith("typ:")]
        for ty in typy:
            klucz = (t["warstwa"], ty)
            if any(a < t["koniec"] and t["start"] < b for a, b in zajete.get(klucz, [])):
                continue
            zajete.setdefault(klucz, []).append((t["start"], t["koniec"]))
            wynik[ty] = wynik.get(ty, 0.0) + mnoznik * WAGI[t["warstwa"]] * WAGI_TYPU.get(ty, 1.0) / len(typy)
    return wynik


def glowny(pkt, wymuszony=None):
    """Typ główny i dodatkowe z punktów; `wymuszony` (typ ramowy) wygrywa zawsze."""
    if not pkt and not wymuszony:
        return "nieustalony", []
    kolej = sorted(pkt, key=lambda t: (-round(pkt[t], 6), PIERWSZENSTWO.index(t)))
    if wymuszony:
        return wymuszony, [t for t in kolej if t != wymuszony]
    return kolej[0], kolej[1:]


def scal_skladniki(trafy, adres=None):
    """Składniki: zakresy tej samej roli łączone, gdy się nakładają."""
    po_roli = {}
    for t in trafy:
        for r in t["role"]:
            if r.startswith("skladnik:"):
                po_roli.setdefault(r[9:], []).append(t)
    out = []
    for rola, lista in sorted(po_roli.items()):
        lista.sort(key=lambda t: (t["start"], t["koniec"]))
        biez = None
        for t in lista:
            if biez and t["start"] < biez["koniec"]:
                biez["koniec"] = max(biez["koniec"], t["koniec"])
                biez["reguly"].append(t["regula"])
            else:
                biez = {"rola": rola, "start": t["start"], "koniec": t["koniec"], "reguly": [t["regula"]]}
                out.append(biez)
    return out


def klasyfikuj_akt(sciezki, pary, syg, zakonczenia=None):
    """Typ i składniki dla każdej ścieżki aktu (lista z `sciezki.sciezki_aktu`, fragmenty z `czysty` i `toks`)."""
    traf = {}
    for s in sciezki:
        traf[id(s)] = trafienia(s, pary, syg)
        for t in s["tytuly"]:
            if id(t) not in traf:
                traf[id(t)] = trafienia(t, pary, syg)
        for _, w in s["wprowadzenia"] + s["wspolne"]:
            if id(w) not in traf:
                traf[id(w)] = trafienia(w, pary, syg)
    for f, klucz in (zakonczenia or []):
        wpis = syg.get("W10", {}).get(klucz)
        if wpis and id(f) in traf and f["toks"]:
            a, b = D.pozycje_tokenow(f["czysty"])[-1]
            traf[id(f)].append({"regula": wpis[0], "warstwa": "W10", "wzorzec": klucz, "role": wpis[1],
                                "start": a, "koniec": b, "tekst": f["czysty"][a:b]})
    wyniki = []
    for s in sciezki:
        wlasne = traf[id(s)]
        uzas = [dict(t, zrodlo=s["adres"]) for t in wlasne if typy_z([t])]
        if s["uchylona"]:
            typ, dodatkowe, skad = "uchylony", [], "tekst"
            uzas = []
        else:
            pkt = punkty(wlasne)
            skad = "tekst" if pkt else None
            wymuszony = None
            if s["rola"] != "wprowadzenie":
                for adres, w in reversed(s["wprowadzenia"]):  # od najbliższego przodka
                    pw = punkty(traf[id(w)], WAGA_WPROWADZENIA)
                    if pw:
                        for ty, v in pw.items():
                            pkt[ty] = pkt.get(ty, 0.0) + v
                        uzas += [dict(t, zrodlo=adres) for t in traf[id(w)] if typy_z([t])]
                        skad = skad or "wprowadzenie"
                        if "zmieniający" in pw:
                            wymuszony = "zmieniający"
                        break
                if not pkt:
                    for adres, w in reversed(s["wspolne"]):  # część wspólna, gdy tekst i wprowadzenia milczą
                        pw = punkty(traf[id(w)], WAGA_WPROWADZENIA)
                        if pw:
                            pkt.update(pw)
                            uzas += [dict(t, zrodlo=adres + " (część wspólna)") for t in traf[id(w)] if typy_z([t])]
                            skad = "część wspólna"
                            break
            tyt = set()
            for t in s["tytuly"]:
                tyt |= typy_z(traf[id(t)])
            tyt.discard("wejście_w_życie")
            ramowe_tyt = tyt & RAMOWE_Z_TYTULU
            if {"przejściowy", "zmieniający"} <= ramowe_tyt:
                ramowe_tyt.discard("zmieniający")
            dodaj = set()
            if ramowe_tyt and not (set(pkt) & RAMOWE):
                dodaj = ramowe_tyt
                wymuszony = wymuszony or sorted(ramowe_tyt, key=PIERWSZENSTWO.index)[0]
            elif not pkt:
                dodaj = tyt
            if dodaj:
                for ty in dodaj:
                    pkt[ty] = pkt.get(ty, 0.0) + WAGI["W12"]
                uzas += [dict(t, zrodlo="tytuł: " + N.oczysc(ti["tekst"])) for ti in s["tytuly"]
                         for t in traf[id(ti)] if typy_z([t]) & dodaj]
                skad = skad or "tytuł"
            if "zmieniający" in pkt and pkt["zmieniający"] >= max(pkt.values()) / 2:
                wymuszony = wymuszony or "zmieniający"
            typ, dodatkowe = glowny(pkt, wymuszony)
        skl = scal_skladniki(wlasne)
        for x in skl:
            x["tekst"] = s["czysty"][x["start"]:x["koniec"]]
        wyniki.append({
            "eli": s["eli"], "adres": s["adres"], "rola_fragmentu": s["rola"], "typ_wezla": s["typ_wezla"],
            "typ": typ, "typy_dodatkowe": dodatkowe, "skad_typ": skad if typ != "nieustalony" else None,
            "uzasadnienie": [{"regula": t["regula"], "rola": [r for r in t["role"] if r.startswith("typ:")],
                              "fragment": t["tekst"], "zrodlo": t["zrodlo"]} for t in uzas],
            "skladniki": skl,
        })
    return wyniki
