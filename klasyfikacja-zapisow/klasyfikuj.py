"""S010: klasyfikacja leksykalna – polecenia.

    python3 klasyfikacja-zapisow/klasyfikuj.py akt DU/2014/1195     # wynik ścieżek jednego aktu (JSON w wierszach)
    python3 klasyfikacja-zapisow/klasyfikuj.py ocena DU/2014/1195   # porównanie z klasyfikacja-zapisow/wzorzec/DU_2014_1195.csv
    python3 klasyfikacja-zapisow/klasyfikuj.py korpus               # wyniki/korpus.jsonl i wyniki/statystyki.json
    python3 klasyfikacja-zapisow/klasyfikuj.py proba                # 200 ścieżek z korpusu, ziarno z wyniki/ziarno.txt
"""

import collections
import csv
import hashlib
import json
import os
import random
import sys

TU = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TU)

import reguly as R  # noqa: E402
import sciezki as S  # noqa: E402
from reguly import K, N  # noqa: E402

import drzewo  # noqa: E402

WYNIKI = os.path.join(TU, "wyniki")
WZORZEC = os.path.join(TU, "wzorzec")
POZIOM = {"art": "art/ust/§", "ust": "art/ust/§", "par": "art/ust/§",
          "pkt": "pkt/lit/tiret", "lit": "pkt/lit/tiret", "tiret": "pkt/lit/tiret", "podtiret": "pkt/lit/tiret"}


def slownik_korpusu():
    """Formy wyrazów z fragmentów nieuchylonych całego korpusu (jak `kandydaci.wczytaj_fragmenty`)."""
    slownik = collections.Counter()
    for w in drzewo.akty():
        for f in drzewo.fragmenty(w["eli"], drzewo.wczytaj(w)):
            if not f["uchylona"]:
                slownik.update(N.wyrazy(N.oczysc(f["tekst"])))
    return slownik


class Klasyfikator(object):
    def __init__(self):
        self.slownik = slownik_korpusu()
        self.syg = R.wczytaj_sygnaly()
        self.pary = R.D.Pary(self.slownik, self.syg.get("W3", {}).keys())

    def akt(self, w):
        frs = drzewo.fragmenty(w["eli"], drzewo.wczytaj(w))
        for f in frs:
            f["czysty"] = N.polacz_przeniesienia(N.oczysc(f["tekst"]), self.slownik)
            f["toks"] = N.tokeny(f["czysty"])
        zak = list(K.zakonczenia_wyliczen([f for f in frs if not f["uchylona"]]))
        sc = S.sciezki_aktu(frs)
        return R.klasyfikuj_akt(sc, self.pary, self.syg, zak), sc


def wiersz_aktu(eli):
    return next(iter(drzewo.akty(eli)))


# --- ocena -----------------------------------------------------------------------------------

