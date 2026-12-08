# CHANGELOG

Chronologiczny zapis tego, co faktycznie dostarczono. Wpisy są uporządkowane według dat, najnowsze na górze.

## 2026-12-08

### S001 — opis danych, README, opis i tagi repozytorium

- Nowe repozytorium z samymi surowymi danymi: `dane/ustawy/` (1176 ustaw), `dane/konstytucja.md` i `dane/indeks.csv`. Stan danych: pobranie z 2026-11-05. Kod, korpus JSON, graf odesłań i historia poprzedniego projektu nie są publikowane.
- Pełny opis danych w [S001](specs/S001-readme-opis-danych.md) (sekcja 5): zawartość, sposób wyboru aktów, układ katalogów i nazw plików, format pliku, wszystkie 19 pól nagłówka, wszystkie 24 kolumny indeksu, wartości `brzmienie` i `zrodlo_tekstu`, ograniczenia i status prawny. Statystyki są w bloku wyliczanym z indeksu (`python3 tests/test_readme.py --blok`).
- `README.md` po polsku, ograniczone do minimum: czym jest repozytorium, stan danych, zastrzeżenie prawne i odsyłacze.
- Na GitHubie ustawiono opis i tagi repozytorium.
- `tests/test_readme.py`: 6/6. Bramki G1–G5 ([S001](specs/S001-readme-opis-danych.md)): indeks zgodny z plikami (1177), aktualne statystyki i opis wszystkich pól i kolumn w S001, działające linki względne, zastrzeżenie o Dzienniku Ustaw. Bramka negatywna G6: `git diff --quiet origin/main -- dane` (dane nietknięte).
