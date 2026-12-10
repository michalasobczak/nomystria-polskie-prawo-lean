#!/usr/bin/env python3
"""Świeża próba reguł i pełny przegląd pozostałych wątpliwych martwych odesłań (S008, etapy 1 i 2).

    python3 lean/wyniki/s008/pelny_przeglad.py proba-regul
        losuje świeżą próbę z pozycji objętych regułami (bez pozycji próby 161) i wypisuje jej id

    python3 lean/wyniki/s008/pelny_przeglad.py zestaw
        sprawdza kompletność ocen, liczy wynik świeżej próby reguł, pełnego przeglądu i kontroli ślepej;
        zapisuje podsumowanie_pelne.json, reguly_po_probie.csv, pelny_przeglad.md i trafne_merytoryczne.md w tym katalogu

Wejście: lean/wyniki/martwe-odeslania.json (sekcja `watpliwe`), rozstrzygniecia.json (próba 161),
proba_regul.json (etap 1) i pelny_przeglad.json (etap 2).
Tylko biblioteka standardowa, bez sieci.
"""
import csv
import json
import os
import random
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from przeglad_watpliwych import (  # noqa: E402
    CAUSE_LABEL, CAUSES, HERE, RULES, SHA256_SRC, SRC, TRUE, esc, estimate, flaga, klasa, liczba, load_json, proc, sprawdz_sha256_wejscia, wilson)

# Ziarno świeżej próby reguł, ustalone przed losowaniem.
RULE_SEED, PER_RULE = 202612101800, 15
RULE_KEYS = [k for k, _, _ in RULES]
# Filtr po świeżej próbie: reguła 7 tylko wtedy, gdy uchylony jest sam element zakresu, a jednostka nadrzędna działa.
# Zakres wewnątrz uchylonej jednostki nadrzędnej (np. „art. 23 ust. 1–4” przy uchylonym art. 23) nie ma żywego elementu.
RULES_AFTER = RULES[:-1] + [(
    "wnetrze_zakresu", "flaga „element wnętrza zakresu” przy statusie „uchylona”, warstwa „jednostka uchylona”",
    lambda x: flaga(x, "element wnętrza zakresu") and x["status"] == "uchylona" and x["powod"] == "jednostka uchylona")]


def in_filter(x):
    return any(pred(x) for _, _, pred in RULES_AFTER)


# Ziarno próby kontrolnej pełnego przeglądu (ok. 5% każdej partii), ustalone przed oceną pierwszej partii.
CONTROL_SEED, CONTROL_SHARE = 202612101830, 0.05


def draw_control(partia_of):
    """Próba kontrolna: z każdej partii round(5%) pozycji, co najmniej jedna; partia_of = {id: partia}."""
    by = {}
    for i, p in partia_of.items():
        by.setdefault(p, []).append(i)
    rng = random.Random(CONTROL_SEED)
    out = []
    for p in sorted(by):
        pop = sorted(by[p])
        out += rng.sample(pop, max(1, round(CONTROL_SHARE * len(pop))))
    return out


def rule_keys(x):
    return [k for k, _, pred in RULES if pred(x)]


def first_rule(x):
    """Warstwa próby reguł: pierwsza reguła z listy RULES, która obejmuje pozycję."""
    keys = rule_keys(x)
    return keys[0] if keys else None


def draw_rules(items, old_ids):
    strata = {}
    for x in items:
        k = first_rule(x)
        if k and x["id"] not in old_ids:
            strata.setdefault(k, []).append(x)
    rng = random.Random(RULE_SEED)
    out = []
    for k in RULE_KEYS:
        pop = sorted(strata.get(k, []), key=lambda x: x["id"])
        out += [x["id"] for x in rng.sample(pop, min(PER_RULE, len(pop)))]
    return out, {k: len(v) for k, v in strata.items()}


def main_proba_regul(items, old_ids):
    ids, sizes = draw_rules(items, old_ids)
    print(json.dumps({"ziarno": RULE_SEED, "na_regule": PER_RULE, "warstwy": sizes, "id": ids}, ensure_ascii=False, indent=1))
    return 0


