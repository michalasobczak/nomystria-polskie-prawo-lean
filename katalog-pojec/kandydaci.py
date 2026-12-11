"""S009: kandydaci do katalogu językowego w warstwach W1–W12.

Czyta wszystkie akty z `dane/indeks.csv`, buduje fragmenty tekstu własnego
(`drzewo.py`), normalizuje je (`normalizacja.py`) i dla każdej warstwy liczy
kandydatów: liczbę fragmentów (`wystapienia`), liczbę aktów (`ustawy`) i pierwszy
przykład w kolejności indeksu. Jednostki uchylone i pominięte są pomijane.

    python3 katalog-pojec/kandydaci.py            # zapisuje katalog-pojec/kandydaci/W*.csv i podsumowanie
"""

import collections
import csv
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import drzewo  # noqa: E402
import normalizacja as N  # noqa: E402

KATALOG = os.path.dirname(os.path.abspath(__file__))
WYJSCIE = os.path.join(KATALOG, "kandydaci")
LISTY = ("pkt", "lit", "tiret", "podtiret")
ADRESOWE = {"art.", "ust.", "§", "pkt", "lit."}
STOP_SIE = {
    "który", "która", "które", "którego", "której", "których", "którym", "którymi", "którą",
    "co", "gdy", "jeżeli", "to", "także", "również", "nie", "jak", "czy", "gdzie", "kiedy",
    "że", "aby", "by", "jeśli", "o", "w", "z", "na", "do", "od", "po", "przy", "i", "oraz",
    "lub", "albo", "a", "ich", "jej", "jego", "tym", "tego", "ten", "ta", "te", "tej",
}
JEDNOSTKI_CZASU = {
    "dzień", "dni", "dnia", "dniach", "dniu", "tydzień", "tygodni", "tygodnia", "tygodnie",
    "miesiąc", "miesięcy", "miesiąca", "miesiące", "miesiącach", "rok", "roku", "lat", "lata",
    "latach", "godzin", "godziny", "godzinę", "godzinach", "kwartał", "kwartału", "kwartałów",
}
POSILKOWE_BYC = {"jest", "są", "był", "była", "było", "byli", "były", "będzie", "będą", "bywa", "być"}
POSILKOWE_ZOSTAC = {"zostaje", "zostają", "zostanie", "zostaną", "został", "została", "zostało",
                    "zostali", "zostały", "zostać"}
IMIESLOW = re.compile(r"(?:ony|ona|one|eni|ani|any|ana|ane|ęty|ęta|ęte|ęci|ty|ta|te|ci|ny|na|ne|ni)$")
MODALNE = re.compile(
    r"^(może|mogą|można|mógł|mogła|mogło|mogli|mogły|powinien|powinna|powinno|powinni|powinny|"
    r"należy|trzeba|wolno|obowiązan\w*|zobowiązan\w*|uprawnion\w*|upoważnion\w*|zabrania|"
    r"zakazuje|zakazane|zakazany|zakazana|dopuszcza|dopuszczalne|dopuszczalny|dopuszczalna|"
    r"niedopuszczalne|niedopuszczalny|niedopuszczalna|wymaga|wymagane|obowiązkowo|obowiązkowe|"
    r"obowiązkowy|obowiązkowa|przysługuje|przysługują|ma|mają|musi|muszą)$"
)
SPOJNIKI_WYLICZEN = {"oraz", "i", "lub", "albo", "bądź", "a", "także", "ani", "względnie"}
TERMINOWE = [
    ("niezwłocznie",), ("nie", "później", "niż"), ("nie", "wcześniej", "niż"), ("po", "upływie"),
    ("przed", "upływem"), ("w", "ciągu"), ("bez", "zbędnej", "zwłoki"), ("najpóźniej",),
    ("do", "dnia"), ("od", "dnia"), ("z", "dniem"), ("w", "okresie"), ("corocznie",),
    ("w", "terminie"), ("w", "dniu"), ("do", "końca"), ("nie", "dłużej", "niż"),
    ("nie", "krócej", "niż"), ("co", "najmniej"), ("niezwłocznie", "po"), ("bezzwłocznie",),
]


