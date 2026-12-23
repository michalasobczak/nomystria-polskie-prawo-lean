# S019 — Pilot: 20 problemów w orzecznictwie NSA i WSA

- **Status:** dostarczona 2026-12-23 ([raport](../analizy/orzecznictwo/raport.md)); rozszerzenie czeka na decyzję użytkownika
- **Data:** 2026-12-22
- **Powiązane:** S003 (analizy), S017 (ranking usterek), S018 (kontrola końcowa)

## 1. TL;DR

Pilot na 20 problemach o wadze wysokiej z S018, których artykuł powołały sądy administracyjne. Szukamy ich w lokalnej bazie orzeczeń NSA i WSA. Wynik mówi, czy orzecznictwo rozwiązuje problem, potwierdza go, czy jest rozbieżne. Każde orzeczenie ma sygnaturę, link i cytat sprawdzony przez skrypt. Na końcu powstaje krótki raport. Pozostałe problemy nie wchodzą w zakres: o rozszerzeniu decyduje użytkownik po pilocie.

## 2. Abstract

S003, S013 i S018 oceniają same teksty ustaw. Wyroki TK widać tylko wtedy, gdy ustawa odnotowuje je w przypisie. Problem oznaczony „rozpatrzyć” mógł więc zostać już rozwiązany uchwałą NSA. Zdarza się też odwrotnie: rozbieżne wyroki potwierdzają, że luka jest prawdziwa i kosztowna.

Decyzja „sprawdzić” z S018 nie wystarcza. Model wybiera ją tylko wtedy, gdy sam zauważy zależność od orzecznictwa: 22 grudnia 2026 r., po ocenie około 1300 problemów, było ich 18, w tym część dotyczyła rozporządzeń.

Modele potrafią zmyślać sygnatury. Dlatego orzeczenia wyszukuje skrypt, a model ocenia wyłącznie teksty, które od niego dostał.

Historia decyzji: 2026-12-22 użytkownik zapytał, czy uwzględniamy orzecznictwo, i zlecił specyfikację przeglądu orzeczeń SN, NSA i TK. 2026-12-23 zlecił próbę na jednym problemie z pominięciem SN i TK oraz lokalną kopię danych w podkatalogu repozytorium wpisanym do `.gitignore`. Tego samego dnia zdecydował, że raport końcowy jest częścią S019, a nie osobną specyfikacją, oraz że S019 obejmuje pilot na 20 problemach w bazach NSA i WSA.

## 3. Objective

- **Cele:** ocena orzecznicza 20 problemów o wadze wysokiej z S018, których artykuł powołały NSA lub WSA; odpowiedź, jak często orzeczenia coś zmieniają; krótki raport.
- **Poza zakresem:** pozostałe problemy z S018 (rozszerzenie wymaga decyzji użytkownika po pilocie), SN i TK (brak pełnego, dostępnego zbioru), sądy powszechne, TSUE, ETPC, KIO, komentarze i glosy; zmiana wyników S003, S013 i S018; ocena skuteczności albo statusu poszczególnych składów orzekających.
- **Kryteria sukcesu:** bramki G1–G8.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `narzedzia/orzeczenia.py`, `narzedzia/test_orzeczenia.py` | kod: pobranie danych, wyszukiwanie, test G2, szacunek skali (DuckDB przez `uv`) | utworzone |
| `narzedzia/kontrola_orzecznictwa.py`, `narzedzia/test_kontrola_orzecznictwa.py` | kod: przebieg i sprawdzanie odpowiedzi | utworzone |
| `prompty/orzecznictwo.md` | prompt 1.0 | utworzony |
| `orzeczenia/` | dane lokalne, w `.gitignore`: 46 plików Parquet, 8,7 GB | utworzony |
| `analizy/orzecznictwo/raport.md` | raport końcowy z wnioskiem o rozszerzeniu | utworzony |
| `analizy/orzecznictwo/zestawienie.md` | wszystkie oceny, sygnatury i cytaty | utworzony |
| `analizy/orzecznictwo/DU_RRRR_POZ-ZN.json`, `druga-ocena/` | oceny Claude Opus 5.6 i GPT-6.3 Astra | utworzone |
| `analizy/orzecznictwo/kandydaci.json` | orzeczenia wybrane dla 20 problemów | utworzony |
| `analizy/orzecznictwo/test-wyszukiwania.json`, `kalibracja-*.json` | wyniki G2 i G4 | utworzone |
| `analizy/orzecznictwo/zrodla.json`, `skala.json` | zakres danych; szacunek liczby orzeczeń dla 1474 problemów | utworzone |
| `analizy/orzecznictwo/DU_2003_1568-Z1.md` | wynik ręcznej próby | utworzony |
| `README.md`, `README.en.md` | podsumowanie pilota | zmienione |

