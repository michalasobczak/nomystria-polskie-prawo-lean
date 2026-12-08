# Nomystria — teksty ustaw

Konstytucja RP i 1176 obowiązujących ustaw w Markdown, z metadanymi z ISAP. Teksty pobrano z API ELI Sejmu i przekonwertowano z oficjalnych PDF-ów: przede wszystkim tekstów ujednoliconych Kancelarii Sejmu, a gdy ich brak, tekstów jednolitych lub pierwotnych. Każdy akt to jeden plik z nagłówkiem YAML. Wszystkie akty wymienia indeks CSV.

> **Zastrzeżenie.** To nie jest urzędowe źródło prawa. Wiążą wyłącznie teksty ogłoszone w Dzienniku Ustaw. Tekst ujednolicony Kancelarii Sejmu ma charakter informacyjny, a konwersja z PDF może zawierać błędy. Przed użyciem tekstu w sprawie sprawdź go w [ISAP](https://isap.sejm.gov.pl) (link do każdego aktu jest w polu `isap`).

## Zawartość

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

## Układ katalogów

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

[`dane/indeks.csv`](dane/indeks.csv) można przeglądać na GitHubie jako tabelę z wyszukiwarką.

## Jakie akty są w zbiorze

Wybór pochodzi z wyszukiwarki API ELI: wszystkie ustawy z Dziennika Ustaw oznaczone jako obowiązujące, z następującymi wyjątkami:

- pominięte są akty o statusie uchylonym, wygasłym lub bez mocy prawnej;
- pominięte są ustawy nowelizujące i uchylające („o zmianie…”, „o uchyleniu…”), bo ich treść jest już w tekście aktu zmienianego;
- ustawy ratyfikacyjne („o ratyfikacji…”, „o wypowiedzeniu…”) są w zbiorze tylko wtedy, gdy mają tekst ujednolicony;
- akt bez żadnego tekstu w API (ani ujednoliconego, ani pierwotnego) jest pomijany.

Dla każdego aktu wybierany jest najlepszy dostępny tekst: najpierw ujednolicony (`U`), potem tekst aktu w składzie Kancelarii Sejmu (`T`), na końcu tekst ogłoszony (`O`). Gdy istnieje tekst jednolity nowszy niż ujednolicenie, używany jest tekst jednolity.

## Format pliku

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

### Pola nagłówka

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

### Wartości pola `brzmienie`

| Wartość | Znaczenie |
| --- | --- |
| `ujednolicone` | Tekst ujednolicony Kancelarii Sejmu, czyli akt z naniesionymi zmianami na dzień `tekst_ujednolicony_z_dnia`. |
| `jednolite` | Tekst jednolity ogłoszony obwieszczeniem w Dzienniku Ustaw, nowszy niż dostępne ujednolicenie. |
| `pierwotne` | Tekst w brzmieniu ogłoszonym. Akt nie był zmieniany. |
| `pierwotne (zmieniana)` | Tekst w brzmieniu ogłoszonym, choć akt był zmieniany, a nie ma tekstu ujednoliconego ani jednolitego. **Może być nieaktualny.** |

### Wartości pola `zrodlo_tekstu`

| Wartość | Znaczenie |
| --- | --- |
| `PDF U` | PDF tekstu ujednoliconego (typ `U` w API ELI). |
| `PDF T` | PDF tekstu aktu w składzie Kancelarii Sejmu (typ `T`). |
| `PDF O` | PDF tekstu ogłoszonego w Dzienniku Ustaw (typ `O`). |
| `tekst jednolity, PDF T` / `tekst jednolity, PDF O` | PDF obwieszczenia tekstu jednolitego. |
| `HTML (API ELI)` | Wersja HTML z API ELI, użyta dla tekstu pierwotnego, gdy warstwa tekstowa PDF-u była nieczytelna. |
| `OCR (tesseract) PDF U` | PDF tekstu ujednoliconego bez warstwy tekstowej, odczytany przez OCR. **Większe ryzyko błędów.** |

## Indeks `dane/indeks.csv`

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

## Przykłady użycia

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

## Ograniczenia

- Dane odzwierciedlają stan z dnia pobrania. Późniejsze nowelizacje, nowe teksty jednolite i nowe ustawy nie są uwzględnione.
- Konwersja z PDF może zawierać błędy: sklejone lub rozdzielone wyrazy, przesunięte przypisy, źle rozpoznane tabele. Pięć aktów odczytano przez OCR.
- 17 aktów ma brzmienie `pierwotne (zmieniana)`: ich tekst nie uwzględnia zmian.
- Tabele są przeniesione w miarę możliwości, a wzory, mapy i załączniki graficzne pominięte. W takich przypadkach korzystaj z PDF-u z pola `zrodlo_pdf`.
- Repozytorium zawiera tylko ustawy i Konstytucję, bez rozporządzeń, umów międzynarodowych i aktów prawa miejscowego.

## Status prawny

Akty normatywne i ich urzędowe projekty nie są przedmiotem prawa autorskiego (art. 4 pkt 1 ustawy o prawie autorskim i prawach pokrewnych). Repozytorium nie ma na razie licencji dla indeksu i metadanych (decyzja z 2026-12-08, [S001](specs/S001-readme-opis-danych.md)).

## Stan prac

| Specyfikacja | Opis | Status |
| --- | --- | --- |
| [S001](specs/S001-readme-opis-danych.md) | README z opisem danych, opis i tagi repozytorium | dostarczona 2026-12-08 |

Repozytorium zawiera wyłącznie dane. Generator (pobieranie z API ELI i konwersja PDF → Markdown) nie jest tu publikowany.

## Metoda pracy

Pracujemy według metody [Rondo + Context-Driven Development](https://workwithrondo.com). Każda zmiana ma specyfikację w [`specs/`](specs/) o stałej strukturze 9 sekcji ([szablon](specs/SZABLON.md)). Dostarczone zmiany są opisane w [`CHANGELOG.md`](CHANGELOG.md). Bramki kontrolne sprawdzają testy w [`tests/`](tests/):

```sh
python3 -m unittest discover -s tests
```
