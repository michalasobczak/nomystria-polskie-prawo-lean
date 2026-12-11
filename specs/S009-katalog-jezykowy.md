# S009 — katalog pojęć: pełny katalog językowy ustaw (zwroty i konstrukcje sygnalizujące rodzaj przepisu)

- **Status:** dostarczona
- **Data:** 2026-12-11
- **Powiązane:** S001 (dane), S002 (kategorie wad), S004 (parser i drzewo jednostek), S010 (klasyfikacja leksykalna, korzysta z katalogu)

## 1. TL;DR

Budujemy z korpusu katalog wszystkich zwrotów i konstrukcji językowych, które sygnalizują, czym jest przepis (definicja, obowiązek, skutek, odesłanie…) i z czego się składa (warunek, termin, wyjątek…). Każdy wpis ma częstość, liczbę ustaw, dosłowny przykład z adresem jednostki, status przeglądu i przypisaną rolę. Katalog jest pełny, gdy w losowej próbie jednostek, w których nie ma żadnego przyjętego wpisu, nie pojawia się już powtarzalna konstrukcja, której katalog nie zna.

## 2. Abstract

S010 ma klasyfikować jednostki redakcyjne regułami leksykalnymi. Prototyp z 2026-12-11 pokazał, że reguły pisane z pamięci gubią połowę ustępów i artykułów. Większość braków to normy w trybie oznajmującym („Rada Ministrów przedstawia Sejmowi informację…”, „Rejestr jest prowadzony…”), reguły wartości („Emerytura… wynosi 40%”), formy, których nikt nie przewidział („można”, „są uprawnieni”), i przepisy urwane na końcu wiersza.

Wniosek: sygnały trzeba wyprowadzić z korpusu, a nie wymyślać. Katalog językowy to inwentarz środków, którymi polski ustawodawca wyraża normy, z dowodem, że każdy z nich naprawdę występuje i w ilu miejscach. Dopiero na nim S010 buduje reguły.

Katalog jest też wartością samodzielną. Pokazuje, jak mówią polskie ustawy, które formuły techniki prawodawczej są stosowane, a które nie, i gdzie te same treści wyrażane są różnie.

Historia decyzji: 2026-12-11 klasyfikacja leksykalna przeszła do S010, a S009 objął katalog, bo klasyfikacja bez pełnego katalogu nie osiągnie przewidywalnego pokrycia.

## 3. Objective

- **Cele:**
  - Drzewo każdego aktu z parsera S004 z pełnym tekstem jednostek, wprowadzeniami do wyliczeń i częściami wspólnymi (`katalog-pojec/drzewo.py`, używany potem przez S010).
  - Normalizacja tekstu na potrzeby katalogu: przypisy, wyróżnienia, połamane wiersze, przeniesienia wyrazów z PDF.
  - Kandydaci do katalogu wydobyci automatycznie w dwunastu warstwach (sekcja 5), z częstością, liczbą ustaw i przykładem.
  - Katalog przyjętych wpisów (`katalog-pojec/katalog.csv`), każdy z warstwą, rolą (typ albo składnik), statusem i przykładem.
  - Miara pokrycia: odsetek jednostek z co najmniej jednym przyjętym wpisem, dla każdego poziomu jednostek.
  - Kryterium nasycenia spełnione i opisane w sekcji 9.
- **Poza zakresem:**
  - przypisanie typu konkretnym jednostkom (S010);
  - analiza morfologiczna zewnętrznym narzędziem (np. Morfeusz); katalog zbiera formy wyrazów tak, jak występują w tekście;
  - rozwiązywanie odesłań i znaczenia zwrotów w kontekście;
  - zmiany w `dane/` i w parserze S004.
