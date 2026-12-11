# S010 — klasyfikacja leksykalna jednostek redakcyjnych na drzewie ustawy

- **Status:** szkic
- **Data:** 2026-12-11
- **Powiązane:** S001 (dane), S002 (prompt analizy ustawy), S004 (parser i struktura ustaw w Lean), S009 (katalog językowy — źródło sygnałów)

## 1. TL;DR

Każda jednostka redakcyjna korpusu (artykuł, ustęp, paragraf, punkt, litera, tiret) dostaje **typ**, czyli czym jest przepis, i **składniki**, czyli z jakich części się składa. Klasyfikujemy na podstawie sygnałów leksykalnych (stałych zwrotów techniki prawodawczej), bez AI. Najpierw budujemy drzewo jednostek, żeby wyliczenia czytać w całości: wprowadzenie do wyliczenia, punkt i część wspólna. Trafność mierzymy na dwóch ustawach oznaczonych niezależnie od reguł jako wzorzec: ustawa o petycjach służy do strojenia reguł, ustawa o dopłatach do najmu (DU/2018/1540) do testu.

## 2. Abstract

Repozytorium ma teksty ustaw (S001), drzewo jednostek z parsera S004 i analizy treści prozą (S002, S003). Nie wie natomiast, czym jest dana jednostka: definicją, obowiązkiem, skutkiem czy odesłaniem. Bez tej wiedzy nie da się automatycznie budować modeli treści ustaw ani sprawdzać na nich kryteriów poprawności, takich jak K-1 z README („po upływie każdego terminu stan sprawy jest określony”). Klasyfikacja jest pierwszym krokiem przekładu ustawy na model.

Polska technika prawodawcza jest schematyczna. Definicja ma postać „należy przez to rozumieć” albo „oznacza”, delegacja zawiera „w drodze rozporządzenia”, a skutek bywa wyrażony zwrotami „pozostawia się bez rozpatrzenia” czy „ulega przedłużeniu”. Dużą część jednostek da się więc rozpoznać regułami, tanio, powtarzalnie i z uzasadnieniem: która reguła i jaki zwrot zadecydowały.

Prototyp z 2026-12-11 (reguły na płaskich wierszach, bez drzewa, poza repozytorium) nie przypisał typu 50,5% z 248 tys. artykułów, ustępów i paragrafów oraz 91,1% z 269 tys. punktów, liter i tiretów. Punkty są niesklasyfikowane głównie dlatego, że czerpią sens z wprowadzenia do wyliczenia („Petycja powinna zawierać: […] 3) oznaczenie adresata petycji;”). Stąd wymóg, żeby klasyfikować na drzewie, a nie na wierszach. Prototyp pokazał też typowe błędy reguł: „podmiot właściwy do rozpatrzenia” to nazwa podmiotu, a nie przepis o właściwości; „powinna” wyraża obowiązek bez słowa „obowiązany”; art. 9 ustawy o petycjach („jest rozpatrywana przez te organy”) wyznacza właściwość bez zwrotu-sygnału.

Historia decyzji: specyfikacja powstała jako S009 i 2026-12-11 została przeniesiona do S010, a S009 objął katalog językowy, z którego klasyfikacja bierze sygnały. Wcześniejszy szkic S009 (ocena wykonalności formalizacji treści: kryterium K-1, model ustawy jako dane, porównanie Lean, Catala i DSL w Ruby; commit d7a1f38) został anulowany 2026-12-11. Najpierw trzeba umieć sklasyfikować jednostki, bo z klasyfikacji powstaje model. Z tamtego szkicu zostają dwie zasady: weryfikacja szuka niepoprawności, a nie dowodzi poprawności, a model treści ma być danymi, nie kodem. Kryterium K-1 zostaje jako propozycja w README.

## 3. Objective

