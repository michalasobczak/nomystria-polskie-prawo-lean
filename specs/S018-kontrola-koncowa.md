# S018 — Kontrola końcowa: czy usterka jest zasadna i czy warto się nią zająć

- **Status:** dostarczona (bez G6)
- **Data:** 2026-12-22
- **Powiązane:** S003 (analizy), S013 (weryfikacja Gemini), S017 (ranking usterek)

## 1. TL;DR

Claude Opus 5.6, GPT-6.3 Astra i Mistral Large 4 oceniają ostatecznie 2990 znalezisk, każdą ustawę jeden model: czy jest zasadne, czy nie pokrywa go inna ustawa (KPA, KPC, KC, KPK i inne) i czy warto się nim zająć. Oceniają też trafność pierwszej kontroli. Wynik trafia do `analizy/kontrola/` i do kolumny „Kontrola” w README.

## 2. Abstract

S003 dała 2990 znalezisk, a Gemini (S013) potwierdził 96% z nich. Tak wysoka zgodność nie pomaga wybrać tego, co ważne. Weryfikator S013 nie miał też dostępu do innych ustaw: oceniał sam tekst ustawy i nie mógł sprawdzić, czy lukę zamyka kodeks.

Potrzebna jest ocena, która przeszukuje cały korpus i oddziela realne problemy od drobnych i pozornych.

Historia decyzji: 2026-12-22 użytkownik zlecił kontrolę znalezisk i „kontrolę kontroli” modelem Opus 5.6, z odsianiem usterek mniejszej wagi i pokrytych innym kodeksem, wynikiem w osobnym katalogu i uzupełnieniem tabeli w README. Tego samego dnia, po pierwszych około 150 ustawach ocenionych przez Claude, zlecił podział reszty kolejki między Claude, GPT (konto „Codex 2”) i Mistrala, żeby przyspieszyć przebieg.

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
| `README.md` | sekcja „Co znalazła pogłębiona kontrola?”, krok 2b na diagramie | zmieniony |
| `analizy/kontrola/DU_RRRR_POZ.json` | dane: decyzje, cytaty, SHA-256 wejść | utworzony |
| `analizy/kontrola/DU_RRRR_POZ.md` | czytelna wersja tych samych danych | utworzony |
| `analizy/kontrola/zestawienie.md` | liczby i lista problemów do rozpatrzenia | utworzony |
| `analizy/kontrola/kalibracja-{claude,codex,mistral}.json` | wynik kalibracji każdego modelu | utworzony |
| `analizy/kontrola/porownanie-{codex,mistral}.json` | decyzje modelu obok decyzji Claude dla tych samych ustaw | utworzony |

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
- **Podział:** trzy modele biorą ustawy ze wspólnej kolejki, każdy z wysiłkiem „medium” i tym samym promptem. Model jest zapisany w wyniku każdej ustawy, a `zestawienie.md` pokazuje rozkład decyzji osobno dla każdego modelu.
- **Bezpieczeństwo:** Claude jak w S003: tylko odczyt, tylko `dane/`, bez ustawień projektu i MCP, wstrzymanie przy plikach konfiguracji agentów, kontrola wzorców sekretów. GPT działa w piaskownicy Codex bez sieci, Mistral w Vibe tylko z narzędziami do czytania i szukania; oba na kopii `dane/` poza repozytorium.
- **Kolejka:** najpierw ustawy z problemami o wadze wysokiej, do 22 naraz (Claude 2, GPT 8, Mistral 12), commit co 10 ustaw. Cron uruchamia skrypt co minutę, a blokada znika razem z procesem, więc restart maszyny nie zatrzymuje kolejki. Po limicie konta albo 4 błędach z rzędu model ma 15 minut przerwy, a pozostałe pracują dalej.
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
| G1 | Kalibracja | co najmniej 11 z 12 fałszywych znalezisk S013 bez decyzji „rozpatrzyć”, osobno dla każdego modelu | `--kalibracja SILNIK` | przebieg |
| G2 | Testy | `test_kontrola.py`, `test_weryfikacja.py`, `test_bezpieczenstwo.py` przechodzą | polecenie | przebieg |
| G3 | Kompletność | 986 ustaw i 2990 znalezisk z decyzją | `zestawienie.md` | zamknięcie |
| G4 | Dokumentacja | co najmniej 95% decyzji ma wszystkie cytaty zgodne z korpusem | `zestawienie.md` | zamknięcie |
| G5 | Wejścia nietknięte | `analizy/DU_*.md` i `analizy/weryfikacja/` bez zmian | `git diff --stat` | zamknięcie |
| G6 | Powtarzalność | druga, niezależna ocena próby 30 ustaw: zgodność „rozpatrzyć” albo nie co najmniej 80% | porównanie | zamknięcie |

