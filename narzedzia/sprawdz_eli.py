#!/usr/bin/env python3
"""Sprawdzenie trafnych merytorycznych martwych odesłań (S006) w oficjalnych tekstach jednolitych.

    python3 narzedzia/sprawdz_eli.py KATALOG_PODRĘCZNY

Dla każdej pozycji w lean/wyniki/martwe-odeslania-przeglad.json:
- pobiera z API ELI Sejmu PDF ostatniego obwieszczenia o tekście jednolitym aktu celu i aktu
  źródłowego (plik typu O, ogłoszony w Dzienniku Ustaw), wyciąga tekst przez pdftotext;
- szuka jednostki celu i ustala, czy jest uchylona, nie istnieje, czy ma treść; dla trafnych
  oczekuje celu martwego, dla fałszywych alarmów z konwersji i not redakcyjnych celu istniejącego,
  fałszywych alarmów z ekstrakcji nie sprawdza (odczytany cel nie jest celem odesłania);
- sprawdza, czy cytat odesłania jest w tekście jednolitym aktu źródłowego.

Wynik dopisuje do pozycji jako pole "eli" i zapisuje plik ponownie. Pobrane pliki zostają
w KATALOG_PODRĘCZNY (pdf/, txt/, meta/); ponowne uruchomienie korzysta z nich.
Wymaga pdftotext (poppler). Sieć: tylko api.sejm.gov.pl.
"""
import csv
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRZEGLAD = os.path.join(REPO, "lean", "wyniki", "martwe-odeslania-przeglad.json")
MARTWE = os.path.join(REPO, "lean", "wyniki", "martwe-odeslania.json")
INDEKS = os.path.join(REPO, "dane", "indeks.csv")
API = "https://api.sejm.gov.pl/eli/acts/"
UA = {"User-Agent": "nomystria-przeglad/1.0"}
# automat odczytał adres z doklejonym odnośnikiem przypisu („ust. 42)” = ust. 4 + odnośnik 2); sprawdzamy właściwy cel
KOREKTY_ADRESU = {"e0195430": "art. 20 ust. 4", "e0195432": "art. 11 ust. 1", "e0195433": "art. 11 ust. 1"}


def pobierz(url, cel):
    if os.path.exists(cel) and os.path.getsize(cel) > 0:
        return cel
    time.sleep(0.5)
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(cel + ".tmp", "wb") as f:
        f.write(r.read())
    os.replace(cel + ".tmp", cel)
    return cel


def tekst_jednolity(eli_tj, kat):
    """Tekst (str) obwieszczenia o tekście jednolitym albo None."""
    nazwa = eli_tj.replace("/", "_")
    txt = os.path.join(kat, "txt", nazwa + ".txt")
    if os.path.exists(txt):
        return open(txt, encoding="utf-8").read()
    meta = json.load(open(pobierz(API + eli_tj, os.path.join(kat, "meta", nazwa + ".json")), encoding="utf-8"))
    plik = next((t["fileName"] for t in meta.get("texts", []) if t["type"] == "O"), None)
    if not plik:
        return None
    pdf = pobierz("%s%s/text/O/%s" % (API, eli_tj, plik), os.path.join(kat, "pdf", nazwa + ".pdf"))
    subprocess.run(["pdftotext", "-enc", "UTF-8", pdf, txt], check=True)
    return open(txt, encoding="utf-8").read()


def oczysc(t):
    # obwieszczenie: najpierw przepisy nieobjęte tekstem jednolitym, sam tekst ustawy jest w załączniku
    m = re.search(r"Załącznik\s+do\s+obwieszczenia", t)
    if m:
        t = t[m.end():]
    t = re.sub(r"(?m)^\s*Dziennik Ustaw\s*–\s*\d+\s*–\s*Poz\. \d+.*$", "", t)
    t = t.replace("\f", "\n")
    return t


def norm(t):
    t = re.sub(r"-\s*\n\s*", "", t)  # przeniesienia
    return re.sub(r"[\s ]+", "", t).replace("–", "-").replace("—", "-").lower()


PRZ = r"(?:\d+\))?"  # doklejony odnośnik przypisu, np. „Art. 4a.11)”, „1.8)”
POZIOMY = [("ust", r"{n}\." + PRZ), ("§", r"§\s*{n}\." + PRZ), ("pkt", r"{n}\)" + PRZ), ("lit", r"{n}\)" + PRZ), ("tiret", None)]
NAST = {"ust": r"\d+[a-z]*\.\s", "§": r"§\s*\d+[a-z]*\.", "pkt": r"\d+[a-z]*\)\s", "lit": r"[a-z]{1,2}\)\s"}
MARTWA = re.compile(r"^\W*\((uchylon|utracił|utraciła|utraciły|pominięt|skreślon)", re.I)


