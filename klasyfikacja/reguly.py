"""S010: reguły leksykalne – typ i składniki ścieżki odczytu z sygnałów katalogu S009.

Sygnał to przyjęty wpis `katalog/katalog.csv`. Dopasowanie powtarza wydobycie kandydatów
(`katalog/kandydaci.py`) z zapamiętaniem pozycji tokenów, więc wpis pasuje dokładnie tam,
gdzie był liczony, a składnik ma początek i koniec w tekście (test: te same zbiory kluczy).

Typ ścieżki:
1. typy z sygnałów we własnym tekście fragmentu;
2. typy z wprowadzeń przodków (element wyliczenia czytany z wprowadzeniem);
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
KATALOG = os.path.join(os.path.dirname(TU), "katalog")
sys.path.insert(0, KATALOG)
sys.path.insert(0, TU)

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


def pozycje_tokenow(czysty):
    """Zakresy znakowe tokenów, w tej samej kolejności co `normalizacja.tokeny`."""
    return [m.span() for m in N.TOKEN.finditer(czysty)]


def odcinki_z_indeksami(toks):
    """Jak `normalizacja.zdania_skladowe`, ale z indeksami tokenów."""
    odc = []
    for i, t in enumerate(toks):
        if t in N.PRZESTANKOWE:
            if odc:
                yield odc
            odc = []
        else:
            odc.append(i)
    if odc:
        yield odc


def klucze_z_pozycjami(f, pary, lp):
    """Lista (warstwa, klucz, i, j): klucz z tokenów toks[i:j] (dla W11 – od i do j z pominięciem znaków)."""
    toks = f["toks"]
    out = []
    if f["rola"] == "tytul":
        slowa = [i for i, t in enumerate(toks) if t not in N.PRZESTANKOWE]
        if slowa:
            out.append(("W12", " ".join(toks[i] for i in slowa), slowa[0], slowa[-1] + 1))
        return out
    pierwsze_terminowe = set()
    for i, t in enumerate(toks):
        nast = toks[i + 1] if i + 1 < len(toks) else ""
        poprz = toks[i - 1] if i > 0 else ""
        if K.MODALNE.match(t):
            out.append(("W2", t, i, i + 1))
        if t in pary:
            klucz = "%s|%s" % (lp.get(t, t), pary[t]) if t in lp else "%s|%s" % (t, pary[t])
            out.append(("W3", klucz, i, i + 1))
        if t in K.POSILKOWE_BYC or t in K.POSILKOWE_ZOSTAC:
            for d, kand in ((1, nast), (2, toks[i + 2] if i + 2 < len(toks) else "")):
                if kand and kand[0].isalpha() and K.IMIESLOW.search(kand) and len(kand) > 4:
                    out.append(("W4", "%s + %s" % ("być" if t in K.POSILKOWE_BYC else "zostać", kand), i, i + d + 1))
                    break
        if t == "się":
            if poprz and poprz[0].isalpha() and poprz not in K.STOP_SIE:
                out.append(("W5", "%s się" % poprz, i - 1, i + 1))
            elif nast and nast[0].isalpha():
                out.append(("W5", "się %s" % nast, i, i + 2))
        if t == "nie" and nast and nast[0].isalpha():
            out.append(("W6", "nie %s" % nast, i, i + 2))
        if t == "<n>" and nast in K.JEDNOSTKI_CZASU:
            przed = []
            j = i - 1
            while j >= 0 and len(przed) < 3 and toks[j] not in N.PRZESTANKOWE:
                przed.insert(0, toks[j])
                j -= 1
            po = []
            j = i + 2
            if j < len(toks) and toks[j] in ("roboczych", "kalendarzowych"):
                po.append(toks[j])
                j += 1
            if j + 1 < len(toks) and (toks[j], toks[j + 1]) in (("od", "dnia"), ("od", "daty"), ("przed", "dniem"), ("po", "dniu")):
                po.extend(toks[j:j + 2])
            out.append(("W8", " ".join(przed + ["<n>", nast] + po), i - len(przed), i + 2 + len(po)))
        if t in K.ADRESOWE and poprz and poprz not in K.ADRESOWE and poprz not in N.PRZESTANKOWE and poprz != "<n>":
            przed = []
            j = i - 1
            while j >= 0 and len(przed) < 4 and toks[j] not in N.PRZESTANKOWE and toks[j] != "<n>" and toks[j] not in K.ADRESOWE:
                przed.insert(0, toks[j])
                j -= 1
            for d in range(1, len(przed) + 1):
                out.append(("W9", " ".join(przed[-d:]), i - d, i))
    for wz in K.TERMINOWE:
        n = len(wz)
        for i in range(len(toks) - n + 1):
            if tuple(toks[i:i + n]) == wz and wz not in pierwsze_terminowe:
                out.append(("W8", " ".join(wz), i, i + n))
                pierwsze_terminowe.add(wz)
                break
    for odc in odcinki_z_indeksami(toks):
        for d in range(1, min(4, len(odc)) + 1):
            klucz = " ".join(toks[i] for i in odc[:d])
            if K.bez_adresow(klucz):
                out.append(("W7", klucz, odc[0], odc[d - 1] + 1))
        for n in range(3, 7):
            for a in range(len(odc) - n + 1):
                klucz = " ".join(toks[i] for i in odc[a:a + n])
                if K.bez_adresow(klucz):
                    out.append(("W1", klucz, odc[a], odc[a + n - 1] + 1))
    if f["rola"] == "wprowadzenie" and f["czysty"].rstrip().endswith(":"):
        slowa = [i for i, t in enumerate(toks) if t not in N.PRZESTANKOWE]
        for d in range(1, min(5, len(slowa)) + 1):
            out.append(("W11", " ".join(toks[i] for i in slowa[-d:]), slowa[-d], slowa[-1] + 1))
    return out


def trafienia(f, pary, lp, syg):
    """Przyjęte wpisy pasujące do fragmentu: dicty z id, warstwą, wzorcem, rolami i zakresem znaków."""
    poz = pozycje_tokenow(f["czysty"])
    out = []
    widziane = set()
    for warstwa, klucz, i, j in klucze_z_pozycjami(f, pary, lp):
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


def klasyfikuj_akt(sciezki, pary, lp, syg, zakonczenia=None):
    """Typ i składniki dla każdej ścieżki aktu (lista z `sciezki.sciezki_aktu`, fragmenty z `czysty` i `toks`)."""
    traf = {}
    for s in sciezki:
        traf[id(s)] = trafienia(s, pary, lp, syg)
        for t in s["tytuly"]:
            if id(t) not in traf:
                traf[id(t)] = trafienia(t, pary, lp, syg)
        for _, w in s["wprowadzenia"]:
            if id(w) not in traf:
                traf[id(w)] = trafienia(w, pary, lp, syg)
    for f, klucz in (zakonczenia or []):
        wpis = syg.get("W10", {}).get(klucz)
        if wpis and id(f) in traf and f["toks"]:
            a, b = pozycje_tokenow(f["czysty"])[-1]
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
