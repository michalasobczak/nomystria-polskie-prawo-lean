"""Reguły identyfikatorów aktów i jednostek (SPEC-KORPUS-JSON, „Nadawanie identyfikatorów”)."""

from __future__ import annotations

import re
import unicodedata
from typing import Optional

# Rejestr 1:1 adresów bazowych i zarezerwowanych skrótów (wersja formatu 1.0).
SKROTY_AKTOW = {"DU/1964/93": "kc", "DU/1964/296": "kpc"}

_INDEKS_GORNY = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
_ETYKIETA = re.compile(
    r"([0-9A-Za-z]+)"
    r"(?:\[([0-9]+[A-Za-z]*)\]|\^\{([0-9]+[A-Za-z]*)\}|\^([0-9]+[A-Za-z]*)|([⁰¹²³⁴⁵⁶⁷⁸⁹]+))?"
)


def skrot_aktu(adres_du: str) -> Optional[str]:
    return SKROTY_AKTOW.get(adres_du)


def id_aktu(adres_du: str) -> str:
    skrot = skrot_aktu(adres_du)
    if skrot:
        return skrot
    _, rok, poz = adres_du.split("/")
    return f"du_{rok}_{int(poz)}"


def klucz(oznaczenie: str) -> str:
    """Klucz segmentu z dosłownego oznaczenia, np. "109[9]" -> "109^9", "OGÓLNA" -> "x-…"."""
    s = unicodedata.normalize("NFC", oznaczenie)
    m = _ETYKIETA.fullmatch(s)
    if m:
        baza = m.group(1).lower()
        indeks = m.group(2) or m.group(3) or m.group(4)
        if m.group(5):
            indeks = m.group(5).translate(_INDEKS_GORNY)
        return baza + ("^" + indeks.lower() if indeks else "")
    return "x-" + s.encode("utf-8").hex()
