# S009 — ocena wykonalności formalizacji treści ustaw: szukanie niepoprawności, kryterium K-1

- **Status:** szkic
- **Data:** 2026-12-11
- **Powiązane:** S002 (prompt analizy ustawy), S003 (przebieg analiz), S004 (struktura ustaw w Lean), S008 (przegląd wątpliwych martwych odesłań)

## 1. TL;DR

Celem weryfikacji formalnej nie jest udowodnienie, że ustawa jest poprawna, tylko znalezienie miejsc, w których jest niepoprawna. Każde naruszenie podajemy ze świadkiem (konkretnym stanem lub scenariuszem) i z listą jawnych założeń, od których zależy. Rozważyliśmy Lean, Catala i DSL w Ruby; na razie rekomendujemy zapis modelu ustawy jako danych w ograniczonym języku deklaratywnym, a nie jako kodu. Wykonalność sprawdzamy na jednym kryterium, K-1 („po upływie każdego terminu stan sprawy jest określony”), na ustawie o petycjach (DU/2014/1195) i na ustawie o dopłatach do najmu (DU/2018/1540).

## 2. Abstract

Repozytorium ma dziś dwa mechanizmy. Lean (S004) przechowuje strukturę aktów, czyli jednostki redakcyjne i odesłania, i sprawdza jej spójność. Nie jest to formalizacja prawa: Lean nie zapisuje obowiązków, przesłanek, terminów ani procesów, a to samo badanie struktury dałoby się przeprowadzić innymi narzędziami. Analiza AI (S002, S003) czyta treść ustaw prozą i znajduje wady procesowe, ale jej wnioski zależą od niejawnej wykładni i nie dają się sprawdzić mechanicznie.

Luka leży pomiędzy: nie ma zapisu treści przepisów, na którym dałoby się mechanicznie sprawdzać kryteria poprawności i który odsłaniałby założenia wykładni. Ta specyfikacja nie buduje jeszcze takiego zapisu dla całego korpusu. Ma odpowiedzieć, czy jest to wykonalne, jakim kosztem i z jakim narzędziem, na najmniejszym sensownym przykładzie.

Historia decyzji (rozmowa z 2026-12-11):

- Weryfikacja ma szukać niepoprawności, a nie dowodzić poprawności. Dowód wady wymaga jednego świadka i jawnych założeń; dowód poprawności całej ustawy wymagałby modelu, w którym nic nie pominięto, i byłby kruchy.
- Pierwszym kryterium jest K-1, bo jest lokalne (każdy termin sprawdza się osobno) i ma wyraźny przykład naruszenia: art. 10 ustawy o petycjach. Pierwotna wersja („termin musi mieć skutek”) została przeformułowana, bo nie każdy podmiot da się zmusić do działania: kryterium wymaga określonego stanu sprawy, a nie zakończenia procesu.
- Do sprawdzenia jednego kryterium nie trzeba modelu całej ustawy, tylko wycinka wyznaczonego regułą.
- Rozważono Lean, Catala, DSL w Ruby i DSL jako dane (sekcja 9). Rekomendacja: model jako dane.

## 3. Objective

- **Cele:**
  - Zasada weryfikacji zapisana i stosowana: wynik to naruszenie ze świadkiem i założeniami, nigdy teza „ustawa jest poprawna”.
  - Definicja kryterium K-1 i reguła wyznaczania wycinka dla K-1.
  - Format modelu (DSL jako dane) wystarczający dla K-1, ze schematem.
  - Ręczne modele dwóch ustaw: DU/2014/1195 (art. 10) i DU/2018/1540 (wszystkie terminy).
  - Sprawdzacz K-1 w Pythonie (biblioteka standardowa, bez sieci).
  - Porównanie wyniku z analizą AI DU/2018/1540 (znaleziska i kandydatury odrzucone).
  - Ocena wykonalności: koszt modelu, odsetek przypadków, których nie dało się zapisać, i odpowiedź, czy dla K-1 Lean coś wnosi.
- **Poza zakresem:**
  - formalizacja całych ustaw i całego korpusu;
  - kryteria inne niż K-1 (wymienione w sekcji 9 jako dalsze);
  - automatyczne generowanie modeli przez AI (dopiero po ocenie ręcznych modeli);
  - Catala i obliczanie skutków (kwoty, daty świadczeń);
  - zmiany w `dane/`, w modułach Lean S004 i w analizach S003.
