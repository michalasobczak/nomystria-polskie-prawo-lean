# S006 — HTML z API ELI obok tekstów w Markdown

- **Status:** dostarczona
- **Data:** 2026-12-10
- **Powiązane:** S001 (opis danych), S004 (dane nietknięte jako warunek Lean)

## 1. TL;DR

Obok pliku `dane/ustawy/RRRR/*.md` (i `dane/konstytucja.md`) kładziemy plik `.html` z API ELI Sejmu, ale tylko wtedy, gdy HTML zawiera tę samą wersję tekstu co Markdown. Dla pozostałych aktów `dane/html.csv` podaje przyczynę braku. Wersję wskazuje reguła z metadanych indeksu, a porównanie ciągów słów odrzuca HTML bez treści, inny akt i nieczytelny Markdown.

## 2. Abstract

Teksty w `dane/` powstały z PDF-ów (S001). Konwersja PDF bywa niedokładna: wyrazy przeniesione do następnego wiersza zostają rozdzielone, a przy błędnym kodowaniu czcionki polskie litery są zamienione na inne znaki (np. „paƒstw” zamiast „państw”). HTML z API ELI jest drugim, niezależnym zapisem tego samego tekstu, z jawną strukturą znaczników. Leżąc obok Markdown, pozwala sprawdzić konwersję i jest lepszym wejściem dla przyszłego zapisu strukturalnego (punkt 4 „Co dalej?” w README).

API ELI udostępnia HTML tylko dla tekstu ogłoszonego aktu, także obwieszczenia tekstu jednolitego. Nie ma HTML tekstu ujednoliconego Kancelarii Sejmu, z którego powstało 924 z 1177 plików. HTML samej ustawy to wtedy tekst z dnia ogłoszenia: dla Kodeksu cywilnego tekst z 1964 r., a Markdown ma brzmienie z 2026 r. Położenie takiego HTML obok Markdown sugerowałoby, że to ta sama treść, więc tego nie robimy.

Pomiar (sekcja 9) pokazał, że porównanie słów nie odróżnia wersji różniących się kilkoma zmianami: krótki akt w tej samej wersji, z podpisem i nagłówkiem tylko w jednym z plików, ma zgodność 0,70–0,80, a ustawa po dwóch nowelizacjach porównana ze swoim tekstem pierwotnym 0,89. Dlatego o wersji rozstrzyga reguła z metadanych ISAP (pole `brzmienie`, tekst jednolity, zmiany po nim), a porównanie jest drugą, niezależną kontrolą treści.

Zmiana odpowiada na propozycję z issue #1 (2026-12-10): HTML obok MD.

## 3. Objective

- **Cele:**
  - Skrypt `narzedzia/html_eli.py` (Python, tylko biblioteka standardowa): pobieranie z API ELI do katalogu podręcznego `.html-eli/` (poza repozytorium) i budowa bez sieci: pliki `.html` obok `.md` oraz `dane/html.csv`.
  - Plik `.html` w bajtach zwróconych przez API, bez żadnych zmian, z sumą SHA-256 w `dane/html.csv`.
  - `dane/html.csv`: jeden wiersz na każdy z 1177 aktów indeksu, w tej samej kolejności: plik HTML albo przyczyna braku.
  - Testy `narzedzia/test_html_eli.py`: reguła wersji, porównanie słów, progi zgodne z tą specyfikacją, bramki G1–G3 na danych.
- **Poza zakresem:**
  - zmiany w plikach `.md`, `dane/indeks.csv` i `lean/` (G5);
  - HTML dla tekstów ujednoliconych, których API ELI nie udostępnia;
  - poprawa konwersji PDF → Markdown na podstawie HTML (możliwa później, na danych z tej zmiany);
  - nowsze dane niż pobranie z 2026-11-05: reguła używa metadanych z indeksu, a nie bieżących z API.
- **Kryteria sukcesu:** G1–G6 zaliczone, każda nowa bramka z przebiegiem czerwonym zapisanym w sekcji 9.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `narzedzia/html_eli.py` | kod | utworzony |
| `narzedzia/test_html_eli.py` | testy (`unittest`) | utworzony |
| `dane/ustawy/RRRR/*.html`, `dane/konstytucja.html` | dane z API ELI, bajty bez zmian | utworzone tam, gdzie wersja się zgadza |
| `dane/html.csv` | zestawienie i manifest | utworzony |
| `.html-eli/` | odpowiedzi API (JSON aktu, HTML) i `pobrane.csv` | poza repozytorium (`.gitignore`) |
| `.gitattributes` | `dane/**/*.html -text -whitespace`: git nie zmienia końców linii i nie zgłasza białych znaków w plikach z API | utworzony |
| `.gitignore`, `README.md`, `CHANGELOG.md` | dokument | do zmiany |
| `dane/ustawy/**/*.md`, `dane/konstytucja.md`, `dane/indeks.csv`, `lean/` | wejście | bez zmian |

