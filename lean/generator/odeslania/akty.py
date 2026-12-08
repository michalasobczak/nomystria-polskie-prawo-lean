"""Katalog aktów korpusu: daty, tytuły, nazwy kodeksów, publikacje i aliasy.

Służy do rozpoznania kwalifikatora aktu w odesłaniu („ustawy z dnia …”,
„Kodeksu cywilnego”, „ustawy o rachunkowości”, „(Dz. U. z 2026 r. poz. 151)”).
"""

import re
import unicodedata

MIESIACE = {
    "stycznia": 1, "lutego": 2, "marca": 3, "kwietnia": 4, "maja": 5, "czerwca": 6,
    "lipca": 7, "sierpnia": 8, "września": 9, "października": 10, "listopada": 11, "grudnia": 12,
}
RE_MIESIAC = "|".join(MIESIACE)

# Głowa nazwy aktu -> (dopełniacz, miejscownik).
GLOWY = {
    "kodeks": ("kodeksu", "kodeksie"),
    "prawo": ("prawa", "prawie"),
    "ordynacja": ("ordynacji", "ordynacji"),
    "karta": ("karty", "karcie"),
}
PRZYM_M = ("ny", "wy", "ki", "czy", "gi", "ły", "ty")
PRZYM_Z = ("na", "wa", "ka", "cza", "ga", "ła", "ta")
PRZYM_N = ("ne", "we", "kie", "cze", "gie", "łe", "te")


def normalizuj(tekst):
    """Kopia do dopasowania: małe litery, jedna spacja, jednolite myślniki i cudzysłowy."""
    t = unicodedata.normalize("NFC", tekst)
    t = re.sub(r"[‐‑‒–—−]", "-", t)
    t = re.sub(r"\s+", " ", t)
    return t.strip().lower()


def _odmien_przymiotnik(slowo, przypadek):
    if slowo.endswith(PRZYM_M):
        rdzen = slowo[:-1]
        if slowo.endswith(("ki", "gi")):
            return rdzen + ("iego" if przypadek == "d" else "im")
        return rdzen + ("ego" if przypadek == "d" else "ym")
    if slowo.endswith(PRZYM_Z):
        return slowo[:-1] + "ej"
    if slowo.endswith(PRZYM_N):
        rdzen = slowo[:-1]
        if slowo.endswith(("kie", "gie")):
            rdzen = slowo[:-2]
            return rdzen + ("iego" if przypadek == "d" else "im")
        return rdzen + ("ego" if przypadek == "d" else "ym")
    return None


def odmiany_nazwy(nazwa):
    """„Kodeks cywilny” -> {mianownik, dopełniacz, miejscownik} (znormalizowane).

    Odmieniamy głowę i bezpośrednio następujące przymiotniki (także po „i”).
    Dalsze wyrazy (np. „postępowania cywilnego”) są już w dopełniaczu.
    """
    slowa = normalizuj(nazwa).rstrip(".").split(" ")
    if not slowa or slowa[0] not in GLOWY:
        return {normalizuj(nazwa).rstrip(".")}
    wynik = {" ".join(slowa)}
    for przyp, idx in (("d", 0), ("m", 1)):
        out = [GLOWY[slowa[0]][idx]]
        odmieniaj = True
        for s in slowa[1:]:
            if odmieniaj and s == "i":
                out.append(s)
                continue
            f = _odmien_przymiotnik(s, przyp) if odmieniaj else None
            if f is None:
                odmieniaj = False
                out.append(s)
            else:
                out.append(f)
        wynik.add(" ".join(out))
    return wynik


RE_TYTUL = re.compile(
    r"^(?:Ustawa|Konstytucja Rzeczypospolitej Polskiej)\s+z\s+dnia\s+(?:\d{1,2}\s+\w+\s+)?\d{1,2}\s+(\w+)\s+(\d{4})\s*r\.?\s*(.*)$",
    re.S,
)


