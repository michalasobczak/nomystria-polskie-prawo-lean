#!/usr/bin/env python3
"""S011: zestawienie skutków praktycznych 208 potwierdzonych martwych odesłań.

Wejście: werdykty.jsonl (ocena skutku i projekt poprawki dla każdej pozycji),
lean/wyniki/martwe-odeslania.json (S004), lean/wyniki/s007/audyt-gpt.json (S007),
dane/indeks.csv i teksty ustaw z dane/ustawy/.

Kontrole (każdy błąd kończy program kodem 1):
- zbiór pozycji = potwierdzone bez korekty w S007 i merytoryczne w S006 (208);
- skutek i rodzaj poprawki z dozwolonej skali, rodzaj zgodny ze skutkiem;
- cytat z przepisu (co najmniej 4 wyrazy) i każdy zastępowany, skreślany
  albo wskazany „po wyrazach” wyraz występują w tekście przepisu źródłowego
  (wiersz odesłania z sąsiedztwem);
- projekt zaczyna się od artykułu przepisu źródłowego, a każda uchylana
  jednostka (art., ust., pkt, lit.) istnieje w tym artykule albo akcie;
- dowód projektu wskazuje akt (Dz. U. z numerem pozycji albo adres ELI)
  i jego artykuł, np. nowelizację, która uchyliła cel odesłania.
Nie są sprawdzane: wyrazy dodawane, nowe brzmienie jednostki ani to, czy
uchylana litera należy do właściwego punktu.

Wyjście: skutki.json i skutki.md w tym katalogu. Z --sprawdz tylko kontrole.
Tylko biblioteka standardowa, bez sieci.
"""

import collections
import csv
import hashlib
import json
import os
import re
import sys

TU = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(TU)))
sys.path.insert(0, os.path.join(REPO, "narzedzia"))
import przeglad_odeslan as P  # noqa: E402

SHA256_WEJSC = {
    "lean/wyniki/martwe-odeslania.json": "82033dd38fefe59106d8f075471e04d70e330b5cae4111084aa940e3c76e1bfb",
    "lean/wyniki/s007/audyt-gpt.json": "03d8ca2fc2a40c9bc95d838cf302f45455aa0f4a19d75ed6c4da74b97ee45ee2",
    "dane/indeks.csv": "b9826eb522811634657d835db6113add47062bfd97a82b9049b004c87516c7d1",
}


def sha256_pliku(sciezka):
    h = hashlib.sha256()
    with open(sciezka, "rb") as f:
        for blok in iter(lambda: f.read(65536), b""):
            h.update(blok)
    return h.hexdigest()

SKUTKI = {
    "luka": "przepisu nie da się zastosować zgodnie z celem bez nowelizacji",
    "wykladnia": "przepis działa, martwy element jest zbędny albo cel da się ustalić wykładnią",
    "bezprzedmiotowy": "przepis albo jego wyodrębniona jednostka dotyczy tylko martwego celu",
    "bez_poprawki": "odesłanie do uchylonego przepisu jest zamierzone albo potrzebne",
}
RODZAJ = {"luka": "konieczna", "wykladnia": "porzadkowa", "bezprzedmiotowy": "porzadkowa", "bez_poprawki": None}
NOWE_WYRAZY = ("wyrazami ", "wyrazem ", "dodaje się wyraz ", "dodaje się wyrazy ")
MIN_WYRAZOW_CYTATU = 4
DOWOD_AKTU = re.compile(r"Dz\. U\.[^;]*?poz\. \d+|eli/DU/\d{4}/\d+")
DOWOD_PRZEPISU = re.compile(r"\bart\. \d")
# dane/indeks.csv keeps the title as published by ELI; the generator only fixes it in project headers.
KOREKTY_TYTULOW = {"DU/2005/719": ("r. nadzorze uzupełniającym", "r. o nadzorze uzupełniającym")}


def norm(s):
    s = re.sub(r"\s*\[\^\d+\]", "", s)
    return re.sub(r"\s+", " ", s).replace("[", "").replace("]", "")


def adres_poprawki_zgodny(zmiana, adres):
    art = re.escape(re.match(r"art\. (\S+)", adres).group(1))
    return re.match(r"(?:w art\. %s |uchyla się art\. %s(?:$|[ ,;]))" % (art, art), zmiana) is not None


def stare_wyrazy(zmiana):
    """Wyrazy w cudzysłowie, które projekt zastępuje albo skreśla; nowe brzmienie pomija."""
    zmiana = zmiana.split("brzmienie:")[0]
    return [m.group(1) for m in re.finditer(r"„([^”]+)”", zmiana)
            if not zmiana[:m.start()].endswith(NOWE_WYRAZY)]


