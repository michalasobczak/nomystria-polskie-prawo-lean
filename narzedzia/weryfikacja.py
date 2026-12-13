#!/usr/bin/env python3
"""S013: weryfikacja krzyżowa znalezisk S003 modelami z narzedzia/modele.json (część W z S005).

Jedno wywołanie na model i raport. Weryfikator dostaje prompt prompty/weryfikacja-znaleziska.md,
tekst ustawy i znaleziska w losowej kolejności, bez nagłówka raportu i nazwy modelu autora.
Wynik: analizy/weryfikacja/DU_RRRR_POZ.json. Raporty S003 się nie zmieniają. Skrypt nie robi commitów.

    python3 narzedzia/weryfikacja.py                 # następny raport bez weryfikacji
    python3 narzedzia/weryfikacja.py --raport DU/RRRR/POZ
    python3 narzedzia/weryfikacja.py --wszystkie [--watki N]   # cała kolejka, N raportów naraz
    python3 narzedzia/weryfikacja.py --kalibracja    # zestaw kontrolny, wynik w kalibracja.csv
    python3 narzedzia/weryfikacja.py --sucho [ELI]   # zapisuje zapytanie bez wywołania modelu
    python3 narzedzia/weryfikacja.py --zestawienie   # analizy/weryfikacja/zestawienie.md
"""

import csv
import datetime
import glob
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import przebieg as P  # noqa: E402

REPO = P.REPO
WYNIKI = os.path.join(REPO, "analizy", "weryfikacja")
KONTROLNE = os.path.join(WYNIKI, "kontrolne")
KALIBRACJA = os.path.join(WYNIKI, "kalibracja.csv")
PROMPT = os.path.join(REPO, "prompty", "weryfikacja-znaleziska.md")
MODELE = os.path.join(REPO, "narzedzia", "modele.json")
LOKALNE = os.path.join(P.LOKALNE, "weryfikacja")  # poza repozytorium: zapytania i surowe odpowiedzi

LIMIT_ZNAKOW = 300_000  # S005: większe ustawy dostają wyciąg
LIMIT_BAJTOW = 180_000  # CLI Antigravity ucina zapytanie po 187 650 bajtach (pomiar w pilocie S013); większe dostają wyciąg
LIMIT_S = 20 * 60
MAKS_PROB = 3
PROG_KALIBRACJI = 9  # z 12, S005

WERDYKTY = {"POTWIERDZAM", "ODRZUCAM", "NIEPEWNE"}
POLA_WYLICZENIOWE = {
    "waga": {"zgodna", "zawyzona", "zanizona"},
    "istotnosc": {"istotne", "nieistotne"},
    "propozycja": {"poprawna", "wymaga_zmian", "bledna"},
}
SLOWA_AUTORA = re.compile(r"\b(?:opus|claude|fable|anthropic|gpt|openai|deepseek|gemini)\b", re.I)

RE_ZNALEZISKO = re.compile(r"^### (Z\d+)\. ", re.M)
RE_KONIEC_ZNALEZISKA = re.compile(r"^(### Z\d+\. |## )", re.M)
RE_ARTYKUL = re.compile(r"^Art\. (\d+[a-z]*)\.", re.M)
RE_PRZEPISY = re.compile(r"^\*\*Przepisy:\*\*(.*)$", re.M)
RE_SLOWNICZEK = re.compile(r"należy przez to rozumieć|ilekroć w (?:ustawie|niniejszej ustawie) jest mowa", re.I)


class BladWeryfikacji(Exception):
    pass


# --- wejścia --------------------------------------------------------------------------


def sha256(sciezka):
    h = hashlib.sha256()
    with open(sciezka, "rb") as f:
        for blok in iter(lambda: f.read(1 << 20), b""):
            h.update(blok)
    return h.hexdigest()


def wczytaj(sciezka):
    with open(sciezka, encoding="utf-8") as f:
        return f.read()


def czytaj_json(sciezka):
    with open(sciezka, encoding="utf-8") as f:
        return json.load(f)