- **Kryteria sukcesu:** G1–G8 zaliczone.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `specs/S009-katalog-jezykowy.md` | dokument | utworzony |
| `katalog-pojec/README.md` | dokument: warstwy, kolumny, jak uruchomić i jak przeglądać | do utworzenia |
| `katalog-pojec/drzewo.py` | kod: drzewo aktu z parsera S004, tekst własny, wprowadzenie, część wspólna, adres, tytuł jednostki systematyzującej | do utworzenia |
| `katalog-pojec/normalizacja.py` | kod: czyszczenie tekstu i łączenie przeniesień wyrazów | do utworzenia |
| `katalog-pojec/kandydaci.py` | kod: wydobycie kandydatów w warstwach, częstości, przykłady | do utworzenia |
| `katalog-pojec/kandydaci/*.csv` | dane generowane: kandydaci z każdej warstwy | do utworzenia |
| `katalog-pojec/katalog.csv` | dane przeglądane: przyjęte i odrzucone wpisy z rolą | do utworzenia |
| `katalog-pojec/pokrycie.py` | kod: pokrycie, próba reszty, kryterium nasycenia | do utworzenia |
| `katalog-pojec/wyniki/raport.md`, `pokrycie.json` | wyniki generowane | do utworzenia |
| `katalog-pojec/test_katalog.py` | kod: testy (`unittest`) | do utworzenia |
| `lean/generator/nomystria/korpus/` | kod S004 (parser) | bez zmian, używany |
| `README.md` | dokument | zmieniony: wiersz w tabeli specyfikacji |

Język: Python, biblioteka standardowa, bez sieci. Format katalogu: CSV, żeby dało się go przeglądać w arkuszu.

## 5. Functional Domain Changes

### Jednostka tekstu

Katalog liczy wystąpienia w **tekstach własnych** węzłów drzewa: tekst liścia, wprowadzenie do wyliczenia albo część wspólna. Jednostki uchylone i pominięte oraz tekst przed pierwszym artykułem (obwieszczenie) są pomijane. Tytuły jednostek systematyzujących (rozdziałów, działów…) to osobna warstwa.

### Normalizacja

- usunięcie odnośników do przypisów (`[^1]`) i znaczników wyróżnień (`**`);
- złączenie wierszy w obrębie jednostki;
- przeniesienie wyrazu z PDF („roz-patrzenia”) jest łączone tylko wtedy, gdy forma bez dywizu występuje w korpusie; inaczej dywiz zostaje (np. „polsko-niemiecki”);
- porównywanie bez rozróżniania wielkości liter; przykład w katalogu jest cytatem z oryginalnego tekstu.

### Warstwy katalogu

