"""Parser Markdownów z `dane/` do drzewa jednostek (SPEC-KORPUS-JSON.md 1.0).

Parser nie zmienia ani jednego znaku: każda jednostka to zakres `[start, koniec)`
w tekście pliku (punkty kodowe Unicode), a JSON powstaje przez wycinanie.
Granice jednostek wyznacza maszyna stosowa na zdarzeniach z początków linii
(nagłówki, `Art.`, `§`, ustępy, punkty, litery, tiret) oraz na kilku
zdarzeniach w środku linii (ustęp lub paragraf sklejony po końcu zdania).
"""

import bisect
import re

from .identyfikatory import klucz


def segment(typ, oznaczenie):
    return "%s_%s" % (typ, klucz(oznaczenie))

TYPY_NAGLOWKOW = ("czesc", "ksiega", "tytul", "dzial", "rozdzial", "oddzial")
TYPY_LIST = ("pkt", "lit", "tiret", "podtiret")

_SLOWA_NAGLOWKOW = {
    "część": "czesc", "księga": "ksiega", "tytuł": "tytul",
    "dział": "dzial", "rozdział": "rozdzial", "oddział": "oddzial",
}
_LICZEBNIKI = {
    "PIERWSZA", "DRUGA", "TRZECIA", "CZWARTA", "PIĄTA", "SZÓSTA", "SIÓDMA",
    "ÓSMA", "DZIEWIĄTA", "DZIESIĄTA", "JEDENASTA", "DWUNASTA",
    "PIERWSZY", "DRUGI", "TRZECI", "CZWARTY", "PIĄTY", "SZÓSTY", "SIÓDMY",
    "ÓSMY", "DZIEWIĄTY", "DZIESIĄTY",
}

_PL = "a-ząćęłńóśźż"
_GORNY = r"(?:\[[0-9]+[a-z]*\]|\^\{[0-9]+[a-z]*\}|\^[0-9]+[a-z]*|[⁰¹²³⁴⁵⁶⁷⁸⁹]+)"
NUM = r"[0-9]+(?:[%s]+[0-9]+)?[%s]*%s?" % (_PL, _PL, _GORNY)
NUM_UST = r"[0-9]+(?:[a-z]+[0-9]+)?[a-z]*(?:\[[0-9]+[a-z]*\])?"
_RZYM = r"[IVXLC]+"
_JEDEN = r"(?:%s|%s)" % (NUM, _RZYM)
_FN = r"(?:\[\^[0-9]+\]|[0-9]{1,3}\))"  # przypis Markdown albo znacznik przypisu z PDF, np. „6c)12)”

