# CHANGELOG

Chronologiczny zapis tego, co faktycznie dostarczono. Wpisy są uporządkowane według dat, najnowsze na górze.

## 2026-12-08

### S001 — opis danych, README, opis i tagi repozytorium

- Nowe repozytorium z samymi surowymi danymi: `dane/ustawy/` (1176 ustaw), `dane/konstytucja.md` i `dane/indeks.csv`. Stan danych: pobranie z 2026-11-05. Kod, korpus JSON, graf odesłań i historia poprzedniego projektu nie są publikowane.
- Pełny opis danych w [S001](specs/S001-readme-opis-danych.md) (sekcja 5): zawartość, sposób wyboru aktów, układ katalogów i nazw plików, format pliku, wszystkie 19 pól nagłówka, wszystkie 24 kolumny indeksu, wartości `brzmienie` i `zrodlo_tekstu`, ograniczenia i status prawny.
- `README.md` po polsku, ograniczone do minimum: czym jest repozytorium, stan danych, zastrzeżenie prawne i odsyłacze.
- Na GitHubie ustawiono opis i tagi repozytorium.
- Bramki G1–G7 ([S001](specs/S001-readme-opis-danych.md)) sprawdzone poleceniami i przeglądem, bez testów automatycznych (repozytorium zawiera tylko dane): 1177 plików zgodnych z indeksem, opisane wszystkie pola i kolumny, `dane/` nietknięte, opis i tagi ustawione.
