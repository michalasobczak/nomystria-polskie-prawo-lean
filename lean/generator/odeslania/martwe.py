"""Wynik 1: lista martwych odesłań z drugą, niezależną weryfikacją.

Kandydaci: krawędzie `edges.jsonl` o typie innym niż nowelizująca, poza cytowanym
brzmieniem, ze statusem `uchylona` albo `nie_istnieje` (kontrola 1 = resolver na
drzewie jednostek z parsera Markdown).

Kontrola 2 nie korzysta z `wzorce.py`, `resolver.py` ani z indeksu JSON:
  a) osobny, prostszy parser adresu czyta sam cytat (i adres jednostki źródłowej)
     i sprawdza, czy adres celu wynika z tekstu odesłania;
  b) cel szukamy ponownie w surowym tekście Markdown ustawy docelowej: nagłówki
     „Art. N.” (także 5a, 5¹/5[1], spłaszczone 51, zakresy „Art. 32–44. (uchylone)”),
     dalej ust./§ → pkt → lit. w obrębie bloku rodzica; znaczniki „(uchylony)”;
     przypisy o zmianie oznaczenia (przenumerowanie).
Pozycja jest „pewna”, gdy obie kontrole są zgodne i spełnia kryteria SPEC.md
(jednoznaczny akt i ścieżka, ten sam stan prawny, brak sygnałów OCR/konwersji);
pozostałe trafiają do „wątpliwych” z listą przyczyn.

    python3 -m odeslania martwe     # -> graf-odeslan/martwe-odeslania.json i .md
"""

import collections
import json
import os
import re
import unicodedata

from .korpus import KATALOG_GRAFU, REPO, odcisk_pliku, wczytaj_csv, wczytaj_indeks_json

GORNE = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
RE_GORNY_ZNAK = re.compile(r"([0-9]+[a-z]*)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)")

# --- a) prosty parser adresu (niezależny od wzorce.py) ----------------------------
RE_TOKEN = re.compile(
    r"(?P<slowo>[Aa]rt\.|ust\.|§|pkt|lit\.)\s*"
    r"(?P<wart>[0-9a-z\[\]¹²³⁴⁵⁶⁷⁸⁹]+(?:\s*[–-]\s*[0-9a-z\[\]¹²³⁴⁵⁶⁷⁸⁹]+)?"
    r"(?:\s*(?:,|i|oraz|lub|albo)\s*(?![Aa]rt\.|ust\.|§|pkt|lit\.)[0-9]+[a-z]{0,3}(?:\[\d+\])?(?:\s*[–-]\s*[0-9]+[a-z]{0,3})?(?=[\s,;.)]|$))*)"
)
RE_GOLY_ART = re.compile(r"(?:,|\si|\soraz|\slub)\s+(\d+[a-z]{0,4})\s+(?=ust\.|§)")
POZIOM = {"art": "art", "ust.": "ust", "§": "par", "pkt": "pkt", "lit.": "lit"}
RE_KWALIFIKATOR = re.compile(
    r"ustaw\w*\s+(?:z\s+dnia|o\s|[-–—]|zmienian|uchylan|wymienion|,\s*o\s+któr)|[Kk]odeks\w*|Konstytucj\w*|Ordynacj\w+|"
    r"Prawa?\s+[a-ząćęłńóśźż]|rozporządze\w+|dyrektyw\w+|umow\w+\s+międzynarod|[Kk]onwencj\w+|traktat\w*|"
    r"przepis\w*\s+o\s|ustawy\s+[a-ząćęłńóśźż]+\w*nej\b|przepis\w*\s+(?!niniejsz|tej\b|tego\b)[a-ząćęłńóśźż]+(?:ych|ego)\b|[Uu]mow\w+\s+[A-Z]"
)
RE_CZAS = re.compile(
    r"w\s+brzmieniu\s+(?:dotychczasow|obowiązując|sprzed|nadanym|z\s+dnia)|dotychczasow\w*\s+przepis|"
    r"przed\s+dniem\s+wejścia\s+w\s+życie|przepis\w*\s+dotychczasow|stosuje\s+się\s+przepisy\s+dotychczasowe|"
    r"w\s+brzmieniu\s+obowiązującym\s+(?:przed|do|w\s+dniu)"
)
RE_TYTUL_ZMIENIAJACY = re.compile(r"^(?:Ustawa\s+z\s+dnia\s+.*?\s+r\.\s+)?(?:o\s+zmianie|–?\s*Przepisy\s+wprowadzające|Przepisy\s+wprowadzające|o\s+wprowadzeniu|o\s+wejściu\s+w\s+życie)", re.I)


def norm_wart(w):
    """`5¹` -> `5[1]`; `5^1` -> `5[1]`."""
    w = RE_GORNY_ZNAK.sub(lambda m: "%s[%s]" % (m.group(1), m.group(2).translate(GORNE)), w)
    return re.sub(r"\^(\d+)", r"[\1]", w)


def _klucz_sort(w):
    m = re.fullmatch(r"(\d+)([a-z]*)(?:\[(\d+)\])?", w)
    if m:
        return (int(m.group(1)), m.group(2), int(m.group(3) or 0))
    return (10 ** 9, w, 0)


def _wartosci(tekst):
    """„1–3, 5 i 7a” -> [(od, do|None)]."""
    out = []
    for kawalek in re.split(r"\s*(?:,|\bi\b|\boraz\b|\blub\b|\balbo\b)\s*", tekst):
        kawalek = kawalek.strip()
        if not kawalek:
            continue
        if re.search(r"[–-]", kawalek):
            a, b = re.split(r"\s*[–-]\s*", kawalek, maxsplit=1)
            out.append((norm_wart(a), norm_wart(b)))
        else:
            out.append((norm_wart(kawalek), None))
    return out