RE_ART = re.compile(
    r"(?P<o>\*\*)?Art(?:\.\s*|\s+)(?P<l>%s(?:\s*[–‒−-]\s*(?:Art\.\s*)?%s)?)\.(?P<z>\*\*)?%s?(?=\s|$|[0-9§(])"
    % (_JEDEN, _JEDEN, _FN)
)
RE_ART_LUZNY = re.compile(r"Art\.?\s*(?P<l>%s)(?=\s+(?:[0-9]+[a-z]*\.|§)\s)" % NUM)
RE_ART_PODOBNY = re.compile(r"(?:\*\*)?Art(?:[.,_'·\s]|$)")
RE_PAR = re.compile(r"§\s*(?P<l>%s)\.%s?(?=\s|$|%s)" % (NUM_UST, _FN, "[A-ZĄĆĘŁŃÓŚŹŻ](?![.)])"))
RE_UST = re.compile(r"(?P<l>%s)\.%s?(?=\s|$|%s)" % (NUM_UST, _FN, "[A-ZĄĆĘŁŃÓŚŹŻ](?![.)])"))
RE_PKT = re.compile(r"(?P<l>%s)\)%s?(?=\s|$)" % (NUM_UST, _FN))
RE_LIT = re.compile(r"(?P<l>[a-z]{1,3}(?:\[[0-9]+[a-z]*\])?)\)%s?(?=\s|$)" % _FN)
RE_PODTIRET = re.compile(r"–[ \t]*–(?=\s)")
RE_TIRET = re.compile(r"–(?=\s)")
RE_WSPOLNA = re.compile(r"–\s+(?:uwzględniając|biorąc|mając|kierując\s+się|przy\s+uwzględnieniu)\b")
RE_WSPOLNA_W_LINII = re.compile(
    r"[ \t]+(?P<e>–[ \t]+(?:uwzględniając|biorąc\s+pod\s+uwagę|mając\s+na\s+(?:względzie|uwadze)|kierując\s+się|"
    r"przy\s+uwzględnieniu|z\s+uwzględnieniem)\b)"
)
RE_PO_ART = re.compile(r"[ \t]*(?P<e>(?P<par>§\s*)?(?P<l>%s)\.)%s?(?=\s|$|%s)" % (NUM_UST, _FN, "[A-ZĄĆĘŁŃÓŚŹŻ](?![.)])"))
RE_INLINE = re.compile(
    r"[.;:”](?:\[\^[0-9]+\])?[ \t]+(?P<e>(?P<par>§[ \t]*)?(?P<l>[0-9]+(?:[a-z]+[0-9]+)?[a-z]*)\.)[ \t]+(?=[A-ZĄĆĘŁŃÓŚŹŻ„(])"
)
RE_NAGLOWEK = re.compile(
    r"##\s+(?:\*\*)?(?P<t>CZĘŚĆ|Część|KSIĘGA|Księga|TYTUŁ|Tytuł|DZIAŁ|Dział|ROZDZIAŁ|Rozdział|ODDZIAŁ|Oddział)\s+"
    r"(?P<l>[IVXLC]+[A-Za-z]?(?:\[[0-9]+[a-z]*\])?|[0-9]+[a-z]*(?:\[[0-9]+[a-z]*\])?|[A-ZĄĆĘŁŃÓŚŹŻ]+(?: [a-z](?=$|\s))?)(?=$|[\s.:*\[])"
)
RE_PRZYPISY = re.compile(r"##\s+Przypisy\s*$")
RE_TERMINATOR = re.compile(
    r"(?:-{3,}\s*$|\[\^[0-9]+\]:|Prezydent Rzeczypospolitej Polskiej\s*:|Marszałek Sejmu(?: Rzeczypospolitej Polskiej)?\s*:)"
)
RE_ZAL = re.compile(
    r"(?:#+\s+)?(?:\*\*)?(?P<w>Załącznik|ZAŁĄCZNIK)(?![A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż])(?:\s+(?:nr|Nr|NR)\.?\s*(?P<n>[0-9]+[a-z]*|[IVXLC]+)(?=$|[\s.,:*\[]))?"
)
RE_ZALACZNIKI = re.compile(r"(?:#+\s+)?(?:\*\*)?(?:Załączniki|ZAŁĄCZNIKI)\b")
RE_STATUS_UCHYLONA = re.compile(
    r"\(?\s*(?:uchylon\w*|skreślon\w*|utracił\w*\s+moc\w*|utraciły\s+moc|wygasł\w*)\s*\)?\s*\.?",
    re.IGNORECASE,
)
RE_STATUS_POMINIETA = re.compile(r"\(?\s*pominięt\w*\s*\)?\s*\.?", re.IGNORECASE)
RE_KONIEC_ZDANIA = re.compile(r"[.?!](?:\[\^[0-9]+\])*(?=(\s+)[A-ZĄĆĘŁŃÓŚŹŻ„])")
RE_ZDANIE_PELNE = re.compile(r"[.?!](?:\[\^[0-9]+\])*$")
SKROTY_ZDAN = {
    "art", "ust", "pkt", "lit", "poz", "nr", "zm", "późn", "dz", "tj", "np", "ds", "św", "im",
    "prof", "dr", "godz", "tys", "mln", "mld", "zł", "ok", "tzw", "tzn", "ww", "wg", "pt",
    "rozdz", "str", "dot", "sygn", "ul", "al", "pl", "gr", "kg", "km", "ha", "proc", "ppkt",
    "tir", "zd", "poj", "op", "par", "sp", "gm", "pow", "woj", "tab", "zał", "urz", "itp",
    "itd", "lp", "pkt", "inż", "mgr", "hab", "kpt", "płk", "gen", "red", "wyd", "por", "zob",
    "ob", "cyt", "kl", "jw", "nast",
}


_JEDNOSTKI_PO_LICZBIE = {"zł", "r", "gr", "tys", "mln", "mld", "kg", "km", "ha", "proc"}


class Jednostka(object):
    __slots__ = ("typ", "oznaczenie", "start", "koniec_etykiety", "koniec", "dzieci",
                 "rodzic", "ostatnie", "status", "id")

    def __init__(self, typ, oznaczenie, start, koniec_etykiety, rodzic):
        self.typ = typ
        self.oznaczenie = oznaczenie
        self.start = start
        self.koniec_etykiety = koniec_etykiety
        self.koniec = None
        self.dzieci = []
        self.rodzic = rodzic
        self.ostatnie = {}
        self.status = "obecna"
        self.id = None


def _rzymska(s):
    wart = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
    suma = 0
    for i, z in enumerate(s):
        w = wart[z]
        suma += -w if i + 1 < len(s) and wart[s[i + 1]] > w else w
    return suma


_RE_KLUCZ_NUM = re.compile(r"([0-9]+)([%s0-9]*?)(?:\[([0-9]+)([a-z]*)\])?" % _PL)


def _przyrostek(s):
    """„c10” -> ((0, 'c'), (1, 10)): litery i cyfry porównywane osobno (8c9 < 8c10 < 8d)."""
    return tuple((0, x) if not x.isdigit() else (1, int(x)) for x in re.findall(r"[0-9]+|[^0-9]+", s))


def klucz_kolejnosci(typ, oznaczenie):
    """Klucz porządkowy etykiety; None, gdy nie da się go wyznaczyć."""
    if typ == "lit":
        m = re.fullmatch(r"([a-z])([a-z]*)(?:\[([0-9]+)([a-z]*)\])?", oznaczenie)
        if not m:
            return None
        return (ord(m.group(1)) - ord("a"), _przyrostek(m.group(2)), int(m.group(3) or 0), m.group(4) or "")
    if re.fullmatch(_RZYM, oznaczenie):
        return (_rzymska(oznaczenie), (), 0, "")
    m = _RE_KLUCZ_NUM.fullmatch(oznaczenie)
    if not m:
        return None
    return (int(m.group(1)), _przyrostek(m.group(2)), int(m.group(3) or 0), m.group(4) or "")


def _litery(przyrostek):
    if all(rodzaj == 0 for rodzaj, _ in przyrostek):
        return "".join(x for _, x in przyrostek)
    return None


