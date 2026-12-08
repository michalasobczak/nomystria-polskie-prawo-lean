"""Potok: korpus -> edges.jsonl, nodes.json, statystyki.json.

Uruchomienie z katalogu `graf-odeslan/`:

    python3 -m odeslania potok [--zrodlo auto|json|md] [--akt DU/1991/350 ...] [--wyjscie wyniki]
"""

import bisect
import collections
import json
import os
import time

from . import WERSJA
from .akty import Katalog
from .ekstrakcja import EkstraktorAktu
from .korpus import KATALOG_GRAFU, REPO, adres_czytelny, iteruj_akty, odcisk_pliku, wczytaj_csv
from .resolver import Resolver

TYPY = ("wewnetrzna", "zewnetrzna", "nowelizujaca")
STATUSY = ("istnieje", "uchylona", "pominieta", "nie_istnieje", "spoza_korpusu", "nierozstrzygniete")


def zbuduj_indeks(repo, zrodlo, log=print):
    """Przebieg 0: indeks jednostek wszystkich aktów i katalog tytułów."""
    resolver = Resolver(repo)
    meta = {}
    akty_info = {}
    for akt in iteruj_akty(repo, zrodlo):
        resolver.dodaj(akt)
        meta[akt.adres_du] = akt.meta
        akty_info[akt.adres_du] = {
            "id": akt.id,
            "plik_md": akt.plik_md,
            "plik_korpusu": akt.plik_korpusu,
            "zrodlo_rekordu": akt.zrodlo_rekordu,
            "liczba_jednostek": sum(1 for j in akt.jednostki if j["typ"] != "zd"),
        }
    katalog = Katalog(wczytaj_csv(repo), meta)
    log("indeks: %d aktów" % len(resolver.akty))
    return resolver, katalog, meta, akty_info


