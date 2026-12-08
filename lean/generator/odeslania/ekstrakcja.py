"""Ekstrakcja odesłań z jednego aktu.

Dla każdej jednostki treści (art, ust, §, pkt, lit, tiret) skanujemy jej tekst
własny: tekst minus dzieci (z wyjątkiem zdań), bez etykiety, przypisów i
nagłówków. Maskujemy znakiem `\\x00`, więc offsety zostają zgodne z plikiem
Markdown. Każde wyrażenie adresowe daje po jednej krawędzi na cel, ze wspólnym
identyfikatorem wystąpienia.
"""

import itertools
import re

from . import akty as A
from . import wzorce as W
from .korpus import JEDNOSTKI_TRESCI, adres_czytelny, link_html

MASKA = "\x00"

RE_ETYKIETA = {
    "art": re.compile(r"Art\.\s*[\w\[\]^]+\.\s*"),
    "ust": re.compile(r"<?[\w\[\]]+\.\s*"),
    "par": re.compile(r"§\s*[\w\[\]]+\.\s*"),
    "pkt": re.compile(r"<?[\w\[\]]+\)\s*"),
    "lit": re.compile(r"<?[\w\[\]]+\)\s*"),
    "tiret": re.compile(r"(?:[–-]\s*)+"),
    "podtiret": re.compile(r"(?:[–-]\s*)+"),
}
RE_CUDZYSLOW = re.compile("[„”]")
RE_CUDZYSLOW_LUB_POLECENIE = re.compile(
    r"[„”]|(?<=\n)[ \t]*(?:\d+[a-z]{0,3}|[a-z]{1,2})\)\s+(?=(?:w\s+(?:art\.|§|ust\.|pkt|lit\.|tiret|części|załącznik|tytule|odnośniku)|"
    r"po\s+(?:art\.|§|ust\.|pkt|lit\.|wyraz)|uchyla\s|skreśla\s|dodaje\s|użyt\w+\s|art\.\s*\d|§\s*\d|ust\.\s*\d|pkt\s*\d|lit\.\s*[a-z]\b))"
)
RE_PO_ZAMKNIECIU = re.compile(r"”[;,.]?\s*$")
# etykiety nowych jednostek w cytowanym brzmieniu („Art. 5a. 1.”, „§ 2.”, „3)”) nie są odesłaniami
# v2: ogólna alternatywa obejmuje tylko numery i litery wyliczeń („3.”, „3)”, „a)”), a nie słowa
# kluczowe („art.” na początku cytatu „art. 84 ust. 3 ustawy…” to odesłanie, nie etykieta).
RE_ETYKIETA_W_CYTACIE = re.compile(
    r"(?:(?<=\x00)|(?<=\n))[ \t]*(?:Art\.\s*[\w\[\]]+\.(?:\s*§\s*[\w\[\]]+\.|\s*[\w\[\]]+\.(?=\s))?|§\s*[\w\[\]]+\.|"
    r"\d+[a-z]{0,4}(?:\[\d+\])?[.)](?=\s)|[a-z]{1,3}(?:\[\d+\])?\)(?=\s))"
)
# v2: etykieta artykułu albo paragrafu na początku wiersza wewnątrz tekstu własnego (zlane jednostki,
# np. „Art. 121. W ustawie …” wchłonięty przez poprzednią literę) nie jest odesłaniem.
RE_ETYKIETA_W_LINII = re.compile(r"(?m)(?<=\n)[ \t]*(?:Art\.\s*\d+[a-z]{0,4}(?:\[\d+\])?\.|§\s*\d+[a-z]{0,4}(?:\[\d+\])?\.)(?=\s)")
RE_PRZYPIS = re.compile(r"\[\^\d+\](?::[^\n]*)?")
RE_NAGLOWEK = re.compile(r"^(?:#+ .*|\*\*.*\*\*)$", re.M)

RE_POLECENIE = re.compile(
    r"otrzymuj\w*\s+brzmienie|w\s+brzmieniu\s*:|wprowadza\s+się\s+(?:następując\w+\s+)?zmian|"
    r"(?:uchyla|skreśla|dodaje)\s+się\s+(?:art\.|ust\.|pkt|lit\.|§|tiret|zdanie|część|wyraz|załącznik|przecin|średnik|kropk|dział|rozdział|oddział)|"
    r"dodaje\s+(?:się\s+)?wyraz|(?:po|przed)\s+wyraz\w*\s+„|"
    r"wyraz\w*\s+„[^”]{0,200}”\s+(?:zastępuje|skreśla)\s+się|oznacza\s+się\s+jako"
)
RE_OTWARCIE = re.compile(r"\s*W\s+(?=ustaw|[Kk]odeks|Konstytucji|Ordynacji|Prawie|Karcie|art\.)")
RE_OTWARCIE_WEWN = re.compile(r"(?<=\n)\x00+[ \t]*W\s+(?=ustaw\w*\s+z\s+dnia|[Kk]odeks|Ordynacji|Prawie)")
RE_WPROWADZENIE_AKTU = re.compile(r"\x00*\s*(?:z|w)\s+(?=ustaw\w*\s+z\s+dnia|[Kk]odeks\w*\s|Ordynacji\s|Prawa?\s|Prawie\s)")

