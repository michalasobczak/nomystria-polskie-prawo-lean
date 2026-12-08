"""Generator formalizacji strukturalnej ustaw w Lean (S004).

Wejście: `dane/` (parser Markdown), `lean/wyniki/edges.jsonl` (potok odesłań)
i `lean/wyniki/martwe-odeslania.json` (klasyfikacja pewne/wątpliwe).
Wyjście:
  lean/Nomystria/Akty/DU_RRRR_POZ.lean       jednostki aktu jako stałe Lean
  lean/Nomystria/Odeslania/DU_RRRR_POZ.lean  odesłania aktu jako twierdzenia i polecenia #brak
  lean/Nomystria.lean                        moduł główny
  lean/wyniki/lean-statystyki.json, lean/wyniki/duplikaty.md

Uruchomienie (z katalogu lean/generator/):
  python3 -m odeslania potok --zrodlo md --wyjscie ../wyniki
  python3 -m odeslania martwe --krawedzie ../wyniki/edges.jsonl --wyjscie ../wyniki
  python3 generuj_lean.py
  cd .. && lake build
"""

import collections
import json
import os
import shutil
import sys

GENERATOR = os.path.dirname(os.path.abspath(__file__))
LEAN = os.path.dirname(GENERATOR)
sys.path.insert(0, GENERATOR)

from odeslania.korpus import REPO, iteruj_akty  # noqa: E402

WYNIKI = os.path.join(LEAN, "wyniki")
KAT_AKTY = os.path.join(LEAN, "Nomystria", "Akty")
KAT_ODES = os.path.join(LEAN, "Nomystria", "Odeslania")

# Typy jednostek redakcyjnych, które stają się stałymi Lean (bez zdań i załączników).
TYPY = {"art", "ust", "par", "pkt", "lit", "tiret", "podtiret"}
STATUSY = {"obecna": "obecna", "uchylona": "uchylona", "pominieta": "pominieta"}


def modul(eli):
    """`DU/2018/1540` -> `DU_2018_1540`."""
    return eli.replace("/", "_")


def przestrzen(eli):
    """`DU/2018/1540` -> `du_2018_1540` (prefiks identyfikatorów parsera)."""
    return eli.lower().replace("/", "_")


def nazwa(segmenty):
    return ".".join("«%s»" % s for s in segmenty)


def tekst_lean(s, n=None):
    s = (s or "").replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
    if n and len(s) > n:
        s = s[:n] + "…"
    return s


def komentarz(s, n=300):
    s = (s or "").replace("\n", " ").replace("-/", "- /").replace("/-", "/ -")
    if len(s) > n:
        s = s[:n] + "…"
    return s


def jednostki_aktu(akt):
    """Zwraca listę (segmenty, adres, status) w kolejności źródła; duplikaty z sufiksem ~n."""
    wynik, duplikaty, widziane = [], [], collections.Counter()
    for rek in akt.jednostki:
        k = rek["klucz"]
        if not k:
            # jednostka organizacyjna (dział, rozdział, tytuł): stała pod pełnym identyfikatorem parsera
            segs = rek["id"].split(".")[1:]
            if segs and rek["typ"] not in ("zd", "zal") and not any(s.split("_", 1)[0] in TYPY | {"zd", "zal"} for s in segs):
                st = STATUSY.get(rek["status"])
                if st is None:
                    raise ValueError("nieznany status %r w %s %s" % (rek["status"], akt.adres_du, rek["id"]))
                wynik.append((segs, rek["typ"] + " " + (rek["oznaczenie"] or ""), st))
            continue
        segs = k.split(".")
        if any(s.split("_", 1)[0] not in TYPY for s in segs):
            continue
        widziane[k] += 1
        if widziane[k] > 1:
            segs = segs[:-1] + ["%s~%d" % (segs[-1], widziane[k])]
            duplikaty.append((k, widziane[k]))
        st = STATUSY.get(rek["status"])
        if st is None:
            raise ValueError("nieznany status %r w %s %s" % (rek["status"], akt.adres_du, k))
        wynik.append((segs, adres(k), st))
    return wynik, duplikaty


