# S004 — formalizacja strukturalna ustaw w Lean: jednostki, odesłania, martwe odesłania

- **Status:** dostarczona
- **Data:** 2026-12-08
- **Powiązane:** S001 (dane), S002 (prompt analizy), S003 (przebieg prozą, wstrzymany); poprzedni projekt: S010, S025, S027 (graf odesłań i martwe odesłania)

## 1. TL;DR

Cały korpus (Konstytucja i 1176 ustaw) zapisujemy jako projekt Lean 4. Każda jednostka redakcyjna (artykuł, ustęp, paragraf, punkt, litera, tiret) to stała Lean ze statusem. Każde odesłanie to twierdzenie o statusie jednostki docelowej albo polecenie `#brak`, które przechodzi tylko wtedy, gdy celu nie ma. `lake build` sprawdza wszystkie odesłania naraz: odesłanie do istniejącego przepisu musi trafić w istniejącą stałą, a odesłanie oznaczone jako martwe nie może w nic trafić.

## 2. Abstract

Inspiracją jest formalizacja prawa federalnego Kanady w Lean (wpis z 2026-12-08 wklejony przez użytkownika: 266 tys. sekcji, 207 tys. odesłań sprawdzonych przez kernel, 2854 odesłania donikąd). To formalizacja struktury, a nie treści: wykrywa odesłania do nieistniejących jednostek i zdublowane numery, nie wykrywa wad logicznych (te zostają dla S002).

Poprzedni projekt zbudował w Pythonie graf odesłań całego korpusu (S025) i listę martwych odesłań z podwójną weryfikacją (S027). Pomiar wykazał, że trudność leży w ekstrakcji odesłań z tekstu (precyzja ok. 87% na próbce kontrolnej), a nie w sprawdzeniu celu. Ta specyfikacja przenosi ten potok do repozytorium i dokłada warstwę Lean. Lean nie poprawia ekstrakcji: sprawdza, że wynik potoku jest spójny z indeksem jednostek, i daje każdemu możliwość powtórzenia tego sprawdzenia jednym poleceniem.

## 3. Objective

- **Cele:**
  - Potok z poprzedniego projektu w `lean/generator/` (parser Markdown `nomystria/korpus`, ekstraktor i resolver `odeslania`), biblioteka standardowa Pythona, bez sieci.
  - Generator `lean/generator/generuj_lean.py`: moduł Lean na akt (`lean/Nomystria/Akty/`) i moduł odesłań na akt (`lean/Nomystria/Odeslania/`).
  - Kodowanie: odesłanie do jednostki obecnej, uchylonej lub pominiętej → `theorem … : cel.status = .… := rfl`; odesłanie do aktu → `example : Akt := …`; odesłanie do jednostki nieistniejącej → `#brak cel` i dowód istnienia najbliższego przodka.
  - `lake build` bez błędów na całym korpusie.
  - Wyniki w `lean/wyniki/`: lista martwych odesłań (pewne i wątpliwe), zdublowane numery jednostek, statystyki.
- **Poza zakresem:**
  - poprawa ekstraktora odesłań (wynik ma dokładność potoku z S027);
  - odesłania nowelizujące i odesłania w cytowanym brzmieniu nowelizacji (jak w S027);
  - odesłania do aktów spoza korpusu i nierozstrzygnięte (liczone w statystykach, bez twierdzeń);
  - semantyka przepisów (wady logiczne, procesy): S002 i ewentualnie przyszła specyfikacja.
- **Kryteria sukcesu:** G1–G5 zaliczone.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `lean/generator/odeslania/`, `lean/generator/nomystria/korpus/` | kod (z gałęzi `projekt-pelny`, ścieżki dostosowane) | przeniesiony |
| `lean/generator/korpus/index.json`, `lean/generator/korpus/pokrycie.json` | dane pomocnicze z poprzedniego projektu (indeks aktów i klasy pokrycia, wyliczone z tych samych danych) | przeniesione |
| `lean/generator/generuj_lean.py` | kod | utworzony |
| `lean/Nomystria/Podstawy.lean`, `lean/lakefile.toml`, `lean/lean-toolchain` (Lean 4.36.0) | kod Lean | utworzony |
| `lean/Nomystria/Akty/*.lean` (1177), `lean/Nomystria/Odeslania/*.lean` (1104), `lean/Nomystria.lean` | wygenerowane, ok. 81 MB | utworzone |
| `lean/wyniki/martwe-odeslania.md`, `.json`, `duplikaty.md`, `lean-statystyki.json`, `statystyki.json` | wyniki | utworzone |
| `lean/wyniki/edges.jsonl`, `nodes.json` | wyniki pośrednie (duże) | poza repozytorium (`.gitignore`) |
| `dane/` | wejście | bez zmian |