# Kwalifikatory aktu po wyrażeniu adresowym (dopasowanie od pozycji końca adresu).
RE_TEN_AKT = re.compile(r"\s*(?:(?:tej|niniejszej)\s+ustawy|ustawy\s+niniejszej|(?:tego|niniejszego)\s+[Kk]odeksu|kodeksu\s+niniejszego)(?!\w)")
RE_ZMIENIANA = re.compile(r"\s*ustaw\w*\s+(?:zmienian\w*|uchylan\w*|nowelizowan\w*)\s+w\s+art\.\s*(" + W.NUM + r")")
RE_DATA = re.compile(
    r"\s*(?:ustaw\w*|[Kk]odeks\w*|Konstytucj\w*)?\s*z\s+dnia\s+(\d{1,2})\s+(" + A.RE_MIESIAC + r")\s+(\d{4})\s*r\.?\s*(?:[-–—]\s*)?"
)
RE_DZU = re.compile(
    r"\(\s*(?:t\.\s*j\.\s*)?Dz\.\s*U\.\s*(?:z\s*(\d{4})\s*r\.\s*)?(?:Nr\s*\d+\s*,?\s*)?poz\.\s*(\d+)[^)]{0,400}\)"
)
RE_PRZERWA_TYTULU = re.compile(r"[;\x00„”]|z\s+dnia|art\.|\(")
RE_USTAWA_OPISOWA = re.compile(r"ustaw\w*\s*,\s*o\s+któr\w+\s+mowa\s+w\s+art\.|ustaw\w*\s+(?:zmienian|uchylan)\w*\s+w\s+art\.")
RE_PRZED_ZMIENIAJACYM = re.compile(r"(?:zmienian|uchylan|nowelizowan)\w*\s+(?:w\s+)?$")
RE_TEJ_USTAWY = re.compile(r"\s*tej\s+ustawy(?!\w)")
RE_KONIEC_ZDANIA = re.compile(
    r"[;:\x00]|(?<!art)(?<!ust)(?<!lit)(?<!pkt)(?<!\br)(?<!poz)(?<!Nr)(?<!Dz)(?<!\bU)(?<!np)(?<!zm)(?<!późn)(?<!m\.in)(?<!\bj)(?<!\bt)(?<!\bz)\.(?:\s|$)"
)
RE_KWALIFIKATOR_DALEJ = re.compile(
    r"(?:ustaw\w*\s+z\s+dnia|Kodeks\w*\s+[a-ząćęłńóśźż]|Ordynacji\s+podatkowej|Prawa\s+[a-ząćęłńóśźż]|Konstytucji|rozporządzeni\w+\s+(?:Parlamentu|Rady|Komisji|\(UE\)|nr))"
)
RE_USTAWY_KRESKA = re.compile(r"\s*ustaw\w*\s*[-–—]\s*")
RE_USTAWY_O = re.compile(r"\s*ustaw\w*\s+(?=o\s)")
RE_INNY_AKT = re.compile(
    r"\s*(rozporządze\w+|dyrektyw\w+|decyzj\w+|umow\w+|[Uu]mow\w+|[Kk]onwencj\w+|[Tt]raktat\w*|[Pp]rotok\w+|"
    r"porozumie\w+|[Pp]orozumie\w+|[Rr]egulamin\w*|[Ss]tatut\w*|uchwał\w+|zarządze\w+|wytyczn\w+|[Uu]nijnego\s+[Kk]odeksu\s+[Cc]elnego|"
    r"Karty\s+[A-ZĄĆĘŁŃÓŚŹŻ]\w*|aktu\s+delegowan\w+|aktu\s+wykonawcz\w+|załącznik\w*)(?!\w)"
)
RE_USTAWY_WSKAZANEJ = re.compile(r"\s*ustaw\w*(?:\s*,\s*o\s+któr\w+\s+mowa|\s+(?:wymienion\w+|wskazan\w+|określon\w+|tej\s+samej))")
RE_USTAWY_GOLE = re.compile(r"\s*ustawy(?!\w)")
RE_KODEKSU_GOLE = re.compile(r"\s*kodeksu(?!\w)")
# v2: numer aktu UE po słowie „rozporządzenia/dyrektywy/decyzji” („Parlamentu Europejskiego i Rady (UE) 2019/947”)
RE_NUMER_UE = re.compile(
    r"(?:\s+(?:Parlamentu\s+Europejskiego\s+i\s+Rady|Rady|Komisji|wykonawcz\w+|delegowan\w+|"
    r"\((?:UE|WE|EWG|EWWiS|Euratom)\)))*\s*(?:nr\s*)?(\d{2,4})/(\d{1,4})(?:/(?:UE|WE|EWG|EWWiS|Euratom))?(?![\w/])"
)
# v2: wzmianki o akcie własnym bez adresu jednostki
RE_WLASNA = re.compile(
    r"(?<!\w)(?:niniejsz\w+\s+ustaw\w+|ustaw\w+\s+niniejsz\w+|(?:(?<=życie\s)|(?<=przepisami\s)|(?<=przepisów\s))ustawy)(?!\w)"
    r"(?!\s*(?:z\s+dnia|o\s|[-–—]|zmienian|uchylan|wymienion|wskazan|określon|,\s*o\s+któr|nr\b|\())"
)
# v2: dział / rozdział
RE_DZIAL = re.compile(
    r"(?<!\w)(?:(?P<typ>(?:roz)?dzia)(?:łu|łem|le|ły|łów|ł)\s+(?P<ozn>[IVXLCDM]+[a-z]?|\d+[a-z]?)(?!\w)|"
    r"(?:niniejsz|tego)\w*\s+(?P<typ2>(?:roz)?dzia)(?:łu|łem|le|ł)(?!\w))"
)
RE_ALIAS_DEKL = re.compile(r"zwan\w*\s+dalej\s+„([^”\x00]{2,150})”")

# Wzmianki aktowe bez adresu jednostki.
RE_WZMIANKA = re.compile(
    r"(?<!\w)(?:ustaw\w*(?=\s+z\s+dnia|\s+o\s|\s*[-–—]\s*[A-ZĄĆĘŁŃÓŚŹŻ])|Kodeks\w*|Praw[oaie]\b|Ordynacj\w+|Kart[ayie]\b|Konstytucj\w+)"
)


def _maska_etykiety(s, m):
    """Maskuje etykietę „Art. N.”/„§ N.” na początku wiersza tylko po końcu zdania lub bloku.

    PDF łamie wiersze w środku zdania („stosuje się przepis\\n\\n§ 3.”), więc po wyrazie
    bez znaku końca zdania etykietę zostawiamy jako możliwe odesłanie.
    """
    przed = s[max(0, m.start() - 200):m.start()].rstrip()
    if not przed or przed[-1] in ".;:”\x00)":
        return MASKA * len(m.group(0))
    return m.group(0)


def _norm_od(tekst, poz, dlugosc=260):
    return A.normalizuj(tekst[poz:poz + dlugosc].replace(MASKA, " "))


def _znormalizowany_koniec(tekst, poz, liczba_znakow_norm):
    """Pozycja w oryginale odpowiadająca `liczba_znakow_norm` znakom kopii znormalizowanej."""
    i, n = poz, 0
    while i < len(tekst) and tekst[i].isspace():
        i += 1
    poprzedni_spacja = False
    while i < len(tekst) and n < liczba_znakow_norm:
        if tekst[i].isspace():
            if not poprzedni_spacja:
                n += 1
            poprzedni_spacja = True
        else:
            n += 1
            poprzedni_spacja = False
        i += 1
    return i