def czytaj_wzorzec(eli):
    with open(os.path.join(WZORZEC, eli.replace("/", "_") + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def skladniki_wzorca(r):
    out = []
    for czesc in (r.get("skladniki") or "").split(" | "):
        if ":" in czesc:
            rola, cytat = czesc.split(":", 1)
            out.append((rola.strip(), cytat.strip()))
    return out


def znajdz(tekst, cytat, slownik):
    for kand in (cytat, N.polacz_przeniesienia(cytat, slownik)):
        i = tekst.find(kand)
        if i >= 0:
            return i, i + len(kand)
    return None


def prf(tp, fp, fn):
    p = tp / (tp + fp) if tp + fp else None
    r = tp / (tp + fn) if tp + fn else None
    f1 = 2 * p * r / (p + r) if p and r else (0.0 if p is not None and r is not None else None)
    return {"tp": tp, "fp": fp, "fn": fn, "precyzja": round(p, 3) if p is not None else None,
            "czulosc": round(r, 3) if r is not None else None, "f1": round(f1, 3) if f1 is not None else None}


def ocena(eli, kl=None):
    kl = kl or Klasyfikator()
    wyn, sc = kl.akt(wiersz_aktu(eli))
    po_adresie = {(w["adres"], w["rola_fragmentu"]): (w, s) for w, s in zip(wyn, sc)}
    wz = czytaj_wzorzec(eli)
    pomylki = collections.Counter()
    typ_glowny = collections.defaultdict(lambda: [0, 0, 0])
    typ_zbior = collections.defaultdict(lambda: [0, 0, 0])
    skl = collections.defaultdict(lambda: [0, 0, 0])
    trafne = pokryte = 0
    bledy = []
    braki_cytatow = 0
    for g in wz:
        w, s = po_adresie[(g["adres"], g["rola_fragmentu"])]
        gt, rt = g["typ"].strip(), w["typ"]
        pomylki[(gt, rt)] += 1
        pokryte += rt != "nieustalony"
        if gt == rt:
            trafne += 1
            typ_glowny[gt][0] += 1
        else:
            typ_glowny[rt][1] += 1
            typ_glowny[gt][2] += 1
            bledy.append({"adres": g["adres"], "wzorzec": gt, "reguly": rt, "dodatkowe": w["typy_dodatkowe"],
                          "tekst": s["czysty"][:160], "uzasadnienie": [(u["regula"], u["fragment"], u["zrodlo"]) for u in w["uzasadnienie"]][:6]})
        gz = {gt} | {x.strip() for x in g["typy_dodatkowe"].split(";") if x.strip()}
        rz = ({rt} | set(w["typy_dodatkowe"])) - {"nieustalony"}
        for t in gz | rz:
            typ_zbior[t][0 if t in gz and t in rz else (1 if t in rz else 2)] += 1
        # składniki: zgodność zakresów tej samej roli (nakładanie się)
        zg = []
        for rola, cytat in skladniki_wzorca(g):
            z = znajdz(s["czysty"], cytat, kl.slownik)
            if z is None:
                braki_cytatow += 1
                continue
            zg.append((rola, z))
        zr = [(x["rola"], (x["start"], x["koniec"])) for x in w["skladniki"]]
        for rola, (a, b) in zg:
            hit = any(r == rola and a < d and c < b for r, (c, d) in zr)
            skl[rola][0 if hit else 2] += 1
        for rola, (c, d) in zr:
            if not any(r == rola and a < d and c < b for r, (a, b) in zg):
                skl[rola][1] += 1
    n = len(wz)
    raport = {
        "eli": eli, "sciezki": n, "pokrycie": round(pokryte / n, 3), "trafnosc_typu": round(trafne / n, 3),
        "typ_glowny": {t: prf(*v) for t, v in sorted(typ_glowny.items())},
        "typ_zbior": {t: prf(*v) for t, v in sorted(typ_zbior.items())},
        "skladniki": {t: prf(*v) for t, v in sorted(skl.items())},
        "pomylki": [[g, r, c] for (g, r), c in sorted(pomylki.items(), key=lambda kv: -kv[1])],
        "cytaty_nieodnalezione": braki_cytatow,
    }
    return raport, bledy


# --- korpus ----------------------------------------------------------------------------------

def korpus():
    kl = Klasyfikator()
    os.makedirs(WYNIKI, exist_ok=True)
    sciezka = os.path.join(WYNIKI, "korpus.jsonl")
    typy = collections.defaultdict(collections.Counter)
    skad = collections.Counter()
    skl = collections.Counter()
    sha = hashlib.sha256()
    n = 0
    with open(sciezka, "w", encoding="utf-8") as out:
        for w in drzewo.akty():
            wyn, _ = kl.akt(w)
            for r in wyn:
                linia = json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n"
                out.write(linia)
                sha.update(linia.encode("utf-8"))
                n += 1
                p = POZIOM.get(r["typ_wezla"], "inne")
                typy[p][r["typ"]] += 1
                typy["razem"][r["typ"]] += 1
                skad[r["skad_typ"] or "brak"] += 1
                for x in r["skladniki"]:
                    skl[x["rola"]] += 1
    stat = {"sciezki": n, "sha256": sha.hexdigest(), "typy": {p: dict(c.most_common()) for p, c in sorted(typy.items())},
            "pokrycie": {p: round(1 - c["nieustalony"] / sum(c.values()), 4) for p, c in sorted(typy.items())},
            "skad_typ": dict(skad.most_common()), "skladniki": dict(skl.most_common())}
    with open(os.path.join(WYNIKI, "statystyki.json"), "w", encoding="utf-8") as f:
        json.dump(stat, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    print(json.dumps({k: stat[k] for k in ("sciezki", "sha256", "pokrycie")}, ensure_ascii=False))


def proba():
    ziarno = int(open(os.path.join(WYNIKI, "ziarno.txt"), encoding="utf-8").read().split()[0])
    wiersze = []
    with open(os.path.join(WYNIKI, "korpus.jsonl"), encoding="utf-8") as f:
        for linia in f:
            r = json.loads(linia)
            if r["typ"] != "uchylony":
                wiersze.append(r)
    los = sorted(random.Random(ziarno).sample(range(len(wiersze)), 200))
    kl_teksty = {}
    sciezka = os.path.join(WYNIKI, "proba_%d.csv" % ziarno)
    akty = {w["eli"]: w for w in drzewo.akty()}
    potrzebne = collections.defaultdict(set)
    for i in los:
        potrzebne[wiersze[i]["eli"]].add((wiersze[i]["adres"], wiersze[i]["rola_fragmentu"]))
    for eli, adresy in potrzebne.items():
        frs = drzewo.fragmenty(eli, drzewo.wczytaj(akty[eli]))
        for s in S.sciezki_aktu(frs):
            if (s["adres"], s["rola"]) in adresy:
                kon = " … ".join(N.oczysc(p["tekst"]) for _, p in s["wprowadzenia"])
                kl_teksty[(eli, s["adres"], s["rola"])] = (kon, N.oczysc(s["tekst"]))
    with open(sciezka, "w", encoding="utf-8", newline="") as f:
        pis = csv.writer(f, lineterminator="\n")
        pis.writerow(["nr", "eli", "adres", "rola_fragmentu", "kontekst", "tekst", "typ", "typy_dodatkowe",
                      "uzasadnienie", "ocena_typu", "uwagi"])
        for k, i in enumerate(los, 1):
            r = wiersze[i]
            kon, tek = kl_teksty[(r["eli"], r["adres"], r["rola_fragmentu"])]
            pis.writerow([k, r["eli"], r["adres"], r["rola_fragmentu"], kon[:300], tek[:600], r["typ"],
                          ";".join(r["typy_dodatkowe"]),
                          " | ".join("%s «%s» (%s)" % (u["regula"], u["fragment"], u["zrodlo"]) for u in r["uzasadnienie"][:4]),
                          "", ""])
    print(sciezka)


if __name__ == "__main__":
    pol = sys.argv[1] if len(sys.argv) > 1 else ""
    if pol == "akt":
        wyn, _ = Klasyfikator().akt(wiersz_aktu(sys.argv[2]))
        for r in wyn:
            print(json.dumps(r, ensure_ascii=False))
    elif pol == "ocena":
        raport, bledy = ocena(sys.argv[2])
        print(json.dumps(raport, ensure_ascii=False, indent=1))
        if "-v" in sys.argv:
            for b in bledy:
                print(json.dumps(b, ensure_ascii=False))
    elif pol == "korpus":
        korpus()
    elif pol == "proba":
        proba()
    else:
        sys.exit(__doc__)