## 5. Functional Domain Changes

- **Stan obecny:** repozytorium zawiera teksty ustaw bez struktury maszynowej. Graf odesłań istnieje tylko w gałęzi `projekt-pelny`.
- **Stan docelowy:** struktura wszystkich aktów i ich odesłań jest projektem Lean, który kompiluje się bez błędów.
- **Nazwy:** akt `«du_2018_1540».akt`; jednostka `«du_2018_1540».«art_16».«ust_9».«pkt_2».«lit_a»`; indeks górny `«art_5^1»`; drugi egzemplarz zdublowanego numeru `«art_5~2»`. Zdania i załączniki nie są stałymi.
- **Co sprawdza Lean:**
  - każde odesłanie oznaczone jako trafione ma w środowisku stałą celu, a kernel potwierdza jej status (`rfl`);
  - każde odesłanie oznaczone jako martwe (`#brak`) nie ma stałej celu, a najbliższy przodek celu istnieje;
  - zgodność statusu: odesłanie oznaczone jako trafiające w przepis obowiązujący nie może wskazywać przepisu uchylonego.
- **Czego Lean nie sprawdza:** czy ekstraktor poprawnie odczytał odesłanie z tekstu i czy indeks jednostek wiernie oddaje tekst (artefakty konwersji, spłaszczone indeksy górne). To zostaje po stronie potoku i ręcznego przeglądu (sekcja „pewne” i „wątpliwe” z S027).
- **Przypadki brzegowe:** status odziedziczony po przodku (ustęp uchylonego artykułu) wskazuje przodka; odesłanie do jednostki zdublowanej wskazuje pierwszy egzemplarz.
- **Wpływ na dane:** brak.

## 6. Critical Path

1. Przenieść potok z `projekt-pelny`, dostosować ścieżki, przebudować graf na obecnych danych.
2. Uruchomić listę martwych odesłań (S027) na nowym grafie.
3. Napisać `Podstawy.lean` i generator, wygenerować moduły.
4. `lake build` na całym korpusie; usunąć przyczyny błędów w generatorze (nie w wynikach).
5. Przejrzeć próbkę martwych odesłań pewnych i zdublowanych numerów.
6. README, CHANGELOG, commit i push.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Graf odtworzony | potok przechodzi na obecnych danych; `odeslania sprawdz` bez błędów (cytat = plik w podanym offsecie) | polecenia | generowanie |
| G2 | Kompilacja | `lake build` bez błędów na całym korpusie | polecenie | publikacja |
| G3 | Lean wykrywa niespójność | zmiana jednego `#brak` na istniejący cel i jednego statusu na błędny daje błąd kompilacji | próba ręczna | publikacja |
| G4 | Próbka martwych odesłań | ręczny przegląd 20 losowych pozycji pewnych (ziarno zapisane): odsetek trafnych podany w sekcji 9 | przegląd w tekście ustaw | publikacja |
| G5 | Dane nietknięte | `git diff --quiet -- dane` | polecenie | publikacja |

## 8. Expected Outcome

- **Efekt bezpośredni:** projekt Lean z całą strukturą korpusu i odesłaniami, sprawdzany jednym poleceniem.
- **Efekt mierzalny:** liczba jednostek, odesłań sprawdzonych przez Lean, martwych odesłań (pewnych i wątpliwych), zdublowanych numerów; odsetek trafnych w próbce.
- **Skutki uboczne:** lista martwych odesłań zawiera fałszywe alarmy z ekstrakcji i konwersji; pozycje „wątpliwe” nie są wynikiem, tylko materiałem do sprawdzenia.
- **Wycofanie:** usunięcie katalogu `lean/`.

## 9. Additional Information