def _nastepny(ost, k):
    """Czy `k` to bezpośredni następnik `ost` (2 po 1, 1a po 1, 1b po 1a)."""
    if k[2] or k[3]:
        return False
    if k[0] == ost[0] + 1 and k[1] == ():
        return True
    if k[0] == ost[0] and k[1] and k[1][-1][0] == 1:  # 8c1 po 8c, 8c5 po 8c4 (utracony indeks górny)
        if k[1] == ost[1] + ((1, 1),):
            return True
        if ost[1] and len(k[1]) == len(ost[1]) and k[1][:-1] == ost[1][:-1] and ost[1][-1][0] == 1:
            return k[1][-1][1] == ost[1][-1][1] + 1
    kl, ol = _litery(k[1]), _litery(ost[1])
    if k[0] != ost[0] or not kl or ol is None:
        return False
    if ol == "":
        return kl == "a"
    return kl == ol[:-1] + chr(ord(ol[-1]) + 1) or kl == ol + "a"


class WynikParsowania(object):
    def __init__(self, tekst, korzen, ostrzezenia, pokrycie, koniec_parsowania):
        self.tekst = tekst
        self.korzen = korzen
        self.ostrzezenia = ostrzezenia
        self.pokrycie = pokrycie
        self.koniec_parsowania = koniec_parsowania