def grupy_adresowe(cytat):
    """Dzieli cytat na grupy rozpoczynane przez „art.” (albo goły numer artykułu przed ust./§).

    Grupa: {poziom: [(od, do|None)]}. Pierwsza grupa bez „art.” dziedziczy artykuł źródła.
    """
    grupy = [{}]
    tekst = cytat.replace("\n", " ")
    zdarzenia = []
    for m in RE_TOKEN.finditer(tekst):
        zdarzenia.append((m.start(), "tok", m))
    for m in RE_GOLY_ART.finditer(tekst):
        zdarzenia.append((m.start(1), "art", m))
    zdarzenia.sort(key=lambda x: x[0])
    for _p, rodz, m in zdarzenia:
        if rodz == "art":
            grupy.append({"art": [(norm_wart(m.group(1)), None)]})
            continue
        poziom = POZIOM.get(m.group("slowo").lower(), POZIOM.get(m.group("slowo")))
        if m.group("slowo").lower() == "art.":
            poziom = "art"
        if poziom == "art" or poziom in grupy[-1]:
            grupy.append({})
        grupy[-1][poziom] = _wartosci(m.group("wart"))
    return [g for g in grupy if g]


def pokrywa(lista, w):
    for od, do in lista:
        if do is None and od == w:
            return "jawnie"
        if do is not None:
            if w in (od, do):
                return "koniec_zakresu"
            if _klucz_sort(od) < _klucz_sort(w) < _klucz_sort(do):
                return "wnetrze_zakresu"
    return None


def segmenty_klucza(adres):
    """„art. 5 ust. 2 pkt 3” -> [("art","5"),("ust","2"),("pkt","3")]."""
    t = {"art.": "art", "ust.": "ust", "§": "par", "pkt": "pkt", "lit.": "lit", "tiret": "tiret", "zał.": "zal"}
    cz = (adres or "").split()
    return [(t.get(cz[i], cz[i]), norm_wart(cz[i + 1])) for i in range(0, len(cz) - 1, 2)]


def kontrola_parsera(cytat, adres_celu, adres_zrodla, wewnetrzna):
    """Czy adres celu wynika z cytatu (i adresu źródła przy adresie względnym)?

    Zwraca dict: zgodny (bool), sposob, uwaga."""
    cel = segmenty_klucza(adres_celu)
    zr = dict(segmenty_klucza(adres_zrodla))
    if not cel or cel[0][0] != "art":
        return {"zgodny": False, "uwaga": "adres celu bez artykułu"}
    najlepszy = None
    for g in grupy_adresowe(cytat):
        poziomy = [p for p, _ in cel]
        sposoby = []
        ok = True
        pierwszy_jawny = min((poziomy.index(p) for p in g if p in poziomy), default=None)
        if pierwszy_jawny is None:
            continue
        if any(p not in poziomy for p in g):
            continue
        for i, (p, w) in enumerate(cel):
            if p in g:
                s = pokrywa(g[p], w)
                if s is None:
                    ok = False
                    break
                sposoby.append(s)
            elif i < pierwszy_jawny:
                # poziom wyższy niż pierwszy jawny segment: dziedziczony ze źródła (tylko w tej samej ustawie)
                if not wewnetrzna or zr.get(p) != w:
                    ok = False
                    break
                sposoby.append("ze_zrodla")
            else:
                ok = False
                break
        if ok:
            kand = {"zgodny": True, "sposob": sposoby}
            jawne = [p for p in poziomy if p in g]
            if any(len(g[p]) > 1 or g[p][0][1] is not None for p in jawne[:-1]):
                kand["niejednoznaczny"] = "lista lub zakres z poziomem podrzędnym"
            if najlepszy is None or "wnetrze_zakresu" in najlepszy["sposob"]:
                najlepszy = kand
    return najlepszy or {"zgodny": False, "uwaga": "adresu celu nie da się odczytać z cytatu prostym parserem"}


# --- b) wyszukanie celu w surowym tekście Markdown ----------------------------------
RE_ART = re.compile(r"(?m)^(?:\*\*)?Art\.\s*(\d+[a-z]{0,4}(?:\[\d+\]|[⁰¹²³⁴⁵⁶⁷⁸⁹]+)?)\s*\.")
RE_ART_ZAKRES = re.compile(
    r"(?m)^(?:\*\*)?Art\.\s*(\d+[a-z]{0,4}(?:\[\d+\])?)\s*[–-]\s*(\d+[a-z]{0,4}(?:\[\d+\])?)\s*\.\s*\((uchylon|pominięt|skreślon)\w*\)")
RE_UCHYLONY = re.compile(r"^\s*(?:\[\^\d+\]\s*)?\(?\s*(uchylon|skreślon|utracił|utraciła|wygasł|pominięt)\w*", re.I)
WZOR_ETYKIETY = {
    "ust": r"(?m)^[ \t]*(?:(?:\*\*)?Art\.\s*\S+?\.[ \t]*)?({})\.(?=\s)",
    "par": r"(?m)^[ \t]*(?:(?:\*\*)?Art\.\s*\S+?\.[ \t]*)?§\s*({})\.(?=\s)",
    "pkt": r"(?m)^[ \t]*({})\)(?=\s)",
    "lit": r"(?m)^[ \t]*({})\)(?=\s)",
    "tiret": None,
}
# etykieta sklejona z poprzednim zdaniem w jednym wierszu (konwersja PDF): „… dla powiatu. 2. Branżowe …”
WZOR_W_WIERSZU = {
    "ust": r"(?:[.;:>)”]|^|<)[ \t]*({})\.[ \t]+[A-ZĄĆĘŁŃÓŚŹŻ]",
    "par": r"§\s*({})\.[ \t]+[A-ZĄĆĘŁŃÓŚŹŻ]",
    "pkt": r"[;:,][ \t]+({})\)[ \t]+\w",
    "lit": r"[;:,][ \t]+({})\)[ \t]+\w",
}
RE_PRZYPIS_DEF = re.compile(r"(?m)^\[\^(\d+)\]:\s*(.*)$")
RE_PRZYPIS_REF = re.compile(r"\[\^(\d+)\]")
RE_PRZENUMEROWANIE = re.compile(r"oznaczeni\w*\s+(?:art|ust|pkt|lit|§)|przenumer|zmieniono\s+oznaczenie|dotychczasow\w*\s+(?:art|ust|pkt|lit)", re.I)


