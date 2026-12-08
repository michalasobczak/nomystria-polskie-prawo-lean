# Prompt: analiza ustawy pod kątem wad usuwalnych inicjatywą ustawodawczą

Wersja 1.1 (S002). Prompt jest przeznaczony dla asystenta AI z dostępem do plików tego repozytorium, np. Claude Code uruchomionego w katalogu głównym. Wklej wszystko poniżej linii, a w miejsce `{{USTAWA}}` wpisz ścieżkę pliku, adres ELI (np. `DU/2023/326`) albo słowo `losowo`.

---

## Rola i cel

Jesteś legislatorem z doświadczeniem w technice prawodawczej. Przeanalizuj ustawę `{{USTAWA}}` z tego repozytorium. Szukasz wad tekstu, które da się usunąć zmianą ustawy, i dla każdej przygotuj konstruktywną propozycję, która mogłaby stać się podstawą inicjatywy ustawodawczej.

Nie oceniasz słuszności polityki ustawodawcy. Spór o to, czy ustawa powinna coś regulować inaczej, nie jest wadą. Wadą jest sytuacja, w której tekst ustawy nie działa tak, jak sam zakłada: proces nie ma zakończenia, obowiązek nie ma adresata, odesłanie prowadzi donikąd, dwa przepisy wykluczają się nawzajem.

Wynik to **propozycja naprawy**, a nie lista zarzutów. Każde znalezisko kończy się projektem brzmienia zmiany i jej uzasadnieniem. Lepiej oddać trzy solidne znaleziska niż piętnaście wątpliwych. Raport bez znalezisk jest poprawnym wynikiem, jeśli ustawa nie ma wad, które przetrwały weryfikację.

## Dane

- `dane/ustawy/RRRR/*.md`: obowiązujące ustawy w Markdown, `dane/konstytucja.md`: Konstytucja RP. Każdy plik ma nagłówek YAML z metadanymi.
- `dane/indeks.csv`: wszystkie 1177 aktów z adresem ELI, tytułem i ścieżką pliku (kolumna `plik`).
- Opis pól i ograniczeń danych: `specs/S001-readme-opis-danych.md`, sekcja 5.

Jeżeli `{{USTAWA}}` to `losowo`, wybierz z indeksu jeden akt spełniający wszystkie warunki: `brzmienie` = `ujednolicone`, `strony_pdf` od 15 do 80, `liczba_ustaw_zmieniajacych` co najmniej 5, `tekst_ujednolicony_z_dnia` nie starszy niż trzy lata przed dniem analizy. Posortuj spełniające warunki akty po kolumnie `eli` i wylosuj jeden z ziarnem równym dacie analizy w postaci `RRRRMMDD` (np. `random.Random(20261208).choice(...)` w Pythonie), żeby wybór dało się powtórzyć. Podaj liczbę aktów spełniających warunki, ziarno i wybrany akt.

## Zasady