def adres(klucz):
    nazwy = {"art": "art.", "ust": "ust.", "par": "§", "pkt": "pkt", "lit": "lit.", "tiret": "tiret", "podtiret": "podtiret"}
    out = []
    for seg in klucz.split("."):
        typ, _, ozn = seg.partition("_")
        out.append("%s %s" % (nazwy[typ], ozn.replace("^", "^")))
    return " ".join(out)


def pisz_akt(akt, jednostki):
    p = przestrzen(akt.adres_du)
    linie = [
        "-- Wygenerowane przez lean/generator/generuj_lean.py z %s. Nie edytować ręcznie." % akt.plik_md,
        "import Nomystria.Podstawy",
        "open Nomystria",
        "",
        "/-- %s -/" % komentarz(akt.meta.get("tytul") or akt.wiersz.get("tytul"), 500),
        'def «%s».akt : Akt := ⟨"%s", "%s"⟩' % (p, akt.adres_du, tekst_lean(akt.meta.get("tytul") or akt.wiersz.get("tytul"), 300)),
        "",
        "namespace «%s»" % p,
    ]
    for segs, adr, st in jednostki:
        linie.append('def %s : Jednostka := ⟨"%s", .%s⟩' % (nazwa(segs), tekst_lean(adr), st))
    linie += ["", "end «%s»" % p, ""]
    with open(os.path.join(KAT_AKTY, modul(akt.adres_du) + ".lean"), "w", encoding="utf-8") as f:
        f.write("\n".join(linie))