class SurowyTekst:
    """Wyszukiwanie jednostek w surowym Markdown, bez drzewa JSON."""

    def __init__(self, sciezka):
        with open(sciezka, encoding="utf-8") as f:
            self.t = unicodedata.normalize("NFC", f.read())
        self.przypisy = {m.group(1): m.group(2) for m in RE_PRZYPIS_DEF.finditer(self.t)}
        self.art = []  # (start nagłówka, koniec bloku, oznaczenie znormalizowane)
        naglowki = [(m.start(), norm_wart(m.group(1))) for m in RE_ART.finditer(self.t)]
        for i, (p, ozn) in enumerate(naglowki):
            kon = naglowki[i + 1][0] if i + 1 < len(naglowki) else len(self.t)
            self.art.append((p, kon, ozn))
        self.zakresy = [(norm_wart(m.group(1)), norm_wart(m.group(2)), m.group(3), m.start()) for m in RE_ART_ZAKRES.finditer(self.t)]
        self.numery = sorted({_klucz_sort(o)[0] for _, _, o in self.art if _klucz_sort(o)[0] < 10 ** 9})

    def linia(self, poz):
        return self.t.count("\n", 0, poz) + 1

    def bloki_art(self, ozn):
        return [(p, k) for p, k, o in self.art if o == ozn]

    def warianty_art(self, ozn):
        """Inne zapisy tego samego numeru: 5a <-> 5[1], 5[1] -> spłaszczone 51 (OCR)."""
        out = set()
        m = re.fullmatch(r"(\d+)([a-z]?)(?:\[(\d+)\])?", ozn)
        if not m:
            return out
        n, lit, gorny = m.groups()
        if gorny:
            out.update({n + gorny, "%s%s" % (n, chr(96 + int(gorny))) if 0 < int(gorny) < 27 else n})
        if lit and not gorny:
            out.add("%s[%d]" % (n, ord(lit) - 96))
        if not lit and not gorny and len(n) >= 3:
            # „6492” może być spłaszczonym „649[2]” (indeks górny zgubiony w PDF/OCR)
            out.add("%s[%s]" % (n[:-1], n[-1]))
        out.discard(ozn)
        return {o for o in out if self.bloki_art(o)}

    def status_bloku(self, start, etykieta_koniec):
        """Czy treść jednostki zaczyna się od „(uchylony)” itp."""
        reszta = self.t[etykieta_koniec:etykieta_koniec + 80]
        m = RE_UCHYLONY.match(reszta)
        if m:
            return "pominieta" if m.group(1).lower().startswith("pomini") else "uchylona"
        return "obecna"

    def w_zakresie_uchylonym(self, ozn):
        for a, b, rodz, poz in self.zakresy:
            if _klucz_sort(a) <= _klucz_sort(ozn) <= _klucz_sort(b):
                return rodz, poz
        return None

    def znajdz(self, seg):
        """seg: [(poziom, oznaczenie)] -> wynik wyszukiwania w tekście."""
        art = seg[0][1]
        bloki = self.bloki_art(art)
        if not bloki:
            z = self.w_zakresie_uchylonym(art)
            if z:
                return {"wynik": "uchylona" if z[0] != "pominięt" else "pominieta", "glebokosc": 1,
                        "dowod": self.t[z[1]:z[1] + 60].split("\n")[0], "linia": self.linia(z[1])}
            return {"wynik": "brak", "glebokosc": 0, "brak_poziomu": "art",
                    "warianty": sorted(self.warianty_art(art))}
        if len(bloki) > 1:
            kolizja = True
        else:
            kolizja = False
        p, k = bloki[0]
        naglowek = RE_ART.match(self.t, p)
        st = self.status_bloku(p, naglowek.end())
        if st != "obecna":
            return {"wynik": st, "glebokosc": 1, "dowod": self.t[p:p + 70].split("\n")[0], "linia": self.linia(p), "kolizja": kolizja}
        od, do = naglowek.end(), k
        glebokosc = 1
        for poziom, ozn in seg[1:]:
            wz = WZOR_ETYKIETY.get(poziom)
            if not wz:
                return {"wynik": "niesprawdzalne", "glebokosc": glebokosc, "uwaga": "poziom %s" % poziom}
            if poziom == "ust" and glebokosc == 1:
                # pierwszy ustęp bywa w wierszu artykułu: „Art. 5. 1. Treść”
                fragment = self.t[p:do]
                przes = p
            else:
                fragment = self.t[od:do]
                przes = od
            trafienia = [m for m in re.finditer(wz.format(re.escape(ozn)), fragment)]
            if not trafienia:
                siostry = re.findall(wz.format(r"\d+[a-z]{0,4}(?:\[\d+\])?" if poziom in ("ust", "par", "pkt") else r"[a-z]{1,3}"), fragment)
                przyp = [self.przypisy.get(n, "") for n in RE_PRZYPIS_REF.findall(fragment)]
                inline = WZOR_W_WIERSZU.get(poziom)
                w_wierszu = bool(inline and re.search(inline.format(re.escape(ozn)), fragment))
                return {"wynik": "brak", "glebokosc": glebokosc, "brak_poziomu": poziom, "brak_ozn": ozn,
                        "siostry": siostry[:60], "przenumerowanie": any(RE_PRZENUMEROWANIE.search(x) for x in przyp),
                        "etykieta_w_srodku_wiersza": w_wierszu, "rodzic_linia": self.linia(przes)}
            m = trafienia[0]
            start = przes + m.start(1)
            wz_sib = wz.format(r"\d+[a-z]{0,4}(?:\[\d+\])?" if poziom in ("ust", "par", "pkt") else r"[a-z]{1,3}")
            nast = re.compile(wz_sib).search(self.t, przes + m.end(), do)
            st = self.status_bloku(start, przes + m.end())
            glebokosc += 1
            if st != "obecna":
                return {"wynik": st, "glebokosc": glebokosc, "dowod": self.t[start:start + 70].split("\n")[0], "linia": self.linia(start)}
            od, do = przes + m.end(), (nast.start() if nast else do)
        return {"wynik": "obecna", "glebokosc": glebokosc, "linia": self.linia(od), "kolizja": kolizja}


