# S014 — Strona katalogu pojęć (lokalna)

- **Status:** w realizacji
- **Data:** 2026-12-11
- **Powiązane:** S009 (katalog pojęć), S010 (klasyfikacja zapisów)

## 1. TL;DR

Jeden plik HTML do przeglądania 11 426 przyjętych wpisów katalogu pojęć: wyszukiwanie i filtry, karta wpisu z przykładem i rozkładem w czasie oraz trzy mapy cieplne (warstwy, typy, składniki według dekady). Plik generuje skrypt z katalogu i korpusu, otwiera się lokalnie w przeglądarce bez serwera i bez sieci. Wynik sprawdzamy testami zgodności liczb z katalogiem i powtarzalności.

## 2. Abstract

Katalog pojęć (S009) jest plikiem CSV z 18 309 wierszami. Da się go czytać w arkuszu, ale nie widać w nim struktury: które role mają najwięcej sygnałów, jakie zwroty są dwuznaczne, jak język ustaw zmieniał się w czasie.

Strona ma pokazać katalog człowiekowi, który nie zna kodu: najpierw samemu użytkownikowi projektu, później ewentualnie publicznie. Na razie działa lokalnie, decyzja o publikacji (GitHub Pages, własna domena) zapada osobno.

Historia decyzji: 2026-12-11 użytkownik poprosił o stronę z przeglądaniem i filtrowaniem wpisów, „może drzewem, mapą”. Na start widoki: przeglądarka, drzewo ról, ciekawostki (później zmienione, zob. sekcja 9). Mapa dwuznaczności w drugim kroku, widok ustawy pokolorowanej typami po S010. Strona na razie lokalnie.

## 3. Objective

- **Cele:**
  - przeglądarka wpisów: wyszukiwanie po zwrocie, filtry roli (typ, składnik), warstwy i liczby wystąpień, sortowanie;
  - karta wpisu: role, uzasadnienie z przeglądu, przykład z ustawy z adresem i linkiem do ISAP, liczba ustaw, rozkład wystąpień według dekady uchwalenia ustawy, ustawy z największą liczbą wystąpień;
  - mapy cieplne: osobno warstwy, typy i składniki × dekada uchwalenia ustawy; komórka to odsetek fragmentów z tej dekady ze zwrotem-sygnałem; klik ustawia filtr w przeglądarce.
- **Poza zakresem:** serwer, publikacja w internecie, edycja katalogu ze strony, mapa dwuznaczności (krok 2), widok ustawy z typami (po S010), wersja angielska.
- **Kryteria sukcesu:** plik otwiera się z dysku bez sieci; liczby na stronie zgadzają się z `katalog.csv` i `pokrycie.json`; dwa przebiegi generatora dają identyczny plik.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `strona/buduj.py` | kod: generator danych i strony (Python, biblioteka standardowa) | do utworzenia |
| `strona/szablon.html` | kod: wygląd i logika strony (HTML, CSS, JavaScript bez bibliotek zewnętrznych) | do utworzenia |
| `strona/test_strona.py` | kod: testy (`unittest`) | do utworzenia |
| `strona/katalog-pojec.html` | wynik generowany, poza repozytorium (`.gitignore`) | generowany |
| `katalog-pojec/`, `dane/` | wejście | bez zmian |

## 5. Functional Domain Changes

- Generator wczytuje fragmenty i katalog tak samo jak `katalog-pojec/pokrycie.py` (te same funkcje dopasowania), więc liczby fragmentów na stronie są liczone tą samą metodą co pokrycie S009.
- Dla każdego przyjętego wpisu liczy: fragmenty z trafieniem, liczbę ustaw, rozkład trafień według dekady uchwalenia ustawy (przed 1990, 1990–1999, 2000–2009, 2010–2019, od 2020) i trzy ustawy z największą liczbą trafień. Przykład i liczba wystąpień pochodzą z `katalog.csv`.
- Dekada liczona jest po dacie uchwalenia, a tekst to brzmienie aktualne po nowelizacjach; strona mówi o tym przy wykresach.
- Dane są wpisane do pliku HTML jako JSON. Strona nie pobiera niczego z sieci; odnośniki do ISAP otwierają się tylko po kliknięciu.
- Tekst z katalogu trafia do strony wyłącznie przez `textContent` (bez interpretacji HTML).

## 6. Critical Path

1. Generator danych i szablon z przeglądarką wpisów.
2. Mapy cieplne.
3. Testy, dwa przebiegi z porównaniem SHA-256.
4. Przegląd strony przez użytkownika.