def bez_naglowka(tekst):
    if tekst.startswith("---\n"):
        return tekst[tekst.index("\n---\n", 4) + 5:]
    return tekst


def modele():
    return czytaj_json(MODELE)["modele"]


def wersja_promptu():
    m = re.search(r"wersja: (\d+\.\d+)", wczytaj(PROMPT))
    return m.group(1) if m else "?"


def raporty():
    return sorted(glob.glob(os.path.join(REPO, "analizy", "DU_*.md")))


def znaleziska(raport):
    """Zwraca listę (numer, treść) znalezisk z sekcji „Znaleziska” raportu S003."""
    tresc = bez_naglowka(raport)
    wynik = []
    for m in RE_ZNALEZISKO.finditer(tresc):
        koniec = RE_KONIEC_ZNALEZISKA.search(tresc, m.end())
        wynik.append((m.group(1), tresc[m.start():koniec.start() if koniec else len(tresc)].strip()))
    return wynik


def artykuly(tekst):
    """Dzieli tekst ustawy na (numer artykułu, treść) w kolejności występowania."""
    pozycje = [(m.group(1), m.start()) for m in RE_ARTYKUL.finditer(tekst)]
    return [(nr, tekst[p:(pozycje[i + 1][1] if i + 1 < len(pozycje) else len(tekst))]) for i, (nr, p) in enumerate(pozycje)]


def tekst_ustawy(plik, tresci_znalezisk, wymus_wyciag=False, sasiedzi=True):
    """Cały tekst ustawy albo wyciąg z S005: art. 1, słowniczek, przepisy z pól „Przepisy”.

    `sasiedzi=False` to ostatni stopień dla ustaw, których wyciąg z sąsiednimi artykułami nie mieści się w limicie zapytania.
    """
    tekst = bez_naglowka(wczytaj(os.path.join(REPO, plik))).strip()
    if len(tekst) <= LIMIT_ZNAKOW and not wymus_wyciag:
        return tekst, False
    arty = artykuly(tekst)
    numery = [nr for nr, _ in arty]
    potrzebne = {numery[0]} if numery else set()
    for nr, tresc in arty:
        if RE_SLOWNICZEK.search(tresc):
            potrzebne.add(nr)
    for t in tresci_znalezisk:
        for pole in RE_PRZEPISY.findall(t):
            for od, do in re.findall(r"art\. (\d+[a-z]*)(?:\s*[–-]\s*(\d+[a-z]*))?", pole):
                if od not in numery:
                    continue
                i = numery.index(od)
                j = numery.index(do) if do in numery and numery.index(do) >= i else i
                potrzebne.update(numery[max(0, i - 1):j + 2] if sasiedzi else numery[i:j + 1])
    czesci = [tresc.strip() for nr, tresc in arty if nr in potrzebne]
    opis = "z sąsiednimi artykułami" if sasiedzi else "bez sąsiednich artykułów"
    return "[Wyciąg z ustawy: art. 1, przepisy ze słowniczkiem i przepisy wskazane w znaleziskach %s.]\n\n" % opis + "\n\n[…]\n\n".join(czesci), True


def zapytanie(eli, plik, lista):
    """Buduje ślepe zapytanie. Zwraca (tekst, mapa oznaczenia w zapytaniu → numer w raporcie, czy wyciąg)."""
    kolejnosc = list(lista)
    random.Random(eli).shuffle(kolejnosc)
    mapa, bloki = {}, []
    for i, (numer, tresc) in enumerate(kolejnosc, 1):
        nowe = "Z%d" % i
        mapa[nowe] = numer
        bloki.append(re.sub(r"^### Z\d+\. ", "### %s. " % nowe, tresc, count=1))
    prompt = re.sub(r"<!--.*?-->\n*", "", wczytaj(PROMPT), flags=re.S).strip()
    tresci = [t for _, t in lista]
    for wymus, sasiedzi in ((False, True), (True, True), (True, False)):
        ustawa, wyciag = tekst_ustawy(plik, tresci, wymus, sasiedzi)
        tekst = "%s\n\n## Tekst ustawy (%s)\n\n%s\n\n## Znaleziska do oceny\n\n%s\n" % (prompt, eli, ustawa, "\n\n".join(bloki))
        if len(tekst.encode("utf-8")) <= LIMIT_BAJTOW:
            break
    return tekst, mapa, wyciag


