#!/usr/bin/env python3
"""S019: lokalna kopia orzeczeń sądów administracyjnych i wyszukiwanie w pełnych tekstach.

    uv run --no-project --with duckdb python narzedzia/orzeczenia.py --pobierz
    uv run --no-project --with duckdb python narzedzia/orzeczenia.py --stan
    uv run --no-project --with duckdb python narzedzia/orzeczenia.py --kandydaci   # 20 problemów pilota
    uv run --no-project --with duckdb python narzedzia/orzeczenia.py --test [ZIARNO]  # G2: 30 znanych par
    uv run --no-project --with duckdb python narzedzia/orzeczenia.py --zrodla      # G1: zakres dat i liczby
    uv run --no-project --with duckdb python narzedzia/orzeczenia.py --skala       # ile problemów S018 ma orzeczenia (próba 1/24)

Źródło: zbiór JuDDGES/juddges-pl (Hugging Face), część pl-nsa. Dane trafiają do orzeczenia/,
poza git. Pobierane są tylko potrzebne kolumny: sentencja i uzasadnienie powtarzają pełny tekst.
Przerwane pobieranie można wznowić: gotowe pliki są pomijane.
"""
import collections
import glob
import json
import math
import os
import random
import re
import shutil
import sys
import time
import urllib.request
from multiprocessing import Pool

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


# --- wyszukiwanie (bez modelu) ------------------------------------------------------

PULA = os.path.join(KATALOG, "pula.parquet")
KANDYDACI = os.path.join(REPO, "analizy", "orzecznictwo", "kandydaci.json")
TESTY = os.path.join(REPO, "analizy", "orzecznictwo", "test-wyszukiwania.json")
ZRODLA = os.path.join(REPO, "analizy", "orzecznictwo", "zrodla.json")
SKALA = os.path.join(REPO, "analizy", "orzecznictwo", "skala.json")
PROG = 150  # w pilocie żaden problem z mniejszą liczbą orzeczeń nie miał trafnego orzeczenia
ILE_PROBLEMOW, ILE_ORZECZEN, MIN_NSA = 20, 12, 6
RE_ART = re.compile(r"\bart\.\s*(\d+[a-z]*)")
RE_INNA = re.compile(r"Konstytucj|KPA|KSH|kodeks|Kodeks|Praw[oa] |ustaw[ay] (?:z|o)\b|;")
RE_ROZWAZANIA = re.compile(r"zważył[aoy]?\b[^\n]{0,60}")
STOP = set("ustawy ustawa ustawie przepis przepisu przepisy przepisów artykuł który która które których którym jest oraz "
           "albo tylko może mogą przez przed jego jej ich nie być była było więc jeżeli jednak także gdy żeby czyli tego tej tym "
           "brak termin sprawy sprawie prawa prawo organ organu zmiana propozycja problem waga wysoka pewność cytaty".split())


def rdzenie(tekst):
    """Rdzenie słów: pierwsze 7 liter słów od 5 liter, bez słów pustych."""
    return [w[:7] for w in re.findall(r"[a-ząćęłńóśźż]{5,}", tekst.lower()) if w not in STOP]


def przepisy(blok):
    """Artykuły ustawy, której dotyczy problem: z pola „Przepisy”, do pierwszej wzmianki o innym akcie."""
    pole = re.search(r"\*\*Przepisy:\*\*(.*)", blok)[1]
    m = RE_INNA.search(pole)
    wlasne = RE_ART.findall(pole[:m.start()] if m else pole) or RE_ART.findall(pole)
    return list(dict.fromkeys(wlasne))[:5]


def wzorzec_ustawy(tytul):
    """Data ustawy i początek tytułu, np. „7 lipca 1994 r. Praw”; odmiana tytułu nie przeszkadza."""
    m = re.match(r"Ustawa z dnia (\d+ \w+ \d{4}) r\.?\s*[-–—]*\s*(.*)", tytul)
    slowa = re.findall(r"\w+", m[2])
    return m[1], r"(?:^|\D)%s\s*(?:r\.?|roku)?\s*[,\"„]*\s*[-–—]*\s*[\"„]*\s*%s" % (
        m[1].replace(" ", r"\s+"), r"\s+".join(re.escape(x[:max(1, min(4, len(x) - 1))]) + r"\w*" for x in slowa[:2]))


