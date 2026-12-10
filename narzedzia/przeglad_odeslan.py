#!/usr/bin/env python3
"""Przegląd 585 pewnych martwych odesłań (S006).

    python3 narzedzia/przeglad_odeslan.py kontekst KATALOG [--paczka 75]
        dla każdej pozycji wypisuje fragment przepisu źródłowego (z nagłówkiem
        jednostki systematyzacyjnej i przypisami) i fragment tekstu celu;
        zapisuje paczki KATALOG/paczka_NN.md i KATALOG/proba.txt (id próbki S004)

    python3 narzedzia/przeglad_odeslan.py zestaw KATALOG
        czyta werdykty KATALOG/werdykty_*.jsonl, sprawdza kompletność i zapisuje
        lean/wyniki/martwe-odeslania-przeglad.json i .md (zachowuje wyniki sprawdz_eli.py)

    python3 narzedzia/przeglad_odeslan.py md
        tylko odtwarza .md z pliku JSON

    python3 narzedzia/przeglad_odeslan.py kontrole [KATALOG]
        bramki G2 (próbka S004) i G3 (niezależna kontrola 20 pozycji) na pliku wynikowym;
        KATALOG domyślnie lean/wyniki/s006 (werdykty agentów, próbki, oceny kontrolne)

Werdykty agentów, z których powstał wynik, są w lean/wyniki/s006/werdykty_*.jsonl:
`zestaw lean/wyniki/s006` odtwarza pliki wynikowe (pola z tekstów jednolitych zostają).

Tylko biblioteka standardowa, bez sieci.
"""
import collections
import csv
import glob
import json
import os
import random
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WYNIKI = os.path.join(REPO, "lean", "wyniki")
MARTWE = os.path.join(WYNIKI, "martwe-odeslania.json")
INDEKS = os.path.join(REPO, "dane", "indeks.csv")
ZIARNO_PROBY = 20261208  # próbka 20 pozycji z S004, G4

WERDYKTY = {
    "trafne_merytoryczne": "trafne, przepis merytoryczny (kandydat na poprawkę)",
    "trafne_bez_skutku": "trafne, bez skutku praktycznego (wejście w życie, przepis przejściowy, wyczerpany)",
    "falszywy_alarm": "fałszywy alarm",
    "niepewne": "nie da się rozstrzygnąć z tekstu ujednoliconego",
}
PRZYCZYNY_FA = {
    "ekstrakcja": "błędnie odczytany cel (inny akt, inny adres, zakres)",
    "nota_redakcyjna": "nota redakcyjna ISAP wmieszana w tekst",
    "konwersja": "cel istnieje, zgubiony przy konwersji PDF do Markdown",
    "wersje": "podwójne brzmienie / zmiana z odroczonym wejściem w życie",
    "inne": "inne",
}

ART = re.compile(r"^(?:\*\*)?Art\. \d+[a-z]*\.")
PRZYPIS = re.compile(r"\[\^(\d+)\]")


def wczytaj(sciezka, _pamiec={}):
    if sciezka not in _pamiec:
        with open(os.path.join(REPO, sciezka), encoding="utf-8") as f:
            _pamiec[sciezka] = f.read().split("\n")
    return _pamiec[sciezka]


def pliki_aktow():
    with open(INDEKS, encoding="utf-8") as f:
        return {w["eli"]: w["plik"] for w in csv.DictReader(f)}


def przypisy(linie):
    wynik, w = {}, False
    for l in linie:
        if l.strip() == "## Przypisy":
            w = True
        elif w:
            m = re.match(r"\[\^(\d+)\]:\s*(.*)", l)
            if m:
                wynik[m.group(1)] = m.group(2)
    return wynik


def naglowek(linie, i):
    """Najbliższy nagłówek '## ' powyżej linii i oraz jego tytuł (następna niepusta linia)."""
    for j in range(i, -1, -1):
        if linie[j].startswith("## "):
            tytul = next((l.strip() for l in linie[j + 1:j + 4] if l.strip()), "")
            return "%s — %s" % (linie[j][3:].strip(), tytul.strip("*"))
    return "(brak)"