- **Decyzja użytkownika (2026-12-08):** „dawaj lean strukturalny”; przebieg prozą z S003 wstrzymany.
- **Nazwa repozytorium (decyzja użytkownika, 2026-12-08):** `michalasobczak/nomystria-polskie-prawo-lean` zamiast `michalasobczak/nomystria`; opis na GitHubie obejmuje Lean.
- **Odstępstwo od S001:** repozytorium miało zawierać tylko dane. Formalizacja wymaga kodu generatora; trzymamy go w `lean/` razem z wynikiem.
- **Odrzucone alternatywy:**
  - ręczne pisanie modeli Lean dla każdej ustawy: nie skaluje się na 1177 aktów;
  - generowanie Lean bezpośrednio z tekstu, bez potoku z S025/S027: powtarzałoby jego błędy, które już zmierzono i częściowo usunięto;
  - jeden plik Lean na cały korpus: brak równoległej kompilacji i nieczytelne błędy.
- **Wyniki (2026-12-08, dane z 2026-11-05):**
  - 1177 aktów, 576 885 jednostek jako stałe Lean (w tym jednostki organizacyjne: działy, rozdziały).
  - 461 269 odesłań w grafie; w Lean 393 659 (wewnętrzne i zewnętrzne, bez nowelizujących i cytowanego brzmienia): 356 285 do jednostek obowiązujących, 23 813 do całych aktów, 2335 do jednostek uchylonych, 108 do pominiętych, 11 118 do jednostek nieistniejących (`#brak`). Pominięte bez twierdzeń: 21 264 do aktów spoza korpusu, 9591 nierozstrzygniętych.
  - `lake build`: 4568 zadań, bez błędów, 8 min 49 s na Apple Silicon (G2). Odtworzenie grafu i generatora: ok. 4 min.
  - G1: `odeslania sprawdz` — 461 269 krawędzi, 0 błędów.
  - G3: w pliku próbnym Lean odrzucił `#brak` na istniejącej jednostce, twierdzenie „obowiązuje” o jednostce uchylonej i twierdzenie o nieistniejącym ustępie; poprawne twierdzenie przeszło.
  - Martwe odesłania (druga kontrola z S027): 585 pewnych (477 do jednostek uchylonych, 108 do nieistniejących) w 232 aktach, 12 868 wątpliwych. To ten sam wynik co w poprzednim projekcie, bo dane się nie zmieniły.
  - G4, próbka 20 pozycji pewnych (ziarno 20261208): 17 trafnych (85%, przedział Wilsona 64–95%). Z nich 11 to odesłania w przepisach merytorycznych do uchylonych jednostek (kandydaci na poprawkę redakcyjną w inicjatywie), a 6 to przepisy przejściowe lub o wejściu w życie, które odsyłają do jednostek uchylonych później (wada bez znaczenia praktycznego). 3 fałszywe alarmy: odesłanie w przepisie o wejściu w życie do artykułu innej, nowelizowanej ustawy (`DU/2026/203`) i dwie noty redakcyjne ISAP o zmianach z odroczonym wejściem w życie wmieszane w tekst (`DU/1996/475`, `DU/2018/1000`). Poprzedni projekt na próbce 50 miał 46 trafnych (92%).
  - Zdublowane numery: 993 jednostki w 1177 aktach. Większość to nie wady prawa, tylko dwie wersje tego samego przepisu w tekście ujednoliconym ISAP: dotychczasowa w nawiasach kwadratowych i nowa w ostrych, z odroczonym wejściem w życie (222 przy samych artykułach, 573 w plikach z takimi wersjami). Pozostałe 198 wymagają sprawdzenia w PDF-ie.
- **Porównanie z Kanadą:** tam ustawy są publikowane w XML, w którym (według naszej wiedzy, niesprawdzone) odesłania są oznaczone przez wydawcę, więc kernel sprawdza odesłania z samego źródła. U nas odesłania wyciąga z tekstu ekstraktor (precyzja ok. 87% na próbce kontrolnej z S027), więc Lean sprawdza spójność wyniku ekstraktora z indeksem jednostek, a nie sam tekst prawa.
- **Otwarte pytania:**
  - Czy rozdzielić w indeksie wersje „[…]” i „<…>” z odroczonym wejściem w życie, żeby nie były duplikatami?
  - Czy usuwać z tekstu noty redakcyjne ISAP przed ekstrakcją (dwa z trzech fałszywych alarmów w próbce)?
  - Czy z listy 585 pewnych wybrać odesłania w przepisach merytorycznych jako materiał do inicjatywy „ustawy porządkującej”?
