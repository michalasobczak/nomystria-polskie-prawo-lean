# CHANGELOG

Chronologiczny zapis tego, co faktycznie dostarczono. Wpisy są uporządkowane według dat, najnowsze na górze.

## 2026-12-11

### S005 — anulowana

- Specyfikacja [S005](specs/S005-weryfikacja-krzyzowa.md) (weryfikacja krzyżowa czterema modelami) oznaczona jako anulowana; weryfikację krzyżową analiz realizuje [S013](specs/S013-weryfikacja-krzyzowa-gemini.md).

### Przegląd bezpieczeństwa repozytorium i ograniczenia przebiegu S003

- Przegląd całego repozytorium (3926 plików) i pełnej historii (301 commitów, z plikami usuniętymi): **brak tokenów, kluczy, haseł i prywatnych rozmów**, brak ukrytego kodu (`eval`/`exec`, `shell=True`, bloki base64, `curl | sh`), brak ukrytych znaków Unicode i fraz prompt injection w ustawach, raportach, promptach i specyfikacjach. Sieci używają tylko dwa skrypty uruchamiane ręcznie, wyłącznie do `api.sejm.gov.pl`; Lean nie ma zależności zewnętrznych; brak CI. Jedyna drobna uwaga: 82 starsze commity mają adres autora z nazwą lokalnego komputera; historia zostaje bez przepisywania.
- Przebieg analiz działa w wyizolowanej maszynie wirtualnej. Mimo to wprowadzono dwa ograniczenia dla dwóch dróg ataku, które próba potwierdziła:
  1. **Kod z PR nie uruchomi się przy analizie.** Agent nie wczytuje już ustawień projektu (`--setting-sources ""`), bo `.claude/settings.json` dodany w PR mógł wykonać hooki na maszynie. Przebieg wstrzymuje analizę, gdy w repozytorium pojawią się pliki konfiguracji lub instrukcji agentów (`.claude/`, `CLAUDE.md`, `AGENTS.md`, `.mcp.json` i podobne).
  2. **Analiza czyta tylko `dane/`.** Hook [`narzedzia/straznik_odczytu.py`](narzedzia/straznik_odczytu.py) odrzuca każdy odczyt i wyszukiwanie spoza `dane/`, bo reguły uprawnień nie ograniczały odczytu (model przeczytał plik spoza repozytorium). Raport ze wzorcem sekretu nie jest publikowany.
- Testy: [`narzedzia/test_bezpieczenstwo.py`](narzedzia/test_bezpieczenstwo.py) (strażnik, dowiązania, pliki agentów, sekrety, flagi CLI); próba na modelu Haiku z flagami przebiegu: przeszukanie korpusu działa, odczyt `~/.ssh` i kodu repozytorium zablokowany. Specyfikacja [S003](specs/S003-przebieg-analiz.md) uzupełniona.

### S013 — weryfikacja krzyżowa analiz modelem Gemini 4 Neon

- Specyfikacja [S013](specs/S013-weryfikacja-krzyzowa-gemini.md), prompt weryfikatora [`prompty/weryfikacja-znaleziska.md`](prompty/weryfikacja-znaleziska.md), skrypt [`narzedzia/weryfikacja.py`](narzedzia/weryfikacja.py) z listą modeli w [`narzedzia/modele.json`](narzedzia/modele.json) i testy regresji [`narzedzia/test_weryfikacja.py`](narzedzia/test_weryfikacja.py) (bez sieci, atrapa CLI, bramki negatywne).
- Kalibracja na [12 znaleziskach kontrolnych](analizy/weryfikacja/kontrolne/): 12 z 12 odrzuconych, za każdym razem z przepisem obalającym.
- Werdykty dla wszystkich **348 znalezisk ze 105 raportów**: 334 potwierdzone, 6 odrzuconych (wszystkie z cytatem zgodnym z korpusem), 8 niepewnych; 235 propozycji zmian do poprawy, 27 wag zawyżonych. [Zestawienie](analizy/weryfikacja/zestawienie.md).
- Kolumna „Weryfikacja” w tabeli analiz README: `narzedzia/przebieg.py` dopisuje przy każdej ustawie potwierdzone problemy / wszystkie z odsetkiem i odsyłaczem do werdyktów, a nad tabelą sumę (dziś 334 z 348).
- Kontrola ręczna 34 pozycji w osobnej, ślepej ocenie: potwierdzenia zgodne 20 z 20, odrzucenia 3 z 6 (3 sporne do przeglądu człowieka), niepewne rozstrzygnięte 8 z 8 przy dostępie do źródeł spoza tekstu ustawy. Raporty S003 bez zmian. Ocena: Gemini 4 Neon, kontrola: Claude Fable 5.2, bez przeglądu prawnika.

