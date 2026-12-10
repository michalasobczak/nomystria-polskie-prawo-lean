# S008 — przegląd 12 868 wątpliwych martwych odesłań na próbie

- **Status:** dostarczona
- **Data:** 2026-12-10
- **Powiązane:** S004 (lista martwych odesłań, sekcja „wątpliwe”), S006 (przegląd 585 pewnych), S007 (niezależna weryfikacja S006)

## 1. TL;DR

12 868 wątpliwych martwych odesłań z S004 oceniamy na próbie warstwowej 161 pozycji, rozstrzygniętej w tekstach z API ELI i ocenionej dwa razy, w tym raz na ślepo. **91,2% to fałszywe alarmy; trafnych martwych odesłań jest około 1 132 (680–1 841), z tego w przepisach merytorycznych około 145 (37–556).** Siedem reguł na polach, które `martwe-odeslania.json` już ma, obejmuje 6 752 pozycji; wszystkie 80 trafionych w próbie to fałszywe alarmy, ale reguły dobrano na tej samej próbie.

## 2. Abstract

S004 podzielił 13 453 kandydatów na 585 pewnych i 12 868 wątpliwych martwych odesłań. Pozycja jest wątpliwa, gdy nie spełnia co najmniej jednego kryterium pewności (`kryteria_pewne` w `martwe-odeslania.json`), np. ma w zdaniu kwalifikator innego aktu, jest wnętrzem zakresu albo ma wariant numeracji w tekście. S004 zapisał, że wątpliwe „nie są wynikiem, tylko materiałem do sprawdzenia”. S006 i S007 objęły tylko 585 pewnych.

Przegląd każdej z 12 868 pozycji metodą S006 obejmowałby 22 razy więcej pozycji niż S006. Ta zmiana odpowiada na dwa pytania taniej: ile wśród wątpliwych jest trafnych martwych odesłań (szacunek z próby z przedziałem) i które grupy fałszywych alarmów da się zdjąć automatycznie na polach, które lista już ma.

Każdą pozycję próby rozstrzygnięto w tekście z API ELI Sejmu: tekst ujednolicony (PDF U), a dla aktów bez niego tekst ogłoszony (PDF O) albo HTML. Pierwsza ocena zapisała dla każdej pozycji przyczynę i dowód (plik ELI, cytat, w 147 ze 161 pozycji także strona). Druga ocena powstała niezależnie, na ślepo, i została zapisana przed porównaniem z pierwszą. Rozbieżności sprawdzono ponownie w tekście, a pięć werdyktów pierwszej oceny poprawiono.

Obie oceny wykonał Claude Opus 5.5 w osobnych sesjach. To ta sama rodzina modeli, więc nie są to dwa niezależne potwierdzenia w sensie S005. Wyniki nie były sprawdzane przez prawnika.

## 3. Objective

- **Cele:**
  - Werdykt z przyczyną i dowodem w tekście ELI dla każdej z 161 pozycji próby.
  - Szacunek liczby trafnych martwych odesłań i fałszywych alarmów wśród 12 868 wątpliwych, z 95% przedziałem.
  - Reguły na istniejących polach `martwe-odeslania.json`, które zdejmują fałszywe alarmy bez czytania tekstu, z liczbą pozycji na regułę.
  - Wyniki w [`lean/wyniki/s008/`](../lean/wyniki/s008/), odtwarzalne skryptem bez sieci.
- **Poza zakresem:** ocena każdej z 12 868 pozycji; przeniesienie trafnych pozycji do „pewnych”; zmiana ekstraktora, korpusu i modułów Lean; ocena skutków praktycznych i potrzeby nowelizacji; ponowny przegląd 585 pewnych (S006, S007).
- **Kryteria sukcesu:** G1–G7 zaliczone.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `lean/wyniki/s008/rozstrzygniecia.json` | dane: 161 werdyktów z przyczyną, uzasadnieniem, dowodem, linkami ELI i wynikami obu ocen | utworzony |
| `lean/wyniki/s008/przeglad_watpliwych.py` | kod: odtworzenie próby, szacunki, reguły, pliki wynikowe; obok wyników, bo służy tylko tej próbie | utworzony |
| `lean/wyniki/s008/rozstrzygniecia.md` | dokument generowany: szacunki, zgodność ocen, warstwy, reguły, lista 161 | utworzony |
| `lean/wyniki/s008/podsumowanie.json` | dane generowane: wszystkie liczby tej specyfikacji | utworzony |
| `lean/wyniki/s008/reguly.csv` | dane generowane: 6 752 pozycji objętych regułami, z listą reguł na pozycję | utworzony |
| `lean/wyniki/s008/README.md` | dokument | utworzony |
| `README.md`, `CHANGELOG.md` | dokument | zmieniony: wiersz w tabeli specyfikacji, wpis |
| `lean/wyniki/martwe-odeslania.json`, `dane/`, moduły Lean | dane wejściowe | bez zmian |

