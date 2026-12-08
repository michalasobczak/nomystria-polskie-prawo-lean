"""Wzorce wyrażeń adresowych: „art. 5 ust. 2 pkt 3 i 4”, „ust. 1–3”, „§ 2”, „lit. a–c”.

Parser pracuje na pozycjach w tekście (offsety zachowane). Zwraca łańcuch
części; każda część to lista segmentów (typ, wartości), a wartość to liczba,
litera albo zakres. Kwalifikator aktu rozpoznaje moduł `ekstrakcja`.
"""

import re

NUM = r"\d+[a-z]{0,4}(?:\[\d+\])?"
LIT = r"[a-z]{1,3}(?:\[\d+\])?"
KRESKA = r"\s*[‐‑‒–—−-]\s*"
PORZADKOWE = {
    "pierwsze": 1, "drugie": 2, "trzecie": 3, "czwarte": 4, "piąte": 5, "szóste": 6,
    "siódme": 7, "ósme": 8, "dziewiąte": 9, "dziesiąte": 10, "jedenaste": 11, "dwunaste": 12,
    "pierwszego": 1, "drugiego": 2, "trzeciego": 3, "czwartego": 4, "piątego": 5, "szóstego": 6,
    "siódmego": 7, "ósmego": 8, "dziewiątego": 9, "dziesiątego": 10,
}
RE_PORZ = "|".join(sorted(PORZADKOWE, key=len, reverse=True))

# Słowo kluczowe -> typ jednostki. Kolejność alternatyw ma znaczenie.
SLOWA = [
    ("art", r"(?<![\w.])(?:[Aa]rt\.|[Aa]rtykuł(?:u|ów|em|ach|ami|y|e)?(?!\w))"),
    ("ust", r"(?<![\w.])ust\."),
    ("par", r"§§?"),
    ("pkt", r"(?<![\w.])pkt(?!\w)\.?"),
    ("lit", r"(?<![\w.])lit\."),
    ("podtiret", r"(?<![\w.])podtiret(?!\w)"),
    ("tiret", r"(?<![\w.])tiret(?!\w)"),
]
RE_SLOWO = re.compile("|".join("(?P<%s>%s)" % (t, w) for t, w in SLOWA))
RE_SLOWO_W_MIEJSCU = re.compile(r"\s*(?:w\s+)?(?:" + "|".join("(?P<%s>%s)" % (t, w) for t, w in SLOWA) + r")")
RE_ZDANIE = re.compile(r"\s*,?\s*zdani(?:e|a|u|em)\s+(" + RE_PORZ + r"|ostatnie|ostatniego)(?!\w)")
RE_LACZNIK = re.compile(r"\s*(?:,\s*(?:a\s+także\s+|oraz\s+|i\s+|lub\s+|albo\s+)?|\s+(?:i|oraz|lub|albo|a\s+także|bądź)\s+)")
RE_LACZNIK_LISTY = re.compile(r"\s*(?:,|\s(?:i|oraz|lub|albo|bądź))\s*")
RE_KRESKA = re.compile(KRESKA)
RE_NUM = re.compile(NUM + r"(?![\w\[])")
RE_LIT = re.compile(LIT + r"(?![\w\[])")
RE_TIRET = re.compile(r"(" + RE_PORZ + r"|\d+)(?!\w)")
RE_PRZYIMEK_PO_LIT = re.compile(r"\s+(?:\w)")
STOP_LIT = {"na", "lub", "pkt", "ust", "art", "lit", "do", "od", "we", "ze", "po", "oraz", "albo", "to", "tej",
            "ten", "nie", "się", "jak", "jej", "ich", "jego", "dla", "przy", "bez", "nad", "pod", "co", "czy"}
RE_TYSIACE = re.compile(r"[ \u00a0]\d{3}(?:[ \u00a0,]|$)")
RE_MIARA = re.compile(
    r"\s*(?:%|‰|dni|dnia|lat|lata|roku|miesięcy|miesiąca|miesiące|tygodni|godzin|minut|zł|złotych|euro|"
    r"razy|osób|osoby|km|kg|ha|m|cm|mm|t|proc\.|procent)(?!\w)"
)

TYP_ID = {"art": "art", "ust": "ust", "par": "par", "pkt": "pkt", "lit": "lit", "tiret": "tiret", "podtiret": "podtiret"}
POZIOM = {"art": 0, "ust": 1, "par": 1, "pkt": 2, "lit": 3, "tiret": 4, "podtiret": 5}


