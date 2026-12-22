#!/usr/bin/env python3
"""S017: ranking typowych usterek z analiz S003. Bez sieci i bez modelu.

Czyta nagłówki znalezisk w analizy/DU_*.md, werdykty Gemini oraz przypisania.csv i wykluczone.csv
z analizy/usterki/, sprawdza bramki G1, G2 i G4 i zapisuje analizy/usterki/ranking.md.

Użycie: python3 -I narzedzia/ranking_usterek.py
"""
import collections
import csv
import glob
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USTERKI = os.path.join(REPO, "analizy", "usterki")
PUNKTY = {"wysoka": 9, "średnia": 3, "niska": 1}
MAX_INNE = 0.03
NAGLOWEK = re.compile(r"^### (Z\d+)\.?\s*(.*?)\s*\[([^\]]*)\]\s*$", re.M)


def csv_wiersze(nazwa):
    with open(os.path.join(USTERKI, nazwa), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def znaleziska():
    """Znaleziska ze wszystkich raportów: {(eli, Zn): opis} i suma liczb z nagłówków YAML."""
    wynik, naglowki = {}, collections.Counter()
    for sciezka in sorted(glob.glob(os.path.join(REPO, "analizy", "DU_*.md"))):
        with open(sciezka, encoding="utf-8") as f:
            tekst = f.read()
        eli = re.search(r'^eli: "(.*?)"', tekst, re.M)[1]
        for waga, pole in (("wysoka", "wysoka"), ("średnia", "srednia"), ("niska", "niska")):
            naglowki[waga] += int(re.search(r"^waga_%s: (\d+)" % pole, tekst, re.M)[1])
        plik = os.path.join(REPO, "analizy", "weryfikacja", eli.replace("/", "_") + ".json")
        werdykty = {}
        if os.path.exists(plik):
            with open(plik, encoding="utf-8") as f:
                werdykty = json.load(f)["werdykty"]
        for m in NAGLOWEK.finditer(tekst):
            wynik[eli, m[1]] = {
                "tytul": m[2], "raport": os.path.basename(sciezka),
                "waga": re.search(r"waga:\s*(\w+)", m[3])[1],
                "pewnosc": re.search(r"pewność:\s*(\w+)", m[3])[1],
                "werdykt": werdykty.get(m[1], {}).get("werdykt", ""),
            }
    return wynik, naglowki


def main():
    typy = {w["typ"]: w for w in csv_wiersze("typy.csv")}
    zn, naglowki = znaleziska()
    wiersze = csv_wiersze("przypisania.csv")
    typ = {(w["eli"], w["znalezisko"]): w["typ"] for w in wiersze}

    bledy = []
    if len(wiersze) != len(typ) or set(typ) != set(zn) or not set(typ.values()) <= set(typy):
        bledy.append("G1: przypisania nie pokrywają znalezisk jeden do jednego")
    wagi = collections.Counter(z["waga"] for z in zn.values())
    if wagi != naglowki:
        bledy.append("G2: wagi %s, nagłówki raportów %s" % (dict(wagi), dict(naglowki)))
    inne = sum(t == "T99" for t in typ.values())
    if inne > MAX_INNE * len(zn):
        bledy.append("G4: T99 ma %d znalezisk" % inne)
    if bledy:
        sys.exit("\n".join(bledy))

    wykluczone = {(w["eli"], w["znalezisko"]) for w in csv_wiersze("wykluczone.csv")}
    if not wykluczone <= set(zn):
        sys.exit("wykluczone.csv: nieznane znalezisko")
    grupy = collections.defaultdict(list)
    for klucz, z in zn.items():
        if z["werdykt"] != "ODRZUCAM" and klucz not in wykluczone:
            grupy[typ[klucz]].append((klucz, z))
    ile = sum(map(len, grupy.values()))
    impakt = {t: sum(PUNKTY[z["waga"]] for _, z in g) for t, g in grupy.items()}
    razem = sum(impakt.values())
    kolejnosc = sorted(grupy, key=lambda t: (-impakt[t], -len(grupy[t]), t))

    out = ["# Ranking typowych usterek ustaw", "",
           "> Na podstawie analizy AI (S003), niesprawdzonej przez prawnika. Metoda: "
           "[S017](../../specs/S017-ranking-typowych-usterek.md). Plik generuje "
           "`narzedzia/ranking_usterek.py`.", "",
           "- **Znaleziska w rankingu:** %d z %d (bez %d odrzuconych przez Gemini lub obalonych)" % (ile, len(zn), len(zn) - ile),
           "- **Impakt:** suma punktów: waga wysoka 9, średnia 3, niska 1. Średni impakt pokazuje, "
           "jak poważna jest przeciętna usterka danego typu.", "",
           "| Miejsce | Typ | Usterka | Liczba | Ustawy | Wysoka / średnia / niska | Impakt | Udział | Średni impakt |",
           "| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for i, t in enumerate(kolejnosc, 1):
        g = grupy[t]
        w = collections.Counter(z["waga"] for _, z in g)
        out.append("| %d | %s | %s | %d | %d | %d / %d / %d | %d | %s%% | %s |" % (
            i, t, typy[t]["nazwa"], len(g), len({k[0] for k, _ in g}),
            w["wysoka"], w["średnia"], w["niska"], impakt[t],
            ("%.1f" % (100 * impakt[t] / razem)).replace(".", ","),
            ("%.2f" % (impakt[t] / len(g))).replace(".", ",")))
    out += ["", "## Przykłady", "",
            "Do trzech na typ: najpierw waga, potem potwierdzenie Gemini, pewność i nowsza ustawa."]
    ranga = {"wysoka": 0, "średnia": 1, "niska": 2}
    for i, t in enumerate(kolejnosc, 1):
        out += ["", "### %d. %s" % (i, typy[t]["nazwa"]), "", typy[t]["kiedy"] + ".", ""]
        g = sorted(grupy[t], key=lambda p: (ranga[p[1]["waga"]], p[1]["werdykt"] != "POTWIERDZAM",
                                            ranga[p[1]["pewnosc"]],
                                            [-int(x) for x in p[0][0].split("/")[1:]], p[0][1]))
        for (eli, nr), z in g[:3]:
            out.append("- [%s](../%s) %s (waga %s): %s" % (eli, z["raport"], nr, z["waga"], z["tytul"]))
    with open(os.path.join(USTERKI, "ranking.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("G1, G2, G4: ok; znalezisk %d, w rankingu %d, T99 %d" % (len(zn), ile, inne))


if __name__ == "__main__":
    main()