## 2026-12-10

### S008 — świeża próba reguł i pełny przegląd wątpliwych martwych odesłań

- Etapy 1 i 2 w sekcji 9 specyfikacji [S008](specs/S008-przeglad-watpliwych-odeslan.md), skrypt [`lean/wyniki/s008/pelny_przeglad.py`](lean/wyniki/s008/pelny_przeglad.py), [wynik](lean/wyniki/s008/pelny_przeglad.md) i [lista trafnych merytorycznych](lean/wyniki/s008/trafne_merytoryczne.md).
- Świeża próba 105 pozycji objętych regułami: 1 trafna (1,0%, 0,2–5,2%). Reguła 7 trafiała zakresy bez żywego elementu i obejmuje teraz tylko warstwę „jednostka uchylona”. Filtr: [6 682 pozycji](lean/wyniki/s008/reguly_po_probie.csv), w próbie 0 trafnych ze 104, górna granica 5,6% (z wagami warstw).
- Pełny przegląd wszystkich **6 186 pozycji poza filtrem** w tekstach z API ELI: **1 017 trafnych, w tym 187 w przepisach merytorycznych w 94 ustawach** i 830 w przepisach przejściowych, końcowych lub o wejściu w życie. Fałszywych alarmów jest 5 169: inny akt 2 134, ekstraktor lub indeks 1 965, konwersja 577, brzmienie historyczne lub przepis zmieniający 437, wnętrze zakresu 49, błąd tekstu ELI 7. Dla wszystkich 12 868 wątpliwych: 1 017–1 386 trafnych.
- Ślepa kontrola 309 pozycji (ok. 5% każdej partii): zgodność 306 z 309, kappa 0,97. Wynik mieści się w przedziałach szacunku z próby 161 (trafne 984, 592–1 562; merytoryczne 161, 39–619). Ocena: Claude Opus 5.5, bez przeglądu prawnika.

### S008 — przegląd wątpliwych martwych odesłań na próbie

- Specyfikacja [S008](specs/S008-przeglad-watpliwych-odeslan.md), skrypt [`lean/wyniki/s008/przeglad_watpliwych.py`](lean/wyniki/s008/przeglad_watpliwych.py) (odtworzenie próby, szacunki, reguły) i [wynik](lean/wyniki/s008/rozstrzygniecia.md) dla 161 pozycji próby warstwowej z 12 868 wątpliwych, rozstrzygniętych w tekstach z API ELI.
- Szacunek: **91,2% fałszywych alarmów**; trafnych martwych odesłań **1 132 (680–1 841)**, z tego w przepisach merytorycznych **145 (37–556)**. Najczęstsze przyczyny fałszywych alarmów: odesłanie do innego aktu, ograniczenia ekstraktora lub indeksu jednostek, błędy konwersji PDF.
- Druga, ślepa ocena: zgodność 151 z 161, kappa 0,70; pięć werdyktów pierwszej oceny poprawionych (ucięty cytat). Wariant z uchylonym elementem wnętrza zakresu liczonym jako trafny: 1 733 trafnych (1 163–2 523).
- Siedem reguł na polach `martwe-odeslania.json` obejmuje [6 752 pozycji](lean/wyniki/s008/reguly.csv); w próbie 80 z 80 trafionych to fałszywe alarmy. Reguły dobrano na tej samej próbie; przed zdejmowaniem pozycji potrzebna świeża próba. Ocena: Claude Opus 5.5, bez przeglądu prawnika. Lista S004, korpus i moduły Lean bez zmian.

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