def problemy(wagi=("wysoka",)):
    """Problemy S018 z decyzją „rozpatrzyć” i podaną wagą."""
    for p in sorted(glob.glob(os.path.join(REPO, "analizy", "kontrola", "DU_*.json"))):
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        for nr, o in d.get("oceny", {}).items():
            if o["decyzja"] == "ROZPATRZYC" and o["waga"] in wagi:
                with open(os.path.join(REPO, d["raport"]), encoding="utf-8") as f:
                    r = f.read()
                i = r.index("### %s." % nr)
                blok = re.split(r"\n### Z\d+\. |\n## ", r[i:])[0]
                yield {"eli": d["eli"], "nr": nr, "waga": o["waga"], "ustawa": d["tytul"], "tytul": o["tytul"], "artykuly": przepisy(blok),
                       "slowa": " ".join([o["tytul"]] * 3 + [blok.split("**Scenariusz")[0].split("**Problem.**")[-1]])}


def polacz():
    c = duckdb.connect()
    c.execute("set threads=4; set memory_limit='4GB'")
    return c


def zbuduj_pule(lista):
    """Jedno przejście przez zbiór: orzeczenia, które powołują którąkolwiek z ustaw wraz z artykułem."""
    warunki = []
    for u in {x["ustawa"]: x for x in lista}.values():
        art = sorted({a for x in lista if x["ustawa"] == u["ustawa"] for a in x["artykuly"]})
        data, wz = wzorzec_ustawy(u["ustawa"])
        warunki.append("(contains(full_text, '%s') and regexp_matches(full_text, '%s', 'i') and regexp_matches(full_text, 'art\\.\\s*(%s)\\b'))" % (
            data, wz.replace("'", "''"), "|".join(art)))
    c = polacz()
    c.execute("copy (select judgment_id, docket_number, court_name, judgment_date::date as data, judgment_type, thesis, full_text "
              "from read_parquet('%s/nsa-*.parquet') where %s) to '%s' (format parquet, compression zstd)" % (KATALOG, " or ".join(warunki), PULA))


def rozwazania(tekst):
    """Miejsce, w którym kończy się opis stanowisk stron, a zaczyna ocena sądu; -1, gdy nie da się ustalić."""
    m = None
    for m in RE_ROZWAZANIA.finditer(tekst):
        pass
    return m.start() if m else -1


def akapity(tekst):
    return [a.strip() for a in re.split(r"\n+", tekst) if len(a.strip()) > 60]


def trafnosc(wiersze, artykuly, slowa):
    """Dwa kroki: BM25 rdzeni w rozważaniach sądu, a dla 300 najlepszych także najlepsza para sąsiednich akapitów.

    Artykuł w rozważaniach liczy się raz, bez względu na liczbę wzmianek.
    """
    zap = collections.Counter(rdzenie(slowa))
    re_art = re.compile(r"\bart\.\s*(?:%s)\b" % "|".join(artykuly))
    for w in wiersze:
        if "rdzenie" not in w:
            w["od"] = max(rozwazania(w["full_text"]), 0)
            w["rdzenie"] = collections.Counter(map(sys.intern, rdzenie(w["full_text"][w["od"]:])))
    n = len(wiersze)
    df = collections.Counter(k for w in wiersze for k in zap if k in w["rdzenie"])
    idf = {k: math.log(1 + (n - df[k] + .5) / (df[k] + .5)) for k in zap}
    srednia = sum(sum(w["rdzenie"].values()) for w in wiersze) / max(n, 1) or 1
    for w in wiersze:
        z, dl = w["rdzenie"], sum(w["rdzenie"].values())
        bm = sum(min(q, 3) ** .5 * idf[k] * z[k] * 2.2 / (z[k] + 1.2 * (.25 + .75 * dl / srednia)) for k, q in zap.items() if z[k])
        w["wynik"] = bm * (1 if re_art.search(w["full_text"], w["od"]) else .6 if re_art.search(w["full_text"]) else 0)
    ranking = sorted((w for w in wiersze if w["wynik"] > 0), key=lambda w: -w["wynik"])
    czolo, reszta = ranking[:300], ranking[300:]
    if czolo:
        suma, maks = sum(idf.values()) or 1, czolo[0]["wynik"]
        for w in czolo:
            ak = [set(rdzenie(a)) & set(zap) for a in akapity(w["full_text"][w["od"]:])] or [set()]
            w["wynik"] = w["wynik"] / maks + max(sum(idf[k] for k in x | y) for x, y in zip(ak, ak[1:] + [set()])) / suma
        czolo.sort(key=lambda w: -w["wynik"])
    return czolo + reszta


