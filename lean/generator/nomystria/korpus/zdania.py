"""Wykrywanie zdań w tekście własnym jednostki (SPEC-KORPUS-JSON, „Jednostki i tekst”).

Zasada ostrożności: wydzielamy tylko zdania pełne, czyli zaczynające się wielką
literą i zakończone znakiem końca zdania. Wprowadzenia do wyliczeń (dwukropek),
pozycje kończące się średnikiem i fragmenty zostają w tekście rodzica.
"""

from __future__ import annotations

import re
from typing import List, Tuple

# Skróty, po których kropka nie kończy zdania. Porównanie bez rozróżniania wielkości liter.
SKROTY = {
    "art", "ust", "pkt", "lit", "poz", "nr", "r", "z", "zm", "tj", "t.j", "dz", "u", "urz",
    "ww", "np", "tzw", "tzn", "m.in", "pt", "cyt", "ul", "godz", "ok", "im", "ds", "dr",
    "prof", "inż", "mgr", "lek", "płk", "ppłk", "gen", "kpt", "sp", "tys", "mln", "mld",
    "zł", "gr", "wg", "ods", "sygn", "par", "str", "rozdz", "św", "al", "ub", "itp",
    "itd", "jw", "ozn", "kk", "kc", "kpc", "kpk", "k.c", "k.k", "k.p.c", "k.p.k", "zd",
    "sz", "pn", "ust.", "dot", "przyp", "rozp", "zob", "por", "tab", "zał", "min", "maks",
    "proc", "mies", "sek", "wyd", "red", "s", "t", "pl", "b", "dn", "o.o", "kw", "km",
}

_KANDYDAT = re.compile(r"[.!?…](?:[”\"’»)\]]|\[\^\d+\])*(?=\s|$)")
_PRZYPIS_NA_POCZATKU = re.compile(r"(?:\s|\[\^\d+\])*")
_SLOWO_PRZED = re.compile(r"(\S+)$")


def _koniec_zdania(s: str, znak: int, koniec: int) -> bool:
    reszta = s[koniec:].lstrip()
    if not reszta:
        return True
    if s[znak] == ".":
        m = _SLOWO_PRZED.search(s, 0, znak)
        slowo = m.group(1).lstrip("(„\"[") if m else ""
        if slowo.lower() in SKROTY:
            return False
        if len(slowo) == 1 and slowo.isalpha():
            return False
        if re.fullmatch(r"(?:\w\.)+\w", slowo):  # m.in, t.j, o.o
            return False
    pierwszy = reszta[0]
    return pierwszy == "„" or (pierwszy.isalpha() and pierwszy.isupper())


def zdania(s: str) -> List[Tuple[int, int]]:
    """Zwraca zakresy (od, do) pełnych zdań w jednym wierszu tekstu własnego."""
    wynik: List[Tuple[int, int]] = []
    i = _PRZYPIS_NA_POCZATKU.match(s).end()
    n = len(s)
    while i < n:
        if not (s[i].isalpha() and s[i].isupper()):
            break
        koniec = None
        for m in _KANDYDAT.finditer(s, i):
            if _koniec_zdania(s, m.start(), m.end()):
                koniec = m.end()
                break
        if koniec is None:
            break
        wynik.append((i, koniec))
        i = koniec
        while i < n and s[i].isspace():
            i += 1
    return wynik


def koniec_zdania_przed(s: str, poz: int) -> bool:
    """Czy tekst s[:poz] (bez końcowych spacji) kończy się zakończonym zdaniem."""
    t = s[:poz].rstrip()
    m = re.search(r"[.!?…:;](?:[”\"’»)\]]|\[\^\d+\])*$", t)
    if not m:
        return False
    if t[m.start()] in ":;":
        return True
    return _koniec_zdania(t + " X", m.start(), m.end())