def check(rows, ids, label):
    if sorted(r["id"] for r in rows) != sorted(ids):
        sys.exit(f"{label}: zbiór id niezgodny z listą")
    for r in rows:
        ok = (r["werdykt"] in TRUE + ("falszywy_alarm",)
              and (r["werdykt"] == "falszywy_alarm") == (r["przyczyna"] in CAUSES)
              and r["uzasadnienie"] and "ELI" in r["dowod"]
              and r["eli"]["tekst_zrodla"].startswith("https://api.sejm.gov.pl/eli/acts/"))
        if not ok:
            sys.exit(f"{label}: niepełny albo błędny wpis {r['id']}")


def kappa(a, b):
    n = len(a)
    labels = sorted(set(a) | set(b))
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(k) / n) * (b.count(k) / n) for k in labels)
    return sum(x == y for x, y in zip(a, b)), n, (po - pe) / (1 - pe) if pe < 1 else 1.0


def span(k, n, N):
    lo, hi = wilson(k, n)
    return {"w_probie": k, "z": n, "udzial": k / n if n else 0.0, "od": lo, "do": hi,
            "pozycji_od": round(lo * N), "pozycji_do": round(hi * N)}


def stage1(items, old_ids, sample):
    by_id = {x["id"]: x for x in items}
    ids, sizes = draw_rules(items, old_ids)
    check(sample, ids, "proba_regul.json")
    fin = {r["id"]: klasa(r["werdykt"], r["przyczyna"]) for r in sample}
    out = {"ziarno": RULE_SEED, "pozycji_w_warstwach": sizes, "proba": len(sample)}
    out["trafne"] = span(sum(k in TRUE for k in fin.values()), len(fin), sum(sizes.values()))
    def weighted(pred):
        """Szacunek warstwowy (warstwa = pierwsza reguła) dla pozycji spełniających pred, poza próbą 161."""
        sizes_p = Counter(first_rule(x) for x in items if x["id"] not in old_ids and first_rule(x) and pred(x))
        by_stratum = {}
        for i, k in fin.items():
            if pred(by_id[i]):
                by_stratum.setdefault(first_rule(by_id[i]), []).append(k)
        p, lo, hi = estimate(by_stratum, sizes_p, TRUE)
        N = sum(sizes_p.values())
        n = sum(map(len, by_stratum.values()))
        # Przy zerze trafnych wariancja warstwowa wynosi 0 i `estimate` przyjmuje n_eff = n. Wagi warstw są nierówne
        # (po 15 pozycji na warstwę wielkości 333–2 429), więc tu n_eff = n / deff z efektu schematu Kisha.
        deff = n * sum((sizes_p[h] / N) ** 2 / len(v) for h, v in by_stratum.items())
        if p == 0:
            lo, hi = 0.0, wilson(0, n / deff)[1]
        return {"udzial": p, "od": lo, "do": hi, "pozycji": round(p * N), "pozycji_od": round(lo * N), "pozycji_do": round(hi * N),
                "populacja": N, "w_probie": sum(map(len, by_stratum.values())), "trafne_w_probie": sum(k in TRUE for v in by_stratum.values() for k in v)}

    out["trafne_wazone"] = weighted(lambda x: True)
    out["trafne_wazone_po_poprawce"] = weighted(in_filter)
    rules = []
    for key, label, pred in RULES:
        hit = [i for i in fin if pred(by_id[i])]
        k = sum(fin[i] in TRUE for i in hit)
        n_all = sum(1 for x in items if pred(x) and x["id"] not in old_ids)
        rules.append({"regula": key, "opis": label, "pozycji": sum(1 for x in items if pred(x)), "w_warstwie": sizes.get(key, 0),
                      "trafionych_w_probie": len(hit), "trafne_w_probie": k, "trafne_id": sorted(i for i in hit if fin[i] in TRUE),
                      **{f"przedzial_{a}": b for a, b in span(k, len(hit), n_all).items() if a in ("od", "do", "pozycji_od", "pozycji_do")}})
    key, label, pred = RULES_AFTER[-1]
    hit = [i for i in fin if pred(by_id[i])]
    k = sum(fin[i] in TRUE for i in hit)
    n_all = sum(1 for x in items if pred(x) and x["id"] not in old_ids)
    rules.append({"regula": key + "_po_probie", "opis": label, "pozycji": sum(1 for x in items if pred(x)), "w_warstwie": None,
                  "trafionych_w_probie": len(hit), "trafne_w_probie": k, "trafne_id": sorted(i for i in hit if fin[i] in TRUE),
                  **{f"przedzial_{a}": b for a, b in span(k, len(hit), n_all).items() if a in ("od", "do", "pozycji_od", "pozycji_do")}})
    out["reguly"] = rules
    out["filtr_po_probie"] = {"pozycji": sum(1 for x in items if in_filter(x)), "zostaje": sum(1 for x in items if not in_filter(x))}
    out["klasy"] = dict(Counter(fin.values()))
    return out


