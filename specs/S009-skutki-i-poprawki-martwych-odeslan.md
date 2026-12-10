# S009 — skutki praktyczne i projekty poprawek potwierdzonych martwych odesłań

- **Status:** dostarczona
- **Data:** 2026-12-10
- **Powiązane:** S004 (wskazania potoku i Lean), S006 (przegląd Claude), S007 (weryfikacja GPT)

## 1. TL;DR

Dla 208 martwych odesłań w przepisach merytorycznych, potwierdzonych w S006 i S007 (107 ustaw), Claude Opus 5.5 ocenił skutek praktyczny i przygotował 154 projekty poprawek z dowodem z nowelizacji: dwie luki wymagają decyzji ustawodawcy, w 175 pozycjach przepis działa dzięki wykładni, 11 nie ma przedmiotu, a 20 odesłań do uchylonych przepisów nadal działa (dla 5 pozycji wynikających z wyroków Trybunału Konstytucyjnego oceniono skutek bez projektowania brzmienia nowelizacji). Cel każdego ze 105 projektów spoza wcześniejszej próby i przeglądu ustaliły od nowa osobne sesje bez wglądu w projekt; 22 ze 105 celów były błędne albo niepełne (Wilson 95%: 14,3–29,7%) i wszystkie poprawiono po sprawdzeniu w tekście nowelizacji (4 projekty po wyrokach TK wycofano; wśród pozostałych 154 projektów cel 127 sprawdzono ślepo). Wyniki nie były sprawdzane przez prawnika.

## 2. Abstract

README w sekcji „Co dalej?” wskazuje jako pierwszy krok ocenę potwierdzonych odesłań: ustalić ich skutki praktyczne i przygotować poprawki tam, gdzie są potrzebne. S007 zostawiła 208 pozycji z kategorii merytorycznej S006 jako materiał do takiej oceny, z zastrzeżeniem, że nie jest to lista 208 udowodnionych wad.

Każda pozycja dostaje skutek z czterostopniowej skali, uzasadnienie z cytatem z przepisu źródłowego, a gdy zmiana ma sens: projekt brzmienia nowelizacji („w art. X w ust. Y wyrazy „…” zastępuje się wyrazami „…””), wskazanie zamierzonego celu odesłania i dowód (np. nowelizacja, która przeniosła treść). Projekt obejmuje cały przepis, a nie tylko zgłoszone odesłanie: jeśli w tej samej jednostce są inne martwe odesłania, poprawka usuwa także je. Projekty są pogrupowane według ustaw, z nagłówkiem „W ustawie z dnia … (Dz. U. …)”.

Źródła: teksty w `dane/`, API ELI (PDF nowelizacji i tekstów jednolitych) i Dziennik Ustaw. ISAP i RCL nie były odpytywane.

## 3. Objective

- **Cele:** skutek praktyczny dla każdej z 208 pozycji; projekt poprawki dla pozycji, które jej wymagają; dla każdego projektu dowód z nowelizacji, która uchyliła albo przeniosła cel; kontrola cytatów, wyrazów zastępowanych, uchylanych jednostek i dowodów w każdym projekcie; ślepa próba niezależnej oceny skutków i celów.
- **Poza zakresem:** 307 pozycji z kategorii „bez skutku” S006, 7 pozycji z korektą adresu i 12 868 odesłań wątpliwych (z wyjątkiem tych, które leżą w tej samej jednostce co poprawiany przepis); projekty brzmienia nowelizacji dla 5 pozycji z art. 4a ustawy o planowaniu rodziny (DU/1993/78), gdzie utrata mocy wynika z wyroków Trybunału Konstytucyjnego; aktualizacja korpusu do stanu bieżącego; opinia prawna; zmiany w `dane/`, w Lean i w narzędziach S004–S007.
- **Kryteria sukcesu:** G1–G10 z sekcji 7.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `lean/wyniki/s009/werdykty.jsonl` | 208 ocen: skutek, uzasadnienie, cytat z przepisu, projekt poprawki, cel, dowód | utworzony |
| `lean/wyniki/s009/zestaw_skutkow.py` | kontrole G1–G4 i G8 oraz generator zestawienia (biblioteka standardowa, bez sieci; korzysta z `narzedzia/przeglad_odeslan.py`) | utworzony |
| `lean/wyniki/s009/skutki.json` | zestawienie z podsumowaniem i nagłówkami aktów | wygenerowany |
| `lean/wyniki/s009/skutki.md` | raport: luki, poprawki porządkowe według ustaw, pozycje bez poprawki | wygenerowany |
| `lean/wyniki/s009/proba-slepa.json` | 30 pozycji próby ślepej skutków: ocena niezależna, ocena S009 przed rozstrzygnięciem, zgodność | utworzony |
| `lean/wyniki/s009/proba-celow.json` | 30 projektów próby ślepej celów: cel ustalony niezależnie w ELI, zgodność z projektem | utworzony |
| `lean/wyniki/s009/sprawdzenie-celow.json` | pełne ślepe sprawdzenie celów 105 projektów spoza obu prób: cel ustalony niezależnie, projekt przed i po rozstrzygnięciu, wynik i rozstrzygnięcie | utworzony |
| `README.md`, `CHANGELOG.md` | wiersz tabeli specyfikacji, wpis | zmienione |
| `dane/`, `lean/` poza `s009/`, `narzedzia/` | materiał wejściowy | bez zmian |

## 5. Functional Domain Changes

### Skala skutków

