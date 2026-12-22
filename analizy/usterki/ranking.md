# Ranking typowych usterek ustaw

> Na podstawie analizy AI (S003), niesprawdzonej przez prawnika. Metoda: [S017](../../specs/S017-ranking-typowych-usterek.md). Plik generuje `narzedzia/ranking_usterek.py`.

- **Znaleziska w rankingu:** 2951 z 2990 (bez 39 odrzuconych przez Gemini lub obalonych)
- **Impakt:** suma punktów: waga wysoka 9, średnia 3, niska 1. Średni impakt pokazuje, jak poważna jest przeciętna usterka danego typu.

| Miejsce | Typ | Usterka | Liczba | Ustawy | Wysoka / średnia / niska | Impakt | Udział | Średni impakt |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | T14 | Pominięty przypadek lub podmiot | 304 | 259 | 1 / 198 / 105 | 708 | 9,8% | 2,33 |
| 2 | T05 | Brak terminu albo skutku milczenia; procedura utyka | 212 | 187 | 6 / 190 / 16 | 640 | 8,9% | 3,02 |
| 3 | T15 | Termin liczony od złego lub niepewnego zdarzenia | 212 | 187 | 2 / 167 / 43 | 562 | 7,8% | 2,65 |
| 4 | T16 | Warunek niemożliwy lub przepis niewykonalny | 176 | 161 | 6 / 126 / 44 | 476 | 6,6% | 2,70 |
| 5 | T01 | Odesłanie do przepisu lub aktu uchylonego albo nieistniejącego | 280 | 241 | 0 / 89 / 191 | 458 | 6,4% | 1,64 |
| 6 | T08 | Procedura bez określonej formy lub trybu | 163 | 150 | 2 / 132 / 29 | 443 | 6,1% | 2,72 |
| 7 | T12 | Nie wiadomo kto: brak adresata lub organu właściwego | 171 | 154 | 2 / 124 / 45 | 435 | 6,0% | 2,54 |
| 8 | T02 | Odesłanie do niewłaściwego przepisu | 197 | 178 | 0 / 87 / 110 | 371 | 5,1% | 1,88 |
| 9 | T17 | Sprzeczne przepisy | 151 | 136 | 1 / 104 / 46 | 367 | 5,1% | 2,43 |
| 10 | T20 | Pieniądze: brak reguły obliczenia, zwrotu lub odszkodowania | 132 | 115 | 1 / 111 / 20 | 362 | 5,0% | 2,74 |
| 11 | T13 | Brak wyjścia: nie da się cofnąć, wykreślić, zakończyć | 123 | 115 | 2 / 103 / 18 | 345 | 4,8% | 2,80 |
| 12 | T07 | Wakat, koniec kadencji, brak zastępstwa | 84 | 68 | 11 / 66 / 7 | 304 | 4,2% | 3,62 |
| 13 | T19 | Niejasne brzmienie dające kilka odczytań | 106 | 101 | 0 / 82 / 24 | 270 | 3,7% | 2,55 |
| 14 | T10 | Obowiązek lub zakaz bez kontroli i sankcji | 80 | 77 | 0 / 66 / 14 | 212 | 2,9% | 2,65 |
| 15 | T04 | Przepis przestarzały lub bezprzedmiotowy | 119 | 112 | 0 / 46 / 73 | 211 | 2,9% | 1,77 |
| 16 | T22 | Zakres zbyt szeroki lub skutek wbrew celowi | 66 | 66 | 0 / 56 / 10 | 178 | 2,5% | 2,70 |
| 17 | T18 | Niespójne pojęcia i definicje | 113 | 106 | 0 / 30 / 83 | 173 | 2,4% | 1,53 |
| 18 | T09 | Brak lub niepewność środka zaskarżenia | 47 | 47 | 3 / 43 / 1 | 157 | 2,2% | 3,34 |
| 19 | T03 | Nieistniejący organ lub instytucja | 76 | 66 | 1 / 30 / 45 | 144 | 2,0% | 1,89 |
| 20 | T23 | Śmierć, następstwo, przekształcenie, likwidacja bez reguły | 43 | 42 | 1 / 39 / 3 | 129 | 1,8% | 3,00 |
| 21 | T11 | Kara niedopasowana do obowiązku | 40 | 39 | 0 / 33 / 7 | 106 | 1,5% | 2,65 |
| 22 | T24 | Luka po nowelizacji lub wyroku TK | 29 | 28 | 2 / 22 / 5 | 89 | 1,2% | 3,07 |
| 23 | T21 | Wadliwe upoważnienie do aktu wykonawczego | 27 | 27 | 0 / 20 / 7 | 67 | 0,9% | 2,48 |