- **Cele:**
  - Drzewo każdego aktu z parsera S004, z wyodrębnionymi częściami wyliczeń: wprowadzenie, elementy, część wspólna.
  - Słownik typów i składników (sekcja 5) z sygnałami leksykalnymi.
  - Reguły leksykalne przypisujące typ i składniki, z dziedziczeniem w wyliczeniach.
  - Wzorzec: ręczne oznaczenie wszystkich jednostek ustawy o petycjach (DU/2014/1195) i DU/2018/1540.
  - Pomiar pokrycia i trafności (precyzja, czułość) dla każdego typu i składnika na wzorcu, rozkład typów na całym korpusie i ocena próby losowej.
  - Każda etykieta z uzasadnieniem: identyfikator reguły i dopasowany fragment tekstu.
- **Poza zakresem:**
  - klasyfikacja przez AI (osobna specyfikacja, dla jednostek, których reguły nie rozstrzygną);
  - budowa modeli treści ustaw i sprawdzanie kryteriów (K-1 i dalsze);
  - rozwiązywanie odesłań i znaczenia składników (np. czego dotyczy „termin, o którym mowa w ust. 1”); składnik to tylko zaznaczony fragment tekstu z rolą;
  - zmiany w parserze S004, w `dane/` i w modułach Lean.
- **Kryteria sukcesu:** G1–G8 zaliczone; wynik pomiaru zapisany w sekcji 9 razem z decyzją, czy i dla których typów potrzebna jest warstwa AI.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `specs/S010-klasyfikacja-leksykalna.md` | dokument | utworzony |
| `klasyfikacja-zapisow/README.md` | dokument: jak uruchomić, jak czytać wynik | do utworzenia |
| `klasyfikacja-zapisow/slownik.md` | dokument: typy, składniki i kolejność pierwszeństwa; sygnały z katalogu S009 (`katalog-pojec/katalog.csv`) | do utworzenia |
| `katalog-pojec/drzewo.py` | kod S009: drzewo aktu z parsera S004, części wyliczeń, ścieżki odczytu | z S009, używany |
| `klasyfikacja-zapisow/reguly.py` | kod: reguły typów i składników, dziedziczenie | do utworzenia |
| `klasyfikacja-zapisow/klasyfikuj.py` | kod: polecenia `akt`, `korpus`, `ocena`, `proba` | do utworzenia |
| `klasyfikacja-zapisow/wzorzec/DU_2014_1195.csv`, `DU_2018_1540.csv` | dane: etykiety wzorcowe (Claude, bez wglądu w reguły); szablony `*.szablon.csv` z `sciezki.py` | do utworzenia |
| `klasyfikacja-zapisow/sciezki.py` | kod: ścieżki odczytu (wprowadzenia przodków, tytuły nadrzędne), szablon wzorca | do utworzenia |
| `klasyfikacja-zapisow/test_klasyfikacja.py` | kod: testy (`unittest`) | do utworzenia |
| `klasyfikacja-zapisow/wyniki/raport.md`, `statystyki.json` | wyniki generowane | do utworzenia |
| `klasyfikacja-zapisow/wyniki/korpus.jsonl` | wynik dla całego korpusu (duży) | poza repozytorium (`.gitignore`) |
| `lean/generator/nomystria/korpus/` | kod S004 (parser) | bez zmian, używany |
| `README.md` | dokument | zmieniony: wiersz w tabeli specyfikacji |

Język: Python, biblioteka standardowa, bez sieci, jak `narzedzia/` i `lean/generator/`.

## 5. Functional Domain Changes

### Drzewo i ścieżki odczytu

Węzłem jest jednostka z parsera S004 (`typ`, `oznaczenie`, zakres w tekście, `dzieci`, `rodzic`). Nad artykułami są jednostki systematyzujące (księga, część, tytuł, dział, rozdział, oddział) z tytułem, np. „Przepisy ogólne”; nie są klasyfikowane, ale ich tytuł jest dostępny dla ścieżek w nich zawartych. Tekst węzła z dziećmi dzieli się na:

- **wprowadzenie do wyliczenia:** tekst przed pierwszym dzieckiem, np. „Petycja powinna zawierać:”;
- **elementy wyliczenia:** dzieci;
- **część wspólną:** tekst po ostatnim dziecku, np. „– i poinformowania organu właściwego o dokonaniu czynności […]” w art. 4 ust. 3 DU/2018/1540.