# --- klasyfikacja ---------------------------------------------------------------
POWOD = {
    "jednostka_uchylona": "jednostka uchylona",
    "przodek_uchylona": "jednostka nadrzędna uchylona",
    "brak_art": "artykuł nie istnieje",
    "brak_jednostki": "jednostka nie istnieje",
}
ROZSTRZYGNIECIE_JEDNOZNACZNE = {"wzgledne", "ten_akt", "dziedziczony_z_listy", "data_i_tytul", "nazwa_aktu"}


def _powod(e):
    p = e.get("powod") or ""
    if p.startswith("brak_poziomu_"):
        return "brak poziomu %s w jednostce nadrzędnej" % p.split("_")[-1].replace("par", "§")
    return POWOD.get(p, p)


RE_GRANICA_ZDANIA = re.compile(r";|:[ \t]*\n|\.[ \t]*\n|\n\n(?=(?:\*\*)?Art\.|§\s*\d|\d+[a-z]{0,4}(?:\[\d+\])?[.)]\s|[a-z]{1,3}\)\s|[–-]\s)")
RE_PO_CYTACIE = re.compile(r"\s*(?:tej\s+ustawy|tego\s+kodeksu|tego\s+rozporządzenia|tej\s+umowy|[A-ZĄĆĘŁŃÓŚŹŻ][a-ząćęłńóśźż]{2,}\s+[A-Z(])")
RE_AKT_PRZED = re.compile(
    r"ustaw\w*\s+z\s+dnia|[Kk]odeks\w*\s+[a-ząćęłńóśźż]|Konstytucj\w*|Ordynacj\w+|rozporządze\w+|dekret\w*|dyrektyw\w+|"
    r"ustaw\w*\s+(?:zmienian|uchylan|wymienion|wskazan)\w*|[Uu]mow\w+\s+(?:między|o\s)|[Kk]onwencj\w+|ustaw\w*\s+o\s+(?!któr)|ustaw\w*\s*[–-]\s*[A-Z]|Traci\s+moc|Tracą\s+moc")
RE_CZESC_WSPOLNA = re.compile(r"\n\n[–-]\s+(?:ustaw\w*|[Kk]odeks\w*|rozporządze\w+|Ordynacj\w+|Prawa?\s)(?=[^\n]{0,40})")
RE_POLECENIE_ZMIANY = re.compile(
    r"otrzymuj\w*\s+(?:brzmienie|sankcj)|zastępuje\s+się|dodaje\s+się|uchyla\s+się|skreśla\s+się|wprowadza\s+się\s+(?:następując\w+\s+)?zmian|"
    r"(?:^|\s)W\s+ustawie\s+z\s+dnia")
RE_NOTA = re.compile(r"Nowe\s+brzmienie|wejd\w+\s+w\s+życie\s+z\s+dn\.|Oznaczenie\s+(?:ust|pkt|art)")
RE_ADRES_ROZERWANY = re.compile(r"(?:art\.|ust\.|§|pkt|lit\.)[ \t]*\n\s*[0-9a-z]*\s*$")


def _granice_zdania(t, od, do):
    a = 0
    for m in RE_GRANICA_ZDANIA.finditer(t, max(0, od - 1500), od):
        a = m.end()
    m = RE_GRANICA_ZDANIA.search(t, do, min(len(t), do + 1500))
    return max(a, od - 1500, 0), (m.start() if m else min(len(t), do + 1500))


