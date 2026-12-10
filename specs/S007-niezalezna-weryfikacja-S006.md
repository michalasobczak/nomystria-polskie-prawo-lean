# S007 — niezależna weryfikacja wyników S006 przez GPT

- **Status:** dostarczona
- **Data:** 2026-12-10
- **Powiązane:** S004 (wskazania potoku i Lean), S006 (przegląd Claude), S005 (weryfikacja analiz treści)

## 1. TL;DR

GPT / Codex sprawdził wszystkie 585 wskazań S006, używając własnego lokalizatora tekstu i ponownie pobranych źródeł ELI. **515 wskazań ma poprawnie odczytany adres martwego celu; 7 wymaga korekty adresu; 63 to fałszywe alarmy.** Precyzja adresów oryginalnego wyniku wynosi **515/585 = 88,03%**. Liczba **522/585 = 89,23%** z S006 obejmuje siedem wskazań po ręcznej naprawie adresu.

## 2. Abstract

S006 uznała 522 z 585 wskazań za trafne: 212 w przepisach merytorycznych i 310 bez skutku praktycznego. Użytkownik poprosił o niezależne sprawdzenie tej oceny, następnie o zapis wyniku w S007 i aktualizację polskiego oraz angielskiego README. Celem jest ocena wskazania rzeczywiście wyprodukowanego przez potok, z osobnym zapisem korekt wykonanych przez weryfikatora.

Kontrola obejmuje kompletność listy, cytaty pod zapisanymi offsetami, kontekst aktu i jednostki źródłowej, stan i hierarchię celu oraz przyczyny alarmów wynikających z konwersji PDF. GPT nie korzysta z implementacji ekstraktora, parsera korpusu ani sprawdzania ELI z S006. Wyniki Claude były widoczne, więc nie jest to eksperyment ślepy; niezależne są kod kontroli, pobranie dokumentów i ocena materiału źródłowego.

Wykorzystano teksty jednolite ogłoszone w Dzienniku Ustaw (PDF O), teksty ujednolicone Sejmu (PDF U), HTML ELI w brzmieniu pierwotnym oraz PDF-y nowelizacji. Są to różne wersje i formaty dokumentów tego samego wydawcy, a nie niezależni wydawcy prawa. HTML nie służy do ustalania późniejszych uchyleń. Weryfikacja odnosi się do zamrożonego korpusu S006, a nie do kompletnej aktualizacji stanu prawnego na dzień audytu.

## 3. Objective

- **Cele:** niezależnie sprawdzić 585 wskazań; oddzielić trafienia bez korekty od wskazań naprawionych przez AI; opublikować liczby i ślad źródłowy; zaktualizować oba README oraz baner i etykiety.
- **Poza zakresem:** nowe wyszukiwanie przeoczonych odesłań, pomiar czułości, naprawa ekstraktora, aktualizacja korpusu, opinia prawna o potrzebie nowelizacji i ponowna pełna klasyfikacja skutków praktycznych.
- **Kryteria sukcesu:** G1–G7 z sekcji 7.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `narzedzia/weryfikuj_s006.py` | kod niezależnej kontroli i jawny rejestr ocen kontekstu GPT | utworzony |
| `lean/wyniki/s007/audyt-gpt.json` | 585 ocen, wyniki lokalizatora, korekty, źródła i SHA-256 | utworzony |
| `lean/wyniki/s007/audyt-gpt.md` | raport i lista potwierdzonych wskazań | utworzony |
| `lean/wyniki/s007/dowody-pdf/` | cztery pełne strony PDF pokazujące przypisy i indeks górny | utworzony |
| `README.md`, `README.en.md`, `CHANGELOG.md` | dokumentacja | zmienione |
| wyniki S006, `dane/`, moduły Lean | materiał audytu | bez zmian |

## 5. Functional Domain Changes

### Co mierzymy

Trafienie bez korekty wymaga, aby wskazany przez automat akt i pełny adres odpowiadały odesłaniu w kontekście źródła, a jednostka docelowa była uchylona lub nie istniała w sprawdzanej wersji. Przepis źródłowy może być historyczny; jego zastosowanie w czasie rozpatrujemy osobno. Samo odesłanie do uchylonego przepisu nie przesądza o wadzie wymagającej zmiany ustawy.

Jeżeli tekst zawiera poprawne „ust. 4” z przypisem „2)”, a automat podał „ust. 42”, odczyt adresu jest błędny. Fakt, że właściwy ust. 4 również utracił moc, uzasadnia osobną pozycję po korekcie, ale nie zaliczenie błędnego adresu do precyzji ekstraktora. Ta sama reguła dotyczy spłaszczonego indeksu górnego. Omyłka obecna w samej ustawie pozostaje natomiast trafieniem, jeśli automat odczytał ją wiernie.