class Licznik(object):
    """Liczy wzorce: fragmenty, akty i pierwszy przykład."""

    def __init__(self):
        self.wystapienia = collections.Counter()
        self.ustawy = collections.Counter()
        self.ostatni_akt = {}
        self.przyklad = {}

    def dodaj(self, klucze, fragment, slowo_kotwica=None):
        eli = fragment["eli"]
        for k in set(klucze):
            self.wystapienia[k] += 1
            if self.ostatni_akt.get(k) != eli:
                self.ostatni_akt[k] = eli
                self.ustawy[k] += 1
            if k not in self.przyklad:
                self.przyklad[k] = (fragment, slowo_kotwica.get(k) if slowo_kotwica else None)

    def wiersze(self, warstwa, min_ustawy=1, min_wystapienia=1, filtr=None):
        out = []
        for k, n in self.wystapienia.items():
            u = self.ustawy[k]
            if u < min_ustawy and n < min_wystapienia:
                continue
            if filtr and not filtr(k):
                continue
            f, kotwica = self.przyklad[k]
            out.append({
                "warstwa": warstwa, "wzorzec": k, "wystapienia": n, "ustawy": u,
                "przyklad_adres": "%s %s" % (f["eli"], f["adres"]),
                "przyklad": okno(f["czysty"], kotwica or k),
            })
        out.sort(key=lambda w: (-w["ustawy"], -w["wystapienia"], w["wzorzec"]))
        return out


def okno(tekst, wzorzec, przed=60, po=160):
    """Fragment oczyszczonego tekstu wokół pierwszego wyrazu wzorca (dosłowny podciąg)."""
    pierwszy = next((w for w in wzorzec.split() if w not in ("<n>",) and w[0].isalpha()), None)
    poz = 0
    if pierwszy:
        m = re.search(r"(?<!\w)" + re.escape(pierwszy) + r"(?!\w)", tekst, re.IGNORECASE)
        poz = m.start() if m else 0
    a = max(0, poz - przed)
    return tekst[a:poz + po]


def bez_adresow(wzorzec):
    """W1 i W7 nie zbierają adresów i liczb: te należą do W8 (terminy) i W9 (odesłania)."""
    return not any(t == "<n>" or t in ADRESOWE for t in wzorzec.split())


def ngramy(odcinek, n):
    return (" ".join(odcinek[i:i + n]) for i in range(len(odcinek) - n + 1))


def zamkniete(licznik, prog=0.95):
    """Wzorce, których nie wchłania dłuższy wzorzec o prawie tej samej liczbie wystąpień."""
    wchloniete = set()
    for k, n in licznik.wystapienia.items():
        czesci = k.split()
        if len(czesci) < 2:
            continue
        for krotszy in (" ".join(czesci[:-1]), " ".join(czesci[1:])):
            m = licznik.wystapienia.get(krotszy)
            if m and n >= prog * m:
                wchloniete.add(krotszy)
    return lambda k: k not in wchloniete


def wczytaj_fragmenty():
    """Fragmenty nieuchylone z tekstem oczyszczonym, połączonymi przeniesieniami i tokenami."""
    frs, slownik = [], collections.Counter()
    for w in drzewo.akty():
        for f in drzewo.fragmenty(w["eli"], drzewo.wczytaj(w)):
            if f["uchylona"]:
                continue
            f["czysty"] = N.oczysc(f["tekst"])
            slownik.update(N.wyrazy(f["czysty"]))
            frs.append(f)
    for f in frs:
        f["czysty"] = N.polacz_przeniesienia(f["czysty"], slownik)
        f["toks"] = [sys.intern(t) for t in N.tokeny(f["czysty"])]
        del f["tekst"]
    return frs, slownik


def czasowniki_3os(slownik, min_n=2):
    """Formy 3. osoby lp. mające w korpusie formę lm. (wydaje/wydają, przedstawia/przedstawiają)."""
    pary = {}
    for f, n in slownik.items():
        if n < min_n or len(f) < 4:
            continue
        kandydaci_lm = []
        if f.endswith("je"):
            if slownik.get(f[:-1] + "a"):
                continue  # informacje/informacja
            kandydaci_lm = [f[:-1] + "ą"]
        elif f.endswith("a"):
            kandydaci_lm = [f + "ją"]
        elif f.endswith(("i", "y")):
            if slownik.get(f[:-1] + "a") or slownik.get(f[:-1] + "ę"):
                continue  # odmiana rzeczownika lub przymiotnika: ustawy/ustawa, nowy/nowa
            if slownik.get(f[:-1]) or (f.endswith("ści") and slownik.get(f[:-3] + "ść")):
                continue  # pomocy/pomoc, części/część, wysokości/wysokość
            kandydaci_lm = [f[:-1] + "ą", f + "ą"]
        for lm in kandydaci_lm:
            if slownik.get(lm, 0) >= min_n:
                pary[f] = lm
                pary[lm] = lm
                break
    return pary


def pary_czasownikow(slownik):
    """Pary lp./lm. czasowników i odwrotne odwzorowanie lm. → lp."""
    pary = czasowniki_3os(slownik)
    lp = {}
    for f, lm in pary.items():
        if f != lm:
            lp[lm] = f
    return pary, lp