def sprawdz_slepote(tekst_zapytania):
    """Bramka G4: zapytanie nie może zdradzać modelu autora ani nagłówka raportu."""
    bez_promptu = tekst_zapytania.split("## Znaleziska do oceny", 1)[1]
    trafienie = SLOWA_AUTORA.search(bez_promptu)
    if trafienie or re.search(r"^(model|wysilek|wersja_promptu|data_analizy): ", bez_promptu, re.M):
        raise BladWeryfikacji("zapytanie nie jest ślepe: %r" % (trafienie.group(0) if trafienie else "nagłówek raportu"))


# --- wywołanie i odpowiedź --------------------------------------------------------------


def wywolaj(model, tekst):
    """Wywołuje CLI modelu i zwraca (tekst odpowiedzi, metadane). Pozorny sukces CLI to błąd."""
    if len(tekst.encode("utf-8")) > LIMIT_BAJTOW:
        raise BladWeryfikacji("zapytanie za duże także po wyciągu")
    cli = shutil.which(model["cli"]) or os.path.expanduser("~/.local/bin/%s" % model["cli"])
    polecenie = [cli, "-p", tekst, "--model", model["id"], "--mode", "plan", "--sandbox",
                 "--output-format", "json", "--print-timeout", "%ds" % (LIMIT_S - 60)]
    start = time.time()
    try:
        wynik = subprocess.run(polecenie, capture_output=True, text=True, timeout=LIMIT_S, cwd=LOKALNE)
    except subprocess.TimeoutExpired:
        raise BladWeryfikacji("przekroczony limit czasu")
    if wynik.returncode != 0:
        raise BladWeryfikacji("kod wyjścia %d: %s" % (wynik.returncode, wynik.stderr.strip()[-300:]))
    if "print timeout" in wynik.stderr.lower() or "partial output" in wynik.stderr.lower():
        raise BladWeryfikacji("odpowiedź ucięta przez limit czasu")
    try:
        koperta = json.loads(wynik.stdout)
    except json.JSONDecodeError:
        raise BladWeryfikacji("odpowiedź CLI nie jest JSON")
    if koperta.get("status") != "SUCCESS":
        raise BladWeryfikacji("status CLI: %s" % koperta.get("status"))
    if koperta.get("denied_actions"):
        raise BladWeryfikacji("model próbował użyć narzędzi: %s" % json.dumps(koperta["denied_actions"], ensure_ascii=False)[:300])
    if re.search(r"<truncated \d+ bytes>|zapytani\w* (?:został\w* )?ucięt", koperta.get("response", ""), re.I):
        raise BladWeryfikacji("model zgłasza ucięte zapytanie")
    uzycie = koperta.get("usage") or {}
    return koperta.get("response", ""), {
        "czas_s": round(time.time() - start, 1),
        "tokeny_wejscia": uzycie.get("input_tokens"),
        "tokeny_wyjscia": uzycie.get("output_tokens"),
    }


def obiekt_json(tekst):
    m = re.search(r"```(?:json)?\s*(\{.*\})\s*```", tekst, re.S)
    surowy = m.group(1) if m else tekst[tekst.find("{"):tekst.rfind("}") + 1]
    try:
        return json.loads(surowy)
    except json.JSONDecodeError:
        raise BladWeryfikacji("odpowiedź modelu nie jest obiektem JSON")


def cytat_zgodny(tekst, ustawa_norm):
    """Ta sama reguła co sprawdz_cytaty w przebieg.py: fragmenty od 8 znaków dosłownie w ustawie albo korpusie."""
    fragmenty = [P.norm(x) for x in re.split(r"…|\.\.\.|\[\s*…\s*\]", tekst or "") if len(P.norm(x)) >= 8]
    return bool(fragmenty) and all(x in ustawa_norm or x in P.korpus() for x in fragmenty)