def klasyfikuj(e, src_txt, cel_txt, meta, klasa):
    """Zwraca (kontrola_2, przyczyny wątpliwości)."""
    przyczyny = []
    od, do = e["offset"]["od"], e["offset"]["do"]
    # integralność cytatu: ten sam fragment w surowym pliku źródła i w podanej linii
    cytat_ok = src_txt.t[od:do] == e["cytat"] and src_txt.linia(od) == e["linia"]
    if not cytat_ok:
        przyczyny.append("cytat nie zgadza się z plikiem źródłowym")
    wewn = e["typ"] == "wewnetrzna"
    kp = kontrola_parsera(e["cytat"], e["cel"]["adres"], e["zrodlo"]["adres"], wewn)
    if not kp["zgodny"]:
        przyczyny.append("rozbieżność parsera: " + kp.get("uwaga", ""))
    elif kp.get("niejednoznaczny"):
        przyczyny.append("niejednoznaczne przypisanie: %s (np. „art. 43a, 44–44b, 45 pkt 1”)" % kp["niejednoznaczny"])
    if kp["zgodny"] and "wnetrze_zakresu" in kp["sposob"]:
        przyczyny.append("element wnętrza zakresu (rozwinięcie liczbowe, koniec zakresu istnieje)")
    seg = segmenty_klucza(e["cel"]["adres"])
    if cel_txt is None:
        ks = {"wynik": "niesprawdzalne", "uwaga": "brak pliku Markdown celu"}
    else:
        ks = cel_txt.znajdz(seg)
    status = e["status"]
    zgodny_tekst = False
    if status == "uchylona":
        zgodny_tekst = ks["wynik"] == "uchylona"
        if zgodny_tekst and ks.get("warianty"):
            zgodny_tekst = False
        if ks["wynik"] == "pominieta":
            przyczyny.append("w tekście: jednostka pominięta, nie uchylona")
    elif status == "nie_istnieje":
        zgodny_tekst = ks["wynik"] == "brak"
        if zgodny_tekst and ks.get("warianty"):
            zgodny_tekst = False
            przyczyny.append("wariant numeracji w tekście: art. %s" % ", ".join(ks["warianty"]))
    if cel_txt is not None and status in ("uchylona", "nie_istnieje"):
        warianty = cel_txt.warianty_art(seg[0][1]) if seg else set()
        if warianty and "wariant numeracji" not in " ".join(przyczyny):
            przyczyny.append("wariant numeracji w tekście: art. %s (np. spłaszczony indeks górny)" % ", ".join(sorted(warianty)))
        if zgodny_tekst and ks.get("przenumerowanie"):
            przyczyny.append("przypis o zmianie oznaczenia jednostek w rodzicu (możliwe przenumerowanie)")
    if not zgodny_tekst:
        przyczyny.append("tekst surowy: %s (kontrola 1: %s)" % (
            "jednostka w zakresie „(pominięte)”" if ks["wynik"] == "pominieta" else ks["wynik"], status))
    # kryteria SPEC: jednoznaczny akt i ścieżka
    if e["pewnosc"] != "wysoka":
        przyczyny.append("pewność rozpoznania: %s" % e["pewnosc"])
    if e["rozstrzygniecie"] not in ROZSTRZYGNIECIE_JEDNOZNACZNE:
        przyczyny.append("akt ustalony sposobem: %s" % e["rozstrzygniecie"])
    if e.get("diagnostyka"):
        przyczyny.append("diagnostyka ekstraktora: %s" % e["diagnostyka"])
    if e.get("kolizja") or ks.get("kolizja"):
        przyczyny.append("kolidujący adres (dwie jednostki o tym samym oznaczeniu)")
    t = src_txt.t
    zd_od, zd_do = _granice_zdania(t, od, do)
    zdanie = t[zd_od:zd_do]
    po = t[do:zd_do]
    przed = t[zd_od:od]
    if wewn and RE_KWALIFIKATOR.search(po):
        przyczyny.append("możliwy kwalifikator innego aktu dalej w zdaniu: „%s”" % RE_KWALIFIKATOR.search(po).group(0))
    elif wewn and RE_PO_CYTACIE.match(po):
        przyczyny.append("możliwy kwalifikator tuż po adresie: „%s”" % RE_PO_CYTACIE.match(po).group(0).strip())
    if wewn and not re.match(r"[Aa]rt\.", e["cytat"]) and re.search(r"(?<![\w.])art\.\s*\d", przed):
        przyczyny.append("adres względny po innym artykule przytoczonym wcześniej w zdaniu")
    if re.search(r"tra(?:ci|cą)\s+moc|utraci\w*\s+moc", zdanie):
        przyczyny.append("przepis o utracie mocy (odesłanie wskazuje przepis uchylany)")
    art_start = max(t.rfind("\nArt.", 0, od), t.rfind("\n**Art.", 0, od))
    if re.search(r"Tra(?:ci|cą)\s+moc|[Uu]chyla\s+się", t[max(art_start, od - 3000):od]):
        przyczyny.append("przepis uchylający lub o utracie mocy w tym samym artykule (cel uchylony przez to źródło)")
    if re.match(r"\s*(?:niniejszego|tego)\s+artykułu", t[do:do + 30]):
        przyczyny.append("„niniejszego artykułu” po adresie (adres w artykule źródłowym)")
    if re.match(r"[ \t]*:", t[do:do + 3]):
        przyczyny.append("adres kontynuowany w wyliczeniu po dwukropku (kwalifikator może być dalej)")
    linia_tekst = t[t.rfind("\n", 0, od) + 1:(t.find("\n", do) if t.find("\n", do) != -1 else len(t))]
    if re.search(r"skre-?ślon\w*\s*$", linia_tekst):
        przyczyny.append("nota redakcyjna („… skreślony”) zamiast przepisu")
    if re.search(r"w\s+zakresie\s*$", t[max(0, od - 20):od]):
        przyczyny.append("„w zakresie art. …” w przepisie o wejściu w życie (może wskazywać ustawę zmienianą)")
    if re.match(r"\.\s+(?:roku|rok|dnia|miesiąca)\b", t[do:do + 12]):
        przyczyny.append("liczba porządkowa („24. roku”), nie numer jednostki")
    if re.search(r"(?:tej|tejże)\s+ustawy|tego\s+kodeksu", e["cytat"]):
        przyczyny.append("„tej ustawy” może wskazywać ustawę przytoczoną wcześniej")
    if wewn and RE_AKT_PRZED.search(przed):
        przyczyny.append("inny akt przytoczony wcześniej w zdaniu: „%s”" % RE_AKT_PRZED.search(przed).group(0))
    if wewn and RE_CZESC_WSPOLNA.search(t, do, min(len(t), do + 900)):
        przyczyny.append("kwalifikator aktu w części wspólnej wyliczenia („– ustawy …”)")
    if RE_POLECENIE_ZMIANY.search(zdanie):
        przyczyny.append("przepis zmieniający (polecenie zmiany w zdaniu): „%s”" % RE_POLECENIE_ZMIANY.search(zdanie).group(0))
    if RE_NOTA.search(zdanie):
        przyczyny.append("nota redakcyjna wymieszana z tekstem (możliwy błąd konwersji)")
    poczatek_linii = t.rfind("\n", 0, od) + 1
    if re.fullmatch(r"[ \t]*(?:(?:\d+[a-z]{0,3}|[a-z]{1,3})\)|(?:[–-][ \t]*)+)[ \t]*", t[poczatek_linii:od]) and re.match(r"(?:ust\.|pkt|lit\.|§)", e["cytat"]):
        przyczyny.append("adres na początku elementu wyliczenia (może dziedziczyć adres z wprowadzenia)")
    if RE_ADRES_ROZERWANY.search(t, max(0, od - 30), od):
        przyczyny.append("słowo adresowe tuż przed cytatem (adres rozerwany łamaniem wiersza)")
    if RE_CZAS.search(zdanie):
        przyczyny.append("odesłanie do brzmienia historycznego: „%s”" % RE_CZAS.search(zdanie).group(0))
    tytul_src = meta[e["zrodlo"]["akt"]]["tytul"] or ""
    if RE_TYTUL_ZMIENIAJACY.search(tytul_src):
        przyczyny.append("akt źródłowy zmieniający lub wprowadzający (odesłania często do innej ustawy)")
    if status == "nie_istnieje" and ks.get("brak_poziomu") == "art" and cel_txt is not None:
        n, sufiks, _g = _klucz_sort(seg[0][1])
        if cel_txt.numery and n > cel_txt.numery[-1]:
            przyczyny.append("numer artykułu większy niż ostatni artykuł ustawy (%d) — możliwe odesłanie do innego aktu" % cel_txt.numery[-1])
        elif n not in cel_txt.numery:
            # w tekście ujednoliconym uchylony artykuł zostaje jako „(uchylony)”; brak numeru w ciągłej numeracji
            # to raczej utrata nagłówka przy konwersji niż stan prawny
            przyczyny.append("luka w ciągłej numeracji artykułów (możliwa utrata nagłówka przy konwersji)")
    if status == "nie_istnieje" and ks.get("brak_poziomu") not in (None, "art") and ks.get("brak_ozn"):
        if ks.get("etykieta_w_srodku_wiersza"):
            przyczyny.append("etykieta celu w środku wiersza (jednostki sklejone przy konwersji)")
        sio = [x for x in ks.get("siostry", []) if re.fullmatch(r"\d+[a-z]*(?:\[\d+\])?", x)]
        cel_k = _klucz_sort(ks["brak_ozn"])
        if sio and cel_k[0] < 10 ** 9:
            bazy = {_klucz_sort(x)[0] for x in sio}
            maks = max(_klucz_sort(x) for x in sio)
            if cel_k < maks and (cel_k[0] not in bazy or cel_k[2]):
                przyczyny.append("luka w numeracji jednostek rodzica (istniejące: %s; możliwa utrata etykiety przy konwersji)" % ", ".join(sio[:15]))

    if status == "nie_istnieje" and klasa.get(e["cel"]["akt"]) != "pelne":
        przyczyny.append("ustawa docelowa sklasyfikowana jako „%s” w raporcie pokrycia (możliwy błąd OCR lub konwersji)" % klasa.get(e["cel"]["akt"]))
    mc, ms = meta[e["cel"]["akt"]], meta[e["zrodlo"]["akt"]]
    rok_c, rok_s = int(e["cel"]["akt"].split("/")[1]), int(e["zrodlo"]["akt"].split("/")[1])
    if not wewn and rok_c > rok_s and e["rozstrzygniecie"] != "data_i_tytul":
        przyczyny.append("akt docelowy (%d) nowszy niż ustawa źródłowa (%d), wskazany nazwą — możliwe odesłanie do dawnego aktu" % (rok_c, rok_s))
    if not wewn:
        if mc.get("brzmienie") not in ("ujednolicone", "jednolite"):
            przyczyny.append("ustawa docelowa w brzmieniu %s (może nie uwzględniać zmian)" % mc.get("brzmienie"))
        elif (mc.get("data_stanu") or "") < (ms.get("data_stanu") or ""):
            przyczyny.append("stan tekstu celu (%s) starszy niż źródła (%s)" % (mc.get("data_stanu"), ms.get("data_stanu")))
    przyczyny = [re.sub(r"\s+", " ", x).strip() for x in przyczyny]
    k2 = {"cytat_zgodny_z_plikiem": cytat_ok, "parser_adresu": kp, "tekst_surowy": ks,
          "przepis_o_wejsciu_w_zycie": bool(re.search(r"wchodz\w*\s+w\s+życie|stosuje\s+się\s+od\s+dnia", zdanie))}
    return k2, przyczyny