Jednostką klasyfikacji jest **ścieżka odczytu**: dla liścia jest to wprowadzenie każdego przodka, potem tekst liścia, potem części wspólne przodków. Punkt czyta się więc jak pełne zdanie: „Petycja powinna zawierać: […] oznaczenie adresata petycji”. Etykieta trafia do liścia, a dla wyliczenia jako całości do węzła-rodzica.

Przypadki brzegowe:
- jednostka uchylona albo pominięta, np. „(uchylony)” albo „(pominięty)”, dostaje typ `uchylony` i nie dziedziczy;
- tekst przed pierwszym artykułem (obwieszczenie o tekście jednolitym) nie należy do aktu i nie jest klasyfikowany;
- przypisy są pomijane.

### Typ jednostki (jeden na ścieżkę)

| Typ | Znaczenie | Przykładowe sygnały |
| --- | --- | --- |
| `definicja` | ustala znaczenie pojęcia | „należy przez to rozumieć”, „oznacza”, „zwany dalej”, wprowadzenie „Ilekroć w ustawie jest mowa o:” |
| `zakres` | przedmiot lub zakres stosowania ustawy | „Ustawa określa”, „Przepisów ustawy nie stosuje się” |
| `obowiązek` | nakaz zachowania | „obowiązany”, „powinien”, „powinna”, forma bezosobowa z „się” („składa się”, „wydaje się”) |
| `uprawnienie` | dozwolenie lub prawo | „może”, „przysługuje”, „ma prawo” |
| `zakaz` | zakaz zachowania lub wyłączenie | „zabrania się”, „nie może”, „nie wolno” |
| `skutek` | zdarzenie prawne z mocy ustawy, w tym fikcja | „uważa się”, „pozostawia się bez rozpatrzenia”, „wygasa”, „ulega przedłużeniu”, „podlega wstrzymaniu” |
| `właściwość` | który organ działa | „organem właściwym jest”, „jest rozpatrywana przez” |
| `odesłanie` | stosowanie innych przepisów | „stosuje się odpowiednio”, „stosuje się przepisy” |
| `delegacja` | upoważnienie do aktu wykonawczego | „w drodze rozporządzenia”, „w drodze uchwały” |
| `sankcja` | kara lub sankcja administracyjna | „podlega karze”, „karę pieniężną” |
| `przejściowy` | przepis przejściowy lub dostosowujący | tytuł jednostki systematyzującej („Przepisy przejściowe…”), „do spraw wszczętych i niezakończonych” |
| `wejście_w_życie` | termin wejścia w życie | „wchodzi w życie” |
| `uchylony` | jednostka uchylona albo pominięta | „(uchylony)”, „(pominięty)” |
| `zmieniający` | przepis zmieniający inną ustawę | tytuł „Zmiany w przepisach obowiązujących”, „wprowadza się następujące zmiany”, „otrzymuje brzmienie” |
| `ustrojowy` | tworzy organ lub jednostkę, określa skład i organizację | „tworzy się”, „składa się z”, „w skład … wchodzą”, „przewodniczący” |
| `wartość` | określa wysokość, stawkę, kwotę, limit | „wynosi”, „stanowi … %”, „w wysokości” |
| `cecha` | opisuje właściwość, formę albo tryb bez nakazu | „jest jawny”, „w formie elektronicznej”, „w drodze decyzji” |
| `nieustalony` | reguły nie rozstrzygają | brak sygnału albo sprzeczne sygnały bez reguły pierwszeństwa |

Gdy pasuje kilka typów, decyduje kolejność pierwszeństwa zapisana w `slownik.md`, a pozostałe trafiają do pola `typy_dodatkowe`. Typu nigdy nie zgadujemy: brak sygnału daje `nieustalony`.

### Składniki (fragmenty tekstu z rolą, wiele na ścieżkę)

