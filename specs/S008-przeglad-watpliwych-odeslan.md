# S008 — przegląd 12 868 wątpliwych martwych odesłań: próba i pełny przegląd pozycji poza filtrem

- **Status:** dostarczona
- **Data:** 2026-12-10
- **Powiązane:** S004 (lista martwych odesłań, sekcja „wątpliwe”), S006 (przegląd 585 pewnych), S007 (niezależna weryfikacja S006)

## 1. TL;DR

12 868 wątpliwych martwych odesłań z S004 rozstrzygamy w tekstach z API ELI. **Wszystkie 6 186 pozycji poza filtrem przejrzano: 1 017 to trafne martwe odesłania, w tym 187 w przepisach merytorycznych w 94 ustawach; pozostałe to fałszywe alarmy.** Resztę, 6 682 pozycji, obejmuje filtr siedmiu reguł na polach, które `martwe-odeslania.json` już ma. W świeżej próbie 104 z tych pozycji nie ma żadnej trafnej, a górna granica wynosi 5,6%, czyli do 369 pozycji. Razem trafnych jest 1 017–1 386, a fałszywe alarmy to 89,2–92,1% wątpliwych.

Pierwszym krokiem była próba warstwowa 161 pozycji. Dała szacunek 1 132 trafnych (680–1 841) i 91,2% fałszywych alarmów, a wynik pełnego przeglądu mieści się w jej przedziałach. Druga, ślepa ocena zgadza się z pierwszą w 151 ze 161 pozycji próby (kappa 0,70) i w 306 z 309 pozycji pełnego przeglądu (kappa 0,97). Świeża próba reguł pokazała, że reguła 7 trafiała prawdziwe odesłania, więc ją zawężono.

## 2. Abstract

S004 podzielił 13 453 kandydatów na 585 pewnych i 12 868 wątpliwych martwych odesłań. Pozycja jest wątpliwa, gdy nie spełnia co najmniej jednego kryterium pewności (`kryteria_pewne` w `martwe-odeslania.json`), np. ma w zdaniu kwalifikator innego aktu, jest wnętrzem zakresu albo ma wariant numeracji w tekście. S004 zapisał, że wątpliwe „nie są wynikiem, tylko materiałem do sprawdzenia”. S006 i S007 objęły tylko 585 pewnych.

Przegląd każdej z 12 868 pozycji metodą S006 obejmowałby 22 razy więcej pozycji niż S006. Ta zmiana odpowiada na dwa pytania taniej: ile wśród wątpliwych jest trafnych martwych odesłań (szacunek z próby z przedziałem) i które grupy fałszywych alarmów da się zdjąć automatycznie na polach, które lista już ma. Etapy 1 i 2 (sekcja 9) sprawdzają te reguły na świeżej próbie i przeglądają w całości pozycje, których reguły nie obejmują.

Każdą pozycję próby rozstrzygnięto w tekście z API ELI Sejmu: tekst ujednolicony (PDF U), a dla aktów bez niego tekst ogłoszony (PDF O) albo HTML. Pierwsza ocena zapisała dla każdej pozycji przyczynę i dowód (plik ELI, cytat, w 147 ze 161 pozycji także strona). Druga ocena powstała niezależnie, na ślepo, i została zapisana przed porównaniem z pierwszą. Rozbieżności sprawdzono ponownie w tekście, a pięć werdyktów pierwszej oceny poprawiono.

Wszystkie oceny wykonał Claude Opus 5.5 w osobnych sesjach. To ta sama rodzina modeli, więc nie są to dwa niezależne potwierdzenia w sensie S005. Wyniki nie były sprawdzane przez prawnika.

## 3. Objective

- **Cele:**
  - Werdykt z przyczyną i dowodem w tekście ELI dla każdej z 161 pozycji próby.
  - Szacunek liczby trafnych martwych odesłań i fałszywych alarmów wśród 12 868 wątpliwych, z 95% przedziałem.
  - Reguły na istniejących polach `martwe-odeslania.json`, które zdejmują fałszywe alarmy bez czytania tekstu, z liczbą pozycji na regułę.
  - Etap 1: świeża próba reguł spoza próby 161, z wynikiem dla każdej reguły.
  - Etap 2: werdykt z przyczyną i dowodem dla każdej pozycji poza filtrem, z drugą, ślepą oceną ok. 5% każdej partii.
  - Wyniki w [`lean/wyniki/s008/`](../lean/wyniki/s008/), odtwarzalne skryptem bez sieci.