## 5. Functional Domain Changes

### Źródła

Stan sprawdzony 2026-12-22:

| Sąd | Źródło podstawowe | Zakres | Uzupełnienie |
| --- | --- | --- | --- |
| NSA i WSA | zbiór [JuDDGES/juddges-pl](https://huggingface.co/datasets/JuDDGES/juddges-pl), część `pl-nsa`: 2 254 392 orzeczenia z pełnym tekstem | do 2025-03-05 | nowsze: pojedyncze strony `orzeczenia.nsa.gov.pl/doc/…` |
| SN (poza zakresem) | [API SAOS](https://www.saos.org.pl/api/search/judgments), około 38 tys. orzeczeń | najnowsze z 2016-06-22 | nowsze: pliki PDF z `sn.pl` |
| TK (poza zakresem) | API SAOS, około 9,5 tys. orzeczeń | najnowsze z 2015-12-09 | nowsze: IPO (`ipo.trybunal.gov.pl`) i OTK ZU (`otkzu.trybunal.gov.pl`) |

- **Uzupełnienia nie są jeszcze potwierdzone.** `sn.pl` odpowiedział skryptowi stroną ochrony przed botami zamiast pliku PDF, a CBOSA zerwała połączenie. IPO i OTK ZU odpowiadają, ale nie mają udokumentowanego API.
- **Zasady dostępu:** przestrzegamy `robots.txt` i odstępów między zapytaniami (SN: 2 s). `robots.txt` CBOSA zabrania automatycznego użycia wyszukiwarki, więc jej nie odpytujemy. Nie obchodzimy zabezpieczeń przed botami.
- **Gdy źródła nie da się pobrać zgodnie z zasadami:** zostaje luka w zakresie, opisana w `zrodla.json` i przy każdym wyniku. Pytanie do sądu o udostępnienie danych wysyła użytkownik, jeśli tak zdecyduje.

### Przebieg dla jednego problemu

1. **Wyszukiwanie (skrypt, bez LLM).** Wejściem są przepisy z problemu: ELI ustawy i jednostka.
   - NSA i WSA: wyszukanie w pełnym tekście. Streszczenia w zbiorze ma tylko 15% orzeczeń, więc nie wystarczają.
   - Numery Dz.U. tekstów jednolitych są sprowadzane do ustawy pierwotnej. Orzeczenie powołuje zwykle tekst jednolity, a korpus używa ELI aktu.
2. **Wybór kandydatów (skrypt).** Do 12 orzeczeń: 6 najtrafniejszych, potem orzeczenia NSA z pierwszej setki (razem do 6 NSA, najpierw uchwały), reszta według trafności. Trafność liczy się ze słów problemu w rozważaniach sądu. Problem bez kandydatów dostaje „brak orzeczeń” i nie trafia do modelu.
3. **Ocena (LLM).** Model dostaje problem, tekst przepisu i fragmenty kandydatów. Odróżnia stanowisko sądu od przytoczonych stanowisk stron i cytuje tylko sąd. Nie ma dostępu do sieci i nie może podać orzeczenia spoza listy.
4. **Sprawdzenie (skrypt).** Sygnatura musi być na liście kandydatów, a cytat musi występować dosłownie w tekście orzeczenia. Błędna odpowiedź wraca raz do poprawy.

### Oceny

| Ocena | Kiedy | Skutek dla problemu |
| --- | --- | --- |
| rozwiązane | uchwała NSA albo utrwalona linia (co najmniej 3 zgodne orzeczenia, w tym 1 NSA, żadnego przeciwnego wśród kandydatów) daje jednoznaczną odpowiedź; same wyroki WSA nie wystarczą | schodzi z listy pilnych; zostaje jako „warto wpisać do ustawy” |
| częściowo | orzeczenie rozwiązuje część problemu albo zapadło na tle podobnego przepisu | zostaje, z opisem reszty |
| potwierdzone | sąd wprost wskazał lukę, sprzeczność albo potrzebę zmiany ustawy, a przepisu nie zmieniono | idzie na początek listy |
| rozbieżne | orzeczenia dają różne odpowiedzi | idzie na początek listy |
| brak orzeczeń | żaden kandydat nie dotyczy problemu | bez zmian |

### Raport końcowy

- **Zawartość:** 20 problemów pilota: najpierw „potwierdzone” i „rozbieżne”, potem pozostałe. Na końcu wniosek, czy warto rozszerzać przebieg, z szacunkiem czasu i zużycia kont.
- **Pozycja:** przepis, wada w dwóch zdaniach, stanowisko sądów z cytatem i linkiem, propozycja zmiany z raportu S003, poprawki do opisu wynikające z orzeczeń.
- **Bez zmian w S003 i S018:** nieścisłości wykryte dzięki orzeczeniom są opisane tylko tutaj.

### Reguły i przypadki brzegowe

- **„Brak orzeczeń” nie znaczy, że orzeczeń nie ma.** Wynik podaje zawsze, do jakiej daty sięgały dane każdego sądu.
- **Zmiana przepisu po orzeczeniu:** model porównuje brzmienie cytowane w orzeczeniu z obecnym. Gdy różnica dotyczy problemu, orzeczenie nie może dać oceny „rozwiązane”.
- **Wyrok TK o niekonstytucyjności** bez późniejszej zmiany ustawy to „potwierdzone”, a nie „rozwiązane”.
- **Problemy „sprawdzić” zależne od rozporządzenia lub prawa UE** dostają adnotację, że S019 ich nie rozstrzyga.
- **Odporność:** blokada, wznawianie, przerwa po limicie konta i commit partiami jak w S018.
- **Dane osobowe:** orzeczenia są zanonimizowane u źródła. W repozytorium zapisujemy sygnaturę, datę, sąd, link i krótki cytat, bez nazwisk sędziów i stron. Pełne teksty zostają poza repozytorium.
- **README:** krótkie podsumowanie pilota, bez nowej kolumny w tabeli.

## 6. Critical Path

1. Zakończenie S018 i zamrożenie listy problemów.
2. Pobranie danych NSA i WSA (zrobione).
3. Tablica tekstów jednolitych i test wyszukiwania na znanych orzeczeniach (G2).
4. Prompt, sprawdzanie odpowiedzi, testy.
5. Pilot: 20 problemów, zestawienie.
6. Raport z wnioskiem o rozszerzeniu.

Warunek ukończenia: 20 problemów pilota ma ocenę, a raport jest opublikowany.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Źródła | `zrodla.json` podaje zakres dat i liczbę orzeczeń każdego sądu; dostęp zgodny z `robots.txt` | przegląd pliku i kodu | pilot |
| G2 | Wyszukiwanie | dla 30 znanych par „przepis – orzeczenie” właściwe orzeczenie jest wśród kandydatów co najmniej 27 razy; pary mieszczą się w zakresie danych | test na zapisanym zestawie | pilot |
| G3 | Fałszywe orzeczenia | 0 sygnatur spoza listy kandydatów i 0 cytatów niewystępujących w tekście orzeczenia | skrypt | commit |
| G4 | Kalibracja | z 12 par z niepasującym orzeczeniem co najmniej 11 bez oceny „rozwiązane”, osobno dla każdego modelu | `--kalibracja` | przebieg |
| G5 | Kompletność | wszystkie 20 problemów pilota ma ocenę; `raport.md` gotowy | `zestawienie.md`, `raport.md` | zamknięcie |
| G6 | Powtarzalność | druga ocena wszystkich 20 problemów innym modelem: zgodność „rozwiązane” albo nie co najmniej 80% | porównanie | zamknięcie |
| G7 | Wejścia nietknięte | `dane/`, `analizy/DU_*.md`, `analizy/weryfikacja/` i `analizy/kontrola/` bez zmian | `git diff --stat` | zamknięcie |
| G8 | Repozytorium | brak pełnych tekstów orzeczeń i nazwisk w commitach | test i przegląd próby | commit |

### Wyniki bramek (2026-12-23)

| # | Wynik | Szczegóły |
| --- | --- | --- |
| G1 | zaliczona | 2 254 392 orzeczenia, 1981-01-07 do 2025-03-05; wyszukiwarka CBOSA nieużywana |
| G2 | zaliczona: 27 z 30 | Pierwsza próba dała 17 z 26, więc zmieniono ranking. Druga dała 30 z 30, ale teza została w tekście i ułatwiała szukanie. Po jej wycięciu i wylosowaniu nowych par: 27 z 30. Pary pochodzą z oficjalnych tez, a to łatwiejsze niż szukanie po opisie problemu. |
| G3 | zaliczona: 0 i 0 | obie oceny, wszystkie odpowiedzi poprawne za pierwszym razem |
| G4 | zaliczona: 12 z 12 | osobno Claude i GPT |
| G5 | zaliczona: 20 z 20 | raport gotowy |
| G6 | zaliczona: 20 z 20 | Mało mówi, bo żaden model nie wybrał „rozwiązane”. Ta sama ocena: 17 z 20; „brak” albo nie: 18 z 20. |
| G7 | zaliczona | bez zmian w plikach wejściowych |
| G8 | zaliczona | jeden cytat skrócono, bo zawierał nazwisko zastępcy Rzecznika; test pilnuje długości cytatów i nazwisk sędziów |

## 8. Expected Outcome

- **Efekt bezpośredni:** przy 20 problemach widać, co powiedziały o nich NSA i WSA.
- **Efekt mierzalny:** liczba problemów w każdej ocenie, z podziałem na sądy; krótsza lista spraw do zmiany ustawy.
- **Skutki uboczne:** 8,7 GB danych lokalnie; zużycie limitów kont modeli.
- **Wycofanie:** usunięcie `analizy/orzecznictwo/`, podsumowania w README i katalogu `orzeczenia/`.

## 9. Additional Information

- **Skala (pomiar 2026-12-23):** z 1474 problemów „rozpatrzyć” artykuł powołany w podstawach prawnych orzeczeń ma 587 (289 co najmniej 10 razy), w 275 powołano tylko ustawę, a w 612 nic. Dla wagi wysokiej: 20, 7 i 23 z 50. To górna granica: powołany artykuł nie znaczy, że sąd zajął się tą wadą. Pomiar dopasowuje ustawy po tytułach, więc jest przybliżony. 59 problemów „sprawdzić” nie zmierzono.
- **Ograniczenie:** ocena AI, niesprawdzona przez prawnika.
- **Ograniczenie:** bez SN i sądów powszechnych „brak orzeczeń” nic nie mówi o sprawach cywilnych, karnych i pracowniczych. Wyroki TK widać tylko wtedy, gdy powołują je sądy administracyjne albo przypis w ustawie.
- **Odrzucone alternatywy:** pytanie modelu o orzeczenia z pamięci (zmyślone sygnatury); odpytywanie wyszukiwarki CBOSA (zakaz w `robots.txt`); komercyjne bazy prawnicze (płatne, warunki publikacji cytatów niesprawdzone).
- **Zależności zewnętrzne:** Hugging Face i serwis orzeczeń NSA.
- **Otwarte pytanie:** czy rozszerzyć przebieg na około 333 problemy, których przepis powołuje co najmniej 150 orzeczeń. Decyduje użytkownik; uzasadnienie w raporcie.
- **Znane ograniczenie kodu:** pierwszeństwo NSA przy wyborze kandydatów nie obejmuje orzeczeń sprzed 2004 r., bo ówczesne ośrodki NSA mają w zbiorze inne nazwy.
- **Próba (2026-12-23):** [DU/2003/1568 Z1](../analizy/orzecznictwo/DU_2003_1568-Z1.md), ocena „potwierdzone”. Orzeczenia skorygowały też dwa szczegóły opisu problemu. Wnioski dla przebiegu:
  - przeszukanie wszystkich pełnych tekstów trwa około 20 s;
  - ten sam zwrot w streszczeniach i tezach znajduje 80 z 2924 orzeczeń;
  - teksty orzeczeń przytaczają też stanowiska stron, więc prompt i sprawdzanie muszą odróżniać je od stanowiska sądu;
  - próbę zrobiono ręcznie, bez promptu i skryptu przebiegu, więc nie zalicza ona bramek G2–G4.
- **Dane (2026-12-23):** zbiór ma licencję CC BY 4.0 dla warstwy opracowanej przez autorów. Pominięto kolumny z sentencją i uzasadnieniem, bo powtarzają pełny tekst. Karta zbioru obiecuje orzeczenia SN, ale część `pl-court` ich nie zawiera. W części `pl-nsa` jest 2476 orzeczeń SN i 413 TK, najnowsze z 2006 r. Nowsze orzeczenia TK są w serwisie OTK ZU; masowe pobieranie niesprawdzone.