def tekst_artykulu(linie, art):
    start = next((i for i, l in enumerate(linie) if l.startswith("Art. %s. " % art)), None)
    if start is None:
        return None
    koniec = next((i for i in range(start + 1, len(linie)) if linie[i].startswith("Art. ")), len(linie))
    return norm(" ".join(linie[start:koniec]))


def brakujace_jednostki(zmiana, linie, adres):
    """Uchylane jednostki, których nie ma w artykule źródłowym (albo w akcie)."""
    m = re.search(r"uchyla się art\. (\S+)$", zmiana)
    if m:
        return [] if tekst_artykulu(linie, m.group(1)) else ["art. " + m.group(1)]
    m = re.search(r"uchyla się (ust\.|pkt|lit\.) (.+)$", zmiana)
    if not m:
        return []
    tekst = tekst_artykulu(linie, re.match(r"art\. (\S+)", adres).group(1)) or ""
    znak = r"\." if m.group(1) == "ust." else r"\)"
    return ["%s %s" % (m.group(1), o) for o in re.split(r", | i ", m.group(2))
            if not re.search(r"(?:^|\s)%s%s\s" % (re.escape(o), znak), tekst)]


def tekst_przepisu(linie, nr):
    return norm(" ".join(linie[max(0, nr - 4):nr + 6]))


def liczebnik(n, jeden, kilka, wiele):
    if n == 1:
        return jeden
    return kilka if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else wiele


def zgodnosc(pary):
    """Zgodność i kappa Cohena dla par (ocena niezależna, ocena S011)."""
    n = len(pary)
    zgodne = sum(1 for a, b in pary if a == b)
    pa, pb = collections.Counter(a for a, _ in pary), collections.Counter(b for _, b in pary)
    pe = sum(pa[k] * pb[k] for k in SKUTKI) / n / n
    return {"zgodne": zgodne, "pozycji": n, "kappa_cohena": round((zgodne / n - pe) / (1 - pe), 2)}


def naglowek_aktu(wiersz):
    tytul = wiersz["tytul"].strip().rstrip(".")
    if wiersz["eli"] in KOREKTY_TYTULOW:
        tytul = tytul.replace(*KOREKTY_TYTULOW[wiersz["eli"]])
    tytul = re.sub(r"^Ustawa", "W ustawie", tytul)
    tytul = re.sub(r" r\. (?:- )?(?=[A-ZĆŁŚŹŻ])", " r. – ", tytul)
    if wiersz["tekst_jednolity"]:
        rok, poz = re.match(r"Dz\.U\. (\d+) poz\. (\d+)", wiersz["tekst_jednolity"]).groups()
        pub = "Dz. U. z %s r. poz. %s" % (rok, poz)
        zmiany = int(wiersz["zmian_po_tekscie_jednolitym"] or 0)
    else:
        rok, nr, poz = re.match(r"Dz\.U\. (\d+)(?: nr (\d+))? poz\. (\d+)", wiersz["adres_publikacyjny"]).groups()
        pub = "Dz. U. z %s r. %spoz. %s" % (rok, "Nr %s, " % nr if nr else "", poz)
        zmiany = int(wiersz["liczba_ustaw_zmieniajacych"] or 0)
    return "%s (%s%s)" % (tytul, pub, ", z późn. zm." if zmiany else "")