| Składnik | Przykładowe sygnały |
| --- | --- |
| `warunek` | „jeżeli”, „w przypadku”, „w razie”, „o ile”, „pod warunkiem” |
| `termin` | „w terminie”, „nie później niż”, „w ciągu”, „do dnia”, „niezwłocznie” |
| `modalność` | „może”, „powinien”, „obowiązany”, „nie może” |
| `skutek` | zwroty z typu `skutek` |
| `odesłanie` | „o którym mowa w”, „stosuje się odpowiednio” |
| `wyjątek` | „z wyjątkiem”, „chyba że”, „z zastrzeżeniem” |
| `podmiot` | „minister właściwy do spraw”, „organ prowadzący postępowanie”, nazwy organów |
| `spójnik_wyliczenia` | „oraz”, „i”, „lub”, „albo” na końcu przedostatniego elementu; rozstrzyga, czy elementy wyliczenia działają łącznie, czy alternatywnie |

Składnik zapisuje rolę, początek i koniec w tekście oraz identyfikator reguły. Na przykład art. 10 ust. 3 ustawy o petycjach: typ `skutek` („ulega przedłużeniu”); składniki `warunek` („W przypadku wystąpienia okoliczności niezależnych […]”), `termin` („nie dłużej jednak niż do 3 miesięcy”), `odesłanie` („o którym mowa w ust. 1”).

### Dziedziczenie w wyliczeniach

- Element dziedziczy typ po wprowadzeniu, jeśli sam nie ma silniejszego sygnału. Wprowadzenie „Ilekroć w ustawie jest mowa o:” czyni każdy punkt definicją, a „Petycja powinna zawierać:” każdy punkt obowiązkiem.
- Wprowadzenie z warunkiem („jeżeli:”, „w przypadku gdy:”) czyni elementy warunkami, a `spójnik_wyliczenia` określa, czy są łączne, czy alternatywne.
- Część wspólna należy do każdego elementu. Jej składniki, np. termin, przechodzą na wszystkie elementy.

### Wynik

Dla każdej ścieżki zapisujemy:
- adres jednostki w formie z S004, np. `«du_2014_1195».«art_10».«ust_3»`;
- typ i `typy_dodatkowe`;
- składniki;
- uzasadnienie (reguła i dopasowany fragment);
- informację, czy typ odziedziczono.

### Wzorzec i pomiar

- **Wzorzec:** wszystkie ścieżki obu ustaw oznaczone według tego samego słownika (oznacza Claude, w sesji bez wglądu w reguły i ich wyniki; człowiek decyduje o zasadach, nie oznacza ręcznie), zanim reguły zostaną ocenione na DU/2018/1540. Na ustawie o petycjach stroimy reguły, a DU/2018/1540 jest testem, na którym reguł nie stroimy.
- **Miary:** pokrycie (odsetek ścieżek z typem innym niż `nieustalony`), precyzja i czułość dla każdego typu i składnika, macierz pomyłek typów.
- **Korpus:** rozkład typów i pokrycie dla każdego poziomu jednostek. Dodatkowo próba losowa 200 ścieżek z całego korpusu (ziarno zapisane w commicie przed losowaniem), oceniona pod kątem precyzji przez Claude w sesji bez wglądu w reguły.

### Wpływ na dane

Brak. Parser S004, `dane/` i moduły Lean zostają bez zmian. Nowe pliki tylko w `klasyfikacja-zapisow/`.

## 6. Critical Path

1. Drzewo i ścieżki odczytu z S009 (`katalog-pojec/drzewo.py`); sprawdzenie na obu ustawach wzorcowych.
2. `slownik.md`: typy, składniki i kolejność pierwszeństwa; sygnały biorą się z przyjętych wpisów katalogu S009.
3. Wzorzec ustawy o petycjach (Claude, sesja bez wglądu w reguły).
4. `reguly.py`: reguły i dziedziczenie, strojone na ustawie o petycjach.
5. Wzorzec DU/2018/1540 (Claude, sesja bez wglądu w reguły), zapisany w commicie przed pierwszą oceną reguł na tej ustawie.
6. Ocena na DU/2018/1540, przebieg po korpusie, próba losowa.
7. Raport, testy, wpis w sekcji 9 i decyzja o warstwie AI.