class Parser(object):
    def __init__(self, tekst):
        self.t = tekst
        self.korzen = Jednostka("korzen", None, 0, 0, None)
        self.stos = [self.korzen]
        self.ostrzezenia = []
        self._starty_linii = [0] + [m.end() for m in re.finditer("\n", tekst)]
        self.bilans_cudzyslowu = 0
        self.linia_cudzyslowu = None
        self.byl_art = False
        self.w_zalaczniku = False
        self.poprzednia_naglowek = False
        self.zakresy_techniczne = []  # linie terminatorów do miary pokrycia
        self.koniec_parsowania = len(tekst)
        self.porzadek_naglowkow = list(TYPY_NAGLOWKOW)
        self._poz_linii = 0

    # --- narzędzia ---------------------------------------------------------

    def nr_linii(self, poz):
        return bisect.bisect_right(self._starty_linii, poz)

    def ostrzez(self, kod, poz, komunikat):
        self.ostrzezenia.append({"kod": kod, "linia": self.nr_linii(poz), "komunikat": komunikat})

    def _zamknij(self, j, poz):
        k = poz
        while k > j.koniec_etykiety and self.t[k - 1].isspace():
            k -= 1
        j.koniec = k

    def zamknij_do(self, warunek, poz):
        while len(self.stos) > 1 and not warunek(self.stos[-1]):
            self._zamknij(self.stos.pop(), poz)

    def zamknij_wszystko(self, poz):
        self.zamknij_do(lambda j: False, poz)

    def otworz(self, typ, oznaczenie, start, koniec_etykiety):
        rodzic = self.stos[-1]
        j = Jednostka(typ, oznaczenie, start, koniec_etykiety, rodzic)
        rodzic.dzieci.append(j)
        if oznaczenie is not None:
            k = klucz_kolejnosci(typ, oznaczenie)
            if k is not None:
                rodzic.ostatnie[typ + "#"] = rodzic.ostatnie.get(typ)
                rodzic.ostatnie[typ] = k
                rodzic.ostatnie.setdefault(typ + "*", set()).add(k)
        self.stos.append(j)
        return j

    def najblizszy(self, typy):
        for j in reversed(self.stos):
            if j.typ in typy:
                return j
        return None

    def _pasuje_kolejnosc(self, rodzic, typ, oznaczenie, wersja=False):
        """Czy etykieta pasuje do numeracji rodzica.

        `wersja`: linia zaczyna się od `[` albo `<` (brzmienie dotychczasowe / przyszłe w tekście U),
        więc dopuszczamy powtórzenie numeru. Jeden fałszywy skok (np. „§ 31.” zamiast § 3¹)
        nie blokuje dalszej numeracji: porównujemy też z przedostatnią etykietą.
        """
        k = klucz_kolejnosci(typ, oznaczenie)
        if k is None:
            return False
        ost = rodzic.ostatnie.get(typ)
        if ost is None:
            if k[0] <= (2 if typ == "lit" else 3):
                return True
            return self._poprzednik_sklejony(rodzic, typ, k)
        if (k > ost or (wersja and k == ost)) and k[0] - ost[0] <= 30:
            return True
        if typ in ("pkt", "lit") and k[0] == (0 if typ == "lit" else 1) and k[1] == () \
                and self._znak_przed(self._poz_linii, rodzic) == ":":
            return True  # nowe wyliczenie w tym samym rodzicu (po wprowadzeniu z dwukropkiem)
        przed = rodzic.ostatnie.get(typ + "#")
        return przed is not None and ost[0] - przed[0] > 1 and k > przed and k[0] - przed[0] <= 2

    # --- przebieg główny ---------------------------------------------------

    def parsuj(self):
        t = self.t
        poz = 0
        if t.lstrip("﻿").startswith("---"):
            m = re.compile(r"^---[ \t]*\r?$", re.M)
            pierwsze = m.search(t)
            drugie = m.search(t, pierwsze.end()) if pierwsze else None
            if drugie:
                poz = drugie.end()
        self._ustal_porzadek_naglowkow(poz)
        tresc = t[poz:]
        # Skład bez cudzysłowów drukarskich (stare PDF T, OCR): cytaty w "…", bilans liczony parzystością.
        self.cudzyslow_prosty = tresc.count("„") < 3 and tresc.count('"') >= 6
        n = len(t)
        while poz < n:
            k = t.find("\n", poz)
            if k == -1:
                k = n
            if not self._linia(poz, t[poz:k].rstrip("\r")):
                self.koniec_parsowania = poz
                break
            poz = k + 1
        self.zamknij_wszystko(self.koniec_parsowania)
        if not any(self._iter_typ("art")):
            self.ostrzez("brak_artykulow", 0, "nie rozpoznano żadnego artykułu")
        if self.bilans_cudzyslowu > 0:
            self.ostrzez("cudzyslow_niezamkniety", self._starty_linii[self.linia_cudzyslowu - 1],
                         "cudzysłów otwarty w linii %d nie został zamknięty do końca tekstu" % self.linia_cudzyslowu)
        return WynikParsowania(t, self.korzen, self.ostrzezenia, self._pokrycie(), self.koniec_parsowania)

    def _iter_typ(self, typ, j=None):
        j = j or self.korzen
        for d in j.dzieci:
            if d.typ == typ:
                yield d
            for x in self._iter_typ(typ, d):
                yield x

    def _ustal_porzadek_naglowkow(self, od):
        pierwszy = {}
        for m in re.finditer(r"^##[^\n]*", self.t[od:], re.M):
            mn = RE_NAGLOWEK.match(m.group(0))
            if mn:
                typ = _SLOWA_NAGLOWKOW[mn.group("t").lower()]
                pierwszy.setdefault(typ, m.start())
        if "ksiega" in pierwszy and "czesc" in pierwszy and pierwszy["ksiega"] < pierwszy["czesc"]:
            self.porzadek_naglowkow = ["ksiega", "czesc", "tytul", "dzial", "rozdzial", "oddzial"]

    def _aktualizuj_cudzyslow(self, poz, linia):
        przed = self.bilans_cudzyslowu
        if self.cudzyslow_prosty:
            # Otwarcie tylko dla cytatu nowelizacyjnego: linia zaczyna się od " po wprowadzeniu z dwukropkiem.
            if linia.count('"') % 2:
                if przed:
                    self.bilans_cudzyslowu = 0
                elif linia.lstrip("*").startswith('"') and re.search(r"(?:brzmieni[eu]|następując\w+)\s*:\s*$",
                                                                     self.t[max(0, poz - 300):poz]):
                    self.bilans_cudzyslowu = 1
        else:
            self.bilans_cudzyslowu = max(0, przed + linia.count("„") - linia.count("”"))
            if przed == 0 and self.bilans_cudzyslowu > 0 and re.search(r"”[.,;:)]*\s*$", linia):
                self.bilans_cudzyslowu = 0  # zagnieżdżony cudzysłów w jednej linii („ustawą „lokal za grunt”;)
        if przed == 0 and self.bilans_cudzyslowu > 0:
            self.linia_cudzyslowu = self.nr_linii(poz)
            wstep = self.t[max(0, poz - 300):poz + max(linia.find("„"), linia.find('"'), 0)]
            self.cytat_nowelizacyjny = re.search(r"(?:brzmieni[eu]|następując\w+)\s*:\s*$", wstep) is not None

    cytat_nowelizacyjny = False
    cudzyslow_prosty = False

    def _kolejny_artykul_pogrubiony(self, linia):
        """„**Art. N.**” z numerem następnym po ostatnim artykule tekstu głównego: w składzie PDF T etykiety
        artykułów tekstu głównego są pogrubione, a w cytatach nie, więc niezamknięty cudzysłów się tu kończy."""
        m = RE_ART.match(linia)
        if not m or not m.group("o") or self._ostatni_art is None or re.search(r"[–‒−-]", m.group("l")):
            return False
        k = klucz_kolejnosci("art", m.group("l"))
        return k is not None and _nastepny(self._ostatni_art, k)

    def _cytat_nowelizacyjny_trwa(self, poz):
        """Nagłówek wewnątrz cytatu nowelizacyjnego („dział IV otrzymuje brzmienie: „Dział IV …”).

        Cytat po „otrzymuje brzmienie:” / „w brzmieniu:” trwa przez nagłówki, jeśli dalej w pliku się zamyka;
        w innym razie (np. OCR zgubił „”) nagłówek wymusza zamknięcie, jak dotąd.
        """
        if not self.cytat_nowelizacyjny:
            return False
        bilans = self.bilans_cudzyslowu
        for linia in self.t[poz:self.koniec_parsowania].split("\n"):
            if RE_PRZYPISY.match(linia):
                return False
            if self.cudzyslow_prosty:
                bilans = (bilans + linia.count('"')) % 2
                if bilans == 0:
                    return True
                continue
            bilans += linia.count("„") - linia.count("”")
            if bilans <= 0:
                return True
        return False

    def _linia(self, poz, linia):
        """Przetwarza jedną linię. Zwraca False, gdy parsowanie ma się zakończyć."""
        if not linia.strip():
            return True
        if RE_PRZYPISY.match(linia):
            self.zamknij_wszystko(poz)
            return False
        if self.bilans_cudzyslowu > 0:
            if linia.startswith("## ") and not self._cytat_nowelizacyjny_trwa(poz):
                self.ostrzez("cudzyslow_niezamkniety", poz,
                             "cudzysłów otwarty w linii %d zamknięty wymuszenie przed nagłówkiem" % self.linia_cudzyslowu)
                self.bilans_cudzyslowu = 0
            elif self._kolejny_artykul_pogrubiony(linia):
                self.ostrzez("cudzyslow_niezamkniety", poz,
                             "cudzysłów otwarty w linii %d zamknięty wymuszenie przed pogrubionym kolejnym artykułem"
                             % self.linia_cudzyslowu)
                self.bilans_cudzyslowu = 0
            else:
                self._aktualizuj_cudzyslow(poz, linia)
                self.poprzednia_naglowek = False
                return True
        if RE_TERMINATOR.match(linia):
            self.zamknij_wszystko(poz)
            self.zakresy_techniczne.append((poz, poz + len(linia)))
            self.poprzednia_naglowek = False
            return True
        byl_naglowek = self.poprzednia_naglowek
        self.poprzednia_naglowek = False

        mn = RE_NAGLOWEK.match(linia)
        if mn and not self.w_zalaczniku:
            ozn = mn.group("l")
            slowo = re.fullmatch(r"[A-ZĄĆĘŁŃÓŚŹŻ]+(?: [a-z])?", ozn) and not re.fullmatch(r"[IVXLC]+[A-Za-z]?", ozn)
            if not (slowo and ozn not in _LICZEBNIKI and byl_naglowek):
                self._naglowek(poz, linia, _SLOWA_NAGLOWKOW[mn.group("t").lower()], ozn)
                self.poprzednia_naglowek = True
                return True
        if self.byl_art:
            if RE_ZALACZNIKI.match(linia):
                self.zamknij_wszystko(poz)
                self.w_zalaczniku = False
                self.zakresy_techniczne.append((poz, poz + len(linia)))
                return True
            mz = RE_ZAL.match(linia)
            if mz and "do obwieszczenia" not in linia[:120]:
                self.zamknij_wszystko(poz)
                self.otworz("zal", mz.group("n") or mz.group("w"), poz, poz + mz.end())
                self.w_zalaczniku = True
                self._aktualizuj_cudzyslow(poz, linia)
                return True
        if self.w_zalaczniku:
            self._aktualizuj_cudzyslow(poz, linia)
            return True

        self._poz_linii = poz
        start_reszty = self._etykieta_na_poczatku(poz, linia)
        if start_reszty == 0:
            self._akapit_po_liscie(poz, linia)
        self._etykiety_w_linii(poz, linia, start_reszty)
        self._wspolna_w_linii(poz, linia, start_reszty)
        self._aktualizuj_cudzyslow(poz, linia)
        return True

    def _naglowek(self, poz, linia, typ, ozn):
        ranga = self.porzadek_naglowkow.index(typ)

        def zostaw(j):
            return j.typ in TYPY_NAGLOWKOW and self.porzadek_naglowkow.index(j.typ) < ranga

        self.zamknij_do(zostaw, poz)
        self.otworz(typ, ozn, poz, poz + len(linia))

    def _etykieta_na_poczatku(self, poz, linia):
        """Rozpoznaje etykietę na początku linii. Zwraca indeks w linii za etykietą (0, gdy brak)."""
        p = 1 if linia[:1] in "<[" else 0
        wersja = p == 1
        m = RE_ART.match(linia, p) or RE_ART_LUZNY.match(linia, p)
        if m:
            ozn = m.group("l")
            self.zamknij_do(lambda j: j.typ in TYPY_NAGLOWKOW, poz)
            k = klucz_kolejnosci("art", ozn) if not re.search(r"[–‒−-]", ozn) else None
            ost = self._ostatni_art
            if k is not None and ost is not None and (k < ost or (k == ost and not wersja)):
                self.ostrzez("kolejnosc_art", poz, "art. %s po art. o wyższym lub równym numerze" % ozn)
            if k is not None:
                self._ostatni_art = k
            j = self.otworz("art", ozn, poz, poz + m.end())
            self.byl_art = True
            koniec = m.end()
            mp = RE_PO_ART.match(linia, koniec)
            if mp:
                typ = "par" if mp.group("par") else "ust"
                if self._pasuje_kolejnosc(j, typ, mp.group("l")):
                    self.otworz(typ, mp.group("l"), poz + mp.start("e"), poz + mp.end())
                    return mp.end()
            return koniec

        if RE_ART_PODOBNY.match(linia, p):
            self.ostrzez("art_nierozpoznany", poz, "linia zaczyna się od „Art”, ale etykieta nie została rozpoznana: %r" % linia[:60])

        for typ, wzor in (("par", RE_PAR), ("ust", RE_UST)):
            m = wzor.match(linia, p)
            if m:
                art = self.najblizszy(("art",))
                if art is None:
                    return 0
                if not self._pasuje_kolejnosc(art, typ, m.group("l"), wersja):
                    k = klucz_kolejnosci(typ, m.group("l"))
                    uzyte = art.ostatnie.get(typ + "*", set())
                    if k is None or k in uzyte or not uzyte or k[0] > max(uzyte)[0] + 30:
                        self.ostrzez("etykieta_poza_kolejnoscia", poz, "%s %s potraktowano jako tekst" % (typ, m.group("l")))
                        return 0
                    self.ostrzez("kolejnosc_jednostek", poz, "%s %s po %s %s (kolejność ze źródła zachowana)" % (
                        typ, m.group("l"), typ, art.ostatnie.get(typ)))
                self.zamknij_do(lambda j: j is art, poz)
                self.otworz(typ, m.group("l"), poz, poz + m.end())
                return m.end()

        m = RE_PKT.match(linia, p)
        if m:
            kont = self.najblizszy(("ust", "par", "art"))
            if kont is None:
                return 0
            if not self._pasuje_kolejnosc(kont, "pkt", m.group("l"), wersja):
                self.ostrzez("etykieta_poza_kolejnoscia", poz, "pkt %s potraktowano jako tekst" % m.group("l"))
                return 0
            self.zamknij_do(lambda j: j is kont, poz)
            self.otworz("pkt", m.group("l"), poz, poz + m.end())
            return m.end()

        m = RE_LIT.match(linia, p)
        if m:
            kont = self.najblizszy(("pkt", "ust", "par", "art"))
            if kont is None:
                return 0
            if not self._pasuje_kolejnosc(kont, "lit", m.group("l"), wersja):
                self.ostrzez("etykieta_poza_kolejnoscia", poz, "lit. %s potraktowano jako tekst" % m.group("l"))
                return 0
            self.zamknij_do(lambda j: j is kont, poz)
            self.otworz("lit", m.group("l"), poz, poz + m.end())
            return m.end()

        if RE_WSPOLNA.match(linia):
            self._czesc_wspolna(poz, wszystkie=True)
            return 0

        m = RE_PODTIRET.match(linia)
        if m:
            kont = self.najblizszy(("tiret",))
            if kont is not None and self._poprzedza_wyliczenie(poz, kont, "podtiret"):
                self.zamknij_do(lambda j: j is kont, poz)
                self.otworz("podtiret", None, poz, poz + m.end())
                return m.end()
            return 0

        m = RE_TIRET.match(linia)
        if m:
            kont = self.najblizszy(("lit", "pkt", "ust", "par", "art"))
            if kont is not None and self._poprzedza_wyliczenie(poz, kont, "tiret"):
                self.zamknij_do(lambda j: j is kont, poz)
                self.otworz("tiret", None, poz, poz + m.end())
                return m.end()
            self._czesc_wspolna(poz)
            return 0
        return 0

    def _czesc_wspolna(self, poz, wszystkie=False):
        """„– …” po wyliczeniu, które nie jest tiret: część wspólna należy do rodzica listy.

        Zwykła część wspólna zamyka tylko najgłębszą listę (po literach wraca do punktu, jak w HTML ELI).
        Wytyczne upoważnienia („– uwzględniając…”, „– mając na względzie…”) zamykają wszystkie listy.
        """
        if self.stos[-1].typ in TYPY_LIST:
            if self._dalej_ta_sama_lista(poz):
                return  # „– …” w środku pozycji (dalej kolejna pozycja tej samej listy): ciąg dalszy, nie część wspólna
            if wszystkie:
                self.zamknij_do(lambda j: j.typ not in TYPY_LIST, poz)
            else:
                rodzic = self.stos[-1].rodzic
                self.zamknij_do(lambda j: j is rodzic, poz)

    _ostatni_art = None

    def _nastepna_linia(self, poz):
        """Następna niepusta linia po linii zaczynającej się w `poz` (bez końcowego CR)."""
        t = self.t
        k = t.find("\n", poz)
        while k != -1:
            nast = t.find("\n", k + 1)
            linia = t[k + 1:nast if nast != -1 else len(t)].rstrip("\r")
            if linia.strip():
                return linia
            k = nast
        return ""

    def _dalej_ta_sama_lista(self, poz):
        """Czy następna niepusta linia to kolejna pozycja listy, w której stoi bieżąca jednostka."""
        j = self.stos[-1]
        if j.typ not in ("pkt", "lit") or j.oznaczenie is None:
            return False
        linia = self._nastepna_linia(poz)
        p = 1 if linia[:1] in "<[" else 0
        m = (RE_PKT if j.typ == "pkt" else RE_LIT).match(linia, p)
        if not m:
            return False
        k, ost = klucz_kolejnosci(j.typ, m.group("l")), klucz_kolejnosci(j.typ, j.oznaczenie)
        return k is not None and ost is not None and _nastepny(ost, k)

    def _akapit_po_liscie(self, poz, linia):
        """Akapit bez etykiety po zakończonej pozycji listy („…. ” + wielka litera) należy do rodzica listy,
        o ile dalej nie ma kolejnej pozycji tej samej listy (wtedy to wielozdaniowa pozycja)."""
        j = self.stos[-1]
        if j.typ not in ("pkt", "lit") or self.bilans_cudzyslowu:
            return
        if not re.match(r"[A-ZĄĆĘŁŃÓŚŹŻ](?![.)])", linia) or RE_ART_PODOBNY.match(linia):
            return
        if self._znak_przed(poz, j) != "." or self._dalej_ta_sama_lista(poz):
            return
        self.zamknij_do(lambda x: x is j.rodzic, poz)

    def _wspolna_w_linii(self, poz, linia, od):
        """Wytyczne upoważnienia doklejone na końcu ostatniej pozycji listy („…; 2) zakres – mając na względzie…”)."""
        if self.stos[-1].typ not in TYPY_LIST or od == 0:
            return
        if "„" in linia or self._dalej_ta_sama_lista(poz):
            return
        m = RE_WSPOLNA_W_LINII.search(linia, od)
        if m:
            self.zamknij_do(lambda j: j.typ not in TYPY_LIST, poz + m.start("e"))

    def _poprzednik_sklejony(self, rodzic, typ, k):
        """Pierwsza rozpoznana etykieta listy z wyższym numerem jest dopuszczalna, gdy jej poprzednik
        stoi sklejony w tekście rodzica (np. „… 6) …” w tej samej linii co wprowadzenie)."""
        if k[1] != () or k[2]:
            return False
        tekst = self.t[rodzic.koniec_etykiety:self._poz_linii]
        if typ == "lit":
            wzor = r"(?:^|\s)%s\)\s" % chr(ord("a") + k[0] - 1)
        elif typ == "pkt":
            wzor = r"(?:^|\s)%d\)\s" % (k[0] - 1)
        elif typ == "par":
            wzor = r"§\s*%d\.\s" % (k[0] - 1)
        else:
            wzor = r"(?:^|\s)%d\.\s" % (k[0] - 1)
        return re.search(wzor, tekst) is not None

    def _znak_przed(self, poz, kont):
        k = poz
        while k > kont.koniec_etykiety and self.t[k - 1].isspace():
            k -= 1
        return self.t[k - 1] if k > kont.koniec_etykiety else ""

    def _poprzedza_wyliczenie(self, poz, kont, typ):
        """Pierwsze tiret wymaga wprowadzenia z dwukropkiem, kolejne idą po znaku kończącym pozycję."""
        poprzedni = self._znak_przed(poz, kont)
        if any(d.typ == typ for d in kont.dzieci):
            return poprzedni in ":;,.”"
        return poprzedni == ":"

    def _etykiety_w_linii(self, poz, linia, od):
        """Ustępy i paragrafy sklejone w jednej linii po końcu zdania (np. Konstytucja, art. 4)."""
        if self.najblizszy(("art",)) is None:
            return
        for m in RE_INLINE.finditer(linia, max(od - 1, 0)):
            if m.start() < od - 1:
                continue
            przed = linia[:m.start("e")]
            if przed.count("„") > przed.count("”"):
                continue
            slowo = re.search(r"(\S*)[.;:”](?:\[\^[0-9]+\])?[ \t]*$", przed)
            if slowo and slowo.group(1) in _JEDNOSTKI_PO_LICZBIE \
                    and re.search(r"[0-9][ \t]+\S+[.;:”](?:\[\^[0-9]+\])?[ \t]*$", przed):
                pass  # „… 3000 zł. 2. Opłata”, „… 2020 r. 2. Organ”: koniec zdania po kwocie lub dacie
            elif slowo and (slowo.group(1).lower() in SKROTY_ZDAN or slowo.group(1) in ("§", "r", "Nr")
                          or (len(slowo.group(1)) <= 1 and not slowo.group(1).isdigit())):
                continue  # „ust. 2. Przepis” — numer po skrócie, nie nowy ustęp
            art = self.najblizszy(("art",))
            typ = "par" if m.group("par") else "ust"
            k = klucz_kolejnosci(typ, m.group("l"))
            ost = art.ostatnie.get(typ)
            if k is None or ost is None or not _nastepny(ost, k):
                continue
            start = poz + m.start("e")
            self.zamknij_do(lambda j: j is art, start)
            self.otworz(typ, m.group("l"), start, poz + m.end("e"))

    # --- miara pokrycia -----------------------------------------------------

    def _pokrycie(self):
        """Udział znaków niebiałych od pierwszego artykułu do końca treści, które leżą w art./zał.

        Linie nagłówków z nazwami i linie techniczne (podpis, `---`, przypisy) nie liczą się jako braki.
        """
        arty = list(self._iter_typ("art"))
        if not arty:
            return 0.0
        od, do = arty[0].start, self.koniec_parsowania
        pokryte = []
        for j in list(self._iter_typ("art")) + list(self._iter_typ("zal")):
            pokryte.append((j.start, j.koniec))
        for typ in TYPY_NAGLOWKOW:
            for j in self._iter_typ(typ):
                koniec = j.dzieci[0].start if j.dzieci else j.koniec
                pokryte.append((j.start, koniec))
        pokryte.extend(self.zakresy_techniczne)
        pokryte.sort()
        t = self.t
        wszystkie = sum(1 for z in t[od:do] if not z.isspace())
        if not wszystkie:
            return 1.0
        braki = 0
        kursor = od
        for a, b in pokryte + [(do, do)]:
            a, b = max(a, od), min(b, do)
            if a > kursor:
                braki += sum(1 for z in t[kursor:a] if not z.isspace())
            kursor = max(kursor, b)
        return round(1 - braki / wszystkie, 4)