def main():
    for k in (KAT_AKTY, KAT_ODES):
        shutil.rmtree(k, ignore_errors=True)
        os.makedirs(k)

    # 1. Jednostki wszystkich aktów.
    jednostki, statusy, akty, wszystkie_duplikaty = {}, {}, {}, []
    for akt in iteruj_akty(REPO, "md"):
        lista, duplikaty = jednostki_aktu(akt)
        pisz_akt(akt, lista)
        p = przestrzen(akt.adres_du)
        akty[akt.adres_du] = akt.meta.get("tytul") or akt.wiersz.get("tytul")
        for segs, _adr, st in lista:
            statusy[(p, ".".join(segs))] = st
        jednostki[akt.adres_du] = len(lista)
        wszystkie_duplikaty += [(akt.adres_du, k, n) for k, n in duplikaty]
    print("akty: %d, jednostki: %d, duplikaty: %d" % (len(akty), sum(jednostki.values()), len(wszystkie_duplikaty)))

    # 2. Klasyfikacja martwych odesłań z drugiej kontroli.
    with open(os.path.join(WYNIKI, "martwe-odeslania.json"), encoding="utf-8") as f:
        martwe = json.load(f)
    sekcja = {p["id"]: p["sekcja"] for p in martwe["pewne"] + martwe["watpliwe"]}

    # 3. Odesłania.
    licz = collections.Counter()
    brak_celu = []
    po_akcie = collections.defaultdict(list)
    with open(os.path.join(WYNIKI, "edges.jsonl"), encoding="utf-8") as f:
        for linia in f:
            e = json.loads(linia)
            if e["typ"] == "nowelizujaca" or e["w_cytacie"]:
                licz["pominiete_nowelizujace_lub_cytat"] += 1
                continue
            if e["status"] in ("spoza_korpusu", "nierozstrzygniete"):
                licz["pominiete_" + e["status"]] += 1
                continue
            po_akcie[e["zrodlo"]["akt"]].append(e)

    for eli_zr, krawedzie in po_akcie.items():
        importy = {eli_zr} | {e["cel"]["akt"] for e in krawedzie}
        linie = [
            "-- Wygenerowane przez lean/generator/generuj_lean.py z lean/wyniki/edges.jsonl. Nie edytować ręcznie.",
            "import Nomystria.Podstawy",
        ] + ["import Nomystria.Akty.%s" % modul(x) for x in sorted(importy)] + ["open Nomystria", ""]
        for e in krawedzie:
            cel_p = przestrzen(e["cel"]["akt"])
            opis = "%s %s → %s: „%s”" % (eli_zr, e["zrodlo"]["adres"] or "", e["cel"]["adres"] or e["cel"]["akt"], e["cytat"])
            if e["cel"]["jednostka"] is None:
                linie.append("example : Akt := «%s».akt" % cel_p)
                licz["akt_istnieje"] += 1
                continue
            klucz = e["cel"]["jednostka"].split(".", 1)[1]
            segs = klucz.split(".")
            if e["status"] in ("istnieje", "uchylona", "pominieta"):
                oczekiwany = {"istnieje": "obecna", "uchylona": "uchylona", "pominieta": "pominieta"}[e["status"]]
                cel = segs
                if (cel_p, klucz) not in statusy:
                    # status odziedziczony po przodku (np. ustęp uchylonego artykułu)
                    while cel and (cel_p, ".".join(cel)) not in statusy:
                        cel = cel[:-1]
                    licz["status_po_przodku"] += 1
                if not cel:
                    licz["pominiete_brak_celu_w_indeksie"] += 1
                    brak_celu.append(e["id"])
                    continue
                if e["status"] != "istnieje":
                    linie.append("/-- %s [%s] -/" % (komentarz(opis), sekcja.get(e["id"], "poza listą")))
                linie.append("theorem «%s» : «%s».%s.status = .%s := rfl" % (e["id"], cel_p, nazwa(cel), oczekiwany))
                licz["jednostka_" + e["status"]] += 1
                if e["status"] != "istnieje":
                    licz["%s_%s" % (e["status"], sekcja.get(e["id"], "poza_lista"))] += 1
            elif e["status"] == "nie_istnieje":
                linie.append("-- %s: %s [%s]" % (e["id"], komentarz(opis), sekcja.get(e["id"], "poza listą")))
                linie.append("#brak «%s».%s" % (cel_p, nazwa(segs)))
                przodek = segs[:-1]
                while przodek and (cel_p, ".".join(przodek)) not in statusy:
                    przodek = przodek[:-1]
                if przodek:
                    linie.append("example : Jednostka := «%s».%s" % (cel_p, nazwa(przodek)))
                licz["jednostka_nie_istnieje"] += 1
                licz["nie_istnieje_%s" % sekcja.get(e["id"], "poza_lista")] += 1
        with open(os.path.join(KAT_ODES, modul(eli_zr) + ".lean"), "w", encoding="utf-8") as f:
            f.write("\n".join(linie) + "\n")

    # 4. Moduł główny.
    with open(os.path.join(LEAN, "Nomystria.lean"), "w", encoding="utf-8") as f:
        f.write("-- Wygenerowane przez lean/generator/generuj_lean.py. Nie edytować ręcznie.\n")
        f.write("import Nomystria.Podstawy\n")
        for eli in sorted(akty):
            f.write("import Nomystria.Akty.%s\n" % modul(eli))
        for eli in sorted(po_akcie):
            f.write("import Nomystria.Odeslania.%s\n" % modul(eli))

    # 5. Statystyki i duplikaty.
    stat = {
        "akty": len(akty),
        "jednostki": sum(jednostki.values()),
        "duplikaty_numerow": len(wszystkie_duplikaty),
        "akty_z_odeslaniami": len(po_akcie),
        "odeslania_w_lean": sum(len(v) for v in po_akcie.values()),
        "liczniki": dict(sorted(licz.items())),
        "brak_celu_w_indeksie_przyklady": brak_celu[:20],
        "martwe_podsumowanie": martwe["podsumowanie"],
    }
    with open(os.path.join(WYNIKI, "lean-statystyki.json"), "w", encoding="utf-8") as f:
        json.dump(stat, f, ensure_ascii=False, indent=2)
        f.write("\n")
    with open(os.path.join(WYNIKI, "duplikaty.md"), "w", encoding="utf-8") as f:
        f.write("# Zdublowane numery jednostek\n\n")
        f.write("Jednostki, których numer powtarza się w tym samym miejscu aktu (ten sam rodzic). "
                "W Lean druga i kolejne mają sufiks `~n`. Część to artefakty konwersji (np. spłaszczony indeks górny), "
                "część to błędy numeracji w tekście ujednoliconym; każdą pozycję trzeba sprawdzić w PDF-ie.\n\n")
        f.write("| Akt | Tytuł | Jednostka | Wystąpienie |\n| --- | --- | --- | --- |\n")
        for eli, k, n in wszystkie_duplikaty:
            f.write("| %s | %s | %s | %d |\n" % (eli, (akty[eli] or "").replace("|", "\\|")[:120], adres(k), n))
    print(json.dumps(stat, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