### Wynik

| Wynik kontroli GPT | Liczba | Znaczenie |
| --- | ---: | --- |
| Poprawny adres martwego celu, zgodny z pozytywną oceną Claude | **515 w 204 ustawach** | wspólne potwierdzenie wskazania strukturalnego |
| W tym w kategorii merytorycznej S006 | **208 w 107 ustawach** | materiał do dalszej oceny potrzeby poprawki |
| W tym w kategorii „bez skutku” S006 | **307** | odesłania historyczne, przejściowe lub bez skutku praktycznego |
| Martwy właściwy cel dopiero po korekcie błędnego adresu | **7** | 4 z kategorii merytorycznej, 3 z kategorii „bez skutku” |
| Fałszywe alarmy potwierdzone przez GPT | **63** | 46 błędów kontekstu/ekstrakcji, 11 konwersji, 6 not redakcyjnych |

**Precyzja oryginalnych adresów: 515/585 = 88,03%.** Po dopuszczeniu siedmiu korekt otrzymujemy poprzednie **89,23%**. To dwa różne pomiary. Po usunięciu powtórzeń tych samych par źródło–cel pozostaje 506/575 = **88,00%**; lista 585 liczy wystąpienia odesłań, a nie unikalne wady.

Podział 208/307 jest przecięciem niezależnego potwierdzenia adresów z kategoriami S006. Nie stanowi niezależnej opinii prawnej o skutkach wszystkich pozycji. Przykładowo odesłania do dawnych obowiązków paliwowych mogą być potrzebne do rozliczania lat poprzednich: art. 18–19 ustawy DU/2025/303 wprost odnosi się do dawnego obowiązku i postępowań o kary. Takich przypadków nie wolno automatycznie wykreślać z ustawy.

### Siedem korekt

| ID | Adres automatu | Adres odczytany z PDF |
| --- | --- | --- |
| e0051766 | art. 392 KPA | art. 39² KPA |
| e0100464 | art. 28 ust. 1 pkt 110 | art. 28 ust. 1 pkt 1 + odnośnik 10) |
| e0195430 | art. 20 ust. 42 | art. 20 ust. 4 + odnośnik 2) |
| e0195432 | art. 11 ust. 12 | art. 11 ust. 1 + odnośnik 2) |
| e0195433 | art. 11 ust. 12 | art. 11 ust. 1 + odnośnik 2) |
| e0195672 | art. 4 pkt 232 | art. 4 pkt 23 + odnośnik 2) |
| e0195674 | art. 11 ust. 12 | art. 11 ust. 1 + odnośnik 2) |

Układ indeksów i przypisów obejrzano na wyrenderowanych stronach PDF: DU/2024/1786 s. 28; DU/2026/967 s. 13; DU/2025/1519 s. 13 i 18. Numer przypisu w nowszym tekście jednolitym PKP to 11), a w korpusie 10); w obu wersjach wskazuje pkt 1.

### Kontrola źródeł i czasu

1. 585 unikalnych ID odpowiada wszystkim 585 pozycjom sekcji `pewne` S004. Każdy cytat zgadza się z tekstem korpusu pod oryginalnym offsetem; adresy i pola wejściowe nie zostały podmienione.
2. Cele ponownie zlokalizowano w PDF U i, gdy był dostępny, w PDF O tekstu jednolitego. Ręczne rozstrzygnięcia czterech ograniczeń lokalizatora są jawne w kodzie i JSON: przypis w ustawie o RPO oraz uchylenia całych rozdziałów lub zakresów artykułów.
3. Dla 14 pozycji, których cel był obecny we wcześniejszym tekście jednolitym, znaleziono konkretną nowelę. Podstawy: DU/2025/303 art. 1 pkt 14 lit. b; DU/2026/815 art. 1 pkt 6; DU/2026/640 art. 1 pkt 1; DU/2025/1844 art. 5; DU/2025/1014 art. 1 pkt 29 lit. b; DU/2026/305 art. 1 pkt 10; DU/2026/1007 art. 1 pkt 10 i 12. Sam fakt istnienia dowolnej późniejszej nowelizacji nie jest potwierdzeniem uchylenia.
4. HTML ELI sprawdzono jako dodatkową kontrolę tekstu i kontekstu w brzmieniu pierwotnym. Dosłowny cytat po normalizacji znaleziono dla 328/581 pozycji z dostępnym HTML źródła; w PDF wskazanym w indeksie 564/584, w PDF O 506/529. Nieobecność cytatu może wynikać z innego brzmienia, przypisów, łamania wyrazów lub nowelizacji; nie jest automatycznie fałszywym alarmem. Statystyki i dostępność są zapisane dla każdej pozycji.
5. Istnieje różnica czasu: e0370709 ma źródło obecne w korpusie i tekście jednolitym DU/2025/602, ale później pobrany PDF U ma art. 2 pkt 40 uchylony. Pozycja pozostaje potwierdzona dla korpusu S006 i jest oznaczona. To nie jest twierdzenie o aktualności tego źródła na dzień audytu.