| Skutek | Kiedy | Poprawka |
| --- | --- | --- |
| `luka` | przepisu (albo jego istotnej części) nie da się zastosować zgodnie z celem; z ustawy nie wynika, czego dotyczy odesłanie, a wybór następcy należy do ustawodawcy | konieczna |
| `wykladnia` | przepis działa: martwy element jest zbędny (uchylony element wyliczenia, skraj przedziału, zastrzeżenie bez treści) albo cel da się ustalić wykładnią (przeniesiona treść, zmieniona numeracja, następca wskazany w nowelizacji) | porządkowa |
| `bezprzedmiotowy` | cały przepis albo wyodrębniona jednostka (ust., pkt, lit., artykuł) dotyczy wyłącznie martwego celu | porządkowa: uchylenie |
| `bez_poprawki` | odesłanie do uchylonego przepisu jest potrzebne (sprawy zamknięte, orzeczenia wydane pod dawnym przepisem, przepis przejściowy z przepisami dotychczasowymi); nowelizacja nie zmieni stanu prawnego | brak |

Przy wątpliwości między `luka` a `wykladnia` rozstrzyga pytanie, czy organ stosujący przepis jutro ustali jego zakres bez zgadywania. Przepisy uśpione (np. stosowane dopiero w kolejnym stanie epidemii) ocenia się tak, jakby stan ogłoszono.

### Metoda

1. Kontekst każdej pozycji z korpusu: przepis źródłowy, cel, przypisy, ocena S006 i wynik S007.
2. Próba 20 pierwszych pozycji przed resztą; na niej ustalono skalę, format projektu i reguły dowodu.
3. Dla każdego projektu: nowelizacja, która uchyliła albo zmieniła cel, odnaleziona w aktach zmieniających z API ELI (`references`), tekst jej przepisu (PDF przez `pdftotext` albo HTML) i sprawdzenie, czy ten sam przepis nowelizacji przeniósł treść gdzie indziej („uchyla się pkt 6” obok „pkt 1 otrzymuje brzmienie”); do tego teksty jednolite i przypisy w korpusie.
4. Dla każdego projektu: inne wskazania S004 (pewne i wątpliwe) w tej samej jednostce albo artykule. Przedział z uchylonym elementem w środku („art. 13–18”) zostaje bez zmian; samodzielne martwe odesłanie trafia do tego samego projektu.
5. Kontrola mechaniczna każdej pozycji (G2–G4), potem zestawienie.
6. Ślepa próba 30 pozycji i przegląd całości w osobnej sesji bez dostępu do wniosków S009; każda uwaga sprawdzona w źródle przed naniesieniem. Drugi przegląd, który znał projekty S009, sprawdził cele 28 projektów: 24 porządkowych wylosowanych z ziarnem 777 i 4 koniecznych („przegląd z ziarnem 777”).
7. Kontrola mechaniczna dowodów (G8) i ślepa próba 30 celów (G9): osobna sesja ustala cel w ELI sama, bez projektu S009.
8. Pełne ślepe sprawdzenie celów (G10): każdy projekt spoza obu prób oceniły osobne sesje na rozłącznych listach, z tymi samymi danymi wejściowymi co w G9. Każdą rozbieżność rozstrzygnięto w tekście nowelizacji; żadnej z dwóch wersji nie przyjmowano z góry. Do tego przegląd wszystkich projektów pod kątem dwóch projektów na tych samych wyrazach i przedziałów skróconych z pominięciem żywej jednostki literowej.

Przykłady rozstrzygnięć, które zmieniają ocenę względem prostego „cel uchylony = poprawka”:

- Art. 35a–35c ustawy o systemie monitorowania jakości paliw odsyłają do uchylonego art. 30b, ale ustawa z dnia 21 lutego 2025 r. (Dz. U. poz. 303) w art. 18 stanowi: „Obowiązek, o którym mowa w art. 30b ust. 1 i 2 ustawy zmienianej w art. 4, wykonuje się po raz ostatni za rok 2024.”, a w art. 19 każe stosować przepisy dotychczasowe do naruszeń do 31 grudnia 2024 r. Siedem pozycji: `bez_poprawki`.
- Art. 16a ustawy o świadczeniach rodzinnych (specjalny zasiłek opiekuńczy) uchyliła ustawa z dnia 7 lipca 2023 r. o świadczeniu wspierającym (Dz. U. poz. 1429, art. 43 pkt 3), która w art. 63 zachowała prawo nabyte do 31 grudnia 2023 r. na dawnych zasadach. Trzy odesłania do art. 16a (ustawy o spółdzielniach socjalnych i o ekonomii społecznej): `bez_poprawki`.
- Rejestr sprawców przestępstw na tle seksualnym gromadzi dane według kwalifikacji „przyjętej w orzeczeniu”. Skreślenie uchylonego art. 197 § 3 pkt 2 KK wyłączyłoby z rejestru osoby skazane pod tym przepisem: `bez_poprawki`. Z tego samego powodu zostaje odesłanie do uchylonych art. 56a i art. 60 ustawy o giełdach towarowych w katalogu przestępstw ustawy o niekaralności osób zatrudnianych w sektorze finansowym.
- Art. 18 ust. 2 pkt 1 lit. e ustawy z dnia 7 lipca 2023 r. o przygotowaniu i realizacji inwestycji w zakresie Krajowego Centrum Przetwarzania Danych (dalej: ustawa o inwestycjach w zakresie KCPD) odsyła do uchylonego jednolitego wykazu infrastruktury krytycznej. Ustawa z dnia 29 maja 2026 r. (Dz. U. poz. 815) w art. 25 zastąpiła identyczne odesłanie w art. 19 ust. 2 pkt 5 tej samej ustawy odesłaniem do wykazu z art. 6r ust. 1 ustawy o zarządzaniu kryzysowym, a lit. e pominęła. Następca wynika z nowelizacji: `wykladnia`.

### Wynik

| Skutek | Pozycji | Ustaw |
| --- | ---: | ---: |
| `luka` | **2** | 2 |
| `wykladnia` | **175** | 93 |
| `bezprzedmiotowy` | **11** | 7 |
| `bez_poprawki` | **20** | 12 |
| razem | **208** | **107** |