- **Poza zakresem:** ocena każdej z 6 682 pozycji objętych filtrem (etap 1 sprawdza je na próbie); przeniesienie trafnych pozycji do „pewnych”; zmiana ekstraktora, korpusu i modułów Lean; ocena skutków praktycznych i potrzeby nowelizacji; ponowny przegląd 585 pewnych (S006, S007).
- **Kryteria sukcesu:** G1–G10 zaliczone.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `lean/wyniki/s008/rozstrzygniecia.json` | dane: 161 werdyktów z przyczyną, uzasadnieniem, dowodem, linkami ELI i wynikami obu ocen | utworzony |
| `lean/wyniki/s008/przeglad_watpliwych.py` | kod: odtworzenie próby, szacunki, reguły, pliki wynikowe; obok wyników, bo służy tylko tej próbie | utworzony |
| `lean/wyniki/s008/rozstrzygniecia.md` | dokument generowany: szacunki, zgodność ocen, warstwy, reguły, lista 161 | utworzony |
| `lean/wyniki/s008/podsumowanie.json` | dane generowane: wszystkie liczby tej specyfikacji | utworzony |
| `lean/wyniki/s008/reguly.csv` | dane generowane: 6 752 pozycji objętych regułami, z listą reguł na pozycję | utworzony |
| `lean/wyniki/s008/README.md` | dokument | utworzony; uzupełniony o pliki etapów 1 i 2 |
| `lean/wyniki/s008/proba_regul.json` | dane: etap 1, 105 werdyktów świeżej próby reguł | utworzony |
| `lean/wyniki/s008/pelny_przeglad.json` | dane: etap 2, 6 186 werdyktów z przyczyną, uzasadnieniem, dowodem, linkami ELI i wynikiem kontroli ślepej | utworzony |
| `lean/wyniki/s008/pelny_przeglad.py` | kod: losowanie prób etapów 1 i 2 z ziaren, kontrola SHA-256 wejścia, liczby, pliki wynikowe | utworzony |
| `lean/wyniki/s008/test_s008.py` | kod: testy regresji kodu i bramek specyfikacji S008 (pozytywne i negatywne, `unittest`, bez sieci) | utworzony |
| `lean/wyniki/s008/pelny_przeglad.md`, `trafne_merytoryczne.md` | dokumenty generowane: wyniki etapów 1 i 2; lista 187 trafnych merytorycznych z dowodami | utworzone |
| `lean/wyniki/s008/podsumowanie_pelne.json`, `reguly_po_probie.csv` | dane generowane: liczby etapów 1 i 2; 6 682 pozycji filtra po poprawce reguły 7 | utworzone |
| `README.md`, `README.en.md`, `CHANGELOG.md` | dokument | zmieniony: wiersze w tabelach wyników i specyfikacji, akapit w wersji angielskiej, wpis |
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
7. flaga „element wnętrza zakresu” przy statusie „uchylona” (po etapie 1 tylko w warstwie „jednostka uchylona”, sekcja 9).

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
7. Etap 1: ziarno świeżej próby w commicie przed losowaniem, 15 pozycji na regułę, ocena, poprawka reguły, która trafia trafne pozycje.
8. Etap 2: ziarno próby kontrolnej w commicie przed oceną, podział pozycji poza filtrem na partie według ustaw, ocena każdej partii.
9. Druga ocena na ślepo ok. 5% każdej partii, ponowne sprawdzenie każdej rozbieżności w tekście.
10. `pelny_przeglad.py proba-regul` i `zestaw`; specyfikacja, README i CHANGELOG.