## 8. Expected Outcome

- **Efekt bezpośredni:** krótsza lista problemów, każdy z uzasadnieniem, dlaczego warto się nim zająć.
- **Efekt mierzalny:** liczba decyzji każdego rodzaju, powody odrzuceń, trafność Gemini.
- **Skutki uboczne:** przebieg zużywa limity kont Claude, Codex 2 i Mistral.
- **Wycofanie:** usunięcie wpisu crona i `analizy/kontrola/`; kolumna w README pokaże „czeka”.

## 9. Additional Information

- **Ograniczenie:** to nadal ocena AI, niesprawdzona przez prawnika. Autor znalezisk (Opus 5.5) i kontroler (Opus 5.6) pochodzą od jednego dostawcy, więc mogą mieć wspólne błędy.
- **Ograniczenie:** modele nie są jednakowo surowe. Na tych samych ustawach „rozpatrzyć” dostało u GPT 49 z 70 problemów (Claude 39), a u Mistrala 25 z 34 (Claude 19). Różnice dotyczą głównie granicy „drobna” – „rozpatrzyć”, więc liczby z ustaw ocenionych przez różne modele nie są w pełni porównywalne.
- **Ograniczenie:** kontroler zna werdykt Gemini, więc ocena nie jest ślepa. Prompt podaje, że Gemini potwierdził 96% znalezisk, żeby nie traktować zgody jako dowodu.
- **Odrzucone alternatywy:** ocena bez narzędzi, jak w S013 (nie sprawdzi innych kodeksów); samo filtrowanie po wadze z S003 (nie wykryje pokrycia innym przepisem).
- **Pilot i kalibracja (2026-12-22):** G1: 12 z 12 odrzuconych, każde z przepisem, który pominięto. Pilot na DU/1998/578, DU/2023/1972 i DU/2025/1540: 14 znalezisk, 7 rozpatrzyć, 5 drobnych, 2 odrzucone, wszystkie cytaty zgodne, około minuty na ustawę.
- **Dopuszczenie GPT i Mistrala (2026-12-22):** kalibracja 12 z 12 u obu. Zgodność z Claude w podziale „rozpatrzyć” albo nie: GPT 56 z 70 (80%, 15 ustaw), Mistral 28 z 34 (82%, 8 ustaw). Problemy ze wszystkimi cytatami zgodnymi: GPT 70 z 70, Mistral 32 z 34. Próg jak w G6: 80%; GPT spełnia go na styk.
- **Środki konta GPT (2026-12-22, 13:08):** konto „Codex 2” wyczerpało środki po kilkunastu ustawach. Skrypt ponawia je co 15 minut, a resztę kolejki oceniają Claude i Mistral.
- **Koniec przebiegu (2026-12-22, 15:46):** G3 zaliczona: 986 ustaw i 2990 znalezisk z decyzją. G4 zaliczona: 2880 z 2990 (96%). G5 zaliczona: `git diff` nie pokazuje zmian w raportach S003 i werdyktach S013. G6 (powtórna ocena 30 ustaw) niewykonana: użytkownik zamknął specyfikację bez niej, więc powtarzalność decyzji pozostaje niezmierzona.
- **Waga zawyżona (2026-12-22):** ponowne sprawdzenie DU/1989/106 Z1 (25 województw przy 16 istniejących) pokazało, że usterka jest zasadna, ale jej waga powinna być średnia. Kontrola pominęła odczytanie, w którym próg dotyczy obszarów 25 dawnych województw, a problem obejmuje tylko nowe związki ogólnokrajowe. Zapisana decyzja pozostaje bez zmian; przykład usunięto z README.