Projekty poprawek po scaleniu powtórzeń (ta sama zmiana w tym samym akcie, np. jedno odesłanie wykryte dla kilku celów): **154**, w tym 2 konieczne. Dla 5 pozycji z art. 4a ustawy o planowaniu rodziny (DU/1993/78: e0044995, e0044997, e0044999, e0045001, e0045003), gdzie cel utracił moc wyrokiem Trybunału Konstytucyjnego, podano ocenę skutku i dowód bez projektu brzmienia nowelizacji. Przy jednej pozycji (e0194904, następca w ustawie o zawodzie ratownika medycznego) cel poprawki ma oznaczenie „do potwierdzenia”.

### Luki

| ID | Przepis | Martwy cel | Projekt i dowód |
| --- | --- | --- | --- |
| e0073264 | Prawo o ruchu drogowym, art. 131 ust. 2 pkt 2 | art. 130 ust. 1 tej ustawy | wybór ustawodawcy: art. 98 ust. 1 ustawy o kierujących pojazdami (projekt), przejściowo art. 17 ust. 1 ustawy z dnia 2 grudnia 2021 r. (Dz. U. poz. 2328) albo uchylenie pkt 2; uchylenie: Dz. U. z 2011 r. Nr 30, poz. 151, art. 125 pkt 13 |
| e0297252 | ustawa o zawodzie fizjoterapeuty, art. 54 ust. 13 zdanie drugie | art. 16 ust. 11 pkt 1 i ust. 12 tej ustawy | wybór ustawodawcy: art. 52 ust. 5 pkt 1 i ust. 6 (projekt); uchylenie: Dz. U. z 2022 r. poz. 1733, art. 6 pkt 3; dawne brzmienie: t.j. Dz. U. z 2022 r. poz. 168 |

Obie luki są rozstrzygnięte na tyle, na ile pozwalają teksty z ELI: w obu przypadkach nowelizacja nie wskazuje następcy, a wybór należy do ustawodawcy. Projekt w każdej z nich to jeden z wariantów, nie ustalony cel.

Upoważnienie dla Ministra Obrony Narodowej wyznacza zakres rozporządzenia przez „sprawy, o których mowa w art. 130 ust. 1”, czyli prowadzenie przez Policję ewidencji kierowców naruszających przepisy ruchu drogowego. Cały art. 130 jest uchylony. Do dnia wdrożenia rozwiązań technicznych ewidencję prowadzi Policja na podstawie przepisu przejściowego, a potem dane o naruszeniach trafiają do centralnej ewidencji kierowców. Rozporządzenie Ministra Obrony Narodowej z 2021 r. (Dz. U. poz. 517) wydano tylko na podstawie pkt 1. Poprzedzające je rozporządzenie z 2004 r. (Dz. U. Nr 40, poz. 364) regulowało także współdziałanie w prowadzeniu ewidencji. Od 2021 r. pkt 2 nie ma więc aktu wykonawczego.

Zdanie drugie art. 54 ust. 13 ustawy o zawodzie fizjoterapeuty przyznaje przedstawicielowi wojewody, który nadzoruje zdalny egzamin specjalizacyjny (PESFZ), wynagrodzenie na zasadach z art. 16 ust. 11 pkt 1 i ust. 12. Te przepisy uchylono w 2022 r. razem z całym Państwowym Egzaminem Fizjoterapeutycznym, bez następcy; ta sama nowelizacja nie zmieniła art. 54. Przedstawiciel wojewody nie jest członkiem Zespołu Egzaminacyjnego i nie występuje w ustawie poza art. 54 ust. 13, więc art. 52 ust. 5 i 6 go nie obejmuje; bez nowelizacji nie ma podstawy wypłaty. Art. 52 ust. 5 pkt 1 i ust. 6 mają to samo brzmienie co dawne przepisy, ale objęcie nimi przedstawiciela wojewody należy do ustawodawcy. Tę lukę wskazała ślepa próba celów (G9); pierwsza wersja projektu skreślała zdanie.

Pierwotnie luk było osiem. Pierwszy przegląd w osobnej sesji przeniósł trzy do `wykladnia`, bo cel da się ustalić: e0026012 (art. 526 KC → art. 55⁴ KC, ta sama nowelizacja z Dz. U. z 2003 r. poz. 408), e0239973 (art. 37 ust. 4a ustawy o działalności leczniczej dotyczył Krajowego Ośrodka Zapobiegania Zachowaniom Dyssocjalnym; Dz. U. z 2014 r. poz. 24, art. 52 pkt 1) i e0427630 (wykaz z art. 6r ust. 1, opisany wyżej). Przegląd dowodów (niżej) zmienił cztery kolejne:

- e0013227 (art. 36a pkt 3 ustawy o narodowym zasobie archiwalnym): nowelizacja, która uchyliła art. 16 ust. 1, dodała art. 16a, którego ust. 4 wylicza cele korzystania z materiałów archiwalnych (Dz. U. z 2016 r. poz. 352, art. 26 pkt 1 lit. a i pkt 2); `wykladnia`, projekt wskazuje art. 16a ust. 4.
- e0013238 (art. 40 ust. 2 tej ustawy): nowe brzmienie art. 43 ustawy o instytutach badawczych (Dz. U. z 2018 r. poz. 1669, art. 126 pkt 18) zmieniło numerację, a cel da się ustalić; `wykladnia`, projekt „art. 43 ust. 1–5”.
- e0384451 i e0384452 (art. 15zo pkt 1 ustawy o COVID-19): tę samą kompetencję w stanie epidemii daje dziś art. 257a pkt 1 i 2 ustawy o finansach publicznych, dodany przez art. 12 ustawy z dnia 21 listopada 2024 r. (Dz. U. poz. 1717); `bezprzedmiotowy`, projekt uchyla pkt 1.

