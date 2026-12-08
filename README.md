# Nomystria — polskie prawo w Markdown i Lean

Konstytucja RP i 1176 obowiązujących ustaw w Markdown, z metadanymi z ISAP (API ELI Sejmu), oraz ich struktura w Lean 4: jednostki redakcyjne i odesłania sprawdzane przez `lake build`. Stan na 2026-11-05.

> Wiążą wyłącznie teksty ogłoszone w Dzienniku Ustaw. To nie jest urzędowe źródło prawa.

- `dane/ustawy/`, `dane/konstytucja.md`: teksty aktów,
- [`dane/indeks.csv`](dane/indeks.csv): lista aktów z metadanymi,
- [`prompty/analiza-ustawy.md`](prompty/analiza-ustawy.md): prompt do analizy ustawy pod kątem wad usuwalnych inicjatywą ustawodawczą,
- [`lean/`](lean/): struktura wszystkich aktów i ich odesłań w Lean 4; `lake build` sprawdza każde odesłanie ([S004](specs/S004-lean-strukturalny.md)), wyniki: [martwe odesłania](lean/wyniki/martwe-odeslania.md), [zdublowane numery](lean/wyniki/duplikaty.md),
- opis danych: [S001](specs/S001-readme-opis-danych.md), zmiany: [CHANGELOG](CHANGELOG.md).

Stan prac: S001 dostarczona, S002 dostarczona, S003 wstrzymana, S004 dostarczona. Metoda: [Rondo + CDD](https://workwithrondo.com).
