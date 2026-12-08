# CHANGELOG

Chronologiczny zapis tego, co faktycznie dostarczono. Wpisy są uporządkowane według dat, najnowsze na górze.

## 2026-12-08

### S002 — prompt weryfikacyjny: analiza ustawy pod kątem wad usuwalnych inicjatywą ustawodawczą

- [`prompty/analiza-ustawy.md`](prompty/analiza-ustawy.md), wersja 1.0, dla asystenta AI z dostępem do repozytorium. Parametr `{{USTAWA}}`: ścieżka, ELI albo `losowo` (kryteria spełnia 300 aktów).
- Dziewięć kategorii wad (`SPRZ`, `NSP`, `LUKA`, `PROC`, `ODP`, `ODS`, `LOG`, `RED`, `DEL`) i procedura w sześciu krokach. Każde znalezisko kończy się propozycją brzmienia zmiany i uzasadnieniem (cel, różnice, skutki, w tym finansowe z art. 118 ust. 3 Konstytucji). Znalezisko bez propozycji trafia do „Odrzucone”.
- Zabezpieczenia wynikające z wycofania S006 w poprzednim projekcie (pominięty art. 42 KC): obowiązkowa kontrola przepisów ogólnych w korpusie (Konstytucja, KC, KPA, PPSA, KK) dla luk, niedokończonych procesów i braków odpowiedzialności, test falsyfikacji, dosłowne cytaty, rozróżnienie wad prawa od artefaktów konwersji, zgoda na pusty raport.
- Bramki G1–G5 ([S002](specs/S002-prompt-analizy-ustawy.md)) zaliczone przeglądem. G4: wszystkie przepisy z listy kontrolnej sprawdzone w korpusie.
- Próba G6: niezależny agent AI przeanalizował wylosowaną ustawę `DU/2018/1540` (dopłaty do czynszu w pierwszych latach najmu). Wynik: 5 znalezisk o wadze średniej lub niskiej z propozycjami zmian i 16 odrzuconych kandydatur. Wszystkie 45 cytatów jest dosłownie w korpusie, a przesłanki tekstowe znalezisk potwierdzono w pliku ustawy.
- Prompt w wersji 1.1 po próbie: ziarno losowania, sekcja „Do sprawdzenia poza korpusem” (delegacje, usterki niesprawdzone w PDF-ie), pewność oceniana w granicach korpusu, projekty zmian w bloku `text`.

### S001 — opis danych, README, opis i tagi repozytorium

- Nowe repozytorium z samymi surowymi danymi: `dane/ustawy/` (1176 ustaw), `dane/konstytucja.md` i `dane/indeks.csv`. Stan danych: pobranie z 2026-11-05. Kod, korpus JSON, graf odesłań i historia poprzedniego projektu nie są publikowane.
- Pełny opis danych w [S001](specs/S001-readme-opis-danych.md) (sekcja 5): zawartość, sposób wyboru aktów, układ katalogów i nazw plików, format pliku, wszystkie 19 pól nagłówka, wszystkie 24 kolumny indeksu, wartości `brzmienie` i `zrodlo_tekstu`, ograniczenia i status prawny.
- `README.md` po polsku, ograniczone do minimum: czym jest repozytorium, stan danych, zastrzeżenie prawne i odsyłacze.
- Na GitHubie ustawiono opis i tagi repozytorium.
- Bramki G1–G7 ([S001](specs/S001-readme-opis-danych.md)) sprawdzone poleceniami i przeglądem, bez testów automatycznych (repozytorium zawiera tylko dane): 1177 plików zgodnych z indeksem, opisane wszystkie pola i kolumny, `dane/` nietknięte, opis i tagi ustawione.