### Dowody projektów

W pierwszej wersji 168 ze 191 projektów miało dowód tylko w postaci statusu celu w tekście ujednoliconym; nikt nie czytał nowelizacji, która cel uchyliła. Dla każdego z nich odczytano teraz przepis tej nowelizacji. Wynik:

- w 19 pozycjach nowelizacja przeniosła treść, a projekt jej nie wskazywał; projekt zmieniono, np. art. 64 ust. 3 pkt 3 → art. 64 ust. 2 pkt 1b ustawy o bezpieczeństwie żywności i żywienia (Dz. U. z 2011 r. poz. 622, art. 79 pkt 1 lit. a i b), art. 13 ust. 2 pkt 2 lit. a → art. 13 ust. 5 pkt 3 ustawy o informatyzacji (Dz. U. z 2025 r. poz. 1158, art. 1 pkt 11 lit. b i e), art. 3 ust. 1 pkt 7 → art. 3a ust. 1 ustawy o prawach konsumenta;
- w 21 pozycjach następca był już w projekcie, a dowód to teraz potwierdza;
- w 8 pozycjach cel nigdy nie istniał: adres w przepisie źródłowym był błędny od ogłoszenia. Przykład: art. 4 ustawy o inwestycjach w zakresie budowy portów zewnętrznych ma ust. 1–3, a art. 22 ust. 1 odsyła do „art. 4 ust. 3 i 4”, art. 29 ust. 7 zaś do „art. 4 ust. 4”. Ten sam stan jest w rządowym projekcie (druk sejmowy nr 3605 VIII kadencji). Oba odesłania mają sens tylko w numeracji przesuniętej o jeden: dawny ust. 3 to dzisiejszy ust. 2 (organ wyższego stopnia), dawny ust. 4 to ust. 3 (zawiadomienie). Art. 22 leży w rozdziale bez własnego przepisu o organie wyższego stopnia, a uzasadnienie projektu mówi o odesłaniu „w zakresie kompetencji i trybu wydawania decyzji”. Numeracja przesunęła się więc przed wniesieniem projektu, a projekty wskazują „art. 4 ust. 2 i 3” oraz „art. 4 ust. 3”;
- w e0260719 dawna lit. e definicji przesyłki kurierskiej (pokwitowanie odbioru) zniknęła z art. 3 pkt 19 Prawa pocztowego (Dz. U. z 2022 r. poz. 2042, art. 1 pkt 1 lit. b). Ta sama nowelizacja (lit. a) uczyniła każdą paczkę pocztową przesyłką rejestrowaną, a przesyłkę rejestrowaną doręcza się „za pokwitowaniem odbioru” (art. 3 pkt 23). Obowiązek, który art. 37 ust. 4b zawiesza, istnieje więc pod innym adresem: `wykladnia`, projekt wskazuje art. 3 pkt 23;
- pozostałe dowody wskazują przepis uchylający („uchyla się …”, „skreśla się …”) albo utratę mocy z mocy ustawy lub wyroku Trybunału Konstytucyjnego.

Przegląd dowodów zmienił skutek 7 pozycji i projekt 24 (w tym 5 pozycji w art. 38f ustawy o wspieraniu rodziny i systemie pieczy zastępczej: projekty pomijały punkty art. 38e dodane przez tę samą nowelizację w miejsce uchylonych, np. pkt 12 w miejsce dawnego pkt 10 w ust. 4).

### Próba ślepa

Osobna sesja Claude Opus 5.5 dostała 30 pozycji wylosowanych z ziarnem 20261210: przepis źródłowy, odesłanie, cel, uzasadnienie martwości z S006, tekst przepisu i definicje skali, bez ocen S009. Zgodność skutku: **26 z 30** (Wilson 95%: 70,3–94,7%), kappa Cohena **0,56**. Rozbieżności:

| ID | S009 | Ocena niezależna | Rozstrzygnięcie |
| --- | --- | --- | --- |
| e0355858 | `wykladnia` | `bez_poprawki` | przyjęta ocena niezależna (dawne skazania); zmiana także w e0355866, to samo odesłanie |
| e0384451, e0384452 | `luka` | `bezprzedmiotowy` | po przeglądzie dowodów `bezprzedmiotowy`: kompetencję daje dziś art. 257a pkt 1 i 2 ustawy o finansach publicznych |
| e0185762 | `wykladnia` | `bezprzedmiotowy` | po przeglądzie `bez_poprawki` (żadna z pierwotnych ocen): art. 63 ustawy o świadczeniu wspierającym zachowuje nabyte prawo do zasiłku |

Wynikiem bramki jest zgodność przed rozstrzygnięciem. Wobec obecnych ocen zgodność wynosi 29 z 30 (kappa 0,90; liczy ją skrypt do `skutki.json`), ale to ocena po rozstrzygnięciach, nie miara niezależna. Próba ma dwa ograniczenia: obie oceny pochodzą z tego samego modelu, a w swojej trzydziestce ocena niezależna nie wskazała żadnej luki, więc próba nie potwierdza kategorii luk. Pełne oceny: `lean/wyniki/s009/proba-slepa.json`.

### Pełne sprawdzenie celów