Warunek ukończenia: G1–G10 zaliczone.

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
| G8 | Świeża próba reguł | lista z ziarna zapisanego przed losowaniem; żadna reguła filtra nie trafia trafnej pozycji świeżej próby, a reguła, która trafia, zostaje poprawiona; górna granica dla filtra z wagami warstw | `pelny_przeglad.py proba-regul`, `podsumowanie_pelne.json` | publikację |
| G9 | Pełny przegląd kompletny | każda pozycja poza filtrem ma werdykt, przyczynę (fałszywy alarm), uzasadnienie i dowód z linkiem do tekstu z API ELI | `pelny_przeglad.py zestaw` kończy się bez błędu | publikację |
| G10 | Kontrola ślepa | ok. 5% każdej partii z ziarna zapisanego przed oceną; zgodność i kappa podane; każda rozbieżność rozstrzygnięta w tekście ELI | `podsumowanie_pelne.json` | publikację |

## 8. Expected Outcome

- Szacunek trafnych martwych odesłań wśród wątpliwych zamiast etykiety „do sprawdzenia”.
- Lista 6 752 pozycji, które po potwierdzeniu na świeżej próbie można zdjąć z listy wątpliwych bez czytania; po filtrze zostaje 6 116. Po etapie 1: 6 682 i 6 186.
- Po etapie 2: lista 1 017 trafnych martwych odesłań (187 merytorycznych) zamiast szacunku.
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
  - G7: zmienione tylko `specs/S008-…`, `lean/wyniki/s008/`, `README.md`, `CHANGELOG.md` (w etapach 1 i 2 także `README.en.md`).
- Flaga „odesłanie do brzmienia historycznego” (1 151 pozycji) po poprawie werdyktów też nie trafia w próbie żadnej trafnej pozycji (17 z 17 fałszywych). Nie weszła do filtra, bo przed poprawą trafiała trzy pozycje uznane za trafne; z nią filtr obejmowałby 7 419 pozycji.
- Odtworzenie: `python3 lean/wyniki/s008/przeglad_watpliwych.py proba` i `zestaw` (biblioteka standardowa, bez sieci).
- Odrzucone alternatywy: pełny przegląd wszystkich 12 868 pozycji metodą S006, zastąpiony przeglądem 6 186 pozycji poza filtrem i próbą filtra (etapy 1 i 2), bo w 182 ocenionych pozycjach filtra nie ma trafnej; jedna ocena bez drugiej (pięć z 18 pozycji uznanych pierwotnie za trafne okazało się fałszywymi alarmami); reguły bez próby (nie wiadomo, czy zdejmują trafne pozycje).
- Ograniczenia:
  - Korpus pochodzi z 2026-11-05, teksty ELI pobrano 2026-12-10; zmian z tego okresu nie sprawdzano systematycznie.
  - Kontekst źródła czytano zwykle w oknie kilkuset znaków wokół cytatu; stąd błędy uciętego cytatu. Pozycji zgodnie ocenionych jako fałszywe nie czytano drugi raz w całości.
  - Przy 10 pozycjach w warstwie górna granica dla „0 trafnych” to 28% warstwy.
  - Oceniano tylko, czy cel jest uchylony albo nie istnieje i czy tekst go wskazuje; nie oceniano, czy przepis da się stosować przez wykładnię.
- Otwarte:
  - Świeża próba spoza tych 161 pozycji, zanim reguły posłużą do zdejmowania pozycji z listy: wykonana, etap 1 niżej.
  - 1 017 trafnych pozycji z etapu 2 (wśród nich 13 trafnych z próby) jako kandydaci do sekcji „pewne”.
  - Fałszywe alarmy z konwersji (ok. 1 939) jako materiał do poprawy konwersji PDF; noty z marginesu mają w PDF stały wzór („Nowe brzmienie … wejdzie w życie …”).

### Etap 1: świeża próba reguł

- **Próba:** 15 pozycji na regułę z 6 672 pozycji objętych regułami, bez 80 pozycji próby 161. Warstwą jest pierwsza reguła z listy w sekcji 5, która obejmuje pozycję. Ziarno 202612101800 zapisano w commicie przed losowaniem. Próba liczy 105 pozycji, ocenionych metodą sekcji 5 w osobnej sesji, bez wglądu w próbę 161. Wynik: [proba_regul.json](../lean/wyniki/s008/proba_regul.json).
- **Wynik:** trafna jest **1 ze 105** pozycji (1,0%, przedział Wilsona 0,2–5,2%).