def klucze_fragmentu(f, pary, lp):
    """Klucze warstw W2–W9, W11 i W12 jednego fragmentu oraz kotwice przykładów (bez W1 i W10)."""
    toks = f["toks"]
    if f["rola"] == "tytul":
        tytul = " ".join(t for t in toks if t not in N.PRZESTANKOWE)
        return {"W12": [tytul] if tytul else []}, {}
    k2, k3, k4, k5, k6, k7, k8, k9 = ([] for _ in range(8))
    kotwice = {}
    for i, t in enumerate(toks):
        nast = toks[i + 1] if i + 1 < len(toks) else ""
        poprz = toks[i - 1] if i > 0 else ""
        if MODALNE.match(t):
            k2.append(t)
        if t in pary:
            klucz = "%s|%s" % (lp.get(t, t), pary[t]) if t in lp else "%s|%s" % (t, pary[t])
            k3.append(klucz)
            kotwice[klucz] = t
        if (t in POSILKOWE_BYC or t in POSILKOWE_ZOSTAC):
            for kand in (nast, toks[i + 2] if i + 2 < len(toks) else ""):
                if kand and kand[0].isalpha() and IMIESLOW.search(kand) and len(kand) > 4:
                    klucz = "%s + %s" % ("być" if t in POSILKOWE_BYC else "zostać", kand)
                    k4.append(klucz)
                    kotwice[klucz] = t
                    break
        if t == "się":
            if poprz and poprz[0].isalpha() and poprz not in STOP_SIE:
                k5.append("%s się" % poprz)
            elif nast and nast[0].isalpha():
                k5.append("się %s" % nast)
        if t == "nie" and nast and nast[0].isalpha():
            k6.append("nie %s" % nast)
            kotwice["nie %s" % nast] = "nie"
        if t == "<n>" and nast in JEDNOSTKI_CZASU:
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
            klucz = " ".join(przed + ["<n>", nast] + po)
            k8.append(klucz)
            kotwice[klucz] = (przed + [nast])[0]
        if t in ADRESOWE and poprz and poprz not in ADRESOWE and poprz not in N.PRZESTANKOWE and poprz != "<n>":
            przed = []
            j = i - 1
            while j >= 0 and len(przed) < 4 and toks[j] not in N.PRZESTANKOWE and toks[j] != "<n>" and toks[j] not in ADRESOWE:
                przed.insert(0, toks[j])
                j -= 1
            for d in range(1, len(przed) + 1):
                k9.append(" ".join(przed[-d:]))
    for wz in TERMINOWE:
        n = len(wz)
        for i in range(len(toks) - n + 1):
            if tuple(toks[i:i + n]) == wz:
                k8.append(" ".join(wz))
                break
    for odc in N.zdania_skladowe(toks):
        for d in range(1, min(4, len(odc)) + 1):
            if bez_adresow(" ".join(odc[:d])):
                k7.append(" ".join(odc[:d]))
    k11 = []
    if f["rola"] == "wprowadzenie" and f["czysty"].rstrip().endswith(":"):
        odc = [t for t in toks if t not in N.PRZESTANKOWE]
        k11 = [" ".join(odc[-d:]) for d in range(1, min(5, len(odc)) + 1)]
    return {"W2": k2, "W3": k3, "W4": k4, "W5": k5, "W6": k6, "W7": k7, "W8": k8, "W9": k9, "W11": k11}, kotwice


def ngramy_w1(f, nmin=3, nmax=6):
    """Wszystkie n-gramy W1 fragmentu (bez adresów i liczb) – do dopasowania katalogu."""
    if f["rola"] == "tytul":
        return []
    out = []
    for odc in N.zdania_skladowe(f["toks"]):
        for n in range(nmin, nmax + 1):
            out.extend(k for k in ngramy(odc, n) if bez_adresow(k))
    return out


def zakonczenia_wyliczen(frs):
    """W10: (fragment, klucz) dla zakończenia przedostatniego elementu każdego wyliczenia."""
    po_akcie = collections.defaultdict(list)
    for f in frs:
        po_akcie[f["eli"]].append(f)
    for eli, lista in po_akcie.items():
        dzieci = collections.defaultdict(list)
        for f in lista:
            if f["typ_wezla"] in LISTY and f["adres"] not in [a for a, _ in dzieci[f["adres_rodzica"]]]:
                dzieci[f["adres_rodzica"]].append((f["adres"], f))
        for rodzic, elementy in dzieci.items():
            if len(elementy) < 2:
                continue
            przedost = elementy[-2][0]
            ostatni_frag = max((f for f in lista if f["adres"] == przedost or f["adres"].startswith(przedost + " ")),
                               key=lambda f: f["koniec"])
            toks = ostatni_frag["toks"]
            if not toks:
                continue
            slowa = [t for t in toks if t not in N.PRZESTANKOWE]
            znak = toks[-1] if toks[-1] in N.PRZESTANKOWE else "brak"
            koniec = slowa[-1] if slowa and slowa[-1] in SPOJNIKI_WYLICZEN and toks[-1] == slowa[-1] else None
            if slowa and len(slowa) >= 2 and " ".join(slowa[-2:]) == "a także" and toks[-1] == "także":
                koniec = "a także"
            klucz = "spójnik: %s" % koniec if koniec else "znak: %s" % znak
            yield ostatni_frag, klucz