def parsuj(tekst):
    return Parser(tekst).parsuj()


# --- status, zdania, identyfikatory -------------------------------------------


def _tresc_po_etykiecie(t, j):
    s = t[j.koniec_etykiety:j.koniec]
    s = re.sub(r"\[\^[0-9]+\]|\*\*", "", s)
    return s.strip()


def ustal_status(t, j):
    if j.dzieci or j.typ in TYPY_NAGLOWKOW:
        return "obecna"
    tresc = _tresc_po_etykiecie(t, j)
    if RE_STATUS_UCHYLONA.fullmatch(tresc):
        return "uchylona"
    if RE_STATUS_POMINIETA.fullmatch(tresc):
        return "pominieta"
    return "obecna"


def _kandydaci_zdan(t, s, e):
    """Dzieli [s, e) na kandydatów zdań. Zwraca listę (start, koniec, pełne)."""
    while s < e and t[s].isspace():
        s += 1
    while e > s and t[e - 1].isspace():
        e -= 1
    if s >= e:
        return []
    wynik = []
    kursor = s
    for m in RE_KONIEC_ZDANIA.finditer(t, s, e):
        if m.start() < kursor:
            continue
        przed = t[kursor:m.start()]
        mt = re.search(r"(\S+)$", przed)
        if not mt:
            continue
        slowo = mt.group(1).lstrip("(„")
        if not slowo:
            continue
        if "." in slowo or slowo.lower() in SKROTY_ZDAN or len(slowo) == 1:
            continue
        if re.fullmatch(r"[0-9IVXLC]+[a-z]?", slowo):
            continue
        wynik.append((kursor, m.end(), True))
        kursor = m.end() + len(m.group(1))
    wynik.append((kursor, e, bool(RE_ZDANIE_PELNE.search(t[kursor:e]))))
    return wynik


