"""Wczytywanie korpusu: JSON 1.0 z `korpus/akty/` albo Markdown z `dane/` w zastępstwie.

Każdy akt zamieniamy na listę jednostek z bezwzględnym zakresem znaków w pliku
Markdown (offsety w punktach kodowych) i indeks jednostek po adresie.
"""

import csv
import hashlib
import json
import os
import re
import sys

# lean/generator/odeslania/korpus.py: KATALOG_GRAFU = lean/, REPO = katalog główny repozytorium
KATALOG_GRAFU = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REPO = os.path.dirname(KATALOG_GRAFU)

# Poziomy adresu: art (0) > ust/par (1) > pkt (2) > lit (3) > tiret (4) > podtiret (5).
POZIOM = {"art": 0, "ust": 1, "par": 1, "pkt": 2, "lit": 3, "tiret": 4, "podtiret": 5}
JEDNOSTKI_TRESCI = set(POZIOM)

_ROZNE_KOLIZJI = re.compile(r"~\d+$")


def wczytaj_csv(repo=REPO):
    with open(os.path.join(repo, "dane", "indeks.csv"), encoding="utf-8", newline="") as f:
        return {w["eli"]: w for w in csv.DictReader(f)}


def wczytaj_indeks_json(repo=REPO):
    # indeks aktów z poprzedniego projektu (te same dane), zob. specs/S004
    sciezka = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "korpus", "index.json")
    if not os.path.exists(sciezka):
        return None
    with open(sciezka, encoding="utf-8") as f:
        return json.load(f)


def odcisk_pliku(sciezka):
    h = hashlib.sha256()
    with open(sciezka, "rb") as f:
        for blok in iter(lambda: f.read(1 << 20), b""):
            h.update(blok)
    return h.hexdigest()


class Akt:
    """Jeden akt: metadane, tekst Markdown i spłaszczone jednostki z offsetami."""

    def __init__(self, dokument, wiersz_csv, zrodlo_rekordu, plik_korpusu=None):
        self.meta = dokument["akt"]
        self.id = self.meta["id"]
        self.adres_du = self.meta["adres_du"]
        self.wiersz = wiersz_csv or {}
        self.zrodlo_rekordu = zrodlo_rekordu
        self.plik_korpusu = plik_korpusu
        self.plik_md = self.meta.get("plik_zrodlowy") or self.wiersz.get("plik")
        self.jednostki = []  # rekordy w kolejności źródła
        self.po_id = {}
        self.po_kluczu = {}  # klucz ścieżki bez prefiksu aktu i bez ~n -> [rekord]
        self.dzieci = {}  # klucz rodzica ("" = akt) -> [klucze dzieci w kolejności]
        czesci = []
        offset = 0
        for el in dokument["tresc"]:
            if isinstance(el, str):
                czesci.append(el)
                offset += len(el)
                continue
            self._dodaj(el, offset, None, 0)
            czesci.append(el["tekst"])
            offset += len(el["tekst"])
        self.tekst = "".join(czesci)
        self._nowe_linie = [i for i, z in enumerate(self.tekst) if z == "\n"]

    # -- budowa indeksu ---------------------------------------------------
    def _dodaj(self, j, start, rodzic, glebokosc):
        klucz = self.klucz(j["id"])
        rek = {
            "id": j["id"],
            "typ": j["typ"],
            "oznaczenie": j["oznaczenie"],
            "status": j["status"],
            "tekst": j["tekst"],
            "od": start,
            "do": start + len(j["tekst"]),
            "rodzic": rodzic,
            "klucz": klucz,
            "dzieci": [],  # (od_wzgl, do_wzgl, rekord)
            "kolejnosc": len(self.jednostki),
        }
        self.jednostki.append(rek)
        self.po_id[j["id"]] = rek
        if klucz is not None:
            self.po_kluczu.setdefault(klucz, []).append(rek)
            rodzic_klucz = klucz.rsplit(".", 1)[0] if "." in klucz else ""
            lista = self.dzieci.setdefault(rodzic_klucz, [])
            if klucz not in lista:
                lista.append(klucz)
        for d in j["dzieci"]:
            z = d["zakres"]
            dziecko = self._dodaj(d["jednostka"], start + z["od"], rek, glebokosc + 1)
            rek["dzieci"].append((z["od"], z["do"], dziecko))
        return rek

    def klucz(self, id_jednostki):
        """`du_1991_350.art_2.ust_1` -> `art_2.ust_1`; jednostki organizacyjne pomijamy."""
        czesci = id_jednostki.split(".")[1:]
        wynik = []
        for c in czesci:
            typ = c.split("_", 1)[0]
            if typ in POZIOM or typ in ("zal", "zd"):
                wynik.append(_ROZNE_KOLIZJI.sub("", c))
            else:
                # rozdział, dział itp. nie wchodzą do adresu jednostki
                continue
        return ".".join(wynik) if wynik else None

    # -- pomocnicze -------------------------------------------------------
    def linia(self, offset):
        import bisect

        return bisect.bisect_left(self._nowe_linie, offset) + 1

    def link_md(self, offset):
        return "%s#L%d" % (self.plik_md, self.linia(offset))

    def link_eli(self):
        rok, poz = self.adres_du.split("/")[1:]
        return "https://eli.gov.pl/eli/DU/%s/%s/ogl" % (rok, poz)

    def znajdz(self, klucz):
        return self.po_kluczu.get(klucz, [])


