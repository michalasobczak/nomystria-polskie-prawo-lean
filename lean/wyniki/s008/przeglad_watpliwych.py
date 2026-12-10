#!/usr/bin/env python3
"""Przegląd wątpliwych martwych odesłań na próbie (S008).

    python3 lean/wyniki/s008/przeglad_watpliwych.py proba
        losuje próbę z ziarna i porównuje jej id z rozstrzygniecia.json

    python3 lean/wyniki/s008/przeglad_watpliwych.py zestaw
        sprawdza kompletność rozstrzygnięć, liczy szacunki, zgodność ocen i reguły;
        zapisuje podsumowanie.json, reguly.csv i rozstrzygniecia.md w tym katalogu

Wejście: lean/wyniki/martwe-odeslania.json (sekcja `watpliwe`) i rozstrzygniecia.json.
Tylko biblioteka standardowa, bez sieci.
"""
import csv
import hashlib
import json
import math
import os
import random
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "martwe-odeslania.json")
SHA256_SRC = "82033dd38fefe59106d8f075471e04d70e330b5cae4111084aa940e3c76e1bfb"
SEED, BASE, MIN_PER_STRATUM = 20261210, 130, 10


def sha256_pliku(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blok in iter(lambda: f.read(65536), b""):
            h.update(blok)
    return h.hexdigest()


def sprawdz_sha256_wejscia(path=SRC, oczekiwany=SHA256_SRC):
    aktualny = sha256_pliku(path)
    if aktualny != oczekiwany:
        sys.exit(f"martwe-odeslania.json: zmienił się skrót SHA-256 ({aktualny[:12]} != {oczekiwany[:12]})")
    return aktualny
Z = 1.959963984540054  # 95%

TRUE = ("trafne_merytoryczne", "trafne_przejsciowe")
CAUSES = ("konwersja", "inny_akt", "brzmienie_lub_zmiana", "ekstraktor_lub_indeks", "wnetrze_zakresu", "blad_tekstu_eli")
CAUSE_LABEL = {
    "konwersja": "błąd odczytu PDF w Markdown",
    "inny_akt": "odesłanie do innego aktu przypisane do aktu źródłowego",
    "brzmienie_lub_zmiana": "brzmienie historyczne, przepis zmieniający albo cel pominięty",
    "ekstraktor_lub_indeks": "ograniczenie ekstraktora lub indeksu jednostek",
    "wnetrze_zakresu": "uchylony element wnętrza zakresu",
    "blad_tekstu_eli": "błąd w samym tekście ELI",
}


def surowy(x):
    return (x["kontrola_2"].get("tekst_surowy") or {}).get("wynik")


def flaga(x, prefix):
    return any(q.startswith(prefix) for q in x["przyczyny_watpliwosci"])


# Reguły filtra: warunki na polach, które martwe-odeslania.json już ma.
RULES = [
    ("pominieta", "kontrola tekstu surowego: cel „pominięty”", lambda x: surowy(x) == "pominieta"),
    ("wariant_numeracji", "flaga „wariant numeracji w tekście”", lambda x: flaga(x, "wariant numeracji w tekście")),
    ("nota_redakcyjna", "flaga „nota redakcyjna wymieszana z tekstem”", lambda x: flaga(x, "nota redakcyjna wymieszana")),
    ("numer_za_duzy", "flaga „numer artykułu większy niż ostatni artykuł ustawy”", lambda x: flaga(x, "numer artykułu większy niż ostatni")),
    ("poczatek_wyliczenia", "flaga „adres na początku elementu wyliczenia”", lambda x: flaga(x, "adres na początku elementu wyliczenia")),
    ("przepis_zmieniajacy", "flaga „przepis zmieniający (polecenie zmiany w zdaniu)”", lambda x: flaga(x, "przepis zmieniający (polecenie zmiany")),
    ("wnetrze_zakresu", "flaga „element wnętrza zakresu” przy statusie „uchylona”", lambda x: flaga(x, "element wnętrza zakresu") and x["status"] == "uchylona"),
]
# Tylko do porównania; nie wchodzi do filtra.
EXTRA_RULE = ("brzmienie_historyczne", "flaga „odesłanie do brzmienia historycznego”", lambda x: flaga(x, "odesłanie do brzmienia historycznego"))


def in_filter(x):
    return any(pred(x) for _, _, pred in RULES)


def wilson(k, n):
    if n == 0:
        return 0.0, 1.0
    p = k / n
    d = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(max(p * (1 - p) / n + Z * Z / (4 * n * n), 0.0)) / d
    return max(0.0, c - h), min(1.0, c + h)


def estimate(classes, N_h, members):
    """Udział `members` estymatorem warstwowym, przedział Wilsona na efektywnej liczebności próby.

    classes: {warstwa: [klasa każdej pozycji próby]}, N_h: {warstwa: liczba pozycji}.
    n_eff = p(1-p)/Var(p) nie przekracza liczebności próby; przy zerowej wariancji równa się jej."""
    N = sum(N_h.values())
    p = var = 0.0
    n = 0
    for h, ks in classes.items():
        nh, W = len(ks), N_h[h] / N
        ph = sum(k in members for k in ks) / nh
        p += W * ph
        var += W * W * (1 - nh / N_h[h]) * ph * (1 - ph) / (nh - 1)
        n += nh
    n_eff = min(n, p * (1 - p) / var) if var > 0 else n
    lo, hi = wilson(p * n_eff, n_eff)
    return p, lo, hi


def draw(items):
    strata = {}
    for x in items:
        strata.setdefault(x["powod"], []).append(x)
    rng = random.Random(SEED)
    out = []
    for powod in sorted(strata):
        pop = sorted(strata[powod], key=lambda x: x["id"])
        n = max(MIN_PER_STRATUM, round(BASE * len(pop) / len(items)))
        out += [x["id"] for x in rng.sample(pop, min(n, len(pop)))]
    return out


def klasa(werdykt, przyczyna):
    return werdykt if werdykt in TRUE else przyczyna


def liczba(v):
    return f"{v:,}".replace(",", " ")


def proc(v):
    return "<0,1%" if 0 < v < 0.0005 else f"{100 * v:.1f}%".replace(".", ",")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main_proba(items, verdicts):
    ids = draw(items)
    same = sorted(ids) == sorted(v["id"] for v in verdicts)
    print(f"próba: {len(ids)} pozycji, ziarno {SEED}; zgodna z rozstrzygniecia.json: {'tak' if same else 'NIE'}")
    return 0 if same else 1


def main_zestaw(items, verdicts):
    by_id = {x["id"]: x for x in items}
    N_h = Counter(x["powod"] for x in items)
    N = len(items)
    assert sorted(draw(items)) == sorted(v["id"] for v in verdicts), "próba niezgodna z ziarnem"
    for v in verdicts:
        assert v["werdykt"] in TRUE + ("falszywy_alarm",), v["id"]
        assert (v["werdykt"] == "falszywy_alarm") == (v["przyczyna"] in CAUSES), v["id"]
        assert v["dowod"] and v["eli"]["pdf_zrodla"].startswith("https://api.sejm.gov.pl/eli/"), v["id"]

    final = {v["id"]: klasa(v["werdykt"], v["przyczyna"]) for v in verdicts}
    first = {v["id"]: klasa(v["ocena_1"]["werdykt"], v["ocena_1"]["przyczyna"]) for v in verdicts}
    second = {v["id"]: klasa(v["ocena_2"]["werdykt"], v["ocena_2"]["przyczyna"]) for v in verdicts}
    # Wariant: uchylony element wnętrza zakresu liczony jako trafny, bez podziału na rodzaj przepisu.
    literal = {i: ("trafne_wariant" if k == "wnetrze_zakresu" else k) for i, k in final.items()}

    def table(cls, rows):
        by = {}
        for i, k in cls.items():
            by.setdefault(by_id[i]["powod"], []).append(k)
        out = {}
        for name, members in rows:
            p, lo, hi = estimate(by, N_h, members)
            out[name] = {"w_probie": sum(k in members for k in cls.values()), "udzial": p, "od": lo, "do": hi,
                         "pozycji": round(p * N), "pozycji_od": round(lo * N), "pozycji_do": round(hi * N)}
        return out

    rows = ([("trafne", TRUE), ("trafne_merytoryczne", ("trafne_merytoryczne",)), ("trafne_przejsciowe", ("trafne_przejsciowe",)),
             ("falszywy_alarm", CAUSES)] + [(c, (c,)) for c in CAUSES])
    variants = {"wynik": table(final, rows), "pierwsza_ocena": table(first, rows),
                "wnetrze_zakresu_jako_trafne": table(literal, [("trafne", TRUE + ("trafne_wariant",)), ("falszywy_alarm", CAUSES)])}

    # Zgodność dwóch ocen: trafne / fałszywy alarm, potem przyczyna przy obu fałszywych.
    a = [first[i] in TRUE for i in final]
    b = [second[i] in TRUE for i in final]
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = (sum(a) / n) * (sum(b) / n) + (1 - sum(a) / n) * (1 - sum(b) / n)
    both_false = [i for i in final if first[i] not in TRUE and second[i] not in TRUE]
    zgodnosc = {"zgodne": sum(x == y for x, y in zip(a, b)), "z": n, "kappa": (po - pe) / (1 - pe),
                "trafne_obie": sum(x and y for x, y in zip(a, b)), "falszywe_obie": len(both_false),
                "trafne_tylko_1": sum(x and not y for x, y in zip(a, b)), "trafne_tylko_2": sum(y and not x for x, y in zip(a, b)),
                "przyczyna_zgodna_przy_obu_falszywych": sum(first[i] == second[i] for i in both_false),
                "korekty": sorted(v["id"] for v in verdicts if v.get("korekta"))}

    strata = []
    for h in sorted(N_h, key=lambda h: -N_h[h]):
        ks = [final[i] for i in final if by_id[i]["powod"] == h]
        kt = sum(k in TRUE for k in ks)
        lo, hi = wilson(kt, len(ks))
        strata.append({"warstwa": h, "pozycji": N_h[h], "w_probie": len(ks), "trafne": kt,
                       "trafne_pozycji": round(kt / len(ks) * N_h[h]), "od": round(lo * N_h[h]), "do": round(hi * N_h[h]),
                       "klasy": dict(Counter(ks))})

    def rule_row(key, label, pred):
        hit = [i for i in final if pred(by_id[i])]
        return {"regula": key, "opis": label, "pozycji": sum(1 for x in items if pred(x)), "w_probie": len(hit),
                "falszywe_w_probie": sum(final[i] not in TRUE for i in hit),
                "falszywe_w_probie_pierwsza_ocena": sum(first[i] not in TRUE for i in hit),
                "falszywe_w_probie_wnetrze_jako_trafne": sum(literal[i] in CAUSES for i in hit)}

    covered = [x for x in items if in_filter(x)]
    hit = [i for i in final if in_filter(by_id[i])]
    rest = [i for i in final if not in_filter(by_id[i])]
    _, hi = wilson(0, len(hit))
    filtr = {"pozycji": len(covered), "zostaje": N - len(covered), "w_probie": len(hit),
             "falszywe_w_probie": sum(final[i] not in TRUE for i in hit),
             "falszywe_w_probie_wnetrze_jako_trafne": sum(literal[i] in CAUSES for i in hit),
             "gorna_granica_trafnych_procent": 100 * hi, "gorna_granica_trafnych_pozycji": round(hi * len(covered)),
             "poza_filtrem_w_probie": len(rest), "trafne_poza_filtrem_w_probie": sum(final[i] in TRUE for i in rest),
             "pozycji_wg_warstwy": dict(Counter(x["powod"] for x in covered))}
    extra = rule_row(*EXTRA_RULE)
    extra["filtr_z_ta_regula_pozycji"] = sum(1 for x in items if in_filter(x) or EXTRA_RULE[2](x))

    summary = {"specyfikacja": "S008", "wejscie": "lean/wyniki/martwe-odeslania.json, sekcja watpliwe",
               "watpliwe": N, "proba": len(verdicts), "ziarno": SEED, "zgodnosc_ocen": zgodnosc,
               "szacunki": variants, "warstwy": strata, "reguly": [rule_row(*r) for r in RULES],
               "filtr_7_regul": filtr, "regula_poza_filtrem": extra}
    with open(os.path.join(HERE, "podsumowanie.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
        f.write("\n")

    with open(os.path.join(HERE, "reguly.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "warstwa", "liczba_regul", "reguly"])
        for x in covered:
            keys = [k for k, _, pred in RULES if pred(x)]
            w.writerow([x["id"], x["powod"], len(keys), ";".join(keys)])

    write_md(summary, verdicts)
    print(f"zapisano podsumowanie.json, reguly.csv ({len(covered)} pozycji), rozstrzygniecia.md")
    return 0


def esc(t):
    return (t or "").replace("|", "\\|").replace("\n", " ")


def write_md(s, verdicts):
    v = s["szacunki"]
    z = s["zgodnosc_ocen"]
    fl = s["filtr_7_regul"]
    def span(r):
        return f"{liczba(r['pozycji'])} ({liczba(r['pozycji_od'])}–{liczba(r['pozycji_do'])})"

    L =["# S008 — przegląd wątpliwych martwych odesłań: próba 161 pozycji", "",
         "Plik generowany przez `przeglad_watpliwych.py zestaw` z [rozstrzygnięć](rozstrzygniecia.json). "
         "Specyfikacja: [S008](../../../specs/S008-przeglad-watpliwych-odeslan.md). Ocena AI, bez przeglądu prawnika.", "",
         f"## Szacunek dla {liczba(s['watpliwe'])} pozycji wątpliwych", "",
         "Estymator warstwowy (warstwa = pole `powod`), 95% przedział Wilsona z efektywną liczebnością próby.", "",
         "| Wynik | W próbie | Udział | Pozycji (przedział) |", "| --- | ---: | ---: | ---: |"]
    names = [("trafne", "trafne martwe odesłania"), ("trafne_merytoryczne", "— w przepisie merytorycznym"),
             ("trafne_przejsciowe", "— w przepisie przejściowym, końcowym lub o wejściu w życie"),
             ("falszywy_alarm", "fałszywe alarmy")] + [(c, "— " + CAUSE_LABEL[c]) for c in CAUSES]
    for key, label in names:
        r = v["wynik"][key]
        L.append(f"| {label} | {r['w_probie']} | {proc(r['udzial'])} ({proc(r['od'])}–{proc(r['do'])}) | {span(r)} |")
    q = v["wnetrze_zakresu_jako_trafne"]
    L += ["", f"Wariant z uchylonym elementem wnętrza zakresu liczonym jako trafny: trafne {q['trafne']['w_probie']} w próbie, "
          f"{span(q['trafne'])}; fałszywe alarmy {span(q['falszywy_alarm'])}.", "",
          "## Zgodność dwóch ocen", "",
          f"Trafne / fałszywy alarm: {z['zgodne']} z {z['z']} zgodnych, kappa Cohena {z['kappa']:.2f}".replace(".", ",")
          + f". Obie trafne: {z['trafne_obie']}, obie fałszywe: {z['falszywe_obie']}, trafne tylko w pierwszej: {z['trafne_tylko_1']}, "
          f"trafne tylko w drugiej: {z['trafne_tylko_2']}. Przyczyna zgodna w {z['przyczyna_zgodna_przy_obu_falszywych']} z {z['falszywe_obie']} "
          f"pozycji uznanych w obu ocenach za fałszywe. Poprawione werdykty pierwszej oceny: {', '.join(z['korekty'])}.", "",
          "## Warstwy", "", "| Warstwa | Pozycji | W próbie | Trafne | Trafne: szacunek (przedział) |", "| --- | ---: | ---: | ---: | ---: |"]
    for r in s["warstwy"]:
        L.append(f"| {r['warstwa']} | {liczba(r['pozycji'])} | {r['w_probie']} | {r['trafne']} | {liczba(r['trafne_pozycji'])} ({liczba(r['od'])}–{liczba(r['do'])}) |")
    L += ["", "## Reguły filtrujące", "", "Pełna lista pozycji objętych regułami: [reguly.csv](reguly.csv).", "",
          "| Reguła | Pozycji | W próbie | Fałszywe w próbie |", "| --- | ---: | ---: | ---: |"]
    for r in s["reguly"]:
        L.append(f"| {r['opis']} | {liczba(r['pozycji'])} | {r['w_probie']} | {r['falszywe_w_probie']} z {r['w_probie']} |")
    L.append(f"| **suma 7 reguł** | **{liczba(fl['pozycji'])}** | {fl['w_probie']} | {fl['falszywe_w_probie']} z {fl['w_probie']} |")
    L += ["", f"Reguły dobrano na tej samej próbie, na której liczona jest ich trafność. Górna granica Wilsona dla 0 trafnych z {fl['w_probie']}: "
          f"{proc(fl['gorna_granica_trafnych_procent'] / 100)}, czyli do {liczba(fl['gorna_granica_trafnych_pozycji'])} trafnych w pozycjach objętych regułami. "
          f"Poza regułami zostaje {liczba(fl['zostaje'])} pozycji; w próbie {fl['trafne_poza_filtrem_w_probie']} trafnych na {fl['poza_filtrem_w_probie']}.", "",
          "## Trafne martwe odesłania z próby", "", "| ID | Werdykt | Źródło → cel | Uzasadnienie |", "| --- | --- | --- | --- |"]
    for x in verdicts:
        if x["werdykt"] in TRUE:
            L.append(f"| [{x['id']}]({x['eli']['pdf_zrodla']}) | {x['werdykt']} | {x['zrodlo']} → {x['cel']} | {esc(x['uzasadnienie'])} |")
    L += ["", "## Wszystkie rozstrzygnięcia", "", "| ID | Warstwa | Źródło → cel | Cytat | Werdykt | Przyczyna | Uzasadnienie |",
          "| --- | --- | --- | --- | --- | --- | --- |"]
    for x in verdicts:
        L.append(f"| [{x['id']}]({x['eli']['pdf_zrodla']}) | {x['warstwa']} | {esc(x['zrodlo'])} → {esc(x['cel'])} | {esc(x['cytat'])} | "
                 f"{x['werdykt']}{' (poprawiony)' if x.get('korekta') else ''} | {x['przyczyna'] or ''} | {esc(x['uzasadnienie'])} |")
    with open(os.path.join(HERE, "rozstrzygniecia.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


if __name__ == "__main__":
    # Kontrola pomocników przed pracą na danych.
    lo, hi = wilson(0, 10)
    assert lo == 0.0 and 0.277 < hi < 0.278
    p, lo, hi = estimate({"a": ["x"] * 10, "b": ["y"] * 5 + ["z"] * 5}, {"a": 100, "b": 300}, ("y",))
    assert abs(p - 0.375) < 1e-9 and lo < p < hi
    if len(sys.argv) != 2 or sys.argv[1] not in ("proba", "zestaw"):
        sys.exit(__doc__)
    items = load_json(SRC)["watpliwe"]
    verdicts = load_json(os.path.join(HERE, "rozstrzygniecia.json"))
    sys.exit((main_proba if sys.argv[1] == "proba" else main_zestaw)(items, verdicts))