def stage2(items, rows, old):
    by_id = {x["id"]: x for x in items}
    rest = sorted(x["id"] for x in items if not in_filter(x))
    check(rows, rest, "pelny_przeglad.json")
    fin = {r["id"]: klasa(r["werdykt"], r["przyczyna"]) for r in rows}
    out = {"pozycji": len(rest), "rozstrzygnietych": len(rows), "klasy": dict(Counter(fin.values())),
           "trafne": sum(k in TRUE for k in fin.values()), "korekty": sorted(r["id"] for r in rows if r.get("korekta"))}
    out["warstwy"] = [{"warstwa": h, "pozycji": n, "trafne": sum(fin[i] in TRUE for i in rest if by_id[i]["powod"] == h),
                       "klasy": dict(Counter(fin[i] for i in rest if by_id[i]["powod"] == h))}
                      for h, n in Counter(by_id[i]["powod"] for i in rest).most_common()]
    acts = Counter(by_id[r["id"]]["zrodlo"]["akt"] for r in rows if r["werdykt"] == "trafne_merytoryczne")
    out["ustaw_z_trafnymi_merytorycznymi"] = len(acts)

    # Kontrola ślepa: druga ocena na próbie z zapisanego ziarna, porównanie z oceną główną przed korektami.
    ctrl_ids = draw_control({r["id"]: r["partia"] for r in rows})
    by_row = {r["id"]: r for r in rows}
    def main_of(i):
        r = by_row[i].get("ocena_glowna") or by_row[i]
        return klasa(r["werdykt"], r["przyczyna"])

    main_cls = [main_of(i) for i in ctrl_ids]
    if not all("kontrola" in by_row[i] for i in ctrl_ids):
        sys.exit("brak oceny kontrolnej w próbie kontrolnej")
    ctl_cls = [klasa(by_row[i]["kontrola"]["werdykt"], by_row[i]["kontrola"]["przyczyna"]) for i in ctrl_ids]
    z2, n2, k2 = kappa([c in TRUE for c in main_cls], [c in TRUE for c in ctl_cls])
    z3, _, k3 = kappa([c if c in TRUE else "falszywy_alarm" for c in main_cls], [c if c in TRUE else "falszywy_alarm" for c in ctl_cls])
    both_false = [(a, b) for a, b in zip(main_cls, ctl_cls) if a not in TRUE and b not in TRUE]
    out["kontrola"] = {"ziarno": CONTROL_SEED, "pozycji": n2, "partii": len({by_row[i]["partia"] for i in ctrl_ids}),
                       "zgodne_trafne_falszywe": z2, "kappa_trafne_falszywe": k2,
                       "zgodne_3_klasy": z3, "kappa_3_klasy": k3,
                       "przyczyna_zgodna_przy_obu_falszywych": sum(a == b for a, b in both_false), "obie_falszywe": len(both_false),
                       "rozbieznosci": sorted(i for i, a, b in zip(ctrl_ids, main_cls, ctl_cls) if (a in TRUE) != (b in TRUE) or (a in TRUE and a != b))}

    # Porównanie z ekstrapolacją z próby 161: te same pozycje poza filtrem, estymator warstwowy po polu `powod`.
    N_h = Counter(by_id[i]["powod"] for i in rest)
    cls = {}
    for v in old:
        if not in_filter(by_id[v["id"]]):
            cls.setdefault(by_id[v["id"]]["powod"], []).append(klasa(v["werdykt"], v["przyczyna"]))
    cmp = {}
    for name, members in (("trafne", TRUE), ("trafne_merytoryczne", ("trafne_merytoryczne",)), ("trafne_przejsciowe", ("trafne_przejsciowe",))):
        p, lo, hi = estimate({h: k for h, k in cls.items() if h in N_h}, N_h, members)
        n = len(rest)
        actual = sum(fin[i] in members for i in rest)
        cmp[name] = {"szacunek_z_proby_161": round(p * n), "od": round(lo * n), "do": round(hi * n), "pelny_przeglad": actual,
                     "w_przedziale": round(lo * n) <= actual <= round(hi * n)}
    out["porownanie_z_proba_161"] = {"pozycji_proby_poza_filtrem": sum(map(len, cls.values())), **cmp}
    # Te same pozycje oceniane dwa razy: w próbie 161 i w pełnym przeglądzie.
    both = [v for v in old if v["id"] in fin]
    a = [klasa(v["werdykt"], v["przyczyna"]) in TRUE for v in both]
    b = [fin[v["id"]] in TRUE for v in both]
    z, n, kp = kappa(a, b)
    out["zgodnosc_z_proba_161"] = {"pozycji": n, "zgodne_trafne_falszywe": z, "kappa": kp,
                                  "rozbieznosci": sorted(v["id"] for v, x, y in zip(both, a, b) if x != y)}
    return out


