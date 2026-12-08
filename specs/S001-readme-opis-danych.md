# S001 — README z opisem danych, opis i tagi repozytorium

- **Status:** dostarczona
- **Data:** 2026-12-08
- **Powiązane:** brak (pierwsza specyfikacja repozytorium z samymi tekstami ustaw)

## 1. TL;DR

Repozytorium `michalasobczak/nomystria` zawiera teraz same surowe teksty ustaw z katalogu `dane/`. Dodajemy polskie README, które opisuje zawartość, format plików, pola metadanych i ograniczenia danych. Ustawiamy też opis i tagi repozytorium na GitHubie. Zgodność README z danymi potwierdza `tests/test_readme.py`.

## 2. Abstract

Repozytorium założono od nowa 2026-12-08 jako publiczne. Ma jeden branch `main` z jednym commitem: `dane/ustawy/` (1176 ustaw), `dane/konstytucja.md` i `dane/indeks.csv`. Nie ma żadnego opisu: osoba, która trafi na repozytorium, nie wie, skąd są teksty, z jakiego dnia pochodzą ani co znaczą pola metadanych.

Poprzednie README projektu było po angielsku i opisywało głównie kod, czyli silnik, IR, graf odesłań i korpus JSON. Tych elementów nie ma w nowym repozytorium. Dane opisywała tylko krótka sekcja i tabela wszystkich aktów.

Nowe README jest po polsku i dotyczy wyłącznie danych. Zamiast tabeli 1177 aktów odsyła do `dane/indeks.csv`, które GitHub wyświetla jako tabelę z wyszukiwarką. Liczby w README trzymamy w bloku sprawdzanym testem, żeby nie rozjechały się z indeksem po aktualizacji danych.