Każdy ze 105 projektów spoza ślepej próby celów (G9) i przeglądu z ziarnem 777 oceniły osobne sesje Claude Opus 5.5 na rozłącznych listach, z tymi samymi danymi wejściowymi co w G9: przepis, martwe odesłanie, `dane/` i API ELI, bez projektu, celu i dowodu S009. Z 163 projektów sprzed tej rundy ślepo sprawdzono więc 135 (105 tutaj, 30 w G9); pozostałe 28 sprawdził wcześniej przegląd, który znał projekt. Cztery projekty dla art. 4a DU/1993/78 (P012–P015, wszystkie zgodne) wycofano później z S009 jako wykraczające poza porządek redakcyjny (utrata mocy wyrokami TK); wśród pozostałych 154 projektów ślepo sprawdzono 127 (98 w `sprawdzenie-celow.json` oraz 30 w G9, przy czym jeden z nich po scaleniu pokrywa się z G9; bez wycofanych: 79 ze 101 zgodnych, Wilson 95%: 69,2–85,2%).

Cel bez rozbieżności: **83 ze 105** (Wilson 95%: 70,3–85,7%). Wszystkie 22 rozbieżności rozstrzygnięto w tekście nowelizacji. W żadnej sprawdzenie nie utrzymało projektu S009; nie zawsze też przyjęto wersję oceniającego (P023, P038, P077). Błędy powtarzają się w kilku wzorach:

- skreślenie, choć ta sama nowelizacja przeniosła treść (P002, P003, P022, P024, P025, P045, P082, P102);
- skreślenie albo przekierowanie, które zmieniało zakres przepisu: obowiązek, ochrona albo wygasły przepis przejściowy (P023, P027, P032, P038, P077, P095);
- zła numeracja albo zakres: przedział gubiący żywy ust. 5a (P040), całe odesłanie przesunięte po nowym brzmieniu artykułu (P072), omyłka „281” zamiast „261” od dnia uchwalenia (P105);
- projekt niejednoznaczny albo psujący sąsiednie odesłanie (P039; P073 i P074, gdzie „tej ustawy” wskazałoby po zmianie inną ustawę);
- drugi martwy element w tym samym punkcie (P033) i pozycja, przy której poprzednia wersja zostawiła otwarte pytanie o obowiązek pokwitowania (P083).

| Projekt | Przepis | Było | Jest |
| --- | --- | --- | --- |
| P002, P003 (e0010522, e0010545) | Karta Nauczyciela, art. 91b ust. 2 pkt 3 i 4 | skreślenie | art. 70d (Dz. U. z 2018 r. poz. 2245, art. 6 pkt 18 lit. e i pkt 20) |
| P022 (e0063113, e0063114) | Prawo energetyczne, art. 52 ust. 2 pkt 3 | skreślenie | art. 44 ust. 1 ustawy o odnawialnych źródłach energii |
| P023 (e0070864) | ustawa o służbie medycyny pracy, art. 10 ust. 3 pkt 2 | skreślenie lit. c | nowe brzmienie pkt 2 z opisem praktyki lekarskiej (Dz. U. z 2011 r. Nr 112, poz. 654, art. 155) |
| P024 (e0073855) | ustawa o partiach politycznych, art. 45 pkt 2 | skreślenie „39” | „art. 20, 21, 38c i 44” (Dz. U. z 2001 r. Nr 46, poz. 499, art. 238 pkt 16 i 17) |
| P025 (e0082023) | Ordynacja podatkowa, art. 119zzf § 5 | skreślenie | art. 97a ust. 6 ustawy o KAS (Dz. U. z 2022 r. poz. 1079, art. 118 pkt 5 lit. d i pkt 6) |
| P027 (e0086764) | Prawo bankowe, art. 54a | skreślenie | `bez_poprawki`: świadczenie za okres do 30 czerwca 2024 r. (Dz. U. z 2024 r. poz. 854, art. 13) |
| P032 (e0091075) | ustawa o systemie ubezpieczeń społecznych, art. 22 ust. 3g | dopisanie „w brzmieniu obowiązującym przed” | `bez_poprawki`: zachowane prawo do emerytury częściowej (Dz. U. z 2017 r. poz. 38, art. 22 ust. 1) |
| P033 (e0097570) | Kodeks karny skarbowy, art. 56d § 1 pkt 1 | skreślenie „1ab” | art. 26 ust. 1ae ustawy o CIT i art. 41 ust. 24a ustawy o PIT (Dz. U. z 2023 r. poz. 1723, art. 41 pkt 1 i 2) |
| P038 (e0100074) | ustawa o ogłaszaniu aktów normatywnych, art. 20b ust. 5 | skreślenie | oryginały aktów ogłoszonych w Monitorze Polskim B, opisane wprost |
| P039 (e0122328, e0122329) | ustawa o transporcie drogowym, art. 18 ust. 1 pkt 1 lit. c | jedna niejednoznaczna zamiana | dwie zamiany, „lit. a, b albo c” w miejsce „lit. a albo lit. b” |
| P040 (e0109804) | ustawa o jakości handlowej artykułów rolno-spożywczych, art. 30c | „ust. 2–5” | „ust. 2–5a” |
| P045 (e0135628, e0135629) | ustawa o odpowiedzialności podmiotów zbiorowych, art. 16 ust. 1 pkt 3 lit. b | uchylenie lit. b | art. 54 ustawy o refundacji leków (Dz. U. z 2011 r. Nr 122, poz. 696, art. 63 pkt 37) |
| P072 (e0226720) | ustawa o Polskiej Akademii Nauk, art. 53 ust. 5 | skreślenie „i 8” | „art. 89 ust. 1–4 i 6” (Dz. U. z 2018 r. poz. 1669, art. 127 pkt 42) |
| P073, P074 (e0232091, e0232321) | Kodeks wyborczy, art. 42 § 6a pkt 2 i art. 103a § 2b pkt 2 | zamiana pierwszego z trzech odesłań | nowe brzmienie punktu: aplikacja mObywatel, certyfikat z art. 2 pkt 5 ustawy o aplikacji mObywatel, art. 20a ust. 1 ustawy o informatyzacji |
| P077 (e0235672) | ustawa o organizacji rynku rybnego, art. 24 ust. 3a | skreślenie zawiadomienia elektronicznego | wysłanie na adres do doręczeń elektronicznych; okres przejściowy minął 1 stycznia 2025 r. (Dz. U. z 2023 r. poz. 1077, 2540 i 2764 oraz z 2024 r. poz. 1078) |
| P082 (e0246267) | ustawa o wspieraniu rodziny i systemie pieczy zastępczej, art. 99 ust. 1 | skreślenie wyłączenia | art. 97 ust. 1a i 1b (Dz. U. z 2016 r. poz. 1583, art. 1 pkt 3) |
| P083 (e0260719) | Prawo pocztowe, art. 37 ust. 4b | uchylenie ust. 4b | art. 3 pkt 23 (Dz. U. z 2022 r. poz. 2042, art. 1 pkt 1 lit. a i b) |
| P095 (e0327426) | przepisy wprowadzające Prawo oświatowe, art. 337 ust. 2 pkt 2 | art. 46 ust. 1 pkt 3 | `bez_poprawki`: wykazy prowadzone do 31 sierpnia 2022 r. (Dz. U. z 2018 r. poz. 2245, art. 116 ust. 1) |
| P102 (e0389028) | ustawa o szczególnych instrumentach wsparcia (COVID-19), art. 10 ust. 4 | skreślenie | art. 10a ust. 1 (Dz. U. z 2020 r. poz. 1086, art. 79) |
| P105 (e0427843) | ustawa o inwestycjach w zakresie KCPD, art. 34 ust. 8 | uchylenie ust. 8 | art. 261 ust. 1 Prawa wodnego; „281” to omyłka od dnia uchwalenia |