def uruchom(repo=REPO, zrodlo="auto", tylko=None, wyjscie=None, log=print):
    t0 = time.time()
    wyjscie = wyjscie or os.path.join(KATALOG_GRAFU, "wyniki")
    os.makedirs(wyjscie, exist_ok=True)
    resolver, katalog, meta, akty_info = zbuduj_indeks(repo, zrodlo, log)
    csv_ = wczytaj_csv(repo)
    licznik_wyst = [0]
    licznik_kraw = 0
    stat = collections.Counter()
    po_typie_statusie = collections.Counter()
    rozstrzygniecia = collections.Counter()
    pewnosc = collections.Counter()
    operacje = collections.Counter()
    powody = collections.Counter()
    wyjscia = collections.Counter()
    wejscia = collections.Counter()
    miedzy_aktami = collections.Counter()
    jednostki = {}
    jednostek_skanowanych = 0
    sciezka_kraw = os.path.join(wyjscie, "edges.jsonl")
    with open(sciezka_kraw, "w", encoding="utf-8") as f:
        for akt in iteruj_akty(repo, zrodlo, tylko):
            ex = EkstraktorAktu(akt, katalog, resolver, licznik_wyst)
            krawedzie = ex.uruchom()
            jednostek_skanowanych += sum(1 for j in akt.jednostki if j["typ"] in ("art", "ust", "par", "pkt", "lit", "tiret", "podtiret") and j["status"] == "obecna")
            for e in krawedzie:
                licznik_kraw += 1
                e["id"] = "e%07d" % licznik_kraw
                f.write(json.dumps(e, ensure_ascii=False, sort_keys=False) + "\n")
                typ, st = e["typ"], e["status"]
                stat[typ] += 1
                po_typie_statusie[(typ, st)] += 1
                rozstrzygniecia[e["rozstrzygniecie"]] += 1
                pewnosc[e["pewnosc"]] += 1
                powody[(typ, st, e.get("powod"))] += 1
                if e.get("nowelizacja"):
                    operacje[(e["nowelizacja"]["rola"], e["nowelizacja"]["operacja"])] += 1
                zr = e["zrodlo"]["akt"]
                cel = e["cel"]["akt"]
                wyjscia[zr] += 1
                if cel:
                    wejscia[cel] += 1
                if typ == "zewnetrzna" and cel:
                    miedzy_aktami[(zr, cel)] += 1
                jednostki.setdefault(e["zrodlo"]["jednostka"], {"akt": zr, "adres": e["zrodlo"]["adres"], "status": "istnieje"})
                if e["cel"]["jednostka"]:
                    jednostki.setdefault(e["cel"]["jednostka"], {"akt": cel, "adres": e["cel"]["adres"], "status": st})
            log("%s: %d krawędzi" % (akt.adres_du, len(krawedzie)))

    # nodes.json
    akty_wezly = []
    for eli, info in akty_info.items():
        w = csv_.get(eli, {})
        rok, poz = eli.split("/")[1:]
        akty_wezly.append({
            "eli": eli,
            "id": info["id"],
            "tytul": meta[eli].get("tytul"),
            "skrot": meta[eli].get("skrot"),
            "brzmienie": meta[eli].get("brzmienie"),
            "data_stanu": meta[eli].get("data_stanu"),
            "zrodlo_rekordu": info["zrodlo_rekordu"],
            "plik_md": info["plik_md"],
            "plik_korpusu": info["plik_korpusu"],
            "link": {
                "eli": "https://eli.gov.pl/eli/DU/%s/%s/ogl" % (rok, poz),
                "isap": w.get("isap") or None,
                "pdf": w.get("zrodlo_pdf") or None,
            },
            "liczba_jednostek": info["liczba_jednostek"],
            "krawedzie_wychodzace": wyjscia.get(eli, 0),
            "krawedzie_wchodzace": wejscia.get(eli, 0),
        })
    wezly = {
        "wersja": WERSJA,
        "opis": "Węzły grafu odesłań: akty korpusu i jednostki występujące w krawędziach (źródła i cele).",
        "akty": akty_wezly,
        "jednostki": dict(sorted(jednostki.items())),
    }
    with open(os.path.join(wyjscie, "nodes.json"), "w", encoding="utf-8") as f:
        json.dump(wezly, f, ensure_ascii=False, indent=None, separators=(",", ":"))
        f.write("\n")

    indeks_json = os.path.join(repo, "korpus", "index.json")
    statystyki = {
        "wersja": WERSJA,
        "wejscie": {
            "zrodlo": zrodlo,
            "akty": len(akty_info),
            "akty_skanowane": len(tylko) if tylko else len(akty_info),
            "zrodla_rekordow": dict(collections.Counter(i["zrodlo_rekordu"] for i in akty_info.values())),
            "odcisk_indeksu_korpusu_sha256": odcisk_pliku(indeks_json) if os.path.exists(indeks_json) else None,
            "odcisk_indeksu_csv_sha256": odcisk_pliku(os.path.join(repo, "dane", "indeks.csv")),
        },
        "jednostki_skanowane": jednostek_skanowanych,
        "krawedzie": licznik_kraw,
        "wystapienia": licznik_wyst[0],
        "po_typie": {t: stat.get(t, 0) for t in TYPY},
        "po_typie_i_statusie": {t: {s: po_typie_statusie.get((t, s), 0) for s in STATUSY} for t in TYPY},
        "normatywne_bez_nowelizujacych": {
            s: po_typie_statusie.get(("wewnetrzna", s), 0) + po_typie_statusie.get(("zewnetrzna", s), 0) for s in STATUSY
        },
        "rozstrzygniecie": dict(rozstrzygniecia.most_common()),
        "pewnosc": dict(pewnosc.most_common()),
        "powody": [{"typ": t, "status": s, "powod": p, "liczba": n} for (t, s, p), n in powody.most_common()],
        "nowelizacje": [{"rola": r, "operacja": o, "liczba": n} for (r, o), n in operacje.most_common()],
        "najwiecej_wychodzacych": [{"eli": e, "liczba": n} for e, n in wyjscia.most_common(20)],
        "najwiecej_wchodzacych": [{"eli": e, "liczba": n} for e, n in wejscia.most_common(20)],
        "pary_aktow_zewnetrzne": len(miedzy_aktami),
        "najczestsze_pary_aktow": [{"z": a, "do": b, "liczba": n} for (a, b), n in miedzy_aktami.most_common(20)],
    }
    with open(os.path.join(wyjscie, "statystyki.json"), "w", encoding="utf-8") as f:
        json.dump(statystyki, f, ensure_ascii=False, indent=1)
        f.write("\n")
    log("gotowe: %d krawędzi, %d wystąpień, %.1f s -> %s" % (licznik_kraw, licznik_wyst[0], time.time() - t0, wyjscie))
    return statystyki


def sprawdz(repo=REPO, krawedzie=None, log=print):
    """Bramka G3/G4: każdy cytat równa się wycinkowi pliku Markdown, typy i statusy z dozwolonego zbioru."""
    krawedzie = krawedzie or os.path.join(KATALOG_GRAFU, "wyniki", "edges.jsonl")
    teksty = {}
    bledy = 0
    n = 0
    with open(krawedzie, encoding="utf-8") as f:
        for linia in f:
            e = json.loads(linia)
            n += 1
            plik = e["link"]["md"].split("#", 1)[0]
            if plik not in teksty:
                with open(os.path.join(repo, plik), encoding="utf-8") as g:
                    tt = g.read()
                teksty[plik] = (tt, [i for i, z in enumerate(tt) if z == "\n"])
            t, nowe_linie = teksty[plik]
            problemy = []
            if t[e["offset"]["od"]:e["offset"]["do"]] != e["cytat"]:
                problemy.append("cytat")
            if e["linia"] != bisect.bisect_left(nowe_linie, e["offset"]["od"]) + 1:
                problemy.append("linia")
            if e["typ"] not in TYPY:
                problemy.append("typ")
            if e["status"] not in STATUSY:
                problemy.append("status")
            if (e["typ"] == "nowelizujaca") != ("nowelizacja" in e):
                problemy.append("nowelizacja")
            if problemy:
                bledy += 1
                if bledy <= 20:
                    log("BŁĄD %s: %s" % (e["id"], ", ".join(problemy)))
    log("sprawdzono %d krawędzi, błędów: %d" % (n, bledy))
    return bledy


__all__ = ["uruchom", "zbuduj_indeks", "adres_czytelny"]