def wybierz(ranking):
    """Do 12: 6 najtrafniejszych, dalej orzeczenia NSA z pierwszej setki (razem do 6 NSA, najpierw uchwały), reszta według trafności."""
    def nsa(w):
        return w["court_name"].startswith("Naczelny")
    wybrane = ranking[:6]
    dalsze = sorted((w for w in ranking[6:100] if nsa(w)), key=lambda w: not w["judgment_type"].startswith("Uchwała"))
    wybrane += dalsze[:max(0, MIN_NSA - sum(map(nsa, wybrane)))]
    wybrane += [w for w in ranking if not any(w is x for x in wybrane)][:max(0, ILE_ORZECZEN - len(wybrane))]
    return wybrane[:ILE_ORZECZEN]


def fragmenty(w, artykuly, slowa, znaki=5000):
    """Najtrafniejsze akapity rozważań sądu, w kolejności z orzeczenia."""
    t = w["full_text"]
    s = rozwazania(t)
    zap = set(rdzenie(slowa))
    re_art = re.compile(r"\bart\.\s*(?:%s)\b" % "|".join(artykuly))
    akapity = [a.strip()[:2500] for a in re.split(r"\n+", t[max(s, 0):]) if len(a.strip()) > 60]
    ocena = sorted(range(len(akapity)), key=lambda i: -(len(zap & set(rdzenie(akapity[i]))) + 6 * bool(re_art.search(akapity[i]))))
    wziete, suma = [], 0
    for i in ocena:
        if suma + len(akapity[i]) > znaki and wziete:
            break
        wziete.append(i)
        suma += len(akapity[i])
    return "\n[…]\n".join(akapity[i] for i in sorted(wziete)), s >= 0


def z_puli(problem, warunek="true"):
    _, wz = wzorzec_ustawy(problem["ustawa"])
    c = polacz()
    r = c.execute("select judgment_id, docket_number, court_name, data, judgment_type, thesis, full_text from read_parquet('%s') "
                  "where regexp_matches(full_text, '%s', 'i') and regexp_matches(full_text, 'art\\.\\s*(%s)\\b') and %s" % (
                      PULA, wz.replace("'", "''"), "|".join(problem["artykuly"]), warunek))
    nazwy = [k[0] for k in r.description]
    return [dict(zip(nazwy, w)) for w in r.fetchall()]