def seg_id(typ, wartosc):
    """Wartość z tekstu -> segment identyfikatora korpusu (`109[4]` -> `art_109^4`)."""
    if typ in ("tiret", "podtiret"):
        wartosc = str(PORZADKOWE.get(wartosc, wartosc))
    wartosc = re.sub(r"\[(\d+)\]", r"^\1", wartosc)
    return "%s_%s" % (TYP_ID[typ], wartosc)


def _wartosc(typ, tekst, poz, kontynuacja):
    """Dopasowuje pojedynczą wartość segmentu na pozycji `poz`."""
    if typ == "lit":
        m = RE_LIT.match(tekst, poz)
        if not m:
            return None
        if kontynuacja:
            if m.group(0) in STOP_LIT:
                return None  # spójnik, przyimek albo słowo kluczowe, nie litera wyliczenia
            if len(m.group(0)) == 1 and m.group(0) in "wzoiau" and RE_PRZYIMEK_PO_LIT.match(tekst, m.end()):
                return None  # przyimek przed kolejnym wyrazem
        return m
    if typ in ("tiret", "podtiret"):
        return RE_TIRET.match(tekst, poz)
    m = RE_NUM.match(tekst, poz)
    if m and re.match(r"\s*r\.", tekst[m.end():m.end() + 4]):
        return None  # rok, nie numer
    if m and RE_TYSIACE.match(tekst, m.end()):
        return None  # kwota z separatorem tysięcy („art. 18 – 306 000 000,00 zł”)
    if m and kontynuacja and re.match(r"\.\s+(?:roku|rok)\b", tekst[m.end():m.end() + 10]):
        return None  # v2.1: liczba porządkowa „24. roku życia”
    if m and kontynuacja and RE_MIARA.match(tekst, m.end()):
        return None  # „w art. 5, 10 dni” — liczba z miarą, nie numer jednostki
    return m


def _lista_wartosci(typ, tekst, poz):
    """Lista wartości: `1`, `1 i 2`, `1–3`, `2, 4–6 oraz 8`. Zwraca (wartości, koniec)."""
    m = _wartosc(typ, tekst, poz, False)
    if not m:
        return [], poz
    wartosci = []
    biezaca = {"od": m.group(0), "span": (m.start(), m.end()), "lacznik": None}
    koniec = m.end()
    while True:
        k = RE_KRESKA.match(tekst, koniec)
        if k and "do" not in biezaca:
            m2 = _wartosc(typ, tekst, k.end(), True)
            if m2:
                biezaca["do"] = m2.group(0)
                biezaca["span"] = (biezaca["span"][0], m2.end())
                koniec = m2.end()
                continue
        wartosci.append(biezaca)
        lacz = RE_LACZNIK_LISTY.match(tekst, koniec)
        if not lacz:
            break
        m2 = _wartosc(typ, tekst, lacz.end(), True)
        if not m2:
            break
        if typ in ("ust", "par") and RE_NOWY_ARTYKUL.match(tekst, m2.end()):
            break  # v2.1: „art. 33 ust. 1 i 34 ust. 1” — „34” to kolejny artykuł, nie ustęp
        biezaca = {"od": m2.group(0), "span": (m2.start(), m2.end()),
                   "lacznik": tekst[koniec:lacz.end()].strip() or ","}
        koniec = m2.end()
    return wartosci, koniec