class Katalog:
    def __init__(self, wiersze_csv, meta_aktow):
        """wiersze_csv: eli -> wiersz CSV; meta_aktow: eli -> metadane `akt` (id, tytul, skrot)."""
        self.akty = {}
        self.po_dacie = {}  # "RRRR-MM-DD" -> [eli]
        self.po_publikacji = {}  # "DU/rok/poz" -> eli (pierwotna i tekst jednolity)
        self.nazwy = {}  # znormalizowana nazwa (dowolny przypadek) -> eli
        self.tytuly_o = {}  # "o rachunkowości" -> [eli]
        for eli, w in wiersze_csv.items():
            meta = meta_aktow.get(eli, {})
            tytul = w.get("tytul") or meta.get("tytul") or ""
            self.akty[eli] = {"eli": eli, "tytul": tytul, "id": meta.get("id"), "data": w.get("data_aktu")}
            if w.get("data_aktu"):
                self.po_dacie.setdefault(w["data_aktu"], []).append(eli)
            self.po_publikacji[eli] = eli
            tj = w.get("tekst_jednolity_eli")
            if tj and tj not in self.po_publikacji:
                self.po_publikacji[tj] = eli
            reszta = self.reszta_tytulu(tytul)
            if not reszta:
                continue
            if reszta.startswith("o "):
                self.tytuly_o.setdefault(reszta, []).append(eli)
            elif reszta.split(" ")[0] in GLOWY:
                for n in odmiany_nazwy(reszta):
                    self.nazwy.setdefault(n, eli)
        konst = [e for e, a in self.akty.items() if a["tytul"].startswith("Konstytucja")]
        if konst:
            for n in ("konstytucja", "konstytucji", "konstytucji rzeczypospolitej polskiej",
                      "konstytucja rzeczypospolitej polskiej", "konstytucji rp"):
                self.nazwy[n] = konst[0]
        self._nazwy_dlugosc = sorted(self.nazwy, key=len, reverse=True)
        self._tytuly_dlugosc = sorted(self.tytuly_o, key=len, reverse=True)

    @staticmethod
    def reszta_tytulu(tytul):
        m = RE_TYTUL.match(tytul.strip())
        if not m:
            return None
        reszta = normalizuj(m.group(3)).rstrip(".").strip()
        reszta = re.sub(r"^-\s*", "", reszta)
        return reszta

    def nazwa_na_poczatku(self, tekst_norm):
        """Najdłuższa znana nazwa (kodeks, prawo, ordynacja, konstytucja) na początku tekstu."""
        for n in self._nazwy_dlugosc:
            if tekst_norm.startswith(n) and not _litera(tekst_norm, len(n)):
                return n, self.nazwy[n]
        return None, None

    def tytul_o_na_poczatku(self, tekst_norm):
        """Najdłuższy tytuł „o …” z korpusu na początku tekstu (po słowie „ustawy”)."""
        for t in self._tytuly_dlugosc:
            if tekst_norm.startswith(t) and not _litera(tekst_norm, len(t)):
                return t, self.tytuly_o[t]
        return None, []

    def po_dacie_i_tytule(self, data, tytul_norm):
        """Zwraca (eli|None, kandydaci, sposób)."""
        kandydaci = self.po_dacie.get(data, [])
        if not kandydaci:
            return None, [], "brak_aktu_z_ta_data"
        pasujace = []
        for eli in kandydaci:
            reszta = self.reszta_tytulu(self.akty[eli]["tytul"]) or ""
            if not reszta:
                continue
            # porównujemy pierwsze wyrazy tytułu (odmiana po „o” nie zmienia formy)
            a = reszta.split(" ")[:5]
            b = tytul_norm.split(" ")[: len(a)]
            # interpunkcja po ostatnim wyrazie tytułu („– Prawo farmaceutyczne, spełnia”) nie przerywa zgodności
            b = [x.rstrip(",;:)") for x in b]
            # v2: pełny tytuł na początku, z granicą wyrazu (przecinek po tytule dozwolony)
            pelny = re.match(re.escape(reszta) + r"(?!\w)", tytul_norm) is not None
            if pelny or a == b or (tytul_norm and reszta.startswith(tytul_norm[: max(12, len(tytul_norm) // 2)])):
                pasujace.append(eli)
            elif reszta.split(" ")[0] in GLOWY and tytul_norm in odmiany_nazwy(reszta):
                pasujace.append(eli)
        if len(pasujace) == 1:
            return pasujace[0], kandydaci, "data_i_tytul"
        if len(pasujace) > 1:
            return None, pasujace, "niejednoznaczny_tytul"
        return None, kandydaci, "data_bez_zgodnego_tytulu"


def _litera(tekst, i):
    return i < len(tekst) and (tekst[i].isalnum())


def celex(rodzaj, a, b):
    """Identyfikator CELEX aktu UE z oznaczenia „a/b” (v2).

    Nowy styl (od 2015) i dyrektywy: rok/numer („2019/947”, „93/13/EWG”); stary styl
    rozporządzeń: numer/rok („nr 1305/2013”, „nr 1408/71”). Zwraca None, gdy nie umiemy rozstrzygnąć.
    """
    litera = {"r": "R", "d": "L", "e": "D"}.get(rodzaj[:1].lower())
    if rodzaj.lower().startswith("decyz"):
        litera = "D"
    if not litera:
        return None

    def rok(x):
        if len(x) == 4 and 1950 <= int(x) <= 2035:
            return int(x)
        if len(x) == 2:
            return 1900 + int(x) if int(x) >= 50 else 2000 + int(x)
        return None

    if len(a) == 4 and rok(a):
        r, n = rok(a), b
    elif len(b) == 4 and rok(b):
        r, n = rok(b), a
    elif litera in ("L", "D") and len(a) == 2:
        r, n = rok(a), b
    elif len(b) == 2:
        r, n = rok(b), a
    else:
        return None
    return "CELEX:3%d%s%04d" % (r, litera, int(n))


def data_iso(dzien, miesiac, rok):
    m = MIESIACE.get(miesiac.lower())
    if not m:
        return None
    return "%04d-%02d-%02d" % (int(rok), m, int(dzien))