def kandydaci():
    lista = list(problemy())
    zbuduj_pule(lista)
    for x in lista:
        x["ranking"] = trafnosc(z_puli(x), x["artykuly"], x["slowa"])
        print("%-13s %s %5d  %s" % (x["eli"], x["nr"], len(x["ranking"]), x["tytul"][:80]), flush=True)
    pilot = sorted((x for x in lista if x["ranking"]), key=lambda x: -len(x["ranking"]))[:ILE_PROBLEMOW]
    wynik = {"zbior": wersja()["zbior"], "sha": wersja()["sha"], "poza_pilotem": {
        "%s %s" % (x["eli"], x["nr"]): len(x["ranking"]) for x in lista if x not in pilot}, "problemy": []}
    teksty = {}
    for x in pilot:
        orz = []
        for i, w in enumerate(wybierz(x["ranking"]), 1):
            fr, pewne = fragmenty(w, x["artykuly"], x["slowa"])
            orz.append({"ref": "O%d" % i, "id": w["judgment_id"], "sygnatura": w["docket_number"], "sad": w["court_name"],
                        "data": str(w["data"]), "rodzaj": w["judgment_type"], "rozwazania_wydzielone": pewne})
            teksty["%s %s O%d" % (x["eli"], x["nr"], i)] = {"fragmenty": fr, "rozwazania": w["full_text"][max(rozwazania(w["full_text"]), 0):]}
        wynik["problemy"].append({"eli": x["eli"], "nr": x["nr"], "tytul": x["tytul"], "artykuly": x["artykuly"],
                                  "trafien": len(x["ranking"]), "orzeczenia": orz})
    with open(KANDYDACI, "w", encoding="utf-8") as f:
        json.dump(wynik, f, ensure_ascii=False, indent=1)
    with open(os.path.join(KATALOG, "teksty-pilota.json"), "w", encoding="utf-8") as f:
        json.dump(teksty, f, ensure_ascii=False)


def test(ziarno=19, ile=30):
    """G2: tezę wycinamy z orzeczenia i szukamy go po słowach i artykule z tej tezy wśród orzeczeń tej samej ustawy."""
    los, pary, ustawy = random.Random(ziarno), [], {}
    for x in problemy():
        ustawy.setdefault(x["ustawa"], x)
    for u, x in ustawy.items():
        zn = sorted((w["judgment_id"], tuple(sorted(set(RE_ART.findall(w["thesis"])) & set(x["artykuly"]))))
                    for w in z_puli(x, "length(thesis) > 120") if set(RE_ART.findall(w["thesis"])) & set(x["artykuly"]))
        pary += [(u,) + z for z in los.sample(zn, min(6, len(zn)))]
    los.shuffle(pary)
    wyniki = []
    pary = sorted(pary[:ile])
    for u in sorted({p[0] for p in pary}):
        pula = z_puli(ustawy[u])
        for w in pula:
            if w["thesis"]:  # teza stoi na początku; bez niej i bez jej dosłownych powtórzeń w uzasadnieniu
                zdania = [z for z in re.split(r"\n+|(?<=[.;])\s+", w["thesis"]) if len(z) > 40]
                w["full_text"] = re.sub(r"^\s*TEZY.*?(?=SENTENCJA|UZASADNIENIE)", "", w["full_text"], flags=re.S)
                for z in zdania:
                    w["full_text"] = w["full_text"].replace(z, "")
        for _, nr, art in [p for p in pary if p[0] == u]:
            w = next(w for w in pula if w["judgment_id"] == nr)
            r = trafnosc(pula, art, w["thesis"])
            wyniki.append({"id": nr, "sygnatura": w["docket_number"], "ustawa": u, "artykuly": art, "pula": len(r),
                           "miejsce": next((i for i, v in enumerate(wybierz(r), 1) if v is w), None),
                           "ranking": next((i for i, v in enumerate(r, 1) if v is w), None)})
            print(wyniki[-1]["miejsce"], wyniki[-1]["ranking"], len(r), w["docket_number"], u[23:70], art, repr(w["thesis"][:90]), flush=True)
        del pula
    traf = sum(1 for w in wyniki if w["miejsce"])
    with open(TESTY, "w", encoding="utf-8") as f:
        json.dump({"ziarno": ziarno, "par": len(wyniki), "trafionych": traf, "pary": wyniki}, f, ensure_ascii=False, indent=1)
    print("G2: %d z %d" % (traf, len(wyniki)))