TYPY_POZYCJI_WYLICZENIA = ("pkt", "lit", "tiret", "podtiret")


def zdania(t, j):
    """Zdania jednostki jako lista (start, koniec) w tekście pliku."""
    if j.status != "obecna" or j.typ in TYPY_NAGLOWKOW or j.typ in ("zal", "zd"):
        return []
    tekst = t[j.start:j.koniec]
    if "„" in tekst or re.search(r"(?m)^\|", tekst) or "\n[^" in tekst:
        return []
    granice = [j.koniec_etykiety] + [x for d in j.dzieci for x in (d.start, d.koniec)] + [j.koniec]
    wynik = []
    for i in range(0, len(granice), 2):
        kandydaci = _kandydaci_zdan(t, granice[i], granice[i + 1])
        if not kandydaci:
            continue
        if not j.dzieci and not kandydaci[-1][2]:
            return []  # pozycja wyliczenia kończąca się średnikiem lub przecinkiem
        if i > 0 or j.typ in TYPY_POZYCJI_WYLICZENIA:
            # ciąg dalszy zdania biegnącego przez listę: tekst po liście albo pozycja wyliczenia,
            # która kontynuuje wprowadzenie rodzica (np. KC art. 216 § 2 pkt 2); dalsze pełne zdania zostają
            kandydaci = kandydaci[1:]
        wynik.extend((a, b) for a, b, pelne in kandydaci if pelne)
    return wynik