| Reguła | Pozycji objętych | Trafionych w próbie | Trafne |
| --- | ---: | ---: | ---: |
| 1. cel „pominięty” | 1 619 | 15 | 0 |
| 2. wariant numeracji | 400 | 15 | 0 |
| 3. nota redakcyjna | 403 | 15 | 0 |
| 4. numer artykułu większy niż ostatni | 2 820 | 28 | 0 |
| 5. adres na początku elementu wyliczenia | 573 | 15 | 0 |
| 6. przepis zmieniający | 399 | 15 | 0 |
| 7. wnętrze zakresu, status „uchylona” | 985 | 17 | 1 |
| 7 po poprawce: tylko warstwa „jednostka uchylona” | 915 | 16 | 0 |

  Pozycja objęta kilkoma regułami liczy się w każdej z nich, stąd 28 przy regule 4.
- **Reguła 7 trafiała prawdziwe odesłania.** Jedyna trafna pozycja to e0154889 w przepisie przejściowym. Art. 176 pkt 3 ustawy o podatku od towarów i usług wymienia „art. 23 ust. 1–4”, a cały art. 23 jest uchylony, więc zakres nie ma żywego elementu. Gdy uchylona jest jednostka nadrzędna, cel jest wnętrzem zakresu tylko z nazwy. Dlatego reguła 7 obejmuje teraz tylko warstwę „jednostka uchylona”.
  - 70 pozycji z warstwy „jednostka nadrzędna uchylona” wróciło do przeglądu. W etapie 2 trafnych było 32 z nich: 28 przejściowych i 4 merytoryczne.
  - W próbie 161 reguła 7 objęła z tej warstwy tylko 2 pozycje i obie były fałszywymi alarmami.
- **Filtr po poprawce:** 6 682 pozycji (było 6 752), a poza filtrem zostaje 6 186 (było 6 116). Lista: [reguly_po_probie.csv](../lean/wyniki/s008/reguly_po_probie.csv).
  - Filtr obejmuje 104 pozycje świeżej próby i żadna z nich nie jest trafna.
  - Górna granica dla 6 604 pozycji filtra spoza próby 161 wynosi **5,6%, czyli do 369 pozycji**. Przy zerze trafnych wariancja warstwowa jest zerowa, a warstwy mają nierówne wagi (po 14–15 pozycji na warstwę liczącą od 333 do 2 429 pozycji). Dlatego efektywną liczebność próby liczymy z efektu schematu Kisha (ok. 65 zamiast 104).
  - Dla pojedynczej reguły przy 15 pozycjach granica wynosi ok. 20%.

### Etap 2: pełny przegląd pozycji poza filtrem

- **Zakres:** wszystkie 6 186 pozycji poza poprawionym filtrem. Każdą pozycję rozstrzygnięto metodą sekcji 5: werdykt, przyczyna, uzasadnienie, dowód (cytat z tekstu z API ELI, zwykle ze stroną) i linki. Wynik: [pelny_przeglad.json](../lean/wyniki/s008/pelny_przeglad.json), [pelny_przeglad.md](../lean/wyniki/s008/pelny_przeglad.md).
- **Partie** (pole `partia`):
  - Pozycje podzielono heurystyką na dwie grupy. Pierwsza to przepisy zapewne merytoryczne (partie 1–10), druga to przepisy zapewne przejściowe (partie 11–13). O przydziale decyduje nagłówek rozdziału, w którym stoi przepis źródłowy („przejściowe”, „końcowe”, „dostosowujące”, „zmiany w przepisach”, „epizodyczne”), albo przepis o wejściu w życie.
  - W każdej grupie ustawy idą w kolejności adresu Dziennika Ustaw, a partie liczą od 205 do 670 pozycji. W obrębie grupy ustawy nie dzielono między partie; ustawa z przepisami obu rodzajów trafiła do obu grup (137 ustaw).
  - Partia 14 to 70 pozycji przywróconych z reguły 7. Powstała po etapie 1, czyli po zapisaniu ziarna kontroli.
  - Każdą partię oceniała osobna sesja, bez wglądu w próbę 161 i w inne partie.