def uruchom(repo=REPO, krawedzie=None, wyjscie=None, log=print):
    krawedzie = krawedzie or os.path.join(KATALOG_GRAFU, "wyniki", "edges.jsonl")
    wyjscie = wyjscie or KATALOG_GRAFU
    idx = wczytaj_indeks_json(repo)
    meta = {a["adres_du"]: a for a in idx["akty"]}
    csv_ = wczytaj_csv(repo)
    with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "korpus", "pokrycie.json"), encoding="utf-8") as f:
        klasa = {a["adres_du"]: a["klasa"] for a in json.load(f)["akty"]}
    kandydaci = []
    n_wszystkie = collections.Counter()
    with open(krawedzie, encoding="utf-8") as f:
        for linia in f:
            if '"uchylona"' not in linia and '"nie_istnieje"' not in linia:
                continue
            e = json.loads(linia)
            if e["status"] not in ("uchylona", "nie_istnieje"):
                continue
            n_wszystkie[e["typ"]] += 1
            if e["typ"] == "nowelizujaca":
                continue
            if e["w_cytacie"]:
                n_wszystkie["w_cytacie_pominiete"] += 1
                continue
            kandydaci.append(e)
    log("kandydaci: %d (pominięte: %s)" % (len(kandydaci), dict(n_wszystkie)))
    teksty = {}

    def tekst(eli):
        if eli not in teksty:
            p = meta.get(eli, {}).get("plik_zrodlowy")
            teksty[eli] = SurowyTekst(os.path.join(repo, p)) if p and os.path.exists(os.path.join(repo, p)) else None
        return teksty[eli]

    pozycje = []
    for e in kandydaci:
        src, cel = tekst(e["zrodlo"]["akt"]), tekst(e["cel"]["akt"])
        k2, przyczyny = klasyfikuj(e, src, cel, meta, klasa)
        mc = meta[e["cel"]["akt"]]
        w = csv_.get(e["zrodlo"]["akt"], {})
        pozycje.append({
            "id": e["id"],
            "sekcja": "pewne" if not przyczyny else "watpliwe",
            "zrodlo": {"akt": e["zrodlo"]["akt"], "tytul": meta[e["zrodlo"]["akt"]]["tytul"], "adres": e["zrodlo"]["adres"],
                       "jednostka": e["zrodlo"]["jednostka"], "linia": e["linia"], "data_stanu": meta[e["zrodlo"]["akt"]].get("data_stanu")},
            "cytat": e["cytat"],
            "offset": e["offset"],
            "typ": e["typ"],
            "cel": {"akt": e["cel"]["akt"], "tytul": mc["tytul"], "adres": e["cel"]["adres"], "jednostka": e["cel"]["jednostka"],
                    "data_stanu": mc.get("data_stanu")},
            "powod": _powod(e),
            "status": e["status"],
            "link": {"zrodlo_md": e["link"]["md"], "zrodlo_html_eli": e["link"]["html"], "zrodlo_eli": e["link"]["eli"],
                     "zrodlo_isap": w.get("isap") or None,
                     "cel_eli": "https://eli.gov.pl/eli/%s/ogl" % e["cel"]["akt"]},
            "kontrola_1": {"status": e["status"], "powod": e.get("powod"), "rozstrzygniecie": e["rozstrzygniecie"],
                           "pewnosc": e["pewnosc"], "diagnostyka": e.get("diagnostyka")},
            "kontrola_2": k2,
            "przyczyny_watpliwosci": przyczyny,
        })
    pozycje.sort(key=lambda p: (p["sekcja"], p["zrodlo"]["akt"], p["offset"]["od"], p["cel"]["adres"] or ""))
    pewne = [p for p in pozycje if p["sekcja"] == "pewne"]
    watpliwe = [p for p in pozycje if p["sekcja"] == "watpliwe"]
    przyczyny_licz = collections.Counter(_kategoria(x) for p in watpliwe for x in p["przyczyny_watpliwosci"])
    podsumowanie = {
        "kandydaci": len(kandydaci),
        "pominiete_przed_kontrola": dict(n_wszystkie),
        "pewne": len(pewne),
        "watpliwe": len(watpliwe),
        "pewne_wg_powodu": dict(collections.Counter(p["powod"] for p in pewne).most_common()),
        "pewne_wg_typu": dict(collections.Counter(p["typ"] for p in pewne)),
        "pewne_aktow_zrodlowych": len({p["zrodlo"]["akt"] for p in pewne}),
        "watpliwe_wg_przyczyny": dict(przyczyny_licz.most_common()),
    }
    dok = {
        "wersja": "v2.1",
        "opis": "Martwe odesłania normatywne (cel uchylony lub nieistniejący) w korpusie Nomystrii, bez krawędzi nowelizujących "
                "i cytowanego brzmienia. Stan danych: pobranie z ISAP z 2026-11-05 (data_stanu każdego aktu w pozycji). "
                "Tekst ujednolicony nie jest źródłem prawa; wiąże Dziennik Ustaw.",
        "kryteria_pewne": [
            "kontrola 1 (resolver, drzewo JSON): status uchylona albo nie_istnieje",
            "kontrola 2a (osobny parser adresu): adres celu wynika z cytatu i adresu źródła; nie jest wnętrzem zakresu",
            "kontrola 2b (surowy Markdown celu): ten sam wynik — znacznik uchylenia albo brak etykiety w bloku rodzica, bez wariantów numeracji",
            "cytat zgodny z plikiem źródłowym w podanym offsecie i linii",
            "akt celu ustalony jednoznacznie (względne, ten akt, data i tytuł, nazwa kodeksu), pewność wysoka, bez diagnostyki i kolizji",
            "brak kwalifikatora innego aktu w zdaniu (przed adresem, po adresie, w części wspólnej wyliczenia, „tej ustawy”, "
            "„niniejszego artykułu”), brak adresu względnego po innym artykule i dziedziczenia z wprowadzenia do wyliczenia",
            "brak znaczników brzmienia historycznego, polecenia zmiany, utraty mocy w tym artykule i noty redakcyjnej",
            "akt źródłowy nie jest ustawą zmieniającą ani wprowadzającą; akt celu wskazany nazwą nie jest nowszy niż źródło",
            "dla nie_istnieje: ustawa celu „pełna” w raporcie pokrycia; numer artykułu nie jest luką w ciągłej numeracji ani "
            "nie przekracza ostatniego artykułu; brak luki w numeracji jednostek rodzica i etykiety celu w środku wiersza "
            "(w tekście ujednoliconym uchylona jednostka zostaje jako „(uchylony)”, więc luka wskazuje raczej na konwersję)",
            "dla odesłań zewnętrznych: cel w brzmieniu ujednoliconym, stan celu nie starszy niż stan źródła",
        ],
        "wejscie": {"edges_sha256": odcisk_pliku(krawedzie),
                    "uwaga": "identyfikatory pozycji (id krawędzi) są ważne dla tego przebiegu potoku"},
        "podsumowanie": podsumowanie,
        "pewne": pewne,
        "watpliwe": watpliwe,
    }
    with open(os.path.join(wyjscie, "martwe-odeslania.json"), "w", encoding="utf-8") as f:
        json.dump(dok, f, ensure_ascii=False, separators=(",", ":"))
        f.write("\n")
    with open(os.path.join(wyjscie, "martwe-odeslania.md"), "w", encoding="utf-8") as f:
        f.write(markdown(dok))
    log("pewne: %d, wątpliwe: %d" % (len(pewne), len(watpliwe)))
    return dok