## Przykłady

Do trzech na typ: najpierw waga, potem potwierdzenie Gemini, pewność i nowsza ustawa.

### 1. Pominięty przypadek lub podmiot

Wyliczenie lub zakres przepisu nie obejmuje sytuacji albo osób, które powinny być objęte.

- [DU/2002/1673](../DU_2002_1673.md) Z1 (waga wysoka): Współpracujący z przedsiębiorcą na „uldze na start” płacą składkę wypadkową, ale ustawa nie zna ich wypadku przy pracy
- [DU/2026/187](../DU_2026_187.md) Z1 (waga średnia): Luka w prawie do wykonywania zawodu między doręczeniem uchwały o wpisie a dokonaniem wpisu (okres przejściowy)
- [DU/2026/187](../DU_2026_187.md) Z2 (waga średnia): Rejestr i zaświadczenie o wpisie nie pokazują tymczasowego zawieszenia ani tymczasowego ograniczenia z art. 87, choć Karta Nauczyciela wymaga ich potwierdzenia zaświadczeniem z rejestru

### 2. Brak terminu albo skutku milczenia; procedura utyka

Brak terminu na działanie lub rozstrzygnięcie albo ustawa nie mówi, co dalej, gdy ktoś nie działa, nie wydaje opinii lub przekracza termin (także brak trybu zastępczego).

- [DU/2025/779](../DU_2025_779.md) Z1 (waga wysoka): Procedura planu naprawczego nie kończy się, gdy ośrodek nie przekaże planu albo Rada nie wyda opinii
- [DU/2021/1666](../DU_2021_1666.md) Z1 (waga wysoka): Zarząd może zablokować zwołanie walnego zebrania, także tego, które ma go odwołać
- [DU/2018/5](../DU_2018_5.md) Z1 (waga wysoka): Brak terminu i trybu zastępczego przy wyznaczaniu sędziów Izby Odpowiedzialności Zawodowej, co zostawia okres bez sądu

### 3. Termin liczony od złego lub niepewnego zdarzenia

Termin nie ma początku, biegnie od zdarzenia, które nie nastąpi lub nastąpi za późno; terminy nie dają się pogodzić.

- [DU/2016/2261](../DU_2016_2261.md) Z1 (waga wysoka): Umorzenie co do kary uruchamiane upływem terminu na wszczęcie postępowania zamiast upływem okresu karalności
- [DU/2023/650](../DU_2023_650.md) Z4 (waga wysoka): Wykaz sieci przestaje obowiązywać, zanim zgodnie z ustawą może zostać ogłoszony nowy
- [DU/2026/1287](../DU_2026_1287.md) Z2 (waga średnia): Termin zeznania przy zaprzestaniu działalności może upłynąć przed wejściem ustawy w życie i nie jest powiązany z terminem zapłaty

### 4. Warunek niemożliwy lub przepis niewykonalny

Przesłanki się wykluczają, błędne koło, mechanizm nie może zadziałać (z przyczyn innych niż termin).

- [DU/2022/583](../DU_2022_583.md) Z1 (waga wysoka): Dziecko poniżej 6 lat nie może skutecznie złożyć wniosku o kartę pobytu z art. 42c i 42d
- [DU/2016/961](../DU_2016_961.md) Z1 (waga wysoka): Mechanizm prosumenta wirtualnego z art. 6g nie działa dla elektrowni przyłączonej do sieci przesyłowej
- [DU/2009/800](../DU_2009_800.md) Z1 (waga wysoka): Renta wdowia przy świadczeniu kompensacyjnym jest niewykonalna, bo jej warunek wiekowy wyklucza istnienie świadczenia

