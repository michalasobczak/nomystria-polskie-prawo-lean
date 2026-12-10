# S006 — przegląd wszystkich 585 pewnych martwych odesłań

- **Status:** dostarczona
- **Data:** 2026-12-10
- **Powiązane:** S004 (formalizacja strukturalna, lista martwych odesłań, próbka G4)

## 1. TL;DR

Każde z 585 pewnych martwych odesłań z S004 dostaje werdykt: trafne w przepisie merytorycznym (kandydat na poprawkę), trafne bez skutku praktycznego, fałszywy alarm z przyczyną albo niepewne. Wynik trafia do `lean/wyniki/martwe-odeslania-przeglad.{json,md}`. Zgodność metody sprawdzamy na próbce 20 pozycji z S004, a każdą pozycję porównujemy z urzędowym tekstem jednolitym z Dziennika Ustaw.

## 2. Abstract

S004 podał 585 pewnych martwych odesłań i oszacował ich trafność na próbce 20 pozycji (17 trafnych, 85%, przedział Wilsona 64–95%). Liczba 585 jest więc górną granicą, a nie listą gotowych poprawek. Próbka pokazała też, że trafne odesłania dzielą się na dwie grupy: w przepisach merytorycznych (11 z 17) i w przepisach o wejściu w życie lub przejściowych (6 z 17), gdzie wada nie ma znaczenia praktycznego.

Ta zmiana rozszerza przegląd z próbki na całą listę, żeby podać liczbę kandydatów na poprawkę zamiast szacunku i przyczyny fałszywych alarmów. Przegląd czyta lokalny tekst ujednolicony (ISAP, nieurzędowy, z PDF typu U przekonwertowanego do Markdown), więc wynik porównujemy jeszcze z tekstem jednolitym ogłoszonym w Dzienniku Ustaw. Nie zastępuje to oceny prawnika.

Dwa teksty a stan prawny: tekst ujednolicony ISAP uwzględnia zmiany do swojej daty, ale nie jest urzędowy. Tekst jednolity (obwieszczenie Marszałka Sejmu) jest urzędowy, ale pokazuje stan na dzień obwieszczenia i nie zawiera zmian późniejszych. Uchylenie widoczne w tekście jednolitym jest więc potwierdzone urzędowo; jednostka obecna w tekście jednolitym, a uchylona w ujednoliconym, mogła zostać uchylona po obwieszczeniu.

## 3. Objective

- **Cele:**
  - Skrypt `narzedzia/przeglad_odeslan.py`: tryb `kontekst` (fragment źródła z nagłówkiem rozdziału i przypisami, fragment celu, paczki po 75 pozycji) i tryb `zestaw` (kontrola kompletności, pliki wynikowe).
  - Skrypt `narzedzia/sprawdz_eli.py`: dla każdej pozycji PDF ostatniego tekstu jednolitego aktu celu i aktu źródłowego z API ELI (plik typu O), tekst przez `pdftotext`, stan jednostki celu i obecność cytatu w źródle.
  - Werdykt i uzasadnienie dla każdej z 585 pozycji.
  - `lean/wyniki/martwe-odeslania-przeglad.json` i `.md`; podsumowanie w README.
- **Poza zakresem:** pozycje wątpliwe (12 868); sprawdzanie zmian ogłoszonych po tekście jednolitym (ustawy zmieniające); treść poprawek; zmiana ekstraktora.
- **Kryteria sukcesu:** G1–G4 zaliczone.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `narzedzia/przeglad_odeslan.py` | kod | do utworzenia |
| `narzedzia/sprawdz_eli.py` | kod | do utworzenia |
| `lean/wyniki/martwe-odeslania-przeglad.json`, `.md` | dane | do utworzenia |
| `lean/wyniki/s006/` | dane | do utworzenia: werdykty agentów, próbki i oceny kontrolne do odtworzenia G1–G3 |
| `README.md`, `README.en.md`, `CHANGELOG.md` | dokument | do zmiany |

## 5. Functional Domain Changes

Werdykty:

- **trafne_merytoryczne:** przepis źródłowy obowiązuje i nadal ma zastosowanie, a cel jest uchylony albo nie istnieje. Także gdy cel jest jednym z elementów wyliczenia lub skrajem zakresu.
- **trafne_bez_skutku:** cel rzeczywiście jest martwy, ale źródło to przepis o wejściu w życie, przepis zmieniający albo przepis przejściowy wyraźnie wyczerpany (dotyczy zamkniętego okresu lub zdarzeń przeszłych).
- **falszywy_alarm** z przyczyną: `ekstrakcja` (odesłanie wskazuje inny akt, inne brzmienie albo inny adres niż odczytany), `nota_redakcyjna` (nota ISAP w tekście), `konwersja` (cel istnieje, zgubiony przy konwersji), `wersje` (podwójne brzmienie, zmiana z odroczonym wejściem w życie), `inne`.
- **niepewne:** lokalny tekst nie wystarcza do rozstrzygnięcia.

