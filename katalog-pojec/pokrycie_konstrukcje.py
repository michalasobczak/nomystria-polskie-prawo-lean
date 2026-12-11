"""S009: częstość konstrukcji zaproponowanych z próby reszty (kryterium nasycenia).

Dla każdej niepustej `konstrukcja` w pliku oceny próby liczy fragmenty reszty (bez typu na ścieżce
odczytu) i całego korpusu, w których występuje jako ciąg wyrazów (małe litery, bez znaków
przestankowych, liczby jako `<n>`). Nasycenie jest spełnione, gdy żadna konstrukcja sygnalizująca
typ nie obejmuje co najmniej 100 fragmentów reszty.

    python3 katalog-pojec/pokrycie_konstrukcje.py katalog-pojec/wyniki/probka_1_ocena.csv
"""

import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import normalizacja as N  # noqa: E402
import pokrycie as P  # noqa: E402


def ciag(tekst):
    return " " + " ".join(t for t in N.tokeny(tekst) if t not in N.PRZESTANKOWE) + " "


def main(plik):
    with open(plik, encoding="utf-8") as f:
        ocena = list(csv.DictReader(f))
    konstr = sorted({ciag(r["konstrukcja"]) for r in ocena if r["konstrukcja"].strip()})
    frs, slownik, kat = P.przebieg()
    reszta = {id(f) for f in P.reszta(frs)}
    licz = {k: [0, 0] for k in konstr}
    for f in frs:
        if f["rola"] == "tytul":
            continue
        s = " " + " ".join(t for t in f["toks"] if t not in N.PRZESTANKOWE) + " "
        for k in konstr:
            if k in s:
                licz[k][1] += 1
                if id(f) in reszta:
                    licz[k][0] += 1
    wyj = os.path.splitext(plik)[0] + "_czestosc.csv"
    with open(wyj, "w", encoding="utf-8", newline="") as f:
        pis = csv.writer(f, lineterminator="\n")
        pis.writerow(["konstrukcja", "fragmenty_reszty", "fragmenty_korpusu"])
        for k, (r, c) in sorted(licz.items(), key=lambda kv: -kv[1][0]):
            pis.writerow([k.strip(), r, c])
    print(wyj)
    for k, (r, c) in sorted(licz.items(), key=lambda kv: -kv[1][0])[:30]:
        print("%6d %7d  %s" % (r, c, k.strip()))


if __name__ == "__main__":
    main(sys.argv[1])
