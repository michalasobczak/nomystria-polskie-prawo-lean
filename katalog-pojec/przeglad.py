"""S009: podział kandydatów na partie przeglądu, walidacja wyników i scalenie katalogu.

    python3 katalog-pojec/przeglad.py partie        # przeglad/partie/PNN.csv i spis.json
    python3 katalog-pojec/przeglad.py sprawdz P07   # walidacja przeglad/wyniki/P07.csv
    python3 katalog-pojec/przeglad.py stan          # które partie mają poprawny wynik
    python3 katalog-pojec/przeglad.py slepa 4242    # próba do ślepego przeglądu (ziarno z commitu)
    python3 katalog-pojec/przeglad.py zgodnosc 4242 # kappa: ślepa próba vs decyzje partii
    python3 katalog-pojec/przeglad.py spojnosc      # przeglad/spojnosc.csv: sprzeczne decyzje między partiami
    python3 katalog-pojec/przeglad.py scal          # katalog.csv ze wszystkich partii i korekt

Korekty po kontroli spójności i ślepej próbie są w `przeglad/korekty/*.csv` (te same kolumny
co wynik partii, tylko zmienione wiersze); `scal` nakłada je na wyniki partii w kolejności nazw
plików, więc pierwotne decyzje zostają w repozytorium.
"""

import collections
import csv
import json
import os
import random
import sys

KATALOG = os.path.dirname(os.path.abspath(__file__))
KANDYDACI = os.path.join(KATALOG, "kandydaci")
PARTIE = os.path.join(KATALOG, "przeglad", "partie")
WYNIKI = os.path.join(KATALOG, "przeglad", "wyniki")
WYJSCIE = os.path.join(KATALOG, "katalog.csv")
KOREKTY = os.path.join(KATALOG, "przeglad", "korekty")
SPOJNOSC = os.path.join(KATALOG, "przeglad", "spojnosc.csv")

WARSTWY = ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10", "W11", "W12"]
MALE = {"W2", "W10", "W12"}  # łączone w jedną partię
ROZMIAR = 550
RODZAJ = {"W3": "warianty", "W4": "konstrukcja", "W5": "konstrukcja", "W6": "konstrukcja",
          "W8": "szablon", "W10": "zakończenie"}

TYPY = ["definicja", "zakres", "obowiązek", "uprawnienie", "zakaz", "skutek", "właściwość",
        "odesłanie", "delegacja", "sankcja", "przejściowy", "zmieniający", "wejście_w_życie",
        "uchylony", "ustrojowy", "wartość", "cecha"]
SKLADNIKI = ["warunek", "wyjątek", "termin", "modalność", "skutek", "odesłanie", "podmiot",
             "spójnik_wyliczenia"]
ROLE = {"typ:" + t for t in TYPY} | {"skladnik:" + s for s in SKLADNIKI}
STATUSY = {"przyjęty", "odrzucony"}
KOLUMNY_PARTII = ["id", "warstwa", "wzorzec", "wystapienia", "ustawy", "przyklad_adres", "przyklad"]
KOLUMNY_KATALOGU = ["id", "warstwa", "wzorzec", "rodzaj_wzorca", "rola", "wystapienia", "ustawy",
                    "przyklad_adres", "przyklad", "status", "uwagi"]