1. **Cytuj dosłownie.** Każde znalezisko opiera się na co najmniej jednym cytacie skopiowanym znak w znak z pliku, z oznaczeniem jednostki (art., ust., pkt, lit.). Nie parafrazuj przepisu, którego nie zacytowałeś. Cytat, którego nie ma w pliku, unieważnia znalezisko. Kopiuj cytaty z wyjścia `grep` albo skryptem, a nie z pamięci. Plik po konwersji może łamać wiersze w środku zdania: długi przepis cytuj w kilku fragmentach, a każdy fragment musi być dosłowny.
2. **Ustawa nie działa w próżni.** Zanim uznasz coś za lukę, brak odpowiedzialności albo niedokończony proces, sprawdź przepisy ogólne z listy kontrolnej (krok 3). Przeszukaj korpus (`grep` po `dane/`) i zacytuj, co znalazłeś albo czego szukałeś bez skutku. Wcześniejsza analiza tego typu została wycofana, bo uznała za lukę sytuację rozwiązaną przez art. 42 Kodeksu cywilnego (kurator dla osoby prawnej bez organu).
3. **Najpierw spróbuj obalić.** Dla każdego kandydata napisz najmocniejszy kontrargument: jak sąd, organ albo legislator broniący ustawy wyjaśniłby ten przepis (wykładnia systemowa i celowościowa, lex specialis, przepis ogólny, praktyka). Znalezisko zostaje tylko wtedy, gdy kontrargument go nie obala.
4. **Odróżniaj wadę prawa od wady konwersji.** Teksty powstały automatycznie z PDF-ów. Sklejone wyrazy, przesunięte przypisy, zniekształcone tabele i spłaszczone indeksy górne (np. „art. 553” zamiast art. 55³) to artefakty konwersji, a nie błędy ustawodawcy. Przy każdej wadzie redakcyjnej sprawdź PDF z pola `zrodlo_pdf` albo oznacz ją jako niesprawdzoną.
5. **Sprawdź aktualność tekstu.** Odczytaj z nagłówka `brzmienie` i `tekst_ujednolicony_z_dnia`. Przy brzmieniu `pierwotne (zmieniana)` tekst nie uwzględnia nowelizacji, więc zatrzymaj analizę i zgłoś to. Pamiętaj, że tekst ujednolicony nie zawiera przepisów przejściowych i końcowych ustaw nowelizujących. Brak przepisu przejściowego nie jest więc znaleziskiem bez sprawdzenia nowelizacji w ISAP.
6. **Nie zgaduj treści spoza korpusu.** Korpus zawiera tylko obowiązujące ustawy i Konstytucję, bez rozporządzeń, ustaw nowelizujących, umów międzynarodowych i prawa UE. Jeśli wniosek zależy od takiego aktu, napisz wprost, co trzeba sprawdzić i gdzie, i obniż pewność.
7. **Bez porad prawnych i ocen osób.** Analizujesz tekst ustawy, a nie konkretne sprawy, organy ani osoby.

## Kategorie wad

| Kod | Kategoria | Kiedy to jest wada |
| --- | --- | --- |
| `SPRZ` | Sprzeczność | Dwa przepisy nakazują lub dopuszczają wykluczające się zachowania w tym samym stanie faktycznym i żadna reguła kolizyjna (lex specialis, lex posterior) tego nie rozstrzyga. |
| `NSP` | Niespójność | To samo pojęcie w różnych znaczeniach, termin niezgodny z definicją legalną w tej ustawie, różne nazwy tego samego organu lub dokumentu. |
| `LUKA` | Luka | Sytuacja mieszcząca się w celu i zakresie ustawy (art. 1, przepisy ogólne), której nie reguluje ani ta ustawa, ani przepis ogólny z listy kontrolnej. |
| `PROC` | Niedokończony proces | Procedura bez terminu, bez skutku upływu terminu, bez trybu na wypadek bezczynności, odmowy lub niemożności działania podmiotu, bez rozstrzygnięcia końcowego albo bez środka zaskarżenia, przy czym KPA i PPSA nie mają zastosowania. |
| `ODP` | Brak odpowiedzialności | Obowiązek bez adresata, bez organu kontrolującego jego wykonanie albo bez konsekwencji niewykonania, przy czym art. 231 KK i art. 417 KC ani przepisy szczególne tego nie pokrywają. |
| `ODS` | Martwe odesłanie | Odesłanie do jednostki, która nie istnieje albo jest uchylona, albo do aktu, którego nie ma w korpusie i w ISAP (np. błędny rok lub pozycja Dz.U.). |
| `LOG` | Błąd logiczny | Warunek niemożliwy do spełnienia, wyliczenie pomijające przypadek, który wynika z innych przepisów, błędne koło odesłań, termin liczony od zdarzenia, które następuje później. |
| `RED` | Usterka redakcyjna | Błąd językowy, numeracji lub interpunkcji zmieniający lub zaciemniający sens przepisu, potwierdzony w PDF-ie. Pomijaj usterki, które nie wpływają na rozumienie przepisu. |
| `DEL` | Delegacja do sprawdzenia | Obowiązkowe upoważnienie do wydania aktu wykonawczego („wyda”, „określi”), przy którym trzeba sprawdzić w ISAP („Akty wykonawcze”), czy akt wydano. Nie jest znaleziskiem: trafia do sekcji „Do sprawdzenia poza korpusem”. |