## 5. Functional Domain Changes

### Próba

Warstwa to pole `powod` (9 warstw). Przydział proporcjonalny przy próbie bazowej 130, co najmniej 10 pozycji w warstwie, razem 161. Ziarno 20261210, `random.Random`, losowanie z listy warstwy posortowanej po `id`. Listę zapisano przed oceną pierwszej pozycji; `przeglad_watpliwych.py proba` odtwarza ją z ziarna.

### Werdykty

- **trafne_merytoryczne:** przepis merytoryczny odsyła do celu uchylonego albo nieistniejącego.
- **trafne_przejsciowe:** przepis przejściowy, końcowy albo o wejściu w życie odsyła do celu uchylonego później. To nie jest „trafne bez skutku” z S006: nie oceniano, czy przepis przejściowy jest wyczerpany.
- **falszywy_alarm** z przyczyną:
  - `konwersja`: błąd odczytu PDF w Markdown (spłaszczony indeks górny, przypis sklejony z numerem, nota z marginesu, obcy tekst ze strony skanu, utracony podział wiersza, przemieszane szpalty);
  - `inny_akt`: odesłanie do innego aktu (ustawy, kodeksu, rozporządzenia UE) przypisane do aktu źródłowego;
  - `brzmienie_lub_zmiana`: odesłanie do brzmienia historycznego, przepis zmieniający albo cel pominięty w tekście ujednoliconym jako przepis zmieniający;
  - `ekstraktor_lub_indeks`: ograniczenie ekstraktora (np. adres w elemencie wyliczenia dziedziczy adres z wprowadzenia) albo indeksu jednostek (jednostka jest w tekście, ale indeks jej nie wydzielił);
  - `wnetrze_zakresu`: cel jest uchylonym elementem wnętrza zakresu, który jako całość działa (przypadki brzegowe niżej);
  - `blad_tekstu_eli`: błąd w samym tekście ELI.

Przyczyny są drobniejsze niż w S006: `inny_akt` i `ekstraktor_lub_indeks` mieszczą się w `ekstrakcja` z S006, `brzmienie_lub_zmiana` odpowiada `wersje`, a noty z marginesu są w `konwersja`.

### Przypadki brzegowe

- Zakres z uchylonym elementem w środku („art. 74–95a”, art. 84 uchylony): fałszywy alarm z przyczyną `wnetrze_zakresu`, bo zakres jako całość działa. Kryterium pewności S004 wyłącza wnętrze zakresu z pewnych; tu przyjmujemy, że to fałszywy alarm. Wynik z odwrotną konwencją podajemy jako wariant.
- Przepis przejściowy odsyłający do przepisu uchylonego później: trafne_przejsciowe.
- Odesłanie wprost do dawnego brzmienia („w brzmieniu dotychczasowym”): fałszywy alarm, bo ustawodawca sam wskazał brzmienie historyczne.
- Cel będący przepisem zmieniającym, w tekście ujednoliconym „(pominięty)”: fałszywy alarm, bo przepis istnieje w akcie ogłoszonym.
- Kilka przyczyn naraz: zapisana jest ta, która sama wystarcza do fałszywego alarmu.

### Szacunek

Estymator warstwowy z wagami N_h/N. Przedział: Wilson na efektywnej liczebności próby n_eff = p(1−p)/Var(p), z wariancją warstwową i poprawką na skończoną populację, nie większej niż liczebność próby (161); przy zerowej wariancji n_eff = 161.

### Reguły

Reguła wchodzi do filtra tylko wtedy, gdy w próbie nie trafia żadnej trafnej pozycji. Wszystkie działają na polach `martwe-odeslania.json`:

1. kontrola tekstu surowego: cel „pominięty” (`kontrola_2.tekst_surowy.wynik`),
2. flaga „wariant numeracji w tekście”,
3. flaga „nota redakcyjna wymieszana z tekstem”,
4. flaga „numer artykułu większy niż ostatni artykuł ustawy”,
5. flaga „adres na początku elementu wyliczenia”,
6. flaga „przepis zmieniający (polecenie zmiany w zdaniu)”,
7. flaga „element wnętrza zakresu” przy statusie „uchylona”.

Flagi to wpisy w `przyczyny_watpliwosci`.

### Wpływ na dane

Pliki wejściowe, korpus i moduły Lean się nie zmieniają. Lista wątpliwych zostaje w S004 bez zmian; reguły dają osobną listę `reguly.csv`.

## 6. Critical Path

1. Losowanie próby i zapis listy przed oceną.
2. Pierwsza ocena: werdykt, przyczyna i dowód w tekście ELI dla 161 pozycji.
3. Druga ocena na ślepo, zapisana przed obejrzeniem pierwszej.
4. Porównanie, ponowne sprawdzenie każdej rozbieżności w tekście, poprawa werdyktów.
5. Reguły na pełnym zbiorze i ich trafność w próbie.
6. `przeglad_watpliwych.py proba` i `zestaw`; README i CHANGELOG.

Warunek ukończenia: G1–G7 zaliczone.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Próba przed oceną | lista 161 `id` wynika z ziarna i została zapisana przed oceną | `przeglad_watpliwych.py proba` | publikację |
| G2 | Kompletność | 161 werdyktów z dozwolonej listy; każdy fałszywy alarm ma przyczynę; każda pozycja ma dowód z linkiem do pliku ELI | `zestaw` kończy się bez błędu | publikację |
| G3 | Druga ocena | zgodność i kappa podane; każda rozbieżność rozstrzygnięta ponownie w tekście ELI | porównanie ocen w `rozstrzygniecia.json` | publikację |
| G4 | Arytmetyka | szacunki i liczby reguł odtwarzane z `rozstrzygniecia.json` i `martwe-odeslania.json`; warstwy sumują się do 12 868 | `zestaw` | publikację |
| G5 | Reguły nie zdejmują trafnych | żadna reguła filtra nie trafia trafnej pozycji próby; ograniczenie doboru na tej samej próbie opisane z górną granicą | `podsumowanie.json`, sekcja 9 | publikację |
| G6 | Uczciwy opis | wynik opisany jako ocena AI bez prawnika, z tą samą rodziną modeli w obu ocenach i wariantem konwencji zakresu | lektura | publikację |
| G7 | Brak ingerencji w wejście | `martwe-odeslania.json`, `dane/` i moduły Lean niezmienione | `git diff --stat` | commit |

## 8. Expected Outcome

- Szacunek trafnych martwych odesłań wśród wątpliwych zamiast etykiety „do sprawdzenia”.
- Lista 6 752 pozycji, które po potwierdzeniu na świeżej próbie można zdjąć z listy wątpliwych bez czytania; po filtrze zostaje 6 116.
- Rozkład przyczyn fałszywych alarmów: wejście do poprawy konwersji, ekstraktora i indeksu jednostek (bez `wnetrze_zakresu`, które jest konwencją, a nie wadą).
- Wycofanie: usunięcie `lean/wyniki/s008/` i wpisów w README i CHANGELOG; lista S004 bez zmian.

## 9. Additional Information

