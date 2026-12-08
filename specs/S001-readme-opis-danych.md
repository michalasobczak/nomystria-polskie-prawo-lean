# S001 — opis danych, README, opis i tagi repozytorium

- **Status:** dostarczona
- **Data:** 2026-12-08
- **Powiązane:** brak (pierwsza specyfikacja repozytorium z samymi tekstami ustaw)

## 1. TL;DR

Repozytorium `michalasobczak/nomystria` zawiera teraz same surowe teksty ustaw z katalogu `dane/`. Ta specyfikacja zawiera pełny opis danych: zawartość, format plików, pola metadanych i ograniczenia. README ma tylko minimum informacji i odsyła tutaj. Ustawiamy też opis i tagi repozytorium na GitHubie. Zgodność opisu z danymi potwierdza `tests/test_readme.py`.

## 2. Abstract

Repozytorium założono od nowa 2026-12-08 jako publiczne. Ma jeden branch `main` z jednym commitem: `dane/ustawy/` (1176 ustaw), `dane/konstytucja.md` i `dane/indeks.csv`. Nie ma żadnego opisu: osoba, która trafi na repozytorium, nie wie, skąd są teksty, z jakiego dnia pochodzą ani co znaczą pola metadanych.

Poprzednie README projektu było po angielsku i opisywało głównie kod, czyli silnik, IR, graf odesłań i korpus JSON. Tych elementów nie ma w nowym repozytorium. Dane opisywała tylko krótka sekcja i tabela wszystkich aktów.

Pierwsza wersja nowego README (2026-12-08) zawierała cały opis danych. Tego samego dnia użytkownik zdecydował, że README ma zawierać minimum informacji, a szczegóły mają trafić do specyfikacji. Opis danych jest więc w sekcji 5. Zamiast tabeli 1177 aktów odsyłamy do `dane/indeks.csv`, które GitHub wyświetla jako tabelę z wyszukiwarką. Statystyki trzymamy w bloku sprawdzanym testem, żeby nie rozjechały się z indeksem po aktualizacji danych.

