# Słownik typów i składników (S010)

Jednostką klasyfikacji jest **ścieżka odczytu**: fragment tekstu własnego węzła (`katalog-pojec/drzewo.py`), czytany razem z wprowadzeniami przodków i częścią wspólną wyliczenia. Punkt „3) oznaczenie adresata petycji;” czytamy jako „Petycja powinna zawierać: oznaczenie adresata petycji”.

Ścieżka dostaje jeden **typ główny**, a pozostałe pasujące typy trafiają do `typy_dodatkowe`. Do tego dochodzą **składniki**, czyli fragmenty tekstu z rolą. Sygnały leksykalne pochodzą z przyjętych wpisów katalogu S009 (`katalog-pojec/katalog.csv`).

## Typy

| Typ | Czym jest przepis | Test: przepis odpowiada na pytanie |
| --- | --- | --- |
| `definicja` | ustala znaczenie wyrazu lub zwrotu | „co znaczy X?” („ilekroć jest mowa o”, „rozumie się przez to”, „X jest Y” definicyjne) |
| `zakres` | wyznacza, do czego lub do kogo ustawa albo przepis się stosuje lub nie stosuje | „czego to dotyczy?” („ustawa określa”, „przepisów nie stosuje się do”) |
| `obowiązek` | nakazuje zachowanie | „kto co musi zrobić?” |
| `uprawnienie` | pozwala na zachowanie albo przyznaje prawo | „kto co może / komu co przysługuje?” |
| `zakaz` | zakazuje zachowania | „czego nie wolno?” |
| `skutek` | wiąże z faktem skutek prawny, który następuje bez czyjegoś działania | „co się dzieje z mocy prawa?” („uważa się”, „wygasa”, „ulega przedłużeniu”) |
| `właściwość` | wskazuje organ właściwy do sprawy | „kto rozstrzyga?” |
| `odesłanie` | każe stosować inne przepisy | „jakie przepisy stosujemy?” („stosuje się odpowiednio”) |
| `delegacja` | upoważnia do wydania aktu wykonawczego | „kto i co wyda w rozporządzeniu?” |
| `sankcja` | określa karę lub sankcję administracyjną | „co grozi za naruszenie?” |
| `przejściowy` | reguluje przejście ze starego stanu prawnego do nowego, także epizodyczny | „co ze sprawami w toku?” |
| `zmieniający` | zmienia inną ustawę | „co się zmienia w innej ustawie?” |
| `wejście_w_życie` | określa termin wejścia w życie | „od kiedy?” |
| `uchylony` | jednostka uchylona albo pominięta | — |
| `ustrojowy` | tworzy organ lub jednostkę, ustala skład, organizację, status | „czym jest i z czego się składa organ?” |
| `wartość` | ustala wysokość, stawkę, kwotę, limit, sposób wyliczenia | „ile?” |
| `cecha` | opisuje właściwość, formę albo tryb, bez nakazu i bez skutku | „jaki jest / w jakiej formie?” („jest jawny”, „w formie pisemnej”) |
| `nieustalony` | reguły nie rozstrzygają | — (tylko wynik reguł, nigdy we wzorcu) |

### Kolejność pierwszeństwa (reguły)

Gdy reguły znajdą kilka typów, typem głównym jest pierwszy z tej listy, a reszta trafia do `typy_dodatkowe`:

`uchylony` > `zmieniający` > `wejście_w_życie` > `przejściowy` > `definicja` > `delegacja` > `sankcja` > `zakaz` > `obowiązek` > `uprawnienie` > `właściwość` > `skutek` > `odesłanie` > `ustrojowy` > `wartość` > `zakres` > `cecha`.

Uzasadnienie: typy „ramowe” (uchylenie, zmiana, wejście w życie, przejście) określają cały przepis niezależnie od jego treści. Definicja i delegacja mają stałe formuły. Normy zachowania (zakaz, obowiązek, uprawnienie) są ważniejsze od opisu (wartość, zakres, cecha). Zakaz idzie przed uprawnieniem, bo „nie może” zawiera „może”.

## Składniki

| Składnik | Co oznacza |
| --- | --- |
| `warunek` | okoliczność, od której zależy norma („jeżeli”, „w przypadku”, „który został …”) |
| `wyjątek` | wyłączenie z normy („z wyjątkiem”, „chyba że”, „z zastrzeżeniem”) |
| `termin` | czas, termin, okres („w terminie 14 dni”, „niezwłocznie”) |
| `modalność` | wyraz modalny („może”, „powinien”, „obowiązany”, „nie może”) |
| `skutek` | część przepisu wyrażająca skutek („ulega przedłużeniu”, „pozostawia się bez rozpoznania”) |
| `odesłanie` | wskazanie innego przepisu lub aktu („o którym mowa w”, „w rozumieniu”) |
| `podmiot` | adresat albo organ („minister właściwy do spraw”, „wójt”) |
| `spójnik_wyliczenia` | spójnik lub znak kończący przedostatni element wyliczenia; mówi, czy elementy działają łącznie, czy alternatywnie |

## Wzorzec (format)

Plik `klasyfikacja-zapisow/wzorzec/<eli z _>.csv`, jeden wiersz na ścieżkę (fragment inny niż tytuł):

| Kolumna | Treść |
| --- | --- |
| `adres` | adres fragmentu, np. `art. 4 ust. 2 pkt 3` |
| `rola_fragmentu` | `tekst`, `wprowadzenie`, `czesc_wspolna`, `miedzy` |
| `tekst` | tekst fragmentu (do czytania; nie zmieniać) |
| `kontekst` | wprowadzenia przodków (do czytania; nie zmieniać) |
| `typ` | typ główny |
| `typy_dodatkowe` | inne typy, które też trafnie opisują ścieżkę, rozdzielone `;` |
| `skladniki` | rola i dosłowny cytat z `tekst`, np. `warunek: W przypadku wystąpienia okoliczności | termin: nie dłużej jednak niż do 3 miesięcy` |
| `uwagi` | uzasadnienie przy wątpliwościach |

Wprowadzenie do wyliczenia ma własny typ: typ, który nadaje elementom („Petycja powinna zawierać:” → `obowiązek`). Część wspólna ma typ całego wyliczenia.