| # | Warstwa | Co obejmuje | Przykłady | Jak wydobywamy kandydatów |
| --- | --- | --- | --- | --- |
| W1 | formuły | stałe zwroty wielowyrazowe techniki prawodawczej | „należy przez to rozumieć”, „stosuje się odpowiednio”, „w drodze rozporządzenia”, „wchodzi w życie” | najczęstsze n-gramy (3–6 wyrazów) występujące w wielu ustawach |
| W2 | modalne | wyrazy wyrażające powinność, dozwolenie, zakaz | „może”, „można”, „powinien”, „obowiązany”, „uprawniony”, „wolno”, „należy” | lista zamknięta uzupełniona o formy znalezione w korpusie |
| W3 | predykaty osobowe | czasowniki w 3. osobie czasu teraźniejszego, którymi ustawa wyraża normę w trybie oznajmującym | „wydaje”, „przyznaje”, „przedstawia”, „prowadzi”, „wynosi”, „dotyczy” | formy występujące w korpusie w parze liczby pojedynczej i mnogiej (wydaje/wydają, przedstawia/przedstawiają), z odsianiem przymiotników po wzorcu odmiany |
| W4 | konstrukcje bierne | „jest/są/zostaje/został…” z imiesłowem | „jest prowadzony”, „są natychmiast wykonalne”, „zostaje wydana” | posiłkowy czasownik i wyraz z końcówką imiesłowu |
| W5 | konstrukcje z „się” | forma bezosobowa i zwrotna | „składa się”, „stosuje się”, „uważa się”, „pozostawia się” | wyraz bezpośrednio przed „się” |
| W6 | przeczenia | „nie” z predykatem | „nie może”, „nie stosuje się”, „nie przysługuje” | wyraz po „nie” |
| W7 | warunki i wyjątki | spójniki i wyrażenia warunku, wyjątku, zastrzeżenia | „jeżeli”, „w przypadku gdy”, „w razie”, „chyba że”, „z wyjątkiem”, „z zastrzeżeniem” | lista zamknięta uzupełniona n-gramami zaczynającymi zdanie lub wtrącenie |
| W8 | czas i terminy | wyrażenia terminów i momentów | „w terminie … dni od dnia”, „nie później niż”, „niezwłocznie”, „po upływie”, „do dnia” | wzorce z liczbą i jednostką czasu oraz lista zamknięta |
| W9 | odesłania | wyrażenia wskazujące inny przepis lub akt | „o którym mowa w”, „w rozumieniu”, „stosuje się przepisy” | n-gramy przed adresem jednostki („art.”, „ust.”, „§”) |
| W10 | spójniki wyliczeń | zakończenie przedostatniego elementu wyliczenia | „oraz”, „i”, „lub”, „albo”, „a także” | ostatni wyraz przedostatniego elementu każdego wyliczenia |
| W11 | wprowadzenia do wyliczeń | zakończenie wprowadzenia przed dwukropkiem | „Ilekroć w ustawie jest mowa o:”, „powinien zawierać:”, „jeżeli:” | ostatnie 1–5 wyrazów wprowadzenia |
| W12 | tytuły jednostek systematyzujących | tytuły rozdziałów, działów, oddziałów | „Przepisy ogólne”, „Przepisy karne”, „Przepisy przejściowe i końcowe” | wszystkie tytuły, ujednolicone |

### Wpis katalogu

Kolumny `katalog.csv`:

| Kolumna | Znaczenie |
| --- | --- |
| `id` | stały identyfikator, np. `W5-0012` |
| `warstwa` | W1–W12 |
| `wzorzec` | zwrot w postaci znormalizowanej; dla odmian wariantów wiele wierszy albo wyrażenie regularne oznaczone w kolumnie `rodzaj_wzorca` |
| `rodzaj_wzorca` | `dokładny` albo `regex` |
| `rola` | typ (np. `typ:obowiązek`) albo składnik (np. `skladnik:termin`); dopuszczalne kilka, rozdzielone `;` |
| `wystapienia` | liczba jednostek tekstu, w których występuje |
| `ustawy` | liczba aktów, w których występuje |
| `przyklad_adres` | adres jednostki, np. `DU/2014/1195 art. 10 ust. 3` |
| `przyklad` | dosłowny fragment z tekstu tej jednostki |
| `status` | `przyjęty`, `odrzucony`, `do_przeglądu` |
| `uwagi` | wieloznaczność, typowe pomyłki, np. „właściwy” jako nazwa podmiotu, a nie przepis o właściwości |

Role pochodzą z listy typów i składników z S010. Wpis wieloznaczny dostaje wszystkie możliwe role i uwagę; rozstrzyga kontekst w S010.

### Próg i przegląd