Warunek ukończenia: bramki G1–G6 zaliczone.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Zgodność z katalogiem | liczba wpisów i ich role na stronie równe przyjętym wpisom `katalog.csv` | test | commit |
| G2 | Determinizm | dwa przebiegi generatora dają identyczny plik (SHA-256) | test | commit |
| G3 | Bez sieci | strona nie zawiera adresów ładowanych automatycznie (`src`, `fetch`, `import` z `http`) | test | commit |
| G4 | Bez wstrzykiwania HTML | tekst wpisów wstawiany przez `textContent`, brak `innerHTML` z danymi | test i przegląd kodu | commit |
| G5 | Spójność liczb | suma fragmentów według dekad wpisu równa jego liczbie fragmentów | test | commit |
| G6 | Wejście bez zmian | `dane/`, `katalog-pojec/` i parser S004 bez zmian | `git diff` | commit |

## 8. Expected Outcome

- Jeden plik HTML (kilka MB) do otwarcia w przeglądarce.
- Mierzalnie: 11 426 wpisów, 25 ról, 12 warstw dostępnych w filtrach.
- Skutki uboczne: brak; generator tylko czyta repozytorium.
- Wycofanie: usunięcie `strona/` i wiersza w README.

## 9. Additional Information

- Odrzucone alternatywy: serwer z bazą danych (zbędny dla 11 tys. wpisów), framework JavaScript i biblioteki wykresów z CDN (strona ma działać bez sieci), osobny plik JSON (przeglądarka blokuje jego odczyt z dysku bez serwera).
- Weryfikacja G2: `python3 strona/buduj.py` dwa razy i `sha256sum` wyniku; 2026-12-11 sumy identyczne.
- Weryfikacja działania: brak przeglądarki na maszynie, więc strona uruchomiona w jsdom (Node.js w katalogu tymczasowym): wszystkie widoki, filtry, karta i mapy bez błędów skryptu. Podświetlenie zwrotu w przykładzie działa w 86% wpisów (reszta to głównie wyrazy dzielone przeniesieniem z PDF).
- 2026-12-11: same kody „W1”…„W12” były niezrozumiałe, więc filtry pokazują nazwę warstwy („W3 · czasowniki: stosuje|stosują”), a karta zwrotu i zakładka „O katalogu” – opis z przykładami (`WARSTWY_OPIS` w `buduj.py`); warstwy w kolejności W1…W12.
- 2026-12-12: usunięta mapa kafelkowa ról. Sumowała dwie osobne klasyfikacje (typ i składnik) i nakładające się zbiory (fragment ma często kilka ról) w jedną całość: kafle dawały razem 276% fragmentów. Zamiast niej widok „Drzewo ról” z wyjaśnieniem, tabelą „ile typów / składników ma fragment” (`ile_rol` w danych) i paskami w skali 0–100% fragmentów, osobno dla typów i składników.
- 2026-12-12: usunięte zakładki „Ciekawostki” i „O katalogu” (decyzja użytkownika) wraz z ich danymi w `buduj.py`; opisy warstw zostają w filtrach i karcie zwrotu. Kafelek na górze pokazuje odsetek fragmentów z własnym zwrotem-sygnałem typu (64,3%), tak jak drzewo, a nie 97,5% z dziedziczeniem po wprowadzeniu wyliczenia.
- 2026-12-12: drzewo ról zastąpione trzema mapami cieplnymi (decyzja użytkownika): warstwy, typy i składniki × dekada uchwalenia (`mapy` w danych: liczby fragmentów z sygnałem według dekady; warstwy liczone z tytułami, role bez). Układ strony: tytuł, zakładki i liczby w jednym niskim pasku; filtry, lista i karta na całą wysokość okna, każda przewijana osobno.
- 2026-12-12: z mapy typów usunięty wiersz „uchylony”: katalog (S009) pomija jednostki uchylone (16 263 fragmentów, 3,1%), więc sygnał „uchylony” trafia tylko w tytuły i pojedyncze resztki tekstu (316 fragmentów) i pokazywał mylące 0,0%.
- Podgląd lokalny: `python3 -m http.server` w katalogu z samą stroną (`~/nomystria-strona/www/index.html` → dowiązanie do `strona/katalog-pojec.html`), port 8014. Maszyna nie ma systemd, więc od 2026-12-12 serwer pilnuje cron: co minutę `~/nomystria-strona/uruchom.sh`, który przez `flock -n` uruchamia serwer tylko wtedy, gdy nie działa. Po zmianie katalogu stronę trzeba przebudować (`python3 strona/buduj.py`); serwer podaje nowy plik bez restartu.
- Otwarte pytania: publikacja i adres; czy pokazywać też wpisy odrzucone.