### 5. Odesłanie do przepisu lub aktu uchylonego albo nieistniejącego

Wskazana jednostka lub ustawa nie obowiązuje, nie istnieje albo zmieniła miejsce.

- [DU/2026/203](../DU_2026_203.md) Z1 (waga średnia): ZUS wzywa w trybie szczególnym osoby wskazane martwym odesłaniem, a od tego wezwania zależą sankcje
- [DU/2023/326](../DU_2023_326.md) Z2 (waga średnia): Art. 105 ust. 1 pkt 3 odsyła do postępowania przymuszającego, którego w rejestrze fundacji rodzinnych nie ma
- [DU/2022/1812](../DU_2022_1812.md) Z1 (waga średnia): Definicja osoby zagrożonej wykluczeniem społecznym odsyła do uchylonego przepisu o specjalnym zasiłku opiekuńczym

### 6. Procedura bez określonej formy lub trybu

Nie wiadomo, w jakiej formie i według jakich reguł sprawa jest wszczynana, prowadzona lub kończona.

- [DU/1982/84](../DU_1982_84.md) Z1 (waga wysoka): Brak większości, jaką Sejm pociąga Prezesa NBP do odpowiedzialności przed Trybunałem Stanu
- [DU/1993/78](../DU_1993_78.md) Z1 (waga wysoka): Stwierdzenie przez prokuratora okoliczności z art. 4a ust. 1 pkt 3 nie ma formy, terminu ani środka zaskarżenia, choć biegnie termin 12 tygodni
- [DU/2026/1003](../DU_2026_1003.md) Z1 (waga średnia): Brak podstawy do ograniczenia stronie wglądu do materiału zawierającego tajemnicę przedsiębiorstwa, choć KPC zakłada istnienie takiego postanowienia Komisji

### 7. Nie wiadomo kto: brak adresata lub organu właściwego

Obowiązek lub kompetencja bez wskazanego podmiotu albo niejasna, podwójna właściwość.

- [DU/2022/2727](../DU_2022_2727.md) Z1 (waga wysoka): Brak podmiotu wydającego UDDI, gdy zakaz z art. 39 obejmie związek prowadzący księgę koni rasy polski koń zimnokrwisty
- [DU/2021/2490](../DU_2021_2490.md) Z1 (waga wysoka): Prawo do odszkodowania i rekompensaty za wypadek na szkoleniu, ćwiczeniach lub zawodach zależy od wpisu do SWD PSP, którego nikt nie musi dokonać
- [DU/2026/451](../DU_2026_451.md) Z1 (waga średnia): Opinia o zasadności kształcenia w zawodzie bez wnioskodawcy, bez właściwości miejscowej, bez terminu i bez skutku bezczynności

### 8. Odesłanie do niewłaściwego przepisu

Wskazany przepis istnieje, ale dotyczy czegoś innego, nie zawiera tego, po co się odsyła, albo zakres odesłania jest zły.

- [DU/2025/1302](../DU_2025_1302.md) Z3 (waga średnia): Zastrzeżenie „w formie schronienia, posiłku, niezbędnego ubrania oraz zasiłku celowego” jest nieprzystające do przepisu o składzie gospodarstwa domowego
- [DU/2024/859](../DU_2024_859.md) Z1 (waga średnia): Niejasne, czy cudzoziemców ze zgodą na pobyt humanitarny lub tolerowany zalicza się do gospodarstwa domowego: dopisek z ustawy o pomocy społecznej nie pasuje do świadczenia pieniężnego
- [DU/2024/731](../DU_2024_731.md) Z1 (waga średnia): Procedura weryfikacji oceny z art. 21 jest ograniczona do produktów, choć odsyła do postępowania w sprawie usług

### 9. Sprzeczne przepisy

Dwa przepisy dają wykluczające się reguły dla tego samego stanu faktycznego.