- Progi zapisu kandydatów zależą od warstwy, bo warstwy n-gramowe (W1, W7, W9, W11) dają setki tysięcy wzorców: W1 i W7 co najmniej 50 ustaw, W9 co najmniej 10 ustaw, W11 co najmniej 5 ustaw; W3–W6, W8 i W12 co najmniej 3 ustawy albo 5 fragmentów; W2 i W10 wszystkie. W1 i W7 nie zbierają adresów („art.”, „ust.”) ani liczb, bo te należą do W8 i W9. W warstwach n-gramowych zostają tylko wzorce zamknięte: krótszy wzorzec, który w co najmniej 95% wystąpień jest częścią dłuższego, jest pomijany.
- Każdy zapisany kandydat musi mieć status inny niż `do_przeglądu`. Progi są zapisane w `kandydaci.py` i w `kandydaci/podsumowanie.json`; ich zmiana wymaga wpisu w sekcji 9.
- Przegląd: wszystkie wpisy przegląda Claude według `katalog-pojec/PRZEGLAD.md`, w partiach (`katalog-pojec/przeglad.py`), z uzasadnieniem w kolumnie `uwagi`. Człowiek decyduje o zasadach i organizuje pracę, nie przegląda wpisów ręcznie. Kontrola jakości przeglądu bez człowieka: (1) walidacja formalna każdej partii (`przeglad.py sprawdz`); (2) kontrola spójności między partiami — ten sam wyraz lub zwrot w różnych warstwach i partiach nie może dostać sprzecznych decyzji bez uwagi; (3) drugi, ślepy przegląd losowej próby wpisów przez niezależnego przeglądającego (nowa sesja bez wglądu w pierwsze decyzje) i zgodność mierzona kappą Cohena dla statusu i dla rodzaju roli. Wyniki trzech kontroli i informacja, kto przeglądał, trafiają do raportu.

### Pokrycie i nasycenie

- **Pokrycie:** odsetek jednostek tekstu, w których występuje co najmniej jeden przyjęty wpis z rolą `typ:*`, osobno dla artykułów, ustępów i paragrafów oraz dla punktów, liter i tiretów. Punkty liczymy razem z wprowadzeniem rodzica, jak w ścieżce odczytu S010.
- **Reszta:** jednostki bez żadnego przyjętego wpisu z rolą `typ:*`.
- **Nasycenie (warunek „pełny”):** w losowej próbie 200 jednostek z reszty, z ziarnem zapisanym w commicie przed losowaniem, nie ma konstrukcji, która po dopisaniu do katalogu objęłaby co najmniej 100 jednostek korpusu. Jeśli taka jest, dopisujemy ją i losujemy nową próbę z nowym ziarnem.

### Wpływ na dane

Brak. `dane/` i parser S004 zostają bez zmian. Nowe pliki tylko w `katalog-pojec/`.

## 6. Critical Path

1. `drzewo.py` i `normalizacja.py`; test na ustawie o petycjach i DU/2018/1540: tekst własny, wprowadzenia i części wspólne odtwarzają tekst jednostek.
2. `kandydaci.py`: wszystkie warstwy W1–W12 na całym korpusie.
3. Przegląd kandydatów powyżej progu i `katalog.csv`.
4. `pokrycie.py`: pokrycie, reszta, pierwsza próba nasycenia.
5. Pętla: uzupełnienie katalogu o konstrukcje z próby reszty, nowa próba, aż do nasycenia.
6. Raport, testy, wpis w sekcji 9.

Warunek ukończenia: G1–G8 zaliczone.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Drzewo i tekst | tekst własny, wprowadzenia i części wspólne węzłów odtwarzają tekst każdej jednostki bez braków i nakładania | `test_katalog.py` | commit |
| G2 | Determinizm | dwa przebiegi dają identyczne pliki kandydatów i pokrycia (SHA-256) | `kandydaci.py`, `pokrycie.py` dwukrotnie | publikację |
| G3 | Dowód wystąpienia | każdy wpis ma `wystapienia` ≥ 1 i przykład, który występuje dosłownie w tekście jednostki pod `przyklad_adres` | test | publikację |
| G4 | Przegląd powyżej progu | żaden kandydat powyżej progu nie ma statusu `do_przeglądu` | test | publikację |
| G5 | Rola przyjętych | każdy wpis `przyjęty` ma co najmniej jedną rolę z listy S010 | test | publikację |
| G6 | Nasycenie | warunek nasycenia spełniony w ostatniej próbie; ziarna wszystkich prób w historii git przed losowaniem | `pokrycie.py nasycenie`, historia git | publikację |
| G7 | Bez AI w ekstrakcji | wydobycie kandydatów i pokrycie bez modeli językowych i sieci; AI tylko jako przeglądający wpisy (status i rola), z kontrolą spójności i ślepą próbą opisanymi w raporcie | przegląd kodu, raport | publikację |
| G8 | Brak ingerencji | `dane/` i parser S004 niezmienione | `git diff --stat` | commit |