Warunek ukończenia: G1–G8 zaliczone.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Drzewo kompletne | każda jednostka każdego aktu ma węzeł; wprowadzenie, elementy i część wspólna razem odtwarzają tekst jednostki bez braków i nakładania | `test_klasyfikacja.py`, przebieg po korpusie | commit |
| G2 | Determinizm | dwa przebiegi po korpusie dają identyczny wynik (ta sama suma SHA-256) | `klasyfikuj.py korpus` dwukrotnie | publikację |
| G3 | Uzasadnienie | każda etykieta inna niż `nieustalony` ma identyfikator reguły i dopasowany fragment, który występuje w tekście ścieżki | test | publikację |
| G4 | Bez zgadywania | ścieżka bez sygnału ma typ `nieustalony`; nie ma typu domyślnego | test negatywny | publikację |
| G5 | Test niezależny | wzorzec DU/2018/1540 zapisany w commicie przed pierwszą oceną reguł na tej ustawie; po tej ocenie reguł nie zmieniamy pod wynik testu, a każdą późniejszą zmianę oceniamy na nowej próbie | historia git, `klasyfikuj.py ocena` | publikację |
| G6 | Pełne miary | precyzja, czułość i pokrycie podane dla każdego typu i składnika, także słabych; macierz pomyłek w raporcie | `wyniki/raport.md` | publikację |
| G7 | Bez AI | klasyfikacja nie korzysta z modeli językowych ani sieci | przegląd kodu, test bez sieci | publikację |
| G8 | Brak ingerencji | parser S004, `dane/` i moduły Lean niezmienione | `git diff --stat` | commit |

## 8. Expected Outcome

- Typ i składniki dla każdej jednostki korpusu, z uzasadnieniem.
- Zmierzone pokrycie i trafność reguł, z podziałem na typy, które reguły rozpoznają dobrze, i te, które wymagają warstwy AI.
- Lista jednostek z terminem (`termin`) i skutkiem (`skutek`) w całym korpusie. To materiał wejściowy do modeli treści i do kryterium K-1.
- Skutek uboczny: lista sygnałów sprzecznych i niejednoznacznych zwrotów, przydatna przy pisaniu promptu warstwy AI.
- Wycofanie: usunięcie `klasyfikacja-zapisow/` i wiersza w README; reszta repozytorium bez zmian.

## 9. Additional Information

- **Odrzucone alternatywy:**
  - klasyfikacja wierszy bez drzewa (prototyp: 91,1% punktów bez typu);
  - klasyfikacja od razu przez AI (droższa, mniej powtarzalna, bez uzasadnienia w postaci reguły; zostaje jako warstwa na jednostki, których reguły nie rozstrzygną);
  - jedna etykieta zamiast typu i składników (warunek i skutek zwykle występują w tym samym ustępie).
- **Źródła słownika:** Zasady techniki prawodawczej (rozporządzenie Prezesa Rady Ministrów z 2002 r.) jako źródło stałych formuł; kategorie wad z S002 jako sprawdzenie, czy słownik wystarczy do późniejszych kryteriów.
- **Zależności:** parser S004 (`lean/generator/nomystria/korpus/parser.py`). Jego błędy (np. przy nietypowej numeracji) przechodzą na klasyfikację i są raportowane osobno.
- **Ograniczenia:**
  - teksty powstały z PDF-ów, więc przeniesienia wyrazów („roz-patrzenie”) i sklejone wiersze mogą psuć dopasowania; reguły uwzględniają przeniesienia, a pozostałe przypadki trafiają do raportu;
  - wzorzec oznacza jedna osoba albo jeden model; jeśli oznacza model, potrzebne jest drugie, ślepe oznaczenie części wzorca i miara zgodności (kappa), jak w S008.
- **Otwarte pytania:**
  - kto oznacza wzorzec: człowiek, model, czy model z przeglądem człowieka;
  - czy `przejściowy` rozpoznawać tylko po tytule jednostki systematyzującej (parser S004 wydziela księgi, części, tytuły, działy, rozdziały i oddziały razem z tytułem, np. „Przepisy przejściowe i przepis końcowy”), czy także po zwrotach w przepisach bez takiego tytułu;
  - jak traktować zdania w ustępie: jedna ścieżka na jednostkę czy osobno na każde zdanie (podział na zdania jest w `lean/generator/nomystria/korpus/zdania.py`).