class Kwalifikator(dict):
    """rodzaj: ten_akt | akt | spoza | nierozpoznany | brak; eli; sposob; pewnosc; do; opis."""


class EkstraktorAktu:
    def __init__(self, akt, katalog, resolver, licznik_wystapien):
        self.akt = akt
        self.kat = katalog
        self.res = resolver
        self.licznik = licznik_wystapien
        self.aliasy = []  # (regex, kwalifikator, offset deklaracji)
        self.otwarcia_art = {}  # klucz artykułu -> eli nowelizowanego aktu
        self.kontekst_now = {}  # id jednostki -> {"eli", "sciezka", "opis"}
        self.ostatnie_odeslanie = {}  # id jednostki -> klucz ścieżki ostatniego odesłania (polecenia)
        reszta = A.Katalog.reszta_tytulu(akt.meta.get("tytul") or akt.wiersz.get("tytul", "")) or ""
        self.jest_kodeksem = reszta.startswith("kodeks")
        self.krawedzie = []
        self.akt_w_jednostce = {}  # id jednostki -> ostatni akt przytoczony w jej tekście własnym
        self.ostatni_akt = None  # ostatni akt przytoczony w bieżącej jednostce (dla „tej ustawy”)
        self.surowe = []  # wyrażenia bez rozpoznanego celu (diagnostyka)
        self.ctx_wewn = []  # v2: (pozycja, kontekst) otwarć nowelizacji wewnątrz tekstu własnego
        self.akt_wprowadzenia = {}  # v2: id jednostki -> (abs. koniec kwalifikatora, kwalifikator z wprowadzenia)

    # -- tekst własny ------------------------------------------------------
    def tekst_wlasny(self, rek):
        t = rek["tekst"]
        czesci, ostatni = [], 0
        for od, do, d in rek["dzieci"]:
            if d["typ"] != "zd":
                czesci.append(t[ostatni:od])
                czesci.append(MASKA * (do - od))
                ostatni = do
        czesci.append(t[ostatni:])
        s = "".join(czesci)
        m = RE_ETYKIETA.get(rek["typ"])
        if m:
            mm = m.match(s)
            if mm:
                s = MASKA * mm.end() + s[mm.end():]
        for wz in (RE_PRZYPIS, RE_NAGLOWEK):
            s = wz.sub(lambda x: MASKA * len(x.group(0)), s)
        return RE_ETYKIETA_W_LINII.sub(lambda x: _maska_etykiety(s, x), s)

    @staticmethod
    def cytaty(s):
        """Zakresy cytatów „…” (z zagnieżdżeniem; niezamknięty do końca tekstu)."""
        wynik, glebokosc, start, ostatnie_zamkniecie = [], 0, None, None
        for m in RE_CUDZYSLOW_LUB_POLECENIE.finditer(s):
            i, z = m.start(), m.group(0)
            if z not in "„”":
                # v2: wiersz polecenia („6) w art. 14b:”) po cytacie zakończonym „”;” zamyka rozjechany
                # licznik cudzysłowów (zlane jednostki, niedomknięte „ w cytowanym brzmieniu)
                if glebokosc > 0 and ostatnie_zamkniecie is not None and RE_PO_ZAMKNIECIU.search(s, max(0, i - 6), i):
                    wynik.append((start, ostatnie_zamkniecie + 1))
                    glebokosc = 0
                continue
            if z == "”":
                ostatnie_zamkniecie = i
            if z == "„":
                if glebokosc == 0:
                    start = i
                glebokosc += 1
            elif glebokosc > 0:
                glebokosc -= 1
                if glebokosc == 0:
                    wynik.append((start, i + 1))
        if glebokosc > 0 and start is not None:
            wynik.append((start, len(s)))
        return wynik

    # -- kwalifikator aktu ---------------------------------------------------
    def kwalifikator(self, s, poz, w_cytacie=False):
        k = Kwalifikator(rodzaj="brak", eli=None, sposob=None, pewnosc="wysoka", do=poz, opis=None)
        m = RE_TEJ_USTAWY.match(s, poz)
        if m and self.ostatni_akt == "?":
            k.update(rodzaj="nierozpoznany", sposob="tej_ustawy_wskazanej_opisowo", pewnosc="niska", do=m.end(),
                     opis=s[poz:m.end()].strip())
            return k
        if m and self.ostatni_akt and self.ostatni_akt != self.akt.adres_du:
            # „tej ustawy” po przytoczeniu innej ustawy w tym samym przepisie oznacza tamtą ustawę
            eli = self.ostatni_akt
            k.update(rodzaj="akt" if eli in self.res.akty else "spoza", eli=eli, sposob="tej_ustawy_poprzedni_akt",
                     pewnosc="srednia", do=m.end(), opis=s[poz:m.end()].strip())
            return k
        m = RE_TEN_AKT.match(s, poz)
        if m:
            k.update(rodzaj="ten_akt", eli=self.akt.adres_du, sposob="ten_akt", do=m.end())
            return k
        m = RE_ZMIENIANA.match(s, poz)
        if m:
            eli = self.otwarcia_art.get("art_" + W.seg_id("art", m.group(1)).split("_", 1)[1])
            if eli:
                k.update(rodzaj="akt" if eli in self.res.akty else "spoza", eli=eli, sposob="ustawa_zmieniana_w_art", do=m.end(), pewnosc="srednia")
            else:
                k.update(rodzaj="nierozpoznany", sposob="ustawa_zmieniana_bez_otwarcia", do=m.end(), pewnosc="niska")
            k["opis"] = s[poz:m.end()].strip()
            return k
        m = RE_DATA.match(s, poz)
        if m:
            return self._kwalifikator_data(s, poz, m)
        m = RE_USTAWY_KRESKA.match(s, poz)
        start_nazwy = m.end() if m else poz
        while start_nazwy < len(s) and s[start_nazwy].isspace():
            start_nazwy += 1
        if start_nazwy < len(s) and (s[start_nazwy].isupper() or m):
            n, eli = self.kat.nazwa_na_poczatku(_norm_od(s, start_nazwy))
            if n:
                koniec = _znormalizowany_koniec(s, start_nazwy, len(n))
                koniec = self._po_publikacji(s, koniec)
                rodzaj = "ten_akt" if eli == self.akt.adres_du else "akt"
                k.update(rodzaj=rodzaj, eli=eli, sposob="nazwa_aktu", do=koniec, opis=s[start_nazwy:koniec].strip())
                return k
        for regex, kw, offset in self.aliasy:
            m = regex.match(s, poz)
            if m:
                k.update(kw)
                k.update(do=m.end(), sposob="alias", pewnosc="srednia" if kw.get("rodzaj") != "akt" else "wysoka")
                return k
        m = RE_USTAWY_O.match(s, poz)
        if m:
            tytul, kandydaci = self.kat.tytul_o_na_poczatku(_norm_od(s, m.end()))
            if tytul:
                koniec = self._po_publikacji(s, _znormalizowany_koniec(s, m.end(), len(tytul)))
                if len(kandydaci) == 1:
                    eli = kandydaci[0]
                    rodzaj = "ten_akt" if eli == self.akt.adres_du else "akt"
                    k.update(rodzaj=rodzaj, eli=eli, sposob="tytul_skrocony", pewnosc="srednia", do=koniec)
                else:
                    k.update(rodzaj="nierozpoznany", sposob="tytul_niejednoznaczny", pewnosc="niska", do=koniec, kandydaci=kandydaci)
                k["opis"] = s[m.start():koniec].strip()
                return k
            koniec = self._koniec_opisu(s, m.end())
            k.update(rodzaj="spoza", sposob="tytul_spoza_korpusu", pewnosc="niska", do=koniec, opis=s[poz:koniec].strip())
            return k
        m = RE_USTAWY_WSKAZANEJ.match(s, poz)
        if m:
            k.update(rodzaj="nierozpoznany", sposob="ustawa_wskazana_wczesniej", pewnosc="niska", do=m.end(), opis=s[poz:m.end()].strip())
            return k
        m = RE_INNY_AKT.match(s, poz)
        if m:
            slowo = m.group(1)
            if slowo.startswith("załącznik"):
                k.update(rodzaj="nierozpoznany", sposob="zalacznik", pewnosc="niska", do=m.end(), opis=slowo)
                return k
            koniec = self._koniec_opisu(s, m.end())
            eli_ue, sposob_ue = None, "akt_innego_rodzaju"
            if slowo.lower().startswith(("rozporządze", "dyrektyw", "decyzj")):
                mu = RE_NUMER_UE.match(s, m.end())
                if mu:
                    eli_ue = A.celex(slowo, mu.group(1), mu.group(2))
                    if eli_ue:
                        koniec, sposob_ue = mu.end(), "numer_aktu_ue"
            k.update(rodzaj="spoza", eli=eli_ue, sposob=sposob_ue, pewnosc="srednia", do=koniec,
                     opis=s[m.start(1):koniec].strip(), rodzaj_aktu=slowo.split()[0].lower()[:9])
            return k
        m = RE_USTAWY_GOLE.match(s, poz)
        if m:
            k.update(rodzaj="ten_akt", eli=self.akt.adres_du, sposob="ustawy_bez_kwalifikatora", pewnosc="niska", do=m.end())
            return k
        m = RE_KODEKSU_GOLE.match(s, poz)
        if m:
            if self.jest_kodeksem:
                k.update(rodzaj="ten_akt", eli=self.akt.adres_du, sposob="kodeksu_bez_nazwy", pewnosc="srednia", do=m.end())
            else:
                k.update(rodzaj="nierozpoznany", sposob="kodeksu_bez_nazwy", pewnosc="niska", do=m.end(), opis="kodeksu")
            return k
        return k

    @staticmethod
    def _po_publikacji(s, poz):
        """Przesuwa koniec kwalifikatora za nawias z publikatorem „(Dz. U. …)”, jeśli stoi zaraz po nazwie."""
        m = RE_DZU.match(s, poz + (len(s[poz:]) - len(s[poz:].lstrip(" "))))
        return m.end() if m else poz

    @staticmethod
    def _koniec_opisu(s, poz, limit=160):
        m = re.compile(r"[,;:\x00„”]|\.\s|\.$|\s(?:i|oraz|lub|albo|w\s+zakresie|stosuje|z\s+wyjątkiem)\s").search(s, poz, min(len(s), poz + limit))
        koniec = m.start() if m else min(len(s), poz + limit)
        d = RE_DZU.search(s, poz, min(len(s), poz + limit + 200))
        if d and d.start() <= koniec + 2:
            koniec = d.end()
        return koniec

    def _kwalifikator_data(self, s, poz, m):
        k = Kwalifikator(rodzaj="brak", eli=None, sposob=None, pewnosc="wysoka", do=m.end(), opis=None)
        data = A.data_iso(m.group(1), m.group(2), m.group(3))
        tytul_norm = _norm_od(s, m.end(), 220)
        eli, kandydaci, sposob = self.kat.po_dacie_i_tytule(data, tytul_norm)
        pub = None
        d = RE_DZU.search(s, m.end(), min(len(s), m.end() + 400))
        if d and not RE_PRZERWA_TYTULU.search(s[m.end():d.start()]):
            rok = d.group(1) or m.group(3)
            pub = "DU/%s/%s" % (rok, d.group(2))
            koniec = d.end()
        else:
            d = None
            koniec = self._koniec_opisu(s, m.end())
        if eli is None and pub and pub in self.kat.po_publikacji:
            eli, sposob = self.kat.po_publikacji[pub], "publikacja"
            k["pewnosc"] = "srednia"
        elif eli is None and pub and pub.split("/")[1] == m.group(3) and not re.match(r"\(\s*t\.\s*j\.", d.group(0)):
            # v2: publikator z rokiem uchwalenia to publikacja pierwotna, czyli tożsamość ELI aktu spoza korpusu
            k.update(rodzaj="spoza", eli=pub, sposob="publikacja_pierwotna_spoza_korpusu", pewnosc="srednia",
                     do=koniec, opis=s[poz:koniec].strip(), data_aktu=data, publikacja=pub)
            return k
        if eli:
            if not d:
                reszta = A.Katalog.reszta_tytulu(self.kat.akty[eli]["tytul"]) or ""
                koniec = _znormalizowany_koniec(s, m.end(), len(reszta)) if tytul_norm.startswith(reszta) else koniec
            rodzaj = "ten_akt" if eli == self.akt.adres_du else "akt"
            k.update(rodzaj=rodzaj, eli=eli, sposob=sposob, do=koniec)
        else:
            k.update(rodzaj="spoza", sposob="data_i_tytul_spoza_korpusu", pewnosc="srednia" if sposob != "niejednoznaczny_tytul" else "niska",
                     do=koniec, kandydaci=kandydaci if sposob == "niejednoznaczny_tytul" else None)
        k["opis"] = s[poz:koniec].strip()
        k["data_aktu"] = data
        if pub:
            k["publikacja"] = pub
        return k

    # -- przebieg -----------------------------------------------------------
    def kontekst(self, rek):
        r = rek
        while r is not None:
            if r["id"] in self.kontekst_now:
                return self.kontekst_now[r["id"]]
            r = r["rodzic"]
        return None

    def uruchom(self):
        for rek in self.akt.jednostki:
            if rek["typ"] not in JEDNOSTKI_TRESCI or rek["status"] != "obecna" or rek["klucz"] is None:
                continue
            self.skanuj(rek)
        return self.krawedzie

    def skanuj(self, rek):
        self.ostatni_akt = None
        s = self.tekst_wlasny(rek)
        cyt = self.cytaty(s)
        poza = s
        for a, b in cyt:
            poza = poza[:a] + MASKA * (b - a) + poza[b:]
        ctx = self.kontekst(rek)
        polecenie = bool(RE_POLECENIE.search(poza))
        # otwarcie bloku lub polecenia nowelizującego: „W ustawie z dnia … wprowadza się zmiany”
        m = RE_OTWARCIE.match(poza.replace(MASKA, " "))
        if m and not polecenie and ctx is None and poza.replace(MASKA, "").rstrip().endswith(":"):
            # v2.1: „W ustawie z dnia … w art. 43 w ust. 1:” — polecenia są dopiero w jednostkach podrzędnych
            kw0 = self.kwalifikator(poza, m.end())
            if kw0["rodzaj"] in ("akt", "spoza") and kw0.get("eli") != self.akt.adres_du:
                polecenie = True
        if m and polecenie:
            k = self.kwalifikator(poza, m.end())
            if k["rodzaj"] in ("brak", "ten_akt") and poza[m.end():].lstrip().startswith("art."):
                # „W art. 5 ustawy z dnia …” — kwalifikator po adresie; ustalimy go z łańcucha
                lan = W.parsuj_lancuch(poza, m.end() + len(poza[m.end():]) - len(poza[m.end():].lstrip()))
                if lan:
                    k = self.kwalifikator(poza, lan[-1]["do"])
            if k["rodzaj"] in ("akt", "spoza", "ten_akt") and k.get("eli") or k["rodzaj"] == "spoza":
                ctx = {"eli": k.get("eli"), "sciezka": None, "opis": k.get("opis"), "otwarcie": rek["id"]}
                self.kontekst_now[rek["id"]] = ctx
                if rek["typ"] == "art":
                    self.otwarcia_art[rek["klucz"]] = k.get("eli")
        # v2: otwarcia „Art. N. W ustawie …” w środku tekstu własnego (zlane jednostki) zmieniają kontekst
        self.ctx_wewn = []
        for mo in RE_OTWARCIE_WEWN.finditer(poza):
            kw = self.kwalifikator(poza, mo.end())
            if kw.get("eli") or kw["rodzaj"] == "spoza":
                self.ctx_wewn.append((mo.start(), {"eli": kw.get("eli"), "sciezka": None, "opis": kw.get("opis"),
                                                   "otwarcie": rek["id"]}))
        if self.ctx_wewn:
            polecenie = True
        # v2: wprowadzenie wyliczenia „25) z ustawy z dnia … :” (bez polecenia zmiany) wskazuje akt
        # dla odesłań bez kwalifikatora w jednostkach podrzędnych
        if not polecenie and ctx is None:
            mw = RE_WPROWADZENIE_AKTU.match(poza)
            if mw and poza.replace(MASKA, "").rstrip().endswith(":"):
                kw = self.kwalifikator(poza, mw.end())
                if kw["rodzaj"] in ("akt", "spoza") and (kw.get("eli") or kw["rodzaj"] == "spoza") and kw.get("eli") != self.akt.adres_du:
                    kw = Kwalifikator(kw)
                    kw.update(sposob="akt_z_wprowadzenia", pewnosc="srednia")
                    self.akt_wprowadzenia[rek["id"]] = (rek["od"] + kw["do"], kw)
        w_nowelizacji = ctx is not None or polecenie
        zuzyte = []
        # wyrażenia adresowe poza cytatami i w cytatach
        self._skanuj_tekst(rek, poza, ctx, w_nowelizacji, False, zuzyte)
        if cyt:
            czesci, ostatni = [], 0
            for a, b in cyt:
                # pomijamy cytat będący deklaracją aliasu
                if re.search(r"zwan\w*\s+dalej\s*$", s[max(0, a - 40):a]):
                    continue
                czesci.append(MASKA * (a + 1 - ostatni))
                czesci.append(s[a + 1:b])
                ostatni = b
            czesci.append(MASKA * (len(s) - ostatni))
            wewn = RE_ETYKIETA_W_CYTACIE.sub(lambda x: MASKA * len(x.group(0)), "".join(czesci))
            self._skanuj_tekst(rek, wewn, ctx, w_nowelizacji, True, zuzyte)
        # deklaracje aliasów (wiązane z ostatnim kwalifikatorem przed deklaracją)
        for m in RE_ALIAS_DEKL.finditer(s):
            self._dodaj_alias(rek, s, m, zuzyte)
        # ścieżka kontekstu dla dzieci polecenia („w art. 5:”)
        if ctx is not None and rek["id"] in self.ostatnie_odeslanie:
            nowy = dict(ctx)
            nowy["sciezka"] = self.ostatnie_odeslanie[rek["id"]]
            self.kontekst_now[rek["id"]] = nowy

    def _dodaj_alias(self, rek, s, m, zuzyte):
        poprzednie = [z for z in zuzyte if z["do"] <= m.start() and m.start() - z["do"] <= 400 and z["kw"]["rodzaj"] in ("akt", "spoza", "ten_akt")]
        if not poprzednie:
            return
        kw = poprzednie[-1]["kw"]
        alias = m.group(1).strip()
        slowa = alias.split()
        if not slowa:
            return
        pierwsze = slowa[0]
        rdzen = re.escape(pierwsze[: max(4, len(pierwsze) - 2)]) + r"\w*"
        reszta = "".join(r"\s+" + re.escape(x) for x in slowa[1:])
        if len(slowa) == 1 and not pierwsze[:1].isupper():
            return  # jednowyrazowy alias z małej litery jest zbyt ogólny
        regex = re.compile(r"\s*" + rdzen + reszta + r"(?!\w)")
        dane = {k: kw.get(k) for k in ("rodzaj", "eli", "opis", "rodzaj_aktu")}
        dane["rodzaj"] = "ten_akt" if dane.get("eli") == self.akt.adres_du else dane["rodzaj"]
        dane["alias"] = alias
        self.aliasy.append((regex, dane, rek["od"] + m.start()))

    def _skanuj_tekst(self, rek, s, ctx, w_nowelizacji, w_cytacie, zuzyte):
        # wstępnie: wzmianki aktowe (potrzebne do „tej ustawy” w kolejności tekstu)
        wzmianki = []
        for m in RE_WZMIANKA.finditer(s):
            self.ostatni_akt = None
            wzmianki.append((m.start(), self.kwalifikator(s, m.start(), w_cytacie)))
        przytoczenia = [(kw["do"], kw["eli"]) for _p, kw in wzmianki
                        if kw.get("eli") and kw["rodzaj"] in ("akt", "spoza") and not kw["eli"].startswith("CELEX")]
        przytoczenia += [(m.end(), "?") for m in RE_USTAWA_OPISOWA.finditer(s)]
        przytoczenia.sort(key=lambda x: x[0])
        z_przodka = self.akt_przodka(rek)
        poz = 0
        for p in W.znajdz_poczatki(s):
            if p < poz:
                continue
            lan = W.parsuj_lancuch(s, p)
            if not lan:
                continue
            wczesniejsze = [e for d, e in przytoczenia if d <= p]
            self.ostatni_akt = wczesniejsze[-1] if wczesniejsze else z_przodka
            ctx_p = ctx
            for poz_ctx, c_w in self.ctx_wewn:
                if poz_ctx <= p:
                    if ctx_p is not c_w:
                        self.ostatnie_odeslanie.pop(rek["id"], None)
                    ctx_p = c_w
            # kwalifikatory: po każdej części albo wspólny po końcu łańcucha
            kws = [self.kwalifikator(s, c["do"], w_cytacie) for c in lan]
            ostatni = kws[-1]
            koniec = max(ostatni["do"], lan[-1]["do"])
            for i in range(len(lan) - 1):
                if kws[i]["rodzaj"] == "brak":
                    # wspólny kwalifikator dla wcześniejszych członów („art. A i B ustawy …”)
                    nast = next((k for k in kws[i + 1:] if k["rodzaj"] != "brak"), None)
                    if nast is not None:
                        kws[i] = nast
            dalej = None
            if RE_PRZED_ZMIENIAJACYM.search(s[max(0, p - 30):p]):
                dalej = "zmieniajacy"
            elif all(k["rodzaj"] == "brak" for k in kws):
                kon_zd = RE_KONIEC_ZDANIA.search(s, koniec)
                dalej = RE_KWALIFIKATOR_DALEJ.search(s, koniec, kon_zd.start() if kon_zd else len(s))
            self._emituj(rek, s, lan, kws, ctx_p, w_nowelizacji, w_cytacie, p, koniec,
                         "przepis_zmieniajacy" if dalej == "zmieniajacy" else ("kwalifikator_aktu_dalej_w_zdaniu" if dalej else None))
            zuzyte.append({"od": p, "do": koniec, "kw": ostatni})
            for k in kws:
                if k.get("eli") and k["rodzaj"] in ("akt", "spoza") and not k["eli"].startswith("CELEX"):
                    przytoczenia.append((koniec, k["eli"]))
            przytoczenia.sort(key=lambda x: x[0])
            poz = koniec
        if not w_nowelizacji:
            self._skanuj_dzialy(rek, s, ctx, w_cytacie, zuzyte)
        # wzmianki aktowe bez adresu jednostki
        for start, kw in wzmianki:
            if any(z["od"] <= start < z["do"] for z in zuzyte):
                continue
            if kw["rodzaj"] not in ("akt", "spoza") or kw["sposob"] in ("akt_innego_rodzaju", "ustawy_bez_kwalifikatora"):
                if kw["rodzaj"] == "ten_akt":
                    zuzyte.append({"od": start, "do": kw["do"], "kw": kw})
                continue
            if kw["sposob"] == "tytul_spoza_korpusu":
                continue  # „ustawy o …” bez daty i spoza korpusu: zbyt zawodne jako wzmianka
            self._emituj_akt(rek, s, kw, ctx, w_nowelizacji, w_cytacie, start)
            zuzyte.append({"od": start, "do": kw["do"], "kw": kw})
        if not w_nowelizacji:
            self._skanuj_wlasne(rek, s, ctx, w_cytacie, zuzyte)
        zuzyte.sort(key=lambda z: z["od"])
        if przytoczenia:
            self.akt_w_jednostce[rek["id"]] = przytoczenia[-1][1]

    def _skanuj_wlasne(self, rek, s, ctx, w_cytacie, zuzyte):
        """v2: wzmianki o akcie własnym („niniejszej ustawy”, „wejścia w życie ustawy”) i odesłania do działów/rozdziałów."""
        for m in RE_WLASNA.finditer(s):
            if any(z["od"] <= m.start() < z["do"] for z in zuzyte):
                continue
            kw = Kwalifikator(rodzaj="ten_akt", eli=self.akt.adres_du, sposob="ten_akt_wzmianka",
                              pewnosc="wysoka" if "niniejsz" in m.group(0) else "niska", do=m.end(), opis=None)
            self._emituj_akt(rek, s, kw, ctx, False, w_cytacie, m.start())
            zuzyte.append({"od": m.start(), "do": m.end(), "kw": kw})

    def _skanuj_dzialy(self, rek, s, ctx, w_cytacie, zuzyte):
        for m in RE_DZIAL.finditer(s):
            if any(z["od"] <= m.start() < z["do"] for z in zuzyte):
                continue
            typ = (m.group("typ") or m.group("typ2")) + "ł"
            if m.group("ozn"):
                kw = self.kwalifikator(s, m.end(), w_cytacie)
                if kw["rodzaj"] == "brak":
                    kw = Kwalifikator(rodzaj="ten_akt", eli=self.akt.adres_du, sposob="wzgledne", pewnosc="srednia", do=m.end(), opis=None)
                ozn = m.group("ozn")
            else:
                kw = Kwalifikator(rodzaj="ten_akt", eli=self.akt.adres_du, sposob="niniejszy_" + typ, pewnosc="srednia", do=m.end(), opis=None)
                ozn = self.res.jednostka_org(self.akt.adres_du, rek["od"] + m.start(), typ)
                if ozn is None:
                    continue
            eli = kw.get("eli")
            adres = "%s %s" % (typ, ozn.upper() if re.fullmatch(r"[ivxlcdm]+[a-z]?", ozn, re.I) and not ozn[:1].isdigit() else ozn)
            if kw["rodzaj"] in ("akt", "ten_akt") and eli in self.res.akty:
                st = self.res.status_org(eli, typ, ozn)
            elif kw["rodzaj"] == "spoza" or (eli and eli not in self.res.akty):
                st = {"status": "spoza_korpusu", "powod": kw["sposob"]}
            else:
                st = {"status": "nierozstrzygniete", "powod": kw["sposob"]}
            e = self._baza(rek, s, m.start(), max(m.end(), kw["do"]), False, w_cytacie)
            e.update(id=None, wystapienie=self._nowe_wystapienie(), typ=self._typ(eli, False), poziom="jednostka_org",
                     cel={"akt": eli, "jednostka": st.get("jednostka"), "adres": adres,
                          "opis_aktu": kw.get("opis"), "surowy": m.group(0)},
                     status=st["status"], powod=st.get("powod"), rozstrzygniecie=kw["sposob"], pewnosc=kw["pewnosc"], operator=None)
            self._dopisz(e, kw)
            zuzyte.append({"od": m.start(), "do": max(m.end(), kw["do"]), "kw": kw})

    def wprowadzenie(self, rek, abs_poz):
        """Kwalifikator aktu z wprowadzenia wyliczenia w jednostce albo u przodka (v2)."""
        r = rek
        while r is not None:
            w = self.akt_wprowadzenia.get(r["id"])
            if w is not None and (r is not rek or abs_poz >= w[0]):
                return w[1]
            r = r["rodzic"]
        return None

    def akt_przodka(self, rek):
        """Ostatni akt przytoczony w tekście własnym najbliższego przodka (dla „tej ustawy” w punktach)."""
        r = rek["rodzic"]
        while r is not None:
            if r["id"] in self.akt_w_jednostce:
                return self.akt_w_jednostce[r["id"]]
            r = r["rodzic"]
        return None

    # -- emisja krawędzi -----------------------------------------------------
    def _nowe_wystapienie(self):
        self.licznik[0] += 1
        return "w%07d" % self.licznik[0]

    def _baza(self, rek, s, od, do, w_nowelizacji, w_cytacie):
        a = self.akt
        abs_od, abs_do = rek["od"] + od, rek["od"] + do
        return {
            "zrodlo": {"akt": a.adres_du, "jednostka": rek["id"], "adres": adres_czytelny(rek["klucz"])},
            "cytat": a.tekst[abs_od:abs_do],
            "offset": {"od": abs_od, "do": abs_do},
            "linia": a.linia(abs_od),
            "link": {"md": a.link_md(abs_od), "eli": a.link_eli(), "html": link_html(a.adres_du, rek["klucz"])},
            "w_cytacie": w_cytacie,
        }

    def _typ(self, eli_celu, w_nowelizacji):
        if w_nowelizacji:
            return "nowelizujaca"
        return "wewnetrzna" if eli_celu == self.akt.adres_du else "zewnetrzna"

    def _emituj_akt(self, rek, s, kw, ctx, w_nowelizacji, w_cytacie, od):
        e = self._baza(rek, s, od, kw["do"], w_nowelizacji, w_cytacie)
        eli = kw.get("eli")
        st = self.res.status(eli, None) if kw["rodzaj"] in ("akt", "ten_akt") and eli in self.res.akty else {"status": "spoza_korpusu", "powod": kw["sposob"]}
        e.update(
            id=None, wystapienie=self._nowe_wystapienie(), typ=self._typ(eli, w_nowelizacji), poziom="akt",
            cel={"akt": eli, "jednostka": None, "adres": None, "opis_aktu": kw.get("opis"), "surowy": e["cytat"]},
            status=st["status"], powod=st.get("powod"), rozstrzygniecie=kw["sposob"], pewnosc=kw["pewnosc"],
        )
        if w_nowelizacji:
            e["nowelizacja"] = {"rola": "cytowane_brzmienie" if w_cytacie else "otwarcie", "operacja": None}
        self._dopisz(e, kw)

    def _dopisz(self, e, kw):
        for pole in ("publikacja", "data_aktu", "alias", "kandydaci", "rodzaj_aktu"):
            if kw.get(pole):
                e.setdefault("kwalifikator", {})[pole] = kw[pole]
        e["id"] = "e%07d" % (len(self.krawedzie) + 1)  # nadpisywane globalnie w potoku
        self.krawedzie.append(e)

    def _prefiks(self, rek, ctx, w_nowelizacji, poziom_startu, eli_celu, poprzednia):
        """Segmenty dziedziczone dla adresu względnego (poziomy wyższe niż pierwszy segment)."""
        if poprzednia is not None:
            zrodlo = poprzednia
        elif w_nowelizacji and ctx is not None:
            zrodlo = self.ostatnie_odeslanie.get(rek["id"]) or ctx.get("sciezka") or ""
        elif eli_celu == self.akt.adres_du:
            zrodlo = rek["klucz"]
        else:
            return None
        segs = []
        for seg in (zrodlo or "").split("."):
            typ = seg.split("_", 1)[0]
            if typ == "zal" or (typ in W.POZIOM and W.POZIOM[typ] < poziom_startu):
                segs.append(seg)
        return segs

    def _emituj(self, rek, s, lan, kws, ctx, w_nowelizacji, w_cytacie, od, koniec, kwalifikator_dalej=None):
        wyst = self._nowe_wystapienie()
        poprzednia = None
        poprzedni_eli = None
        for c, kw in zip(lan, kws):
            if kw["rodzaj"] == "brak":
                wpr = None if w_nowelizacji else self.wprowadzenie(rek, rek["od"] + od)
                if c["lacznik"] is not None and poprzedni_eli is not None:
                    eli = poprzedni_eli
                    sposob = "dziedziczony_z_listy"
                elif w_nowelizacji and ctx is not None:
                    eli, sposob = ctx.get("eli"), "kontekst_nowelizacji"
                elif wpr is not None:
                    eli, sposob = wpr.get("eli"), "akt_z_wprowadzenia"
                    kw = Kwalifikator(kw)
                    kw.update(rodzaj="akt" if eli in self.res.akty else "spoza", eli=eli, sposob=sposob, pewnosc="srednia",
                              opis=wpr.get("opis"), publikacja=wpr.get("publikacja"), data_aktu=wpr.get("data_aktu"))
                else:
                    eli, sposob = self.akt.adres_du, "wzgledne"
                rodzaj = "akt" if eli else "spoza"
                if eli == self.akt.adres_du:
                    rodzaj = "ten_akt"
                pewnosc = "wysoka" if sposob not in ("kontekst_nowelizacji", "akt_z_wprowadzenia") else "srednia"
            else:
                eli, sposob, rodzaj, pewnosc = kw.get("eli"), kw["sposob"], kw["rodzaj"], kw["pewnosc"]
            pierwszy = c["segmenty"][0]
            poziom_startu = W.POZIOM[pierwszy["typ"]]
            dziedzicz_z = poprzednia if (c["lacznik"] is not None and poprzedni_eli == eli) else None
            prefiks = []
            niepelny = False
            if poziom_startu > 0:
                p = self._prefiks(rek, ctx, w_nowelizacji, poziom_startu, eli, dziedzicz_z)
                if p is None or not any(x.startswith("art_") for x in p):
                    niepelny = True
                    p = p or []
                prefiks = p
            if w_cytacie and w_nowelizacji:
                pewnosc = "niska"
            if kwalifikator_dalej and kw["rodzaj"] == "brak":
                pewnosc = "niska"
            # rozwinięcie list i zakresów: iloczyn po segmentach
            for sciezka, diag, operator in self._rozwin(c, prefiks, eli):
                klucz = ".".join(sciezka)
                if rodzaj in ("akt", "ten_akt") and eli in self.res.akty:
                    st = self.res.status(eli, klucz) if not niepelny else {"status": "nierozstrzygniete", "powod": "adres_bez_artykulu"}
                elif rodzaj == "spoza" or (eli and eli not in self.res.akty):
                    st = {"status": "spoza_korpusu", "powod": sposob}
                else:
                    st = {"status": "nierozstrzygniete", "powod": sposob}
                e = self._baza(rek, s, od, koniec, w_nowelizacji, w_cytacie)
                e.update(
                    id=None, wystapienie=wyst, typ=self._typ(eli, w_nowelizacji), poziom="jednostka",
                    cel={
                        "akt": eli,
                        "jednostka": (self.res.akty[eli].id + "." + klucz) if (eli in self.res.akty and not niepelny) else None,
                        "adres": adres_czytelny(klucz) + (" tabela lp. %s" % c["tabela"] if c.get("tabela") else ""),
                        "opis_aktu": kw.get("opis") if kw["rodzaj"] != "brak" else None,
                        "surowy": s[c["od"]:c["do"]].replace(MASKA, " "),
                    },
                    status=st["status"], powod=st.get("powod"), rozstrzygniecie=sposob, pewnosc=pewnosc,
                    operator=operator,
                )
                if c.get("zdanie"):
                    e["cel"]["zdanie"] = c["zdanie"]
                if st.get("kolizja"):
                    e["kolizja"] = True
                if diag:
                    e["diagnostyka"] = diag
                if kwalifikator_dalej and kw["rodzaj"] == "brak":
                    e["diagnostyka"] = (e.get("diagnostyka", "") + " " + kwalifikator_dalej).strip()
                if w_nowelizacji:
                    e["nowelizacja"] = {
                        "rola": "cytowane_brzmienie" if w_cytacie else "polecenie",
                        "operacja": self._operacja(s, c),
                        "otwarcie": (ctx or {}).get("otwarcie"),
                    }
                self._dopisz(e, kw if kw["rodzaj"] != "brak" else {})
            ostatnia = None
            for sciezka, _d, _o in self._rozwin(c, prefiks, eli):
                ostatnia = sciezka
            poprzednia = ".".join(ostatnia) if ostatnia else None
            poprzedni_eli = eli
            if w_nowelizacji and not w_cytacie and poprzednia:
                self.ostatnie_odeslanie[rek["id"]] = poprzednia

    def _rozwin(self, czesc, prefiks, eli):
        """Generuje (ścieżka segmentów, diagnostyka, operator) dla każdego celu części."""
        listy = []
        for seg in czesc["segmenty"]:
            warianty = []
            for w in seg["wartosci"]:
                od = W.seg_id(seg["typ"], w["od"])
                if "do" in w:
                    warianty.append(("zakres", od, W.seg_id(seg["typ"], w["do"]), w.get("lacznik")))
                else:
                    warianty.append(("jedna", od, None, w.get("lacznik")))
            listy.append((seg["typ"], warianty))
        operator_czesci = czesc.get("lacznik")

        def krok(i, sciezka):
            if i == len(listy):
                yield list(sciezka), None, None
                return
            typ, warianty = listy[i]
            for rodz, od, do, lacz in warianty:
                if rodz == "jedna":
                    for wyn, diag, op in krok(i + 1, sciezka + [od]):
                        yield wyn, diag, op or lacz
                else:
                    rodzic = ".".join(sciezka)
                    segs, diag = self.res.rozwin_zakres(eli, rodzic, typ, od, do)
                    for sg in segs:
                        for wyn, diag2, _op in krok(i + 1, sciezka + [sg]):
                            yield wyn, diag2 or diag, "zakres"

        for wyn, diag, op in krok(0, list(prefiks)):
            yield wyn, diag, op or operator_czesci

    @staticmethod
    def _operacja(s, c):
        przed = s[max(0, c["od"] - 40):c["od"]]
        po = s[c["do"]:c["do"] + 40]
        if re.search(r"dodaje\s+się\s*$", przed):
            return "dodanie"
        if re.search(r"(?:uchyla|skreśla)\s+się\s*$", przed) or re.match(r"\s*(?:uchyla|skreśla)\s+się", po):
            return "uchylenie"
        if re.search(r"(?:po|przed)\s*$", przed):
            return "miejsce"
        if re.match(r"\s*otrzymuj", po):
            return "zastapienie"
        if re.match(r"\s*(?:wyraz|kropk|średnik|przecin|część\s+wspólna|zdani|dotychczasow|liczb|znak)", po):
            return "zmiana_tekstu"
        if re.match(r"\s*oznacza\s+się", po):
            return "zmiana_numeracji"
        if re.match(r"\s*(?:dodaje\s+się|w\s+brzmieniu|:)", po):
            return "miejsce"
        return "inna"