def main_zestaw(items, old):
    old_ids = {v["id"] for v in old}
    by_id = {x["id"]: x for x in items}
    s1rows = load_json(os.path.join(HERE, "proba_regul.json"))
    s2rows = load_json(os.path.join(HERE, "pelny_przeglad.json"))
    s1 = stage1(items, old_ids, s1rows)
    s2 = stage2(items, s2rows, old)
    w = s1["trafne_wazone_po_poprawce"]
    total = {"trafne_pelny_przeglad": s2["trafne"],
             "trafne_w_regulach_szacunek": w["pozycji"], "trafne_w_regulach_od": w["pozycji_od"], "trafne_w_regulach_do": w["pozycji_do"],
             "trafne_w_regulach_z_proby_161": sum(1 for v in old if in_filter(by_id[v["id"]]) and v["werdykt"] in TRUE)}
    sha = sprawdz_sha256_wejscia()
    summary = {"specyfikacja": "S008, etapy 1 i 2", "sha256_wejscia": sha, "watpliwe": len(items), "etap_1": s1, "etap_2": s2, "razem": total}
    with open(os.path.join(HERE, "podsumowanie_pelne.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
        f.write("\n")
    with open(os.path.join(HERE, "reguly_po_probie.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "warstwa", "liczba_regul", "reguly"])
        for x in items:
            keys = [k for k, _, pred in RULES_AFTER if pred(x)]
            if keys:
                w.writerow([x["id"], x["powod"], len(keys), ";".join(keys)])
    write_md(summary, s1rows, s2rows)
    print(f"etap 1: {s1['trafne']['w_probie']}/{s1['proba']} trafnych; etap 2: {s2['rozstrzygnietych']}/{s2['pozycji']} rozstrzygniętych, "
          f"{s2['trafne']} trafnych; kontrola {s2['kontrola']['zgodne_trafne_falszywe']}/{s2['kontrola']['pozycji']}, "
          f"kappa {s2['kontrola']['kappa_trafne_falszywe']:.2f}")
    return 0


def dec(v):
    return f"{v:.2f}".replace(".", ",")


def write_md(s, s1rows, s2rows):
    e1, e2 = s["etap_1"], s["etap_2"]
    t1, w1, wf, k = e1["trafne"], e1["trafne_wazone"], e1["trafne_wazone_po_poprawce"], e2["kontrola"]
    L = ["# S008 — świeża próba reguł i pełny przegląd wątpliwych martwych odesłań", "",
         "Plik generowany przez `pelny_przeglad.py zestaw` z [proba_regul.json](proba_regul.json) i [pelny_przeglad.json](pelny_przeglad.json). "
         "Specyfikacja: [S008](../../../specs/S008-przeglad-watpliwych-odeslan.md), sekcja 9, etapy 1 i 2. Ocena AI, bez przeglądu prawnika. "
         "Lista trafnych w przepisach merytorycznych z dowodami: [trafne_merytoryczne.md](trafne_merytoryczne.md).", "",
         "## Etap 1: świeża próba pozycji objętych regułami", "",
         f"Próba {e1['proba']} pozycji spoza próby 161, po {PER_RULE} na regułę (warstwa = pierwsza reguła z listy, która obejmuje pozycję), "
         f"ziarno {e1['ziarno']}. Trafne: **{t1['w_probie']} z {t1['z']}** ({proc(t1['udzial'])}, przedział Wilsona {proc(t1['od'])}–{proc(t1['do'])}). "
         f"Szacunek warstwowy dla {liczba(w1['populacja'])} pozycji objętych regułami poza próbą 161: {liczba(w1['pozycji'])} trafnych "
         f"({liczba(w1['pozycji_od'])}–{liczba(w1['pozycji_do'])}). "
         f"Filtr po poprawce reguły 7: {liczba(e1['filtr_po_probie']['pozycji'])} pozycji, w próbie {wf['trafne_w_probie']} trafnych z {wf['w_probie']}; "
         f"górna granica dla {liczba(wf['populacja'])} pozycji filtra spoza próby 161: {proc(wf['do'])}, czyli do {liczba(wf['pozycji_do'])} "
         f"(przy zerze trafnych efektywna liczebność z efektu schematu Kisha).", "",
         "| Reguła | Pozycji objętych | Trafionych w próbie | Trafne | Trafne: przedział (pozycji) |", "| --- | ---: | ---: | ---: | ---: |"]
    for r in e1["reguly"]:
        L.append(f"| {r['opis']} | {liczba(r['pozycji'])} | {r['trafionych_w_probie']} | {r['trafne_w_probie']} | "
                 f"{proc(r['przedzial_od'])}–{proc(r['przedzial_do'])} ({liczba(r['przedzial_pozycji_od'])}–{liczba(r['przedzial_pozycji_do'])}) |")
    L += ["", "Pozycja objęta kilkoma regułami liczy się w każdej z nich.", ""]
    hits = [r for r in s1rows if r["werdykt"] in TRUE]
    if hits:
        L += ["| ID | Werdykt | Źródło → cel | Uzasadnienie |", "| --- | --- | --- | --- |"]
        L += [f"| [{r['id']}]({r['eli']['tekst_zrodla']}) | {r['werdykt']} | {esc(r['zrodlo'])} → {esc(r['cel'])} | {esc(r['uzasadnienie'])} |" for r in hits]
        L.append("")
    n = e2["pozycji"]
    L += ["## Etap 2: pełny przegląd pozycji poza filtrem", "",
          f"Rozstrzygnięte: **{liczba(e2['rozstrzygnietych'])} z {liczba(n)}** pozycji. Trafne: **{liczba(e2['trafne'])}**.", "",
          "| Wynik | Pozycji | Udział |", "| --- | ---: | ---: |"]
    cl = e2["klasy"]
    names = [("trafne_merytoryczne", "trafne, przepis merytoryczny"), ("trafne_przejsciowe", "trafne, przepis przejściowy, końcowy lub o wejściu w życie")]
    names += [(c, "fałszywy alarm: " + CAUSE_LABEL[c]) for c in CAUSES]
    for key, label in names:
        L.append(f"| {label} | {liczba(cl.get(key, 0))} | {proc(cl.get(key, 0) / n)} |")
    fa = sum(cl.get(c, 0) for c in CAUSES)
    L += [f"| **fałszywe alarmy razem** | **{liczba(fa)}** | {proc(fa / n)} |", "",
          f"Trafne w przepisach merytorycznych pochodzą z {e2['ustaw_z_trafnymi_merytorycznymi']} ustaw.", "",
          "### Warstwy", "", "| Warstwa | Pozycji | Trafne | Merytoryczne | Przejściowe |", "| --- | ---: | ---: | ---: | ---: |"]
    for r in e2["warstwy"]:
        L.append(f"| {r['warstwa']} | {liczba(r['pozycji'])} | {r['trafne']} | {r['klasy'].get('trafne_merytoryczne', 0)} | {r['klasy'].get('trafne_przejsciowe', 0)} |")
    c = e2["porownanie_z_proba_161"]
    zz = e2["zgodnosc_z_proba_161"]
    L += ["", "### Porównanie z szacunkiem z próby 161", "",
          f"Pozycje próby 161 leżące poza filtrem oceniono w pełnym przeglądzie drugi raz, bez wglądu w ich werdykty z próby: "
          f"{zz['zgodne_trafne_falszywe']} z {zz['pozycji']} zgodnych (trafne / fałszywy alarm), kappa {dec(zz['kappa'])}"
          f"{'; rozbieżne: ' + ', '.join(zz['rozbieznosci']) if zz['rozbieznosci'] else ''}.", "",
          f"Szacunek warstwowy z {c['pozycji_proby_poza_filtrem']} pozycji próby 161 leżących poza filtrem, przeniesiony na {liczba(n)} pozycji:", "",
          "| Wynik | Szacunek z próby (przedział) | Pełny przegląd | W przedziale |", "| --- | ---: | ---: | --- |"]
    for key in ("trafne", "trafne_merytoryczne", "trafne_przejsciowe"):
        r = c[key]
        L.append(f"| {key} | {liczba(r['szacunek_z_proby_161'])} ({liczba(r['od'])}–{liczba(r['do'])}) | {liczba(r['pelny_przeglad'])} | {'tak' if r['w_przedziale'] else 'nie'} |")
    L += ["", "### Kontrola ślepa", "",
          f"Druga ocena, w osobnej sesji i bez wglądu w pierwszą, na {k['pozycji']} pozycjach (ok. 5% każdej z {k['partii']} partii, ziarno {k['ziarno']}). "
          f"Trafne / fałszywy alarm: {k['zgodne_trafne_falszywe']} z {k['pozycji']} zgodnych, kappa Cohena {dec(k['kappa_trafne_falszywe'])}; "
          f"trzy klasy (merytoryczne / przejściowe / fałszywy alarm): {k['zgodne_3_klasy']} zgodnych, kappa {dec(k['kappa_3_klasy'])}; "
          f"przyczyna zgodna w {k['przyczyna_zgodna_przy_obu_falszywych']} z {k['obie_falszywe']} pozycji uznanych w obu ocenach za fałszywe. "
          f"Rozbieżności sprawdzone ponownie w tekście ELI; werdykty poprawione po kontroli: {', '.join(i for i in e2['korekty'] if i in k['rozbieznosci']) or 'brak'}. "
          f"Poza kontrolą poprawione dla spójności między partiami: {', '.join(i for i in e2['korekty'] if i not in k['rozbieznosci']) or 'brak'} "
          f"(odesłanie „w brzmieniu nadanym niniejszą ustawą” w przepisie przejściowym liczone jak w pozostałych partiach: trafne przejściowe). "
          f"Kappa liczona na ocenie głównej sprzed poprawek.", "",
          "### Trafne w przepisach przejściowych, końcowych i o wejściu w życie", "",
          "| ID | Źródło → cel | Uzasadnienie |", "| --- | --- | --- |"]
    L += [f"| [{r['id']}]({r['eli']['tekst_zrodla']}) | {esc(r['zrodlo'])} → {esc(r['cel'])} | {esc(r['uzasadnienie'])} |"
          for r in s2rows if r["werdykt"] == "trafne_przejsciowe"]
    with open(os.path.join(HERE, "pelny_przeglad.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")

    M = ["# S008 — trafne martwe odesłania w przepisach merytorycznych", "",
         "Plik generowany przez `pelny_przeglad.py zestaw`. Pozycje z pełnego przeglądu (etap 2) i świeżej próby reguł (etap 1), według aktu źródłowego. "
         "Dowód to cytat z tekstu z API ELI; link przy ID prowadzi do tego tekstu. Ocena AI, bez przeglądu prawnika.", ""]
    rows = sorted((r for r in s2rows + s1rows if r["werdykt"] == "trafne_merytoryczne"), key=lambda r: (r["zrodlo"].split(" ")[0], r["id"]))
    act = None
    for r in rows:
        a = r["zrodlo"].split(" ")[0]
        if a != act:
            act = a
            M += ["", f"## {a}", "", "| ID | Źródło → cel | Cytat | Uzasadnienie | Dowód |", "| --- | --- | --- | --- | --- |"]
        M.append(f"| [{r['id']}]({r['eli']['tekst_zrodla']}) | {esc(r['zrodlo'])} → [{esc(r['cel'])}]({r['eli']['tekst_celu']}) | {esc(r['cytat'])} | "
                 f"{esc(r['uzasadnienie'])} | {esc(r['dowod'])} |")
    M.insert(4, f"Razem: {len(rows)} pozycji w {len({r['zrodlo'].split(' ')[0] for r in rows})} ustawach.")
    with open(os.path.join(HERE, "trafne_merytoryczne.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(M) + "\n")


if __name__ == "__main__":
    assert kappa([1, 1, 0, 0], [1, 0, 0, 0])[2] == 0.5
    if len(sys.argv) != 2 or sys.argv[1] not in ("proba-regul", "zestaw"):
        sys.exit(__doc__)
    items = load_json(SRC)["watpliwe"]
    old = load_json(os.path.join(HERE, "rozstrzygniecia.json"))
    if sys.argv[1] == "proba-regul":
        sys.exit(main_proba_regul(items, {v["id"] for v in old}))
    sys.exit(main_zestaw(items, old))
