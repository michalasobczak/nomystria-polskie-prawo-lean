# S018 — Kontrola końcowa: czy usterka jest zasadna i czy warto się nią zająć

- **Status:** w realizacji
- **Data:** 2026-12-22
- **Powiązane:** S003 (analizy), S013 (weryfikacja Gemini), S017 (ranking usterek)

## 1. TL;DR

Claude Opus 5.6 ocenia ostatecznie każde z 2990 znalezisk: czy jest zasadne, czy nie pokrywa go inna ustawa (KPA, KPC, KC, KPK i inne) i czy warto się nim zająć. Ocenia też trafność pierwszej kontroli. Wynik trafia do `analizy/kontrola/` i do kolumny „Kontrola” w README.

## 2. Abstract

S003 dała 2990 znalezisk, a Gemini (S013) potwierdził 96% z nich. Tak wysoka zgodność nie pomaga wybrać tego, co ważne. Weryfikator S013 nie miał też dostępu do innych ustaw: oceniał sam tekst ustawy i nie mógł sprawdzić, czy lukę zamyka kodeks.

Potrzebna jest ocena, która przeszukuje cały korpus i oddziela realne problemy od drobnych i pozornych.

Historia decyzji: 2026-12-22 użytkownik zlecił kontrolę znalezisk i „kontrolę kontroli” modelem Opus 5.6, z odsianiem usterek mniejszej wagi i pokrytych innym kodeksem, wynikiem w osobnym katalogu i uzupełnieniem tabeli w README.

## 3. Objective

- **Cele:** jedna decyzja z uzasadnieniem i cytatami dla każdego znaleziska; ocena trafności werdyktu Gemini; lista problemów wartych rozpatrzenia.
- **Poza zakresem:** zmiana raportów S003, werdyktów S013 i rankingu S017; orzecznictwo, rozporządzenia i prawo UE (decyzja „sprawdzić”); projekty nowelizacji.
- **Kryteria sukcesu:** bramki G1–G6.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `prompty/kontrola-koncowa.md` | prompt 1.0 | utworzony |
| `narzedzia/kontrola.py`, `narzedzia/test_kontrola.py` | skrypt i testy | utworzony |
| `narzedzia/przebieg.py` | kolumna „Kontrola” i podsumowanie w README; parametry modelu w `uruchom_agenta` | zmieniony |
| `analizy/kontrola/DU_RRRR_POZ.json` | dane: decyzje, cytaty, SHA-256 wejść | w trakcie |
| `analizy/kontrola/DU_RRRR_POZ.md` | czytelna wersja tych samych danych | w trakcie |
| `analizy/kontrola/zestawienie.md` | liczby i lista problemów do rozpatrzenia | w trakcie |
| `analizy/kontrola/kalibracja.json` | wynik kalibracji | utworzony |

## 5. Functional Domain Changes

- **Wejście:** jedno wywołanie na ustawę. Model dostaje pełną treść znalezisk i werdykty Gemini, a ustawę i kodeksy czyta sam w `dane/`.
- **Decyzje:**

| Decyzja | Kiedy |
| --- | --- |
| rozpatrzyć | zasadna choćby w części, bez pełnego pokrycia, waga średnia lub wysoka |
| drobna | zasadna, ale małej wagi; do poprawienia przy okazji |
| odrzucić | niezasadna albo w pełni pokryta innym przepisem |
| sprawdzić | wynik zależy od aktu lub orzeczenia spoza korpusu |

- **Spójność:** skrypt odrzuca odpowiedź, w której decyzja nie zgadza się z polami (np. „rozpatrzyć” przy wadze niskiej), i pyta drugi raz.
- **Cytaty:** sprawdzane mechanicznie w korpusie. Niezgodny jest oznaczony w wyniku.
- **Waga:** nadawana od nowa; waga z S003 zostaje w polu `waga_s003`.
- **Ustalenia spoza korpusu:** wpisy z `analizy/usterki/wykluczone.csv` trafiają do zapytania.
- **Bezpieczeństwo:** jak w S003: tylko odczyt, tylko `dane/`, bez ustawień projektu i MCP, wstrzymanie przy plikach konfiguracji agentów, kontrola wzorców sekretów.
- **Kolejka:** najpierw ustawy z problemami o wadze wysokiej, 3 naraz, commit co 10 ustaw. Cron uruchamia skrypt co minutę, a blokada znika razem z procesem, więc restart maszyny nie zatrzymuje kolejki. Po limicie konta przerwa 15 minut.
- **README:** „Kontrola” pokazuje liczbę problemów wartych rozpatrzenia i wszystkich, z odsyłaczem do uzasadnień.

## 6. Critical Path

1. Prompt, skrypt, testy.
2. Pilot na 3 ustawach i kalibracja.
3. Przebieg 986 ustaw.
4. Przegląd zestawienia, zamknięcie specyfikacji.

Warunek ukończenia: każda ustawa z problemami ma wynik.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Kalibracja | co najmniej 11 z 12 fałszywych znalezisk S013 bez decyzji „rozpatrzyć” | `--kalibracja` | przebieg |
| G2 | Testy | `test_kontrola.py`, `test_weryfikacja.py`, `test_bezpieczenstwo.py` przechodzą | polecenie | przebieg |
| G3 | Kompletność | 986 ustaw i 2990 znalezisk z decyzją | `zestawienie.md` | zamknięcie |
| G4 | Dokumentacja | co najmniej 95% decyzji ma wszystkie cytaty zgodne z korpusem | `zestawienie.md` | zamknięcie |
| G5 | Wejścia nietknięte | `analizy/DU_*.md` i `analizy/weryfikacja/` bez zmian | `git diff --stat` | zamknięcie |
| G6 | Powtarzalność | druga, niezależna ocena próby 30 ustaw: zgodność „rozpatrzyć” albo nie co najmniej 80% | porównanie | zamknięcie |

## 8. Expected Outcome

- **Efekt bezpośredni:** krótsza lista problemów, każdy z uzasadnieniem, dlaczego warto się nim zająć.
- **Efekt mierzalny:** liczba decyzji każdego rodzaju, powody odrzuceń, trafność Gemini.
- **Skutki uboczne:** przebieg zużywa limit konta Claude.
- **Wycofanie:** usunięcie wpisu crona i `analizy/kontrola/`; kolumna w README pokaże „czeka”.

## 9. Additional Information

- **Ograniczenie:** to nadal ocena AI, niesprawdzona przez prawnika. Autor znalezisk (Opus 5.5) i kontroler (Opus 5.6) pochodzą od jednego dostawcy, więc mogą mieć wspólne błędy.
- **Ograniczenie:** kontroler zna werdykt Gemini, więc ocena nie jest ślepa. Prompt podaje, że Gemini potwierdził 96% znalezisk, żeby nie traktować zgody jako dowodu.
- **Odrzucone alternatywy:** ocena bez narzędzi, jak w S013 (nie sprawdzi innych kodeksów); samo filtrowanie po wadze z S003 (nie wykryje pokrycia innym przepisem).
- **Pilot i kalibracja (2026-12-22):** G1: 12 z 12 odrzuconych, każde z przepisem, który pominięto. Pilot na DU/1998/578, DU/2023/1972 i DU/2025/1540: 14 znalezisk, 7 rozpatrzyć, 5 drobnych, 2 odrzucone, wszystkie cytaty zgodne, około minuty na ustawę.