- [DU/1995/60](../DU_1995_60.md) Z1 (waga wysoka): Sprzeczne granice oprocentowania dla kredytobiorcy wykluczają dopłatę przy niskiej stopie redyskontowej
- [DU/2026/760](../DU_2026_760.md) Z2 (waga średnia): Sprzeczne wskazanie podmiotu nadającego numer referencyjny przy jednoczesnej rejestracji z różnych podstaw oraz odesłanie bez wskazania rozporządzenia
- [DU/2026/465](../DU_2026_465.md) Z1 (waga średnia): Art. 19 ust. 3 zwalnia z obowiązku zmiany zezwolenia przy zmianie zakresu i okresu ważności, czemu przeczą art. 19 ust. 4 i 5

### 10. Pieniądze: brak reguły obliczenia, zwrotu lub odszkodowania

Wzór, próg, limit, waloryzacja, odsetki, zwrot, rozliczenie, odszkodowanie lub źródło finansowania.

- [DU/2003/721](../DU_2003_721.md) Z3 (waga wysoka): Działkowcy ROD nie mają podstawy do odszkodowania przy inwestycji drogowo-obronnej
- [DU/2025/1846](../DU_2025_1846.md) Z2 (waga średnia): Kwota zwrotu z art. 11 ust. 1 nie uwzględnia strat z inwestycji kapitałowych, które art. 11 ust. 3 każe pokryć z Funduszu Inwestycji Kapitałowych
- [DU/2025/1540](../DU_2025_1540.md) Z1 (waga średnia): Kwota wsparcia dla jednostki o objętości równej 50 V jest nieokreślona

### 11. Brak wyjścia: nie da się cofnąć, wykreślić, zakończyć

Brak podstawy do uchylenia, wykreślenia z rejestru, usunięcia danych, zatarcia, zakończenia środka lub stanu.

- [DU/2019/1820](../DU_2019_1820.md) Z1 (waga wysoka): Wpisu dokonanego na podstawie postanowienia Komisji nie da się usunąć z Rejestru, gdy upadła jego podstawa
- [DU/2016/862](../DU_2016_862.md) Z1 (waga wysoka): Dane nieletnich, wobec których środek wychowawczy ustał z mocy prawa po 18. roku życia, nigdy nie są usuwane z Rejestru
- [DU/2026/985](../DU_2026_985.md) Z1 (waga średnia): Wstrzymanie spłat nie wraca po uchyleniu prawomocnego wyroku przez Sąd Najwyższy, a zabezpieczenie jest wyłączone

### 12. Wakat, koniec kadencji, brak zastępstwa

Nie wiadomo, kto działa, gdy stanowisko lub skład organu są nieobsadzone; ciągłość kadencji.

- [DU/2018/723](../DU_2018_723.md) Z1 (waga wysoka): Brak organu wykonującego zadania Generalnego Inspektora po upływie 3-miesięcznego zastępstwa
- [DU/2018/648](../DU_2018_648.md) Z1 (waga wysoka): Brak osoby wykonującej kompetencje Rzecznika w okresie wakatu
- [DU/2015/266](../DU_2015_266.md) Z1 (waga wysoka): Po upływie kadencji Komisja i lokalne komisje mogą zostać bez składu

### 13. Niejasne brzmienie dające kilka odczytań

Składnia, spójnik, zwrot lub układ przepisu pozwalają na różne wyniki (gdy nie chodzi o samo nazewnictwo).

- [DU/2026/821](../DU_2026_821.md) Z1 (waga średnia): Nie wiadomo, kiedy strażak zwraca pełny koszt nauki, a kiedy kwotę proporcjonalną
- [DU/2025/1795](../DU_2025_1795.md) Z2 (waga średnia): Wypowiedzenie dzierżawy obwodu łowieckiego obejmuje różne nakazy zależnie od organu, który je wprowadził
- [DU/2025/620](../DU_2025_620.md) Z3 (waga średnia): Koniunkcja zamiast alternatywy w podstawie pozbawienia statusu bezrobotnego

### 14. Obowiązek lub zakaz bez kontroli i sankcji

Naruszenie nie ma konsekwencji albo nikt nie sprawdza wykonania.