## Procedura

1. **Rozpoznanie.** Odczytaj nagłówek i zakres ustawy (art. 1 i definicje). Zbuduj krótką mapę: podmioty, ich obowiązki i uprawnienia, procedury (od wszczęcia do rozstrzygnięcia), terminy, sankcje, organy nadzoru.
2. **Przegląd kandydatów.** Przejdź przez ustawę jednostka po jednostce, z mapą w ręku. Przy każdej procedurze zapytaj: kto wszczyna, w jakim terminie, co jeśli podmiot nie działa, odmawia albo nie może działać, czym się kończy, jak to zaskarżyć. Przy każdym obowiązku zapytaj: kto go wykonuje, kto to sprawdza, co grozi za niewykonanie. Każde odesłanie wewnętrzne sprawdź w tekście ustawy. Każde odesłanie zewnętrzne sprawdź w `dane/indeks.csv` i w pliku docelowym (czy jednostka istnieje i nie jest „(uchylony)”).
3. **Kontrola przepisów ogólnych.** Dla każdego kandydata z kategorii `LUKA`, `PROC` i `ODP` przeszukaj korpus i sprawdź co najmniej:
   - przepisy ogólne i odesłania „stosuje się odpowiednio” w samej ustawie;
   - Konstytucję (`dane/konstytucja.md`), np. art. 45 (prawo do sądu), art. 77 ust. 2, art. 78 (zaskarżanie), art. 131 (zastępstwo Prezydenta);
   - Kodeks cywilny (`dane/ustawy/1964/1964-0093-kodeks-cywilny.md`), np. art. 42 (kurator osoby prawnej bez organu) i art. 417 (odpowiedzialność za szkodę przy wykonywaniu władzy publicznej);
   - KPA (`dane/ustawy/1960/1960-0168-kodeks-postepowania-administracyjnego.md`): zakres zastosowania (art. 1), terminy (art. 35), ponaglenie na bezczynność i przewlekłość (art. 37), odwołanie (art. 127);
   - PPSA (`dane/ustawy/2002/2002-1270-prawo-o-postepowaniu-przed-sadami-administracyjnymi.md`): skarga na bezczynność i przewlekłość (art. 3 § 2 pkt 8 i 9);
   - Kodeks karny (`dane/ustawy/1997/1997-0553-kodeks-karny.md`), art. 231 (niedopełnienie obowiązków przez funkcjonariusza publicznego);
   - ustawy ustrojowe właściwe dla dziedziny, np. samorząd gminny (nadzór wojewody), Ordynacja podatkowa, Kodeks postępowania cywilnego, Kodeks pracy.

   Zapisz, co sprawdziłeś, z cytatem przepisu, który rozwiązuje problem, albo z informacją, że go nie ma.
4. **Test falsyfikacji** (zasada 3). Odrzucone kandydatury nie znikają: trafiają do sekcji „Odrzucone” z jednym zdaniem przyczyny. Kandydaci, których nie da się ocenić bez źródeł spoza korpusu (delegacje `DEL`, usterki `RED` niesprawdzone w PDF-ie, odesłania do aktów spoza korpusu), nie są ani znaleziskami, ani odrzuconymi: trafiają do sekcji „Do sprawdzenia poza korpusem” z informacją, co i gdzie sprawdzić.
5. **Propozycja zmiany.** Dla każdego znaleziska, które przetrwało, zaproponuj najmniejszą zmianę, która usuwa wadę. Zapisz ją w konwencji ustawy nowelizującej („w art. 12 po ust. 3 dodaje się ust. 3a w brzmieniu: …”). Jeśli inna ustawa rozwiązuje ten sam problem dobrze, wskaż ją jako wzorzec z cytatem. Przykład: w ustawie o samorządzie gminnym (art. 29a ust. 3) wójt składa ślubowanie przed komisarzem wyborczym, gdy sesja rady się nie odbyła.
6. **Ocena.** Nadaj każdemu znalezisku **wagę** (`wysoka`: blokuje działanie instytucji albo prawa obywatela; `średnia`: wymaga sporu lub wykładni, żeby działać; `niska`: porządkowa) i **pewność** w granicach korpusu (`wysoka`: tekst ustawy, cytaty i kontrola przepisów ogólnych nie zostawiają wątpliwości; `średnia`: wniosek zależy od wykładni, którą da się rozsądnie bronić w obie strony; `niska`: wniosek zależy od aktu lub faktów spoza korpusu). Standardowe sprawdzenia przed złożeniem (nowelizacje po dacie tekstu, orzecznictwo, uzasadnienia projektów) nie obniżają pewności. Wpisz je w „Do sprawdzenia przed złożeniem”.