- **Przypadki brzegowe:** obowiązują te z sekcji 5. Przed oceną doprecyzowano trzy:
  - wadliwy adres w tekście ustawy, np. „ust. 3” w artykule z paragrafami, jest trafny, także gdy cel da się odgadnąć;
  - ustęp wskazany w artykule z akapitami nienumerowanymi istnieje, więc to fałszywy alarm `ekstraktor_lub_indeks`;
  - zakres bez żadnego żywego elementu jest trafny.

  Po ocenie ujednolicono odesłanie „w brzmieniu nadanym niniejszą ustawą” w przepisie przejściowym. Wskazuje ono brzmienie obowiązujące po zmianie, a nie dawne, więc przy celu uchylonym później jest trafne przejściowe. Pięć pozycji ocenionych jako brzmienie historyczne poprawiono: e0214667, e0316449, e0316473, e0319135, e0319137.

| Wynik | Pozycji | Udział |
| --- | ---: | ---: |
| trafne, przepis merytoryczny | **187** | 3,0% |
| trafne, przepis przejściowy, końcowy lub o wejściu w życie | **830** | 13,4% |
| fałszywy alarm: odesłanie do innego aktu | 2 134 | 34,5% |
| fałszywy alarm: ograniczenie ekstraktora lub indeksu | 1 965 | 31,8% |
| fałszywy alarm: konwersja | 577 | 9,3% |
| fałszywy alarm: brzmienie historyczne lub przepis zmieniający | 437 | 7,1% |
| fałszywy alarm: wnętrze zakresu | 49 | 0,8% |
| fałszywy alarm: błąd tekstu ELI | 7 | 0,1% |
| **razem** | **6 186** | |

- **Trafne merytoryczne:** 187 pozycji w 94 ustawach, każda z cytatem i linkiem do tekstu ELI: [trafne_merytoryczne.md](../lean/wyniki/s008/trafne_merytoryczne.md).
- **Warstwy:**
  - najwięcej trafnych mają „artykuł nie istnieje” (356 z 1 398), „jednostka uchylona” (285 z 470) i „jednostka nadrzędna uchylona” (249 z 445);
  - w warstwach „jednostka nie istnieje” i „brak poziomu…” trafnych jest 127 z 3 873, bo przeważają tam błędy ekstraktora i konwersji.
- **G10, kontrola ślepa:** ok. 5% każdej partii, co najmniej jedna pozycja, razem 309 pozycji z 14 partii. Ziarno 202612101830 zapisano w commicie przed oceną. Drugą ocenę wykonała osobna sesja, bez wglądu w pierwszą.
  - Zgodność trafne / fałszywy alarm: **306 z 309, kappa Cohena 0,97**. W podziale na trzy klasy (merytoryczne, przejściowe, fałszywy alarm) zgodność też wynosi 306, kappa 0,97.
  - Przyczyna zgadza się w 222 z 252 pozycji uznanych w obu ocenach za fałszywe, więc przyczyna jest mniej pewna niż werdykt.
  - Rozbieżności sprawdzono ponownie w tekście:
    - e0204497: wyliczenie „ust. 1, 2 i 4–7” obejmuje uchylony ust. 2, więc trafne; rację miała kontrola;
    - e0457272: art. 14 jest wskazany „w brzmieniu dotychczasowym”, więc fałszywy alarm; rację miała kontrola;
    - e0283518: „art. 122f ust. 3” Kodeksu postępowania administracyjnego, a art. 122f dzieli się na paragrafy. To wadliwy adres, więc zostaje ocena pierwsza: trafne.
  - Kappę liczono na pierwszej ocenie sprzed poprawek. Poprawione pozycje mają w pliku pola `korekta` i `ocena_glowna`.
- **Wyrywkowe sprawdzenie poza kontrolą ślepą:** 25 werdyktów w tekście ELI, wszystkie zgodne:
  - przy ocenie trafne e0002307, e0003247, e0004677, e0006157, e0006533, e0072995, e0087396, e0106311, e0122659;
  - przy przeglądzie tej specyfikacji trafne e0008684, e0020077, e0022087, e0122330, e0222786, e0305581, e0409119, e0416351;
  - przy przeglądzie tej specyfikacji fałszywe alarmy e0013390, e0022233, e0230787, e0297033, e0301255, e0327103, e0327459, e0328057.