def adres_czytelny(klucz):
    """`art_2.ust_1.pkt_1` -> `art. 2 ust. 1 pkt 1`."""
    if not klucz:
        return None
    nazwy = {"art": "art.", "ust": "ust.", "par": "§", "pkt": "pkt", "lit": "lit.",
             "tiret": "tiret", "podtiret": "podtiret", "zal": "zał.", "zd": "zd."}
    out = []
    for seg in klucz.split("."):
        typ, _, ozn = seg.partition("_")
        ozn = re.sub(r"\^(\d+)", r"[\1]", ozn)
        out.append("%s %s" % (nazwy.get(typ, typ), ozn))
    return " ".join(out)


def link_html(adres_du, klucz):
    """Adres jednostki w API ELI (niezweryfikowany wydaniowo, zob. SPEC.md)."""
    mapa = {"art": "art", "ust": "ustep", "par": "para", "pkt": "punkt", "lit": "litera"}
    czesci = []
    for seg in (klucz or "").split("."):
        typ, _, ozn = seg.partition("_")
        if typ not in mapa or "^" in ozn:
            break
        czesci.append("%s=%s" % (mapa[typ], ozn))
    if not czesci:
        return None
    return "https://api.sejm.gov.pl/eli/acts/%s/text.html/%s" % (adres_du, "/".join(czesci))


def _zbuduj_z_md(repo, wiersz):
    generator = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if generator not in sys.path:
        sys.path.insert(0, generator)
    from nomystria.korpus.budowa import zbuduj_akt  # noqa: WPS433 (import leniwy)

    dokument, _bajty, _wynik, _kolizje = zbuduj_akt(repo, wiersz)
    return dokument


def iteruj_akty(repo=REPO, zrodlo="auto", tylko=None):
    """Zwraca kolejne obiekty `Akt` w kolejności `dane/indeks.csv`.

    zrodlo: `json` (tylko korpus JSON), `md` (zawsze parser Markdown),
    `auto` (JSON, a przy braku pliku Markdown).
    """
    csv_ = wczytaj_csv(repo)
    indeks = wczytaj_indeks_json(repo)
    pliki_json = {}
    if indeks:
        for a in indeks["akty"]:
            pliki_json[a["adres_du"]] = a["plik_korpusu"]
    for eli, wiersz in csv_.items():
        if tylko and eli not in tylko:
            continue
        plik = pliki_json.get(eli)
        sciezka = os.path.join(repo, plik) if plik else None
        if zrodlo != "md" and sciezka and os.path.exists(sciezka):
            with open(sciezka, encoding="utf-8") as f:
                dokument = json.load(f)
            yield Akt(dokument, wiersz, "json", plik)
        elif zrodlo == "json":
            raise FileNotFoundError("Brak pliku korpusu JSON dla %s (użyj --zrodlo auto albo md)" % eli)
        else:
            yield Akt(_zbuduj_z_md(repo, wiersz), wiersz, "markdown", None)