- Wyniki (2026-12-10), szczegóły w [rozstrzygniecia.md](../lean/wyniki/s008/rozstrzygniecia.md) i [podsumowanie.json](../lean/wyniki/s008/podsumowanie.json):
  - Próba 161: 13 trafnych (2 merytoryczne, 11 przejściowe lub o wejściu w życie), 148 fałszywych alarmów.
  - Szacunek dla 12 868: trafne **1 132 (680–1 841)**, z tego merytoryczne **145 (37–556)** i przejściowe 987 (570–1 667); fałszywe alarmy **11 736 (11 027–12 188), 91,2% (85,7–94,7%)**. Przyczyny: inny akt 4 522, ograniczenie ekstraktora lub indeksu 2 822, konwersja 1 939, brzmienie historyczne lub przepis zmieniający 1 846, wnętrze zakresu 601, błąd tekstu ELI 6.
  - Wariant z uchylonym elementem wnętrza zakresu liczonym jako trafny (6 pozycji próby): trafne 1 733 (1 163–2 523), fałszywe alarmy 11 135 (10 345–11 705).
  - Warstwy: najwięcej trafnych w liczbach bezwzględnych daje „artykuł nie istnieje” (4 z 59, ok. 399), największy udział mają „jednostka uchylona” (5 z 14) i „jednostka nadrzędna uchylona” (3 z 10). W warstwach „jednostka nie istnieje” oraz „brak poziomu” pkt, §, lit. i tiret próba nie ma żadnej trafnej pozycji.
  - G1: próba odtworzona z ziarna, 161 z 161 `id` zgodnych.
  - G2: 161 werdyktów, każdy z dowodem i linkiem do pliku z API ELI.
  - G3: zgodność trafne / fałszywy alarm **151 z 161, kappa Cohena 0,70**; przyczyna zgodna w 116 ze 137 pozycji uznanych w obu ocenach za fałszywe. Z 10 rozbieżności sześć to wnętrze zakresu (druga ocena liczyła dosłownie), a w czterech rację miała druga ocena. Piąty błąd pierwszej oceny przeoczyły obie oceny; wyszedł przy kontroli reguł. Wszystkie pięć to cytat ucięty przed kwalifikatorem („rozporządzenia 2017/1129”, „w brzmieniu dotychczasowym”); poprawione pozycje mają w pliku `korekta`. Bez poprawki szacunek trafnych wynosił 1 414 (905–2 156), w tym 236 merytorycznych.
  - G4: liczby odtwarza `zestaw`; warstwy sumują się do 12 868.
  - G5: siedem reguł obejmuje **6 752 pozycji**, w próbie 80 trafionych, wszystkie fałszywe alarmy. Reguły dobrano na tej samej próbie, więc 80 z 80 nie jest niezależnym potwierdzeniem. Górna granica Wilsona dla 0 trafnych z 80 to 4,6%, czyli do 309 trafnych w pozycjach objętych regułami (bez wag warstw). W wariancie dosłownym reguła 7 trafia 6 trafnych i suma daje 74 z 80.
  - G7: zmienione tylko `specs/S008-…`, `lean/wyniki/s008/`, `README.md`, `CHANGELOG.md`.
- Flaga „odesłanie do brzmienia historycznego” (1 151 pozycji) po poprawie werdyktów też nie trafia w próbie żadnej trafnej pozycji (17 z 17 fałszywych). Nie weszła do filtra, bo przed poprawą trafiała trzy pozycje uznane za trafne; z nią filtr obejmowałby 7 419 pozycji.
- Odtworzenie: `python3 lean/wyniki/s008/przeglad_watpliwych.py proba` i `zestaw` (biblioteka standardowa, bez sieci).
- Odrzucone alternatywy: pełny przegląd 12 868 pozycji metodą S006 (koszt przy oczekiwanych ok. 90% fałszywych alarmów); jedna ocena bez drugiej (pięć z 18 pozycji uznanych pierwotnie za trafne okazało się fałszywymi alarmami); reguły bez próby (nie wiadomo, czy zdejmują trafne pozycje).
- Ograniczenia:
  - Korpus pochodzi z 2026-11-05, teksty ELI pobrano 2026-12-10; zmian z tego okresu nie sprawdzano systematycznie.
  - Kontekst źródła czytano zwykle w oknie kilkuset znaków wokół cytatu; stąd błędy uciętego cytatu. Pozycji zgodnie ocenionych jako fałszywe nie czytano drugi raz w całości.
  - Przy 10 pozycjach w warstwie górna granica dla „0 trafnych” to 28% warstwy.
  - Oceniano tylko, czy cel jest uchylony albo nie istnieje i czy tekst go wskazuje; nie oceniano, czy przepis da się stosować przez wykładnię.
- Otwarte:
  - Świeża próba spoza tych 161 pozycji, zanim reguły posłużą do zdejmowania pozycji z listy.
  - 13 trafnych pozycji z próby jako kandydaci do sekcji „pewne”.
  - Fałszywe alarmy z konwersji (ok. 1 939) jako materiał do poprawy konwersji PDF; noty z marginesu mają w PDF stały wzór („Nowe brzmienie … wejdzie w życie …”).