## 5. Functional Domain Changes

- **Stan obecny:** w `dane/` są tylko pliki `.md` i indeks.
- **Stan docelowy:** obok części plików `.md` leży plik `.html` z tym samym brzmieniem, a `dane/html.csv` rozlicza wszystkie 1177 aktów.

### Reguła wersji

HTML jest kandydatem tylko wtedy, gdy wskazane ELI ma w API tekst w tym samym brzmieniu co Markdown:

| `brzmienie` w indeksie | Warunek | HTML z ELI |
| --- | --- | --- |
| `pierwotne`, `pierwotne (zmieniana)` | — | aktu (`eli`) |
| `jednolite` | — | obwieszczenia (`tekst_jednolity_eli`) |
| `ujednolicone` | jest tekst jednolity, `zmian_po_tekscie_jednolitym` = 0 i `tekst_ujednolicony_z_dnia` ≥ `tekst_jednolity_z_dnia` | obwieszczenia (`tekst_jednolity_eli`) |
| `ujednolicone` | brak tekstu jednolitego, `liczba_ustaw_zmieniajacych` = 0 | aktu (`eli`) |
| `ujednolicone` | jest tekst jednolity, brak `tekst_ujednolicony_z_dnia` | brak: nie da się porównać stanu tekstu z tekstem jednolitym |
| `ujednolicone` | pozostałe | brak: HTML aktu to tekst ogłoszony, a tekst jednolity jest starszy niż Markdown |

`pierwotne (zmieniana)` dostaje HTML, bo Markdown też ma brzmienie pierwotne; S001 opisuje, że taki tekst może być nieaktualny, i to samo dotyczy HTML.

### Porównanie ciągów słów

Słowa to ciągi liter i cyfr (`\w+`) po zamianie na małe litery: w Markdown bez nagłówka YAML, w HTML bez `<head>`, `<script>` i `<style>`. Porównujemy zbiory ciągów kolejnych słów o długości `DLUGOSC_CIAGU` i liczymy dwie wartości: część ciągów Markdown obecnych w HTML (`zgodnosc_md`) i część ciągów HTML obecnych w Markdown (`zgodnosc_html`). HTML przechodzi, gdy `zgodnosc_md` ≥ `PROG_MD`, a dla tekstu aktu także `zgodnosc_html` ≥ `PROG_HTML`. HTML obwieszczenia zawiera poza tekstem ustawy treść samego obwieszczenia (wykaz zmian, przepisy nieobjęte tekstem jednolitym) i przypisy, których nie ma w tekście ujednoliconym, więc `zgodnosc_html` jest dla niego tylko informacją. Przyczyna „HTML bez tekstu aktu” oznacza HTML krótszy niż 10% słów Markdown, np. sam tytuł i „patrz oryginał”.

```text
DLUGOSC_CIAGU = 5
PROG_MD = 0.80
PROG_HTML = 0.80
```

Progi wynikają z pomiaru w sekcji 9; `test_html_eli.py` pada, gdy kod ma inne wartości niż ten blok.

### `dane/html.csv`

UTF-8, separator przecinek, jeden wiersz na akt w kolejności `dane/indeks.csv`.

| Kolumna | Opis |
| --- | --- |
| `eli`, `plik`, `brzmienie` | jak w indeksie |
| `html_eli` | ELI wskazane przez regułę wersji; puste, gdy reguła nie wskazuje żadnego |
| `html` | ścieżka pliku HTML obok Markdown; puste przy braku |
| `url` | adres w API ELI: `https://api.sejm.gov.pl/eli/acts/<html_eli>/text.html` |
| `sha256`, `bajty` | suma SHA-256 i rozmiar pliku HTML |
| `pobrano` | czas pobrania z API (UTC) |
| `zgodnosc_md`, `zgodnosc_html` | wynik porównania słów; puste, gdy porównania nie było |
| `przyczyna` | przyczyna braku HTML; puste, gdy HTML jest |

Wybór osobnego pliku zamiast kolumny w indeksie: sekcja 9.

- **Odporność na awarie API:** pobieranie ponawia zapytanie do 6 razy i wznawia się od plików już zapisanych w `.html-eli/`; budowa i sprawdzenie działają bez sieci.
- **Wpływ na dane:** tylko nowe pliki; istniejące pliki nietknięte.

## 6. Critical Path