def parsuj_czesc(tekst, poz):
    """Część adresu od słowa kluczowego na `poz`. Zwraca dict albo None."""
    segmenty = []
    koniec = poz
    pierwszy = True
    while True:
        m = (RE_SLOWO.match(tekst, koniec) if pierwszy else RE_SLOWO_W_MIEJSCU.match(tekst, koniec))
        if not m:
            break
        typ = m.lastgroup
        if not pierwszy:
            ostatni = POZIOM[segmenty[-1]["typ"]]
            najwyzszy = min(POZIOM[s["typ"]] for s in segmenty)
            if POZIOM[typ] > ostatni:
                pass  # schodzimy w głąb: art. 5 ust. 2
            elif POZIOM[typ] < najwyzszy and re.fullmatch(r"\s+", tekst[koniec:m.start(typ)]):
                pass  # odwrotna kolejność: „pkt 3 art. 5”
            else:
                break
        p = m.end()
        while p < len(tekst) and tekst[p] in "  ":
            p += 1
        # v2.1: łamanie wiersza z PDF między słowem a numerem („art. 15 ust.\n\n7 pkt 3”)
        if p < len(tekst) and tekst[p] == "\n":
            mnl = re.match(r"\n[ \t]*\n?[ \t]*(?=\d|[a-z]\)?[\s,;.])", tekst[p:p + 8])
            if mnl:
                p += mnl.end()
        wartosci, kon = _lista_wartosci(typ, tekst, p)
        if not wartosci:
            break
        segmenty.append({"typ": typ, "wartosci": wartosci, "span": (m.start(typ), kon)})
        koniec = kon
        pierwszy = False
    if not segmenty:
        return None
    segmenty.sort(key=lambda s: POZIOM[s["typ"]])
    zdanie = None
    z = RE_ZDANIE.match(tekst, koniec)
    if z:
        zdanie = z.group(1)
        koniec = z.end()
    tabela = None
    t = RE_TABELA.match(tekst, koniec)
    if t:
        # v2: „ust. 3 w tabeli w lp. 11” — pozycja tabeli jako sufiks adresu; kończy łańcuch
        tabela = t.group(1)
        koniec = t.end()
    return {"segmenty": segmenty, "od": poz, "do": koniec, "zdanie": zdanie, "tabela": tabela}


RE_NOWY_ARTYKUL = re.compile(r"\s+(?:ust\.|§)\s*\d")
RE_GOLY_ARTYKUL = re.compile(r"\s*(\d+[a-z]{0,4})(?=\s+(?:ust\.|§)\s*\d)\s+")
RE_TABELA = re.compile(r"\s+w\s+tabeli(?:\s+nr\s*\d+)?\s+(?:w\s+)?(?:lp\.|poz\.|pozycji)\s*(\d+[a-z]?)(?!\w)")


def parsuj_lancuch(tekst, poz):
    """Łańcuch części połączonych łącznikami: „art. 39 ust. 3 i art. 42a ust. 1”."""
    czesci = []
    c = parsuj_czesc(tekst, poz)
    if not c:
        return []
    c["lacznik"] = None
    czesci.append(c)
    while not c.get("tabela"):
        lacz = RE_LACZNIK.match(tekst, c["do"])
        if not lacz:
            break
        m = RE_SLOWO_W_MIEJSCU.match(tekst, lacz.end())
        if not m:
            # v2.1: artykuł bez słowa „art.” po liście artykułowej („art. 33 ust. 1 i 34 ust. 1”)
            n = RE_GOLY_ARTYKUL.match(tekst, lacz.end())
            if n and c["segmenty"][0]["typ"] == "art":
                c2 = parsuj_czesc(tekst, n.end())
                if c2 and c2["segmenty"][0]["typ"] in ("ust", "par"):
                    c2["segmenty"].insert(0, {"typ": "art", "wartosci": [{"od": n.group(1), "span": n.span(1), "lacznik": None}],
                                              "span": n.span(1)})
                    c2["od"] = n.start(1)
                    c2["lacznik"] = tekst[c["do"]:lacz.end()].strip() or ","
                    czesci.append(c2)
                    c = c2
                    continue
            break
        c2 = parsuj_czesc(tekst, m.start(m.lastgroup))
        if not c2:
            break
        c2["lacznik"] = tekst[c["do"]:lacz.end()].strip() or ","
        czesci.append(c2)
        c = c2
    return czesci


def znajdz_poczatki(tekst):
    """Pozycje słów kluczowych, od których może zaczynać się wyrażenie adresowe."""
    return [m.start() for m in RE_SLOWO.finditer(tekst)]


def rozwin_liste_alfabetycznie(od, do):
    """Zakres liter bez indeksu: a–c -> [a, b, c]; zakres liczb: 3–6 -> [3, 4, 5, 6]."""
    if od.isdigit() and do.isdigit():
        a, b = int(od), int(do)
        if 0 < b - a <= 300:
            return [str(i) for i in range(a, b + 1)]
        return None
    if re.fullmatch(r"[a-z]", od) and re.fullmatch(r"[a-z]", do) and od < do:
        return [chr(c) for c in range(ord(od), ord(do) + 1)]
    return None