## 8. Expected Outcome

- Katalog środków językowych polskich ustaw z częstościami i przykładami.
- Pokrycie jednostek przez przyjęte wpisy, zmierzone dla każdego poziomu, i opisana reszta.
- Wejście dla S010: sygnały typów i składników z dowodem występowania.
- Skutek uboczny: lista wieloznacznych zwrotów i miejsc, w których ta sama treść jest wyrażana różnie; materiał do oceny spójności techniki prawodawczej.
- Wycofanie: usunięcie `katalog-pojec/` i wiersza w README.

## 9. Additional Information

- **Odrzucone alternatywy:**
  - reguły pisane z pamięci (prototyp: połowa ustępów bez typu);
  - analiza morfologiczna zewnętrznym narzędziem (zależność spoza biblioteki standardowej; do rozważenia, jeśli W3 okaże się zbyt zaszumiona);
  - katalog z samych formuł techniki prawodawczej (pomija tryb oznajmujący, którym wyrażona jest większość norm).
- **Źródła:** Zasady techniki prawodawczej (rozporządzenie Prezesa Rady Ministrów z 2002 r.) jako lista formuł do sprawdzenia w W1, W7, W9 i W11: które z nich występują, jak często i w jakich wariantach.
- **Ograniczenia:**
  - tekst pochodzi z konwersji PDF; błędy konwersji mogą tworzyć fałszywe formy i dzielić zwroty;
  - W3 bez analizy morfologicznej zawiera szum (przymiotniki, rzeczowniki o podobnych końcówkach); odsiewa go przegląd;
  - przegląd wykonuje AI z udziałem człowieka; zakres przeglądu ludzkiego jest zapisany w raporcie.
- **Otwarte pytania:** kto przegląda wpisy z rolą `typ:*`; czy katalog ma obejmować Konstytucję (inny styl, mała liczba jednostek).

## 9. Wynik (uzupełnienie po zamknięciu)

- **Progi per warstwa** zapisane w `katalog-pojec/kandydaci/podsumowanie.json`; zmiana progu wymaga wpisu w tej sekcji (nie zmieniano po zamrożeniu wydobycia).
- **Kandydaci:** 18 163 w warstwach W1–W12; przegląd w 33 partiach + 3 uzupełnienia (U01–U03).
- **Katalog:** 18 309 wpisów (11 426 przyjętych, 6 883 odrzuconych), 5 041 przyjętych z rolą `typ:*`, 0 `do_przeglądu`, 0 przyjętych bez roli.
- **Kontrola jakości przeglądu:** walidacja partii; spójność 268 zwrotów (K03); ślepa próba 400 wpisów (ziarno `20261211`): status 89,5% (κ=0,775), czy typ 91,3% (κ=0,768), klasa roli 83,5% (κ=0,768). Korekty K01–K05: 918 wierszy.
- **Pokrycie:** ścieżka 97,5% (art/ust/§ 96,6%, pkt/lit/tiret 98,5%); reszta 12 495 fragmentów.
- **Nasycenie:** trzy próby (ziarna 1, 2, 3, każdy w commicie przed losowaniem). Próba 1 i 2 niespełnione → korekty K04, K05 i uzupełnienia U01–U03. Próba 3 spełniona: najczęstsza konstrukcja poza katalogiem to „organami” (89 fragmentów reszty < 100). Katalog uznany za kompletny.
- **Kto przeglądał:** partie i korekty — Claude Opus 5.5; ocena próby 3 — DeepSeek (zmiana przeglądającego odnotowana w raporcie).
- **Konstytucja:** poza zakresem katalogu (inny styl, mała liczba jednostek); pozostaje otwartym pytaniem dla ew. osobnej warstwy.
- **Raport:** `katalog-pojec/wyniki/raport.md`.
