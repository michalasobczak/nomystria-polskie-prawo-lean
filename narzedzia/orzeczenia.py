#!/usr/bin/env python3
"""S019: lokalna kopia orzeczeń sądów administracyjnych i wyszukiwanie w pełnych tekstach.

    uv run --no-project --with duckdb python narzedzia/orzeczenia.py --pobierz
    uv run --no-project --with duckdb python narzedzia/orzeczenia.py --stan

Źródło: zbiór JuDDGES/juddges-pl (Hugging Face), część pl-nsa. Dane trafiają do orzeczenia/,
poza git. Pobierane są tylko potrzebne kolumny: sentencja i uzasadnienie powtarzają pełny tekst.
Przerwane pobieranie można wznowić: gotowe pliki są pomijane.
"""
import glob
import json
import os
import shutil
import sys
import time
import urllib.request

import duckdb

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KATALOG = os.path.join(REPO, "orzeczenia")
ZBIOR = "JuDDGES/juddges-pl"
WERSJA = os.path.join(KATALOG, "wersja.json")
LIMIT_GB = 20
KOLUMNY = ("judgment_id, docket_number, court_name, judgment_date, judgment_type, finality, decision, "
           "keywords, thesis, extracted_legal_bases, extracted_summary, extracted_thesis, full_text")


def pliki():
    return sorted(glob.glob(os.path.join(KATALOG, "nsa-*.parquet")))


def zajete():
    return sum(os.path.getsize(p) for p in glob.glob(os.path.join(KATALOG, "*"))) / 1e9


def wersja():
    """Jedna wersja zbioru dla całej kopii, zapisana przy pierwszym pobraniu."""
    if os.path.exists(WERSJA):
        with open(WERSJA, encoding="utf-8") as f:
            return json.load(f)
    with urllib.request.urlopen("https://huggingface.co/api/datasets/" + ZBIOR, timeout=60) as r:
        d = json.load(r)
    w = {"zbior": ZBIOR, "sha": d["sha"],
         "pliki": sorted(s["rfilename"] for s in d["siblings"] if s["rfilename"].startswith("data/nsa-"))}
    with open(WERSJA, "w", encoding="utf-8") as f:
        json.dump(w, f, indent=1)
    return w


def pobierz():
    os.makedirs(KATALOG, exist_ok=True)
    w = wersja()
    for zdalny in w["pliki"]:
        cel = os.path.join(KATALOG, os.path.basename(zdalny))
        if os.path.exists(cel):
            continue
        if zajete() > LIMIT_GB - 1 or shutil.disk_usage(KATALOG).free < 10e9:
            sys.exit("Stop: limit miejsca (%.1f GB zajęte)." % zajete())
        url = "hf://datasets/%s@%s/%s" % (ZBIOR, w["sha"], zdalny)
        for proba in range(4):
            start = time.time()
            try:
                c = duckdb.connect()
                c.execute("install httpfs; load httpfs; set threads=4; set memory_limit='3GB'; set http_timeout=120000; "
                          "set preserve_insertion_order=false")
                c.execute("copy (select %s from read_parquet('%s')) to '%s' (format parquet, compression zstd, "
                          "row_group_size 5000)" % (KOLUMNY, url, cel + ".tmp"))
                os.replace(cel + ".tmp", cel)
                print("%s %.0f MB, %.0f s, razem %.1f GB" % (
                    os.path.basename(cel), os.path.getsize(cel) / 1e6, time.time() - start, zajete()), flush=True)
                break
            except duckdb.Error as e:
                print("%s próba %d: %s" % (os.path.basename(cel), proba + 1, str(e)[:200]), flush=True)
                time.sleep(10)
        else:
            sys.exit("Stop: nie udało się pobrać " + zdalny)


def stan():
    p = pliki()
    n = len(wersja()["pliki"])
    print("Pliki: %d z %d, %.1f GB" % (len(p), n, zajete()))
    if p:
        print("Orzeczenia: %d, daty od %s do %s" % duckdb.sql(
            "select count(*), min(judgment_date)::date, max(judgment_date)::date from read_parquet(%r)" % p).fetchall()[0])


if __name__ == "__main__":
    if sys.argv[1:] == ["--pobierz"]:
        pobierz()
    elif sys.argv[1:] == ["--stan"]:
        stan()
    else:
        sys.exit(__doc__)