def zbieraj(frs, slownik):
    W = {k: Licznik() for k in ("W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W11", "W12")}
    W10 = Licznik()
    pary, lp = pary_czasownikow(slownik)

    # W1 poziom 3: najpierw same trigramy (próg liczony po aktach)
    for f in frs:
        if f["rola"] == "tytul":
            continue
        klucze = []
        for odc in N.zdania_skladowe(f["toks"]):
            klucze.extend(k for k in ngramy(odc, 3) if bez_adresow(k))
        W["W1"].dodaj(klucze, f)
    progi_w1 = 20
    czeste = {k for k, u in W["W1"].ustawy.items() if u >= progi_w1}
    for n in (4, 5, 6):
        nowe = Licznik()
        for f in frs:
            if f["rola"] == "tytul":
                continue
            klucze = []
            for odc in N.zdania_skladowe(f["toks"]):
                for i in range(len(odc) - n + 1):
                    if " ".join(odc[i:i + n - 1]) in czeste and " ".join(odc[i + 1:i + n]) in czeste \
                            and bez_adresow(" ".join(odc[i:i + n])):
                        klucze.append(" ".join(odc[i:i + n]))
            nowe.dodaj(klucze, f)
        nowe_czeste = {k for k, u in nowe.ustawy.items() if u >= progi_w1}
        for k in nowe_czeste:
            W["W1"].wystapienia[k] = nowe.wystapienia[k]
            W["W1"].ustawy[k] = nowe.ustawy[k]
            W["W1"].przyklad[k] = nowe.przyklad[k]
        czeste |= nowe_czeste
        if not nowe_czeste:
            break
    for k in list(W["W1"].wystapienia):
        if W["W1"].ustawy[k] < progi_w1:
            del W["W1"].wystapienia[k]
            del W["W1"].ustawy[k]
            W["W1"].przyklad.pop(k, None)
            W["W1"].ostatni_akt.pop(k, None)

    for f in frs:
        K, kotwice = klucze_fragmentu(f, pary, lp)
        for warstwa, klucze in K.items():
            if warstwa in ("W3", "W4", "W6", "W8"):
                W[warstwa].dodaj(klucze, f, kotwice)
            elif warstwa != "W12" or klucze:
                W[warstwa].dodaj(klucze, f)

    for ostatni_frag, klucz in zakonczenia_wyliczen(frs):
        W10.dodaj([klucz], ostatni_frag)
    W["W10"] = W10
    return W


PROGI = {  # (min_ustawy, min_wystapienia) dla zapisu kandydatów
    "W1": (50, 10 ** 9), "W2": (1, 1), "W3": (3, 5), "W4": (3, 5), "W5": (3, 5), "W6": (3, 5),
    "W7": (50, 10 ** 9), "W8": (3, 5), "W9": (10, 10 ** 9), "W10": (1, 1), "W11": (5, 10 ** 9),
    "W12": (3, 5),
}
ZAMKNIETE = {"W1", "W7", "W9", "W11"}
KOLUMNY = ["warstwa", "wzorzec", "wystapienia", "ustawy", "przyklad_adres", "przyklad"]


def zapisz(W):
    os.makedirs(WYJSCIE, exist_ok=True)
    podsumowanie = {}
    for warstwa in sorted(W, key=lambda k: int(k[1:])):
        lic = W[warstwa]
        filtr = zamkniete(lic) if warstwa in ZAMKNIETE else None
        mu, mw = PROGI[warstwa]
        wiersze = lic.wiersze(warstwa, mu, mw, filtr)
        with open(os.path.join(WYJSCIE, "%s.csv" % warstwa), "w", encoding="utf-8", newline="") as f:
            pis = csv.DictWriter(f, fieldnames=KOLUMNY, lineterminator="\n")
            pis.writeheader()
            pis.writerows(wiersze)
        podsumowanie[warstwa] = {"kandydaci": len(wiersze), "wszystkie_wzorce": len(lic.wystapienia),
                                 "prog_ustawy": mu, "prog_wystapienia": mw if mw < 10 ** 9 else None}
    return podsumowanie


if __name__ == "__main__":
    frs, slownik = wczytaj_fragmenty()
    W = zbieraj(frs, slownik)
    pods = zapisz(W)
    pods["_fragmenty"] = len(frs)
    with open(os.path.join(WYJSCIE, "podsumowanie.json"), "w", encoding="utf-8") as f:
        json.dump(pods, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    for k, v in sorted(pods.items()):
        print(k, v)