def _kategoria(przyczyna):
    """Nazwa przyczyny bez szczegółów (cytatów, liczb) do zestawienia."""
    k = re.sub(r"^„([^”]*)”", r"\1", przyczyna)
    k = re.split(r":| \(| „| —", k)[0]
    return re.sub(r"\d+", "N", k).strip()


def _komorka(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def markdown(dok):
    p = dok["podsumowanie"]
    out = ["# Martwe odesłania w korpusie ustaw — Wynik 1 (v2.1)", ""]
    out.append(
        "Lista odesłań normatywnych, których cel jest uchylony albo nie istnieje w korpusie (dane pobrane 2026-11-05; "
        "data stanu każdego aktu jest w pliku JSON). Krawędzie nowelizujące i odesłania w cytowanym brzmieniu nowelizacji pominięto. "
        "Każdą pozycję sprawdzono dwa razy: resolverem na drzewie jednostek z parsera Markdown i niezależną ścieżką (osobny parser adresu, "
        "ponowne wyszukanie celu w surowym tekście Markdown ustawy). Tekst ujednolicony nie jest źródłem prawa; wiąże Dziennik Ustaw. "
        "Pełne dane i wyniki obu kontroli: [martwe-odeslania.json](martwe-odeslania.json).")
    out.append("")
    out.append("| Pozycje | Liczba |\n| --- | ---: |")
    out.append("| kandydaci po filtrze (bez nowelizujących i cytatów) | %d |" % p["kandydaci"])
    out.append("| **pewne** | **%d** |" % p["pewne"])
    out.append("| wątpliwe | %d |" % p["watpliwe"])
    out.append("")
    out.append("Pewne według powodu: " + ", ".join("%s — %d" % (k, v) for k, v in p["pewne_wg_powodu"].items())
               + ". Według typu: " + ", ".join("%s — %d" % (k, v) for k, v in p["pewne_wg_typu"].items())
               + ". Aktów źródłowych: %d." % p["pewne_aktow_zrodlowych"])
    out.append("")
    out.append("## Kryteria sekcji „pewne”")
    out.append("")
    out.extend("- " + k for k in dok["kryteria_pewne"])
    out.append("")
    out.append("„Pewne” znaczy: oba niezależne odczyty lokalnego tekstu są zgodne i nie ma znanego sygnału niejednoznaczności. "
               "Nie jest to stwierdzenie stanu prawnego na podstawie Dziennika Ustaw. Korpus ma po jednym brzmieniu każdego aktu; "
               "historii zmian ani przepisów przejściowych nie badaliśmy poza znacznikami w zdaniu.")
    out.append("")
    out.append("## Pewne")
    out.append("")
    out.append("¹ — odesłanie w przepisie o wejściu w życie: cel uchylono później, więc odesłanie jest martwe, ale zwykle bez skutków praktycznych "
               "(%d pozycji)." % sum(1 for x in dok["pewne"] if x["kontrola_2"].get("przepis_o_wejsciu_w_zycie")))
    obecny = None
    for x in dok["pewne"]:
        if x["zrodlo"]["akt"] != obecny:
            obecny = x["zrodlo"]["akt"]
            out.append("")
            out.append("### %s — %s" % (obecny, _komorka(x["zrodlo"]["tytul"])))
            out.append("")
            out.append("| Źródło | Cytat | Cel | Powód | Dowód w tekście celu | Link |")
            out.append("| --- | --- | --- | --- | --- | --- |")
        ks = x["kontrola_2"]["tekst_surowy"]
        dowod = ks.get("dowod") or (("brak etykiety; istniejące: %s" % ", ".join(ks["siostry"][:12]) if ks.get("siostry")
                                     else "jednostka nadrzędna bez jednostek tego poziomu") if ks.get("brak_poziomu") != "art"
                                    else "brak nagłówka „Art. %s.”" % segmenty_klucza(x["cel"]["adres"])[0][1])
        cel = x["cel"]["adres"] if x["cel"]["akt"] == x["zrodlo"]["akt"] else "%s %s" % (x["cel"]["akt"], x["cel"]["adres"])
        link = "[md](../%s)" % x["link"]["zrodlo_md"]
        if x["link"]["zrodlo_html_eli"]:
            link += " · [ELI](%s)" % x["link"]["zrodlo_html_eli"]
        out.append("| %s (l. %d) | „%s” | %s | %s | %s | %s |" % (
            x["zrodlo"]["adres"], x["zrodlo"]["linia"], _komorka(x["cytat"])[:160], _komorka(cel), x["powod"] + (" ¹" if x["kontrola_2"].get("przepis_o_wejsciu_w_zycie") else ""), _komorka(dowod)[:120], link))
    out.append("")
    out.append("## Wątpliwe")
    out.append("")
    out.append("Przyczyny (pozycja może mieć kilka):")
    out.append("")
    out.append("| Przyczyna | Pozycje |\n| --- | ---: |")
    for k, v in p["watpliwe_wg_przyczyny"].items():
        out.append("| %s | %d |" % (_komorka(k), v))
    out.append("")
    out.append("Pełna lista wątpliwych:")
    out.append("")
    out.append("| Źródło | Cytat | Cel | Powód (kontrola 1) | Przyczyny wątpliwości | Link |")
    out.append("| --- | --- | --- | --- | --- | --- |")
    for x in dok["watpliwe"]:
        cel = "%s %s" % (x["cel"]["akt"], x["cel"]["adres"])
        out.append("| %s %s (l. %d) | „%s” | %s | %s | %s | [md](../%s) |" % (
            x["zrodlo"]["akt"], x["zrodlo"]["adres"], x["zrodlo"]["linia"], _komorka(x["cytat"])[:100], _komorka(cel), x["powod"],
            _komorka("; ".join(x["przyczyny_watpliwosci"]))[:220], x["link"]["zrodlo_md"]))
    out.append("")
    return "\n".join(out)
