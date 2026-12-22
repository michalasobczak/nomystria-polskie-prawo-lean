# S017 — Ranking typowych usterek ustaw

- **Status:** dostarczona
- **Data:** 2026-12-22
- **Powiązane:** S002 (kategorie wad), S003 (analizy ustaw), S013 (weryfikacja Gemini)

## 1. TL;DR

Każde z 2990 znalezisk z analiz S003 dostaje jeden z 23 typów usterki. Typy są uszeregowane według łącznego impaktu, czyli liczebności i wagi razem. Wynikiem jest lista, na podstawie której użytkownik zdecyduje, co dalej.

## 2. Abstract

S003 zakończyła się 2026-12-21: 1176 ustaw, 2990 znalezisk. Każde ma jeden z 7 kodów kategorii z promptu S002 (`NSP`, `LOG`, `LUKA`, `PROC`, `ODS`, `ODP`, `SPRZ`). Kody są zbyt ogólne, żeby wskazać powtarzalne błędy: `LUKA` obejmuje zarówno brak zastępstwa prezesa urzędu, jak i pominiętą grupę uprawnionych, a naprawia się je inaczej.

Potrzebna jest lista na poziomie „co konkretnie ustawodawca robi źle i jak często”.

Historia decyzji: 2026-12-22 użytkownik zlecił przegląd wszystkich uwag i ranking typowych usterek według impaktu i liczebności. Zlecenie wskazywało numer S016, ale ten numer ma już specyfikacja kompilacji Lake z 2026-12-14, stąd S017.

## 3. Objective

- **Cele:**
  - typologia usterek ułożona na podstawie treści znalezisk;
  - jeden typ główny dla każdego znaleziska;
  - ranking typów z liczebnością, wagą i przykładami.
- **Poza zakresem:** zmiana raportów w `analizy/`, zmiana wag i werdyktów, ocena prawna znalezisk, decyzja o użyciu rankingu (osobny krok po przeglądzie listy z użytkownikiem).
- **Kryteria sukcesu:** bramki G1–G5.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `analizy/DU_*.md` | wejście: nagłówki `### Zn. tytuł [KOD, waga, pewność]` | bez zmian |
| `analizy/weryfikacja/DU_*.json` | wejście: werdykt Gemini | bez zmian |
| `analizy/usterki/typy.csv` | typologia: kod, nazwa, kryterium | utworzony |
| `analizy/usterki/przypisania.csv` | typ każdego znaleziska | utworzony |
| `analizy/usterki/wykluczone.csv` | znaleziska obalone po sprawdzeniu źródeł | utworzony |
| `analizy/usterki/ranking.md` | ranking i przykłady | utworzony |
| `narzedzia/ranking_usterek.py` | liczenie rankingu z przypisań | utworzony |

## 5. Functional Domain Changes

- **Typologia:** 23 typy (`T01`–`T24` bez `T06`) i `T99` („Inne”), ułożone po przeczytaniu wszystkich 42 znalezisk o wadze wysokiej i próby 286 pozostałych, z każdej kategorii.
- **Typ główny:** wada, którą ustawodawca musiałby naprawić, a nie jej skutek uboczny. Przy kilku wadach w tytule decyduje pierwsza.
- **Przypisanie:** modele Claude czytają tytuły znalezisk, a przy niejasnym tytule treść raportu. Etykiety są zapisane jako dane.
- **Liczenie:** skrypt nie używa sieci ani modelu. Ten sam `przypisania.csv` daje zawsze ten sam `ranking.md`.
- **Impakt znaleziska:** waga wysoka 9, średnia 3, niska 1. Wzór ustalono przed przypisaniem typów.
- **Znaleziska odrzucone przez Gemini** (`ODRZUCAM`) są w przypisaniach, ale nie liczą się do rankingu, tak samo jak pozycje z `wykluczone.csv`. `NIEPEWNE` się liczą.
- **Kolejność:** suma impaktu malejąco, przy remisie liczebność. Suma łączy oba kryteria użytkownika. Tabela pokazuje tylko ilość i podział na wagi (decyzja użytkownika, 2026-12-22).

## 6. Critical Path

1. Wyciągnięcie znalezisk z raportów.
2. Typologia z próby.
3. Przypisanie typów w 6 partiach i niezależna próba kontrolna 240 znalezisk.
4. Porównanie próby, korekta typologii, przegląd typów wszystkich 42 znalezisk o wadze wysokiej.
5. Ranking i lista dla użytkownika.

Warunek ukończenia: bramki zaliczone, lista przekazana użytkownikowi.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Kompletność | każde z 2990 znalezisk ma dokładnie jeden typ z `typy.csv` | `narzedzia/ranking_usterek.py` | publikację |
| G2 | Zgodność wag | liczby według wagi zgodne z README: 42 / 1986 / 962 | `narzedzia/ranking_usterek.py` | publikację |
| G3 | Powtarzalność typów | zgodność z niezależną próbą 240 znalezisk co najmniej 70% | porównanie etykiet | publikację |
| G4 | Pojemność typologii | `T99` najwyżej 3% znalezisk | `narzedzia/ranking_usterek.py` | publikację |
| G5 | Raporty nietknięte | `analizy/DU_*.md` i `analizy/weryfikacja/` bez zmian | `git diff --stat` | commit |

## 8. Expected Outcome

- **Efekt bezpośredni:** `analizy/usterki/ranking.md`.
- **Efekt mierzalny:** liczba znalezisk każdego typu z podziałem na wagi.
- **Skutki uboczne:** brak; raporty i tabela w README się nie zmieniają.
- **Wycofanie:** usunięcie `analizy/usterki/` i skryptu.

## 9. Additional Information

- **Ograniczenie:** ranking opisuje to, co znalazła analiza AI, a nie wszystkie wady prawa. Znaleziska nie są sprawdzone przez prawnika, a wagę nadał model.
- **Ograniczenie:** martwe odesłania wykryte w Lean (S006–S008) liczy się osobno i nie wchodzą do rankingu.
- **Odrzucone alternatywy:**
  - ranking samych 7 kodów z S002: zbyt ogólny;
  - przypisanie wyrażeniami regularnymi: tytuły są zbyt różnorodne;
  - kilka typów na znalezisko: utrudnia porównanie udziałów.
- **Otwarte pytanie:** co zrobić z rankingiem. Decyzja użytkownika po przeglądzie listy.
- **Przebieg (2026-12-22):**
  - Typy przypisał Claude Sonnet w 6 partiach. Próbę kontrolną 240 znalezisk oznaczył niezależnie Claude Opus.
  - Zgodność w próbie: 173 z 240 (72,1%). Po połączeniu `T06` (brak skutku milczenia) z `T05` (brak terminu): 177 z 240 (73,8%). Te dwie wady często występują w jednym tytule.
  - Etykiety kontrolne są w kolumnie `typ_kontrolny`; rozbieżności nie były nadpisywane. Najczęstsza: `T14` i `T16`.
  - Po przeglądzie 42 znalezisk o wadze wysokiej zmieniono typ 5 z nich.
  - `DU/2023/1972` Z1 wykluczono jako obalone. Raport się nie zmienił.
  - Około jedna na cztery etykiety jest sporna, więc sąsiednie miejsca w rankingu o zbliżonym impakcie trzeba czytać jako równorzędne.
