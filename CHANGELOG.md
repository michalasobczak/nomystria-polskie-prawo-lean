# CHANGELOG

Chronologiczny zapis tego, co faktycznie dostarczono. Wpisy są uporządkowane według dat, najnowsze na górze.

## 2026-12-10

### S006 — HTML z API ELI obok tekstów w Markdown

- Specyfikacja [S006](specs/S006-html-obok-md.md): HTML z API ELI obok pliku Markdown tylko wtedy, gdy to ta sama wersja tekstu. Wersję wskazuje reguła z metadanych indeksu (brzmienie, tekst jednolity, zmiany po nim), a porównanie ciągów pięciu słów odrzuca HTML bez treści, inny akt i nieczytelny Markdown.
- 441 z 1177 aktów ma plik `.html` obok `.md` (170 tekstów aktu, 271 obwieszczeń tekstu jednolitego), w bajtach zwróconych przez API, łącznie 73,5 MB (w paczce gita +6,6 MB).
- [`dane/html.csv`](dane/html.csv): jeden wiersz na akt, z adresem w API ELI i sumą SHA-256 albo z przyczyną braku. 736 aktów bez HTML: 411 z powodu innej wersji lub braku daty (głównie zmiany ogłoszone po tekście jednolitym), 279 bez HTML w API ELI, 46 odrzuconych przez porównanie słów.
- Skrypt [`narzedzia/html_eli.py`](narzedzia/html_eli.py) (pobieranie do `.html-eli/` poza repozytorium, budowa i sprawdzenie bez sieci) i testy `narzedzia/test_html_eli.py`. `.gitattributes` wyłącza dla tych plików konwersję końców linii, żeby sumy SHA-256 zgadzały się po każdym klonie.
- Bramki G1–G6 zaliczone, w tym przebiegi czerwone (Kodeks cywilny z HTML z 1964 r., zmieniony bajt, obcy adres, zbędny plik, inny próg w specyfikacji). Pliki `.md`, indeks i `lean/` bez zmian; `lake build` bez błędów.

## 2026-12-09

### S005 — weryfikacja krzyżowa analiz (szkic)

- Specyfikacja [S005](specs/S005-weryfikacja-krzyzowa.md): znaleziska z analiz S003 ocenia na ślepo co najmniej trzech weryfikatorów spośród modeli Fable, GPT, Gemini i DeepSeek; statusy „potwierdzone”, „sporne” i „niepotwierdzone” zamiast usuwania; analiza równoległa drugim modelem; kalibracja na zestawie fałszywych znalezisk kontrolnych; przygotowanie przeglądu człowieka.

### S003 — przebieg analiz ustawa po ustawie (wznowiona)

- Skrypt [`narzedzia/przebieg.py`](narzedzia/przebieg.py): jedna ustawa na uruchomienie, od najnowszej; Claude Code bez interfejsu (Opus 5.5, wysiłek high, narzędzia tylko do odczytu); raport z nagłówkiem YAML w `analizy/`; mechaniczna kontrola cytatów; tabela w README z liczbą problemów według wagi; dziennik `analizy/przebieg.csv`; commit i push po każdej analizie.
- Raport z próby G6 dostał nagłówek YAML i pierwszy wiersz tabeli.
- Harmonogram launchd co godzinę (konfiguracja lokalna, poza repozytorium).
- Tabela analiz: najnowsza analiza na górze; kolumna „Cytaty” zastąpiona czasem zakończenia analizy, bez kolumny „W / Ś / N” (wynik kontroli cytatów zostaje w nagłówku raportu).

## 2026-12-08

### S004 — formalizacja strukturalna ustaw w Lean

- README: tabela specyfikacji (zamiast linii „Stan prac”) i akapit o poprzedniej postaci projektu.
- README: sekcja „Jednostki i odesłania” z wyjaśnieniem pojęć i podziałem odesłań według celu.
- README: sekcja „Co znalazł Lean” z wynikami i ośmioma sprawdzonymi przykładami martwych odesłań w przepisach obowiązujących.
- Repozytorium przemianowane na `michalasobczak/nomystria-polskie-prawo-lean` (stary adres przekierowuje). Nowy tytuł README, opis i tagi na GitHubie (`lean`, `lean4`, `formal-verification`, `cross-references`).
- Projekt Lean 4 w [`lean/`](lean/): 1177 aktów i 576 885 jednostek jako stałe, 393 659 odesłań jako twierdzenia o statusie celu albo polecenia `#brak` dla celów nieistniejących. `lake build` kompiluje cały korpus bez błędów (4568 zadań, ok. 9 min).
- Potok odesłań z poprzedniego projektu (S025, S027) przeniesiony do `lean/generator/` i uruchomiony na obecnych danych: 461 269 odesłań, kontrola cytatów bez błędów.
- Wyniki: [585 pewnych martwych odesłań](lean/wyniki/martwe-odeslania.md) w 232 aktach (próbka 20: 17 trafnych), 12 868 wątpliwych, [993 zdublowane numery jednostek](lean/wyniki/duplikaty.md), w większości podwójne wersje przepisów z odroczonym wejściem w życie.
- Bramki G1–G5 ([S004](specs/S004-lean-strukturalny.md)) zaliczone. Lean sprawdza spójność wyniku ekstraktora z indeksem jednostek; dokładność ekstrakcji pozostaje taka jak w S027.