1. `python3 narzedzia/html_eli.py --pobierz`: JSON aktu i HTML dla każdego ELI wskazanego przez regułę.
2. `python3 narzedzia/html_eli.py`: pliki `.html` i `dane/html.csv`.
3. `python3 narzedzia/html_eli.py --sprawdz` i `python3 -m unittest narzedzia/test_html_eli.py`.
4. Przebiegi czerwone G2, G3 i G5 (sekcja 9), dwa przebiegi budowy bez sieci (G4), `git diff` (G5), `lake build`.
5. README, CHANGELOG, status „dostarczona”.

Warunek ukończenia: G1–G6 zaliczone.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Kompletność | `dane/html.csv` ma 1177 wierszy w kolejności indeksu; każdy ma plik HTML albo przyczynę, nigdy oba; żaden plik `.html` w `dane/` spoza zestawienia | `html_eli.py --sprawdz` | commit |
| G2 | Zgodność wersji | `html_eli` każdego wiersza = wynik reguły wersji; każdy HTML przechodzi porównanie z sekcji 5; przebieg czerwony: Markdown Kodeksu cywilnego z HTML z 1964 r. i ustawa po dwóch zmianach z HTML tekstu pierwotnego | `html_eli.py --sprawdz`, próba ręczna | commit |
| G3 | Źródło wyłącznie ELI | każdy `url` = adres API ELI dla `html_eli`; suma i rozmiar pliku = `dane/html.csv`; przebieg czerwony: zmieniony bajt w pliku i podmieniony adres | `html_eli.py --sprawdz`, próba ręczna | commit |
| G4 | Powtarzalność | dwa przebiegi budowy bez sieci dają identyczne sumy SHA-256 wszystkich plików HTML i `dane/html.csv` | `shasum` po każdym przebiegu z zablokowaną siecią | commit |
| G5 | Regresja | `git diff --stat upstream/main -- 'dane/**/*.md' dane/indeks.csv lean` pusty; `lake build` bez błędów; testy przechodzą, a pada test progów przy innej wartości w tej specyfikacji | polecenia | publikację |
| G6 | Bramka negatywna | żaden HTML przy Markdown `ujednolicone` ze zmianami po tekście jednolitym albo bez tekstu jednolitego; `.html-eli/` nieśledzony przez git | `--sprawdz` (G2), `git status --ignored` | publikację |

## 8. Expected Outcome

- **Efekt bezpośredni:** 441 z 1177 aktów ma plik HTML obok Markdown, 736 ma przyczynę braku w `dane/html.csv`.
- **Efekt mierzalny:** liczby z `dane/html.csv` według przyczyny, rozmiar dodanych plików.
- **Skutki uboczne:** repozytorium rośnie o rozmiar plików HTML (sekcja 9). HTML aktu `pierwotne (zmieniana)` jest tak samo nieaktualny jak jego Markdown.
- **Wycofanie:** usunięcie plików `dane/**/*.html`, `dane/html.csv` i skryptu.

## 9. Additional Information

- **Odrzucone alternatywy:**
  - kolumny w `dane/indeks.csv`: zmieniają plik opisany w S001 (24 kolumny) i czytany przez `przebieg.py` i generator Lean; osobny plik z tym samym kluczem `eli` niczego istniejącego nie dotyka;
  - pole w nagłówku YAML pliku `.md`: zmienia 1177 plików danych;
  - HTML aktu przy każdym Markdown z adnotacją „inna wersja”: plik leżący obok sugeruje tę samą treść, a różnica dotyczy 924 aktów;
  - sama reguła wersji bez porównania: nie wykrywa HTML „patrz oryginał” bez treści ani nieczytelnego Markdown;
  - samo porównanie bez reguły: pomiar niżej, nie odróżnia wersji po kilku zmianach;
  - porównanie `difflib` całych tekstów: kwadratowy czas na kodeksach, a pomiar daje tę samą nakładkę rozkładów co zbiory ciągów słów.