def adres(a):
    """'art. 13 ust. 2 pkt 1 lit. a' -> ('13', [('ust','2'),('pkt','1'),('lit','a')])"""
    m = re.match(r"art\.\s*(\S+)(.*)", a.strip())
    if not m:
        return None, []
    reszta = re.findall(r"(ust\.|§|pkt|lit\.|tiret)\s*([0-9a-z\[\]]+)", m.group(2))
    return m.group(1), [(p.rstrip("."), v) for p, v in reszta]


def stan_jednostki(tekst, a):
    art, czesci = adres(a)
    if art is None:
        return "nieustalone", "adres"
    if "[" in art or any("[" in n for _, n in czesci):
        return "nieustalone", "indeks górny w adresie"
    m = re.search(r"(?m)^\s*Art\.\s*%s\.%s(?=\s|\()" % (re.escape(art), PRZ), tekst)
    if not m:
        return "nieustalone", "art. %s nie znaleziony" % art
    nast = re.compile(r"(?m)^\s*Art\.\s*\d+[a-z]*\.%s(?=\s|\()" % PRZ).search(tekst, m.end())
    blok = tekst[m.end():nast.start() if nast else len(tekst)]
    if MARTWA.match(blok):
        return "uchylona", "art. %s" % art
    for poziom, n in czesci:
        wz = dict(POZIOMY).get(poziom)
        if not wz:
            return "nieustalone", "poziom %s" % poziom
        mm = re.search(r"(?m)^\s*" + wz.format(n=re.escape(n)) + r"(?=\s|\()", blok)
        if not mm:
            return "brak", "%s %s nie znaleziony" % (poziom, n)
        dalej = re.compile(r"(?m)^\s*" + NAST[poziom]).search(blok, mm.end())
        blok = blok[mm.end():dalej.start() if dalej else len(blok)]
        if MARTWA.match(blok):
            return "uchylona", "%s %s" % (poziom, n)
    return "obecna", blok.strip()[:160]


def warianty_indeksu(a):
    """Spłaszczony indeks górny w Markdown („§ 21”, „art. 11”) może znaczyć „§ 2[1]”, „art. 1[1]”;
    pdftotext zapisuje indeks górny tekstów jednolitych jako „[1]”."""
    wyniki = []
    for m in re.finditer(r"(art\.|§|ust\.|pkt)\s*(\d)(\d+)\b", a):
        wyniki.append(a[:m.start(2)] + "%s[%s]" % (m.group(2), m.group(3)) + a[m.end(3):])
    return wyniki


def stan_z_wariantami(tekst, a):
    # najpierw wariant z indeksem górnym: przy fałszywym alarmie z konwersji to on jest hipotezą
    for w in warianty_indeksu(a):
        s2 = stan_jednostki_indeks(tekst, w)
        if s2[0] == "obecna":
            return "obecna", "jako %s: %s" % (w, s2[1])
    return stan_jednostki(tekst, a)


def stan_jednostki_indeks(tekst, a):
    """Jak stan_jednostki, ale dopuszcza „[n]” w etykietach (bez zamiany na „nieustalone”)."""
    art, czesci = adres(a)
    m = re.search(r"(?m)^\s*Art\.\s*%s\.%s(?=\s|\()" % (re.escape(art), PRZ), tekst)
    if not m:
        return "brak", ""
    nast = re.compile(r"(?m)^\s*Art\.\s*\d+[a-z]*(?:\[\d+\])?\.%s(?=\s|\()" % PRZ).search(tekst, m.end())
    blok = tekst[m.end():nast.start() if nast else len(tekst)]
    if MARTWA.match(blok):
        return "uchylona", ""
    for poziom, n in czesci:
        mm = re.search(r"(?m)^\s*" + dict(POZIOMY)[poziom].format(n=re.escape(n)) + r"(?=\s|\()", blok)
        if not mm:
            return "brak", ""
        blok = blok[mm.end():]
        if MARTWA.match(blok):
            return "uchylona", ""
    return "obecna", blok.strip()[:120]


