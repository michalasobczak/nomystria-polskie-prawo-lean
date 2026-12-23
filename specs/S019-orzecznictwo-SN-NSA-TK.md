# S019 — Orzecznictwo SN, NSA i TK: czy sądy zamknęły już lukę

- **Status:** w realizacji (próba na 1 problemie, tylko sądy administracyjne)
- **Data:** 2026-12-22
- **Powiązane:** S003 (analizy), S017 (ranking usterek), S018 (kontrola końcowa)

## 1. TL;DR

Dla każdego problemu, który w S018 dostał decyzję „rozpatrzyć” albo „sprawdzić”, szukamy orzeczeń Sądu Najwyższego, Naczelnego Sądu Administracyjnego i Trybunału Konstytucyjnego. Wynik mówi, czy orzecznictwo rozwiązuje problem, potwierdza go, czy jest rozbieżne. Każde orzeczenie ma sygnaturę, link i cytat sprawdzony przez skrypt.

## 2. Abstract

S003, S013 i S018 oceniają same teksty ustaw. Wyroki TK widać tylko wtedy, gdy ustawa odnotowuje je w przypisie. Problem oznaczony „rozpatrzyć” mógł więc zostać już rozwiązany uchwałą SN lub NSA. Zdarza się też odwrotnie: rozbieżne wyroki potwierdzają, że luka jest prawdziwa i kosztowna.

Decyzja „sprawdzić” z S018 nie wystarcza. Model wybiera ją tylko wtedy, gdy sam zauważy zależność od orzecznictwa: 22 grudnia 2026 r., po ocenie około 1300 problemów, było ich 18, w tym część dotyczyła rozporządzeń.

Modele potrafią zmyślać sygnatury. Dlatego orzeczenia wyszukuje skrypt, a model ocenia wyłącznie teksty, które od niego dostał.

Historia decyzji: 2026-12-22 użytkownik zapytał, czy uwzględniamy orzecznictwo, i zlecił specyfikację przeglądu orzeczeń SN, NSA i TK. 2026-12-23 zlecił próbę na jednym problemie z pominięciem SN i TK oraz lokalną kopię danych w podkatalogu repozytorium wpisanym do `.gitignore`.

## 3. Objective

- **Cele:** ocena orzecznicza każdego problemu „rozpatrzyć” i „sprawdzić” z S018; lista problemów rozwiązanych przez sądy; lista problemów potwierdzonych lub z rozbieżnym orzecznictwem.
- **Poza zakresem:** sądy powszechne, wyroki WSA jako samodzielna podstawa oceny, TSUE, ETPC, KIO, komentarze i glosy; zmiana wyników S003, S013 i S018; ocena skuteczności albo statusu poszczególnych składów orzekających.
- **Kryteria sukcesu:** bramki G1–G8.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `narzedzia/orzeczenia.py` | kod: pobranie i stan danych (DuckDB przez `uv`) | utworzony |
| `narzedzia/orzeczenia.py`, `narzedzia/test_orzeczenia.py` | kod: wyszukiwanie i testy | do utworzenia |
| `analizy/orzecznictwo/DU_2003_1568-Z1.md` | wynik próby | utworzony |
| `narzedzia/kontrola_orzecznictwa.py`, `narzedzia/test_kontrola_orzecznictwa.py` | kod: przebieg i sprawdzanie odpowiedzi | do utworzenia |
| `prompty/orzecznictwo.md` | prompt | do utworzenia |
| `orzeczenia/` | dane lokalne, w `.gitignore`: 46 plików Parquet, 8,7 GB | utworzony |
| `analizy/orzecznictwo/DU_RRRR_POZ.json` i `.md` | dane: ocena, sygnatury, linki, cytaty | do utworzenia |
| `analizy/orzecznictwo/zestawienie.md` | liczby, listy problemów, zakres źródeł | do utworzenia |
| `analizy/orzecznictwo/zrodla.json` | stan źródeł: data pobrania, liczba orzeczeń, najstarsze i najnowsze | do utworzenia |
| `narzedzia/przebieg.py`, `README.md` | kolumna „Orzecznictwo” i podsumowanie | do zmiany |

## 5. Functional Domain Changes

### Źródła

Stan sprawdzony 2026-12-22:

| Sąd | Źródło podstawowe | Zakres | Uzupełnienie |
| --- | --- | --- | --- |
| NSA i WSA | zbiór [JuDDGES/juddges-pl](https://huggingface.co/datasets/JuDDGES/juddges-pl), część `pl-nsa`: 2 254 392 orzeczenia z pełnym tekstem | do 2025-03-05 | nowsze: pojedyncze strony `orzeczenia.nsa.gov.pl/doc/…` |
| SN | [API SAOS](https://www.saos.org.pl/api/search/judgments), około 38 tys. orzeczeń | najnowsze z 2016-06-22 | nowsze: pliki PDF z `sn.pl` |
| TK | API SAOS, około 9,5 tys. orzeczeń | najnowsze z 2015-12-09 | nowsze: IPO (`ipo.trybunal.gov.pl`) i OTK ZU (`otkzu.trybunal.gov.pl`) |

- **Uzupełnienia nie są jeszcze potwierdzone.** `sn.pl` odpowiedział skryptowi stroną ochrony przed botami zamiast pliku PDF, a CBOSA zerwała połączenie. IPO i OTK ZU odpowiadają, ale nie mają udokumentowanego API.
- **Zasady dostępu:** przestrzegamy `robots.txt` i odstępów między zapytaniami (SN: 2 s). `robots.txt` CBOSA zabrania automatycznego użycia wyszukiwarki, więc jej nie odpytujemy. Nie obchodzimy zabezpieczeń przed botami.
- **Gdy źródła nie da się pobrać zgodnie z zasadami:** zostaje luka w zakresie, opisana w `zrodla.json` i przy każdym wyniku. Pytanie do sądu o udostępnienie danych wysyła użytkownik, jeśli tak zdecyduje.

### Przebieg dla jednego problemu

1. **Wyszukiwanie (skrypt, bez LLM).** Wejściem są przepisy z problemu: ELI ustawy i jednostka.
   - NSA: wyszukanie w pełnym tekście. Streszczenia w zbiorze ma tylko 15% orzeczeń, więc nie wystarczają.
   - SN i TK: wyszukanie odesłania do ustawy i artykułu w pełnym tekście.
   - Numery Dz.U. tekstów jednolitych są sprowadzane do ustawy pierwotnej. Orzeczenie powołuje zwykle tekst jednolity, a korpus używa ELI aktu.
2. **Wybór kandydatów (skrypt).** Do 12 orzeczeń, w kolejności: wyroki TK o tym przepisie, uchwały SN i NSA (najpierw większe składy), pozostałe orzeczenia SN i NSA według trafności słów kluczowych i daty. Wyroki WSA służą tylko do liczenia, jak często przepis trafia do sądu.
3. **Ocena (LLM).** Model dostaje problem, tekst przepisu i fragmenty kandydatów. Nie ma dostępu do sieci i nie może podać orzeczenia spoza listy.
4. **Sprawdzenie (skrypt).** Sygnatura musi być na liście kandydatów, a cytat musi występować dosłownie w tekście orzeczenia. Błędna odpowiedź wraca raz do poprawy.

### Oceny

| Ocena | Kiedy | Skutek dla problemu |
| --- | --- | --- |
| rozwiązane | uchwała SN lub NSA, wyrok TK albo utrwalona linia (co najmniej 3 zgodne orzeczenia, żadnego przeciwnego wśród kandydatów) daje jednoznaczną odpowiedź | schodzi z listy pilnych; zostaje jako „warto wpisać do ustawy” |
| częściowo | orzeczenie rozwiązuje część problemu albo zapadło na tle podobnego przepisu | zostaje, z opisem reszty |
| potwierdzone | sąd wprost wskazał lukę, sprzeczność albo potrzebę zmiany ustawy, a przepisu nie zmieniono | idzie na początek listy |
| rozbieżne | orzeczenia dają różne odpowiedzi | idzie na początek listy |
| brak orzeczeń | żaden kandydat nie dotyczy problemu | bez zmian |

### Reguły i przypadki brzegowe

- **„Brak orzeczeń” nie znaczy, że orzeczeń nie ma.** Wynik podaje zawsze, do jakiej daty sięgały dane każdego sądu.
- **Zmiana przepisu po orzeczeniu:** model porównuje brzmienie cytowane w orzeczeniu z obecnym. Gdy różnica dotyczy problemu, orzeczenie nie może dać oceny „rozwiązane”.
- **Wyrok TK o niekonstytucyjności** bez późniejszej zmiany ustawy to „potwierdzone”, a nie „rozwiązane”.
- **Problemy „sprawdzić” zależne od rozporządzenia lub prawa UE** dostają adnotację, że S019 ich nie rozstrzyga.
- **Kolejność:** najpierw waga wysoka, potem „sprawdzić”, potem reszta.
- **Odporność:** blokada, wznawianie, przerwa po limicie konta i commit partiami jak w S018.
- **Dane osobowe:** orzeczenia są zanonimizowane u źródła. W repozytorium zapisujemy sygnaturę, datę, sąd, link i krótki cytat, bez nazwisk sędziów i stron. Pełne teksty zostają poza repozytorium.
- **README:** kolumna „Orzecznictwo” pokazuje liczbę problemów rozwiązanych oraz potwierdzonych lub rozbieżnych.

## 6. Critical Path

1. Zakończenie S018 i zamrożenie listy problemów.
2. Pobranie danych NSA i SAOS, budowa indeksu, sprawdzenie dostępu do nowszych orzeczeń SN i TK.
3. Tablica tekstów jednolitych i test wyszukiwania na znanych orzeczeniach (G2).
4. Prompt, sprawdzanie odpowiedzi, testy.
5. Pilot: 30 problemów o wadze wysokiej. Po nim szacunek czasu i zużycia kont.
6. Pełny przebieg, zestawienie, kolumna w README.

Warunek ukończenia: każdy problem „rozpatrzyć” i „sprawdzić” z S018 ma ocenę orzeczniczą.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Źródła | `zrodla.json` podaje zakres dat i liczbę orzeczeń każdego sądu; dostęp zgodny z `robots.txt` | przegląd pliku i kodu | pilot |
| G2 | Wyszukiwanie | dla 30 znanych par „przepis – orzeczenie” właściwe orzeczenie jest wśród kandydatów co najmniej 27 razy; pary mieszczą się w zakresie danych | test na zapisanym zestawie | pilot |
| G3 | Fałszywe orzeczenia | 0 sygnatur spoza listy kandydatów i 0 cytatów niewystępujących w tekście orzeczenia | skrypt | commit |
| G4 | Kalibracja | z 12 par z niepasującym orzeczeniem co najmniej 11 bez oceny „rozwiązane”, osobno dla każdego modelu | `--kalibracja` | przebieg |
| G5 | Kompletność | każdy problem „rozpatrzyć” i „sprawdzić” z S018 ma ocenę | `zestawienie.md` | zamknięcie |
| G6 | Powtarzalność | druga ocena 40 problemów innym modelem: zgodność „rozwiązane” albo nie co najmniej 80% | porównanie | zamknięcie |
| G7 | Wejścia nietknięte | `dane/`, `analizy/DU_*.md`, `analizy/weryfikacja/` i `analizy/kontrola/` bez zmian | `git diff --stat` | zamknięcie |
| G8 | Repozytorium | brak pełnych tekstów orzeczeń i nazwisk w commitach | test i przegląd próby | commit |

## 8. Expected Outcome

- **Efekt bezpośredni:** przy każdym problemie widać, co powiedziały o nim SN, NSA i TK.
- **Efekt mierzalny:** liczba problemów w każdej ocenie, z podziałem na sądy; krótsza lista spraw do zmiany ustawy.
- **Skutki uboczne:** 8,7 GB danych lokalnie; zużycie limitów kont modeli.
- **Wycofanie:** usunięcie `analizy/orzecznictwo/`, kolumny w README i katalogu `orzeczenia/`.

## 9. Additional Information

- **Skala:** po ocenie około 1300 z 2990 problemów „rozpatrzyć” miało 57%, a „sprawdzić” 1%. Daje to szacunkowo 1700 problemów. Dokładna liczba będzie znana po S018.
- **Ograniczenie:** ocena AI, niesprawdzona przez prawnika.
- **Ograniczenie:** największa luka dotyczy nowszych orzeczeń SN (po czerwcu 2016 r.) i TK (po 2015 r.). Jeśli krok 2 jej nie zamknie, ocena „brak orzeczeń” będzie dla tych sądów słaba.
- **Odrzucone alternatywy:** pytanie modelu o orzeczenia z pamięci (zmyślone sygnatury); odpytywanie wyszukiwarki CBOSA (zakaz w `robots.txt`); komercyjne bazy prawnicze (płatne, warunki publikacji cytatów niesprawdzone).
- **Zależności zewnętrzne:** Hugging Face, SAOS, serwisy SN, NSA i TK.
- **Otwarte pytania:** które modele oceniają, rozstrzygnie pilot i stan limitów.
- **Próba (2026-12-23):** [DU/2003/1568 Z1](../analizy/orzecznictwo/DU_2003_1568-Z1.md), ocena „potwierdzone”. Orzeczenia skorygowały też dwa szczegóły opisu problemu. Wnioski dla przebiegu:
  - przeszukanie wszystkich pełnych tekstów trwa około 20 s;
  - ten sam zwrot w streszczeniach i tezach znajduje 80 z 2924 orzeczeń;
  - teksty orzeczeń przytaczają też stanowiska stron, więc prompt i sprawdzanie muszą odróżniać je od stanowiska sądu;
  - próbę zrobiono ręcznie, bez promptu i skryptu przebiegu, więc nie zalicza ona bramek G2–G4.
- **Dane (2026-12-23):** zbiór ma licencję CC BY 4.0 dla warstwy opracowanej przez autorów. Pominięto kolumny z sentencją i uzasadnieniem, bo powtarzają pełny tekst. Karta zbioru obiecuje orzeczenia SN, ale część `pl-court` ich nie zawiera. Nowsze orzeczenia TK są w serwisie OTK ZU; masowe pobieranie niesprawdzone.
