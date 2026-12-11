"""S010: ścieżki odczytu – fragment z wprowadzeniami przodków i tytułami nadrzędnymi.

    python3 klasyfikacja-zapisow/sciezki.py szablon DU/2014/1195   # klasyfikacja-zapisow/wzorzec/DU_2014_1195.szablon.csv
"""

import csv
import os
import sys

TU = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(TU), "katalog-pojec"))

import drzewo  # noqa: E402
import normalizacja as N  # noqa: E402

POZIOMY_NAGLOWKOW = ("czesc", "ksiega", "tytul", "dzial", "rozdzial", "oddzial")
KOLUMNY_WZORCA = ["adres", "rola_fragmentu", "tekst", "kontekst", "typ", "typy_dodatkowe", "skladniki", "uwagi"]


def przodkowie(adres):
    """Adresy przodków od najbliższego: 'art. 2 ust. 2 pkt 1' → ['art. 2 ust. 2', 'art. 2']."""
    out = []
    while adres.count(" ") >= 2:
        adres = adres.rsplit(" ", 2)[0]
        out.append(adres)
    return out


def sciezki_aktu(frs):
    """Fragmenty jednego aktu (bez tytułów) z kluczami `wprowadzenia` i `tytuly`.

    `wprowadzenia`: lista (adres, fragment) wprowadzeń od najdalszego przodka;
    dla części wspólnej i tekstu „między” obejmuje wprowadzenie własnego węzła.
    `wspolne`: lista (adres, fragment) części wspólnych przodków (orzeczenie bywa dopiero
    po wyliczeniu: „1) …; 2) … – wydaje decyzję”); dla wprowadzenia i tekstu „między”
    obejmuje część wspólną własnego węzła.
    """
    wpr = {f["adres"]: f for f in frs if f["rola"] == "wprowadzenie"}
    wsp = {}
    for f in frs:
        if f["rola"] == "czesc_wspolna":
            wsp.setdefault(f["adres"], f)
    stos, out = [], []
    for f in sorted(frs, key=lambda f: f["start"]):
        if f["rola"] == "tytul":
            poz = POZIOMY_NAGLOWKOW.index(f["typ_wezla"]) if f["typ_wezla"] in POZIOMY_NAGLOWKOW else 0
            while stos and stos[-1][0] >= poz:
                stos.pop()
            stos.append((poz, f))
            continue
        adresy = przodkowie(f["adres"])
        if f["rola"] in ("czesc_wspolna", "miedzy"):
            adresy = [f["adres"]] + adresy
        f["wprowadzenia"] = [(a, wpr[a]) for a in reversed(adresy) if a in wpr and wpr[a] is not f]
        adresy_wsp = przodkowie(f["adres"])
        if f["rola"] in ("wprowadzenie", "miedzy"):
            adresy_wsp = [f["adres"]] + adresy_wsp
        f["wspolne"] = [(a, wsp[a]) for a in reversed(adresy_wsp) if a in wsp and wsp[a] is not f]
        f["tytuly"] = [t for _, t in stos]
        out.append(f)
    return out


def szablon(eli):
    w = next(iter(drzewo.akty(eli)))
    frs = [f for f in drzewo.fragmenty(eli, drzewo.wczytaj(w)) if not f["uchylona"]]
    sciezka = os.path.join(TU, "wzorzec", eli.replace("/", "_") + ".szablon.csv")
    os.makedirs(os.path.dirname(sciezka), exist_ok=True)
    with open(sciezka, "w", encoding="utf-8", newline="") as f:
        pis = csv.DictWriter(f, fieldnames=KOLUMNY_WZORCA, lineterminator="\n")
        pis.writeheader()
        for s in sciezki_aktu(frs):
            kontekst = " … ".join("[%s] %s" % (a, N.oczysc(p["tekst"])) for a, p in s["wprowadzenia"])
            tyt = " / ".join(N.oczysc(t["tekst"]) for t in s["tytuly"])
            if tyt:
                kontekst = ("{tytuł: %s} " % tyt) + kontekst
            pis.writerow({"adres": s["adres"], "rola_fragmentu": s["rola"], "tekst": N.oczysc(s["tekst"]),
                          "kontekst": kontekst.strip()})
    print(sciezka)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "szablon":
        szablon(sys.argv[2])
    else:
        sys.exit(__doc__)