def czytaj(sciezka):
    with open(sciezka, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


UZUPELNIENIA = os.path.join(KANDYDACI, "uzupelnienia.csv")


def kandydaci():
    """Wszyscy kandydaci z identyfikatorami w kolejności plików warstw, potem uzupełnienia z pętli
    nasycenia (`kandydaci/uzupelnienia.csv`, identyfikatory `W7-U0001`)."""
    out = []
    for w in WARSTWY:
        for i, r in enumerate(czytaj(os.path.join(KANDYDACI, "%s.csv" % w)), 1):
            r["id"] = "%s-%05d" % (w, i)
            out.append(r)
    if os.path.exists(UZUPELNIENIA):
        for i, r in enumerate(czytaj(UZUPELNIENIA), 1):
            r["id"] = "%s-U%04d" % (r["warstwa"], i)
            out.append(r)
    return out


def partie():
    os.makedirs(PARTIE, exist_ok=True)
    wszystkie = kandydaci()
    grupy, male = [], []
    for w in WARSTWY:
        rows = [r for r in wszystkie if r["warstwa"] == w]
        if w in MALE:
            male.extend(rows)
            continue
        n = max(1, round(len(rows) / ROZMIAR))
        krok = -(-len(rows) // n)
        for i in range(0, len(rows), krok):
            grupy.append(rows[i:i + krok])
    grupy.append(male)
    spis = {}
    for i, g in enumerate(grupy, 1):
        nazwa = "P%02d" % i
        with open(os.path.join(PARTIE, nazwa + ".csv"), "w", encoding="utf-8", newline="") as f:
            pis = csv.DictWriter(f, fieldnames=KOLUMNY_PARTII, extrasaction="ignore", lineterminator="\n")
            pis.writeheader()
            pis.writerows(g)
        spis[nazwa] = {"warstwy": sorted({r["warstwa"] for r in g}, key=WARSTWY.index), "wiersze": len(g),
                       "od": g[0]["id"], "do": g[-1]["id"]}
    with open(os.path.join(PARTIE, "spis.json"), "w", encoding="utf-8") as f:
        json.dump(spis, f, ensure_ascii=False, indent=1)
        f.write("\n")
    for k, v in spis.items():
        print(k, v)


def sprawdz(nazwa, cicho=False):
    bledy = []
    wej = czytaj(os.path.join(PARTIE, nazwa + ".csv"))
    sciezka = os.path.join(WYNIKI, nazwa + ".csv")
    if not os.path.exists(sciezka):
        return ["brak pliku %s" % sciezka]
    with open(sciezka, encoding="utf-8", newline="") as f:
        naglowek = f.readline().strip()
    if naglowek != "id,status,rola,uwagi":
        bledy.append("nagłówek musi brzmieć dokładnie: id,status,rola,uwagi (jest: %r)" % naglowek)
        return bledy
    wyj = czytaj(sciezka)
    ids_wej = [r["id"] for r in wej]
    ids_wyj = [r["id"] for r in wyj]
    brak = [i for i in ids_wej if i not in set(ids_wyj)]
    nadmiar = [i for i in ids_wyj if i not in set(ids_wej)]
    if brak:
        bledy.append("brak %d id, np. %s" % (len(brak), brak[:5]))
    if nadmiar:
        bledy.append("nieznane id: %s" % nadmiar[:5])
    if len(ids_wyj) != len(set(ids_wyj)):
        bledy.append("powtórzone id")
    bledy.extend(sprawdz_wiersze(wyj))
    if not cicho:
        print("\n".join(bledy[:40]) if bledy else "%s: poprawny (%d wierszy)" % (nazwa, len(wyj)))
    return bledy


def sprawdz_wiersze(wyj):
    bledy = []
    for r in wyj:
        st, rola = (r.get("status") or "").strip(), (r.get("rola") or "").strip()
        if st not in STATUSY:
            bledy.append("%s: status %r spoza listy %s" % (r["id"], st, sorted(STATUSY)))
        role = [x for x in rola.split(";") if x]
        if st == "przyjęty" and not role:
            bledy.append("%s: przyjęty bez roli" % r["id"])
        if st == "odrzucony" and role:
            bledy.append("%s: odrzucony z rolą" % r["id"])
        zle = [x for x in role if x not in ROLE]
        if zle:
            bledy.append("%s: role spoza listy: %s" % (r["id"], zle))
        if len(role) > 1 and not (r.get("uwagi") or "").strip():
            bledy.append("%s: kilka ról bez uwagi" % r["id"])
    return bledy


def wyniki_partii():
    """{id: wynik} ze wszystkich poprawnych partii, bez korekt."""
    spis = json.load(open(os.path.join(PARTIE, "spis.json"), encoding="utf-8"))
    wyniki = {}
    for k in spis:
        b = sprawdz(k, cicho=True)
        if b:
            sys.exit("partia %s niepoprawna: %s" % (k, b[0]))
        for r in czytaj(os.path.join(WYNIKI, k + ".csv")):
            wyniki[r["id"]] = r
    return wyniki


def korekty():
    if not os.path.isdir(KOREKTY):
        return {}
    znane = {r["id"] for r in kandydaci()}
    out = {}
    for nazwa in sorted(os.listdir(KOREKTY)):
        if not nazwa.endswith(".csv"):
            continue
        wiersze = czytaj(os.path.join(KOREKTY, nazwa))
        bledy = sprawdz_wiersze(wiersze) + ["%s: nieznane id" % r["id"] for r in wiersze if r["id"] not in znane]
        if bledy:
            sys.exit("korekty %s niepoprawne: %s" % (nazwa, bledy[0]))
        out.update((r["id"], r) for r in wiersze)
    return out


def rodzaj_roli(rola):
    """Klasa decyzji do porównań: odrzucony, same składniki albo zbiór typów."""
    role = [x for x in rola.split(";") if x]
    if not role:
        return "odrzucony"
    t = sorted(x for x in role if x.startswith("typ:"))
    return ";".join(t) if t else "skladnik"


def spojnosc():
    """Ten sam wzorzec w różnych warstwach z różną klasą decyzji."""
    kand = {r["id"]: r for r in kandydaci()}
    wyn = wyniki_partii()
    wyn.update(korekty())
    grupy = collections.defaultdict(list)
    for i, r in kand.items():
        grupy[r["wzorzec"]].append(i)
    out = []
    for wz, ids in sorted(grupy.items()):
        if len(ids) < 2:
            continue
        klasy = {rodzaj_roli(wyn[i]["rola"]) for i in ids}
        if len(klasy) > 1:
            for i in ids:
                out.append({"wzorzec": wz, "id": i, "status": wyn[i]["status"], "rola": wyn[i]["rola"],
                            "uwagi": wyn[i].get("uwagi", ""), "przyklad": kand[i]["przyklad"]})
    with open(SPOJNOSC, "w", encoding="utf-8", newline="") as f:
        pis = csv.DictWriter(f, fieldnames=["wzorzec", "id", "status", "rola", "uwagi", "przyklad"],
                             lineterminator="\n")
        pis.writeheader()
        pis.writerows(out)
    print("spójność: %d wzorców w kilku warstwach, %d z różną klasą decyzji → %s" % (
        sum(len(v) > 1 for v in grupy.values()), len({r["wzorzec"] for r in out}), SPOJNOSC))


def proba_slepa(ziarno, n=400):
    """Losowa próba kandydatów bez decyzji – do niezależnego, ślepego przeglądu."""
    kand = [r for r in kandydaci() if "-U" not in r["id"]]  # próba z kandydatów pierwotnych
    los = sorted(random.Random(ziarno).sample(range(len(kand)), n))
    sciezka = os.path.join(KATALOG, "przeglad", "slepa_%d.csv" % ziarno)
    with open(sciezka, "w", encoding="utf-8", newline="") as f:
        pis = csv.DictWriter(f, fieldnames=KOLUMNY_PARTII, extrasaction="ignore", lineterminator="\n")
        pis.writeheader()
        pis.writerows(kand[i] for i in los)
    print(sciezka)


def kappa(pary):
    """Kappa Cohena dla listy par etykiet."""
    n = len(pary)
    zgodne = sum(a == b for a, b in pary) / n
    la = collections.Counter(a for a, _ in pary)
    lb = collections.Counter(b for _, b in pary)
    oczek = sum(la[k] * lb[k] for k in set(la) | set(lb)) / (n * n)
    return zgodne, (zgodne - oczek) / (1 - oczek) if oczek < 1 else 1.0


def zgodnosc(ziarno):
    """Zgodność ślepej próby z decyzjami partii (przed korektami)."""
    wyn = wyniki_partii()
    slepa = czytaj(os.path.join(KATALOG, "przeglad", "slepa_%d_wynik.csv" % ziarno))
    bledy = sprawdz_wiersze(slepa)
    if bledy:
        sys.exit("ślepa próba niepoprawna: %s" % bledy[0])
    st = [(wyn[r["id"]]["status"], r["status"]) for r in slepa]
    kl = [(rodzaj_roli(wyn[r["id"]]["rola"]), rodzaj_roli(r["rola"])) for r in slepa]
    ty = [(bool(rodzaj_roli(a) not in ("odrzucony", "skladnik")), bool(rodzaj_roli(b) not in ("odrzucony", "skladnik")))
          for a, b in ((wyn[r["id"]]["rola"], r["rola"]) for r in slepa)]
    wynik = {"n": len(slepa)}
    for nazwa, pary in (("status", st), ("czy_typ", ty), ("klasa_roli", kl)):
        z, k = kappa(pary)
        wynik[nazwa] = {"zgodnosc": round(z, 4), "kappa": round(k, 4)}
    print(json.dumps(wynik, ensure_ascii=False))
    return wynik


def stan():
    spis = json.load(open(os.path.join(PARTIE, "spis.json"), encoding="utf-8"))
    for k in spis:
        b = sprawdz(k, cicho=True)
        print(k, "OK" if not b else "— " + b[0])


def scal():
    wyniki = wyniki_partii()
    kor = korekty()
    wyniki.update(kor)
    out = []
    for r in kandydaci():
        w = wyniki[r["id"]]
        out.append({
            "id": r["id"], "warstwa": r["warstwa"], "wzorzec": r["wzorzec"],
            "rodzaj_wzorca": RODZAJ.get(r["warstwa"], "dokładny"), "rola": w["rola"].strip(),
            "wystapienia": r["wystapienia"], "ustawy": r["ustawy"],
            "przyklad_adres": r["przyklad_adres"], "przyklad": r["przyklad"],
            "status": w["status"].strip(), "uwagi": (w.get("uwagi") or "").strip(),
        })
    with open(WYJSCIE, "w", encoding="utf-8", newline="") as f:
        pis = csv.DictWriter(f, fieldnames=KOLUMNY_KATALOGU, lineterminator="\n")
        pis.writeheader()
        pis.writerows(out)
    przyj = sum(r["status"] == "przyjęty" for r in out)
    print("katalog.csv: %d wpisów, przyjętych %d, odrzuconych %d, korekt %d" % (
        len(out), przyj, len(out) - przyj, len(kor)))


if __name__ == "__main__":
    polecenie = sys.argv[1] if len(sys.argv) > 1 else ""
    if polecenie == "partie":
        partie()
    elif polecenie == "sprawdz":
        sys.exit(1 if sprawdz(sys.argv[2]) else 0)
    elif polecenie == "stan":
        stan()
    elif polecenie == "scal":
        scal()
    elif polecenie == "spojnosc":
        spojnosc()
    elif polecenie == "slepa":
        proba_slepa(int(sys.argv[2]))
    elif polecenie == "zgodnosc":
        zgodnosc(int(sys.argv[2]))
    else:
        sys.exit(__doc__)