- [DU/2026/1343](../DU_2026_1343.md) Z3 (waga średnia): Nikt nie kontroluje obowiązków z art. 15 i art. 16, a dopuszczenie wolontariusza bez informacji z KRK nie ma sankcji
- [DU/2025/146](../DU_2025_146.md) Z3 (waga średnia): Brak sankcji za niezawiadomienie Komisji o umowie o obsługę kredytów i o zmianie banku obsługującego
- [DU/2023/1703](../DU_2023_1703.md) Z4 (waga średnia): Wykaz numerów z art. 17: brak dokumentu z ust. 5 nie ma skutku, a termin wycofania biegnie od wniosku niekompletnego

### 15. Przepis przestarzały lub bezprzedmiotowy

Pojęcie, instrument, program albo stan prawny, którego obecne prawo nie zna; przepis wyczerpany.

- [DU/2023/1906](../DU_2023_1906.md) Z2 (waga średnia): Zastąpić odesłanie do zniesionego studium uwarunkowań odesłaniem do planu ogólnego gminy
- [DU/2023/1501](../DU_2023_1501.md) Z1 (waga średnia): Wyłączenie art. 139 uchylonego Prawa telekomunikacyjnego nie ma przedmiotu
- [DU/2023/1501](../DU_2023_1501.md) Z3 (waga średnia): Decyzja lokalizacyjna wiąże przy nieistniejącym „studium”, a nie wiąże przy planie ogólnym gminy

### 16. Zakres zbyt szeroki lub skutek wbrew celowi

Dosłowne brzmienie obejmuje za dużo, pozwala na obejście lub daje wynik sprzeczny z celem.

- [DU/2026/1003](../DU_2026_1003.md) Z2 (waga średnia): Termin na wydanie opinii indywidualnej biegnie mimo braków wniosku, a jego upływ daje milczącą opinię zgodną ze stanowiskiem wnioskodawcy
- [DU/2026/830](../DU_2026_830.md) Z1 (waga średnia): Niezłożenie dodatkowej kaucji pozwala powodowi zniweczyć korzystny dla pozwanego wyrok i ponowić powództwo
- [DU/2025/620](../DU_2025_620.md) Z1 (waga średnia): Niespójny i nieproporcjonalny zakaz ponownego wpisu po wykreśleniu z rejestru agencji zatrudnienia

### 17. Niespójne pojęcia i definicje

Różne nazwy tego samego, użycie niezgodne z definicją legalną, pojęcie kluczowe bez definicji.

- [DU/2022/1](../DU_2022_1.md) Z2 (waga średnia): Mechanizm korygujący obniża „wskaźnik procentowy”, którego ustawa nie zna
- [DU/2016/585](../DU_2016_585.md) Z1 (waga średnia): Wyjątek od moratorium oparty na planie ogólnym gminy posługuje się pojęciem „przeznaczenia”, którego plan ogólny nie ustala
- [DU/2011/1385](../DU_2011_1385.md) Z1 (waga średnia): Właściwość gminy, oświadczenie o szkodzie i zwrot zasiłku losowego wskazują różne osoby, a nie poszkodowane dziecko

### 18. Brak lub niepewność środka zaskarżenia

Nie ma odwołania, zażalenia, drogi sądowej albo kontroli sądu, lub nie wiadomo, która przysługuje.

- [DU/2011/1038](../DU_2011_1038.md) Z1 (waga wysoka): Brak środka zaskarżenia od orzeczeń Naczelnego Sądu wydanych w pierwszej instancji
- [DU/2023/1030](../DU_2023_1030.md) Z1 (waga wysoka): Grzywna do 50 000 zł nakładana przez Komisję nie ma pewnej drogi sądowej
- [DU/2008/1570](../DU_2008_1570.md) Z3 (waga wysoka): Przymusowa hospitalizacja, izolacja lub kwarantanna na podstawie art. 35 bez decyzji, bez limitu czasu i bez kontroli sądowej

### 19. Nieistniejący organ lub instytucja

Przepis powierza zadanie lub przypisuje rolę organowi, urzędowi, sądowi albo jednostce, których już nie ma lub które inaczej się nazywają.