def fragment_zrodla(linie, nr):
    i = nr - 1
    poczatek = i
    while poczatek > 0 and not ART.match(linie[poczatek]) and i - poczatek < 60:
        poczatek -= 1
    koniec = i + 1
    while koniec < len(linie) and koniec - i < 6 and not ART.match(linie[koniec]) and not linie[koniec].startswith("## "):
        koniec += 1
    wybrane = [(k, linie[k]) for k in range(poczatek, koniec) if linie[k].strip()]
    if len(wybrane) > 24:  # długi artykuł: nagłówek artykułu + okolice linii
        wybrane = wybrane[:1] + [("…", "[…]")] + [(k, l) for k, l in wybrane if isinstance(k, int) and abs(k - i) <= 8]
    return wybrane


def fragment_celu(linie, nr):
    i = max(nr - 1, 0)
    koniec = i + 1
    while koniec < len(linie) and koniec - i < 30 and not (ART.match(linie[koniec]) and koniec > i) and not linie[koniec].startswith("## "):
        koniec += 1
    return [(k, linie[k]) for k in range(i, koniec) if linie[k].strip()][:16]


def kontekst(katalog, paczka=75):
    dane = json.load(open(MARTWE, encoding="utf-8"))["pewne"]
    proba = random.Random(ZIARNO_PROBY).sample(dane, 20)
    pliki = pliki_aktow()
    os.makedirs(katalog, exist_ok=True)
    with open(os.path.join(katalog, "proba.txt"), "w") as f:
        f.write("\n".join(e["id"] for e in proba) + "\n")
    bloki = []
    for e in dane:
        z, c, ts = e["zrodlo"], e["cel"], e["kontrola_2"]["tekst_surowy"]
        lz = wczytaj(pliki[z["akt"]])
        out = ["## %s" % e["id"], "",
               "- źródło: %s, %s (%s, l. %d)" % (z["akt"], z["adres"], z["tytul"], z["linia"]),
               "- cytat: „%s”, typ: %s" % (e["cytat"], e["typ"]),
               "- cel: %s %s (%s)" % (c["akt"], c["adres"], c["tytul"]),
               "- powód: %s; przepis o wejściu w życie: %s" % (e["powod"], "tak" if e["kontrola_2"]["przepis_o_wejsciu_w_zycie"] else "nie"),
               "- jednostka systematyzacyjna źródła: %s" % naglowek(lz, z["linia"] - 1),
               "", "Źródło:", "```"]
        fz = fragment_zrodla(lz, z["linia"])
        out += ["%s%s %s" % (">" if k == z["linia"] - 1 else " ", k + 1 if isinstance(k, int) else k, l) for k, l in fz]
        out.append("```")
        ps = przypisy(lz)
        uzyte = sorted({p for _, l in fz for p in PRZYPIS.findall(l)}, key=int)
        for p in uzyte:
            if p in ps:
                out.append("- przypis [^%s]: %s" % (p, ps[p][:600]))
        lc_nr = ts.get("linia") or ts.get("rodzic_linia")
        if c["akt"] in pliki and lc_nr:
            lc = wczytaj(pliki[c["akt"]])
            out += ["", "Cel (%s, l. %d; %s):" % (
                "dowód uchylenia" if ts["wynik"] == "uchylona" else "jednostka nadrzędna, w której brak celu",
                lc_nr, ts.get("dowod") or "brak poziomu %s, oznaczenie %s" % (ts.get("brak_poziomu"), ts.get("brak_ozn"))), "```"]
            out += [" %d %s" % (k + 1, l[:400]) for k, l in fragment_celu(lc, lc_nr)]
            out.append("```")
        bloki.append("\n".join(out))
    for n in range(0, len(bloki), paczka):
        with open(os.path.join(katalog, "paczka_%02d.md" % (n // paczka + 1)), "w", encoding="utf-8") as f:
            f.write("\n\n".join(bloki[n:n + paczka]) + "\n")
    print("%d pozycji, %d paczek w %s" % (len(bloki), (len(bloki) + paczka - 1) // paczka, katalog))


def zestaw(katalog):
    dane = json.load(open(MARTWE, encoding="utf-8"))["pewne"]
    po_id = {e["id"]: e for e in dane}
    werdykty = {}
    for p in sorted(glob.glob(os.path.join(katalog, "werdykty_*.jsonl"))):
        for l in open(p, encoding="utf-8"):
            if l.strip():
                w = json.loads(l)
                werdykty[w["id"]] = w
    brak = [i for i in po_id if i not in werdykty]
    obce = [i for i in werdykty if i not in po_id]
    zle = [i for i, w in werdykty.items() if w.get("werdykt") not in WERDYKTY
           or (w["werdykt"] == "falszywy_alarm" and w.get("przyczyna") not in PRZYCZYNY_FA)]
    if brak or obce or zle:
        sys.exit("brak: %s\nobce: %s\nbłędne: %s" % (brak[:20], obce[:20], zle[:20]))
    proba = set(open(os.path.join(katalog, "proba.txt")).read().split())
    sciezka = os.path.join(WYNIKI, "martwe-odeslania-przeglad.json")
    eli = {p["id"]: p["eli"] for p in json.load(open(sciezka, encoding="utf-8"))["pozycje"] if p.get("eli")} \
        if os.path.exists(sciezka) else {}
    pozycje = []
    for e in dane:
        w = werdykty[e["id"]]
        pozycje.append({
            "id": e["id"], "zrodlo": e["zrodlo"], "cytat": e["cytat"], "cel": e["cel"], "powod": e["powod"],
            "link": e["link"], "werdykt": w["werdykt"], "przyczyna": w.get("przyczyna"),
            "uzasadnienie": w["uzasadnienie"], "proba_s004": e["id"] in proba})
        if e["id"] in eli:
            pozycje[-1]["eli"] = eli[e["id"]]
    licz = collections.Counter(p["werdykt"] for p in pozycje)
    licz_fa = collections.Counter(p["przyczyna"] for p in pozycje if p["werdykt"] == "falszywy_alarm")
    akty_m = sorted({p["zrodlo"]["akt"] for p in pozycje if p["werdykt"] == "trafne_merytoryczne"})
    wynik = {"wersja": "S006", "zrodlo": "lean/wyniki/martwe-odeslania.json (sekcja pewne)",
             "metoda": "klasyfikacja przez agentów AI na podstawie tekstu ujednoliconego w dane/; bez przeglądu prawnika",
             "podsumowanie": {"pozycje": len(pozycje), "werdykty": dict(licz), "falszywe_alarmy": dict(licz_fa),
                              "akty_z_trafnymi_merytorycznymi": len(akty_m)},
             "pozycje": pozycje}
    with open(os.path.join(WYNIKI, "martwe-odeslania-przeglad.json"), "w", encoding="utf-8") as f:
        json.dump(wynik, f, ensure_ascii=False, indent=1)
    zapisz_md(pozycje)
    print(json.dumps(wynik["podsumowanie"], ensure_ascii=False, indent=1))


ELI_OPIS = {"potwierdzone": "potwierdzone", "niepotwierdzone_zmiana_po_tj": "niezgodne z t.j., ale ustawę zmieniano po jego dacie",
            "nieustalone": "nieustalone", "sprzeczne": "sprzeczne z t.j.", "nie_dotyczy": "nie dotyczy"}


def kolumna_eli(p):
    e = p.get("eli")
    if not e:
        return "—"
    tj = e["tj_celu"] or "brak t.j."
    if e["ocena"] == "nie_dotyczy":
        return "—"
    if e["ocena"] == "potwierdzone":
        return "✓ %s (%s)" % ({"uchylona": "uchylony", "brak": "brak jednostki", "obecna": "cel istnieje"}[e["cel"]], tj)
    return "? %s (%s)" % (ELI_OPIS[e["ocena"]], tj)


def zapisz_md(pozycje):
    licz = collections.Counter(p["werdykt"] for p in pozycje)
    licz_fa = collections.Counter(p["przyczyna"] for p in pozycje if p["werdykt"] == "falszywy_alarm")
    akty_m = sorted({p["zrodlo"]["akt"] for p in pozycje if p["werdykt"] == "trafne_merytoryczne"})
    le = {k: collections.Counter(p["eli"]["ocena"] for p in pozycje if p["werdykt"] == k and p.get("eli")) for k in WERDYKTY}
    o = ["# Przegląd pewnych martwych odesłań (S006)", "",
         "Każde z %d pewnych martwych odesłań z [martwe-odeslania.md](martwe-odeslania.md) zostało ocenione na podstawie "
         "tekstu ujednoliconego w `dane/`: fragmentu przepisu źródłowego (z nagłówkiem rozdziału i przypisami) i tekstu celu. "
         "Ocenę wykonały agenty AI według reguł ze [specyfikacji S006](../../specs/S006-przeglad-martwych-odeslan.md). "
         "Wynik nie był sprawdzany przez prawnika i nie jest stwierdzeniem stanu prawnego; wiąże Dziennik Ustaw. "
         "Pełne dane: [martwe-odeslania-przeglad.json](martwe-odeslania-przeglad.json)." % len(pozycje), "",
         "| Werdykt | Liczba |", "| --- | ---: |"]
    o += ["| %s | %d |" % (WERDYKTY[k], licz.get(k, 0)) for k in WERDYKTY]
    o += ["", "Fałszywe alarmy według przyczyny: " + ", ".join(
        "%s — %d" % (PRZYCZYNY_FA[k], v) for k, v in licz_fa.most_common()) + ".", "",
        "Trafne odesłania w przepisach merytorycznych są w %d ustawach." % len(akty_m), ""]
    if any(le.values()):
        o += ["## Sprawdzenie w tekstach jednolitych", "",
              "Tekst w `dane/` to tekst ujednolicony z ISAP: nieurzędowy, ale uwzględnia zmiany do swojej daty. "
              "Każdą pozycję porównano z ostatnim obwieszczeniem o tekście jednolitym aktu celu, ogłoszonym w Dzienniku Ustaw "
              "(PDF z API ELI Sejmu, tekst wyciągnięty przez `pdftotext`, niezależnie od konwersji użytej w `dane/`; "
              "skrypt [`narzedzia/sprawdz_eli.py`](../../narzedzia/sprawdz_eli.py)). Tekst jednolity jest urzędowy, ale "
              "pokazuje stan na dzień obwieszczenia; zmian późniejszych nie zawiera. Dla trafnych odesłań potwierdzenie "
              "oznacza, że cel jest w tekście jednolitym uchylony albo go nie ma; dla fałszywych alarmów z konwersji i not "
              "redakcyjnych, że cel istnieje. Fałszywych alarmów z ekstrakcji nie sprawdzano: odczytany cel nie jest celem odesłania.", "",
              "| Werdykt | Potwierdzone | Niezgodne, zmiany po t.j. | Sprzeczne | Nieustalone | Nie dotyczy |",
              "| --- | ---: | ---: | ---: | ---: | ---: |"]
        o += ["| %s | %d | %d | %d | %d | %d |" % (WERDYKTY[k], le[k]["potwierdzone"], le[k]["niepotwierdzone_zmiana_po_tj"],
                                                    le[k]["sprzeczne"], le[k]["nieustalone"], le[k]["nie_dotyczy"])
              for k in WERDYKTY if le[k]]
        o.append("")
    for k in WERDYKTY:
        grupa = [p for p in pozycje if p["werdykt"] == k]
        if not grupa:
            continue
        z_eli = bool(le[k])
        o += ["## " + WERDYKTY[k][0].upper() + WERDYKTY[k][1:], "",
              "| Ustawa | Źródło | Cel | Uzasadnienie |%s Link |" % (" Tekst jednolity |" if z_eli else ""),
              "| --- | --- | --- | --- |%s --- |" % (" --- |" if z_eli else "")]
        for p in sorted(grupa, key=lambda p: (p["zrodlo"]["akt"].split("/")[1], int(p["zrodlo"]["akt"].split("/")[2]), p["zrodlo"]["linia"])):
            tytul = re.sub(r"^Ustawa z dnia [^r]+ r\. ?-? ?", "", p["zrodlo"]["tytul"]).rstrip(".")
            uz = p["uzasadnienie"].replace("|", "/")
            if p["przyczyna"]:
                uz = "**%s:** %s" % (p["przyczyna"].replace("_", " "), uz)
            o.append("| %s (%s) | %s | %s %s | %s |%s [md](../../%s) · [ISAP](%s) |" % (
                tytul[:70] + ("…" if len(tytul) > 70 else ""), p["zrodlo"]["akt"], p["zrodlo"]["adres"],
                "" if p["cel"]["akt"] == p["zrodlo"]["akt"] else p["cel"]["akt"], p["cel"]["adres"], uz,
                " %s |" % kolumna_eli(p) if z_eli else "", p["link"]["zrodlo_md"], p["link"]["zrodlo_isap"]))
        o.append("")
    with open(os.path.join(WYNIKI, "martwe-odeslania-przeglad.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(o))


def kontrole(katalog):
    pozycje = {p["id"]: p for p in json.load(open(os.path.join(WYNIKI, "martwe-odeslania-przeglad.json"), encoding="utf-8"))["pozycje"]}
    ok = True
    ocz = json.load(open(os.path.join(katalog, "proba_s004_oczekiwane.json"), encoding="utf-8"))["oczekiwane"]
    zgodne = 0
    print("G2: próbka S004 (trafne / fałszywy alarm)")
    for i, o in ocz.items():
        w = pozycje[i]["werdykt"]
        jest = "falszywy_alarm" if w == "falszywy_alarm" else "trafne" if w.startswith("trafne") else w
        zgodne += jest == o
        print("  %s %s %-14s S004: %-14s S006: %s" % ("OK " if jest == o else "ROZ", i, pozycje[i]["zrodlo"]["akt"], o, w))
    fa_ok = all(pozycje[i]["werdykt"] == "falszywy_alarm" for i, o in ocz.items() if o == "falszywy_alarm")
    tr = [i for i, o in ocz.items() if o == "trafne"]
    tr_ok = sum(pozycje[i]["werdykt"].startswith("trafne") for i in tr)
    g2 = fa_ok and tr_ok >= len(tr) - 1
    print("  zgodnych %d/%d; G2 %s (fałszywe alarmy rozpoznane: %s, trafne %d/%d, wymagane >= %d)" % (
        zgodne, len(ocz), "zaliczona" if g2 else "NIEZALICZONA", fa_ok, tr_ok, len(tr), len(tr) - 1))
    moje = json.load(open(os.path.join(katalog, "kontrola_g3_moje.json"), encoding="utf-8"))
    w_granicach = pierwszy = 0
    print("G3: niezależna kontrola (dopuszczalne werdykty, pierwszy to preferowany)")
    for i, dop in moje.items():
        w = pozycje[i]["werdykt"]
        w_granicach += w in dop
        pierwszy += w == dop[0]
        print("  %s %s dopuszczalne: %-60s S006: %s" % ("OK " if w in dop else "ROZ", i, "/".join(dop), w))
    print("  w granicach %d/%d, zgodnych z pierwszym wyborem %d/%d" % (w_granicach, len(moje), pierwszy, len(moje)))
    ok = g2 and w_granicach == len(moje)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "kontekst":
        kontekst(sys.argv[2], int(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[3] == "--paczka" else 75)
    elif len(sys.argv) == 3 and sys.argv[1] == "zestaw":
        zestaw(sys.argv[2])
    elif len(sys.argv) in (2, 3) and sys.argv[1] == "kontrole":
        kontrole(sys.argv[2] if len(sys.argv) == 3 else os.path.join(WYNIKI, "s006"))
    elif len(sys.argv) == 2 and sys.argv[1] == "md":
        zapisz_md(json.load(open(os.path.join(WYNIKI, "martwe-odeslania-przeglad.json"), encoding="utf-8"))["pozycje"])
    else:
        sys.exit(__doc__)
