# CHANGELOG

Chronologiczny zapis tego, co faktycznie dostarczono. Wpisy są uporządkowane według dat, najnowsze na górze.

## 2026-12-10

### S009 — skutki praktyczne i projekty poprawek potwierdzonych odesłań

- Specyfikacja [S009](specs/S009-skutki-i-poprawki-martwych-odeslan.md), [208 ocen](lean/wyniki/s009/werdykty.jsonl), skrypt kontroli i zestawienia [`zestaw_skutkow.py`](lean/wyniki/s009/zestaw_skutkow.py), [raport z projektami poprawek według ustaw](lean/wyniki/s009/skutki.md), [dane](lean/wyniki/s009/skutki.json) i [pełne sprawdzenie celów](lean/wyniki/s009/sprawdzenie-celow.json).
- Skutek każdej z 208 pozycji potwierdzonych w S006 i S007 (107 ustaw): **2 luki**, w których wybór następcy należy do ustawodawcy (art. 131 ust. 2 pkt 2 Prawa o ruchu drogowym, art. 54 ust. 13 ustawy o zawodzie fizjoterapeuty), 175 odesłań do wykładni, 11 przepisów lub jednostek bez przedmiotu, 20 odesłań, które nadal działają (przepisy przejściowe, dawne skazania i sprawy zamknięte).
- **154 projekty poprawek** w technice prawodawczej, w tym 2 konieczne; 5 pozycji z art. 4a DU/1993/78 (skutki wyroków Trybunału Konstytucyjnego) ocenionych bez projektowania brzmienia nowelizacji; 1 pozycja z celem „do potwierdzenia”. Każdy projekt ma dowód z nowelizacji, która uchyliła albo przeniosła cel. Projekt obejmuje cały przepis, także sąsiednie martwe odesłania. Skrypt sprawdza cytaty, wyrazy zastępowane i skreślane, uchylane jednostki oraz to, że dowód wskazuje akt i artykuł; nie sprawdza nowego brzmienia ani trafności celu.
- Próba ślepa 30 pozycji w osobnej sesji tego samego modelu: zgodność skutku 26 z 30 (kappa 0,56), wynik w [proba-slepa.json](lean/wyniki/s009/proba-slepa.json). Przeglądy zmieniły ocenę 7 z 8 pierwotnych luk. Próba ślepa 30 celów: cel bez rozbieżności w 20 z 30 projektów, 6 błędnych celów poprawionych, wynik w [proba-celow.json](lean/wyniki/s009/proba-celow.json).
- Pełne ślepe sprawdzenie celów 105 pozostałych projektów: cel bez rozbieżności w 83 ze 105 (Wilson 95%: 70,3–85,7%; bez 4 wycofanych po wyrokach TK: 79 ze 101, Wilson 95%: 69,2–85,2%), 22 projekty błędne albo niepełne, wszystkie poprawione po sprawdzeniu w tekście nowelizacji (m.in. omyłka „art. 281” zamiast „art. 261” Prawa wodnego od dnia uchwalenia, łapownictwo przeniesione do art. 54 ustawy o refundacji leków). Wśród obecnych 154 projektów cel 127 sprawdzono ślepo. Dwie pary nakładających się projektów scalone, trzy pozycje bez projektu. Ocena: Claude Opus 5.5, bez przeglądu prawnika.

### S007 — niezależna weryfikacja S006 przez GPT

- [S007](specs/S007-niezalezna-weryfikacja-S006.md), niezależny skrypt [`narzedzia/weryfikuj_s006.py`](narzedzia/weryfikuj_s006.py), [raport](lean/wyniki/s007/audyt-gpt.md) i [585 ocen ze źródłami oraz SHA-256](lean/wyniki/s007/audyt-gpt.json).
- Claude i GPT wspólnie potwierdzają **515 wskazań o poprawnym adresie martwego celu w 204 ustawach**: 208 z kategorii merytorycznej S006 w 107 ustawach i 307 z kategorii bez skutku praktycznego. Osobno: 7 błędnych adresów wymagających korekty oraz 63 fałszywe alarmy.
- Precyzja oryginalnych adresów: **515/585 = 88,03%**; wcześniejsze 89,23% obejmuje siedem korekt. Po usunięciu powtórzeń par źródło–cel: 506/575 = 88,00%.
- Ponownie pobrane teksty jednolite i ujednolicone w PDF, HTML ELI w brzmieniu pierwotnym oraz konkretne nowelizacje dla 14 pozycji. Zakres źródeł i ograniczenia czasowe są opisane; liczby nie są oceną potrzeby nowelizacji wszystkich wskazań.
- Oba README podają zweryfikowane liczby. Baner opisuje projekt jako automatyczną analizę polskiego prawa za pomocą AI; pozostają cztery etykiety: prawo, analizy AI, ISAP i stan danych. Oryginalne wyniki S006, korpus i moduły Lean zachowane.

### S006 — przegląd wszystkich 585 pewnych martwych odesłań

- Specyfikacja [S006](specs/S006-przeglad-martwych-odeslan.md), skrypty [`narzedzia/przeglad_odeslan.py`](narzedzia/przeglad_odeslan.py) (kontekst pozycji, zestawienie) i [`narzedzia/sprawdz_eli.py`](narzedzia/sprawdz_eli.py) (porównanie z tekstami jednolitymi z Dziennika Ustaw, PDF z API ELI).
- Wynik [martwe-odeslania-przeglad.md](lean/wyniki/martwe-odeslania-przeglad.md): 212 trafnych odesłań w przepisach merytorycznych (109 ustaw), 310 trafnych bez skutku praktycznego, 63 fałszywe alarmy. Ocena: agenty AI, bez przeglądu prawnika.
- Porównanie z tekstami jednolitymi: 207 z 212 trafnych merytorycznych potwierdzonych, żadna pozycja sprzeczna; pozostałe oznaczone (zmiany po dacie tekstu jednolitego, brak tekstu jednolitego).

### Licencja i README po angielsku

- Licencje: kod i prompty na [MIT](LICENSE); konwersja tekstów, indeks i pliki wygenerowane w `lean/` na CC0 1.0; analizy, specyfikacje i dokumentacja na CC BY 4.0. Teksty ustaw nie podlegają prawu autorskiemu (art. 4 pkt 1 ustawy o prawie autorskim i prawach pokrewnych).
- Skrócona angielska wersja README: [README.en.md](README.en.md) (opis projektu bez tabel i wyników).

## 2026-12-10

### S003 — przebieg analiz

- Tempo przebiegu: kolejna analiza 15 minut po poprzedniej zamiast godzinę (launchd `StartInterval` 900).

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