def main(kat):
    for d in ("pdf", "txt", "meta"):
        os.makedirs(os.path.join(kat, d), exist_ok=True)
    idx = {w["eli"]: w for w in csv.DictReader(open(INDEKS, encoding="utf-8"))}
    dane = json.load(open(PRZEGLAD, encoding="utf-8"))
    status_md = {e["id"]: e["status"] for e in json.load(open(MARTWE, encoding="utf-8"))["pewne"]}
    teksty = {}

    def tj(akt):
        if akt not in teksty:
            w = idx.get(akt) or {}
            eli_tj = w.get("tekst_jednolity_eli")
            try:
                teksty[akt] = (eli_tj, oczysc(tekst_jednolity(eli_tj, kat)) if eli_tj else None,
                               int(w.get("zmian_po_tekscie_jednolitym") or 0), w.get("tekst_jednolity_z_dnia"))
            except Exception as e:  # sieć, brak pliku
                print("  %s: %s" % (akt, e), file=sys.stderr)
                teksty[akt] = (eli_tj, None, 0, None)
        return teksty[akt]

    for p in dane["pozycje"]:
        p.pop("eli", None)
        fa = p["werdykt"] == "falszywy_alarm"
        c_eli, c_txt, c_zm, c_dz = tj(p["cel"]["akt"])
        z_eli, z_txt, z_zm, _ = tj(p["zrodlo"]["akt"])
        wynik = {"tj_celu": c_eli, "tj_celu_z_dnia": c_dz, "zmian_po_tj_celu": c_zm, "tj_zrodla": z_eli}
        if fa and p["przyczyna"] == "ekstrakcja":
            # automat wskazał zły cel; jego stan w t.j. nic nie mówi
            wynik["cel"], wynik["cel_dowod"] = "nie_dotyczy", "fałszywy alarm z ekstrakcji: odczytany cel nie jest celem odesłania"
        elif c_txt is None:
            wynik["cel"], wynik["cel_dowod"] = "nieustalone", "brak tekstu jednolitego"
        else:
            wynik["cel"], wynik["cel_dowod"] = stan_jednostki(c_txt, KOREKTY_ADRESU.get(p["id"], p["cel"]["adres"]))
            if p["id"] in KOREKTY_ADRESU:
                wynik["cel_dowod"] = "właściwy adres %s: %s" % (KOREKTY_ADRESU[p["id"]], wynik["cel_dowod"])
        wynik["cytat"] = None if z_txt is None else (norm(p["cytat"]) in norm(z_txt))
        # uchylona w tekście jednolitym: potwierdzone; brak jednostki: potwierdzone tylko, gdy i Markdown
        # mówi „nie istnieje” (gdy Markdown ma „(uchylony)”, brak w t.j. to raczej błąd odczytu)
        if wynik["cel"] == "nie_dotyczy":
            wynik["ocena"] = "nie_dotyczy"
        elif fa:  # konwersja, nota redakcyjna: cel powinien w t.j. istnieć
            if c_txt is not None and p["przyczyna"] == "konwersja":
                wynik["cel"], wynik["cel_dowod"] = stan_z_wariantami(c_txt, p["cel"]["adres"])
            wynik["ocena"] = {"obecna": "potwierdzone", "nieustalone": "nieustalone"}.get(
                wynik["cel"], "niepotwierdzone_zmiana_po_tj" if c_zm else "sprzeczne")
        elif wynik["cel"] == "uchylona" or (wynik["cel"] == "brak" and status_md[p["id"]] == "nie_istnieje"):
            wynik["ocena"] = "potwierdzone"
        elif wynik["cel"] == "obecna":
            wynik["ocena"] = "niepotwierdzone_zmiana_po_tj" if c_zm else "sprzeczne"
        else:
            wynik["ocena"] = "nieustalone"
        p["eli"] = wynik
    with open(PRZEGLAD, "w", encoding="utf-8") as f:
        json.dump(dane, f, ensure_ascii=False, indent=1)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import przeglad_odeslan
    przeglad_odeslan.zapisz_md(dane["pozycje"])
    from collections import Counter
    print(json.dumps({w: {"ocena": Counter(p["eli"]["ocena"] for p in dane["pozycje"] if p["werdykt"] == w),
                          "cytat": Counter(str(p["eli"]["cytat"]) for p in dane["pozycje"] if p["werdykt"] == w)}
                      for w in ("trafne_merytoryczne", "trafne_bez_skutku", "falszywy_alarm")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