- **Ponowna ocena próby 161:** 83 pozycje próby 161 leżą poza filtrem. Przegląd ocenił je drugi raz, bez wglądu w werdykty z próby: 83 z 83 zgodnych.
- **Porównanie z szacunkiem z próby 161.** Szacunek warstwowy z 83 pozycji próby leżących poza filtrem przeniesiono na te same 6 186 pozycji:

| Wynik | Szacunek z próby 161 (przedział) | Pełny przegląd | W przedziale |
| --- | ---: | ---: | --- |
| trafne | 984 (592–1 562) | 1 017 | tak |
| trafne merytoryczne | 161 (39–619) | 187 | tak |
| trafne przejściowe | 823 (470–1 376) | 830 | tak |

- **Wszystkie 12 868 wątpliwych:**
  - 1 017 trafnych potwierdzono w przeglądzie;
  - w 182 ocenionych pozycjach filtra (78 z próby 161 i 104 ze świeżej próby) nie ma trafnej, a dla 6 604 pozycji filtra spoza próby 161 górna granica to 369;
  - razem trafnych jest więc **1 017–1 386** wobec szacunku 1 132 (680–1 841) z próby 161;
  - merytorycznych jest co najmniej 187 wobec szacunku 145 (37–556);
  - fałszywe alarmy stanowią 89,2–92,1% wobec szacunku 91,2% (85,7–94,7%).
- **G8:** listę świeżej próby odtwarza z ziarna polecenie `pelny_przeglad.py proba-regul`. Po poprawce reguły 7 filtr nie obejmuje żadnej trafnej pozycji świeżej próby.
- **G9:** 105 ze 105 i 6 186 z 6 186 werdyktów ma dowód i link do tekstu z API ELI. Przy braku `zestaw` kończy się błędem.
- **G7:** pliki `martwe-odeslania.json`, `dane/`, moduły Lean i pliki próby 161 są bez zmian.
- **Ograniczenia etapów 1 i 2:**
  - Pierwszą ocenę i kontrolę wykonał ten sam model (Claude Opus 5.5) w osobnych sesjach. Wyników nie sprawdzał prawnik.
  - 41 ze 187 trafnych merytorycznych pochodzi z warstw „brak poziomu…”. W większości to wadliwe adresy przy oczywistym celu, np. „ust.” zamiast „§”. Kto liczy omyłkę redakcyjną osobno, odejmie je od 187.
  - Przepisy ustaw epizodycznych (np. COVID-19, dodatki węglowy i elektryczny z 2022 r.) liczono jako merytoryczne. Przy trafnych przejściowych nie oceniano, czy przepis jest wyczerpany.
  - Gdy indeks przypisał odesłanie do złego aktu, pozycja jest fałszywym alarmem `inny_akt`, nawet jeśli właściwy cel też jest uchylony. Oceniający zgłosili takie przypadki, np. art. 363 przepisów wprowadzających Prawo oświatowe i art. 83 ust. 5 Prawa farmaceutycznego. Nie liczono ich jako trafnych.
  - Cel istniejący tylko w brzmieniu przyszłym (w nawiasach „< >”) liczono jako istniejący.
  - Cytaty w polu `dowod` pochodzą z tekstu wyodrębnionego z PDF. Mogą mieć przestawiony szyk albo wtrącenia z marginesu, co nie zmienia werdyktu.
  - Próba kontrolna zależy od podziału na partie, a ten nie był zapisany razem z ziarnem. Partia 14 powstała później. Odtworzenie korzysta z pola `partia` w pliku wyników.
  - Korpus pochodzi z 2026-11-05, a teksty ELI pobrano 2026-12-10. Dla sześciu aktów z pustym HTML w ELI dowód wskazuje tekst ogłoszony (PDF).
- **Odtworzenie i testy regresji:** `python3 lean/wyniki/s008/pelny_przeglad.py proba-regul`, `zestaw` oraz `python3 -m unittest lean/wyniki/s008/test_s008.py` (biblioteka standardowa, bez sieci; sprawdza `SHA-256` pliku `lean/wyniki/martwe-odeslania.json`, bramki pozytywne i negatywne oraz strukturę specyfikacji).