- **Kryteria sukcesu:** G1–G7 zaliczone i decyzja w sekcji 8 zapisana (kontynuować, zmienić podejście albo porzucić).

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `specs/S009-formalizacja-tresci-wykonalnosc.md` | dokument | utworzony |
| `formalizacja/README.md` | dokument: zasada weryfikacji, kryteria, format modelu | do utworzenia |
| `formalizacja/schemat.md` | dokument: pola modelu i ich znaczenie | do utworzenia |
| `formalizacja/modele/DU_2014_1195.toml` | dane: model wycinka ustawy o petycjach | do utworzenia |
| `formalizacja/modele/DU_2018_1540.toml` | dane: model terminów ustawy o dopłatach | do utworzenia |
| `formalizacja/sprawdz.py` | kod: walidacja modelu i sprawdzacz K-1 | do utworzenia |
| `formalizacja/test_sprawdz.py` | kod: testy pozytywne i negatywne | do utworzenia |
| `formalizacja/wyniki/K1.md` | dokument generowany: naruszenia, założenia, porównanie z analizą AI | do utworzenia |
| `README.md` | dokument | zmieniony: wiersz w tabeli specyfikacji |
| `dane/`, `lean/`, `analizy/` | wejście | bez zmian |

Format pliku modelu: TOML, bo Python 3.12 czyta go biblioteką standardową (`tomllib`) i jest czytelny dla człowieka. [DO USTALENIA] przy G2, jeśli TOML okaże się niewygodny dla zagnieżdżonych przejść; alternatywa to JSON.

## 5. Functional Domain Changes

### Zasada weryfikacji

Szukamy niepoprawności. Asymetria:

| | Dowód naruszenia | Dowód poprawności |
| --- | --- | --- |
| Czego wymaga | jednego świadka i jawnych założeń | modelu, w którym nic nie pominięto (całe otoczenie prawne, każda wykładnia) |
| Co go obala | zakwestionowanie konkretnego założenia | dowolny pominięty przepis albo inna wykładnia |
| Jak brzmi | „przy założeniach Z1, Z2 ustawa nie określa stanu sprawy po upływie terminu T2” | „ustawa jest poprawna” — tezy w tej postaci nie publikujemy |

Dowód poprawności stosujemy tylko lokalnie i tylko w dwóch rolach:

- **odrzucenie fałszywego alarmu:** otoczenie domyka termin (np. art. 35 § 5 KPA dla art. 15 ust. 3 DU/2018/1540);
- **sprawdzenie poprawki:** zmieniony przepis spełnia kryterium (np. art. 10 ustawy o petycjach z fikcją nieuwzględnienia). Ten krok jest opcjonalny w S009.

### Kryterium K-1

**Po upływie każdego terminu stan sprawy jest określony.** Jeśli ustawa wyznacza termin, z niej albo z przepisów ogólnych musi wynikać, co się dzieje po jego upływie: proces się kończy (rozpatrzenie, fikcja prawna, pozostawienie bez rozpatrzenia) albo trwa dalej, ale wiadomo, jaki jest następny krok i jego termin. K-1 nie wymaga, żeby każdy proces się zakończył.

Wynik dla terminu:

- `spełnione` — reguła po upływie wynika z ustawy;
- `spełnione_przez_otoczenie` — reguła wynika z przepisów ogólnych; podajemy przepis i założenie o jego stosowaniu;
- `naruszone` — żadna reguła nie działa; podajemy świadka (stan i warunek) i założenia;
- `nieustalone` — reguła zależy od aktu spoza korpusu (umowa, rozporządzenie); to nie jest naruszenie.

Przypadek brzegowy: termin ma skutek, ale skutek prowadzi do stanu bez wyjścia (art. 16 ust. 5 DU/2018/1540, wstrzymanie wypłaty bez reguły wznowienia). Dla K-1 to `spełnione`; sprawdzi to dopiero kryterium „brak stanów bez wyjścia”. Sprawdzacz oznacza taki przypadek uwagą, żeby nie zniknął.

### Wycinek

Model dla K-1 obejmuje tylko:

1. przepisy wyznaczające termin;
2. przepisy przedłużające, zawieszające lub przerywające ten termin;
3. przepisy wiążące skutek z jego upływem: wyszukiwanie zwrotów „po upływie”, „bezskuteczn”, „w terminie, o którym mowa”, „pozostawia się bez rozpatrzenia”, „uważa się”, oraz odesłań do artykułu z terminem;
4. przepis o stosowaniu przepisów ogólnych w ustawie (np. art. 15 ustawy o petycjach) i regułę otoczenia: do jakich czynności stosuje się KPA, PPSA albo KC.

Reguła wycinania jest zapisana w `formalizacja/README.md` i stosowana tak samo do obu ustaw. Założenie zamkniętego świata dotyczy wycinka, nie całej ustawy, i jest zapisane w modelu.

### Format modelu

Model to dane, nie kod. Każdy element ma pole `zrodlo` z adresem jednostki. Każde założenie wykładni ma identyfikator i jest powiązane z wynikami, które od niego zależą. Model zawiera tylko pojęcia ze schematu: stan, termin, przejście, warunek, otoczenie, założenie. Szkic:

```toml
akt = "DU/2014/1195"
stany = ["w_terminie", "przedluzona", "rozpatrzona", "pozostawiona"]
koncowe = ["rozpatrzona", "pozostawiona"]

[[termin]]
id = "T1"
zrodlo = "art. 10 ust. 1"
stan = "w_terminie"
podmiot = "podmiot_rozpatrujacy"
czynnosc = "rozpatrzenie"
dlugosc = "3 miesiace"
  [[termin.po_uplywie]]
  warunek = "okolicznosci_niezalezne"
  przejscie = "przedluzona"
  zrodlo = "art. 10 ust. 3"
  [[termin.po_uplywie]]
  warunek = "brak_okolicznosci_niezaleznych"   # przejście nieokreślone

[[termin]]
id = "T2"
zrodlo = "art. 10 ust. 3"
stan = "przedluzona"
dlugosc = "3 miesiace"
zawiadomienie = false

[[otoczenie]]
zrodlo = "art. 15"
tresc = "do petycji stosuje się odpowiednio KPA"
zalozenia = ["Z1", "Z2"]

[[zalozenie]]
id = "Z1"
tresc = "art. 36–37 KPA (zawiadomienie, ponaglenie) nie stosuje się do petycji, bo petycja nie jest sprawą administracyjną"
do_sprawdzenia = "orzecznictwo i komentarze do art. 15 ustawy o petycjach"

[[zalozenie]]
id = "Z2"
tresc = "na nierozpatrzenie petycji nie przysługuje skarga do sądu administracyjnego (art. 3 § 2 PPSA)"
do_sprawdzenia = "orzecznictwo WSA i NSA"
```

### Przypadki testowe

**DU/2014/1195, art. 10.** Oczekiwany wynik: T1 `naruszone` przy braku okoliczności niezależnych, T2 `naruszone`; oba przy założeniach Z1 i Z2. Bez Z1 (gdyby stosować art. 36–37 KPA) wynik zmienia się na `spełnione_przez_otoczenie`. To sprawdza, że wynik rzeczywiście zależy od założeń.

**DU/2018/1540.** Terminy przejrzane ręcznie 2026-12-11; oczekiwane wyniki do potwierdzenia przy budowie modelu:

| Przepis | Kto, co | Oczekiwany wynik K-1 | Rola w teście |
| --- | --- | --- | --- |
| art. 4 ust. 3–4 | najemca informuje o rozwiązaniu dotychczasowego najmu | `spełnione` (wstrzymanie wypłaty) | pozytywny |
| art. 12 ust. 3–4 | gmina uzupełnia wniosek do Banku | `spełnione` (pozostawienie bez rozpatrzenia) | pozytywny |
| art. 14 ust. 8 | organy przekazują informacje organowi właściwemu | `naruszone` albo `spełnione_przez_otoczenie` — do rozstrzygnięcia | kandydat, nieobecny w analizie AI |
| art. 15 ust. 2 | organ wydaje decyzję w sprawie dopłat | `spełnione_przez_otoczenie` (art. 36–37 KPA) | negatywny |
| art. 15 ust. 3 | jw. przy umowie zobowiązującej | `spełnione_przez_otoczenie` (art. 35 § 5 KPA) | negatywny, odrzucony w analizie AI |
| art. 16 ust. 1, 4–5 | najemca składa oświadczenia, wezwanie | `spełnione` z uwagą „stan bez wyjścia” | brzegowy, znalezisko Z2 analizy AI |
| art. 16 ust. 6 | organ weryfikuje oświadczenia | `spełnione_przez_otoczenie` dla decyzji (ust. 9 pkt 1–2); dla informacji (pkt 3) do rozstrzygnięcia | kandydat, nieobecny w analizie AI |
| art. 16 ust. 9b | decyzja zmieniająca po podwyżce czynszu | `spełnione_przez_otoczenie` (KPA) | negatywny |
| art. 17 ust. 1 | najemca informuje o utracie warunku | `spełnione` (art. 17 ust. 3) | pozytywny |
| art. 19 ust. 2, 4, 5 | gmina i Bank: wnioski i wypłaty | `nieustalone` (umowa gmina–Bank spoza korpusu) | test wyniku „nieustalone” |
| art. 22 ust. 1 | Bank informuje ministrów | `nieustalone` albo `naruszone` — do rozstrzygnięcia | obowiązek sprawozdawczy |

### Wpływ na dane

Brak. `dane/`, `lean/` i `analizy/` zostają bez zmian. Nowe pliki tylko w `formalizacja/`.

## 6. Critical Path

1. `formalizacja/README.md`: zasada weryfikacji, definicja K-1, reguła wycinka.
2. `formalizacja/schemat.md` i walidacja schematu w `sprawdz.py`.
3. Model DU/2014/1195 (art. 10, art. 13, art. 14, art. 15) i sprawdzacz K-1; wynik zgodny z oczekiwanym.
4. Model DU/2018/1540 według reguły wycinka; zapis czasu pracy i przypadków, których nie dało się zapisać.
5. Sprawdzacz na obu modelach, `wyniki/K1.md`, porównanie z analizą AI DU/2018/1540.
6. Testy (G4, G5).
7. Ocena wykonalności w sekcji 8 i decyzja o dalszym kroku.

Warunek ukończenia: G1–G7 zaliczone.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Zasada weryfikacji | żaden wynik ani dokument nie twierdzi, że ustawa lub jej część „jest poprawna”; dozwolone są tylko wyniki z listy w sekcji 5 | `test_sprawdz.py` (słownik wyników), lektura `wyniki/K1.md` | publikację |
| G2 | Model jako dane | modele walidują się schematem; brak pól spoza schematu; każdy element ma `zrodlo` | `sprawdz.py waliduj` | commit modelu |
| G3 | Jawne założenia | każdy wynik `naruszone` i `spełnione_przez_otoczenie` wymienia identyfikatory założeń, a każde założenie ma `do_sprawdzenia` | `sprawdz.py` | publikację |
| G4 | Przypadek pozytywny | art. 10 ustawy o petycjach: T1 i T2 `naruszone` ze świadkiem | test | publikację |
| G5 | Przypadki negatywne | art. 15 ust. 2 i 3 oraz art. 16 ust. 9b DU/2018/1540 nie są `naruszone`; usunięcie Z1 z modelu petycji zmienia wynik na `spełnione_przez_otoczenie` | test | publikację |
| G6 | Porównanie z analizą AI | dla DU/2018/1540 wypisane: co K-1 potwierdza, co odrzuca, co znalazł tylko K-1 i tylko analiza AI | `wyniki/K1.md` | publikację |
| G7 | Brak ingerencji | `dane/`, `lean/`, `analizy/` niezmienione | `git diff --stat` | commit |

## 8. Expected Outcome

- Działający sprawdzacz K-1 na dwóch ustawach z jawnymi założeniami.
- Pomiar wykonalności: czas budowy modelu na ustawę i na termin, odsetek terminów, których nie dało się zapisać w schemacie, liczba założeń na wynik.
- Odpowiedź, czy model jako dane wystarcza dla K-1 i czy Lean coś tu wnosi (oczekiwanie: dla K-1 nie).
- Decyzja o dalszym kroku: kolejne kryterium, generowanie modeli przez AI albo porzucenie podejścia.
- Wycofanie: usunięcie `formalizacja/` i wiersza w README; reszta repozytorium bez zmian.