def zrodla():
    """G1: liczba orzeczeń i zakres dat każdego sądu w lokalnej kopii."""
    r = polacz().execute("select court_name, count(*), min(judgment_date)::date, max(judgment_date)::date "
                         "from read_parquet(?) group by 1 order by 2 desc, 1", [pliki()]).fetchall()
    with open(ZRODLA, "w", encoding="utf-8") as f:
        json.dump({"zbior": ZBIOR, "sha": wersja()["sha"], "licencja": "CC BY 4.0",
                   "pobrano": time.strftime("%Y-%m-%d", time.localtime(os.path.getmtime(pliki()[-1]))),
                   "orzeczen": sum(x[1] for x in r), "od": str(min(x[2] for x in r)), "do": str(max(x[3] for x in r)),
                   "sady": [{"sad": x[0], "orzeczen": x[1], "od": str(x[2]), "do": str(x[3])} for x in r]}, f, ensure_ascii=False, indent=1)


RE_DATA = re.compile(r"\b\d{1,2} (?:stycznia|lutego|marca|kwietnia|maja|czerwca|lipca|sierpnia|września|października|listopada|grudnia) \d{4}")


def licz_w_pliku(plik):
    """Próba z jednego pliku: ile orzeczeń powołuje ustawę problemu razem z jego artykułem."""
    wg_daty = collections.defaultdict(lambda: collections.defaultdict(list))
    for i, x in enumerate(problemy(("wysoka", "średnia", "srednia"))):
        data, wz = wzorzec_ustawy(x["ustawa"])
        wg_daty[data][re.compile(wz, re.I)].append((i, set(x["artykuly"])))
    c = duckdb.connect()
    c.execute("set threads=1; set memory_limit='1GB'; set enable_progress_bar=false")
    q = c.execute("select full_text from read_parquet('%s') using sample 10%% (system, 7)" % plik)
    n, ile = 0, collections.Counter()
    while wiersze := q.fetchmany(500):
        for (t,) in wiersze:
            n += 1
            for d in set(RE_DATA.findall(t or "")) & wg_daty.keys():
                art = set(RE_ART.findall(t))
                for wz, lista in wg_daty[d].items():
                    trafione = [i for i, a in lista if a & art]
                    if trafione and wz.search(t):
                        ile.update(trafione)
    return n, ile


def skala():
    lista = list(problemy(("wysoka", "średnia", "srednia")))
    with Pool(4) as p:
        r = p.map(licz_w_pliku, pliki(), chunksize=1)
    n = sum(x[0] for x in r)
    wszystkie = polacz().execute("select count(*) from read_parquet(?)", [pliki()]).fetchall()[0][0]
    ile = sum((x[1] for x in r), collections.Counter())
    szac = [round(ile[i] * wszystkie / n) for i in range(len(lista))]
    with open(SKALA, "w", encoding="utf-8") as f:
        json.dump({"problemow": len(lista), "proba_orzeczen": n, "wszystkich_orzeczen": wszystkie, "prog": PROG,
                   "od_progu": sum(s >= PROG for s in szac),
                   "od_progu_waga_wysoka": sum(s >= PROG for s, x in zip(szac, lista) if x["waga"] == "wysoka"),
                   "szacunki": {"%s %s" % (x["eli"], x["nr"]): s for x, s in zip(lista, szac) if s}}, f, ensure_ascii=False, indent=1)
    print("Od %d orzeczeń: %d z %d" % (PROG, sum(s >= PROG for s in szac), len(lista)))


if __name__ == "__main__":
    if sys.argv[1:] == ["--pobierz"]:
        pobierz()
    elif sys.argv[1:] == ["--stan"]:
        stan()
    elif sys.argv[1:] == ["--zrodla"]:
        zrodla()
    elif sys.argv[1:] == ["--skala"]:
        skala()
    elif sys.argv[1:] == ["--kandydaci"]:
        kandydaci()
    elif sys.argv[1:2] == ["--test"]:
        test(*map(int, sys.argv[2:3]))
    else:
        sys.exit(__doc__)