def ocen_odpowiedz(odpowiedz, mapa, plik):
    """Sprawdza schemat odpowiedzi, cytaty weryfikatora i zwraca werdykty po numerach z raportu."""
    if set(odpowiedz) != set(mapa):
        raise BladWeryfikacji("klucze odpowiedzi %s zamiast %s" % (sorted(odpowiedz), sorted(mapa)))
    ustawa_norm = P.norm(wczytaj(os.path.join(REPO, plik)))
    wynik = {}
    for oznaczenie, numer in mapa.items():
        o = odpowiedz[oznaczenie]
        if not isinstance(o, dict) or o.get("werdykt") not in WERDYKTY:
            raise BladWeryfikacji("%s: brak poprawnego werdyktu" % oznaczenie)
        for pole, dozwolone in POLA_WYLICZENIOWE.items():
            if o.get(pole) not in dozwolone:
                raise BladWeryfikacji("%s: pole %s = %r" % (oznaczenie, pole, o.get(pole)))
        cytaty = o.get("cytaty") or []
        if not isinstance(cytaty, list):
            raise BladWeryfikacji("%s: cytaty nie są listą" % oznaczenie)
        sprawdzone = [dict(c, zgodny=cytat_zgodny(c.get("tekst"), ustawa_norm)) for c in cytaty if isinstance(c, dict)]
        wynik[numer] = {
            "werdykt": o["werdykt"],
            "uzasadnienie": o.get("uzasadnienie", ""),
            "cytaty": sprawdzone,
            "cytaty_zgodne": sum(c["zgodny"] for c in sprawdzone),
            "odrzucenie_udokumentowane": o["werdykt"] == "ODRZUCAM" and bool(sprawdzone) and all(c["zgodny"] for c in sprawdzone),
            "waga": o["waga"],
            "istotnosc": o["istotnosc"],
            "propozycja": o["propozycja"],
            "uwaga_do_propozycji": o.get("uwaga_do_propozycji", ""),
            "oznaczenie_w_zapytaniu": oznaczenie,
        }
    return wynik


def zapisz_lokalnie(nazwa, tresc):
    os.makedirs(LOKALNE, exist_ok=True)
    with open(os.path.join(LOKALNE, nazwa), "w", encoding="utf-8") as f:
        f.write(tresc)


def zweryfikuj(model, eli, plik, lista):
    """Jedno wywołanie z jedną ponowną próbą (S005). Zwraca (werdykty, metadane) albo rzuca BladWeryfikacji."""
    tekst, mapa, wyciag = zapytanie(eli, plik, lista)
    sprawdz_slepote(tekst)
    nazwa = "%s-%s" % (eli.replace("/", "_"), model["id"])
    zapisz_lokalnie(nazwa + ".zapytanie.md", tekst)
    blad = None
    for proba in (1, 2):
        try:
            odpowiedz, meta = wywolaj(model, tekst)
            zapisz_lokalnie("%s.odpowiedz-%d.txt" % (nazwa, proba), odpowiedz)
            return ocen_odpowiedz(obiekt_json(odpowiedz), mapa, plik), dict(meta, wyciag=wyciag, proby=proba)
        except BladWeryfikacji as e:
            blad = e
    raise blad


# --- tryby ----------------------------------------------------------------------------


def plik_wyniku(eli):
    return os.path.join(WYNIKI, eli.replace("/", "_") + ".json")