Przegląd wszystkich 208 pozycji wykrył dodatkowo dwa projekty na tych samych wyrazach w dwóch przepisach. W art. 40 ust. 2 ustawy o narodowym zasobie archiwalnym i archiwach oba projekty zastąpił jeden: „art. 41, art. 43 ust. 1–5”. W art. 215 ust. 1 ustawy o obrocie instrumentami finansowymi drugi projekt zostawiał w wyłączeniu art. 36 i art. 37 ust. 2. Uchylił je ten sam akt co art. 166 (Dz. U. z 2017 r. poz. 791, art. 1 pkt 25 i 50), więc całe wyłączenie się skreśla. Innych przedziałów skróconych z pominięciem żywej jednostki literowej ani innych łańcuchów „tej ustawy” zmienianych przez projekt nie było.

Runda zmieniła skutek albo projekt 29 pozycji: 26 z pełnego sprawdzenia oraz e0013238, e0182456 i e0377749. Dalsze 7 pozycji ma zmieniony tylko cel albo dowód: luki e0073264 i e0297252, e0204063, e0239973, e0172648, e0172694 i e0182455. Pełne wyniki: `lean/wyniki/s009/sprawdzenie-celow.json`.

### Trzy przykładowe projekty

1. Prawo o ruchu drogowym (luka; jeden z wariantów, wybór należy do ustawodawcy): „w art. 131 w ust. 2 w pkt 2 wyrazy „w sprawach, o których mowa w art. 130 ust. 1” zastępuje się wyrazami „w sprawach, o których mowa w art. 98 ust. 1 ustawy z dnia 5 stycznia 2011 r. o kierujących pojazdami””.
2. Ustawa o odpowiedzialności podmiotów zbiorowych (porządkowa, 8 pozycji): „w art. 16 w ust. 2 pkt 3 otrzymuje brzmienie: „3) przeciwko obrotowi dewizowemu, określone w art. 97 § 1–3, art. 101 § 1, art. 102 § 1, art. 103 § 1, art. 104 § 1, art. 106c § 1, art. 106d § 1 oraz art. 106j § 1 Kodeksu karnego skarbowego;””. Art. 98, 99, 105, 106, 106a, 106b i 106i KKS są uchylone.
3. Ustawa o inwestycjach w zakresie KCPD (porządkowa): „w art. 18 w ust. 2 w pkt 1 w lit. e wyrazy „w jednolitym wykazie obiektów, instalacji, urządzeń i usług wchodzących w skład infrastruktury krytycznej, o którym mowa w art. 5b ust. 7 pkt 1” zastępuje się wyrazami „w wykazie, o którym mowa w art. 6r ust. 1””, czyli tak samo, jak art. 25 ustawy z dnia 29 maja 2026 r. zmienił art. 19 ust. 2 pkt 5.

## 6. Critical Path

1. Wejście: 208 ID z `audyt-gpt.json` (S007: `potwierdzone_bez_korekty` i S006: `trafne_merytoryczne`).
2. Próba 20 pozycji, ustalenie skali i formatu.
3. Ocena pozostałych 188 pozycji w partiach, po każdej partii kontrola G2–G4.
4. Ślepa próba 30 pozycji (ziarno 20261210) w osobnej sesji, bez dostępu do ocen S009.
5. Zestawienie `skutki.json` i `skutki.md`, przegląd całości w osobnej sesji, sprawdzenie uwag w źródłach i poprawki.
6. Dowód z nowelizacji dla 168 projektów bez niego, kontrola G8 i ponowne zestawienie.
7. Ślepa próba 30 celów (G9) w osobnej sesji, sprawdzenie każdej rozbieżności w tekście i poprawki (10 pozycji w 7 projektach, w tym trzy pozycje bliźniacze z tego samego aktu).
8. Pełne ślepe sprawdzenie celów 105 pozostałych projektów (G10) w osobnych sesjach na rozłącznych listach, rozstrzygnięcie 22 rozbieżności w tekście nowelizacji, przegląd nakładających się projektów i skróconych przedziałów, rozstrzygnięcie wątpliwości o portach zewnętrznych i o pokwitowaniu przesyłki kurierskiej, ponowne zestawienie.