### S003 — przebieg analiz ustawa po ustawie (wstrzymana)

- Specyfikacja przebiegu promptu S002 po całym korpusie, od najnowszej ustawy, jedna na godzinę, z tabelą w README. Wstrzymana przed implementacją na rzecz S004.

### S002 — prompt weryfikacyjny: analiza ustawy pod kątem wad usuwalnych inicjatywą ustawodawczą

- [`prompty/analiza-ustawy.md`](prompty/analiza-ustawy.md), wersja 1.0, dla asystenta AI z dostępem do repozytorium. Parametr `{{USTAWA}}`: ścieżka, ELI albo `losowo` (kryteria spełnia 300 aktów).
- Dziewięć kategorii wad (`SPRZ`, `NSP`, `LUKA`, `PROC`, `ODP`, `ODS`, `LOG`, `RED`, `DEL`) i procedura w sześciu krokach. Każde znalezisko kończy się propozycją brzmienia zmiany i uzasadnieniem (cel, różnice, skutki, w tym finansowe z art. 118 ust. 3 Konstytucji). Znalezisko bez propozycji trafia do „Odrzucone”.
- Zabezpieczenia wynikające z wycofania S006 w poprzednim projekcie (pominięty art. 42 KC): obowiązkowa kontrola przepisów ogólnych w korpusie (Konstytucja, KC, KPA, PPSA, KK) dla luk, niedokończonych procesów i braków odpowiedzialności, test falsyfikacji, dosłowne cytaty, rozróżnienie wad prawa od artefaktów konwersji, zgoda na pusty raport.
- Bramki G1–G5 ([S002](specs/S002-prompt-analizy-ustawy.md)) zaliczone przeglądem. G4: wszystkie przepisy z listy kontrolnej sprawdzone w korpusie.
- Próba G6: niezależny agent AI przeanalizował wylosowaną ustawę `DU/2018/1540` (dopłaty do czynszu w pierwszych latach najmu). Wynik: 5 znalezisk o wadze średniej lub niskiej z propozycjami zmian i 16 odrzuconych kandydatur. Wszystkie 45 cytatów jest dosłownie w korpusie, a przesłanki tekstowe znalezisk potwierdzono w pliku ustawy.
- Raport z próby opublikowany: [`analizy/DU_2018_1540-2026-12-08.md`](analizy/DU_2018_1540-2026-12-08.md) (wynik analizy AI, niesprawdzony przez prawnika).
- Prompt w wersji 1.1 po próbie: ziarno losowania, sekcja „Do sprawdzenia poza korpusem” (delegacje, usterki niesprawdzone w PDF-ie), pewność oceniana w granicach korpusu, projekty zmian w bloku `text`.

### S001 — opis danych, README, opis i tagi repozytorium

- Nowe repozytorium z samymi surowymi danymi: `dane/ustawy/` (1176 ustaw), `dane/konstytucja.md` i `dane/indeks.csv`. Stan danych: pobranie z 2026-11-05. Kod, korpus JSON, graf odesłań i historia poprzedniego projektu nie są publikowane.
- Pełny opis danych w [S001](specs/S001-readme-opis-danych.md) (sekcja 5): zawartość, sposób wyboru aktów, układ katalogów i nazw plików, format pliku, wszystkie 19 pól nagłówka, wszystkie 24 kolumny indeksu, wartości `brzmienie` i `zrodlo_tekstu`, ograniczenia i status prawny.
- `README.md` po polsku, ograniczone do minimum: czym jest repozytorium, stan danych, zastrzeżenie prawne i odsyłacze.
- Na GitHubie ustawiono opis i tagi repozytorium.
- Bramki G1–G7 ([S001](specs/S001-readme-opis-danych.md)) sprawdzone poleceniami i przeglądem, bez testów automatycznych (repozytorium zawiera tylko dane): 1177 plików zgodnych z indeksem, opisane wszystkie pola i kolumny, `dane/` nietknięte, opis i tagi ustawione.