- [DU/1936/241](../DU_1936_241.md) Z2 (waga wysoka): Zgoda na rozporządzanie nieruchomościami Związku i opinia o wyborze należą do nieistniejącego „wojewody wileńskiego”
- [DU/2022/24](../DU_2022_24.md) Z3 (waga średnia): Warunek niekaralności dla spółki komandytowo-akcyjnej odsyła do nieistniejącego w niej organu („członek zarządu”)
- [DU/2014/1741](../DU_2014_1741.md) Z1 (waga średnia): Protokół zgonu żołnierza ma sporządzać organ, którego obecne prawo nie przewiduje

### 20. Śmierć, następstwo, przekształcenie, likwidacja bez reguły

Nie wiadomo, co z prawami lub sprawą po śmierci osoby albo zmianie, połączeniu lub upadku podmiotu.

- [DU/1991/91](../DU_1991_91.md) Z1 (waga wysoka): Po śmierci notariusza nikt nie ma ustawowego umocowania do wydania depozytów i wypisów ani do przekazania akt
- [DU/2026/912](../DU_2026_912.md) Z1 (waga średnia): Ustawa przekazuje komunikację miejską z mocy prawa, ale odsyła do statusu organizatora opartego na porozumieniu i nie mówi, co się dzieje bez porozumienia
- [DU/2023/1429](../DU_2023_1429.md) Z3 (waga średnia): Ustawa nie mówi, komu i w jakim trybie wypłacić świadczenie za miesiąc śmierci, gdy ze zmarłym mieszkało kilka osób

### 21. Kara niedopasowana do obowiązku

Sankcja istnieje, ale obejmuje zły czyn, zły krąg osób, złą kwotę lub nakłada się podwójnie.

- [DU/2023/1113](../DU_2023_1113.md) Z2 (waga średnia): Kara za zwłokę ministra w wydaniu pozwolenia wodnoprawnego obciąża wnioskodawcę, czyli Wody Polskie
- [DU/2022/202](../DU_2022_202.md) Z1 (waga średnia): Kara pieniężna z art. 16 ust. 1 ma dolną granicę wyższą od górnej dla mniejszych sprzedawców gazu
- [DU/2019/2197](../DU_2019_2197.md) Z1 (waga średnia): Wykroczenie z art. 62 ust. 1 pkt 3 nie obejmuje obowiązku armatora rozpatrzenia skargi, bo odsyła do przepisu bez procedury

### 22. Luka po nowelizacji lub wyroku TK

Wprost: brak przepisu przejściowego albo niewykonany wyrok TK.

- [DU/2003/1568](../DU_2003_1568.md) Z1 (waga wysoka): Gminna ewidencja zabytków nie ma procedury chroniącej właściciela, choć wymaga tego wyrok TK P 12/18
- [DU/2003/717](../DU_2003_717.md) Z1 (waga wysoka): Brak ustawowej podstawy odszkodowania za dostosowanie lub usunięcie legalnie wzniesionych reklam po wyroku TK P 20/19
- [DU/2014/24](../DU_2014_24.md) Z1 (waga średnia): Okresowa kontrola pobytu w Ośrodku nie została dostosowana do wyroku TK K 6/14

### 23. Wadliwe upoważnienie do aktu wykonawczego

Delegacja zbyt wąska, bez wytycznych, dla złego organu lub materia przekazana poza ustawę.

- [DU/1998/1125](../DU_1998_1125.md) Z2 (waga średnia): Upoważnienie do określenia wysokości dodatku za delegowanie pomija Krajową Szkołę Sądownictwa i Prokuratury
- [DU/1994/398](../DU_1994_398.md) Z1 (waga średnia): Obowiązki sprawozdawcze Korporacji mają być określane zarządzeniem, które Korporacji nie wiąże
- [DU/1982/147](../DU_1982_147.md) Z1 (waga średnia): Upoważnienie do określenia utraty mocy prawnej przedwojennych ksiąg wieczystych i zwolnień od opłat sądowych nie ma wytycznych i wkracza w materię ustawy o kosztach sądowych
