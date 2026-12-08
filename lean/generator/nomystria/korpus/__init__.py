"""Korpus ustaw w strukturze JSON (SPEC-KORPUS-JSON.md 1.0).

Użycie: `python3 -m nomystria.korpus build` buduje `korpus/akty/*.json`,
`korpus/index.json` i raport parsera z Markdownów w `dane/` (bez ich zmiany).
"""

from .budowa import zbuduj_akt, zbuduj_korpus
from .parser import parsuj
from .walidacja import odtworz, odtworz_dokument

__all__ = ["parsuj", "zbuduj_akt", "zbuduj_korpus", "odtworz", "odtworz_dokument"]