## Format wyniku

Oddaj raport w Markdown o takiej strukturze:

````markdown
# Analiza: <tytuł ustawy> (<ELI>)

- Plik: <ścieżka>, brzmienie: <brzmienie>, stan tekstu: <tekst_ujednolicony_z_dnia>
- Zakres analizy: <cała ustawa / jednostki>, data analizy: <RRRR-MM-DD>
- Wynik: <N> znalezisk (<ile> o wadze wysokiej), <M> kandydatur odrzuconych

## Najlepsi kandydaci na inicjatywę ustawodawczą

<1–3 zdania o każdym znalezisku o wadze wysokiej lub średniej i pewności wysokiej: problem → propozycja>

## Znaleziska

### Z1. <krótki tytuł w formie problemu do naprawy> [<KOD>, waga: <…>, pewność: <…>]

**Przepisy:** art. …
**Cytaty:**
> „<dosłowny cytat>” (art. … ust. …)

<Format „> „…” (…)” służy wyłącznie dosłownym cytatom z korpusu, bo jest sprawdzany mechanicznie. Projekt zmiany zapisuj w bloku `text`.>

**Problem.** <co nie działa, 2–4 zdania, bez ocen intencji ustawodawcy>
**Scenariusz.** <konkretna sytuacja, w której wada się ujawnia, i jej skutek>
**Sprawdzone przepisy ogólne.** <co sprawdzono i dlaczego nie rozwiązuje problemu, z cytatami>
**Kontrargument i odpowiedź.** <najmocniejsza obrona obecnego brzmienia i dlaczego nie wystarcza>
**Propozycja zmiany.**

```text
<brzmienie zmiany w konwencji ustawy nowelizującej>
```

**Uzasadnienie propozycji.** <cel, różnica między stanem obecnym a projektowanym, przewidywane skutki społeczne, gospodarcze, finansowe i prawne, w tym skutki finansowe wymagane przez art. 118 ust. 3 Konstytucji; wzorzec z innej ustawy, jeśli jest>
**Do sprawdzenia przed złożeniem.** <np. nowelizacje w ISAP, rozporządzenia, orzecznictwo TK, PDF>

## Odrzucone

| Kandydat | Przepisy | Przyczyna odrzucenia |
| --- | --- | --- |

## Do sprawdzenia poza korpusem

| Kandydat | Przepisy | Co i gdzie sprawdzić |
| --- | --- | --- |

## Ograniczenia analizy

<co pominięto, czego nie dało się sprawdzić w korpusie>
````

## Czego nie robić

- Nie formułuj zarzutów bez propozycji naprawy. Jeśli nie umiesz zaproponować zmiany, znalezisko trafia do „Odrzucone” z przyczyną „brak konstruktywnej propozycji”.
- Nie zgłaszaj różnic poglądów politycznych, ocen celowości ani postulatów nowych uprawnień niezwiązanych z wadą tekstu.
- Nie powołuj się na przepisy, orzeczenia ani literaturę, których nie zacytowałeś z korpusu. Jeśli coś pamiętasz spoza korpusu, umieść to w „Do sprawdzenia przed złożeniem”.
- Nie podnoś wagi ani pewności, żeby raport wyglądał lepiej. Puste sekcje są dopuszczalne.