class Rejestr(object):
    """Pierwszy przydział ID w wydaniu: kolizje dostają ~2, ~3 (reguła 6)."""

    def __init__(self):
        self.uzyte = set()
        self.kolizje = []

    def nadaj(self, id_bazowe, jednostka):
        if id_bazowe not in self.uzyte:
            self.uzyte.add(id_bazowe)
            return id_bazowe
        k = 2
        while "%s~%d" % (id_bazowe, k) in self.uzyte:
            k += 1
        nowe = "%s~%d" % (id_bazowe, k)
        self.uzyte.add(nowe)
        self.kolizje.append((id_bazowe, nowe, jednostka))
        return nowe


def do_json(wynik, prefiks):
    """Buduje listę `tresc` (słowniki zgodne ze schematem) i listę kolizji."""
    t = wynik.tekst
    rejestr = Rejestr()

    def zbuduj(j, sciezka_naglowkow, id_rodzica):
        j.status = ustal_status(t, j)
        if j.typ in TYPY_NAGLOWKOW:
            baza = "%s.%s" % (sciezka_naglowkow, segment(j.typ, j.oznaczenie))
        elif j.typ in ("art", "zal"):
            baza = "%s.%s" % (prefiks, segment(j.typ, j.oznaczenie))
        else:
            baza = None  # tiret / podtiret: nadaje rodzic
        j.id = rejestr.nadaj(baza, j) if baza else j.id
        nowa_sciezka = j.id if j.typ in TYPY_NAGLOWKOW else sciezka_naglowkow
        liczniki = {}
        for d in j.dzieci:
            if d.typ in ("tiret", "podtiret"):
                liczniki[d.typ] = liczniki.get(d.typ, 0) + 1
                d.id = rejestr.nadaj("%s.%s_%d" % (j.id, d.typ, liczniki[d.typ]), d)
            elif d.typ not in TYPY_NAGLOWKOW and d.typ not in ("art", "zal"):
                d.id = rejestr.nadaj("%s.%s" % (j.id, segment(d.typ, d.oznaczenie)), d)
        dzieci = []
        for d in j.dzieci:
            dzieci.append({
                "zakres": {"od": d.start - j.start, "do": d.koniec - j.start},
                "jednostka": zbuduj(d, nowa_sciezka, j.id),
            })
        zd = zdania(t, j)
        if zd:
            wszystkie = [(d["zakres"]["od"], d) for d in dzieci]
            for n, (a, b) in enumerate(zd, 1):
                wpis = {
                    "zakres": {"od": a - j.start, "do": b - j.start},
                    "jednostka": {
                        "id": rejestr.nadaj("%s.zd_%d" % (j.id, n), None),
                        "typ": "zd", "oznaczenie": None, "status": "obecna",
                        "tekst": t[a:b], "dzieci": [],
                    },
                }
                wszystkie.append((a - j.start, wpis))
            wszystkie.sort(key=lambda x: x[0])
            dzieci = [x[1] for x in wszystkie]
        return {
            "id": j.id,
            "typ": j.typ,
            "oznaczenie": j.oznaczenie,
            "status": j.status,
            "tekst": t[j.start:j.koniec],
            "dzieci": dzieci,
        }

    tresc = []
    kursor = 0
    for j in wynik.korzen.dzieci:
        if j.start > kursor:
            tresc.append(t[kursor:j.start])
        tresc.append(zbuduj(j, prefiks, prefiks))
        kursor = j.koniec
    if kursor < len(t):
        tresc.append(t[kursor:])
    return tresc, rejestr.kolizje