## 7. Control Gates

| # | Bramka | Warunek | Wynik |
| --- | --- | --- | --- |
| G1 | Kompletność | zbiór ocen = 208 ID z S006 i S007; każde ID jest w wynikach S004 | zaliczona; usunięta albo nieznana pozycja daje kod 1 |
| G2 | Skala | skutek z czterech wartości; rodzaj poprawki zgodny ze skutkiem (`luka` → konieczna, `wykladnia` i `bezprzedmiotowy` → porządkowa, `bez_poprawki` → brak; wyjątek: jawne pole `pominiety_projekt` przy braku poprawki i skutku `wykladnia`/`bezprzedmiotowy`) | zaliczona; zmiana rodzaju albo brak `pominiety_projekt` przy pustej poprawce daje kod 1 |
| G3 | Cytaty | cytat z przepisu ma co najmniej 4 wyrazy i występuje w tekście przepisu źródłowego (wiersz odesłania z sąsiedztwem, bez znaczników przypisów) | 208/208; zmieniony cytat albo cytat z jednego wyrazu daje kod 1 |
| G4 | Projekt dotyczy przepisu | projekt zaczyna się od artykułu przepisu źródłowego („w art. N …”, „uchyla się art. N”); każdy wyraz w cudzysłowie poza nowym brzmieniem (zastępowany, skreślany, „po wyrazach”, także „w obu miejscach”) występuje w przepisie; każda uchylana jednostka istnieje w artykule albo w akcie | zaliczona; nieistniejący wyraz, nieistniejący punkt, projekt bez artykułu albo „art. 17a” zamiast „art. 17” daje kod 1 |
| G5 | Próba ślepa skutków | 30 losowych pozycji oceniła osobna sesja Claude Opus 5.5 bez wglądu w oceny S009; zgodność skutku | 26 z 30 (Wilson 95%: 70,3–94,7%), kappa Cohena 0,56; wobec obecnych ocen 29 z 30 (kappa 0,90, nie jest miarą niezależną) |
| G6 | Uczciwy opis | pozycje „do potwierdzenia” (1) oznaczone; luki opisane jako wybór ustawodawcy; zmiany po przeglądach i brak przeglądu prawnika zapisane | zaliczona |
| G8 | Dowód projektu | dowód każdego projektu i każdej pozycji z `pominiety_projekt` wskazuje akt (Dz. U. z numerem pozycji albo adres ELI) i jego artykuł; żaden fragment dowodu (część między średnikami) się nie powtarza | 188/188 (183 z projektem + 5 pominiętych); wersja sprzed przeglądu dowodów daje 168 błędów i kod 1, dowód bez artykułu w jednej pozycji daje kod 1, wersja z powielonymi fragmentami dowodu daje 5 błędów i kod 1 |
| G9 | Próba ślepa celów | 30 projektów spoza wcześniejszych prób (ziarno 20261210645, zapisane w commicie przed losowaniem) ocenia osobna sesja Claude Opus 5.5: dostaje przepis, cytat i martwy cel, bez projektu S009, i sama ustala cel w ELI; każdą rozbieżność sprawdzono w tekście nowelizacji | cel bez rozbieżności w 20 z 30 (Wilson 95%: 48,8–80,8%); 6 błędnych celów S009 (Wilson 95%: 9,5–37,3%), wszystkie poprawione; w 4 rozbieżnościach sprawdzenie utrzymało projekt S009 |
| G10 | Pełne sprawdzenie celów | każdy projekt spoza G9 i przeglądu z ziarnem 777 ocenia osobna sesja Claude Opus 5.5 z danymi jak w G9; każdą rozbieżność sprawdzono w tekście nowelizacji | 105/105 ocenionych; cel bez rozbieżności w 83 ze 105 (Wilson 95%: 70,3–85,7%); 22 projekty S009 błędne albo niepełne (Wilson 95%: 14,3–29,7%), wszystkie poprawione; nieustalonych 0 |
| G7 | Zakres zmian | poza `specs/S009-…`, `lean/wyniki/s009/`, wierszem README i wpisem CHANGELOG brak zmian | zaliczona (`git diff --stat`) |

Bramki negatywne G1–G4 i G8 uruchomiono na kopiach `werdykty.jsonl` z jednym celowo wprowadzonym błędem; każdy wariant zatrzymał skrypt kodem 1, a przywrócony plik przechodzi z wynikiem „208 pozycji, 0 błędów”.

Czego bramki nie wyłapią: G3 i G4 nie sprawdzają, czy projekt jest trafny prawnie ani czy cel poprawki jest właściwy, tylko czy projekt dotyczy tekstu, który naprawdę jest w przepisie. Nie są sprawdzane wyrazy dodawane i nowe brzmienie jednostki; 17 ze 183 pozycji z projektem („otrzymuje brzmienie”, „skreśla się zdanie drugie”) nie ma kontroli treści poza adresem. Przy uchylanej literze G4 sprawdza jej istnienie w artykule, nie we właściwym punkcie. G8 sprawdza, że dowód wskazuje akt i artykuł, a nie że ten artykuł mówi to, co dowód twierdzi; to mierzą G9 i G10. Wszystkie siedem zmian luk po przeglądach i nowa luka z G9 dotyczyły celu, którego żadna bramka mechaniczna nie wykrywa. G9 i G10 dały podobny odsetek błędnych celów (6 z 30 i 22 ze 105), więc po samym przeglądzie dowodów błędny cel miał mniej więcej co piąty projekt. Po G10 każdy z pozostałych 154 projektów ma niezależnie ustalony cel (127) albo był w przeglądzie z ziarnem 777, który znał projekt S009 (27 projektów po scaleniu; 28 sprzed rundy). Obie oceny w G9 i G10 pochodzą z tego samego modelu, więc błąd wspólny dla obu sesji pozostaje niewykryty.