Pracujemy według metody Rondo + Context-Driven Development (https://workwithrondo.com): specyfikacja w `specs/`, wpis w `CHANGELOG.md`, status w README i test potwierdzający bramki.

## 3. Objective

- **Cele:**
  - README po polsku: co zawiera repozytorium, skąd pochodzą teksty, stan danych, układ katalogów, format pliku (front matter i treść), opis każdego pola metadanych i każdej kolumny indeksu, statystyki, ograniczenia, status prawny tekstów.
  - `CHANGELOG.md` z pierwszym wpisem, `specs/SZABLON.md` i ta specyfikacja.
  - Opis i tagi (topics) repozytorium na GitHubie.
  - Test `tests/test_readme.py` (tylko `unittest` z biblioteki standardowej).
- **Poza zakresem:**
  - zmiany w `dane/` (treść, metadane, nazwy plików);
  - publikacja generatora danych (`skrypty/pobierz.py`) i korpusu JSON;
  - wybór licencji dla metadanych i indeksu;
  - workflow Rondo w GitHub Actions (wymaga sekretów, których nowe repozytorium nie ma).
- **Kryteria sukcesu:** wszystkie bramki z sekcji 7 zaliczone, README widoczne na stronie repozytorium, opis i tagi ustawione.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `README.md` | dokument | do utworzenia |
| `CHANGELOG.md` | dokument | do utworzenia |
| `specs/SZABLON.md` | dokument | do utworzenia (kopia z poprzedniego repozytorium) |
| `specs/S001-readme-opis-danych.md` | dokument | do utworzenia |
| `tests/test_readme.py` | kod | do utworzenia |
| `.gitignore` | kod | do utworzenia (`__pycache__`, `.DS_Store`, katalogi narzędzi lokalnych) |
| `dane/` | dane | istnieje, bez zmian |
| opis i tagi repozytorium na GitHubie | zewnętrzne | do ustawienia |

## 5. Functional Domain Changes

- **Stan obecny:** repozytorium zawiera tylko `dane/`, bez opisu, tagów i dokumentacji.
- **Stan docelowy:** strona repozytorium pokazuje polskie README. Wyszukiwarka GitHuba znajduje repozytorium po tagach.
- **Reguły:**
  - Statystyki w README (blok `<!-- STATYSTYKI:START -->` … `<!-- STATYSTYKI:END -->`) są wyliczane z `dane/indeks.csv`. Test generuje oczekiwany blok i porównuje go z README znak w znak.
  - Każde pole front matter występujące w plikach i każda kolumna indeksu ma opis w README.
  - README mówi wprost, że teksty ujednolicone nie są źródłem prawa i że wiąże wyłącznie Dziennik Ustaw.
- **Przypadki brzegowe:** pola z wartością `null` lub pustą (np. `tekst_jednolity` dla aktu bez tekstu jednolitego) opisujemy razem z ich znaczeniem. Akty, w których warstwa tekstowa PDF była nieczytelna, mają adnotację w polu `uwagi`.
- **Wpływ na dane:** brak. Żaden plik w `dane/` się nie zmienia.

## 6. Critical Path

1. Zebrać statystyki i listę pól z `dane/indeks.csv` i nagłówków plików.
2. Napisać README, CHANGELOG, szablon i tę specyfikację.
3. Napisać `tests/test_readme.py` i uruchomić `python3 -m unittest discover -s tests`.
4. Sprawdzić bramkę negatywną: `git diff --quiet origin/main -- dane`.
5. Commit na `main`, push.
6. Ustawić opis i tagi: `gh repo edit`.

Warunek ukończenia: test przechodzi, push się udał, `gh repo view` pokazuje opis i tagi.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Indeks zgodny z plikami | każdy wiersz `indeks.csv` wskazuje istniejący plik, każdy plik `.md` w `dane/` jest w indeksie, liczba = 1177 | `tests/test_readme.py` | commit |
| G2 | Statystyki aktualne | blok statystyk w README równy wyliczonemu z indeksu | `tests/test_readme.py` | commit |
| G3 | Pełny opis pól | każde pole front matter i każda kolumna indeksu ma opis w README | `tests/test_readme.py` | commit |
| G4 | Linki działają | każdy względny link w README i w `specs/` wskazuje istniejący plik | `tests/test_readme.py` | commit |
| G5 | Zastrzeżenie prawne | README zawiera zdanie, że wiąże wyłącznie Dziennik Ustaw | `tests/test_readme.py` | commit |
| G6 | Bramka negatywna: dane nietknięte | brak zmian w `dane/` względem `origin/main` sprzed zmiany | `git diff --quiet origin/main -- dane` | push |
| G7 | Opis i tagi | `gh repo view --json description,repositoryTopics` zwraca niepusty opis i co najmniej 5 tagów | polecenie | zamknięcie specyfikacji |

## 8. Expected Outcome

- **Efekt bezpośredni:** repozytorium ma polski opis danych, opis na GitHubie i tagi.
- **Efekt mierzalny:** 19 pól front matter i 24 kolumny indeksu opisane, test przechodzi.
- **Skutki uboczne:** po każdej aktualizacji `dane/` trzeba odświeżyć blok statystyk, inaczej test się nie powiedzie. To zamierzone.
- **Wycofanie:** usunięcie dodanych plików jednym commitem i `gh repo edit --description "" --remove-topic …`. Dane pozostają bez zmian.

## 9. Additional Information

- **Odrzucone alternatywy:**
  - tabela wszystkich 1177 aktów w README, jak w poprzednim projekcie: README miałoby około 1300 wierszy, a GitHub i tak wyświetla `indeks.csv` jako tabelę;
  - README po angielsku: projekt pracuje po polsku, a odbiorcą danych są przede wszystkim osoby pracujące z polskim prawem.
- **Dług techniczny i odstępstwa:**
  - Generator `dane/` (`skrypty/pobierz.py`) nie jest w tym repozytorium. Danych nie da się więc odtworzyć z samego repozytorium, wbrew zasadzie odtwarzalności z poprzedniego `MANIFEST.md` (M6). Decyzja użytkownika z 2026-12-08: publikujemy tylko surowe dane.
  - Repozytorium nie ma `MANIFEST.md`. Zasady M1–M5 dotyczące danych (jedno źródło, nienaruszona treść, uczciwe metadane, stabilna tożsamość aktu) nadal opisują to, jak dane powstały, i są streszczone w README.
- **Zależności zewnętrzne:** API ELI Sejmu (`api.sejm.gov.pl/eli`), ISAP, GitHub CLI do ustawienia opisu i tagów.
- **Otwarte pytania:**
  - Licencja indeksu i metadanych. Same teksty aktów normatywnych nie są przedmiotem prawa autorskiego (art. 4 pkt 1 ustawy o prawie autorskim i prawach pokrewnych). Wcześniejszy pakiet Hugging Face planowano na CC0 1.0. Decyzja z 2026-12-08: na razie repozytorium nie ma licencji. Wracamy do tego w osobnej specyfikacji.
  - Czy przywrócić workflow Rondo (`.github/workflows/rondo.yml`)? Wymaga sekretów `RONDO_DOCKER_AUTH_CONFIG` i `RONDO_LICENSE`.