## 9. Additional Information

### Rozważone narzędzia

| | Lean | Catala | DSL w Ruby | Model jako dane (rekomendacja) |
| --- | --- | --- | --- | --- |
| Na jakie pytanie odpowiada | czy kryterium zachodzi zawsze; dowód z kontrprzykładem | jaki jest skutek w danym przypadku | jw., przez wykonanie | czy model spełnia kryterium |
| Jak wykrywa naruszenie K-1 | twierdzenie `¬ K1` ze świadkiem | błąd „żadna reguła nie definiuje” w scenariuszu testowym | wykonanie scenariusza | sprawdzacz na wszystkich terminach |
| Czytelność dla prawnika | niska | wysoka (tekst przepisu obok kodu) | wysoka | wysoka |
| Koszt zapisu | wysoki | średni | niski | niski |
| Analiza bez wykonywania | tak | ograniczona | nie (język ogólny; nietrywialne własności programów są nierozstrzygalne) | tak |
| Kompilacja do innych narzędzi | — | do Pythona i OCamla | trudna | prosta (do Lean, SMT, raportu) |
| Zgodność z repozytorium (Python, biblioteka standardowa) | osobny projekt (`lean/`) | nie | nie (drugi język) | tak |

Wnioski:

- **Model jako dane** jest rdzeniem: tani w zapisie, czytelny, z jawnymi założeniami, łatwy do walidacji, a w przyszłości do generowania przez AI.
- **Lean** jako poziom dowodu ponad modelem, gdy kryterium wymaga tezy „zawsze” na dziedzinie nieskończonej (kwoty, daty), gdy kryteria zaczną na siebie wpływać, albo do udowodnienia, że sprawdzacz jest zgodny ze znaczeniem modelu. Model można wtedy kompilować do Lean, tak jak generator S004 kompiluje strukturę.
- **Catala** do ustaw obliczeniowych (dopłaty, świadczenia, podatki), np. wzoru z art. 10 DU/2018/1540 i testu, czy mniejsza nadwyżka dochodu nie daje niższej dopłaty niż większa (znalezisko Z1 analizy AI). Nie do kryteriów takich jak K-1.
- **DSL w Ruby** odrzucony jako miejsce modelu: model staje się kodem, którego nie da się analizować bez wykonania, i dochodzi drugi język. Dopuszczalny tylko jako nakładka generująca te same dane.
- Do przejrzenia przed rozbudową schematu: LegalRuleML, Blawx, Catala (jako wzorce pojęć).

### Nazewnictwo

- **kryterium poprawności** (w tekstach dla ludzi) i **własność** (w specyfikacji i kodzie) — stwierdzenie sprawdzane na modelu, np. K-1. Nie „zasada”, żeby nie mylić z rozporządzeniem „Zasady techniki prawodawczej”.
- **formalizm** — język zapisu modelu; **formalizator** — człowiek lub narzędzie przekładające ustawę na model; **normalizator** — krok sprowadzający tekst do postaci kanonicznej przed formalizacją.

### Dalsze kryteria (poza S009)

- brak stanów bez wyjścia (art. 16 ust. 5 DU/2018/1540);
- każdy obowiązek ma adresata, kontrolującego i skutek niewykonania;
- niesprzeczność nakazów i zakazów w tym samym stanie faktycznym;
- zupełność i rozłączność wyliczeń;
- monotoniczność skutku (Z1 DU/2018/1540);
- zgodność zbioru zdarzeń z innym aktem (rozwiązanie i wygaśnięcie umowy, art. 691 KC);
- pokrycie podmiotowe obowiązku.

### Otwarte pytania

- Czy art. 36–37 KPA stosuje się do petycji przez art. 15 ustawy o petycjach (Z1) i czy na nierozpatrzenie petycji przysługuje skarga do sądu administracyjnego (Z2). Rozstrzygnięcie wymaga źródeł spoza korpusu.
- Czy terminy w relacjach umownych (Bank–gmina) i obowiązki sprawozdawcze objąć K-1, czy wyłączyć z zakresu.
- Kto przegląda modele: bez przeglądu prawnika wynik jest, jak w S003, materiałem do oceny.