Lean nie był zmieniany, więc `lake build` nie był powtarzany.

## 8. Expected Outcome

Lista 208 pozycji z oceną skutku i 154 projektami poprawek, każdy z dowodem z nowelizacji (oraz 5 pozycji po wyrokach TK ocenionych bez projektowania brzmienia). Na tej podstawie można wybrać, co zgłosić jako wady wymagające inicjatywy ustawodawczej (dwie luki), co jako zbiorczą poprawkę porządkową, a czego nie ruszać. Wycofanie: usunięcie `lean/wyniki/s009/`, tej specyfikacji, wiersza w README i wpisu w CHANGELOG.

## 9. Additional Information

- Powtórzenie: `python3 lean/wyniki/s009/zestaw_skutkow.py` (same kontrole: `--sprawdz`).
- Raport: [skutki](../lean/wyniki/s009/skutki.md), [pełne dane](../lean/wyniki/s009/skutki.json).
- Ocena: Claude Opus 5.5. **Wyniki nie były sprawdzane przez prawnika.** Projekty poprawek są materiałem roboczym.
- Nagłówki aktów w projektach („W ustawie z dnia … (Dz. U. z … r. poz. …, z późn. zm.)”) pochodzą z `dane/indeks.csv` (ostatni tekst jednolity). Przy przygotowaniu nowelizacji publikator trzeba uzupełnić o zmiany po tekście jednolitym.
- Stan prawa: korpus S004 (teksty ujednolicone z października i listopada 2026 r.). S007 odnotowała, że w późniejszym tekście ujednoliconym przepis źródłowy pozycji e0370709 jest uchylony; ocena tej pozycji dotyczy korpusu.
- Teksty aktów wskazanych w dowodach pochodzą z API ELI (PDF przez `pdftotext`, HTML tam, gdzie jest). Przy kilku starszych nowelizacjach (np. Dz. U. z 2011 r. poz. 622) tekst PDF ma przemieszane łamy; kolejność liter odtworzono z tekstu jednolitego i zaznaczono to w dowodzie. Druk sejmowy nr 3605 pochodzi z API Sejmu.
- Wątpliwości otwarte: (1) granica `luka`/`wykladnia` jest oceną, nie pomiarem; (2) oceny w G5, G9 i G10 pochodzą z tego samego modelu co S009, a przeglądy zmieniły siedem z ośmiu pierwotnych luk i dodały jedną nową, więc luki i pozycje `bez_poprawki` warto sprawdzić modelem z innej rodziny albo u prawnika, tak jak S007 sprawdziła S006; (3) przy pozycjach `bez_poprawki` potrzebę odesłania wywnioskowano z przepisów przejściowych albo z budowy przepisu; (4) pięć pozycji z art. 4a ustawy o planowaniu rodziny (DU/1993/78) wynika z wyroków Trybunału Konstytucyjnego (K 1/20 i obwieszczenia z 1997 r.) i nie ma w S009 projektów brzmienia nowelizacji, ponieważ porządkowanie skutków wyroków TK wykracza poza zakres porządkowy tej specyfikacji; (5) w katalogach czynów zabronionych (art. 16 ustawy o odpowiedzialności podmiotów zbiorowych, art. 56d KKS) przeniesienie odesłania na następcę rozszerza zakres odpowiedzialności, której wykładnia nie może stworzyć; skala oznacza je jako `wykladnia`, bo następcę wskazuje nowelizacja, ale bez nowelizacji te przepisy nie obejmują następcy; (6) art. 13 ust. 5 pkt 3 ustawy o informatyzacji, cel projektu do art. 15 ust. 10 pkt 1 ustawy o pomocy osobom uprawnionym do alimentów, wchodzi w życie 23 lutego 2027 r.; do tego dnia odesłanie nie ma żywego celu; (7) pełne sprawdzenie wskazało te same martwe odesłania w innych ustępach i artykułach, spoza 208 pozycji: art. 10aa ust. 1 ustawy o Straży Granicznej (jak ust. 5), art. 38f ust. 17 ustawy o wspieraniu rodziny i systemie pieczy zastępczej („art. 38e ust. 6 pkt 7–9”, pkt 9 uchylony i zastąpiony pkt 10), art. 4a ust. 3 i art. 10d ust. 3 ustawy o przekazaniu środków finansowych świadczeniodawcom („art. 5 ust. 1a–10”), art. 8b ustawy z dnia 2 marca 2020 r. o szczególnych rozwiązaniach związanych z zapobieganiem, przeciwdziałaniem i zwalczaniem COVID-19, innych chorób zakaźnych oraz wywołanych nimi sytuacji kryzysowych (obwieszczenie z art. 8); przy uchyleniu art. 8 ust. 20 ustawy z dnia 27 października 2022 r. o środkach nadzwyczajnych mających na celu ograniczenie wysokości cen energii elektrycznej oraz wsparciu niektórych odbiorców w latach 2023-2025 zniknęła definicja „rachunku rekompensaty ceny maksymalnej”, a termin nadal występuje w ustawie.
- Odrzucone warianty: jedna kategoria „wymaga poprawki” dla wszystkich 208 (zaciera różnicę między luką a porządkiem i ukrywa 20 odesłań, które nadal działają); automatyczne projekty skreśleń generowane z adresu celu (nie rozpoznają przeniesionej treści ani przepisów przejściowych); projekt ograniczony do zgłoszonego odesłania (zostawiał martwe odesłania obok, np. art. 59 i art. 74 KKS w art. 16 ust. 2 pkt 1 ustawy o odpowiedzialności podmiotów zbiorowych); ocena tylko luk (brief README dotyczy wszystkich pozycji, a porządkowe poprawki są większością materiału).