- **Pomiar progów** (dane z indeksu, HTML pobrany z API ELI 2026-12-10):
  - tekst aktu wskazany przez regułę, 210 par: `min(zgodnosc_md, zgodnosc_html)` ≥ 0,80 w 170, 0,50–0,80 w 8, poniżej 0,50 w 32 (9 HTML bez treści; 22 Markdown nieczytelny: głównie skany tekstu ogłoszonego sprzed 1990 r. z przemieszanymi szpaltami, np. `DU/1958/72`, pojedyncze z błędnym kodowaniem czcionki, np. `DU/2008/258`: 0,086);
  - obwieszczenie wskazane przez regułę, 277 par: `zgodnosc_md` ≥ 0,80 w 271, `zgodnosc_html` w przedziale 0,10–0,99 (wykaz zmian i przypisy obwieszczenia);
  - inny akt: Markdown każdego z 441 przyjętych aktów z HTML następnego aktu w zestawieniu: najwyżej 0,646 (`DU/1997/252` z HTML `DU/1997/253`), żadna para ≥ 0,80;
  - inna wersja tego samego aktu: Markdown tekstu ujednoliconego z HTML tekstu pierwotnego, 6 par: 0,610 (Kodeks cywilny, HTML z 1964 r.) do 0,925; trzy z sześciu par przechodzą próg, dlatego wersję wyznacza reguła z metadanych, a nie porównanie.
- **Wyniki** (`dane/html.csv`, budowa 2026-12-10):
  - 441 plików HTML: 170 tekstów aktu (159 `pierwotne`, 10 `pierwotne (zmieniana)`, 1 `ujednolicone` bez zmian) i 271 obwieszczeń tekstu jednolitego (267 przy `ujednolicone`, 4 przy `jednolite`); 73,5 MB (73 475 246 bajtów), w paczce gita +6,6 MB (historia repozytorium 36,0 MB);
  - 736 bez HTML: 290 zmiany ogłoszone po tekście jednolitym, 119 tekst ujednolicony bez tekstu jednolitego (w tym Konstytucja), 2 tekst ujednolicony bez daty stanu, 279 API ELI nie udostępnia HTML dla wskazanego ELI (`textHTML: false`, w tym obwieszczenie Kodeksu cywilnego `DU/2026/795`), 37 zgodność poniżej progu, 9 HTML bez tekstu aktu;
  - G1–G3: `html_eli.py --sprawdz` bez błędów; testy: 14 przechodzi;
  - G4: dwa przebiegi budowy z siecią zablokowaną przez nieistniejący serwer pośredniczący (`http_proxy`, `https_proxy` = `127.0.0.1:9`), identyczne sumy SHA-256 442 plików (441 HTML i `dane/html.csv`);
  - G5: `git diff --stat upstream/main -- 'dane/**/*.md' dane/konstytucja.md dane/indeks.csv lean` pusty; `lake build`: 4568 zadań bez błędów, 11 min 36 s;
  - G6: 0 plików HTML przy tekście ujednoliconym ze zmianami; `.html-eli/` ignorowany przez git.
- **Przebiegi czerwone** (każdy na zmienionej kopii stanu, po nim przebudowa i powrót do sum z G4):
  - G2: Markdown Kodeksu cywilnego z HTML aktu z 1964 r. → dwa błędy: reguła wskazuje `DU/2026/795`, zgodność 0,610 / 0,740 poniżej progu;
  - G2: `DU/1992/451` (dwie zmiany) z HTML tekstu pierwotnego → błąd reguły wersji; porównanie słów (0,888 / 0,895) by go przepuściło;
  - G3: zmieniony jeden bajt w pliku HTML → błąd sumy; adres `isap.sejm.gov.pl` zamiast `api.sejm.gov.pl` → błąd adresu;
  - G1: dodatkowy plik `.html` w `dane/` → błąd pliku spoza zestawienia;
  - G5: `PROG_MD = 0.81` w tej specyfikacji → `test_progi_jak_w_specyfikacji` pada.
- **Czego bramki nie wykryją:**
  - różnicy kilku słów między HTML obwieszczenia a tekstem ujednoliconym przy zerze zmian po tekście jednolitym (np. zmiana ogłoszona przed obwieszczeniem, a wchodząca w życie po nim): porównanie jej nie odróżni, a reguła ufa metadanym ISAP;
  - błędów konwersji Markdown poniżej progu: HTML przechodzi, ale różnice zostają w Markdown;
  - zmian w API ELI po pobraniu: HTML jest zapisem z dnia `pobrano`;
  - prawdziwości przyczyny braku i zapisanych wartości zgodności: `--sprawdz` ich nie weryfikuje, sprawdza je tylko budowa z `.html-eli/`;
  - treści obecnej tylko w Markdown, np. załącznika nieobecnego w HTML (`DU/2019/848`: 410 słów tabeli).
- **Zależności zewnętrzne:** API ELI Sejmu (`api.sejm.gov.pl/eli`) tylko przy `--pobierz`.
- **Otwarte pytania:**
  - Czy wykorzystać HTML do poprawy konwersji Markdown w aktach z wynikiem poniżej progu?
  - Czy przy następnym pobraniu danych brać tekst jednolity zamiast ujednoliconego tam, gdzie oba mają to samo brzmienie, żeby HTML pasował częściej?