Przypadki brzegowe: przepis przejściowy, który nadal działa (np. świadczenia dla osób z dawnymi uprawnieniami), jest merytoryczny. Odesłanie do przepisu, który przeniesiono pod inny numer, jest trafne (martwe pod starym numerem). Wadliwy adres w samym tekście ustawy (ustęp w artykule bez ustępów, „ust. 8b” zamiast „art. 8b”) to wada tekstu prawa, więc odesłanie jest trafne; fałszywy alarm oznacza tylko, że automat źle odczytał poprawny tekst.

Sprawdzenie w tekście jednolitym: dla trafnych potwierdzeniem jest cel uchylony w tekście jednolitym albo nieobecny (to drugie tylko wtedy, gdy i w tekście ujednoliconym go nie ma; gdy tam jest „(uchylony)”, brak w tekście jednolitym traktujemy jako błąd odczytu). Dla fałszywych alarmów z konwersji i not redakcyjnych potwierdzeniem jest cel istniejący; spłaszczony indeks górny („§ 21”) sprawdzamy jako „§ 2[1]”. Fałszywych alarmów z ekstrakcji nie sprawdzamy, bo odczytany cel nie jest celem odesłania. Obwieszczenie zaczyna się od przepisów nieobjętych tekstem jednolitym, więc tekst ustawy czytamy od „Załącznik do obwieszczenia”.

## 6. Critical Path

1. `kontekst` dla 585 pozycji, 8 paczek.
2. Klasyfikacja paczek przez agentów AI według reguł z sekcji 5; wynik w JSONL.
3. G2 na próbce S004, wyrywkowa kontrola niezależna (G3).
4. `zestaw`, potem `sprawdz_eli.py` (G5).
5. Podsumowanie w README.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Kompletność | 585 werdyktów, każdy z dozwolonej listy, fałszywe alarmy z przyczyną | `zestaw` kończy się bez błędu | publikację |
| G2 | Zgodność z próbką S004 | 3 fałszywe alarmy z S004 oznaczone jako fałszywe; co najmniej 16 z 17 trafnych jako trafne | porównanie z sekcją 9 S004 | publikację |
| G3 | Kontrola wyrywkowa | ponowna ocena 20 losowych pozycji spoza próbki; rozbieżności opisane | przegląd w tekście ustaw | publikację |
| G4 | Uczciwy opis | README i plik wynikowy mówią, że ocenę wykonała AI bez przeglądu prawnika | lektura | publikację |
| G5 | Tekst jednolity | żadna pozycja nie jest sprzeczna z tekstem jednolitym; pozycje niepotwierdzone i nieustalone są oznaczone w pliku wynikowym | `sprawdz_eli.py` | publikację |

## 8. Expected Outcome

- Liczba kandydatów na poprawkę porządkującą zamiast szacunku z próbki.
- Lista fałszywych alarmów z przyczyną, wejście do poprawy ekstraktora.
- Wycofanie: usunięcie plików wynikowych; lista z S004 bez zmian.

## 9. Additional Information

- Odrzucone: HTML z API ELI. To tekst w brzmieniu pierwotnym (z dnia ogłoszenia), a nie ujednolicony, więc nie pokazuje uchyleń; teksty jednolite są w ELI tylko jako PDF.
- Wyniki (2026-12-10):
  - 585 pozycji: 212 trafnych w przepisach merytorycznych (109 ustaw), 310 trafnych bez skutku praktycznego, 63 fałszywe alarmy (ekstrakcja 46, konwersja 11, nota redakcyjna 6). Trafność 522/585 = 89% (S004 na próbce: 85%).
  - G1: 585 werdyktów (8 paczek, agenty AI). Werdykty dla wadliwych adresów w tekście ustawy ujednolicono po fakcie (4 pozycje z „fałszywy alarm / inne” na trafne).
  - G2: 20 z 20 pozycji próbki S004 z tym samym podziałem na trafne i fałszywe alarmy (3 fałszywe alarmy rozpoznane). Podział trafnych na merytoryczne i bez skutku jest ostrożniejszy niż w S004 (7 i 10 zamiast 11 i 6).
  - G3: 20 z 20 pozycji spoza próbki w granicach mojej niezależnej oceny, 19 z 20 zgodnych z pierwszym wyborem.
  - G5: trafne merytoryczne 207 potwierdzonych z 212 (3 zmiany po tekście jednolitym, 2 nieustalone: brak tekstu jednolitego, indeks górny w adresie); trafne bez skutku 284 z 310 (11 zmian po tekście jednolitym, 15 nieustalonych, głównie brak tekstu jednolitego); fałszywe alarmy z konwersji i not redakcyjnych 12 potwierdzonych z 17 (2 zmiany po tekście jednolitym, 3 nieustalone). Sprzecznych: 0. Cytat odesłania znaleziony w tekście jednolitym źródła w 520 z 529 pozycji, dla których ten tekst istnieje.
- Odtworzenie: werdykty agentów i pliki kontrolne są w [`lean/wyniki/s006/`](../lean/wyniki/s006/); `przeglad_odeslan.py zestaw lean/wyniki/s006` odtwarza plik wynikowy bajt w bajt, `przeglad_odeslan.py kontrole` powtarza G2 i G3.
- Otwarte: pozycje „zmiany po tekście jednolitym” można potwierdzić w ustawach zmieniających (ELI: „Akty zmieniające”); ocena „merytoryczne / bez skutku” przy przepisach przejściowych bez terminu jest graniczna.