def main(argv=None):
    args = sys.argv[1:] if argv is None else list(argv)
    tylko_sprawdz = "--sprawdz" in args
    werdykty_sciezka = os.path.join(TU, "werdykty.jsonl")
    if "--werdykty" in args:
        werdykty_sciezka = args[args.index("--werdykty") + 1]

    bledy = []
    sha256_aktualne = {}
    for rel, oczekiwany in SHA256_WEJSC.items():
        aktualny = sha256_pliku(os.path.join(REPO, rel))
        sha256_aktualne[rel] = aktualny
        if aktualny != oczekiwany:
            bledy.append("%s: zmienił się skrót SHA-256 (%s != %s)" % (rel, aktualny[:12], oczekiwany[:12]))

    werdykty = [json.loads(l) for l in open(werdykty_sciezka, encoding="utf-8")]
    pewne = {e["id"]: e for e in json.load(open(P.MARTWE, encoding="utf-8"))["pewne"]}
    audyt = json.load(open(os.path.join(P.WYNIKI, "s007", "audyt-gpt.json"), encoding="utf-8"))
    oczekiwane = [p["id"] for p in audyt["pozycje"]
                  if p["werdykt_gpt"] == "potwierdzone_bez_korekty" and p["werdykt_claude_s006"] == "trafne_merytoryczne"]
    indeks = {w["eli"]: w for w in csv.DictReader(open(P.INDEKS, encoding="utf-8"))}
    pliki = P.pliki_aktow()

    if sorted(w["id"] for w in werdykty) != sorted(oczekiwane):
        bledy.append("zbiór pozycji różni się od 208 potwierdzonych merytorycznych (S006, S007)")
    for w in werdykty:
        e = pewne.get(w["id"])
        if e is None:
            bledy.append("%s: pozycji nie ma w wynikach S004" % w["id"])
            continue
        linie = P.wczytaj(pliki[e["zrodlo"]["akt"]])
        t = tekst_przepisu(linie, e["zrodlo"]["linia"])
        if w["skutek"] not in SKUTKI:
            bledy.append("%s: skutek %r" % (w["id"], w["skutek"]))
            continue
        p = w["poprawka"]
        pominiety = w.get("pominiety_projekt")
        if pominiety and (p is not None or w["skutek"] not in ("wykladnia", "bezprzedmiotowy")):
            bledy.append("%s: pominiety_projekt dopuszczalny tylko przy braku poprawki i skutku wykladnia/bezprzedmiotowy" % w["id"])
        elif not pominiety and (p or {}).get("rodzaj") != RODZAJ[w["skutek"]]:
            bledy.append("%s: rodzaj poprawki niezgodny ze skutkiem" % w["id"])
        if norm(w["cytat"]) not in t or len(w["cytat"].split()) < MIN_WYRAZOW_CYTATU:
            bledy.append("%s: cytatu nie ma w przepisie: %s" % (w["id"], w["cytat"][:60]))
        if p and not adres_poprawki_zgodny(p["zmiana"], e["zrodlo"]["adres"]):
            bledy.append("%s: projekt nie zaczyna się od artykułu przepisu źródłowego" % w["id"])
        for s in stare_wyrazy(p["zmiana"]) if p else []:
            if norm(s) not in t:
                bledy.append("%s: wyrazów nie ma w przepisie: %s" % (w["id"], s[:60]))
        for j in brakujace_jednostki(p["zmiana"], linie, e["zrodlo"]["adres"]) if p else []:
            bledy.append("%s: uchylanej jednostki nie ma w przepisie: %s" % (w["id"], j))
        dowod_tekst = p.get("dowod", "") if p else (w.get("dowod", "") if pominiety else "")
        if (p or pominiety) and not (DOWOD_AKTU.search(dowod_tekst) and DOWOD_PRZEPISU.search(dowod_tekst)):
            bledy.append("%s: dowód projektu nie wskazuje aktu (Dz. U. albo ELI) i artykułu" % w["id"])
        czesci = [c.strip() for c in ((p or {}).get("dowod") or w.get("dowod") or "").split(";") if c.strip()]
        if len(czesci) != len(set(czesci)):
            bledy.append("%s: dowód powtarza ten sam fragment" % w["id"])
    for b in bledy:
        print(b)
    print("%d pozycji, %d %s" % (len(werdykty), len(bledy), liczebnik(len(bledy), "błąd", "błędy", "błędów")))
    if bledy:
        sys.exit(1)
    if tylko_sprawdz:
        return

    pozycje = []
    for w in werdykty:
        e = pewne[w["id"]]
        z, c = e["zrodlo"], e["cel"]
        poz = {"id": w["id"],
               "zrodlo": {"akt": z["akt"], "tytul": z["tytul"], "adres": z.get("adres", "")},
               "cel": {"akt": c["akt"], "adres": c.get("adres", ""), "powod": e.get("powod", "")},
               "odeslanie": e["cytat"], "skutek": w["skutek"], "uzasadnienie": w["uzasadnienie"],
               "cytat_przepisu": w["cytat"], "poprawka": None}
        if w.get("dowod"):
            poz["dowod"] = w["dowod"]
        if w.get("pominiety_projekt"):
            poz["pominiety_projekt"] = w["pominiety_projekt"]
        if w["poprawka"]:
            poz["poprawka"] = dict(w["poprawka"], naglowek_aktu=naglowek_aktu(indeks[z["akt"]]))
        pozycje.append(poz)

    rozklad = collections.Counter(p["skutek"] for p in pozycje)
    projekty = collections.OrderedDict()
    for p in pozycje:
        if p["poprawka"]:
            projekty.setdefault((p["zrodlo"]["akt"], p["poprawka"]["zmiana"]), []).append(p)
    pominiete = [p for p in pozycje if p.get("pominiety_projekt")]
    ustawy = lambda sk: len({p["zrodlo"]["akt"] for p in pozycje if p["skutek"] == sk})
    podsumowanie = {
        "pozycji": len(pozycje),
        "ustaw": len({p["zrodlo"]["akt"] for p in pozycje}),
        "skutki": {k: {"pozycji": rozklad[k], "ustaw": ustawy(k)} for k in SKUTKI},
        "projektow_poprawek": len(projekty),
        "projektow_koniecznych": sum(1 for v in projekty.values() if v[0]["poprawka"]["rodzaj"] == "konieczna"),
        "pozycji_bez_projektu_pominietych": len(pominiete),
        "pozycji_do_potwierdzenia": sum(1 for p in pozycje if p["poprawka"] and re.search(r"do potwierdzenia|nieustalony", p["poprawka"]["cel"] or "")),
    }
    proba = json.load(open(os.path.join(TU, "proba-slepa.json"), encoding="utf-8"))
    skutek = {p["id"]: p["skutek"] for p in pozycje}
    podsumowanie["proba_slepa"] = {
        "przed_rozstrzygnieciem": proba["zgodnosc_przed_rozstrzygnieciem"],
        "wobec_obecnych_ocen": zgodnosc([(x["ocena_niezalezna"], skutek[x["id"]]) for x in proba["pozycje"]]),
    }
    json.dump({"specyfikacja": "S011", "sha256_wejsc": sha256_aktualne, "skala": SKUTKI, "podsumowanie": podsumowanie, "pozycje": pozycje},
              open(os.path.join(TU, "skutki.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    md = ["# S011 — skutki praktyczne potwierdzonych martwych odesłań", "",
          "Wygenerowane przez `lean/wyniki/s011/zestaw_skutkow.py` z `werdykty.jsonl`. Opis metody: [S011](../../../specs/S011-skutki-i-poprawki-martwych-odeslan.md). "
          "Ocena: Claude Opus 5.5, bez przeglądu prawnika. Projekty poprawek są materiałem roboczym, nie tekstem do wniesienia bez sprawdzenia.", "",
          "| Skutek | Znaczenie | Pozycji | Ustaw |", "| --- | --- | ---: | ---: |"]
    for k, opis in SKUTKI.items():
        md.append("| `%s` | %s | %d | %d |" % (k, opis, rozklad[k], ustawy(k)))
    md += ["| **razem** | | **%d** | **%d** |" % (len(pozycje), podsumowanie["ustaw"]), "",
           "Projektów poprawek po scaleniu powtórzeń (ta sama zmiana w tym samym akcie): **%d**, w tym koniecznych %d. "
           "Pozycji bez projektu (wyłączone z projektowania): %d. "
           "Pozycji z celem oznaczonym „do potwierdzenia” albo nieustalonym: %d." % (
               len(projekty), podsumowanie["projektow_koniecznych"], len(pominiete), podsumowanie["pozycji_do_potwierdzenia"]), ""]
    for tytul, warunek in (("## Luki: poprawki konieczne", "konieczna"), ("## Poprawki porządkowe", "porzadkowa")):
        md += [tytul, ""]
        akt = None
        for (a, zmiana), grupa in projekty.items():
            p0 = grupa[0]
            if p0["poprawka"]["rodzaj"] != warunek:
                continue
            if a != akt:
                md += ([""] if md[-1] else []) + ["### %s" % p0["poprawka"]["naglowek_aktu"], ""]
                akt = a
            dowody = list(dict.fromkeys(x["poprawka"]["dowod"] for x in grupa if x["poprawka"].get("dowod")))
            md += ["- **%s** (%s) — %s" % (p0["zrodlo"]["adres"], ", ".join(x["id"] for x in grupa), p0["skutek"]),
                   "  - Projekt: %s" % zmiana,
                   "  - Cel: %s" % p0["poprawka"]["cel"],
                   "  - Uzasadnienie: %s Przepis: „%s”." % (p0["uzasadnienie"], p0["cytat_przepisu"]),
                   "  - Dowód: %s" % "; ".join(dowody)]
        md.append("")
    if pominiete:
        md += ["## Pozycje bez projektu poprawki", ""]
        for p in pominiete:
            md.append("- **%s %s** (%s) — %s: %s Powód pominięcia projektu: %s. Przepis: „%s”.%s" % (
                p["zrodlo"]["akt"], p["zrodlo"]["adres"], p["id"], p["skutek"], p["uzasadnienie"],
                p["pominiety_projekt"], p["cytat_przepisu"],
                " Dowód: %s" % p["dowod"] if p.get("dowod") else ""))
        md.append("")
    md += ["## Bez poprawki", ""]
    for p in pozycje:
        if p["skutek"] == "bez_poprawki":
            md.append("- **%s %s** (%s): %s Przepis: „%s”.%s" % (p["zrodlo"]["akt"], p["zrodlo"]["adres"], p["id"], p["uzasadnienie"], p["cytat_przepisu"],
                                                             " Dowód: %s" % p["dowod"] if p.get("dowod") else ""))
    open(os.path.join(TU, "skutki.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print("zapisano skutki.json i skutki.md: %d %s poprawek" % (len(projekty), liczebnik(len(projekty), "projekt", "projekty", "projektów")))


if __name__ == "__main__":
    main()
