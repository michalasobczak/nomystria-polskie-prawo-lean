"""CLI: `python3 -m odeslania potok|martwe|sprawdz` (z katalogu `lean/generator/`)."""

import argparse
import sys

from .korpus import REPO


def main(argv=None):
    p = argparse.ArgumentParser(prog="odeslania", description="Graf odesłań korpusu Nomystrii (bez sieci).")
    sub = p.add_subparsers(dest="polecenie", required=True)

    pp = sub.add_parser("potok", help="ekstrakcja odesłań -> edges.jsonl, nodes.json, statystyki.json")
    pp.add_argument("--zrodlo", choices=("auto", "json", "md"), default="auto",
                    help="auto: korpus JSON, a przy braku pliku Markdown z dane/; md: zawsze Markdown")
    pp.add_argument("--akt", action="append", help="tylko wskazane akty (DU/rok/poz), można powtarzać")
    pp.add_argument("--wyjscie", help="katalog wyników (domyślnie graf-odeslan/wyniki)")
    pp.add_argument("--cicho", action="store_true")


    pm = sub.add_parser("martwe", help="Wynik 1: martwe odesłania z drugą weryfikacją -> martwe-odeslania.json i .md")
    pm.add_argument("--krawedzie", help="edges.jsonl (domyślnie graf-odeslan/wyniki/edges.jsonl)")
    pm.add_argument("--wyjscie", help="katalog wyjściowy (domyślnie graf-odeslan/)")

    ps = sub.add_parser("sprawdz", help="kontrola edges.jsonl: cytat == plik[offset], dozwolone typy i statusy")
    ps.add_argument("--krawedzie", help="edges.jsonl (domyślnie graf-odeslan/wyniki/edges.jsonl)")

    a = p.parse_args(argv)
    if a.polecenie == "sprawdz":
        from .potok import sprawdz

        bledy = sprawdz(REPO, a.krawedzie)
        return 1 if bledy else 0
    if a.polecenie == "martwe":
        from .martwe import uruchom as martwe

        martwe(REPO, a.krawedzie, a.wyjscie, lambda m: print(m, file=sys.stderr))
        return 0
    if a.polecenie == "potok":
        from .potok import uruchom

        log = (lambda *_: None) if a.cicho else (lambda m: print(m, file=sys.stderr))
        uruchom(REPO, a.zrodlo, set(a.akt) if a.akt else None, a.wyjscie, log)
    return 0


if __name__ == "__main__":
    sys.exit(main())