Pracujemy według metody Rondo + Context-Driven Development (https://workwithrondo.com): specyfikacja w `specs/`, wpis w `CHANGELOG.md`, status w README i test potwierdzający bramki.

## 3. Objective

- **Cele:**
  - Minimalne README po polsku: czym jest repozytorium, stan danych, zastrzeżenie prawne, odsyłacze.
  - Opis danych w tej specyfikacji (sekcja 5): skąd pochodzą teksty, układ katalogów, format pliku (front matter i treść), opis każdego pola metadanych i każdej kolumny indeksu, statystyki, ograniczenia, status prawny tekstów.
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
- **Stan docelowy:** strona repozytorium pokazuje krótkie polskie README z odsyłaczem do opisu danych poniżej. Wyszukiwarka GitHuba znajduje repozytorium po tagach.
- **Reguły:**
  - Statystyki w tej specyfikacji (blok `<!-- STATYSTYKI:START -->` … `<!-- STATYSTYKI:END -->`) są wyliczane z `dane/indeks.csv`. Test generuje oczekiwany blok i porównuje go znak w znak.
  - Każde pole front matter występujące w plikach i każda kolumna indeksu ma opis w tej specyfikacji.
  - README mówi wprost, że to nie jest urzędowe źródło prawa i że wiążą wyłącznie teksty z Dziennika Ustaw.
- **Przypadki brzegowe:** pola z wartością `null` lub pustą (np. `tekst_jednolity` dla aktu bez tekstu jednolitego) opisujemy razem z ich znaczeniem. Akty, w których warstwa tekstowa PDF była nieczytelna, mają adnotację w polu `uwagi`.
- **Wpływ na dane:** brak. Żaden plik w `dane/` się nie zmienia.

Poniżej pełny opis zawartości `dane/`. README zawiera tylko minimum informacji i odsyła tutaj.

### Statystyki

Stan danych: pobranie z 2026-11-05. Teksty ujednolicone mają różne daty stanu. Najnowszą podaje tabela, a datę dla konkretnego aktu pole `tekst_ujednolicony_z_dnia`.

<!-- STATYSTYKI:START -->
| Miara | Wartość |
| --- | ---: |
| Akty w repozytorium | 1177 |
| ↳ Konstytucja RP | 1 |
| ↳ ustawy | 1176 |
| Lata ogłoszenia aktów | 1920–2026 |
| Najnowszy tekst ujednolicony | 2026-11-05 |
| Brzmienie `ujednolicone` | 924 |
| Brzmienie `jednolite` | 12 |
| Brzmienie `pierwotne` | 224 |
| Brzmienie `pierwotne (zmieniana)` | 17 |
| Źródło tekstu `PDF U` | 919 |
| Źródło tekstu `PDF T` | 185 |
| Źródło tekstu `PDF O` | 31 |
| Źródło tekstu `HTML (API ELI)` | 25 |
| Źródło tekstu `tekst jednolity, PDF T` | 10 |
| Źródło tekstu `OCR (tesseract) PDF U` | 5 |
| Źródło tekstu `tekst jednolity, PDF O` | 2 |
| Akty z adnotacją w `uwagi` | 42 |
<!-- STATYSTYKI:END -->

Łącznie około 110 MB tekstu (około 24 MB po spakowaniu).

### Układ katalogów

```
dane/
├── indeks.csv                     # jeden wiersz na akt, 24 kolumny
├── konstytucja.md                 # Konstytucja RP (DU/1997/483)
└── ustawy/
    └── RRRR/
        └── RRRR-PPPP-tytul.md     # np. 1936/1936-0282-prawo-wekslowe.md
```

- `RRRR` to rok, a `PPPP` pozycja ogłoszenia **pierwotnego** w Dzienniku Ustaw, uzupełniona zerami do czterech cyfr. Razem dają adres ELI aktu, np. `DU/1936/282`.
- `tytul` to skrócony tytuł bez daty, małymi literami, bez polskich znaków, przycięty do 80 znaków.
- Ścieżka pliku nie zmienia się po nowym tekście jednolitym ani po nowelizacji. Tożsamość aktu wyznacza jego ELI.

[`dane/indeks.csv`](../dane/indeks.csv) można przeglądać na GitHubie jako tabelę z wyszukiwarką.

### Jakie akty są w zbiorze

Wybór pochodzi z wyszukiwarki API ELI: wszystkie ustawy z Dziennika Ustaw oznaczone jako obowiązujące, z następującymi wyjątkami:

- pominięte są akty o statusie uchylonym, wygasłym lub bez mocy prawnej;
- pominięte są ustawy nowelizujące i uchylające („o zmianie…”, „o uchyleniu…”), bo ich treść jest już w tekście aktu zmienianego;
- ustawy ratyfikacyjne („o ratyfikacji…”, „o wypowiedzeniu…”) są w zbiorze tylko wtedy, gdy mają tekst ujednolicony;
- akt bez żadnego tekstu w API (ani ujednoliconego, ani pierwotnego) jest pomijany.

Dla każdego aktu wybierany jest najlepszy dostępny tekst: najpierw ujednolicony (`U`), potem tekst aktu w składzie Kancelarii Sejmu (`T`), na końcu tekst ogłoszony (`O`). Gdy istnieje tekst jednolity nowszy niż ujednolicenie, używany jest tekst jednolity.

### Format pliku

Każdy plik zaczyna się nagłówkiem YAML (front matter), po którym następuje treść aktu w Markdown:

```markdown
---
tytul: "Ustawa z dnia 28 kwietnia 1936 r. - Prawo wekslowe."
eli: "DU/1936/282"
adres_publikacyjny: "Dz.U. 1936 nr 37 poz. 282"
status: "akt posiada tekst jednolity"
brzmienie: "ujednolicone"
data_aktu: "1936-04-28"
data_wejscia_w_zycie: "1936-07-01"
tekst_ujednolicony_z_dnia: "2022-02-09"
opracowano_na_podstawie: "t.j. Dz. U. z 2022 r. poz. 282."
liczba_ustaw_zmieniajacych: 6
tekst_jednolity: "Dz.U. 2022 poz. 282"
tekst_jednolity_z_dnia: "2021-12-21"
zmian_po_tekscie_jednolitym: 0
rok_ostatniej_zmiany: 2021
zrodlo_tekstu: "PDF U"
uwagi: []
slowa_kluczowe: ["wekslowe prawo", "przedawnienie", "notariat"]
zrodlo_pdf: "https://api.sejm.gov.pl/eli/acts/DU/1936/282/text/U/D19360282Lj.pdf"
isap: "https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19360370282"
---

# Ustawa z dnia 28 kwietnia 1936 r. - Prawo wekslowe.
…
```

Treść zachowuje słowa przepisów z PDF-u. Konwersja mogła zmienić tylko układ: łamanie wierszy, przenoszenie wyrazów, nagłówki i stopki stron, położenie przypisów, pogrubienia. Treści graficznej (mapy, wzory, rysunki) nie odtwarzano i nie zgadywano: pełną postać aktu ma tylko PDF wskazany w polu `zrodlo_pdf`. Indeksy górne w numeracji, np. art. 109⁹, zapisano jako `109[9]`.

#### Pola nagłówka

Wszystkie 19 pól występuje w każdym pliku. Brak wartości oznacza `null` (lub pustą listę).

| Pole | Znaczenie |
| --- | --- |
| `tytul` | Pełny tytuł aktu według ISAP. |
| `eli` | Adres ELI ogłoszenia pierwotnego, np. `DU/1936/282`. Stały identyfikator aktu. |
| `adres_publikacyjny` | Adres ogłoszenia pierwotnego w Dzienniku Ustaw. |
| `status` | Status w ISAP: `obowiązujący`, `akt posiada tekst jednolity` albo `akt jednorazowy`. |
| `brzmienie` | Jakiego tekstu dotyczy plik. Zobacz [wartości pola `brzmienie`](#wartości-pola-brzmienie). |
| `data_aktu` | Data uchwalenia (wydania) aktu. |
| `data_wejscia_w_zycie` | Data wejścia w życie według ISAP. |
| `tekst_ujednolicony_z_dnia` | Data stanu tekstu ujednoliconego Kancelarii Sejmu, odczytana ze stopki PDF-u. `null`, gdy tekst nie jest ujednolicony. |
| `opracowano_na_podstawie` | Dosłowna adnotacja z PDF-u o aktach, na podstawie których opracowano tekst. |
| `liczba_ustaw_zmieniajacych` | Liczba aktów zmieniających według ISAP. |
| `tekst_jednolity` | Adres ostatniego obwieszczenia tekstu jednolitego, np. `Dz.U. 2022 poz. 282`. `null`, gdy go nie ma. |
| `tekst_jednolity_z_dnia` | Data obwieszczenia tekstu jednolitego. |
| `zmian_po_tekscie_jednolitym` | Liczba zmian ogłoszonych po ostatnim tekście jednolitym. |
| `rok_ostatniej_zmiany` | Rok ostatniej zmiany aktu. |
| `zrodlo_tekstu` | Z czego powstał Markdown. Zobacz [wartości pola `zrodlo_tekstu`](#wartości-pola-zrodlo_tekstu). |
| `uwagi` | Lista adnotacji o konwersji, np. o nieczytelnej warstwie tekstowej PDF-u i użyciu HTML z API ELI. |
| `slowa_kluczowe` | Hasła przedmiotowe z ISAP. |
| `zrodlo_pdf` | Adres pliku źródłowego w API ELI. |
| `isap` | Karta aktu w ISAP. |

#### Wartości pola `brzmienie`

| Wartość | Znaczenie |
| --- | --- |
| `ujednolicone` | Tekst ujednolicony Kancelarii Sejmu, czyli akt z naniesionymi zmianami na dzień `tekst_ujednolicony_z_dnia`. |
| `jednolite` | Tekst jednolity ogłoszony obwieszczeniem w Dzienniku Ustaw, nowszy niż dostępne ujednolicenie. |
| `pierwotne` | Tekst w brzmieniu ogłoszonym. Akt nie był zmieniany. |
| `pierwotne (zmieniana)` | Tekst w brzmieniu ogłoszonym, choć akt był zmieniany, a nie ma tekstu ujednoliconego ani jednolitego. **Może być nieaktualny.** |

#### Wartości pola `zrodlo_tekstu`

| Wartość | Znaczenie |
| --- | --- |
| `PDF U` | PDF tekstu ujednoliconego (typ `U` w API ELI). |
| `PDF T` | PDF tekstu aktu w składzie Kancelarii Sejmu (typ `T`). |
| `PDF O` | PDF tekstu ogłoszonego w Dzienniku Ustaw (typ `O`). |
| `tekst jednolity, PDF T` / `tekst jednolity, PDF O` | PDF obwieszczenia tekstu jednolitego. |
| `HTML (API ELI)` | Wersja HTML z API ELI, użyta dla tekstu pierwotnego, gdy warstwa tekstowa PDF-u była nieczytelna. |
| `OCR (tesseract) PDF U` | PDF tekstu ujednoliconego bez warstwy tekstowej, odczytany przez OCR. **Większe ryzyko błędów.** |

### Indeks `dane/indeks.csv`

UTF-8, separator przecinek, pierwszy wiersz to nagłówek. Jeden wiersz na akt, posortowane według roku i pozycji. Kolumny powtarzają pola nagłówka plików, z tymi samymi nazwami i znaczeniem: `eli`, `tytul`, `adres_publikacyjny`, `status`, `brzmienie`, `data_aktu`, `data_wejscia_w_zycie`, `tekst_ujednolicony_z_dnia`, `opracowano_na_podstawie`, `liczba_ustaw_zmieniajacych`, `tekst_jednolity`, `tekst_jednolity_z_dnia`, `zmian_po_tekscie_jednolitym`, `rok_ostatniej_zmiany`, `zrodlo_tekstu`, `uwagi`, `zrodlo_pdf`, `isap`. W indeksie `uwagi` to tekst, a nie lista, a pole `slowa_kluczowe` nie występuje.

Kolumny dostępne tylko w indeksie:

| Kolumna | Znaczenie |
| --- | --- |
| `rok` | Rok ogłoszenia pierwotnego (część ELI). |
| `pozycja` | Pozycja ogłoszenia pierwotnego w Dzienniku Ustaw (część ELI). |
| `tekst_jednolity_eli` | Adres ELI obwieszczenia tekstu jednolitego, np. `DU/2019/2393`. |
| `tekst_jednolity_ogloszony` | Data ogłoszenia obwieszczenia tekstu jednolitego. |
| `strony_pdf` | Liczba stron PDF-u źródłowego. |
| `plik` | Ścieżka pliku Markdown względem katalogu głównego repozytorium. |

Puste pole w CSV odpowiada wartości `null` w nagłówku pliku.

### Przykłady użycia

Akty, które mogą być nieaktualne:

```sh
grep -l 'brzmienie: "pierwotne (zmieniana)"' -r dane/ustawy
```

Wczytanie indeksu i nagłówka pliku w Pythonie (bez zależności):

```python
import csv

with open("dane/indeks.csv", encoding="utf-8") as f:
    akty = list(csv.DictReader(f))

kc = next(a for a in akty if a["eli"] == "DU/1964/93")
tekst = open(kc["plik"], encoding="utf-8").read()
naglowek, tresc = tekst.split("\n---\n", 1)
print(kc["tytul"], kc["tekst_ujednolicony_z_dnia"])
```

### Ograniczenia

- Dane odzwierciedlają stan z dnia pobrania. Późniejsze nowelizacje, nowe teksty jednolite i nowe ustawy nie są uwzględnione.
- Konwersja z PDF może zawierać błędy: sklejone lub rozdzielone wyrazy, przesunięte przypisy, źle rozpoznane tabele. Pięć aktów odczytano przez OCR.
- 17 aktów ma brzmienie `pierwotne (zmieniana)`: ich tekst nie uwzględnia zmian.
- Tabele są przeniesione w miarę możliwości, a wzory, mapy i załączniki graficzne pominięte. W takich przypadkach korzystaj z PDF-u z pola `zrodlo_pdf`.
- Repozytorium zawiera tylko ustawy i Konstytucję, bez rozporządzeń, umów międzynarodowych i aktów prawa miejscowego.

### Status prawny

Akty normatywne i ich urzędowe projekty nie są przedmiotem prawa autorskiego (art. 4 pkt 1 ustawy o prawie autorskim i prawach pokrewnych). Repozytorium nie ma na razie licencji dla indeksu i metadanych (decyzja z 2026-12-08, zob. sekcja 9).

## 6. Critical Path

1. Zebrać statystyki i listę pól z `dane/indeks.csv` i nagłówków plików.
2. Napisać tę specyfikację z opisem danych, minimalne README, CHANGELOG i szablon.
3. Napisać `tests/test_readme.py` i uruchomić `python3 -m unittest discover -s tests`.
4. Sprawdzić bramkę negatywną: `git diff --quiet origin/main -- dane`.
5. Commit na `main`, push.
6. Ustawić opis i tagi: `gh repo edit`.

Warunek ukończenia: test przechodzi, push się udał, `gh repo view` pokazuje opis i tagi.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Indeks zgodny z plikami | każdy wiersz `indeks.csv` wskazuje istniejący plik, każdy plik `.md` w `dane/` jest w indeksie, liczba = 1177 | `tests/test_readme.py` | commit |
| G2 | Statystyki aktualne | blok statystyk w tej specyfikacji równy wyliczonemu z indeksu | `tests/test_readme.py` | commit |
| G3 | Pełny opis pól | każde pole front matter i każda kolumna indeksu ma opis w tej specyfikacji | `tests/test_readme.py` | commit |
| G4 | Linki działają | każdy względny link w README i w `specs/` wskazuje istniejący plik | `tests/test_readme.py` | commit |
| G5 | Zastrzeżenie prawne | README zawiera zdanie, że wiąże wyłącznie Dziennik Ustaw | `tests/test_readme.py` | commit |
| G6 | Bramka negatywna: dane nietknięte | brak zmian w `dane/` względem `origin/main` sprzed zmiany | `git diff --quiet origin/main -- dane` | push |
| G7 | Opis i tagi | `gh repo view --json description,repositoryTopics` zwraca niepusty opis i co najmniej 5 tagów | polecenie | zamknięcie specyfikacji |

## 8. Expected Outcome

- **Efekt bezpośredni:** repozytorium ma krótkie README, pełny opis danych w tej specyfikacji oraz opis i tagi na GitHubie.
- **Efekt mierzalny:** 19 pól front matter i 24 kolumny indeksu opisane, test przechodzi.
- **Skutki uboczne:** po każdej aktualizacji `dane/` trzeba odświeżyć blok statystyk, inaczej test się nie powiedzie. To zamierzone.
- **Wycofanie:** usunięcie dodanych plików jednym commitem i `gh repo edit --description "" --remove-topic …`. Dane pozostają bez zmian.

## 9. Additional Information

- **Odrzucone alternatywy:**
  - tabela wszystkich 1177 aktów w README, jak w poprzednim projekcie: README miałoby około 1300 wierszy, a GitHub i tak wyświetla `indeks.csv` jako tabelę;
  - README po angielsku: projekt pracuje po polsku, a odbiorcą danych są przede wszystkim osoby pracujące z polskim prawem;
  - pełny opis danych w README: odrzucony przez użytkownika jako zbyt obszerny.
- **Dług techniczny i odstępstwa:**
  - Generator `dane/` (`skrypty/pobierz.py`) nie jest w tym repozytorium. Danych nie da się więc odtworzyć z samego repozytorium, wbrew zasadzie odtwarzalności z poprzedniego `MANIFEST.md` (M6). Decyzja użytkownika z 2026-12-08: publikujemy tylko surowe dane.
  - Repozytorium nie ma `MANIFEST.md`. Zasady M1–M5 dotyczące danych (jedno źródło, nienaruszona treść, uczciwe metadane, stabilna tożsamość aktu) nadal opisują to, jak dane powstały, i są streszczone w sekcji 5.
- **Zależności zewnętrzne:** API ELI Sejmu (`api.sejm.gov.pl/eli`), ISAP, GitHub CLI do ustawienia opisu i tagów.
- **Otwarte pytania:**
  - Licencja indeksu i metadanych. Same teksty aktów normatywnych nie są przedmiotem prawa autorskiego (art. 4 pkt 1 ustawy o prawie autorskim i prawach pokrewnych). Wcześniejszy pakiet Hugging Face planowano na CC0 1.0. Decyzja z 2026-12-08: na razie repozytorium nie ma licencji. Wracamy do tego w osobnej specyfikacji.
  - Czy przywrócić workflow Rondo (`.github/workflows/rondo.yml`)? Wymaga sekretów `RONDO_DOCKER_AUTH_CONFIG` i `RONDO_LICENSE`.