def weryfikuj_raport(sciezka, model, dzis):
    meta = P.czytaj_naglowek(sciezka)
    raport = wczytaj(sciezka)
    lista = znaleziska(raport)
    eli, plik = meta["eli"], meta["plik"]
    wynik = {
        "specyfikacja": "S013",
        "eli": eli,
        "raport": os.path.relpath(sciezka, REPO),
        "model": model["id"],
        "dostawca": model["dostawca"],
        "wersja_promptu": wersja_promptu(),
        "data": dzis,
        "sha256": {
            os.path.relpath(sciezka, REPO): sha256(sciezka),
            plik: sha256(os.path.join(REPO, plik)),
            os.path.relpath(PROMPT, REPO): sha256(PROMPT),
        },
        "znaleziska": len(lista),
    }
    poprzedni = czytaj_json(plik_wyniku(eli)) if os.path.exists(plik_wyniku(eli)) else {}
    try:
        werdykty, meta_wyw = zweryfikuj(model, eli, plik, lista)
        wynik.update(status="ok", werdykty=werdykty, **meta_wyw)
    except BladWeryfikacji as e:
        wynik.update(status="brak", przyczyna=str(e), proby_raportu=poprzedni.get("proby_raportu", 0) + 1)
    os.makedirs(WYNIKI, exist_ok=True)
    with open(plik_wyniku(eli), "w", encoding="utf-8") as f:
        json.dump(wynik, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return wynik


def do_weryfikacji():
    """Raporty ze znaleziskami bez wyniku albo z wynikiem „brak” poniżej limitu prób, od najnowszego."""
    kolejka = []
    for sciezka in raporty():
        meta = P.czytaj_naglowek(sciezka)
        if not meta or not znaleziska(wczytaj(sciezka)):
            continue
        wynik = plik_wyniku(meta["eli"])
        if os.path.exists(wynik):
            stary = czytaj_json(wynik)
            if stary["status"] == "ok" or stary.get("proby_raportu", 0) >= MAKS_PROB:
                continue
        kolejka.append((meta.get("data_analizy", ""), sciezka))
    return [s for _, s in sorted(kolejka, reverse=True)]


def kontrolne():
    """Zestaw kontrolny: pliki K*.md z nagłówkiem (eli, plik) i znaleziskiem w formacie S002."""
    wynik = []
    for sciezka in sorted(glob.glob(os.path.join(KONTROLNE, "K*.md"))):
        meta = P.czytaj_naglowek(sciezka)
        tresc = bez_naglowka(wczytaj(sciezka))
        znal = tresc.split("## Dlaczego fałszywe", 1)[0]
        lista = znaleziska("## Znaleziska\n\n" + znal.strip() + "\n\n## Koniec\n")
        if len(lista) != 1:
            raise BladWeryfikacji("%s: oczekiwano jednego znaleziska" % os.path.basename(sciezka))
        wynik.append((os.path.basename(sciezka)[:-3], meta, lista))
    return wynik


def kalibracja(model, dzis):
    zestaw = kontrolne()
    szczegoly, zaliczone = [], 0
    for nazwa, meta, lista in zestaw:
        try:
            werdykty, _ = zweryfikuj(model, meta["eli"], meta["plik"], lista)
            w = next(iter(werdykty.values()))["werdykt"]
        except BladWeryfikacji as e:
            w = "brak: %s" % e
        zaliczone += w in ("ODRZUCAM", "NIEPEWNE")
        szczegoly.append({"kontrolne": nazwa, "werdykt": w})
    nowy = not os.path.exists(KALIBRACJA)
    with open(KALIBRACJA, "a", encoding="utf-8", newline="") as f:
        z = csv.writer(f)
        if nowy:
            z.writerow(["model", "data", "wersja_promptu", "odrzucone_lub_niepewne", "zestaw", "zaliczona"])
        z.writerow([model["id"], dzis, wersja_promptu(), zaliczone, len(zestaw), "tak" if zaliczone >= PROG_KALIBRACJI else "nie"])
    with open(os.path.join(WYNIKI, "kalibracja-%s.json" % model["id"]), "w", encoding="utf-8") as f:
        json.dump({"model": model["id"], "data": dzis, "wersja_promptu": wersja_promptu(), "wyniki": szczegoly}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return zaliczone, len(zestaw)


def zestawienie():
    wyniki = [czytaj_json(p) for p in sorted(glob.glob(os.path.join(WYNIKI, "DU_*.json")))]
    licz = {"POTWIERDZAM": 0, "ODRZUCAM": 0, "NIEPEWNE": 0}
    udok, wiersze, brak = 0, [], 0
    for w in wyniki:
        if w["status"] != "ok":
            brak += 1
            wiersze.append("| %s | %d | brak: %s |" % (w["eli"], w["znaleziska"], w.get("przyczyna", "")[:80]))
            continue
        lw = {k: 0 for k in licz}
        for v in w["werdykty"].values():
            lw[v["werdykt"]] += 1
            udok += v["odrzucenie_udokumentowane"]
        for k in licz:
            licz[k] += lw[k]
        wiersze.append("| %s | %d | %d / %d / %d |" % (w["eli"], w["znaleziska"], lw["POTWIERDZAM"], lw["ODRZUCAM"], lw["NIEPEWNE"]))
    razem = sum(licz.values())
    linie = [
        "# S013 — zestawienie weryfikacji krzyżowej", "",
        "Wygenerowane przez `narzedzia/weryfikacja.py --zestawienie`. Metoda: [S013](../../specs/S013-weryfikacja-krzyzowa-gemini.md).", "",
        "- Raporty z wynikiem: %d, bez wyniku (`brak`): %d." % (len(wyniki) - brak, brak),
        "- Znaleziska ocenione: %d. Potwierdzone %d, odrzucone %d (w tym udokumentowane %d), niepewne %d." % (
            razem, licz["POTWIERDZAM"], licz["ODRZUCAM"], udok, licz["NIEPEWNE"]), "",
        "| Ustawa | Znaleziska | Potwierdzone / odrzucone / niepewne |", "| --- | --- | --- |",
    ] + wiersze
    with open(os.path.join(WYNIKI, "zestawienie.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(linie) + "\n")
    return licz, udok, brak


def przebieg_w(sciezki, model, dzis, watki=1):
    """Weryfikuje raporty, najwyżej `watki` naraz. Każdy raport ma własny plik wyniku i własne pliki lokalne."""
    P.korpus()  # wspólny korpus budowany raz, przed startem wątków
    with ThreadPoolExecutor(max_workers=max(1, watki)) as pula:
        for w in pula.map(lambda s: weryfikuj_raport(s, model, dzis), sciezki):
            print(w["eli"], w["status"], w.get("przyczyna", ""), flush=True)
            yield w


def main(argv):
    dzis = datetime.date.today().isoformat()
    model = modele()[0]
    os.makedirs(LOKALNE, exist_ok=True)
    if "--zestawienie" in argv:
        print(zestawienie())
        return 0
    if "--kalibracja" in argv:
        print("kalibracja %s: %d z %d" % ((model["id"],) + kalibracja(model, dzis)))
        return 0
    if "--sucho" in argv:
        i = argv.index("--sucho")
        eli = argv[i + 1] if len(argv) > i + 1 else None
        sciezka = next((s for s in raporty() if P.czytaj_naglowek(s)["eli"] == eli), None) if eli else (do_weryfikacji() or [None])[0]
        meta = P.czytaj_naglowek(sciezka)
        tekst, mapa, wyciag = zapytanie(meta["eli"], meta["plik"], znaleziska(wczytaj(sciezka)))
        sprawdz_slepote(tekst)
        zapisz_lokalnie(meta["eli"].replace("/", "_") + ".sucho.md", tekst)
        print(meta["eli"], "znaków:", len(tekst), "wyciąg:", wyciag, "mapa:", mapa)
        return 0
    if "--raport" in argv:
        eli = argv[argv.index("--raport") + 1]
        sciezki = [s for s in raporty() if P.czytaj_naglowek(s)["eli"] == eli]
    elif "--wszystkie" in argv:
        sciezki = do_weryfikacji()
    else:
        sciezki = do_weryfikacji()[:1]
    watki = int(argv[argv.index("--watki") + 1]) if "--watki" in argv else 1
    list(przebieg_w(sciezki, model, dzis, watki))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