SHA-256 badanego pliku S006: `ea4a7e1d1383fec17f2fccd855a6f7a488043a3f0a37dfd17b32087bad35cc9f`. JSON zawiera również skróty tekstów wejściowych i pobranych dokumentów. Jawny rejestr ocen kontekstu nie jest mechanizmem oceny przyszłych zmian korpusu; skrypt odmawia pracy po zmianie skrótu S006.

## 6. Critical Path

1. Zamrożenie wejścia i kontrola 585 ID oraz cytatów.
2. Pobranie PDF O/U i HTML ELI, niezależna lokalizacja celów, przegląd kontekstu odesłań.
3. Kontrola indeksów i przypisów w obrazie PDF, sprawdzenie konkretnych nowelizacji.
4. Zapis 585 ocen i przeliczenie precyzji bez korekt oraz po korektach.
5. Raport, S007, polskie i angielskie README; baner „Automatyczna analiza polskiego prawa za pomocą AI”; cztery etykiety: prawo, analizy AI, źródło ISAP i stan danych.
6. Powtórzenie kontroli i sprawdzenie diffu. Commit i push z `Co-authored-by: Codex <codex@openai.com>` zgodnie z końcową dyspozycją użytkownika.

## 7. Control Gates

| # | Bramka | Warunek | Wynik |
| --- | --- | --- | --- |
| G1 | Kompletność i integralność | 585 ID; równość z S004; 585 cytatów zgodnych pod offsetem | zaliczona |
| G2 | Inna implementacja | brak importów ekstraktora i walidatorów S006; własny lokalizator PDF/MD | zaliczona |
| G3 | Błędy odczytu | siedem adresów wyłączonych z trafień bez korekty; przypisy/indeksy sprawdzone w obrazie PDF | zaliczona |
| G4 | Arytmetyka | 515 + 7 + 63 = 585; 208 + 307 = 515; pary 506/575 | zaliczona |
| G5 | Nowelizacje | konkretna podstawa dla 14 celów obecnych w starszym t.j. | zaliczona |
| G6 | Uczciwy opis | oddzielone: precyzja adresów, korekty AI, skutek prawny, wersje źródeł | zaliczona |
| G7 | Brak ingerencji w wejście | pliki S006, `dane/` i Lean niezmienione; część README generowana przez S003 zachowana | zaliczona |

## 8. Expected Outcome

Powtarzalny ślad kontroli i **515 wskazań o poprawnym adresie wspólnie potwierdzonych przez Claude i GPT**, z odrębnymi siedmioma korektami. Oba README podają 88,03% precyzji oryginalnych adresów oraz wyjaśniają pochodzenie 89,23%. Lista 208 wskazań z kategorii merytorycznej kieruje dalszy przegląd, ale nie jest listą 208 udowodnionych wad legislacyjnych. Wycofanie zmiany polega na usunięciu artefaktów S007 i przywróceniu dokumentacji; źródłowe wyniki S006 pozostają zachowane.

## 9. Additional Information

- Powtórzenie na zapisanym cache: `python3 narzedzia/weryfikuj_s006.py KATALOG_PODRECZNY`.
- Pobranie potrzebnych dokumentów do nowego cache: `python3 narzedzia/weryfikuj_s006.py KATALOG_PODRECZNY --pobierz --zapisz` (sieć: API Sejmu; wymagany `pdftotext`).
- Raport: [audyt GPT](../lean/wyniki/s007/audyt-gpt.md), [pełne dane](../lean/wyniki/s007/audyt-gpt.json).
- Odrzucono nazywanie 89% „skutecznością wykrywania wszystkich wad prawa”: nie znamy liczby błędów przeoczonych, a odesłania historyczne mają odrębne znaczenie.
- Nie odtwarzano `lake build`: moduły Lean i generator nie zmieniły się, a przedmiotem kontroli jest poprawność wejścia do Lean wobec tekstów prawa.
- Użytkownik najpierw zastrzegł brak commita, potem wyraźnie upoważnił do commita i pushu z oznaczeniem Codex jako współautora. Ostateczna dyspozycja ma zastosowanie.
