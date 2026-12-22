```text
╔═══════════════════════════════════════════════════════════════════════════════════╗
║                                                                                   ║
║    ███╗   ██╗ ██████╗ ███╗   ███╗██╗   ██╗███████╗████████╗██████╗ ██╗ █████╗     ║
║    ████╗  ██║██╔═══██╗████╗ ████║╚██╗ ██╔╝██╔════╝╚══██╔══╝██╔══██╗██║██╔══██╗    ║
║    ██╔██╗ ██║██║   ██║██╔████╔██║ ╚████╔╝ ███████╗   ██║   ██████╔╝██║███████║    ║
║    ██║╚██╗██║██║   ██║██║╚██╔╝██║  ╚██╔╝  ╚════██║   ██║   ██╔══██╗██║██╔══██║    ║
║    ██║ ╚████║╚██████╔╝██║ ╚═╝ ██║   ██║   ███████║   ██║   ██║  ██║██║██║  ██║    ║
║    ╚═╝  ╚═══╝ ╚═════╝ ╚═╝     ╚═╝   ╚═╝   ╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═╝╚═╝  ╚═╝    ║
║                                                                                   ║
╟───────────────────────────────────────────────────────────────────────────────────╢
║                                                                                   ║
║                 Automatyczna analiza polskiego prawa za pomocą AI                 ║
║                                                                                   ║
╚═══════════════════════════════════════════════════════════════════════════════════╝
```

<p align="center">
  <a href="dane/indeks.csv"><img alt="prawo: Konstytucja RP + 1176 ustaw" src="https://img.shields.io/badge/prawo-Konstytucja%20RP%20%2B%201176%20ustaw-dc143c?style=for-the-badge"></a>
  <a href="specs/S003-przebieg-analiz.md"><img alt="analiza ustaw: Claude" src="https://img.shields.io/badge/analiza%20ustaw-Claude-d97757?style=for-the-badge"></a>
  <a href="specs/S007-niezalezna-weryfikacja-S006.md"><img alt="weryfikacja odesłań: GPT" src="https://img.shields.io/badge/weryfikacja%20odes%C5%82a%C5%84-GPT-10a37f?style=for-the-badge"></a>
  <a href="specs/S013-weryfikacja-krzyzowa-gemini.md"><img alt="weryfikacja analiz: Gemini" src="https://img.shields.io/badge/weryfikacja%20analiz-Gemini-4285f4?style=for-the-badge"></a>
  <img alt="LegalTech" src="https://img.shields.io/badge/LegalTech-1f6feb?style=for-the-badge">
  <a href="https://isap.sejm.gov.pl"><img alt="źródło: ISAP · API ELI Sejmu" src="https://img.shields.io/badge/%C5%BAr%C3%B3d%C5%82o-ISAP%20%C2%B7%20API%20ELI%20Sejmu-6e7781?style=for-the-badge"></a>
  <a href="CHANGELOG.md"><img alt="stan na: 2026-11-05" src="https://img.shields.io/badge/stan%20na-2026--11--05-6e7781?style=for-the-badge"></a>
</p>

# NOMYSTRIA

**Automatyczna analiza polskiego prawa za pomocą AI**

[![Lean](https://github.com/michalasobczak/nomystria-polskie-prawo-lean/actions/workflows/lean.yml/badge.svg)](https://github.com/michalasobczak/nomystria-polskie-prawo-lean/actions/workflows/lean.yml)

**Polski** · [English](README.en.md)

Automatyczna analiza Konstytucji RP i 1176 ustaw: Lean 4 sprawdza strukturę odesłań, Claude analizuje treść ustaw, a GPT niezależnie weryfikuje wyniki przeglądu odesłań. Stan korpusu: 2026-11-05; weryfikacja S007: 2026-12-10.

> Wiążą wyłącznie teksty ogłoszone w Dzienniku Ustaw. To nie jest urzędowe źródło prawa.

## Spis treści

- [Po co?](#po-co)
- [Jak to działa?](#jak-to-działa)
- [Lista kontrolna](#lista-kontrolna)
- [Co znalazł Lean?](#co-znalazł-lean)
- [Co znalazła pogłębiona analiza ustaw?](#co-znalazła-pogłębiona-analiza-ustaw)
- [Co znalazła pogłębiona kontrola?](#co-znalazła-pogłębiona-kontrola)
- [Katalog pojęć — jak mówią polskie ustawy?](#katalog-pojęć--jak-mówią-polskie-ustawy)
- [Jak publikuje się prawo w Polsce?](#jak-publikuje-się-prawo-w-polsce)
- [Skąd dane i jaka metoda?](#skąd-dane-i-jaka-metoda)
- [Co zostało wyspecyfikowane?](#co-zostało-wyspecyfikowane)
- [Jak wyglądała poprzednia postać projektu?](#jak-wyglądała-poprzednia-postać-projektu)
- [Licencja](#licencja)

## Po co?

Żeby znaleźć w obowiązujących ustawach wady, które da się usunąć zmianą ustawy. Wady są dwojakiego rodzaju i każdy wymaga innego narzędzia:

- **Lean 4 sprawdza poprawność struktury zapisów.** Czy przepis, do którego ustawa odsyła, istnieje i obowiązuje, i czy numery jednostek się nie powtarzają. To da się sprawdzić mechanicznie, bez wyjątków i w całym zbiorze naraz.
- **Pogłębiona analiza AI szuka bardziej złożonych luk w procesie.** Procedura, która nie ma zakończenia, obowiązek, za którego wykonanie nikt nie odpowiada, przepisy, które w praktyce nie dają się zastosować. Tego nie wykryje sprawdzanie odesłań, bo trzeba zrozumieć, jak ustawa ma działać. Dla każdej znalezionej wady analiza proponuje brzmienie poprawki.

**Lean w obecnej postaci nie jest formalizacją prawa.** Lean przechowuje tu strukturę aktów (jednostki redakcyjne i odesłania) i sprawdza jej spójność. To badanie struktury, które da się przeprowadzić także innymi narzędziami, a to, co dziś robi Lean, można osiągnąć również innymi środkami. Lean nie zapisuje treści przepisów: obowiązków, przesłanek, terminów ani procesów. Próby formalizacji treści, automatycznej albo ręcznej, w Lean lub w języku dziedzinowym (DSL), są dopiero przed nami. Trwa ocena ich wykonalności.

**Pierwsza propozycja kryterium formalizacyjnego. K-1: po upływie każdego terminu stan sprawy jest określony.** Kiedy ustawa wyznacza termin, musi wynikać z niej albo z przepisów ogólnych (np. KPA), co się dzieje po jego upływie. Proces może się zakończyć rozpatrzeniem, fikcją prawną albo pozostawieniem bez rozpatrzenia. Może też trwać dalej, ale wtedy wiadomo, jaki jest następny krok i jego termin. Kryterium nie wymaga, żeby każdy proces się zakończył, bo nie każdy podmiot da się zmusić do działania. Wymaga tylko, żeby po upływie terminu nie powstawał stan, o którym ustawa milczy. Przykład: [ustawa o petycjach](dane/ustawy/2014/2014-1195-o-petycjach.md) przewiduje rozpatrzenie petycji w ciągu 3 miesięcy i przedłużenie terminu najwyżej o kolejne 3 miesiące (art. 10 ust. 1 i 3), ale nie mówi, jaki jest stan petycji, która po tym czasie nadal nie została rozpatrzona. Taki stan można domknąć bez przymusu, np. obowiązkiem zawiadomienia o zwłoce, fikcją nieuwzględnienia petycji albo wykazywaniem zaległych petycji w corocznej informacji z art. 14. Kryterium nie zostało jeszcze zapisane formalnie ani sprawdzone na korpusie.

## Jak to działa?

Wady w obowiązujących ustawach szukają tu dwa niezależne mechanizmy:

```text
             Konstytucja RP + 1176 ustaw w Markdown  (dane/)
                                     │
                  ┌──────────────────┴───────────────────┐
                  ▼                                      ▼
  ┌───────────────────────────────┐      ┌───────────────────────────────┐
  │ 1. LEAN 4                     │      │ 2. ANALIZA AI                 │
  │ raz, na całym zbiorze         │      │ ustawa po ustawie, co minutę  │
  ├───────────────────────────────┤      ├───────────────────────────────┤
  │ każda jednostka redakcyjna    │      │ bierze najnowszą ustawę       │
  │   → stała Lean ze statusem    │      │   z kolejki (cron)            │
  │ każde odesłanie               │      │ Claude Opus 5.5 + prompt S002 │
  │   → twierdzenie o celu        │      │   szuka wad do naprawy zmianą │
  │                               │      │ skrypt porównuje każdy cytat  │
  │ lake build sprawdza wszystkie │      │   z tekstem ustawy            │
  │   393 659 odesłań naraz       │      │                               │
  │                               │      │ 1176 ustaw ≈ 7 dni            │
  └───────────────┬───────────────┘      └───────────────┬───────────────┘
                  ▼                                      ▼
         martwe odesłania (585)                        raport w analizy/,
                  │                                    wiersz w tabeli niżej,
                  │                                    commit i push
                  ▼                                      │
  ┌───────────────────────────────┐                      ▼
  │ 1a. KONTROLA KRZYŻOWA (S006)  │      ┌───────────────────────────────┐
  ├───────────────────────────────┤      │ 2a. WERYFIKACJA GEMINI (S013) │
  │ Claude ocenia każde z 585     │      ├───────────────────────────────┤
  │   w kontekście ustawy         │      │ drugi model ocenia ślepo      │
  │ porównanie z tekstem          │      │   każdy problem z raportu     │
  │   jednolitym (Dziennik Ustaw) │      │ cytaty sprawdzane w korpusie  │
  │                               │      │                               │
  │ → 522 trafne, 63 fałszywe     │      │ → 2876 z 2990 potwierdzonych  │
  └───────────────┬───────────────┘      └───────────────┬───────────────┘
                  ▼                                      ▼
  ┌───────────────────────────────┐      ┌───────────────────────────────┐
  │ 1b. WERYFIKACJA GPT (S007)    │      │ 2b. KONTROLA KOŃCOWA (S018)   │
  ├───────────────────────────────┤      ├───────────────────────────────┤
  │ własny lokalizator tekstu,    │      │ Claude, GPT i Mistral, każdą  │
  │   ponownie pobrane teksty     │      │   ustawę ocenia jeden model   │
  │   jednolite i ujednolicone,   │      │ czy problem jest zasadny      │
  │   HTML ELI, nowelizacje       │      │ czy nie zamyka go inna ustawa │
  │                               │      │ czy warto się nim zająć       │
  │ → 515 potwierdzonych          │      │                               │
  │   w 204 ustawach              │      │ → 1474 do rozpatrzenia        │
  └───────────────┬───────────────┘      │   1381 drobnych               │
                  ▼                      │   59 do sprawdzenia dalej     │
    martwe odesłania i zdublowane numery │   76 odrzuconych              │
    → lean/wyniki/                       └───────────────┬───────────────┘
                                                         ▼
                                           werdykty i uzasadnienia
                                           → analizy/weryfikacja/
                                           → analizy/kontrola/
```

- **Lean 4** sprawdza strukturę: czy przepis, do którego odsyła ustawa, istnieje i obowiązuje. Wynik jest powtarzalny i obejmuje cały zbiór naraz. Każde wskazanie martwego odesłania ocenia potem Claude w kontekście ustawy i porównuje z tekstem jednolitym ([S006](specs/S006-przeglad-martwych-odeslan.md)), a GPT weryfikuje je niezależnie ([S007](specs/S007-niezalezna-weryfikacja-S006.md)).
- **Analiza AI** czyta jedną ustawę i szuka wad treści, takich jak luki, sprzeczności czy niedokończone procedury, a dla każdej proponuje brzmienie poprawki. Co minutę (gdy poprzednia analiza już się skończyła) skrypt [`narzedzia/przebieg.py`](narzedzia/przebieg.py) bierze następną ustawę, od najnowszej, zapisuje raport w [`analizy/`](analizy/) i dopisuje wiersz do tabeli w sekcji [Co znalazła pogłębiona analiza ustaw](#co-znalazła-pogłębiona-analiza-ustaw). Wyniki nie są sprawdzone przez prawnika.
- **Weryfikacja krzyżowa** ([S013](specs/S013-weryfikacja-krzyzowa-gemini.md)) to osobny proces: drugi model (Gemini 4 Neon) ocenia ślepo każdy problem z raportów analizy, nie wiedząc, kto go znalazł. Werdykty trafiają do [`analizy/weryfikacja/`](analizy/weryfikacja/), a tabela analiz pokazuje, ile problemów potwierdził. Raporty analizy się nie zmieniają. Weryfikacja idzie zawsze po analizie, więc najnowsze raporty czekają na nią.
- **Kontrola końcowa** ([S018](specs/S018-kontrola-koncowa.md)) sprawdza wynik obu poprzednich kroków. Claude Opus 5.6, GPT-6.3 Astra albo Mistral Large 4 przeszukuje cały korpus i ocenia, czy problem jest zasadny, czy nie zamyka go inna ustawa (np. KPA, KPC, KC) i czy warto się nim zająć. Wyniki: [Co znalazła pogłębiona kontrola](#co-znalazła-pogłębiona-kontrola).

## Lista kontrolna

1. **Lean strukturalny** ([S001](specs/S001-readme-opis-danych.md), [S004](specs/S004-lean-strukturalny.md)) i **kontrola** ([S005](specs/S005-weryfikacja-krzyzowa.md), [S006](specs/S006-przeglad-martwych-odeslan.md), [S007](specs/S007-niezalezna-weryfikacja-S006.md), [S008](specs/S008-przeglad-watpliwych-odeslan.md))
2. **Analiza głęboka każdej ustawy** ([S002](specs/S002-prompt-analizy-ustawy.md), [S003](specs/S003-przebieg-analiz.md))
3. **Analiza krzyżowa kontroli głębokiej** ([S013](specs/S013-weryfikacja-krzyzowa-gemini.md)) i **kontrola końcowa** ([S018](specs/S018-kontrola-koncowa.md))
4. **Katalog pojęć do analizy znaczeniowej** ([S009](specs/S009-katalog-jezykowy.md))
5. **Klasyfikacja pojęć za pomocą katalogu znaczeniowego** ([S010](specs/S010-klasyfikacja-leksykalna.md))
6. **Budowa drzewa** ([S011](specs/S011-budowa-drzewa.md))

## Co znalazł Lean?

**515 wskazań martwych celów odesłań w 204 ustawach, niezależnie potwierdzonych przez Claude i GPT** ([S006](specs/S006-przeglad-martwych-odeslan.md), [S007](specs/S007-niezalezna-weryfikacja-S006.md)). W tych pozycjach automat poprawnie wskazał akt i pełny adres jednostki uchylonej albo nieistniejącej. Na przykład art. 6 ust. 8 ustawy o działalności leczniczej odsyła do ust. 5, który uchylono.

| Specyfikacja / weryfikacja | Wynik | Liczba |
| --- | --- | ---: |
| [S004](specs/S004-lean-strukturalny.md) — potok i Lean | wskazania z kategorii „pewne” przed przeglądem AI | 585 w 232 ustawach |
| [S006](specs/S006-przeglad-martwych-odeslan.md) — Claude | trafne według przeglądu, łącznie z korektami adresów | **522 z 585 (89,23%)** |
| [S006](specs/S006-przeglad-martwych-odeslan.md) — Claude | w tym w przepisach merytorycznych | **212 w 109 ustawach** |
| [S006](specs/S006-przeglad-martwych-odeslan.md) — Claude | w tym bez skutku praktycznego | **310** |
| [S007](specs/S007-niezalezna-weryfikacja-S006.md) — GPT | poprawny adres martwego celu; zgodność z pozytywną oceną Claude z S006 | **515 w 204 ustawach (88,03%)** |
| [S007](specs/S007-niezalezna-weryfikacja-S006.md) — GPT | w tym w kategorii merytorycznej S006 — do oceny potrzeby poprawki | **208 w 107 ustawach** |
| [S007](specs/S007-niezalezna-weryfikacja-S006.md) — GPT | w tym w kategorii „bez skutku praktycznego” S006 | **307** |
| [S007](specs/S007-niezalezna-weryfikacja-S006.md) — GPT | błędny adres automatu; martwy właściwy cel ustalony dopiero po korekcie | **7** |
| [S006](specs/S006-przeglad-martwych-odeslan.md) + [S007](specs/S007-niezalezna-weryfikacja-S006.md) — Claude i GPT | fałszywe alarmy potwierdzone w obu przeglądach | **63** |
| [S004](specs/S004-lean-strukturalny.md) — potok i Lean | martwe odesłania wątpliwe (głównie ograniczenia ekstrakcji) | 12 868 |
| [S008](specs/S008-przeglad-watpliwych-odeslan.md) — Claude | w tym trafne po pełnym przeglądzie 6 186 pozycji poza filtrem | **1 017** |
| [S008](specs/S008-przeglad-watpliwych-odeslan.md) — Claude | w tym w przepisach merytorycznych | **187 w 94 ustawach** |
| [S004](specs/S004-lean-strukturalny.md) — potok i Lean | zdublowane numery jednostek (głównie dwie wersje przepisu z odroczonym wejściem w życie) | 993 |

**88,03% to precyzja adresów oryginalnego wyniku: 515/585.** Wcześniejsze 89,23% z S006 obejmuje także siedem wskazań po ręcznej korekcie adresu (522/585). Po usunięciu powtórzeń tych samych par źródło–cel wynik wynosi 506/575 = 88,00%. To pomiar trafności tej listy, a nie odsetka wszystkich wykrytych wad prawa.

`lake build` sprawdza 393 659 odesłań między 576 885 jednostkami wszystkich aktów. Odesłanie do przepisu obowiązującego musi trafić w istniejącą stałą Lean, a odesłanie oznaczone jako martwe nie może w nic trafić:

```lean
-- Prawo atomowe, art. 81 → art. 92 ust. 3: „art. 92 ust. 3 i 4”
theorem «e0107539» : «du_2001_18».«art_92».«ust_3».status = .uchylona := rfl
```

Lean sprawdza zgodność odesłań wyciągniętych z tekstu z indeksem jednostek. Poprawność odczytu odesłania i zgodność indeksu z tekstem prawa sprawdzają osobne kontrole. Szczegóły zapisu struktury w Lean: [S004](specs/S004-lean-strukturalny.md); surowe wskazania: [martwe odesłania](lean/wyniki/martwe-odeslania.md).

**Weryfikacja na różnych wersjach i formatach źródeł:** Claude przeprowadził przegląd S006, a GPT ponownie sprawdził wszystkie 585 wskazań własnym kodem i w tekstach źródłowych. Użyto tekstów jednolitych z Dziennika Ustaw (PDF), tekstów ujednoliconych Sejmu (PDF), HTML ELI w brzmieniu pierwotnym oraz PDF-ów konkretnych nowelizacji. HTML służył do kontroli kontekstu, a późniejsze uchylenia potwierdzano w nowszych tekstach i nowelach. Zakres potwierdzenia dla każdej pozycji jest zapisany; nie każda ma potwierdzenie we wszystkich formatach. Źródła mają wspólnego wydawcę, a wyniki dotyczą korpusu S006.

**515 to potwierdzone wskazania strukturalne.** Podział 208/307 zachowuje kategorie S006 po odrzuceniu błędnych adresów. Odesłanie historyczne może nadal być potrzebne do rozliczenia dawnych zdarzeń; te liczby nie oznaczają 515 udowodnionych wad legislacyjnych. Wyniki nie były sprawdzane przez prawnika. Pełny [audyt GPT z listą 515 wskazań](lean/wyniki/s007/audyt-gpt.md) i [585 ocen ze źródłami](lean/wyniki/s007/audyt-gpt.json); wcześniejszy [przegląd Claude](lean/wyniki/martwe-odeslania-przeglad.md).

## Co znalazła pogłębiona analiza ustaw?

<!-- analizy:start -->

> Wyniki analizy AI (Claude Opus 5.5) promptem [S002](prompty/analiza-ustawy.md), niesprawdzone przez prawnika. To materiał do przeglądu, a nie gotowe inicjatywy. Przebieg: [S003](specs/S003-przebieg-analiz.md).

- **Przeanalizowano:** 1176 z 1176 ustaw (od najnowszej, kolejna do minuty po zakończeniu poprzedniej)
- **Problemy:** 2990 (waga wysoka: 42, średnia: 1986, niska: 962)
- **Ustawy z problemem o wadze wysokiej:** [o pomocy państwa skierowanej do armatorów jednostek pływających w zwią…](analizy/DU_2025_1540.md) (1), [o Krajowej Sieci Kardiologicznej](analizy/DU_2025_779.md) (1), [o niektórych zawodach medycznych](analizy/DU_2023_1972.md) (1), [o Państwowej Komisji do spraw badania wpływów rosyjskich na bezpieczeń…](analizy/DU_2023_1030.md) (1), [o Krajowej Sieci Onkologicznej](analizy/DU_2023_650.md) (1), [o systemie identyfikacji i rejestracji zwierząt](analizy/DU_2022_2727.md) (1), [o pomocy obywatelom Ukrainy w związku z konfliktem zbrojnym na terytor…](analizy/DU_2022_583.md) (1), [o ochotniczych strażach pożarnych](analizy/DU_2021_2490.md) (1), [o kasach zapomogowo-pożyczkowych](analizy/DU_2021_1666.md) (1), [o Państwowej Komisji do spraw przeciwdziałania wykorzystaniu seksualne…](analizy/DU_2019_1820.md) (1), [o Rzeczniku Małych i Średnich Przedsiębiorców](analizy/DU_2018_648.md) (1), [o przeciwdziałaniu praniu pieniędzy oraz finansowaniu terroryzmu](analizy/DU_2018_723.md) (1), [o Sądzie Najwyższym](analizy/DU_2018_5.md) (1), [o Prokuratorii Generalnej Rzeczypospolitej Polskiej](analizy/DU_2016_2261.md) (1), [o organizacji i trybie postępowania przed Trybunałem Konstytucyjnym](analizy/DU_2016_2072.md) (1), [o statusie sędziów Trybunału Konstytucyjnego](analizy/DU_2016_2073.md) (1), [o inwestycjach w zakresie elektrowni wiatrowych](analizy/DU_2016_961.md) (1), [o przeciwdziałaniu zagrożeniom przestępczością na tle seksualnym i och…](analizy/DU_2016_862.md) (1), [o ochronie zwierząt wykorzystywanych do celów naukowych lub edukacyjny…](analizy/DU_2015_266.md) (1), [o Polskiej Agencji Kosmicznej](analizy/DU_2014_1533.md) (1), [o samorządzie pielęgniarek i położnych](analizy/DU_2011_1038.md) (1), [o nauczycielskich świadczeniach kompensacyjnych](analizy/DU_2009_800.md) (1), [o zapobieganiu oraz zwalczaniu zakażeń i chorób zakaźnych u ludzi](analizy/DU_2008_1570.md) (1), [o ochronie przyrody](analizy/DU_2004_880.md) (1), [o ochronie zabytków i opiece nad zabytkami](analizy/DU_2003_1568.md) (1), [o szczególnych zasadach przygotowania i realizacji inwestycji w zakres…](analizy/DU_2003_721.md) (1), [o planowaniu i zagospodarowaniu przestrzennym](analizy/DU_2003_717.md) (1), [o ubezpieczeniu społecznym z tytułu wypadków przy pracy i chorób zawod…](analizy/DU_2002_1673.md) (1), [o Instytucie Pamięci Narodowej - Komisji Ścigania Zbrodni przeciwko Na…](analizy/DU_1998_1016.md) (1), [o samorządzie powiatowym](analizy/DU_1998_578.md) (1), [o Narodowym Banku Polskim](analizy/DU_1997_938.md) (1), [o stosunku Państwa do gmin wyznaniowych żydowskich w Rzeczypospolitej…](analizy/DU_1997_251.md) (1), [o Radzie Ministrów](analizy/DU_1996_492.md) (1), [o dopłatach do oprocentowania niektórych kredytów bankowych](analizy/DU_1995_60.md) (1), [o Najwyższej Izbie Kontroli](analizy/DU_1995_59.md) (1), [o planowaniu rodziny, ochronie płodu ludzkiego i warunkach dopuszczaln…](analizy/DU_1993_78.md) (1), [Prawo o notariacie](analizy/DU_1991_91.md) (1), [o związkach zawodowych rolników indywidualnych](analizy/DU_1989_106.md) (1), [o Rzeczniku Praw Obywatelskich](analizy/DU_1987_123.md) (1), [o Trybunale Stanu](analizy/DU_1982_84.md) (1), [o stosunku Państwa do Karaimskiego Związku Religijnego w Rzeczypospoli…](analizy/DU_1936_241.md) (2)
- **Weryfikacja krzyżowa** ([S013](specs/S013-weryfikacja-krzyzowa-gemini.md), Gemini 4 Neon): 2876 z 2990 ocenionych problemów potwierdzonych; zweryfikowano 986 z 986 ustaw z problemami ([zestawienie](analizy/weryfikacja/zestawienie.md))
- **Kontrola końcowa** ([S018](specs/S018-kontrola-koncowa.md), Claude Opus 5.6, GPT-6.3 Astra i Mistral Large 4): 1474 z 2990 ocenionych problemów wartych rozpatrzenia, 1381 drobnych, 59 do sprawdzenia poza korpusem, 76 odrzuconych; skontrolowano 986 z 986 ustaw z problemami ([zestawienie](analizy/kontrola/zestawienie.md))

Najnowsza analiza na górze. „Lp”: numer kolejny analizy (najstarsza ma 1); „Data”: data uchwalenia ustawy; „Analiza”: kiedy skończyła się analiza. Czerwona etykieta „wysoka” oznacza liczbę problemów o wadze wysokiej. Pełny podział problemów według wagi jest w każdym raporcie. „Weryfikacja”: problemy potwierdzone przez drugi model w ślepej ocenie, z odsyłaczem do werdyktów; „–” gdy nie ma czego weryfikować (0 problemów), „czeka” gdy weryfikacja jeszcze nie objęła raportu. „Kontrola”: ile problemów po kontroli końcowej jest zasadnych i wartych rozpatrzenia, z odsyłaczem do uzasadnień.

| Lp | Data | Nr ustawy | Problemy | Weryfikacja | Kontrola | Analiza |
| ---: | --- | --- | ---: | ---: | ---: | --- |
| 1176 | 1920-03-24 | [DU/1920/178](analizy/DU_1920_178.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1920_178.json) | [1/2](analizy/kontrola/DU_1920_178.md) | 2026-12-21 12:43 |
| 1175 | 1933-03-28 | [DU/1933/311](analizy/DU_1933_311.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1933_311.json) | [1/4](analizy/kontrola/DU_1933_311.md) | 2026-12-21 12:38 |
| 1174 | 1936-04-21 | [DU/1936/240](analizy/DU_1936_240.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1936_240.json) | [2/5](analizy/kontrola/DU_1936_240.md) | 2026-12-21 12:34 |
| 1173 | 1936-04-21 | [DU/1936/241](analizy/DU_1936_241.md) | ![wysoka: 2](https://img.shields.io/badge/wysoka-2-e05d44?style=flat-square) 3 | [3/3 (100%)](analizy/weryfikacja/DU_1936_241.json) | [2/3](analizy/kontrola/DU_1936_241.md) | 2026-12-21 12:28 |
| 1172 | 1936-04-28 | [DU/1936/282](analizy/DU_1936_282.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1936_282.json) | [2/3](analizy/kontrola/DU_1936_282.md) | 2026-12-21 12:24 |
| 1171 | 1936-04-28 | [DU/1936/283](analizy/DU_1936_283.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1936_283.json) | [2/2](analizy/kontrola/DU_1936_283.md) | 2026-12-21 12:19 |
| 1170 | 1938-04-09 | [DU/1938/242](analizy/DU_1938_242.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1938_242.json) | [0/1](analizy/kontrola/DU_1938_242.md) | 2026-12-21 12:14 |
| 1169 | 1939-04-05 | [DU/1939/210](analizy/DU_1939_210.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1939_210.json) | [1/4](analizy/kontrola/DU_1939_210.md) | 2026-12-21 12:11 |
| 1168 | 1946-01-03 | [DU/1946/17](analizy/DU_1946_17.md) | 0 | – | – | 2026-12-21 12:06 |
| 1167 | 1947-02-22 | [DU/1947/78](analizy/DU_1947_78.md) | 0 | – | – | 2026-12-21 12:05 |
| 1166 | 1947-07-02 | [DU/1947/265](analizy/DU_1947_265.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1947_265.json) | [1/3](analizy/kontrola/DU_1947_265.md) | 2026-12-21 12:03 |
| 1165 | 1947-07-02 | [DU/1947/266](analizy/DU_1947_266.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1947_266.json) | [1/2](analizy/kontrola/DU_1947_266.md) | 2026-12-21 11:58 |
| 1164 | 1948-11-18 | [DU/1948/456](analizy/DU_1948_456.md) | 0 | – | – | 2026-12-21 11:55 |
| 1163 | 1949-03-09 | [DU/1949/118](analizy/DU_1949_118.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1949_118.json) | [0/1](analizy/kontrola/DU_1949_118.md) | 2026-12-21 11:54 |
| 1162 | 1950-03-20 | [DU/1950/87](analizy/DU_1950_87.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1950_87.json) | [0/2](analizy/kontrola/DU_1950_87.md) | 2026-12-21 11:51 |
| 1161 | 1950-04-04 | [DU/1950/139](analizy/DU_1950_139.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1950_139.json) | [0/1](analizy/kontrola/DU_1950_139.md) | 2026-12-21 11:47 |
| 1160 | 1950-04-26 | [DU/1950/157](analizy/DU_1950_157.md) | 0 | – | – | 2026-12-21 11:44 |
| 1159 | 1950-07-18 | [DU/1950/325](analizy/DU_1950_325.md) | 0 | – | – | 2026-12-21 11:43 |
| 1158 | 1950-07-20 | [DU/1950/270](analizy/DU_1950_270.md) | 0 | – | – | 2026-12-21 11:41 |
| 1157 | 1950-07-20 | [DU/1950/336](analizy/DU_1950_336.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1950_336.json) | [2/2](analizy/kontrola/DU_1950_336.md) | 2026-12-21 11:39 |
| 1156 | 1951-01-08 | [DU/1951/1](analizy/DU_1951_1.md) | 0 | – | – | 2026-12-21 11:35 |
| 1155 | 1951-01-08 | [DU/1951/39](analizy/DU_1951_39.md) | 0 | – | – | 2026-12-21 11:33 |
| 1154 | 1951-01-18 | [DU/1951/28](analizy/DU_1951_28.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1951_28.json) | [1/2](analizy/kontrola/DU_1951_28.md) | 2026-12-21 11:32 |
| 1153 | 1952-11-22 | [DU/1952/309](analizy/DU_1952_309.md) | 0 | – | – | 2026-12-21 11:29 |
| 1152 | 1956-04-27 | [DU/1956/57](analizy/DU_1956_57.md) | 0 | – | – | 2026-12-21 11:27 |
| 1151 | 1956-09-11 | [DU/1956/188](analizy/DU_1956_188.md) | 0 | – | – | 2026-12-21 11:25 |
| 1150 | 1956-11-15 | [DU/1956/243](analizy/DU_1956_243.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1956_243.json) | [0/1](analizy/kontrola/DU_1956_243.md) | 2026-12-21 11:24 |
| 1149 | 1957-05-29 | [DU/1957/137](analizy/DU_1957_137.md) | 0 | – | – | 2026-12-21 11:22 |
| 1148 | 1958-02-25 | [DU/1958/37](analizy/DU_1958_37.md) | 0 | – | – | 2026-12-21 11:21 |
| 1147 | 1958-03-12 | [DU/1958/71](analizy/DU_1958_71.md) | 0 | – | – | 2026-12-21 11:20 |
| 1146 | 1958-03-12 | [DU/1958/72](analizy/DU_1958_72.md) | 0 | – | – | 2026-12-21 11:18 |
| 1145 | 1959-01-31 | [DU/1959/62](analizy/DU_1959_62.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1959_62.json) | [3/5](analizy/kontrola/DU_1959_62.md) | 2026-12-21 11:17 |
| 1144 | 1960-02-17 | [DU/1960/67](analizy/DU_1960_67.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1960_67.json) | [0/1](analizy/kontrola/DU_1960_67.md) | 2026-12-21 11:12 |
| 1143 | 1960-06-14 | [DU/1960/168](analizy/DU_1960_168.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_1960_168.json) | [2/4](analizy/kontrola/DU_1960_168.md) | 2026-12-21 11:08 |
| 1142 | 1961-12-01 | [DU/1961/320](analizy/DU_1961_320.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1961_320.json) | [1/2](analizy/kontrola/DU_1961_320.md) | 2026-12-21 11:01 |
| 1141 | 1963-06-29 | [DU/1963/169](analizy/DU_1963_169.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1963_169.json) | [2/4](analizy/kontrola/DU_1963_169.md) | 2026-12-21 10:56 |
| 1140 | 1964-02-25 | [DU/1964/59](analizy/DU_1964_59.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1964_59.json) | [1/1](analizy/kontrola/DU_1964_59.md) | 2026-12-21 10:51 |
| 1139 | 1964-02-25 | [DU/1964/60](analizy/DU_1964_60.md) | 0 | – | – | 2026-12-21 10:47 |
| 1138 | 1964-04-22 | [DU/1964/86](analizy/DU_1964_86.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1964_86.json) | [0/1](analizy/kontrola/DU_1964_86.md) | 2026-12-21 10:46 |
| 1137 | 1964-04-23 | [DU/1964/93](analizy/DU_1964_93.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1964_93.json) | [0/3](analizy/kontrola/DU_1964_93.md) | 2026-12-21 10:44 |
| 1136 | 1964-04-23 | [DU/1964/94](analizy/DU_1964_94.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1964_94.json) | [0/2](analizy/kontrola/DU_1964_94.md) | 2026-12-21 10:38 |
| 1135 | 1964-11-16 | [DU/1964/276](analizy/DU_1964_276.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1964_276.json) | [1/3](analizy/kontrola/DU_1964_276.md) | 2026-12-21 10:34 |
| 1134 | 1964-11-17 | [DU/1964/296](analizy/DU_1964_296.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1964_296.json) | [1/1](analizy/kontrola/DU_1964_296.md) | 2026-12-21 10:30 |
| 1133 | 1964-11-17 | [DU/1964/297](analizy/DU_1964_297.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1964_297.json) | [0/1](analizy/kontrola/DU_1964_297.md) | 2026-12-21 10:26 |
| 1132 | 1966-06-17 | [DU/1966/151](analizy/DU_1966_151.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1966_151.json) | [2/5](analizy/kontrola/DU_1966_151.md) | 2026-12-21 10:22 |
| 1131 | 1968-04-09 | [DU/1968/65](analizy/DU_1968_65.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1968_65.json) | [0/1](analizy/kontrola/DU_1968_65.md) | 2026-12-21 10:14 |
| 1130 | 1969-07-21 | [DU/1969/151](analizy/DU_1969_151.md) | 0 | – | – | 2026-12-21 10:11 |
| 1129 | 1971-05-20 | [DU/1971/114](analizy/DU_1971_114.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_1971_114.json) | [1/4](analizy/kontrola/DU_1971_114.md) | 2026-12-21 10:09 |
| 1128 | 1971-05-20 | [DU/1971/115](analizy/DU_1971_115.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1971_115.json) | [0/1](analizy/kontrola/DU_1971_115.md) | 2026-12-21 10:01 |
| 1127 | 1971-06-23 | [DU/1971/156](analizy/DU_1971_156.md) | 0 | – | – | 2026-12-21 09:58 |
| 1126 | 1973-06-23 | [DU/1973/152](analizy/DU_1973_152.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1973_152.json) | [0/2](analizy/kontrola/DU_1973_152.md) | 2026-12-21 09:56 |
| 1125 | 1974-05-29 | [DU/1974/117](analizy/DU_1974_117.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1974_117.json) | [1/3](analizy/kontrola/DU_1974_117.md) | 2026-12-21 09:50 |
| 1124 | 1974-06-26 | [DU/1974/141](analizy/DU_1974_141.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_1974_141.json) | [1/3](analizy/kontrola/DU_1974_141.md) | 2026-12-21 09:45 |
| 1123 | 1974-06-26 | [DU/1974/142](analizy/DU_1974_142.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_1974_142.json) | [0/2](analizy/kontrola/DU_1974_142.md) | 2026-12-21 09:39 |
| 1122 | 1974-07-18 | [DU/1974/159](analizy/DU_1974_159.md) | 0 | – | – | 2026-12-21 09:36 |
| 1121 | 1977-12-17 | [DU/1977/163](analizy/DU_1977_163.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1977_163.json) | [0/1](analizy/kontrola/DU_1977_163.md) | 2026-12-21 09:34 |
| 1120 | 1978-12-21 | [DU/1978/130](analizy/DU_1978_130.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1978_130.json) | [2/4](analizy/kontrola/DU_1978_130.md) | 2026-12-21 09:31 |
| 1119 | 1980-01-31 | [DU/1980/18](analizy/DU_1980_18.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1980_18.json) | [1/3](analizy/kontrola/DU_1980_18.md) | 2026-12-21 09:27 |
| 1118 | 1981-05-06 | [DU/1981/58](analizy/DU_1981_58.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1981_58.json) | [0/1](analizy/kontrola/DU_1981_58.md) | 2026-12-21 09:22 |
| 1117 | 1981-07-31 | [DU/1981/101](analizy/DU_1981_101.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1981_101.json) | [3/3](analizy/kontrola/DU_1981_101.md) | 2026-12-21 09:19 |
| 1116 | 1981-09-25 | [DU/1981/122](analizy/DU_1981_122.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1981_122.json) | [3/3](analizy/kontrola/DU_1981_122.md) | 2026-12-21 09:14 |
| 1115 | 1981-09-25 | [DU/1981/123](analizy/DU_1981_123.md) | 5 | [4/5 (80%)](analizy/weryfikacja/DU_1981_123.json) | [3/5](analizy/kontrola/DU_1981_123.md) | 2026-12-21 09:09 |
| 1114 | 1982-01-26 | [DU/1982/19](analizy/DU_1982_19.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1982_19.json) | [4/5](analizy/kontrola/DU_1982_19.md) | 2026-12-21 09:04 |
| 1113 | 1982-03-26 | [DU/1982/80](analizy/DU_1982_80.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1982_80.json) | [3/3](analizy/kontrola/DU_1982_80.md) | 2026-12-21 08:56 |
| 1112 | 1982-03-26 | [DU/1982/84](analizy/DU_1982_84.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 5 | [5/5 (100%)](analizy/weryfikacja/DU_1982_84.json) | [3/5](analizy/kontrola/DU_1982_84.md) | 2026-12-21 08:51 |
| 1111 | 1982-05-26 | [DU/1982/124](analizy/DU_1982_124.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1982_124.json) | [3/5](analizy/kontrola/DU_1982_124.md) | 2026-12-21 08:45 |
| 1110 | 1982-07-06 | [DU/1982/145](analizy/DU_1982_145.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1982_145.json) | [2/3](analizy/kontrola/DU_1982_145.md) | 2026-12-21 08:37 |
| 1109 | 1982-07-06 | [DU/1982/147](analizy/DU_1982_147.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1982_147.json) | [0/2](analizy/kontrola/DU_1982_147.md) | 2026-12-21 08:32 |
| 1108 | 1982-09-16 | [DU/1982/210](analizy/DU_1982_210.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1982_210.json) | [2/3](analizy/kontrola/DU_1982_210.md) | 2026-12-21 08:27 |
| 1107 | 1982-09-16 | [DU/1982/214](analizy/DU_1982_214.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1982_214.json) | [1/2](analizy/kontrola/DU_1982_214.md) | 2026-12-21 08:22 |
| 1106 | 1982-10-08 | [DU/1982/217](analizy/DU_1982_217.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1982_217.json) | [4/4](analizy/kontrola/DU_1982_217.md) | 2026-12-21 08:17 |
| 1105 | 1982-10-26 | [DU/1982/230](analizy/DU_1982_230.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1982_230.json) | [3/4](analizy/kontrola/DU_1982_230.md) | 2026-12-21 08:11 |
| 1104 | 1983-06-24 | [DU/1983/163](analizy/DU_1983_163.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1983_163.json) | [2/5](analizy/kontrola/DU_1983_163.md) | 2026-12-21 08:04 |
| 1103 | 1983-07-14 | [DU/1983/173](analizy/DU_1983_173.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1983_173.json) | [0/3](analizy/kontrola/DU_1983_173.md) | 2026-12-21 07:59 |
| 1102 | 1983-07-21 | [DU/1983/177](analizy/DU_1983_177.md) | 0 | – | – | 2026-12-21 07:56 |
| 1101 | 1983-07-28 | [DU/1983/207](analizy/DU_1983_207.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1983_207.json) | [2/4](analizy/kontrola/DU_1983_207.md) | 2026-12-21 07:55 |
| 1100 | 1984-01-26 | [DU/1984/24](analizy/DU_1984_24.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1984_24.json) | [1/3](analizy/kontrola/DU_1984_24.md) | 2026-12-21 07:49 |
| 1099 | 1984-01-26 | [DU/1984/26](analizy/DU_1984_26.md) | 0 | – | – | 2026-12-21 07:45 |
| 1098 | 1984-04-06 | [DU/1984/97](analizy/DU_1984_97.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1984_97.json) | [2/3](analizy/kontrola/DU_1984_97.md) | 2026-12-21 07:44 |
| 1097 | 1984-07-21 | [DU/1984/190](analizy/DU_1984_190.md) | 0 | – | – | 2026-12-21 07:39 |
| 1096 | 1984-07-21 | [DU/1984/191](analizy/DU_1984_191.md) | 0 | – | – | 2026-12-21 07:37 |
| 1095 | 1984-07-21 | [DU/1984/192](analizy/DU_1984_192.md) | 0 | – | – | 2026-12-21 07:35 |
| 1094 | 1984-11-15 | [DU/1984/268](analizy/DU_1984_268.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1984_268.json) | [2/2](analizy/kontrola/DU_1984_268.md) | 2026-12-21 07:32 |
| 1093 | 1984-11-15 | [DU/1984/272](analizy/DU_1984_272.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1984_272.json) | [0/2](analizy/kontrola/DU_1984_272.md) | 2026-12-21 07:27 |
| 1092 | 1984-12-03 | [DU/1984/282](analizy/DU_1984_282.md) | 0 | – | – | 2026-12-21 07:22 |
| 1091 | 1985-03-14 | [DU/1985/49](analizy/DU_1985_49.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_1985_49.json) | [3/6](analizy/kontrola/DU_1985_49.md) | 2026-12-21 07:20 |
| 1090 | 1985-03-21 | [DU/1985/60](analizy/DU_1985_60.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1985_60.json) | [3/4](analizy/kontrola/DU_1985_60.md) | 2026-12-21 07:14 |
| 1089 | 1985-04-18 | [DU/1985/85](analizy/DU_1985_85.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1985_85.json) | [0/3](analizy/kontrola/DU_1985_85.md) | 2026-12-21 07:08 |
| 1088 | 1985-04-18 | [DU/1985/90](analizy/DU_1985_90.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1985_90.json) | [2/3](analizy/kontrola/DU_1985_90.md) | 2026-12-21 07:04 |
| 1087 | 1985-04-18 | [DU/1985/91](analizy/DU_1985_91.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1985_91.json) | [4/5](analizy/kontrola/DU_1985_91.md) | 2026-12-21 07:00 |
| 1086 | 1985-07-10 | [DU/1985/142](analizy/DU_1985_142.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1985_142.json) | [0/2](analizy/kontrola/DU_1985_142.md) | 2026-12-21 06:53 |
| 1085 | 1985-07-31 | [DU/1985/174](analizy/DU_1985_174.md) | 0 | – | – | 2026-12-21 06:45 |
| 1084 | 1986-07-17 | [DU/1986/126](analizy/DU_1986_126.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_1986_126.json) | [0/1](analizy/kontrola/DU_1986_126.md) | 2026-12-21 06:44 |
| 1083 | 1987-07-15 | [DU/1987/123](analizy/DU_1987_123.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 3 | [3/3 (100%)](analizy/weryfikacja/DU_1987_123.json) | [1/3](analizy/kontrola/DU_1987_123.md) | 2026-12-21 06:40 |
| 1082 | 1987-09-25 | [DU/1987/157](analizy/DU_1987_157.md) | 0 | – | – | 2026-12-21 06:36 |
| 1081 | 1989-01-31 | [DU/1989/10](analizy/DU_1989_10.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1989_10.json) | [1/2](analizy/kontrola/DU_1989_10.md) | 2026-12-21 06:35 |
| 1080 | 1989-01-31 | [DU/1989/14](analizy/DU_1989_14.md) | 0 | – | – | 2026-12-21 06:31 |
| 1079 | 1989-02-15 | [DU/1989/36](analizy/DU_1989_36.md) | 0 | – | – | 2026-12-21 06:30 |
| 1078 | 1989-03-22 | [DU/1989/92](analizy/DU_1989_92.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1989_92.json) | [1/5](analizy/kontrola/DU_1989_92.md) | 2026-12-21 06:29 |
| 1077 | 1989-04-07 | [DU/1989/104](analizy/DU_1989_104.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1989_104.json) | [2/3](analizy/kontrola/DU_1989_104.md) | 2026-12-21 06:24 |
| 1076 | 1989-04-07 | [DU/1989/106](analizy/DU_1989_106.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 3 | [3/3 (100%)](analizy/weryfikacja/DU_1989_106.json) | [2/3](analizy/kontrola/DU_1989_106.md) | 2026-12-21 06:19 |
| 1075 | 1989-05-17 | [DU/1989/154](analizy/DU_1989_154.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1989_154.json) | [1/4](analizy/kontrola/DU_1989_154.md) | 2026-12-21 06:15 |
| 1074 | 1989-05-17 | [DU/1989/155](analizy/DU_1989_155.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1989_155.json) | [2/4](analizy/kontrola/DU_1989_155.md) | 2026-12-21 06:09 |
| 1073 | 1989-05-17 | [DU/1989/163](analizy/DU_1989_163.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1989_163.json) | [3/5](analizy/kontrola/DU_1989_163.md) | 2026-12-21 06:03 |
| 1072 | 1989-05-24 | [DU/1989/172](analizy/DU_1989_172.md) | 0 | – | – | 2026-12-21 05:55 |
| 1071 | 1989-05-29 | [DU/1989/178](analizy/DU_1989_178.md) | 0 | – | – | 2026-12-21 05:53 |
| 1070 | 1989-05-29 | [DU/1989/179](analizy/DU_1989_179.md) | 0 | – | – | 2026-12-21 05:52 |
| 1069 | 1989-05-29 | [DU/1989/184](analizy/DU_1989_184.md) | 0 | – | – | 2026-12-21 05:50 |
| 1068 | 1989-05-29 | [DU/1989/185](analizy/DU_1989_185.md) | 0 | – | – | 2026-12-21 05:49 |
| 1067 | 1989-05-30 | [DU/1989/194](analizy/DU_1989_194.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1989_194.json) | [1/1](analizy/kontrola/DU_1989_194.md) | 2026-12-21 05:47 |
| 1066 | 1989-05-30 | [DU/1989/195](analizy/DU_1989_195.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1989_195.json) | [1/3](analizy/kontrola/DU_1989_195.md) | 2026-12-21 05:44 |
| 1065 | 1989-11-23 | [DU/1989/386](analizy/DU_1989_386.md) | 0 | – | – | 2026-12-21 05:40 |
| 1064 | 1989-11-23 | [DU/1989/388](analizy/DU_1989_388.md) | 0 | – | – | 2026-12-21 05:39 |
| 1063 | 1989-11-30 | [DU/1989/406](analizy/DU_1989_406.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1989_406.json) | [0/1](analizy/kontrola/DU_1989_406.md) | 2026-12-21 05:37 |
| 1062 | 1989-12-07 | [DU/1989/390](analizy/DU_1989_390.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1989_390.json) | [0/1](analizy/kontrola/DU_1989_390.md) | 2026-12-21 05:35 |
| 1061 | 1989-12-28 | [DU/1989/440](analizy/DU_1989_440.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1989_440.json) | [0/1](analizy/kontrola/DU_1989_440.md) | 2026-12-21 05:32 |
| 1060 | 1990-02-24 | [DU/1990/89](analizy/DU_1990_89.md) | 0 | – | – | 2026-12-21 05:29 |
| 1059 | 1990-03-08 | [DU/1990/95](analizy/DU_1990_95.md) | 5 | [4/5 (80%)](analizy/weryfikacja/DU_1990_95.json) | [4/5](analizy/kontrola/DU_1990_95.md) | 2026-12-21 05:28 |
| 1058 | 1990-04-06 | [DU/1990/159](analizy/DU_1990_159.md) | 0 | – | – | 2026-12-21 05:19 |
| 1057 | 1990-04-06 | [DU/1990/160](analizy/DU_1990_160.md) | 0 | – | – | 2026-12-21 05:18 |
| 1056 | 1990-04-06 | [DU/1990/179](analizy/DU_1990_179.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1990_179.json) | [2/5](analizy/kontrola/DU_1990_179.md) | 2026-12-21 05:17 |
| 1055 | 1990-05-10 | [DU/1990/191](analizy/DU_1990_191.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1990_191.json) | [0/1](analizy/kontrola/DU_1990_191.md) | 2026-12-21 05:09 |
| 1054 | 1990-05-17 | [DU/1990/198](analizy/DU_1990_198.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_1990_198.json) | [0/1](analizy/kontrola/DU_1990_198.md) | 2026-12-21 05:05 |
| 1053 | 1990-06-08 | [DU/1990/252](analizy/DU_1990_252.md) | 0 | – | – | 2026-12-21 05:03 |
| 1052 | 1990-06-21 | [DU/1990/255](analizy/DU_1990_255.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1990_255.json) | [1/2](analizy/kontrola/DU_1990_255.md) | 2026-12-21 05:02 |
| 1051 | 1990-06-21 | [DU/1990/256](analizy/DU_1990_256.md) | 0 | – | – | 2026-12-21 04:59 |
| 1050 | 1990-07-13 | [DU/1990/306](analizy/DU_1990_306.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1990_306.json) | [0/1](analizy/kontrola/DU_1990_306.md) | 2026-12-21 04:58 |
| 1049 | 1990-07-20 | [DU/1990/310](analizy/DU_1990_310.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1990_310.json) | [1/3](analizy/kontrola/DU_1990_310.md) | 2026-12-21 04:56 |
| 1048 | 1990-10-12 | [DU/1990/461](analizy/DU_1990_461.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_1990_461.json) | [2/6](analizy/kontrola/DU_1990_461.md) | 2026-12-21 04:53 |
| 1047 | 1990-10-12 | [DU/1990/462](analizy/DU_1990_462.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1990_462.json) | [2/4](analizy/kontrola/DU_1990_462.md) | 2026-12-21 04:45 |
| 1046 | 1990-10-25 | [DU/1991/17](analizy/DU_1991_17.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1991_17.json) | [1/2](analizy/kontrola/DU_1991_17.md) | 2026-12-21 04:36 |
| 1045 | 1990-11-09 | [DU/1991/72](analizy/DU_1991_72.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1991_72.json) | [0/1](analizy/kontrola/DU_1991_72.md) | 2026-12-21 04:32 |
| 1044 | 1990-12-14 | [DU/1990/517](analizy/DU_1990_517.md) | 0 | – | – | 2026-12-21 04:28 |
| 1043 | 1990-12-14 | [DU/1990/540](analizy/DU_1990_540.md) | 0 | – | – | 2026-12-21 04:26 |
| 1042 | 1990-12-20 | [DU/1991/24](analizy/DU_1991_24.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1991_24.json) | [2/3](analizy/kontrola/DU_1991_24.md) | 2026-12-21 04:25 |
| 1041 | 1990-12-21 | [DU/1991/27](analizy/DU_1991_27.md) | 7 | [7/7 (100%)](analizy/weryfikacja/DU_1991_27.json) | [3/7](analizy/kontrola/DU_1991_27.md) | 2026-12-21 04:17 |
| 1040 | 1991-01-12 | [DU/1991/31](analizy/DU_1991_31.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1991_31.json) | [2/2](analizy/kontrola/DU_1991_31.md) | 2026-12-21 04:10 |
| 1039 | 1991-01-24 | [DU/1991/75](analizy/DU_1991_75.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1991_75.json) | [0/2](analizy/kontrola/DU_1991_75.md) | 2026-12-21 04:04 |
| 1038 | 1991-02-14 | [DU/1991/91](analizy/DU_1991_91.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 4 | [4/4 (100%)](analizy/weryfikacja/DU_1991_91.json) | [2/4](analizy/kontrola/DU_1991_91.md) | 2026-12-21 03:59 |
| 1037 | 1991-02-14 | [DU/1991/92](analizy/DU_1991_92.md) | 0 | – | – | 2026-12-21 03:53 |
| 1036 | 1991-02-23 | [DU/1991/149](analizy/DU_1991_149.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1991_149.json) | [0/2](analizy/kontrola/DU_1991_149.md) | 2026-12-21 03:51 |
| 1035 | 1991-03-21 | [DU/1991/131](analizy/DU_1991_131.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1991_131.json) | [3/4](analizy/kontrola/DU_1991_131.md) | 2026-12-21 03:46 |
| 1034 | 1991-04-19 | [DU/1991/179](analizy/DU_1991_179.md) | 6 | [5/6 (83%)](analizy/weryfikacja/DU_1991_179.json) | [1/6](analizy/kontrola/DU_1991_179.md) | 2026-12-21 03:40 |
| 1033 | 1991-05-23 | [DU/1991/234](analizy/DU_1991_234.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1991_234.json) | [2/3](analizy/kontrola/DU_1991_234.md) | 2026-12-21 03:33 |
| 1032 | 1991-05-23 | [DU/1991/235](analizy/DU_1991_235.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1991_235.json) | [2/3](analizy/kontrola/DU_1991_235.md) | 2026-12-21 03:27 |
| 1031 | 1991-05-23 | [DU/1991/236](analizy/DU_1991_236.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1991_236.json) | [1/2](analizy/kontrola/DU_1991_236.md) | 2026-12-21 03:21 |
| 1030 | 1991-06-14 | [DU/1991/259](analizy/DU_1991_259.md) | 0 | – | – | 2026-12-21 03:16 |
| 1029 | 1991-06-14 | [DU/1991/266](analizy/DU_1991_266.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1991_266.json) | [1/2](analizy/kontrola/DU_1991_266.md) | 2026-12-21 03:14 |
| 1028 | 1991-07-04 | [DU/1991/287](analizy/DU_1991_287.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1991_287.json) | [2/3](analizy/kontrola/DU_1991_287.md) | 2026-12-21 03:10 |
| 1027 | 1991-07-20 | [DU/1991/335](analizy/DU_1991_335.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1991_335.json) | [3/3](analizy/kontrola/DU_1991_335.md) | 2026-12-21 03:05 |
| 1026 | 1991-07-26 | [DU/1991/350](analizy/DU_1991_350.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1991_350.json) | [1/2](analizy/kontrola/DU_1991_350.md) | 2026-12-21 02:59 |
| 1025 | 1991-08-24 | [DU/1991/351](analizy/DU_1991_351.md) | 6 | [5/6 (83%)](analizy/weryfikacja/DU_1991_351.json) | [4/6](analizy/kontrola/DU_1991_351.md) | 2026-12-21 02:53 |
| 1024 | 1991-08-24 | [DU/1991/400](analizy/DU_1991_400.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1991_400.json) | [2/4](analizy/kontrola/DU_1991_400.md) | 2026-12-21 02:46 |
| 1023 | 1991-08-30 | [DU/1991/373](analizy/DU_1991_373.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1991_373.json) | [0/1](analizy/kontrola/DU_1991_373.md) | 2026-12-21 02:38 |
| 1022 | 1991-09-07 | [DU/1991/425](analizy/DU_1991_425.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1991_425.json) | [1/4](analizy/kontrola/DU_1991_425.md) | 2026-12-21 02:34 |
| 1021 | 1991-09-28 | [DU/1991/444](analizy/DU_1991_444.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1991_444.json) | [2/4](analizy/kontrola/DU_1991_444.md) | 2026-12-21 02:26 |
| 1020 | 1991-10-19 | [DU/1991/464](analizy/DU_1991_464.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1991_464.json) | [1/4](analizy/kontrola/DU_1991_464.md) | 2026-12-21 02:19 |
| 1019 | 1991-10-25 | [DU/1991/493](analizy/DU_1991_493.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1991_493.json) | [1/4](analizy/kontrola/DU_1991_493.md) | 2026-12-21 02:13 |
| 1018 | 1992-02-15 | [DU/1992/86](analizy/DU_1992_86.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_1992_86.json) | [1/2](analizy/kontrola/DU_1992_86.md) | 2026-12-21 02:07 |
| 1017 | 1992-06-20 | [DU/1992/254](analizy/DU_1992_254.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_1992_254.json) | [3/4](analizy/kontrola/DU_1992_254.md) | 2026-12-21 02:02 |
| 1016 | 1992-10-07 | [DU/1992/428](analizy/DU_1992_428.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1992_428.json) | [3/3](analizy/kontrola/DU_1992_428.md) | 2026-12-21 01:57 |
| 1015 | 1992-10-16 | [DU/1992/450](analizy/DU_1992_450.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1992_450.json) | [3/3](analizy/kontrola/DU_1992_450.md) | 2026-12-21 01:51 |
| 1014 | 1992-10-16 | [DU/1992/451](analizy/DU_1992_451.md) | 0 | – | – | 2026-12-21 01:45 |
| 1013 | 1992-11-06 | [DU/1992/462](analizy/DU_1992_462.md) | 0 | – | – | 2026-12-21 01:43 |
| 1012 | 1992-12-29 | [DU/1993/34](analizy/DU_1993_34.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1993_34.json) | [3/5](analizy/kontrola/DU_1993_34.md) | 2026-12-21 01:42 |
| 1011 | 1993-01-07 | [DU/1993/78](analizy/DU_1993_78.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 4 | [4/4 (100%)](analizy/weryfikacja/DU_1993_78.json) | [1/4](analizy/kontrola/DU_1993_78.md) | 2026-12-21 01:35 |
| 1010 | 1993-01-07 | [DU/1993/226](analizy/DU_1993_226.md) | 0 | – | – | 2026-12-21 01:30 |
| 1009 | 1993-02-03 | [DU/1993/82](analizy/DU_1993_82.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1993_82.json) | [1/2](analizy/kontrola/DU_1993_82.md) | 2026-12-21 01:29 |
| 1008 | 1993-02-19 | [DU/1993/154](analizy/DU_1993_154.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1993_154.json) | [1/2](analizy/kontrola/DU_1993_154.md) | 2026-12-21 01:24 |
| 1007 | 1993-04-16 | [DU/1993/200](analizy/DU_1993_200.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1993_200.json) | [0/1](analizy/kontrola/DU_1993_200.md) | 2026-12-21 01:20 |
| 1006 | 1993-04-16 | [DU/1993/211](analizy/DU_1993_211.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1993_211.json) | [2/4](analizy/kontrola/DU_1993_211.md) | 2026-12-21 01:18 |
| 1005 | 1993-12-10 | [DU/1994/36](analizy/DU_1994_36.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1994_36.json) | [2/3](analizy/kontrola/DU_1994_36.md) | 2026-12-21 01:13 |
| 1004 | 1993-12-29 | [DU/1993/648](analizy/DU_1993_648.md) | 0 | – | – | 2026-12-21 01:07 |
| 1003 | 1994-02-04 | [DU/1994/83](analizy/DU_1994_83.md) | 3 | [1/3 (33%)](analizy/weryfikacja/DU_1994_83.json) | [0/3](analizy/kontrola/DU_1994_83.md) | 2026-12-21 01:05 |
| 1002 | 1994-02-18 | [DU/1994/214](analizy/DU_1994_214.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1994_214.json) | [2/3](analizy/kontrola/DU_1994_214.md) | 2026-12-21 01:00 |
| 1001 | 1994-03-04 | [DU/1994/163](analizy/DU_1994_163.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1994_163.json) | [1/3](analizy/kontrola/DU_1994_163.md) | 2026-12-21 00:55 |
| 1000 | 1994-03-10 | [DU/1994/225](analizy/DU_1994_225.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1994_225.json) | [1/2](analizy/kontrola/DU_1994_225.md) | 2026-12-21 00:50 |
| 999 | 1994-05-13 | [DU/1994/323](analizy/DU_1994_323.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1994_323.json) | [1/2](analizy/kontrola/DU_1994_323.md) | 2026-12-21 00:46 |
| 998 | 1994-05-13 | [DU/1994/324](analizy/DU_1994_324.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1994_324.json) | [1/2](analizy/kontrola/DU_1994_324.md) | 2026-12-21 00:42 |
| 997 | 1994-06-10 | [DU/1994/363](analizy/DU_1994_363.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1994_363.json) | [1/3](analizy/kontrola/DU_1994_363.md) | 2026-12-21 00:36 |
| 996 | 1994-06-10 | [DU/1994/395](analizy/DU_1994_395.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1994_395.json) | [0/1](analizy/kontrola/DU_1994_395.md) | 2026-12-21 00:33 |
| 995 | 1994-06-24 | [DU/1994/388](analizy/DU_1994_388.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1994_388.json) | [2/3](analizy/kontrola/DU_1994_388.md) | 2026-12-21 00:30 |
| 994 | 1994-06-24 | [DU/1994/396](analizy/DU_1994_396.md) | 0 | – | – | 2026-12-21 00:26 |
| 993 | 1994-07-07 | [DU/1994/386](analizy/DU_1994_386.md) | 0 | – | – | 2026-12-21 00:25 |
| 992 | 1994-07-07 | [DU/1994/398](analizy/DU_1994_398.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1994_398.json) | [1/4](analizy/kontrola/DU_1994_398.md) | 2026-12-21 00:22 |
| 991 | 1994-07-07 | [DU/1994/414](analizy/DU_1994_414.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1994_414.json) | [3/4](analizy/kontrola/DU_1994_414.md) | 2026-12-21 00:17 |
| 990 | 1994-08-19 | [DU/1994/535](analizy/DU_1994_535.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1994_535.json) | [3/5](analizy/kontrola/DU_1994_535.md) | 2026-12-21 00:08 |
| 989 | 1994-08-26 | [DU/1994/473](analizy/DU_1994_473.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1994_473.json) | [0/2](analizy/kontrola/DU_1994_473.md) | 2026-12-21 00:02 |
| 988 | 1994-09-02 | [DU/1994/537](analizy/DU_1994_537.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1994_537.json) | [0/1](analizy/kontrola/DU_1994_537.md) | 2026-12-20 23:57 |
| 987 | 1994-09-29 | [DU/1994/591](analizy/DU_1994_591.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1994_591.json) | [0/2](analizy/kontrola/DU_1994_591.md) | 2026-12-20 22:51 |
| 986 | 1994-10-12 | [DU/1994/567](analizy/DU_1994_567.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1994_567.json) | [1/2](analizy/kontrola/DU_1994_567.md) | 2026-12-20 22:46 |
| 985 | 1994-10-12 | [DU/1994/593](analizy/DU_1994_593.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1994_593.json) | [4/5](analizy/kontrola/DU_1994_593.md) | 2026-12-20 22:42 |
| 984 | 1994-10-20 | [DU/1994/600](analizy/DU_1994_600.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1994_600.json) | [2/2](analizy/kontrola/DU_1994_600.md) | 2026-12-20 22:35 |
| 983 | 1994-10-27 | [DU/1994/627](analizy/DU_1994_627.md) | 5 | [4/5 (80%)](analizy/weryfikacja/DU_1994_627.json) | [0/5](analizy/kontrola/DU_1994_627.md) | 2026-12-20 21:29 |
| 982 | 1994-12-23 | [DU/1995/59](analizy/DU_1995_59.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 4 | [4/4 (100%)](analizy/weryfikacja/DU_1995_59.json) | [2/4](analizy/kontrola/DU_1995_59.md) | 2026-12-20 21:22 |
| 981 | 1995-01-05 | [DU/1995/60](analizy/DU_1995_60.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 3 | [3/3 (100%)](analizy/weryfikacja/DU_1995_60.json) | [1/3](analizy/kontrola/DU_1995_60.md) | 2026-12-20 21:16 |
| 980 | 1995-01-05 | [DU/1995/121](analizy/DU_1995_121.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_1995_121.json) | [0/2](analizy/kontrola/DU_1995_121.md) | 2026-12-20 21:12 |
| 979 | 1995-02-03 | [DU/1995/78](analizy/DU_1995_78.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1995_78.json) | [2/5](analizy/kontrola/DU_1995_78.md) | 2026-12-20 21:08 |
| 978 | 1995-03-16 | [DU/1995/243](analizy/DU_1995_243.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1995_243.json) | [1/3](analizy/kontrola/DU_1995_243.md) | 2026-12-20 21:01 |
| 977 | 1995-06-22 | [DU/1995/433](analizy/DU_1995_433.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1995_433.json) | [2/4](analizy/kontrola/DU_1995_433.md) | 2026-12-20 20:54 |
| 976 | 1995-06-29 | [DU/1995/439](analizy/DU_1995_439.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1995_439.json) | [1/3](analizy/kontrola/DU_1995_439.md) | 2026-12-20 20:47 |
| 975 | 1995-06-30 | [DU/1995/479](analizy/DU_1995_479.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1995_479.json) | [1/1](analizy/kontrola/DU_1995_479.md) | 2026-12-20 20:42 |
| 974 | 1995-06-30 | [DU/1995/480](analizy/DU_1995_480.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1995_480.json) | [3/4](analizy/kontrola/DU_1995_480.md) | 2026-12-20 20:37 |
| 973 | 1995-06-30 | [DU/1995/481](analizy/DU_1995_481.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1995_481.json) | [0/2](analizy/kontrola/DU_1995_481.md) | 2026-12-20 20:29 |
| 972 | 1995-06-30 | [DU/1995/482](analizy/DU_1995_482.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1995_482.json) | [0/3](analizy/kontrola/DU_1995_482.md) | 2026-12-20 20:24 |
| 971 | 1995-10-13 | [DU/1995/702](analizy/DU_1995_702.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1995_702.json) | [1/2](analizy/kontrola/DU_1995_702.md) | 2026-12-20 20:17 |
| 970 | 1995-10-13 | [DU/1995/713](analizy/DU_1995_713.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1995_713.json) | [3/5](analizy/kontrola/DU_1995_713.md) | 2026-12-20 20:10 |
| 969 | 1995-10-26 | [DU/1995/654](analizy/DU_1995_654.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1995_654.json) | [1/3](analizy/kontrola/DU_1995_654.md) | 2026-12-20 20:04 |
| 968 | 1995-11-09 | [DU/1996/55](analizy/DU_1996_55.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1996_55.json) | [0/3](analizy/kontrola/DU_1996_55.md) | 2026-12-20 19:57 |
| 967 | 1995-11-30 | [DU/1996/32](analizy/DU_1996_32.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1996_32.json) | [1/3](analizy/kontrola/DU_1996_32.md) | 2026-12-20 19:53 |
| 966 | 1995-12-01 | [DU/1995/792](analizy/DU_1995_792.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1995_792.json) | [2/4](analizy/kontrola/DU_1995_792.md) | 2026-12-20 19:47 |
| 965 | 1995-12-14 | [DU/1996/3](analizy/DU_1996_3.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1996_3.json) | [4/4](analizy/kontrola/DU_1996_3.md) | 2026-12-20 19:42 |
| 964 | 1995-12-14 | [DU/1996/56](analizy/DU_1996_56.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1996_56.json) | [0/1](analizy/kontrola/DU_1996_56.md) | 2026-12-20 19:36 |
| 963 | 1995-12-22 | [DU/1996/42](analizy/DU_1996_42.md) | 0 | – | – | 2026-12-20 19:33 |
| 962 | 1996-02-16 | [DU/1996/176](analizy/DU_1996_176.md) | 0 | – | – | 2026-12-20 19:31 |
| 961 | 1996-05-09 | [DU/1996/350](analizy/DU_1996_350.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1996_350.json) | [1/5](analizy/kontrola/DU_1996_350.md) | 2026-12-20 19:30 |
| 960 | 1996-05-30 | [DU/1996/356](analizy/DU_1996_356.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1996_356.json) | [0/2](analizy/kontrola/DU_1996_356.md) | 2026-12-20 19:22 |
| 959 | 1996-05-31 | [DU/1996/395](analizy/DU_1996_395.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1996_395.json) | [0/1](analizy/kontrola/DU_1996_395.md) | 2026-12-20 19:18 |
| 958 | 1996-06-14 | [DU/1996/406](analizy/DU_1996_406.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1996_406.json) | [1/3](analizy/kontrola/DU_1996_406.md) | 2026-12-20 19:12 |
| 957 | 1996-06-21 | [DU/1996/491](analizy/DU_1996_491.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1996_491.json) | [1/2](analizy/kontrola/DU_1996_491.md) | 2026-12-20 19:08 |
| 956 | 1996-07-04 | [DU/1996/464](analizy/DU_1996_464.md) | 0 | – | – | 2026-12-20 19:02 |
| 955 | 1996-07-05 | [DU/1996/475](analizy/DU_1996_475.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1996_475.json) | [3/4](analizy/kontrola/DU_1996_475.md) | 2026-12-20 19:00 |
| 954 | 1996-08-08 | [DU/1996/492](analizy/DU_1996_492.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 3 | [3/3 (100%)](analizy/weryfikacja/DU_1996_492.json) | [1/3](analizy/kontrola/DU_1996_492.md) | 2026-12-20 18:54 |
| 953 | 1996-08-08 | [DU/1996/497](analizy/DU_1996_497.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_1996_497.json) | [0/1](analizy/kontrola/DU_1996_497.md) | 2026-12-20 18:48 |
| 952 | 1996-08-30 | [DU/1996/561](analizy/DU_1996_561.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1996_561.json) | [3/5](analizy/kontrola/DU_1996_561.md) | 2026-12-20 18:44 |
| 951 | 1996-09-13 | [DU/1996/622](analizy/DU_1996_622.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1996_622.json) | [3/3](analizy/kontrola/DU_1996_622.md) | 2026-12-20 18:36 |
| 950 | 1996-11-07 | [DU/1996/722](analizy/DU_1996_722.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1996_722.json) | [1/1](analizy/kontrola/DU_1996_722.md) | 2026-12-20 18:31 |
| 949 | 1996-11-21 | [DU/1997/24](analizy/DU_1997_24.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1997_24.json) | [2/4](analizy/kontrola/DU_1997_24.md) | 2026-12-20 18:28 |
| 948 | 1996-12-05 | [DU/1997/152](analizy/DU_1997_152.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1997_152.json) | [2/4](analizy/kontrola/DU_1997_152.md) | 2026-12-20 18:22 |
| 947 | 1996-12-06 | [DU/1996/703](analizy/DU_1996_703.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_1996_703.json) | [2/3](analizy/kontrola/DU_1996_703.md) | 2026-12-20 18:15 |
| 946 | 1996-12-20 | [DU/1996/776](analizy/DU_1996_776.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1996_776.json) | [0/1](analizy/kontrola/DU_1996_776.md) | 2026-12-20 18:10 |
| 945 | 1996-12-20 | [DU/1996/777](analizy/DU_1996_777.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1996_777.json) | [1/1](analizy/kontrola/DU_1996_777.md) | 2026-12-20 18:07 |
| 944 | 1996-12-20 | [DU/1997/43](analizy/DU_1997_43.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_43.json) | [2/2](analizy/kontrola/DU_1997_43.md) | 2026-12-20 18:04 |
| 943 | 1996-12-20 | [DU/1997/44](analizy/DU_1997_44.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1997_44.json) | [3/5](analizy/kontrola/DU_1997_44.md) | 2026-12-20 17:58 |
| 942 | 1997-02-07 | [DU/1997/84](analizy/DU_1997_84.md) | 0 | – | – | 2026-12-20 17:52 |
| 941 | 1997-02-20 | [DU/1997/163](analizy/DU_1997_163.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_163.json) | [2/2](analizy/kontrola/DU_1997_163.md) | 2026-12-20 17:51 |
| 940 | 1997-02-20 | [DU/1997/251](analizy/DU_1997_251.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_251.json) | [1/2](analizy/kontrola/DU_1997_251.md) | 2026-12-20 17:47 |
| 939 | 1997-02-20 | [DU/1997/252](analizy/DU_1997_252.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1997_252.json) | [0/3](analizy/kontrola/DU_1997_252.md) | 2026-12-20 17:40 |
| 938 | 1997-02-20 | [DU/1997/253](analizy/DU_1997_253.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_253.json) | [1/2](analizy/kontrola/DU_1997_253.md) | 2026-12-20 17:34 |
| 937 | 1997-02-20 | [DU/1997/254](analizy/DU_1997_254.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_254.json) | [1/2](analizy/kontrola/DU_1997_254.md) | 2026-12-20 16:57 |
| 936 | 1997-03-06 | [DU/1997/164](analizy/DU_1997_164.md) | 0 | – | – | 2026-12-20 16:53 |
| 935 | 1997-03-06 | [DU/1997/165](analizy/DU_1997_165.md) | 0 | – | – | 2026-12-20 16:51 |
| 934 | 1997-04-10 | [DU/1997/348](analizy/DU_1997_348.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1997_348.json) | [2/5](analizy/kontrola/DU_1997_348.md) | 2026-12-20 16:50 |
| 933 | 1997-05-08 | [DU/1997/484](analizy/DU_1997_484.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_1997_484.json) | [0/2](analizy/kontrola/DU_1997_484.md) | 2026-12-20 16:44 |
| 932 | 1997-06-06 | [DU/1997/553](analizy/DU_1997_553.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_553.json) | [1/2](analizy/kontrola/DU_1997_553.md) | 2026-12-20 16:39 |
| 931 | 1997-06-06 | [DU/1997/554](analizy/DU_1997_554.md) | 0 | – | – | 2026-12-20 16:34 |
| 930 | 1997-06-06 | [DU/1997/555](analizy/DU_1997_555.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1997_555.json) | [2/3](analizy/kontrola/DU_1997_555.md) | 2026-12-20 16:31 |
| 929 | 1997-06-06 | [DU/1997/556](analizy/DU_1997_556.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1997_556.json) | [0/1](analizy/kontrola/DU_1997_556.md) | 2026-12-20 16:25 |
| 928 | 1997-06-06 | [DU/1997/557](analizy/DU_1997_557.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1997_557.json) | [2/3](analizy/kontrola/DU_1997_557.md) | 2026-12-20 16:21 |
| 927 | 1997-06-19 | [DU/1997/628](analizy/DU_1997_628.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_628.json) | [1/2](analizy/kontrola/DU_1997_628.md) | 2026-12-20 16:12 |
| 926 | 1997-06-19 | [DU/1997/642](analizy/DU_1997_642.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1997_642.json) | [0/1](analizy/kontrola/DU_1997_642.md) | 2026-12-20 16:08 |
| 925 | 1997-06-20 | [DU/1997/602](analizy/DU_1997_602.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_602.json) | [1/2](analizy/kontrola/DU_1997_602.md) | 2026-12-20 16:04 |
| 924 | 1997-06-25 | [DU/1997/673](analizy/DU_1997_673.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_673.json) | [0/2](analizy/kontrola/DU_1997_673.md) | 2026-12-20 16:00 |
| 923 | 1997-06-25 | [DU/1997/738](analizy/DU_1997_738.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1997_738.json) | [1/4](analizy/kontrola/DU_1997_738.md) | 2026-12-20 15:57 |
| 922 | 1997-06-26 | [DU/1997/650](analizy/DU_1997_650.md) | 0 | – | – | 2026-12-20 15:51 |
| 921 | 1997-06-26 | [DU/1997/674](analizy/DU_1997_674.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_674.json) | [1/2](analizy/kontrola/DU_1997_674.md) | 2026-12-20 15:49 |
| 920 | 1997-06-27 | [DU/1997/539](analizy/DU_1997_539.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1997_539.json) | [1/3](analizy/kontrola/DU_1997_539.md) | 2026-12-20 15:45 |
| 919 | 1997-06-27 | [DU/1997/593](analizy/DU_1997_593.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1997_593.json) | [0/4](analizy/kontrola/DU_1997_593.md) | 2026-12-20 15:39 |
| 918 | 1997-06-27 | [DU/1997/604](analizy/DU_1997_604.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1997_604.json) | [3/4](analizy/kontrola/DU_1997_604.md) | 2026-12-20 15:34 |
| 917 | 1997-07-17 | [DU/1997/491](analizy/DU_1997_491.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1997_491.json) | [0/1](analizy/kontrola/DU_1997_491.md) | 2026-12-20 15:28 |
| 916 | 1997-07-17 | [DU/1997/494](analizy/DU_1997_494.md) | 0 | – | – | 2026-12-20 15:24 |
| 915 | 1997-07-31 | [DU/1997/687](analizy/DU_1997_687.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_687.json) | [1/2](analizy/kontrola/DU_1997_687.md) | 2026-12-20 15:24 |
| 914 | 1997-08-20 | [DU/1997/769](analizy/DU_1997_769.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_769.json) | [0/2](analizy/kontrola/DU_1997_769.md) | 2026-12-20 15:19 |
| 913 | 1997-08-20 | [DU/1997/770](analizy/DU_1997_770.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_770.json) | [1/2](analizy/kontrola/DU_1997_770.md) | 2026-12-20 15:14 |
| 912 | 1997-08-21 | [DU/1997/679](analizy/DU_1997_679.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1997_679.json) | [3/4](analizy/kontrola/DU_1997_679.md) | 2026-12-20 15:10 |
| 911 | 1997-08-21 | [DU/1997/724](analizy/DU_1997_724.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_1997_724.json) | [3/4](analizy/kontrola/DU_1997_724.md) | 2026-12-20 15:03 |
| 910 | 1997-08-21 | [DU/1997/741](analizy/DU_1997_741.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1997_741.json) | [1/3](analizy/kontrola/DU_1997_741.md) | 2026-12-20 14:56 |
| 909 | 1997-08-21 | [DU/1997/753](analizy/DU_1997_753.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_1997_753.json) | [2/6](analizy/kontrola/DU_1997_753.md) | 2026-12-20 14:50 |
| 908 | 1997-08-22 | [DU/1997/681](analizy/DU_1997_681.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1997_681.json) | [0/3](analizy/kontrola/DU_1997_681.md) | 2026-12-20 14:42 |
| 907 | 1997-08-22 | [DU/1997/740](analizy/DU_1997_740.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_740.json) | [2/2](analizy/kontrola/DU_1997_740.md) | 2026-12-20 14:38 |
| 906 | 1997-08-27 | [DU/1997/736](analizy/DU_1997_736.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1997_736.json) | [0/1](analizy/kontrola/DU_1997_736.md) | 2026-12-20 14:33 |
| 905 | 1997-08-27 | [DU/1997/776](analizy/DU_1997_776.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1997_776.json) | [1/5](analizy/kontrola/DU_1997_776.md) | 2026-12-20 14:29 |
| 904 | 1997-08-28 | [DU/1997/777](analizy/DU_1997_777.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1997_777.json) | [1/3](analizy/kontrola/DU_1997_777.md) | 2026-12-20 14:20 |
| 903 | 1997-08-28 | [DU/1997/934](analizy/DU_1997_934.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1997_934.json) | [1/3](analizy/kontrola/DU_1997_934.md) | 2026-12-20 14:15 |
| 902 | 1997-08-29 | [DU/1997/779](analizy/DU_1997_779.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1997_779.json) | [1/4](analizy/kontrola/DU_1997_779.md) | 2026-12-20 14:07 |
| 901 | 1997-08-29 | [DU/1997/884](analizy/DU_1997_884.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1997_884.json) | [3/3](analizy/kontrola/DU_1997_884.md) | 2026-12-20 14:00 |
| 900 | 1997-08-29 | [DU/1997/926](analizy/DU_1997_926.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1997_926.json) | [1/2](analizy/kontrola/DU_1997_926.md) | 2026-12-20 13:55 |
| 899 | 1997-08-29 | [DU/1997/938](analizy/DU_1997_938.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 4 | [4/4 (100%)](analizy/weryfikacja/DU_1997_938.json) | [2/4](analizy/kontrola/DU_1997_938.md) | 2026-12-20 13:49 |
| 898 | 1997-08-29 | [DU/1997/939](analizy/DU_1997_939.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1997_939.json) | [1/3](analizy/kontrola/DU_1997_939.md) | 2026-12-20 13:40 |
| 897 | 1997-08-29 | [DU/1997/940](analizy/DU_1997_940.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1997_940.json) | [2/4](analizy/kontrola/DU_1997_940.md) | 2026-12-20 13:32 |
| 896 | 1997-09-04 | [DU/1997/943](analizy/DU_1997_943.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1997_943.json) | [2/4](analizy/kontrola/DU_1997_943.md) | 2026-12-20 13:27 |
| 895 | 1997-12-12 | [DU/1997/1080](analizy/DU_1997_1080.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1997_1080.json) | [1/1](analizy/kontrola/DU_1997_1080.md) | 2026-12-20 13:22 |
| 894 | 1998-02-06 | [DU/1998/203](analizy/DU_1998_203.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1998_203.json) | [0/1](analizy/kontrola/DU_1998_203.md) | 2026-12-20 13:18 |
| 893 | 1998-06-05 | [DU/1998/576](analizy/DU_1998_576.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1998_576.json) | [3/3](analizy/kontrola/DU_1998_576.md) | 2026-12-20 13:16 |
| 892 | 1998-06-05 | [DU/1998/578](analizy/DU_1998_578.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 5 | [5/5 (100%)](analizy/weryfikacja/DU_1998_578.json) | [4/5](analizy/kontrola/DU_1998_578.md) | 2026-12-20 13:09 |
| 891 | 1998-07-24 | [DU/1998/603](analizy/DU_1998_603.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1998_603.json) | [0/3](analizy/kontrola/DU_1998_603.md) | 2026-12-20 13:00 |
| 890 | 1998-07-24 | [DU/1998/631](analizy/DU_1998_631.md) | 0 | – | – | 2026-12-20 12:55 |
| 889 | 1998-10-13 | [DU/1998/872](analizy/DU_1998_872.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1998_872.json) | [2/3](analizy/kontrola/DU_1998_872.md) | 2026-12-20 12:54 |
| 888 | 1998-10-13 | [DU/1998/887](analizy/DU_1998_887.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_1998_887.json) | [1/6](analizy/kontrola/DU_1998_887.md) | 2026-12-20 12:50 |
| 887 | 1998-11-20 | [DU/1998/930](analizy/DU_1998_930.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1998_930.json) | [0/2](analizy/kontrola/DU_1998_930.md) | 2026-12-20 12:39 |
| 886 | 1998-12-03 | [DU/1999/1](analizy/DU_1999_1.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1999_1.json) | [0/2](analizy/kontrola/DU_1999_1.md) | 2026-12-20 12:33 |
| 885 | 1998-12-17 | [DU/1998/1117](analizy/DU_1998_1117.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1998_1117.json) | [2/3](analizy/kontrola/DU_1998_1117.md) | 2026-12-20 12:30 |
| 884 | 1998-12-17 | [DU/1998/1118](analizy/DU_1998_1118.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1998_1118.json) | [2/4](analizy/kontrola/DU_1998_1118.md) | 2026-12-20 12:25 |
| 883 | 1998-12-18 | [DU/1998/1016](analizy/DU_1998_1016.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 4 | [4/4 (100%)](analizy/weryfikacja/DU_1998_1016.json) | [3/4](analizy/kontrola/DU_1998_1016.md) | 2026-12-20 12:18 |
| 882 | 1998-12-18 | [DU/1998/1125](analizy/DU_1998_1125.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1998_1125.json) | [1/3](analizy/kontrola/DU_1998_1125.md) | 2026-12-20 12:11 |
| 881 | 1999-01-08 | [DU/1999/96](analizy/DU_1999_96.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1999_96.json) | [0/1](analizy/kontrola/DU_1999_96.md) | 2026-12-20 12:07 |
| 880 | 1999-01-21 | [DU/1999/321](analizy/DU_1999_321.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1999_321.json) | [2/2](analizy/kontrola/DU_1999_321.md) | 2026-12-20 12:04 |
| 879 | 1999-04-10 | [DU/1999/438](analizy/DU_1999_438.md) | 0 | – | – | 2026-12-20 11:58 |
| 878 | 1999-05-07 | [DU/1999/412](analizy/DU_1999_412.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1999_412.json) | [1/2](analizy/kontrola/DU_1999_412.md) | 2026-12-20 11:56 |
| 877 | 1999-05-07 | [DU/1999/548](analizy/DU_1999_548.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1999_548.json) | [0/1](analizy/kontrola/DU_1999_548.md) | 2026-12-20 11:50 |
| 876 | 1999-05-21 | [DU/1999/549](analizy/DU_1999_549.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1999_549.json) | [2/5](analizy/kontrola/DU_1999_549.md) | 2026-12-20 11:47 |
| 875 | 1999-06-24 | [DU/1999/688](analizy/DU_1999_688.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1999_688.json) | [2/4](analizy/kontrola/DU_1999_688.md) | 2026-12-20 11:40 |
| 874 | 1999-06-25 | [DU/1999/636](analizy/DU_1999_636.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1999_636.json) | [1/2](analizy/kontrola/DU_1999_636.md) | 2026-12-20 11:34 |
| 873 | 1999-06-25 | [DU/1999/689](analizy/DU_1999_689.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1999_689.json) | [2/2](analizy/kontrola/DU_1999_689.md) | 2026-12-20 11:28 |
| 872 | 1999-07-08 | [DU/1999/690](analizy/DU_1999_690.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_1999_690.json) | [0/2](analizy/kontrola/DU_1999_690.md) | 2026-12-20 11:23 |
| 871 | 1999-07-08 | [DU/1999/728](analizy/DU_1999_728.md) | 0 | – | – | 2026-12-20 11:20 |
| 870 | 1999-07-09 | [DU/1999/762](analizy/DU_1999_762.md) | 0 | – | – | 2026-12-20 11:19 |
| 869 | 1999-07-24 | [DU/1999/804](analizy/DU_1999_804.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_1999_804.json) | [1/2](analizy/kontrola/DU_1999_804.md) | 2026-12-20 11:17 |
| 868 | 1999-09-03 | [DU/1999/884](analizy/DU_1999_884.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1999_884.json) | [0/1](analizy/kontrola/DU_1999_884.md) | 2026-12-20 11:13 |
| 867 | 1999-09-10 | [DU/1999/930](analizy/DU_1999_930.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_1999_930.json) | [2/3](analizy/kontrola/DU_1999_930.md) | 2026-12-20 11:11 |
| 866 | 1999-09-10 | [DU/1999/931](analizy/DU_1999_931.md) | 0 | – | – | 2026-12-20 11:05 |
| 865 | 1999-09-23 | [DU/1999/1063](analizy/DU_1999_1063.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1999_1063.json) | [1/1](analizy/kontrola/DU_1999_1063.md) | 2026-12-20 11:04 |
| 864 | 1999-10-07 | [DU/1999/932](analizy/DU_1999_932.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_1999_932.json) | [1/4](analizy/kontrola/DU_1999_932.md) | 2026-12-20 11:00 |
| 863 | 1999-10-07 | [DU/1999/999](analizy/DU_1999_999.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_1999_999.json) | [2/5](analizy/kontrola/DU_1999_999.md) | 2026-12-20 10:53 |
| 862 | 1999-11-18 | [DU/1999/1231](analizy/DU_1999_1231.md) | 0 | – | – | 2026-12-20 10:45 |
| 861 | 1999-12-02 | [DU/2000/1](analizy/DU_2000_1.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2000_1.json) | [0/1](analizy/kontrola/DU_2000_1.md) | 2026-12-20 10:43 |
| 860 | 1999-12-23 | [DU/1999/1255](analizy/DU_1999_1255.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_1999_1255.json) | [0/1](analizy/kontrola/DU_1999_1255.md) | 2026-12-20 10:41 |
| 859 | 2000-01-06 | [DU/2000/69](analizy/DU_2000_69.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2000_69.json) | [2/2](analizy/kontrola/DU_2000_69.md) | 2026-12-20 10:36 |
| 858 | 2000-03-03 | [DU/2000/306](analizy/DU_2000_306.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2000_306.json) | [3/4](analizy/kontrola/DU_2000_306.md) | 2026-12-20 10:31 |
| 857 | 2000-03-16 | [DU/2000/440](analizy/DU_2000_440.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2000_440.json) | [0/1](analizy/kontrola/DU_2000_440.md) | 2026-12-20 10:26 |
| 856 | 2000-04-14 | [DU/2000/443](analizy/DU_2000_443.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2000_443.json) | [2/2](analizy/kontrola/DU_2000_443.md) | 2026-12-20 10:22 |
| 855 | 2000-05-24 | [DU/2000/580](analizy/DU_2000_580.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2000_580.json) | [1/2](analizy/kontrola/DU_2000_580.md) | 2026-12-20 10:19 |
| 854 | 2000-06-07 | [DU/2000/694](analizy/DU_2000_694.md) | 0 | – | – | 2026-12-20 10:13 |
| 853 | 2000-06-07 | [DU/2000/695](analizy/DU_2000_695.md) | 0 | – | – | 2026-12-20 10:12 |
| 852 | 2000-06-07 | [DU/2000/696](analizy/DU_2000_696.md) | 0 | – | – | 2026-12-20 10:11 |
| 851 | 2000-06-07 | [DU/2000/697](analizy/DU_2000_697.md) | 0 | – | – | 2026-12-20 10:10 |
| 850 | 2000-06-30 | [DU/2001/508](analizy/DU_2001_508.md) | 4 | [2/4 (50%)](analizy/weryfikacja/DU_2001_508.json) | [1/4](analizy/kontrola/DU_2001_508.md) | 2026-12-20 10:09 |
| 849 | 2000-07-14 | [DU/2000/856](analizy/DU_2000_856.md) | 0 | – | – | 2026-12-20 10:00 |
| 848 | 2000-07-20 | [DU/2000/718](analizy/DU_2000_718.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2000_718.json) | [0/3](analizy/kontrola/DU_2000_718.md) | 2026-12-20 09:56 |
| 847 | 2000-09-08 | [DU/2000/948](analizy/DU_2000_948.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2000_948.json) | [1/4](analizy/kontrola/DU_2000_948.md) | 2026-12-20 09:53 |
| 846 | 2000-09-09 | [DU/2000/959](analizy/DU_2000_959.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2000_959.json) | [1/3](analizy/kontrola/DU_2000_959.md) | 2026-12-20 09:48 |
| 845 | 2000-09-15 | [DU/2000/983](analizy/DU_2000_983.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2000_983.json) | [1/2](analizy/kontrola/DU_2000_983.md) | 2026-12-20 09:42 |
| 844 | 2000-09-15 | [DU/2000/985](analizy/DU_2000_985.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2000_985.json) | [3/4](analizy/kontrola/DU_2000_985.md) | 2026-12-20 09:39 |
| 843 | 2000-09-15 | [DU/2000/1009](analizy/DU_2000_1009.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2000_1009.json) | [0/1](analizy/kontrola/DU_2000_1009.md) | 2026-12-20 09:34 |
| 842 | 2000-09-15 | [DU/2000/1037](analizy/DU_2000_1037.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2000_1037.json) | [1/3](analizy/kontrola/DU_2000_1037.md) | 2026-12-20 09:31 |
| 841 | 2000-09-21 | [DU/2000/1028](analizy/DU_2000_1028.md) | 0 | – | – | 2026-12-20 09:26 |
| 840 | 2000-10-26 | [DU/2000/1098](analizy/DU_2000_1098.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2000_1098.json) | [1/3](analizy/kontrola/DU_2000_1098.md) | 2026-12-20 09:23 |
| 839 | 2000-10-26 | [DU/2000/1099](analizy/DU_2000_1099.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2000_1099.json) | [2/5](analizy/kontrola/DU_2000_1099.md) | 2026-12-20 09:18 |
| 838 | 2000-10-26 | [DU/2000/1188](analizy/DU_2000_1188.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2000_1188.json) | [0/1](analizy/kontrola/DU_2000_1188.md) | 2026-12-20 09:11 |
| 837 | 2000-11-09 | [DU/2000/1118](analizy/DU_2000_1118.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2000_1118.json) | [2/4](analizy/kontrola/DU_2000_1118.md) | 2026-12-20 09:08 |
| 836 | 2000-11-09 | [DU/2000/1158](analizy/DU_2000_1158.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2000_1158.json) | [2/3](analizy/kontrola/DU_2000_1158.md) | 2026-12-20 09:02 |
| 835 | 2000-11-29 | [DU/2000/1250](analizy/DU_2000_1250.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2000_1250.json) | [1/4](analizy/kontrola/DU_2000_1250.md) | 2026-12-20 08:55 |
| 834 | 2000-11-29 | [DU/2000/1310](analizy/DU_2000_1310.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2000_1310.json) | [1/1](analizy/kontrola/DU_2000_1310.md) | 2026-12-20 08:48 |
| 833 | 2000-11-29 | [DU/2001/18](analizy/DU_2001_18.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2001_18.json) | [3/3](analizy/kontrola/DU_2001_18.md) | 2026-12-20 08:45 |
| 832 | 2000-12-07 | [DU/2000/1252](analizy/DU_2000_1252.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2000_1252.json) | [1/4](analizy/kontrola/DU_2000_1252.md) | 2026-12-20 08:39 |
| 831 | 2000-12-15 | [DU/2001/24](analizy/DU_2001_24.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2001_24.json) | [1/2](analizy/kontrola/DU_2001_24.md) | 2026-12-20 08:33 |
| 830 | 2000-12-15 | [DU/2001/25](analizy/DU_2001_25.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2001_25.json) | [1/4](analizy/kontrola/DU_2001_25.md) | 2026-12-20 08:29 |
| 829 | 2000-12-15 | [DU/2001/27](analizy/DU_2001_27.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2001_27.json) | [2/4](analizy/kontrola/DU_2001_27.md) | 2026-12-20 08:23 |
| 828 | 2000-12-15 | [DU/2001/42](analizy/DU_2001_42.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2001_42.json) | [3/4](analizy/kontrola/DU_2001_42.md) | 2026-12-20 08:17 |
| 827 | 2000-12-21 | [DU/2000/1321](analizy/DU_2000_1321.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2000_1321.json) | [2/2](analizy/kontrola/DU_2000_1321.md) | 2026-12-20 08:11 |
| 826 | 2000-12-21 | [DU/2001/43](analizy/DU_2001_43.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2001_43.json) | [4/6](analizy/kontrola/DU_2001_43.md) | 2026-12-20 08:07 |
| 825 | 2000-12-21 | [DU/2001/44](analizy/DU_2001_44.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2001_44.json) | [3/4](analizy/kontrola/DU_2001_44.md) | 2026-12-20 08:00 |
| 824 | 2001-01-18 | [DU/2001/86](analizy/DU_2001_86.md) | 7 | [7/7 (100%)](analizy/weryfikacja/DU_2001_86.json) | [4/7](analizy/kontrola/DU_2001_86.md) | 2026-12-20 07:55 |
| 823 | 2001-02-03 | [DU/2001/168](analizy/DU_2001_168.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2001_168.json) | [0/1](analizy/kontrola/DU_2001_168.md) | 2026-12-20 07:45 |
| 822 | 2001-02-15 | [DU/2001/423](analizy/DU_2001_423.md) | 0 | – | – | 2026-12-20 07:41 |
| 821 | 2001-03-02 | [DU/2001/353](analizy/DU_2001_353.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2001_353.json) | [2/3](analizy/kontrola/DU_2001_353.md) | 2026-12-20 07:39 |
| 820 | 2001-03-02 | [DU/2001/574](analizy/DU_2001_574.md) | 0 | – | – | 2026-12-20 07:33 |
| 819 | 2001-03-29 | [DU/2001/470](analizy/DU_2001_470.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2001_470.json) | [1/1](analizy/kontrola/DU_2001_470.md) | 2026-12-19 23:35 |
| 818 | 2001-03-30 | [DU/2001/471](analizy/DU_2001_471.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2001_471.json) | [1/1](analizy/kontrola/DU_2001_471.md) | 2026-12-19 23:06 |
| 817 | 2001-04-11 | [DU/2001/509](analizy/DU_2001_509.md) | 7 | [7/7 (100%)](analizy/weryfikacja/DU_2001_509.json) | [2/7](analizy/kontrola/DU_2001_509.md) | 2026-12-16 04:23 |
| 816 | 2001-04-26 | [DU/2001/539](analizy/DU_2001_539.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2001_539.json) | [0/1](analizy/kontrola/DU_2001_539.md) | 2026-12-16 04:16 |
| 815 | 2001-04-27 | [DU/2001/627](analizy/DU_2001_627.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2001_627.json) | [1/3](analizy/kontrola/DU_2001_627.md) | 2026-12-16 04:13 |
| 814 | 2001-05-11 | [DU/2001/636](analizy/DU_2001_636.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2001_636.json) | [1/3](analizy/kontrola/DU_2001_636.md) | 2026-12-16 04:07 |
| 813 | 2001-05-11 | [DU/2001/639](analizy/DU_2001_639.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2001_639.json) | [3/3](analizy/kontrola/DU_2001_639.md) | 2026-12-16 04:02 |
| 812 | 2001-05-23 | [DU/2001/677](analizy/DU_2001_677.md) | 0 | – | – | 2026-12-16 03:55 |
| 811 | 2001-05-25 | [DU/2001/640](analizy/DU_2001_640.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2001_640.json) | [0/2](analizy/kontrola/DU_2001_640.md) | 2026-12-16 03:54 |
| 810 | 2001-06-07 | [DU/2001/726](analizy/DU_2001_726.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2001_726.json) | [1/2](analizy/kontrola/DU_2001_726.md) | 2026-12-16 03:51 |
| 809 | 2001-06-07 | [DU/2001/747](analizy/DU_2001_747.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2001_747.json) | [3/4](analizy/kontrola/DU_2001_747.md) | 2026-12-16 03:47 |
| 808 | 2001-06-07 | [DU/2001/760](analizy/DU_2001_760.md) | 0 | – | – | 2026-12-16 03:39 |
| 807 | 2001-06-07 | [DU/2001/761](analizy/DU_2001_761.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2001_761.json) | [2/5](analizy/kontrola/DU_2001_761.md) | 2026-12-16 03:37 |
| 806 | 2001-06-07 | [DU/2001/785](analizy/DU_2001_785.md) | 0 | – | – | 2026-12-16 03:30 |
| 805 | 2001-06-08 | [DU/2001/763](analizy/DU_2001_763.md) | 0 | – | – | 2026-12-16 03:29 |
| 804 | 2001-06-21 | [DU/2001/733](analizy/DU_2001_733.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2001_733.json) | [0/4](analizy/kontrola/DU_2001_733.md) | 2026-12-16 03:27 |
| 803 | 2001-06-21 | [DU/2001/734](analizy/DU_2001_734.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2001_734.json) | [2/3](analizy/kontrola/DU_2001_734.md) | 2026-12-16 03:21 |
| 802 | 2001-06-22 | [DU/2001/811](analizy/DU_2001_811.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2001_811.json) | [3/6](analizy/kontrola/DU_2001_811.md) | 2026-12-16 03:16 |
| 801 | 2001-06-22 | [DU/2001/812](analizy/DU_2001_812.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2001_812.json) | [1/1](analizy/kontrola/DU_2001_812.md) | 2026-12-16 03:10 |
| 800 | 2001-06-22 | [DU/2001/972](analizy/DU_2001_972.md) | 0 | – | – | 2026-12-16 03:06 |
| 799 | 2001-07-06 | [DU/2001/1051](analizy/DU_2001_1051.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2001_1051.json) | [1/2](analizy/kontrola/DU_2001_1051.md) | 2026-12-16 03:04 |
| 798 | 2001-07-06 | [DU/2001/1189](analizy/DU_2001_1189.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2001_1189.json) | [2/4](analizy/kontrola/DU_2001_1189.md) | 2026-12-16 03:00 |
| 797 | 2001-07-06 | [DU/2002/110](analizy/DU_2002_110.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2002_110.json) | [3/3](analizy/kontrola/DU_2002_110.md) | 2026-12-16 02:54 |
| 796 | 2001-07-19 | [DU/2001/1088](analizy/DU_2001_1088.md) | 0 | – | – | 2026-12-16 02:48 |
| 795 | 2001-07-27 | [DU/2001/1070](analizy/DU_2001_1070.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2001_1070.json) | [4/6](analizy/kontrola/DU_2001_1070.md) | 2026-12-16 02:46 |
| 794 | 2001-07-27 | [DU/2001/1071](analizy/DU_2001_1071.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2001_1071.json) | [3/5](analizy/kontrola/DU_2001_1071.md) | 2026-12-16 02:38 |
| 793 | 2001-07-27 | [DU/2001/1085](analizy/DU_2001_1085.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2001_1085.json) | [0/1](analizy/kontrola/DU_2001_1085.md) | 2026-12-16 02:31 |
| 792 | 2001-07-27 | [DU/2001/1402](analizy/DU_2001_1402.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2001_1402.json) | [1/4](analizy/kontrola/DU_2001_1402.md) | 2026-12-16 02:27 |
| 791 | 2001-08-11 | [DU/2001/906](analizy/DU_2001_906.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2001_906.json) | [1/4](analizy/kontrola/DU_2001_906.md) | 2026-12-16 02:22 |
| 790 | 2001-08-11 | [DU/2001/907](analizy/DU_2001_907.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2001_907.json) | [0/2](analizy/kontrola/DU_2001_907.md) | 2026-12-16 02:14 |
| 789 | 2001-08-24 | [DU/2001/1148](analizy/DU_2001_1148.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2001_1148.json) | [3/4](analizy/kontrola/DU_2001_1148.md) | 2026-12-16 02:10 |
| 788 | 2001-08-24 | [DU/2001/1149](analizy/DU_2001_1149.md) | 0 | – | – | 2026-12-16 02:04 |
| 787 | 2001-08-24 | [DU/2001/1196](analizy/DU_2001_1196.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2001_1196.json) | [1/5](analizy/kontrola/DU_2001_1196.md) | 2026-12-16 02:02 |
| 786 | 2001-08-24 | [DU/2001/1351](analizy/DU_2001_1351.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2001_1351.json) | [0/4](analizy/kontrola/DU_2001_1351.md) | 2026-12-16 01:54 |
| 785 | 2001-08-24 | [DU/2001/1353](analizy/DU_2001_1353.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2001_1353.json) | [1/2](analizy/kontrola/DU_2001_1353.md) | 2026-12-16 01:48 |
| 784 | 2001-09-06 | [DU/2001/1198](analizy/DU_2001_1198.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2001_1198.json) | [1/3](analizy/kontrola/DU_2001_1198.md) | 2026-12-16 01:40 |
| 783 | 2001-09-06 | [DU/2001/1371](analizy/DU_2001_1371.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2001_1371.json) | [3/6](analizy/kontrola/DU_2001_1371.md) | 2026-12-16 01:36 |
| 782 | 2001-09-06 | [DU/2001/1381](analizy/DU_2001_1381.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2001_1381.json) | [0/2](analizy/kontrola/DU_2001_1381.md) | 2026-12-16 01:27 |
| 781 | 2001-09-06 | [DU/2001/1382](analizy/DU_2001_1382.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2001_1382.json) | [0/1](analizy/kontrola/DU_2001_1382.md) | 2026-12-16 01:23 |
| 780 | 2001-09-18 | [DU/2001/1451](analizy/DU_2001_1451.md) | 0 | – | – | 2026-12-16 01:19 |
| 779 | 2001-09-18 | [DU/2001/1545](analizy/DU_2001_1545.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2001_1545.json) | [1/2](analizy/kontrola/DU_2001_1545.md) | 2026-12-16 01:17 |
| 778 | 2001-09-18 | [DU/2001/1546](analizy/DU_2001_1546.md) | 0 | – | – | 2026-12-16 01:11 |
| 777 | 2001-12-05 | [DU/2001/1785](analizy/DU_2001_1785.md) | 0 | – | – | 2026-12-16 01:10 |
| 776 | 2002-03-14 | [DU/2002/553](analizy/DU_2002_553.md) | 0 | – | – | 2026-12-16 01:08 |
| 775 | 2002-03-15 | [DU/2002/361](analizy/DU_2002_361.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2002_361.json) | [1/1](analizy/kontrola/DU_2002_361.md) | 2026-12-16 01:07 |
| 774 | 2002-03-20 | [DU/2002/365](analizy/DU_2002_365.md) | 0 | – | – | 2026-12-16 01:02 |
| 773 | 2002-04-05 | [DU/2002/556](analizy/DU_2002_556.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2002_556.json) | [4/4](analizy/kontrola/DU_2002_556.md) | 2026-12-16 01:01 |
| 772 | 2002-04-18 | [DU/2002/558](analizy/DU_2002_558.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2002_558.json) | [1/3](analizy/kontrola/DU_2002_558.md) | 2026-12-16 00:54 |
| 771 | 2002-05-08 | [DU/2002/596](analizy/DU_2002_596.md) | 0 | – | – | 2026-12-16 00:49 |
| 770 | 2002-05-24 | [DU/2002/676](analizy/DU_2002_676.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2002_676.json) | [1/3](analizy/kontrola/DU_2002_676.md) | 2026-12-16 00:48 |
| 769 | 2002-06-07 | [DU/2002/804](analizy/DU_2002_804.md) | 0 | – | – | 2026-12-16 00:40 |
| 768 | 2002-06-21 | [DU/2002/985](analizy/DU_2002_985.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2002_985.json) | [1/5](analizy/kontrola/DU_2002_985.md) | 2026-12-16 00:38 |
| 767 | 2002-06-21 | [DU/2002/1007](analizy/DU_2002_1007.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2002_1007.json) | [2/5](analizy/kontrola/DU_2002_1007.md) | 2026-12-16 00:31 |
| 766 | 2002-07-03 | [DU/2002/1112](analizy/DU_2002_1112.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2002_1112.json) | [0/2](analizy/kontrola/DU_2002_1112.md) | 2026-12-16 00:25 |
| 765 | 2002-07-05 | [DU/2002/1068](analizy/DU_2002_1068.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2002_1068.json) | [0/1](analizy/kontrola/DU_2002_1068.md) | 2026-12-16 00:20 |
| 764 | 2002-07-05 | [DU/2002/1069](analizy/DU_2002_1069.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2002_1069.json) | [2/3](analizy/kontrola/DU_2002_1069.md) | 2026-12-16 00:18 |
| 763 | 2002-07-18 | [DU/2002/1204](analizy/DU_2002_1204.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2002_1204.json) | [2/3](analizy/kontrola/DU_2002_1204.md) | 2026-12-16 00:11 |
| 762 | 2002-07-25 | [DU/2002/1269](analizy/DU_2002_1269.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2002_1269.json) | [1/3](analizy/kontrola/DU_2002_1269.md) | 2026-12-16 00:04 |
| 761 | 2002-07-27 | [DU/2002/1178](analizy/DU_2002_1178.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2002_1178.json) | [1/3](analizy/kontrola/DU_2002_1178.md) | 2026-12-15 23:58 |
| 760 | 2002-07-27 | [DU/2002/1184](analizy/DU_2002_1184.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2002_1184.json) | [0/1](analizy/kontrola/DU_2002_1184.md) | 2026-12-15 23:52 |
| 759 | 2002-08-29 | [DU/2002/1301](analizy/DU_2002_1301.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2002_1301.json) | [3/4](analizy/kontrola/DU_2002_1301.md) | 2026-12-15 23:49 |
| 758 | 2002-08-30 | [DU/2002/1270](analizy/DU_2002_1270.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2002_1270.json) | [1/2](analizy/kontrola/DU_2002_1270.md) | 2026-12-15 23:43 |
| 757 | 2002-08-30 | [DU/2002/1271](analizy/DU_2002_1271.md) | 0 | – | – | 2026-12-15 23:38 |
| 756 | 2002-08-30 | [DU/2002/1287](analizy/DU_2002_1287.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2002_1287.json) | [0/1](analizy/kontrola/DU_2002_1287.md) | 2026-12-15 23:36 |
| 755 | 2002-08-30 | [DU/2002/1360](analizy/DU_2002_1360.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2002_1360.json) | [1/3](analizy/kontrola/DU_2002_1360.md) | 2026-12-15 23:33 |
| 754 | 2002-09-12 | [DU/2002/1386](analizy/DU_2002_1386.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2002_1386.json) | [0/2](analizy/kontrola/DU_2002_1386.md) | 2026-12-15 23:26 |
| 753 | 2002-10-10 | [DU/2002/1679](analizy/DU_2002_1679.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2002_1679.json) | [2/2](analizy/kontrola/DU_2002_1679.md) | 2026-12-15 23:21 |
| 752 | 2002-10-28 | [DU/2002/1661](analizy/DU_2002_1661.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2002_1661.json) | [1/3](analizy/kontrola/DU_2002_1661.md) | 2026-12-15 23:15 |
| 751 | 2002-10-30 | [DU/2002/1673](analizy/DU_2002_1673.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 3 | [3/3 (100%)](analizy/weryfikacja/DU_2002_1673.json) | [1/3](analizy/kontrola/DU_2002_1673.md) | 2026-12-15 23:11 |
| 750 | 2002-10-30 | [DU/2002/1674](analizy/DU_2002_1674.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2002_1674.json) | [2/3](analizy/kontrola/DU_2002_1674.md) | 2026-12-15 23:04 |
| 749 | 2002-10-30 | [DU/2002/1682](analizy/DU_2002_1682.md) | 0 | – | – | 2026-12-15 22:58 |
| 748 | 2002-10-30 | [DU/2002/1800](analizy/DU_2002_1800.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2002_1800.json) | [1/3](analizy/kontrola/DU_2002_1800.md) | 2026-12-15 22:54 |
| 747 | 2002-11-22 | [DU/2002/1955](analizy/DU_2002_1955.md) | 0 | – | – | 2026-12-15 22:49 |
| 746 | 2002-11-23 | [DU/2002/1956](analizy/DU_2002_1956.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2002_1956.json) | [0/3](analizy/kontrola/DU_2002_1956.md) | 2026-12-15 22:48 |
| 745 | 2002-12-04 | [DU/2003/151](analizy/DU_2003_151.md) | 0 | – | – | 2026-12-15 22:43 |
| 744 | 2002-12-05 | [DU/2002/1922](analizy/DU_2002_1922.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2002_1922.json) | [0/2](analizy/kontrola/DU_2002_1922.md) | 2026-12-15 22:42 |
| 743 | 2003-02-14 | [DU/2003/363](analizy/DU_2003_363.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_2003_363.json) | [0/1](analizy/kontrola/DU_2003_363.md) | 2026-12-15 22:38 |
| 742 | 2003-02-14 | [DU/2003/449](analizy/DU_2003_449.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2003_449.json) | [0/2](analizy/kontrola/DU_2003_449.md) | 2026-12-15 22:36 |
| 741 | 2003-02-27 | [DU/2003/533](analizy/DU_2003_533.md) | 0 | – | – | 2026-12-15 22:33 |
| 740 | 2003-02-27 | [DU/2003/534](analizy/DU_2003_534.md) | 0 | – | – | 2026-12-15 22:31 |
| 739 | 2003-02-28 | [DU/2003/535](analizy/DU_2003_535.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2003_535.json) | [2/3](analizy/kontrola/DU_2003_535.md) | 2026-12-15 22:29 |
| 738 | 2003-03-13 | [DU/2003/844](analizy/DU_2003_844.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2003_844.json) | [1/2](analizy/kontrola/DU_2003_844.md) | 2026-12-15 22:23 |
| 737 | 2003-03-14 | [DU/2003/507](analizy/DU_2003_507.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2003_507.json) | [2/2](analizy/kontrola/DU_2003_507.md) | 2026-12-15 22:18 |
| 736 | 2003-03-14 | [DU/2003/594](analizy/DU_2003_594.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2003_594.json) | [0/1](analizy/kontrola/DU_2003_594.md) | 2026-12-15 22:11 |
| 735 | 2003-03-14 | [DU/2003/598](analizy/DU_2003_598.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2003_598.json) | [0/1](analizy/kontrola/DU_2003_598.md) | 2026-12-15 22:05 |
| 734 | 2003-03-27 | [DU/2003/717](analizy/DU_2003_717.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 3 | [2/3 (67%)](analizy/weryfikacja/DU_2003_717.json) | [2/3](analizy/kontrola/DU_2003_717.md) | 2026-12-15 22:02 |
| 733 | 2003-03-28 | [DU/2003/621](analizy/DU_2003_621.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_2003_621.json) | [0/1](analizy/kontrola/DU_2003_621.md) | 2026-12-15 21:55 |
| 732 | 2003-03-28 | [DU/2003/789](analizy/DU_2003_789.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2003_789.json) | [3/6](analizy/kontrola/DU_2003_789.md) | 2026-12-15 21:52 |
| 731 | 2003-04-10 | [DU/2003/721](analizy/DU_2003_721.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 5 | [5/5 (100%)](analizy/weryfikacja/DU_2003_721.json) | [1/5](analizy/kontrola/DU_2003_721.md) | 2026-12-15 21:43 |
| 730 | 2003-04-11 | [DU/2003/592](analizy/DU_2003_592.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2003_592.json) | [3/3](analizy/kontrola/DU_2003_592.md) | 2026-12-15 21:35 |
| 729 | 2003-04-24 | [DU/2003/873](analizy/DU_2003_873.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2003_873.json) | [0/2](analizy/kontrola/DU_2003_873.md) | 2026-12-15 21:29 |
| 728 | 2003-04-24 | [DU/2003/874](analizy/DU_2003_874.md) | 0 | – | – | 2026-12-15 21:24 |
| 727 | 2003-05-22 | [DU/2003/1152](analizy/DU_2003_1152.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2003_1152.json) | [1/3](analizy/kontrola/DU_2003_1152.md) | 2026-12-15 21:22 |
| 726 | 2003-05-22 | [DU/2003/1153](analizy/DU_2003_1153.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2003_1153.json) | [0/2](analizy/kontrola/DU_2003_1153.md) | 2026-12-15 21:17 |
| 725 | 2003-06-13 | [DU/2003/1143](analizy/DU_2003_1143.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2003_1143.json) | [3/6](analizy/kontrola/DU_2003_1143.md) | 2026-12-15 21:14 |
| 724 | 2003-06-13 | [DU/2003/1176](analizy/DU_2003_1176.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2003_1176.json) | [2/3](analizy/kontrola/DU_2003_1176.md) | 2026-12-15 21:07 |
| 723 | 2003-06-26 | [DU/2003/1300](analizy/DU_2003_1300.md) | 5 | [4/5 (80%)](analizy/weryfikacja/DU_2003_1300.json) | [2/5](analizy/kontrola/DU_2003_1300.md) | 2026-12-15 21:01 |
| 722 | 2003-06-27 | [DU/2003/1268](analizy/DU_2003_1268.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2003_1268.json) | [0/1](analizy/kontrola/DU_2003_1268.md) | 2026-12-15 20:55 |
| 721 | 2003-07-09 | [DU/2003/1608](analizy/DU_2003_1608.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2003_1608.json) | [2/3](analizy/kontrola/DU_2003_1608.md) | 2026-12-15 20:49 |
| 720 | 2003-07-23 | [DU/2003/1568](analizy/DU_2003_1568.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 6 | [5/6 (83%)](analizy/weryfikacja/DU_2003_1568.json) | [4/6](analizy/kontrola/DU_2003_1568.md) | 2026-12-15 20:44 |
| 719 | 2003-07-24 | [DU/2003/1453](analizy/DU_2003_1453.md) | 0 | – | – | 2026-12-15 20:37 |
| 718 | 2003-07-30 | [DU/2003/1611](analizy/DU_2003_1611.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2003_1611.json) | [0/2](analizy/kontrola/DU_2003_1611.md) | 2026-12-15 20:35 |
| 717 | 2003-08-29 | [DU/2003/1612](analizy/DU_2003_1612.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2003_1612.json) | [2/5](analizy/kontrola/DU_2003_1612.md) | 2026-12-15 20:30 |
| 716 | 2003-10-17 | [DU/2003/1936](analizy/DU_2003_1936.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2003_1936.json) | [2/4](analizy/kontrola/DU_2003_1936.md) | 2026-12-15 20:25 |
| 715 | 2003-10-17 | [DU/2003/2230](analizy/DU_2003_2230.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2003_2230.json) | [2/2](analizy/kontrola/DU_2003_2230.md) | 2026-12-15 20:20 |
| 714 | 2003-11-28 | [DU/2003/2255](analizy/DU_2003_2255.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2003_2255.json) | [1/3](analizy/kontrola/DU_2003_2255.md) | 2026-12-15 20:16 |
| 713 | 2003-11-28 | [DU/2003/2273](analizy/DU_2003_2273.md) | 0 | – | – | 2026-12-15 20:11 |
| 712 | 2003-12-10 | [DU/2004/144](analizy/DU_2004_144.md) | 0 | – | – | 2026-12-15 20:08 |
| 711 | 2003-12-18 | [DU/2004/76](analizy/DU_2004_76.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2004_76.json) | [2/4](analizy/kontrola/DU_2004_76.md) | 2026-12-15 20:06 |
| 710 | 2003-12-18 | [DU/2004/95](analizy/DU_2004_95.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2004_95.json) | [3/5](analizy/kontrola/DU_2004_95.md) | 2026-12-15 20:00 |
| 709 | 2003-12-19 | [DU/2003/2221](analizy/DU_2003_2221.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2003_2221.json) | [1/1](analizy/kontrola/DU_2003_2221.md) | 2026-12-15 19:53 |
| 708 | 2004-01-08 | [DU/2004/254](analizy/DU_2004_254.md) | 0 | – | – | 2026-12-15 19:50 |
| 707 | 2004-01-09 | [DU/2004/256](analizy/DU_2004_256.md) | 0 | – | – | 2026-12-15 19:49 |
| 706 | 2004-01-29 | [DU/2004/287](analizy/DU_2004_287.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2004_287.json) | [3/5](analizy/kontrola/DU_2004_287.md) | 2026-12-15 19:48 |
| 705 | 2004-03-11 | [DU/2004/386](analizy/DU_2004_386.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2004_386.json) | [1/3](analizy/kontrola/DU_2004_386.md) | 2026-12-15 19:41 |
| 704 | 2004-03-11 | [DU/2004/535](analizy/DU_2004_535.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2004_535.json) | [0/1](analizy/kontrola/DU_2004_535.md) | 2026-12-15 19:35 |
| 703 | 2004-03-11 | [DU/2004/625](analizy/DU_2004_625.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2004_625.json) | [3/5](analizy/kontrola/DU_2004_625.md) | 2026-12-15 19:30 |
| 702 | 2004-03-12 | [DU/2004/593](analizy/DU_2004_593.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2004_593.json) | [2/3](analizy/kontrola/DU_2004_593.md) | 2026-12-15 19:24 |
| 701 | 2004-03-19 | [DU/2004/622](analizy/DU_2004_622.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2004_622.json) | [2/4](analizy/kontrola/DU_2004_622.md) | 2026-12-15 19:18 |
| 700 | 2004-03-19 | [DU/2004/623](analizy/DU_2004_623.md) | 0 | – | – | 2026-12-15 19:11 |
| 699 | 2004-04-02 | [DU/2004/871](analizy/DU_2004_871.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2004_871.json) | [0/1](analizy/kontrola/DU_2004_871.md) | 2026-12-15 19:09 |
| 698 | 2004-04-16 | [DU/2004/879](analizy/DU_2004_879.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2004_879.json) | [1/3](analizy/kontrola/DU_2004_879.md) | 2026-12-15 19:05 |
| 697 | 2004-04-16 | [DU/2004/880](analizy/DU_2004_880.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 5 | [5/5 (100%)](analizy/weryfikacja/DU_2004_880.json) | [3/5](analizy/kontrola/DU_2004_880.md) | 2026-12-15 19:00 |
| 696 | 2004-04-16 | [DU/2004/881](analizy/DU_2004_881.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2004_881.json) | [3/3](analizy/kontrola/DU_2004_881.md) | 2026-12-15 18:52 |
| 695 | 2004-04-16 | [DU/2004/963](analizy/DU_2004_963.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2004_963.json) | [1/4](analizy/kontrola/DU_2004_963.md) | 2026-12-15 18:46 |
| 694 | 2004-04-16 | [DU/2004/964](analizy/DU_2004_964.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2004_964.json) | [0/1](analizy/kontrola/DU_2004_964.md) | 2026-12-15 18:40 |
| 693 | 2004-04-20 | [DU/2004/897](analizy/DU_2004_897.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2004_897.json) | [2/3](analizy/kontrola/DU_2004_897.md) | 2026-12-15 18:36 |
| 692 | 2004-04-20 | [DU/2004/1205](analizy/DU_2004_1205.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2004_1205.json) | [1/4](analizy/kontrola/DU_2004_1205.md) | 2026-12-15 18:31 |
| 691 | 2004-04-20 | [DU/2004/1206](analizy/DU_2004_1206.md) | 0 | – | – | 2026-12-15 18:26 |
| 690 | 2004-04-20 | [DU/2004/1207](analizy/DU_2004_1207.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2004_1207.json) | [1/3](analizy/kontrola/DU_2004_1207.md) | 2026-12-15 18:23 |
| 689 | 2004-04-30 | [DU/2004/1252](analizy/DU_2004_1252.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2004_1252.json) | [2/2](analizy/kontrola/DU_2004_1252.md) | 2026-12-15 18:17 |
| 688 | 2004-04-30 | [DU/2004/1291](analizy/DU_2004_1291.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2004_1291.json) | [2/2](analizy/kontrola/DU_2004_1291.md) | 2026-12-15 18:11 |
| 687 | 2004-05-27 | [DU/2004/1546](analizy/DU_2004_1546.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2004_1546.json) | [1/1](analizy/kontrola/DU_2004_1546.md) | 2026-12-15 18:06 |
| 686 | 2004-06-17 | [DU/2004/1843](analizy/DU_2004_1843.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2004_1843.json) | [1/2](analizy/kontrola/DU_2004_1843.md) | 2026-12-15 18:02 |
| 685 | 2004-07-01 | [DU/2004/1844](analizy/DU_2004_1844.md) | 0 | – | – | 2026-12-15 17:58 |
| 684 | 2004-07-22 | [DU/2004/1962](analizy/DU_2004_1962.md) | 0 | – | – | 2026-12-15 17:57 |
| 683 | 2004-07-30 | [DU/2004/1925](analizy/DU_2004_1925.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2004_1925.json) | [1/1](analizy/kontrola/DU_2004_1925.md) | 2026-12-15 17:55 |
| 682 | 2004-08-27 | [DU/2004/2135](analizy/DU_2004_2135.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2004_2135.json) | [0/3](analizy/kontrola/DU_2004_2135.md) | 2026-12-15 17:52 |
| 681 | 2004-10-08 | [DU/2004/2414](analizy/DU_2004_2414.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2004_2414.json) | [0/1](analizy/kontrola/DU_2004_2414.md) | 2026-12-15 17:46 |
| 680 | 2004-10-08 | [DU/2004/2662](analizy/DU_2004_2662.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2004_2662.json) | [0/1](analizy/kontrola/DU_2004_2662.md) | 2026-12-15 17:44 |
| 679 | 2004-10-22 | [DU/2004/2507](analizy/DU_2004_2507.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2004_2507.json) | [1/3](analizy/kontrola/DU_2004_2507.md) | 2026-12-15 17:41 |
| 678 | 2004-11-25 | [DU/2004/2702](analizy/DU_2004_2702.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2004_2702.json) | [3/3](analizy/kontrola/DU_2004_2702.md) | 2026-12-15 17:35 |
| 677 | 2004-12-17 | [DU/2005/67](analizy/DU_2005_67.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2005_67.json) | [1/2](analizy/kontrola/DU_2005_67.md) | 2026-12-15 17:31 |
| 676 | 2004-12-17 | [DU/2005/114](analizy/DU_2005_114.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2005_114.json) | [2/3](analizy/kontrola/DU_2005_114.md) | 2026-12-15 17:27 |
| 675 | 2005-01-06 | [DU/2005/141](analizy/DU_2005_141.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2005_141.json) | [1/3](analizy/kontrola/DU_2005_141.md) | 2026-12-15 17:20 |
| 674 | 2005-01-20 | [DU/2005/202](analizy/DU_2005_202.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2005_202.json) | [2/3](analizy/kontrola/DU_2005_202.md) | 2026-12-15 17:15 |
| 673 | 2005-02-17 | [DU/2005/565](analizy/DU_2005_565.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2005_565.json) | [1/4](analizy/kontrola/DU_2005_565.md) | 2026-12-15 17:08 |
| 672 | 2005-03-03 | [DU/2005/448](analizy/DU_2005_448.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2005_448.json) | [0/1](analizy/kontrola/DU_2005_448.md) | 2026-12-15 17:02 |
| 671 | 2005-03-04 | [DU/2005/551](analizy/DU_2005_551.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2005_551.json) | [1/3](analizy/kontrola/DU_2005_551.md) | 2026-12-15 16:59 |
| 670 | 2005-03-04 | [DU/2005/784](analizy/DU_2005_784.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2005_784.json) | [0/1](analizy/kontrola/DU_2005_784.md) | 2026-12-15 16:52 |
| 669 | 2005-04-15 | [DU/2005/684](analizy/DU_2005_684.md) | 0 | – | – | 2026-12-15 16:49 |
| 668 | 2005-04-15 | [DU/2005/719](analizy/DU_2005_719.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2005_719.json) | [1/4](analizy/kontrola/DU_2005_719.md) | 2026-12-15 00:34 |
| 667 | 2005-04-21 | [DU/2005/728](analizy/DU_2005_728.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2005_728.json) | [0/4](analizy/kontrola/DU_2005_728.md) | 2026-12-15 00:29 |
| 666 | 2005-04-21 | [DU/2005/755](analizy/DU_2005_755.md) | 0 | – | – | 2026-12-15 00:24 |
| 665 | 2005-05-06 | [DU/2005/759](analizy/DU_2005_759.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2005_759.json) | [3/3](analizy/kontrola/DU_2005_759.md) | 2026-12-15 00:22 |
| 664 | 2005-05-20 | [DU/2005/852](analizy/DU_2005_852.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2005_852.json) | [0/1](analizy/kontrola/DU_2005_852.md) | 2026-12-15 00:18 |
| 663 | 2005-06-03 | [DU/2005/1022](analizy/DU_2005_1022.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2005_1022.json) | [0/1](analizy/kontrola/DU_2005_1022.md) | 2026-12-15 00:15 |
| 662 | 2005-06-03 | [DU/2005/1198](analizy/DU_2005_1198.md) | 0 | – | – | 2026-12-15 00:13 |
| 661 | 2005-06-30 | [DU/2005/1111](analizy/DU_2005_1111.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2005_1111.json) | [2/4](analizy/kontrola/DU_2005_1111.md) | 2026-12-15 00:11 |
| 660 | 2005-07-01 | [DU/2005/1200](analizy/DU_2005_1200.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2005_1200.json) | [0/1](analizy/kontrola/DU_2005_1200.md) | 2026-12-15 00:05 |
| 659 | 2005-07-01 | [DU/2005/1411](analizy/DU_2005_1411.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2005_1411.json) | [2/4](analizy/kontrola/DU_2005_1411.md) | 2026-12-15 00:02 |
| 658 | 2005-07-07 | [DU/2005/1249](analizy/DU_2005_1249.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2005_1249.json) | [2/3](analizy/kontrola/DU_2005_1249.md) | 2026-12-14 23:56 |
| 657 | 2005-07-07 | [DU/2005/1414](analizy/DU_2005_1414.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2005_1414.json) | [0/2](analizy/kontrola/DU_2005_1414.md) | 2026-12-14 23:49 |
| 656 | 2005-07-07 | [DU/2005/1415](analizy/DU_2005_1415.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2005_1415.json) | [1/3](analizy/kontrola/DU_2005_1415.md) | 2026-12-14 23:44 |
| 655 | 2005-07-08 | [DU/2005/1418](analizy/DU_2005_1418.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2005_1418.json) | [2/3](analizy/kontrola/DU_2005_1418.md) | 2026-12-14 23:39 |
| 654 | 2005-07-28 | [DU/2005/1398](analizy/DU_2005_1398.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2005_1398.json) | [2/2](analizy/kontrola/DU_2005_1398.md) | 2026-12-14 23:33 |
| 653 | 2005-07-28 | [DU/2005/1399](analizy/DU_2005_1399.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2005_1399.json) | [2/6](analizy/kontrola/DU_2005_1399.md) | 2026-12-14 23:27 |
| 652 | 2005-07-29 | [DU/2005/1459](analizy/DU_2005_1459.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2005_1459.json) | [0/1](analizy/kontrola/DU_2005_1459.md) | 2026-12-14 23:22 |
| 651 | 2005-07-29 | [DU/2005/1485](analizy/DU_2005_1485.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2005_1485.json) | [3/5](analizy/kontrola/DU_2005_1485.md) | 2026-12-14 23:17 |
| 650 | 2005-07-29 | [DU/2005/1493](analizy/DU_2005_1493.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2005_1493.json) | [2/4](analizy/kontrola/DU_2005_1493.md) | 2026-12-14 23:08 |
| 649 | 2005-07-29 | [DU/2005/1537](analizy/DU_2005_1537.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_2005_1537.json) | [1/1](analizy/kontrola/DU_2005_1537.md) | 2026-12-14 23:03 |
| 648 | 2005-07-29 | [DU/2005/1538](analizy/DU_2005_1538.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2005_1538.json) | [2/2](analizy/kontrola/DU_2005_1538.md) | 2026-12-14 22:58 |
| 647 | 2005-07-29 | [DU/2005/1539](analizy/DU_2005_1539.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2005_1539.json) | [2/3](analizy/kontrola/DU_2005_1539.md) | 2026-12-14 22:52 |
| 646 | 2005-12-16 | [DU/2005/2251](analizy/DU_2005_2251.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2005_2251.json) | [1/2](analizy/kontrola/DU_2005_2251.md) | 2026-12-14 22:46 |
| 645 | 2005-12-16 | [DU/2006/61](analizy/DU_2006_61.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2006_61.json) | [2/3](analizy/kontrola/DU_2006_61.md) | 2026-12-14 22:43 |
| 644 | 2005-12-16 | [DU/2006/127](analizy/DU_2006_127.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2006_127.json) | [2/3](analizy/kontrola/DU_2006_127.md) | 2026-12-14 22:38 |
| 643 | 2005-12-29 | [DU/2005/2258](analizy/DU_2005_2258.md) | 0 | – | – | 2026-12-14 22:32 |
| 642 | 2005-12-29 | [DU/2005/2259](analizy/DU_2005_2259.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_2005_2259.json) | [0/1](analizy/kontrola/DU_2005_2259.md) | 2026-12-14 22:30 |
| 641 | 2006-02-17 | [DU/2006/319](analizy/DU_2006_319.md) | 0 | – | – | 2026-12-14 22:27 |
| 640 | 2006-03-10 | [DU/2006/379](analizy/DU_2006_379.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2006_379.json) | [1/4](analizy/kontrola/DU_2006_379.md) | 2026-12-14 22:26 |
| 639 | 2006-03-10 | [DU/2006/546](analizy/DU_2006_546.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2006_546.json) | [1/3](analizy/kontrola/DU_2006_546.md) | 2026-12-14 22:22 |
| 638 | 2006-04-05 | [DU/2006/648](analizy/DU_2006_648.md) | 0 | – | – | 2026-12-14 22:16 |
| 637 | 2006-04-05 | [DU/2006/649](analizy/DU_2006_649.md) | 0 | – | – | 2026-12-14 22:14 |
| 636 | 2006-04-05 | [DU/2006/650](analizy/DU_2006_650.md) | 0 | – | – | 2026-12-14 22:12 |
| 635 | 2006-04-07 | [DU/2006/550](analizy/DU_2006_550.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2006_550.json) | [4/5](analizy/kontrola/DU_2006_550.md) | 2026-12-14 22:09 |
| 634 | 2006-04-27 | [DU/2006/651](analizy/DU_2006_651.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2006_651.json) | [3/3](analizy/kontrola/DU_2006_651.md) | 2026-12-14 22:04 |
| 633 | 2006-06-09 | [DU/2006/708](analizy/DU_2006_708.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2006_708.json) | [1/3](analizy/kontrola/DU_2006_708.md) | 2026-12-14 21:58 |
| 632 | 2006-06-09 | [DU/2006/709](analizy/DU_2006_709.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2006_709.json) | [2/5](analizy/kontrola/DU_2006_709.md) | 2026-12-14 21:51 |
| 631 | 2006-06-09 | [DU/2006/710](analizy/DU_2006_710.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2006_710.json) | [1/2](analizy/kontrola/DU_2006_710.md) | 2026-12-14 21:42 |
| 630 | 2006-06-09 | [DU/2006/711](analizy/DU_2006_711.md) | 2 | [0/2 (0%)](analizy/weryfikacja/DU_2006_711.json) | [1/2](analizy/kontrola/DU_2006_711.md) | 2026-12-14 21:36 |
| 629 | 2006-07-13 | [DU/2006/1121](analizy/DU_2006_1121.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2006_1121.json) | [3/3](analizy/kontrola/DU_2006_1121.md) | 2026-12-14 21:32 |
| 628 | 2006-07-14 | [DU/2006/1043](analizy/DU_2006_1043.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2006_1043.json) | [2/3](analizy/kontrola/DU_2006_1043.md) | 2026-12-14 21:26 |
| 627 | 2006-07-21 | [DU/2006/1119](analizy/DU_2006_1119.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2006_1119.json) | [3/5](analizy/kontrola/DU_2006_1119.md) | 2026-12-14 21:21 |
| 626 | 2006-07-22 | [DU/2006/1045](analizy/DU_2006_1045.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2006_1045.json) | [0/4](analizy/kontrola/DU_2006_1045.md) | 2026-12-14 21:14 |
| 625 | 2006-07-22 | [DU/2006/1076](analizy/DU_2006_1076.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2006_1076.json) | [0/2](analizy/kontrola/DU_2006_1076.md) | 2026-12-14 21:10 |
| 624 | 2006-07-22 | [DU/2006/1077](analizy/DU_2006_1077.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2006_1077.json) | [3/4](analizy/kontrola/DU_2006_1077.md) | 2026-12-14 21:06 |
| 623 | 2006-08-24 | [DU/2006/1353](analizy/DU_2006_1353.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2006_1353.json) | [2/3](analizy/kontrola/DU_2006_1353.md) | 2026-12-14 20:59 |
| 622 | 2006-08-25 | [DU/2006/1199](analizy/DU_2006_1199.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2006_1199.json) | [3/3](analizy/kontrola/DU_2006_1199.md) | 2026-12-14 20:54 |
| 621 | 2006-08-25 | [DU/2006/1200](analizy/DU_2006_1200.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2006_1200.json) | [2/4](analizy/kontrola/DU_2006_1200.md) | 2026-12-14 20:48 |
| 620 | 2006-08-25 | [DU/2006/1225](analizy/DU_2006_1225.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2006_1225.json) | [2/4](analizy/kontrola/DU_2006_1225.md) | 2026-12-14 20:41 |
| 619 | 2006-09-08 | [DU/2006/1354](analizy/DU_2006_1354.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2006_1354.json) | [2/2](analizy/kontrola/DU_2006_1354.md) | 2026-12-14 20:36 |
| 618 | 2006-09-08 | [DU/2006/1410](analizy/DU_2006_1410.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2006_1410.json) | [2/2](analizy/kontrola/DU_2006_1410.md) | 2026-12-14 20:32 |
| 617 | 2006-09-22 | [DU/2006/1381](analizy/DU_2006_1381.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2006_1381.json) | [1/1](analizy/kontrola/DU_2006_1381.md) | 2026-12-14 20:26 |
| 616 | 2006-09-22 | [DU/2006/1411](analizy/DU_2006_1411.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2006_1411.json) | [0/4](analizy/kontrola/DU_2006_1411.md) | 2026-12-14 20:22 |
| 615 | 2006-09-22 | [DU/2006/1532](analizy/DU_2006_1532.md) | 0 | – | – | 2026-12-14 20:17 |
| 614 | 2006-10-18 | [DU/2006/1482](analizy/DU_2006_1482.md) | 0 | – | – | 2026-12-14 20:16 |
| 613 | 2006-10-18 | [DU/2006/1483](analizy/DU_2006_1483.md) | 0 | – | – | 2026-12-14 20:15 |
| 612 | 2006-10-18 | [DU/2006/1537](analizy/DU_2006_1537.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2006_1537.json) | [1/2](analizy/kontrola/DU_2006_1537.md) | 2026-12-14 20:13 |
| 611 | 2006-10-18 | [DU/2006/1538](analizy/DU_2006_1538.md) | 0 | – | – | 2026-12-14 20:09 |
| 610 | 2006-10-18 | [DU/2006/1539](analizy/DU_2006_1539.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2006_1539.json) | [0/2](analizy/kontrola/DU_2006_1539.md) | 2026-12-14 20:08 |
| 609 | 2006-10-18 | [DU/2006/1592](analizy/DU_2006_1592.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2006_1592.json) | [4/4](analizy/kontrola/DU_2006_1592.md) | 2026-12-14 20:02 |
| 608 | 2006-11-16 | [DU/2006/1635](analizy/DU_2006_1635.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2006_1635.json) | [0/2](analizy/kontrola/DU_2006_1635.md) | 2026-12-14 19:55 |
| 607 | 2006-11-16 | [DU/2006/1824](analizy/DU_2006_1824.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2006_1824.json) | [0/2](analizy/kontrola/DU_2006_1824.md) | 2026-12-14 19:49 |
| 606 | 2006-11-17 | [DU/2006/1700](analizy/DU_2006_1700.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2006_1700.json) | [1/4](analizy/kontrola/DU_2006_1700.md) | 2026-12-14 19:45 |
| 605 | 2006-12-06 | [DU/2006/1658](analizy/DU_2006_1658.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2006_1658.json) | [1/3](analizy/kontrola/DU_2006_1658.md) | 2026-12-14 19:39 |
| 604 | 2006-12-08 | [DU/2006/1829](analizy/DU_2006_1829.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2006_1829.json) | [0/2](analizy/kontrola/DU_2006_1829.md) | 2026-12-14 19:33 |
| 603 | 2006-12-08 | [DU/2006/1844](analizy/DU_2006_1844.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2006_1844.json) | [1/4](analizy/kontrola/DU_2006_1844.md) | 2026-12-14 19:27 |
| 602 | 2006-12-14 | [DU/2007/135](analizy/DU_2007_135.md) | 0 | – | – | 2026-12-14 19:20 |
| 601 | 2007-01-12 | [DU/2007/136](analizy/DU_2007_136.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2007_136.json) | [0/2](analizy/kontrola/DU_2007_136.md) | 2026-12-14 19:19 |
| 600 | 2007-01-12 | [DU/2007/213](analizy/DU_2007_213.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_2007_213.json) | [0/1](analizy/kontrola/DU_2007_213.md) | 2026-12-14 19:16 |
| 599 | 2007-02-16 | [DU/2007/331](analizy/DU_2007_331.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2007_331.json) | [1/2](analizy/kontrola/DU_2007_331.md) | 2026-12-14 19:14 |
| 598 | 2007-02-16 | [DU/2007/343](analizy/DU_2007_343.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2007_343.json) | [1/3](analizy/kontrola/DU_2007_343.md) | 2026-12-14 19:09 |
| 597 | 2007-03-07 | [DU/2007/427](analizy/DU_2007_427.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2007_427.json) | [1/1](analizy/kontrola/DU_2007_427.md) | 2026-12-14 19:02 |
| 596 | 2007-03-30 | [DU/2007/659](analizy/DU_2007_659.md) | 0 | – | – | 2026-12-14 18:58 |
| 595 | 2007-04-13 | [DU/2007/493](analizy/DU_2007_493.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2007_493.json) | [3/4](analizy/kontrola/DU_2007_493.md) | 2026-12-14 18:57 |
| 594 | 2007-04-13 | [DU/2007/556](analizy/DU_2007_556.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2007_556.json) | [0/1](analizy/kontrola/DU_2007_556.md) | 2026-12-14 18:51 |
| 593 | 2007-04-13 | [DU/2007/589](analizy/DU_2007_589.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2007_589.json) | [2/3](analizy/kontrola/DU_2007_589.md) | 2026-12-14 18:48 |
| 592 | 2007-04-26 | [DU/2007/590](analizy/DU_2007_590.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2007_590.json) | [2/4](analizy/kontrola/DU_2007_590.md) | 2026-12-14 18:42 |
| 591 | 2007-06-15 | [DU/2007/849](analizy/DU_2007_849.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2007_849.json) | [2/3](analizy/kontrola/DU_2007_849.md) | 2026-12-14 18:35 |
| 590 | 2007-06-15 | [DU/2007/850](analizy/DU_2007_850.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2007_850.json) | [1/2](analizy/kontrola/DU_2007_850.md) | 2026-12-14 18:29 |
| 589 | 2007-06-29 | [DU/2007/859](analizy/DU_2007_859.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2007_859.json) | [3/4](analizy/kontrola/DU_2007_859.md) | 2026-12-14 18:23 |
| 588 | 2007-06-29 | [DU/2007/905](analizy/DU_2007_905.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2007_905.json) | [1/2](analizy/kontrola/DU_2007_905.md) | 2026-12-14 18:18 |
| 587 | 2007-07-06 | [DU/2007/1019](analizy/DU_2007_1019.md) | 0 | – | – | 2026-12-14 18:12 |
| 586 | 2007-07-06 | [DU/2007/1031](analizy/DU_2007_1031.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2007_1031.json) | [2/3](analizy/kontrola/DU_2007_1031.md) | 2026-12-14 18:11 |
| 585 | 2007-07-06 | [DU/2007/1237](analizy/DU_2007_1237.md) | 0 | – | – | 2026-12-14 18:06 |
| 584 | 2007-07-10 | [DU/2007/1032](analizy/DU_2007_1032.md) | 0 | – | – | 2026-12-14 18:04 |
| 583 | 2007-07-10 | [DU/2007/1033](analizy/DU_2007_1033.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2007_1033.json) | [1/3](analizy/kontrola/DU_2007_1033.md) | 2026-12-14 18:02 |
| 582 | 2007-08-23 | [DU/2007/1206](analizy/DU_2007_1206.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2007_1206.json) | [0/1](analizy/kontrola/DU_2007_1206.md) | 2026-12-14 17:56 |
| 581 | 2007-08-23 | [DU/2007/1207](analizy/DU_2007_1207.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2007_1207.json) | [0/1](analizy/kontrola/DU_2007_1207.md) | 2026-12-14 17:53 |
| 580 | 2007-08-24 | [DU/2007/1170](analizy/DU_2007_1170.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2007_1170.json) | [0/3](analizy/kontrola/DU_2007_1170.md) | 2026-12-14 17:50 |
| 579 | 2007-09-07 | [DU/2007/1219](analizy/DU_2007_1219.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2007_1219.json) | [0/3](analizy/kontrola/DU_2007_1219.md) | 2026-12-14 17:46 |
| 578 | 2007-09-07 | [DU/2007/1280](analizy/DU_2007_1280.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2007_1280.json) | [2/4](analizy/kontrola/DU_2007_1280.md) | 2026-12-14 17:41 |
| 577 | 2007-09-07 | [DU/2007/1363](analizy/DU_2007_1363.md) | 0 | – | – | 2026-12-14 17:35 |
| 576 | 2007-09-07 | [DU/2007/1365](analizy/DU_2007_1365.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2007_1365.json) | [0/1](analizy/kontrola/DU_2007_1365.md) | 2026-12-14 17:33 |
| 575 | 2007-09-07 | [DU/2007/1367](analizy/DU_2007_1367.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2007_1367.json) | [1/2](analizy/kontrola/DU_2007_1367.md) | 2026-12-14 17:31 |
| 574 | 2007-09-07 | [DU/2007/1378](analizy/DU_2007_1378.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2007_1378.json) | [1/2](analizy/kontrola/DU_2007_1378.md) | 2026-12-14 17:27 |
| 573 | 2007-09-07 | [DU/2007/1379](analizy/DU_2007_1379.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2007_1379.json) | [0/1](analizy/kontrola/DU_2007_1379.md) | 2026-12-14 17:21 |
| 572 | 2008-01-10 | [DU/2008/258](analizy/DU_2008_258.md) | 0 | – | – | 2026-12-14 17:17 |
| 571 | 2008-01-23 | [DU/2008/224](analizy/DU_2008_224.md) | 0 | – | – | 2026-12-14 17:15 |
| 570 | 2008-01-23 | [DU/2008/225](analizy/DU_2008_225.md) | 0 | – | – | 2026-12-14 17:14 |
| 569 | 2008-01-23 | [DU/2008/226](analizy/DU_2008_226.md) | 0 | – | – | 2026-12-14 17:13 |
| 568 | 2008-01-23 | [DU/2008/227](analizy/DU_2008_227.md) | 0 | – | – | 2026-12-14 17:12 |
| 567 | 2008-01-23 | [DU/2008/228](analizy/DU_2008_228.md) | 0 | – | – | 2026-12-14 17:11 |
| 566 | 2008-01-23 | [DU/2008/274](analizy/DU_2008_274.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2008_274.json) | [1/2](analizy/kontrola/DU_2008_274.md) | 2026-12-14 17:10 |
| 565 | 2008-02-07 | [DU/2008/300](analizy/DU_2008_300.md) | 0 | – | – | 2026-12-14 17:07 |
| 564 | 2008-03-18 | [DU/2008/401](analizy/DU_2008_401.md) | 0 | – | – | 2026-12-14 17:06 |
| 563 | 2008-04-25 | [DU/2008/628](analizy/DU_2008_628.md) | 0 | – | – | 2026-12-14 17:05 |
| 562 | 2008-05-09 | [DU/2008/634](analizy/DU_2008_634.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2008_634.json) | [0/3](analizy/kontrola/DU_2008_634.md) | 2026-12-14 17:04 |
| 561 | 2008-05-09 | [DU/2008/745](analizy/DU_2008_745.md) | 0 | – | – | 2026-12-14 16:58 |
| 560 | 2008-05-30 | [DU/2008/730](analizy/DU_2008_730.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2008_730.json) | [0/2](analizy/kontrola/DU_2008_730.md) | 2026-12-14 16:56 |
| 559 | 2008-07-10 | [DU/2008/865](analizy/DU_2008_865.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2008_865.json) | [1/3](analizy/kontrola/DU_2008_865.md) | 2026-12-14 16:51 |
| 558 | 2008-07-10 | [DU/2008/976](analizy/DU_2008_976.md) | 0 | – | – | 2026-12-14 16:44 |
| 557 | 2008-07-10 | [DU/2009/253](analizy/DU_2009_253.md) | 0 | – | – | 2026-12-14 16:43 |
| 556 | 2008-07-25 | [DU/2008/894](analizy/DU_2008_894.md) | 0 | – | – | 2026-12-14 16:41 |
| 555 | 2008-09-04 | [DU/2008/1055](analizy/DU_2008_1055.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2008_1055.json) | [1/2](analizy/kontrola/DU_2008_1055.md) | 2026-12-14 16:39 |
| 554 | 2008-09-05 | [DU/2008/1109](analizy/DU_2008_1109.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2008_1109.json) | [1/1](analizy/kontrola/DU_2008_1109.md) | 2026-12-14 16:31 |
| 553 | 2008-09-05 | [DU/2008/1110](analizy/DU_2008_1110.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2008_1110.json) | [0/1](analizy/kontrola/DU_2008_1110.md) | 2026-12-14 16:28 |
| 552 | 2008-10-03 | [DU/2008/1222](analizy/DU_2008_1222.md) | 0 | – | – | 2026-12-14 16:25 |
| 551 | 2008-10-03 | [DU/2008/1227](analizy/DU_2008_1227.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2008_1227.json) | [3/5](analizy/kontrola/DU_2008_1227.md) | 2026-12-14 16:24 |
| 550 | 2008-10-17 | [DU/2008/1414](analizy/DU_2008_1414.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2008_1414.json) | [1/1](analizy/kontrola/DU_2008_1414.md) | 2026-12-14 16:14 |
| 549 | 2008-10-23 | [DU/2008/1421](analizy/DU_2008_1421.md) | 0 | – | – | 2026-12-14 16:11 |
| 548 | 2008-11-06 | [DU/2009/417](analizy/DU_2009_417.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2009_417.json) | [4/5](analizy/kontrola/DU_2009_417.md) | 2026-12-14 16:10 |
| 547 | 2008-11-06 | [DU/2009/419](analizy/DU_2009_419.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2009_419.json) | [2/4](analizy/kontrola/DU_2009_419.md) | 2026-12-14 16:02 |
| 546 | 2008-11-07 | [DU/2008/1390](analizy/DU_2008_1390.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2008_1390.json) | [2/3](analizy/kontrola/DU_2008_1390.md) | 2026-12-14 15:55 |
| 545 | 2008-11-21 | [DU/2008/1458](analizy/DU_2008_1458.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2008_1458.json) | [1/2](analizy/kontrola/DU_2008_1458.md) | 2026-12-14 15:50 |
| 544 | 2008-11-21 | [DU/2008/1459](analizy/DU_2008_1459.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2008_1459.json) | [3/4](analizy/kontrola/DU_2008_1459.md) | 2026-12-14 15:43 |
| 543 | 2008-11-21 | [DU/2008/1505](analizy/DU_2008_1505.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2008_1505.json) | [2/4](analizy/kontrola/DU_2008_1505.md) | 2026-12-14 15:36 |
| 542 | 2008-11-21 | [DU/2008/1507](analizy/DU_2008_1507.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2008_1507.json) | [1/2](analizy/kontrola/DU_2008_1507.md) | 2026-12-14 15:30 |
| 541 | 2008-12-05 | [DU/2008/1570](analizy/DU_2008_1570.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 6 | [6/6 (100%)](analizy/weryfikacja/DU_2008_1570.json) | [3/6](analizy/kontrola/DU_2008_1570.md) | 2026-12-14 15:24 |
| 540 | 2008-12-05 | [DU/2011/168](analizy/DU_2011_168.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2011_168.json) | [2/4](analizy/kontrola/DU_2011_168.md) | 2026-12-14 15:17 |
| 539 | 2008-12-19 | [DU/2008/1569](analizy/DU_2008_1569.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2008_1569.json) | [0/4](analizy/kontrola/DU_2008_1569.md) | 2026-12-14 15:12 |
| 538 | 2008-12-06 | [DU/2009/11](analizy/DU_2009_11.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2009_11.json) | [1/1](analizy/kontrola/DU_2009_11.md) | 2026-12-14 15:12 |
| 537 | 2008-12-19 | [DU/2008/1656](analizy/DU_2008_1656.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2008_1656.json) | [0/4](analizy/kontrola/DU_2008_1656.md) | 2026-12-14 15:06 |
| 536 | 2008-12-19 | [DU/2009/100](analizy/DU_2009_100.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2009_100.json) | [0/2](analizy/kontrola/DU_2009_100.md) | 2026-12-14 15:00 |
| 535 | 2009-01-23 | [DU/2009/157](analizy/DU_2009_157.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2009_157.json) | [2/6](analizy/kontrola/DU_2009_157.md) | 2026-12-14 14:56 |
| 534 | 2009-01-23 | [DU/2009/206](analizy/DU_2009_206.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2009_206.json) | [2/2](analizy/kontrola/DU_2009_206.md) | 2026-12-14 09:07 |
| 533 | 2009-02-12 | [DU/2009/308](analizy/DU_2009_308.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2009_308.json) | [0/2](analizy/kontrola/DU_2009_308.md) | 2026-12-14 09:00 |
| 532 | 2009-02-12 | [DU/2009/340](analizy/DU_2009_340.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2009_340.json) | [2/4](analizy/kontrola/DU_2009_340.md) | 2026-12-14 08:52 |
| 531 | 2009-03-19 | [DU/2009/556](analizy/DU_2009_556.md) | 0 | – | – | 2026-12-14 08:43 |
| 530 | 2009-03-20 | [DU/2009/504](analizy/DU_2009_504.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2009_504.json) | [2/4](analizy/kontrola/DU_2009_504.md) | 2026-12-14 08:41 |
| 529 | 2009-04-02 | [DU/2012/161](analizy/DU_2012_161.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2012_161.json) | [3/3](analizy/kontrola/DU_2012_161.md) | 2026-12-14 08:33 |
| 528 | 2009-04-03 | [DU/2009/619](analizy/DU_2009_619.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2009_619.json) | [0/1](analizy/kontrola/DU_2009_619.md) | 2026-12-14 08:24 |
| 527 | 2009-04-24 | [DU/2009/641](analizy/DU_2009_641.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2009_641.json) | [0/1](analizy/kontrola/DU_2009_641.md) | 2026-12-14 08:20 |
| 526 | 2009-04-24 | [DU/2009/666](analizy/DU_2009_666.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2009_666.json) | [0/4](analizy/kontrola/DU_2009_666.md) | 2026-12-14 08:16 |
| 525 | 2009-04-24 | [DU/2009/700](analizy/DU_2009_700.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2009_700.json) | [0/3](analizy/kontrola/DU_2009_700.md) | 2026-12-14 08:07 |
| 524 | 2009-05-07 | [DU/2009/740](analizy/DU_2009_740.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2009_740.json) | [2/3](analizy/kontrola/DU_2009_740.md) | 2026-12-14 07:56 |
| 523 | 2009-05-07 | [DU/2009/741](analizy/DU_2009_741.md) | 0 | – | – | 2026-12-14 07:50 |
| 522 | 2009-05-22 | [DU/2009/799](analizy/DU_2009_799.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2009_799.json) | [3/4](analizy/kontrola/DU_2009_799.md) | 2026-12-14 07:46 |
| 521 | 2009-05-22 | [DU/2009/800](analizy/DU_2009_800.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 2 | [2/2 (100%)](analizy/weryfikacja/DU_2009_800.json) | [1/2](analizy/kontrola/DU_2009_800.md) | 2026-12-14 07:39 |
| 520 | 2009-06-19 | [DU/2009/964](analizy/DU_2009_964.md) | 0 | – | – | 2026-12-14 07:31 |
| 519 | 2009-07-17 | [DU/2009/1052](analizy/DU_2009_1052.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2009_1052.json) | [2/3](analizy/kontrola/DU_2009_1052.md) | 2026-12-14 07:28 |
| 518 | 2009-07-17 | [DU/2009/1070](analizy/DU_2009_1070.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2009_1070.json) | [0/3](analizy/kontrola/DU_2009_1070.md) | 2026-12-14 07:21 |
| 517 | 2009-08-27 | [DU/2009/1240](analizy/DU_2009_1240.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2009_1240.json) | [2/2](analizy/kontrola/DU_2009_1240.md) | 2026-12-14 07:13 |
| 516 | 2009-08-27 | [DU/2009/1241](analizy/DU_2009_1241.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2009_1241.json) | [0/1](analizy/kontrola/DU_2009_1241.md) | 2026-12-14 07:09 |
| 515 | 2009-08-27 | [DU/2009/1277](analizy/DU_2009_1277.md) | 0 | – | – | 2026-12-14 07:04 |
| 514 | 2009-10-23 | [DU/2009/1735](analizy/DU_2009_1735.md) | 0 | – | – | 2026-12-14 07:01 |
| 513 | 2009-11-05 | [DU/2012/855](analizy/DU_2012_855.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2012_855.json) | [2/4](analizy/kontrola/DU_2012_855.md) | 2026-12-14 07:00 |
| 512 | 2009-11-19 | [DU/2009/1540](analizy/DU_2009_1540.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2009_1540.json) | [1/4](analizy/kontrola/DU_2009_1540.md) | 2026-12-14 06:52 |
| 511 | 2009-12-02 | [DU/2009/1708](analizy/DU_2009_1708.md) | 7 | [7/7 (100%)](analizy/weryfikacja/DU_2009_1708.json) | [4/7](analizy/kontrola/DU_2009_1708.md) | 2026-12-14 06:45 |
| 510 | 2009-12-17 | [DU/2010/43](analizy/DU_2010_43.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2010_43.json) | [0/1](analizy/kontrola/DU_2010_43.md) | 2026-12-14 06:35 |
| 509 | 2009-12-17 | [DU/2010/44](analizy/DU_2010_44.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2010_44.json) | [3/4](analizy/kontrola/DU_2010_44.md) | 2026-12-14 06:30 |
| 508 | 2010-02-12 | [DU/2010/226](analizy/DU_2010_226.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2010_226.json) | [2/6](analizy/kontrola/DU_2010_226.md) | 2026-12-14 06:21 |
| 507 | 2010-03-04 | [DU/2010/277](analizy/DU_2010_277.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2010_277.json) | [0/1](analizy/kontrola/DU_2010_277.md) | 2026-12-14 06:08 |
| 506 | 2010-03-04 | [DU/2010/337](analizy/DU_2010_337.md) | 0 | – | – | 2026-12-14 06:04 |
| 505 | 2010-03-04 | [DU/2010/489](analizy/DU_2010_489.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2010_489.json) | [1/2](analizy/kontrola/DU_2010_489.md) | 2026-12-14 06:02 |
| 504 | 2010-03-18 | [DU/2010/404](analizy/DU_2010_404.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2010_404.json) | [3/4](analizy/kontrola/DU_2010_404.md) | 2026-12-14 05:56 |
| 503 | 2010-04-09 | [DU/2010/523](analizy/DU_2010_523.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2010_523.json) | [3/5](analizy/kontrola/DU_2010_523.md) | 2026-12-14 05:49 |
| 502 | 2010-04-09 | [DU/2010/530](analizy/DU_2010_530.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2010_530.json) | [2/4](analizy/kontrola/DU_2010_530.md) | 2026-12-14 05:38 |
| 501 | 2010-04-29 | [DU/2010/601](analizy/DU_2010_601.md) | 0 | – | – | 2026-12-14 05:31 |
| 500 | 2010-04-29 | [DU/2010/707](analizy/DU_2010_707.md) | 0 | – | – | 2026-12-14 05:29 |
| 499 | 2010-04-30 | [DU/2010/616](analizy/DU_2010_616.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2010_616.json) | [1/4](analizy/kontrola/DU_2010_616.md) | 2026-12-14 05:27 |
| 498 | 2010-04-30 | [DU/2010/617](analizy/DU_2010_617.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2010_617.json) | [2/3](analizy/kontrola/DU_2010_617.md) | 2026-12-14 05:18 |
| 497 | 2010-04-30 | [DU/2010/618](analizy/DU_2010_618.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2010_618.json) | [1/4](analizy/kontrola/DU_2010_618.md) | 2026-12-14 05:11 |
| 496 | 2010-04-30 | [DU/2010/619](analizy/DU_2010_619.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2010_619.json) | [3/5](analizy/kontrola/DU_2010_619.md) | 2026-12-14 05:02 |
| 495 | 2010-04-30 | [DU/2010/620](analizy/DU_2010_620.md) | 0 | – | – | 2026-12-14 04:51 |
| 494 | 2010-05-06 | [DU/2010/674](analizy/DU_2010_674.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2010_674.json) | [1/1](analizy/kontrola/DU_2010_674.md) | 2026-12-14 04:47 |
| 493 | 2010-05-07 | [DU/2010/675](analizy/DU_2010_675.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2010_675.json) | [2/3](analizy/kontrola/DU_2010_675.md) | 2026-12-14 04:43 |
| 492 | 2010-06-10 | [DU/2010/941](analizy/DU_2010_941.md) | 0 | – | – | 2026-12-14 04:33 |
| 491 | 2010-06-24 | [DU/2010/835](analizy/DU_2010_835.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2010_835.json) | [0/1](analizy/kontrola/DU_2010_835.md) | 2026-12-14 04:31 |
| 490 | 2010-06-25 | [DU/2010/857](analizy/DU_2010_857.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2010_857.json) | [2/4](analizy/kontrola/DU_2010_857.md) | 2026-12-14 04:25 |
| 489 | 2010-07-08 | [DU/2010/963](analizy/DU_2010_963.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2010_963.json) | [2/4](analizy/kontrola/DU_2010_963.md) | 2026-12-14 04:17 |
| 488 | 2010-07-23 | [DU/2010/1040](analizy/DU_2010_1040.md) | 0 | – | – | 2026-12-14 04:07 |
| 487 | 2010-08-05 | [DU/2010/1117](analizy/DU_2010_1117.md) | 0 | – | – | 2026-12-14 04:05 |
| 486 | 2010-08-05 | [DU/2010/1228](analizy/DU_2010_1228.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2010_1228.json) | [2/4](analizy/kontrola/DU_2010_1228.md) | 2026-12-14 04:03 |
| 485 | 2010-08-06 | [DU/2010/1131](analizy/DU_2010_1131.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2010_1131.json) | [2/4](analizy/kontrola/DU_2010_1131.md) | 2026-12-14 03:54 |
| 484 | 2010-08-12 | [DU/2010/992](analizy/DU_2010_992.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2010_992.json) | [0/2](analizy/kontrola/DU_2010_992.md) | 2026-12-14 03:44 |
| 483 | 2010-09-24 | [DU/2010/1427](analizy/DU_2010_1427.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2010_1427.json) | [2/5](analizy/kontrola/DU_2010_1427.md) | 2026-12-14 03:38 |
| 482 | 2010-09-24 | [DU/2010/1442](analizy/DU_2010_1442.md) | 0 | – | – | 2026-12-14 03:29 |
| 481 | 2010-10-08 | [DU/2010/1395](analizy/DU_2010_1395.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2010_1395.json) | [1/2](analizy/kontrola/DU_2010_1395.md) | 2026-12-14 03:27 |
| 480 | 2010-11-25 | [DU/2010/1591](analizy/DU_2010_1591.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2010_1591.json) | [1/3](analizy/kontrola/DU_2010_1591.md) | 2026-12-14 03:21 |
| 479 | 2010-12-03 | [DU/2010/1700](analizy/DU_2010_1700.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2010_1700.json) | [0/2](analizy/kontrola/DU_2010_1700.md) | 2026-12-14 03:15 |
| 478 | 2010-12-16 | [DU/2011/13](analizy/DU_2011_13.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2011_13.json) | [1/4](analizy/kontrola/DU_2011_13.md) | 2026-12-14 03:09 |
| 477 | 2011-01-05 | [DU/2011/112](analizy/DU_2011_112.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2011_112.json) | [3/4](analizy/kontrola/DU_2011_112.md) | 2026-12-14 03:02 |
| 476 | 2011-01-05 | [DU/2011/113](analizy/DU_2011_113.md) | 0 | – | – | 2026-12-14 02:52 |
| 475 | 2011-01-05 | [DU/2011/151](analizy/DU_2011_151.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2011_151.json) | [1/6](analizy/kontrola/DU_2011_151.md) | 2026-12-14 02:49 |
| 474 | 2011-01-20 | [DU/2011/173](analizy/DU_2011_173.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2011_173.json) | [1/3](analizy/kontrola/DU_2011_173.md) | 2026-12-14 02:22 |
| 473 | 2011-02-04 | [DU/2011/235](analizy/DU_2011_235.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2011_235.json) | [2/4](analizy/kontrola/DU_2011_235.md) | 2026-12-14 02:15 |
| 472 | 2011-02-04 | [DU/2011/432](analizy/DU_2011_432.md) | 0 | – | – | 2026-12-14 02:05 |
| 471 | 2011-02-25 | [DU/2011/322](analizy/DU_2011_322.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2011_322.json) | [1/2](analizy/kontrola/DU_2011_322.md) | 2026-12-14 02:00 |
| 470 | 2011-03-18 | [DU/2011/451](analizy/DU_2011_451.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2011_451.json) | [1/3](analizy/kontrola/DU_2011_451.md) | 2026-12-14 01:53 |
| 469 | 2011-03-25 | [DU/2011/408](analizy/DU_2011_408.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2011_408.json) | [2/3](analizy/kontrola/DU_2011_408.md) | 2026-12-14 01:44 |
| 468 | 2011-03-25 | [DU/2011/622](analizy/DU_2011_622.md) | 0 | – | – | 2026-12-14 01:36 |
| 467 | 2011-04-01 | [DU/2011/529](analizy/DU_2011_529.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2011_529.json) | [2/5](analizy/kontrola/DU_2011_529.md) | 2026-12-14 01:32 |
| 466 | 2011-04-15 | [DU/2011/654](analizy/DU_2011_654.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2011_654.json) | [4/6](analizy/kontrola/DU_2011_654.md) | 2026-12-14 01:22 |
| 465 | 2011-04-15 | [DU/2011/814](analizy/DU_2011_814.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2011_814.json) | [1/4](analizy/kontrola/DU_2011_814.md) | 2026-12-14 01:13 |
| 464 | 2011-04-28 | [DU/2011/657](analizy/DU_2011_657.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2011_657.json) | [0/3](analizy/kontrola/DU_2011_657.md) | 2026-12-14 01:03 |
| 463 | 2011-05-12 | [DU/2011/696](analizy/DU_2011_696.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2011_696.json) | [2/3](analizy/kontrola/DU_2011_696.md) | 2026-12-14 00:55 |
| 462 | 2011-05-12 | [DU/2011/714](analizy/DU_2011_714.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2011_714.json) | [2/6](analizy/kontrola/DU_2011_714.md) | 2026-12-14 00:47 |
| 461 | 2011-05-12 | [DU/2011/715](analizy/DU_2011_715.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2011_715.json) | [0/4](analizy/kontrola/DU_2011_715.md) | 2026-12-14 00:35 |
| 460 | 2011-05-13 | [DU/2011/849](analizy/DU_2011_849.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2011_849.json) | [1/1](analizy/kontrola/DU_2011_849.md) | 2026-12-14 00:26 |
| 459 | 2011-06-09 | [DU/2011/887](analizy/DU_2011_887.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2011_887.json) | [3/5](analizy/kontrola/DU_2011_887.md) | 2026-12-14 00:21 |
| 458 | 2011-06-09 | [DU/2011/981](analizy/DU_2011_981.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2011_981.json) | [2/5](analizy/kontrola/DU_2011_981.md) | 2026-12-14 00:12 |
| 457 | 2011-06-29 | [DU/2011/789](analizy/DU_2011_789.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2011_789.json) | [2/4](analizy/kontrola/DU_2011_789.md) | 2026-12-14 00:01 |
| 456 | 2011-06-30 | [DU/2011/903](analizy/DU_2011_903.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2011_903.json) | [0/2](analizy/kontrola/DU_2011_903.md) | 2026-12-13 23:52 |
| 455 | 2011-07-01 | [DU/2011/1038](analizy/DU_2011_1038.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 6 | [6/6 (100%)](analizy/weryfikacja/DU_2011_1038.json) | [4/6](analizy/kontrola/DU_2011_1038.md) | 2026-12-13 23:46 |
| 454 | 2011-07-15 | [DU/2011/1029](analizy/DU_2011_1029.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2011_1029.json) | [1/2](analizy/kontrola/DU_2011_1029.md) | 2026-12-13 23:36 |
| 453 | 2011-07-15 | [DU/2011/1039](analizy/DU_2011_1039.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2011_1039.json) | [1/6](analizy/kontrola/DU_2011_1039.md) | 2026-12-13 23:28 |
| 452 | 2011-07-15 | [DU/2011/1060](analizy/DU_2011_1060.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2011_1060.json) | [0/3](analizy/kontrola/DU_2011_1060.md) | 2026-12-13 23:18 |
| 451 | 2011-07-15 | [DU/2011/1092](analizy/DU_2011_1092.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2011_1092.json) | [0/3](analizy/kontrola/DU_2011_1092.md) | 2026-12-13 23:10 |
| 450 | 2011-07-28 | [DU/2011/1133](analizy/DU_2011_1133.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2011_1133.json) | [1/1](analizy/kontrola/DU_2011_1133.md) | 2026-12-13 23:04 |
| 449 | 2011-07-29 | [DU/2011/1096](analizy/DU_2011_1096.md) | 0 | – | – | 2026-12-13 23:00 |
| 448 | 2011-08-18 | [DU/2011/1240](analizy/DU_2011_1240.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2011_1240.json) | [2/4](analizy/kontrola/DU_2011_1240.md) | 2026-12-13 22:59 |
| 447 | 2011-08-18 | [DU/2011/1241](analizy/DU_2011_1241.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2011_1241.json) | [2/2](analizy/kontrola/DU_2011_1241.md) | 2026-12-13 22:50 |
| 446 | 2011-08-18 | [DU/2011/1336](analizy/DU_2011_1336.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2011_1336.json) | [1/1](analizy/kontrola/DU_2011_1336.md) | 2026-12-13 22:42 |
| 445 | 2011-08-18 | [DU/2011/1368](analizy/DU_2011_1368.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2011_1368.json) | [1/2](analizy/kontrola/DU_2011_1368.md) | 2026-12-13 22:38 |
| 444 | 2011-08-19 | [DU/2011/1175](analizy/DU_2011_1175.md) | 7 | [7/7 (100%)](analizy/weryfikacja/DU_2011_1175.json) | [3/7](analizy/kontrola/DU_2011_1175.md) | 2026-12-13 22:28 |
| 443 | 2011-08-19 | [DU/2011/1203](analizy/DU_2011_1203.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2011_1203.json) | [1/3](analizy/kontrola/DU_2011_1203.md) | 2026-12-13 22:20 |
| 442 | 2011-08-19 | [DU/2011/1243](analizy/DU_2011_1243.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2011_1243.json) | [1/2](analizy/kontrola/DU_2011_1243.md) | 2026-12-13 22:10 |
| 441 | 2011-08-19 | [DU/2011/1367](analizy/DU_2011_1367.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2011_1367.json) | [1/6](analizy/kontrola/DU_2011_1367.md) | 2026-12-13 22:03 |
| 440 | 2011-09-16 | [DU/2011/1370](analizy/DU_2011_1370.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2011_1370.json) | [0/2](analizy/kontrola/DU_2011_1370.md) | 2026-12-13 21:53 |
| 439 | 2011-09-16 | [DU/2011/1371](analizy/DU_2011_1371.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2011_1371.json) | [2/4](analizy/kontrola/DU_2011_1371.md) | 2026-12-13 21:48 |
| 438 | 2011-09-16 | [DU/2011/1378](analizy/DU_2011_1378.md) | 0 | – | – | 2026-12-13 21:42 |
| 437 | 2011-09-16 | [DU/2011/1385](analizy/DU_2011_1385.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2011_1385.json) | [3/5](analizy/kontrola/DU_2011_1385.md) | 2026-12-13 20:28 |
| 436 | 2011-09-16 | [DU/2011/1386](analizy/DU_2011_1386.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2011_1386.json) | [0/2](analizy/kontrola/DU_2011_1386.md) | 2026-12-13 20:17 |
| 435 | 2012-03-02 | [DU/2012/362](analizy/DU_2012_362.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2012_362.json) | [2/3](analizy/kontrola/DU_2012_362.md) | 2026-12-13 20:10 |
| 434 | 2012-03-16 | [DU/2012/459](analizy/DU_2012_459.md) | 0 | – | – | 2026-12-13 20:03 |
| 433 | 2012-06-15 | [DU/2012/769](analizy/DU_2012_769.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2012_769.json) | [0/1](analizy/kontrola/DU_2012_769.md) | 2026-12-13 20:01 |
| 432 | 2012-06-28 | [DU/2012/891](analizy/DU_2012_891.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2012_891.json) | [0/2](analizy/kontrola/DU_2012_891.md) | 2026-12-13 19:54 |
| 431 | 2012-06-28 | [DU/2012/915](analizy/DU_2012_915.md) | 0 | – | – | 2026-12-13 19:48 |
| 430 | 2012-07-27 | [DU/2012/969](analizy/DU_2012_969.md) | 0 | – | – | 2026-12-13 19:46 |
| 429 | 2012-08-31 | [DU/2012/1068](analizy/DU_2012_1068.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2012_1068.json) | [4/6](analizy/kontrola/DU_2012_1068.md) | 2026-12-13 19:44 |
| 428 | 2012-09-14 | [DU/2012/1203](analizy/DU_2012_1203.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2012_1203.json) | [0/1](analizy/kontrola/DU_2012_1203.md) | 2026-12-13 19:34 |
| 427 | 2012-11-09 | [DU/2012/1512](analizy/DU_2012_1512.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2012_1512.json) | [3/6](analizy/kontrola/DU_2012_1512.md) | 2026-12-13 19:27 |
| 426 | 2012-11-09 | [DU/2012/1551](analizy/DU_2012_1551.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2012_1551.json) | [1/3](analizy/kontrola/DU_2012_1551.md) | 2026-12-13 19:18 |
| 425 | 2012-11-16 | [DU/2012/1342](analizy/DU_2012_1342.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_2012_1342.json) | [0/1](analizy/kontrola/DU_2012_1342.md) | 2026-12-13 19:11 |
| 424 | 2012-11-23 | [DU/2012/1529](analizy/DU_2012_1529.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2012_1529.json) | [2/6](analizy/kontrola/DU_2012_1529.md) | 2026-12-13 19:07 |
| 423 | 2012-12-14 | [DU/2013/21](analizy/DU_2013_21.md) | 5 | [4/5 (80%)](analizy/weryfikacja/DU_2013_21.json) | [3/5](analizy/kontrola/DU_2013_21.md) | 2026-12-13 18:59 |
| 422 | 2013-03-08 | [DU/2013/403](analizy/DU_2013_403.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2013_403.json) | [2/3](analizy/kontrola/DU_2013_403.md) | 2026-12-13 18:51 |
| 421 | 2013-03-08 | [DU/2013/455](analizy/DU_2013_455.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2013_455.json) | [1/5](analizy/kontrola/DU_2013_455.md) | 2026-12-13 18:43 |
| 420 | 2013-05-24 | [DU/2013/628](analizy/DU_2013_628.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2013_628.json) | [2/3](analizy/kontrola/DU_2013_628.md) | 2026-12-13 18:33 |
| 419 | 2013-06-13 | [DU/2013/888](analizy/DU_2013_888.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2013_888.json) | [2/3](analizy/kontrola/DU_2013_888.md) | 2026-12-13 18:24 |
| 418 | 2013-08-30 | [DU/2013/1160](analizy/DU_2013_1160.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2013_1160.json) | [1/2](analizy/kontrola/DU_2013_1160.md) | 2026-12-13 18:16 |
| 417 | 2013-08-30 | [DU/2013/1251](analizy/DU_2013_1251.md) | 0 | – | – | 2026-12-13 18:12 |
| 416 | 2013-09-27 | [DU/2013/1304](analizy/DU_2013_1304.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2013_1304.json) | [2/2](analizy/kontrola/DU_2013_1304.md) | 2026-12-13 18:09 |
| 415 | 2013-10-11 | [DU/2013/1289](analizy/DU_2013_1289.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2013_1289.json) | [1/3](analizy/kontrola/DU_2013_1289.md) | 2026-12-13 17:58 |
| 414 | 2013-10-11 | [DU/2013/1291](analizy/DU_2013_1291.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2013_1291.json) | [2/4](analizy/kontrola/DU_2013_1291.md) | 2026-12-13 17:52 |
| 413 | 2013-11-22 | [DU/2013/1635](analizy/DU_2013_1635.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2013_1635.json) | [3/4](analizy/kontrola/DU_2013_1635.md) | 2026-12-13 17:44 |
| 412 | 2013-11-22 | [DU/2014/24](analizy/DU_2014_24.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2014_24.json) | [3/3](analizy/kontrola/DU_2014_24.md) | 2026-12-13 17:34 |
| 411 | 2013-12-12 | [DU/2013/1650](analizy/DU_2013_1650.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2013_1650.json) | [1/1](analizy/kontrola/DU_2013_1650.md) | 2026-12-13 17:26 |
| 410 | 2013-12-13 | [DU/2014/40](analizy/DU_2014_40.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2014_40.json) | [3/4](analizy/kontrola/DU_2014_40.md) | 2026-12-13 17:20 |
| 409 | 2013-12-13 | [DU/2014/169](analizy/DU_2014_169.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2014_169.json) | [1/2](analizy/kontrola/DU_2014_169.md) | 2026-12-13 17:12 |
| 408 | 2014-02-07 | [DU/2014/295](analizy/DU_2014_295.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2014_295.json) | [1/2](analizy/kontrola/DU_2014_295.md) | 2026-12-13 17:03 |
| 407 | 2014-02-21 | [DU/2014/301](analizy/DU_2014_301.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2014_301.json) | [1/1](analizy/kontrola/DU_2014_301.md) | 2026-12-13 16:58 |
| 406 | 2014-03-14 | [DU/2014/498](analizy/DU_2014_498.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2014_498.json) | [2/3](analizy/kontrola/DU_2014_498.md) | 2026-12-13 16:52 |
| 405 | 2014-04-04 | [DU/2014/567](analizy/DU_2014_567.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2014_567.json) | [0/1](analizy/kontrola/DU_2014_567.md) | 2026-12-13 16:45 |
| 404 | 2014-04-04 | [DU/2014/575](analizy/DU_2014_575.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2014_575.json) | [0/1](analizy/kontrola/DU_2014_575.md) | 2026-12-13 15:01 |
| 403 | 2014-04-04 | [DU/2014/616](analizy/DU_2014_616.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2014_616.json) | [2/4](analizy/kontrola/DU_2014_616.md) | 2026-12-13 14:57 |
| 402 | 2014-05-09 | [DU/2014/768](analizy/DU_2014_768.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2014_768.json) | [1/1](analizy/kontrola/DU_2014_768.md) | 2026-12-13 14:48 |
| 401 | 2014-05-09 | [DU/2014/915](analizy/DU_2014_915.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2014_915.json) | [1/3](analizy/kontrola/DU_2014_915.md) | 2026-12-13 14:44 |
| 400 | 2014-05-30 | [DU/2014/827](analizy/DU_2014_827.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2014_827.json) | [2/2](analizy/kontrola/DU_2014_827.md) | 2026-12-13 14:39 |
| 399 | 2014-06-10 | [DU/2014/1062](analizy/DU_2014_1062.md) | 0 | – | – | 2026-12-13 14:33 |
| 398 | 2014-06-26 | [DU/2014/932](analizy/DU_2014_932.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2014_932.json) | [4/4](analizy/kontrola/DU_2014_932.md) | 2026-12-13 14:31 |
| 397 | 2014-07-11 | [DU/2014/1146](analizy/DU_2014_1146.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2014_1146.json) | [0/2](analizy/kontrola/DU_2014_1146.md) | 2026-12-13 14:23 |
| 396 | 2014-07-11 | [DU/2014/1195](analizy/DU_2014_1195.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2014_1195.json) | [2/2](analizy/kontrola/DU_2014_1195.md) | 2026-12-13 14:15 |
| 395 | 2014-08-29 | [DU/2014/1200](analizy/DU_2014_1200.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2014_1200.json) | [2/4](analizy/kontrola/DU_2014_1200.md) | 2026-12-13 14:10 |
| 394 | 2014-09-26 | [DU/2014/1533](analizy/DU_2014_1533.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 4 | [4/4 (100%)](analizy/weryfikacja/DU_2014_1533.json) | [1/4](analizy/kontrola/DU_2014_1533.md) | 2026-12-13 14:02 |
| 393 | 2014-10-23 | [DU/2014/1585](analizy/DU_2014_1585.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2014_1585.json) | [1/3](analizy/kontrola/DU_2014_1585.md) | 2026-12-13 13:54 |
| 392 | 2014-11-07 | [DU/2014/1662](analizy/DU_2014_1662.md) | 0 | – | – | 2026-12-13 13:47 |
| 391 | 2014-11-28 | [DU/2014/1741](analizy/DU_2014_1741.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2014_1741.json) | [3/5](analizy/kontrola/DU_2014_1741.md) | 2026-12-13 13:44 |
| 390 | 2014-11-28 | [DU/2014/1822](analizy/DU_2014_1822.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2014_1822.json) | [2/2](analizy/kontrola/DU_2014_1822.md) | 2026-12-13 13:33 |
| 389 | 2014-11-28 | [DU/2015/21](analizy/DU_2015_21.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2015_21.json) | [4/4](analizy/kontrola/DU_2015_21.md) | 2026-12-13 13:26 |
| 388 | 2014-12-05 | [DU/2014/1863](analizy/DU_2014_1863.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2014_1863.json) | [1/3](analizy/kontrola/DU_2014_1863.md) | 2026-12-13 13:19 |
| 387 | 2014-12-19 | [DU/2015/222](analizy/DU_2015_222.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2015_222.json) | [3/6](analizy/kontrola/DU_2015_222.md) | 2026-12-13 13:11 |
| 386 | 2015-01-15 | [DU/2015/238](analizy/DU_2015_238.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2015_238.json) | [2/6](analizy/kontrola/DU_2015_238.md) | 2026-12-13 13:01 |
| 385 | 2015-01-15 | [DU/2015/266](analizy/DU_2015_266.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 3 | [3/3 (100%)](analizy/weryfikacja/DU_2015_266.json) | [2/3](analizy/kontrola/DU_2015_266.md) | 2026-12-13 12:51 |
| 384 | 2015-01-15 | [DU/2015/337](analizy/DU_2015_337.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2015_337.json) | [0/2](analizy/kontrola/DU_2015_337.md) | 2026-12-13 12:43 |
| 383 | 2015-02-20 | [DU/2015/349](analizy/DU_2015_349.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2015_349.json) | [0/3](analizy/kontrola/DU_2015_349.md) | 2026-12-13 12:38 |
| 382 | 2015-02-20 | [DU/2015/378](analizy/DU_2015_378.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2015_378.json) | [3/4](analizy/kontrola/DU_2015_378.md) | 2026-12-13 12:28 |
| 381 | 2015-02-20 | [DU/2015/397](analizy/DU_2015_397.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2015_397.json) | [1/4](analizy/kontrola/DU_2015_397.md) | 2026-12-13 12:19 |
| 380 | 2015-02-20 | [DU/2015/478](analizy/DU_2015_478.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2015_478.json) | [1/4](analizy/kontrola/DU_2015_478.md) | 2026-12-13 12:13 |
| 379 | 2015-03-20 | [DU/2015/693](analizy/DU_2015_693.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2015_693.json) | [1/2](analizy/kontrola/DU_2015_693.md) | 2026-12-13 12:04 |
| 378 | 2015-05-15 | [DU/2015/881](analizy/DU_2015_881.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2015_881.json) | [2/2](analizy/kontrola/DU_2015_881.md) | 2026-12-13 11:55 |
| 377 | 2015-05-15 | [DU/2015/978](analizy/DU_2015_978.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2015_978.json) | [1/2](analizy/kontrola/DU_2015_978.md) | 2026-12-13 11:48 |
| 376 | 2015-05-27 | [DU/2015/1130](analizy/DU_2015_1130.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2015_1130.json) | [0/1](analizy/kontrola/DU_2015_1130.md) | 2026-12-13 11:40 |
| 375 | 2015-06-12 | [DU/2015/1223](analizy/DU_2015_1223.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2015_1223.json) | [2/3](analizy/kontrola/DU_2015_1223.md) | 2026-12-13 11:34 |
| 374 | 2015-06-25 | [DU/2015/1087](analizy/DU_2015_1087.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2015_1087.json) | [2/2](analizy/kontrola/DU_2015_1087.md) | 2026-12-13 11:26 |
| 373 | 2015-06-25 | [DU/2015/1274](analizy/DU_2015_1274.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2015_1274.json) | [2/3](analizy/kontrola/DU_2015_1274.md) | 2026-12-13 11:18 |
| 372 | 2015-07-10 | [DU/2015/1322](analizy/DU_2015_1322.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2015_1322.json) | [2/2](analizy/kontrola/DU_2015_1322.md) | 2026-12-13 11:11 |
| 371 | 2015-07-10 | [DU/2015/1358](analizy/DU_2015_1358.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2015_1358.json) | [1/4](analizy/kontrola/DU_2015_1358.md) | 2026-12-13 11:04 |
| 370 | 2015-07-24 | [DU/2015/1240](analizy/DU_2015_1240.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2015_1240.json) | [1/5](analizy/kontrola/DU_2015_1240.md) | 2026-12-13 10:56 |
| 369 | 2015-07-24 | [DU/2015/1265](analizy/DU_2015_1265.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2015_1265.json) | [2/3](analizy/kontrola/DU_2015_1265.md) | 2026-12-13 10:47 |
| 368 | 2015-07-24 | [DU/2015/1272](analizy/DU_2015_1272.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2015_1272.json) | [5/6](analizy/kontrola/DU_2015_1272.md) | 2026-12-13 10:36 |
| 367 | 2015-07-24 | [DU/2015/1485](analizy/DU_2015_1485.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2015_1485.json) | [3/3](analizy/kontrola/DU_2015_1485.md) | 2026-12-13 10:26 |
| 366 | 2015-08-05 | [DU/2015/1255](analizy/DU_2015_1255.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2015_1255.json) | [2/5](analizy/kontrola/DU_2015_1255.md) | 2026-12-13 10:19 |
| 365 | 2015-08-05 | [DU/2015/1348](analizy/DU_2015_1348.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2015_1348.json) | [2/5](analizy/kontrola/DU_2015_1348.md) | 2026-12-13 10:11 |
| 364 | 2015-08-05 | [DU/2015/1418](analizy/DU_2015_1418.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2015_1418.json) | [1/1](analizy/kontrola/DU_2015_1418.md) | 2026-12-13 10:01 |
| 363 | 2015-08-05 | [DU/2015/1513](analizy/DU_2015_1513.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2015_1513.json) | [2/5](analizy/kontrola/DU_2015_1513.md) | 2026-12-13 09:56 |
| 362 | 2015-08-05 | [DU/2015/1569](analizy/DU_2015_1569.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2015_1569.json) | [3/4](analizy/kontrola/DU_2015_1569.md) | 2026-12-13 09:47 |
| 361 | 2015-09-11 | [DU/2015/1688](analizy/DU_2015_1688.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2015_1688.json) | [3/4](analizy/kontrola/DU_2015_1688.md) | 2026-12-13 09:36 |
| 360 | 2015-09-11 | [DU/2015/1824](analizy/DU_2015_1824.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2015_1824.json) | [0/1](analizy/kontrola/DU_2015_1824.md) | 2026-12-13 09:29 |
| 359 | 2015-09-11 | [DU/2015/1844](analizy/DU_2015_1844.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2015_1844.json) | [3/3](analizy/kontrola/DU_2015_1844.md) | 2026-12-13 09:23 |
| 358 | 2015-09-11 | [DU/2015/1916](analizy/DU_2015_1916.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2015_1916.json) | [2/3](analizy/kontrola/DU_2015_1916.md) | 2026-12-13 09:16 |
| 357 | 2015-09-25 | [DU/2015/1770](analizy/DU_2015_1770.md) | 0 | – | – | 2026-12-13 09:06 |
| 356 | 2015-09-25 | [DU/2015/1994](analizy/DU_2015_1994.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2015_1994.json) | [2/5](analizy/kontrola/DU_2015_1994.md) | 2026-12-13 09:04 |
| 355 | 2015-10-09 | [DU/2015/1712](analizy/DU_2015_1712.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2015_1712.json) | [1/3](analizy/kontrola/DU_2015_1712.md) | 2026-12-13 08:50 |
| 354 | 2015-10-09 | [DU/2015/1777](analizy/DU_2015_1777.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2015_1777.json) | [1/3](analizy/kontrola/DU_2015_1777.md) | 2026-12-13 08:43 |
| 353 | 2015-10-09 | [DU/2015/1925](analizy/DU_2015_1925.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2015_1925.json) | [1/4](analizy/kontrola/DU_2015_1925.md) | 2026-12-13 08:36 |
| 352 | 2015-10-09 | [DU/2015/1926](analizy/DU_2015_1926.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2015_1926.json) | [2/3](analizy/kontrola/DU_2015_1926.md) | 2026-12-13 08:28 |
| 351 | 2015-12-17 | [DU/2015/2292](analizy/DU_2015_2292.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2015_2292.json) | [1/2](analizy/kontrola/DU_2015_2292.md) | 2026-12-13 08:20 |
| 350 | 2015-12-22 | [DU/2016/64](analizy/DU_2016_64.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2016_64.json) | [3/6](analizy/kontrola/DU_2016_64.md) | 2026-12-13 08:13 |
| 349 | 2015-12-22 | [DU/2016/65](analizy/DU_2016_65.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2016_65.json) | [0/3](analizy/kontrola/DU_2016_65.md) | 2026-12-13 08:03 |
| 348 | 2016-01-15 | [DU/2016/68](analizy/DU_2016_68.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2016_68.json) | [1/2](analizy/kontrola/DU_2016_68.md) | 2026-12-13 07:54 |
| 347 | 2016-01-15 | [DU/2016/188](analizy/DU_2016_188.md) | 0 | – | – | 2026-12-13 07:47 |
| 346 | 2016-01-28 | [DU/2016/177](analizy/DU_2016_177.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2016_177.json) | [2/5](analizy/kontrola/DU_2016_177.md) | 2026-12-13 07:43 |
| 345 | 2016-01-28 | [DU/2016/178](analizy/DU_2016_178.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2016_178.json) | [0/2](analizy/kontrola/DU_2016_178.md) | 2026-12-13 07:34 |
| 344 | 2016-02-11 | [DU/2016/195](analizy/DU_2016_195.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2016_195.json) | [2/3](analizy/kontrola/DU_2016_195.md) | 2026-12-13 07:28 |
| 343 | 2016-03-18 | [DU/2016/393](analizy/DU_2016_393.md) | 0 | – | – | 2026-12-13 07:21 |
| 342 | 2016-04-01 | [DU/2016/744](analizy/DU_2016_744.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2016_744.json) | [2/4](analizy/kontrola/DU_2016_744.md) | 2026-12-13 07:16 |
| 341 | 2016-04-13 | [DU/2016/542](analizy/DU_2016_542.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2016_542.json) | [1/4](analizy/kontrola/DU_2016_542.md) | 2026-12-13 07:08 |
| 340 | 2016-04-13 | [DU/2016/669](analizy/DU_2016_669.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2016_669.json) | [1/1](analizy/kontrola/DU_2016_669.md) | 2026-12-13 07:01 |
| 339 | 2016-04-14 | [DU/2016/585](analizy/DU_2016_585.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2016_585.json) | [1/1](analizy/kontrola/DU_2016_585.md) | 2026-12-13 06:57 |
| 338 | 2016-04-29 | [DU/2016/781](analizy/DU_2016_781.md) | 0 | – | – | 2026-12-13 06:52 |
| 337 | 2016-05-13 | [DU/2016/752](analizy/DU_2016_752.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2016_752.json) | [0/1](analizy/kontrola/DU_2016_752.md) | 2026-12-13 06:46 |
| 336 | 2016-05-13 | [DU/2016/862](analizy/DU_2016_862.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 5 | [5/5 (100%)](analizy/weryfikacja/DU_2016_862.json) | [4/5](analizy/kontrola/DU_2016_862.md) | 2026-12-13 06:41 |
| 335 | 2016-05-13 | [DU/2016/927](analizy/DU_2016_927.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2016_927.json) | [0/2](analizy/kontrola/DU_2016_927.md) | 2026-12-13 06:31 |
| 334 | 2016-05-20 | [DU/2016/831](analizy/DU_2016_831.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2016_831.json) | [4/6](analizy/kontrola/DU_2016_831.md) | 2026-12-13 06:26 |
| 333 | 2016-05-20 | [DU/2016/906](analizy/DU_2016_906.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2016_906.json) | [2/2](analizy/kontrola/DU_2016_906.md) | 2026-12-13 06:17 |
| 332 | 2016-05-20 | [DU/2016/961](analizy/DU_2016_961.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 5 | [5/5 (100%)](analizy/weryfikacja/DU_2016_961.json) | [5/5](analizy/kontrola/DU_2016_961.md) | 2026-12-13 06:11 |
| 331 | 2016-06-09 | [DU/2016/1202](analizy/DU_2016_1202.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2016_1202.json) | [2/4](analizy/kontrola/DU_2016_1202.md) | 2026-12-13 06:00 |
| 330 | 2016-06-10 | [DU/2016/868](analizy/DU_2016_868.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2016_868.json) | [2/3](analizy/kontrola/DU_2016_868.md) | 2026-12-13 05:53 |
| 329 | 2016-06-10 | [DU/2016/904](analizy/DU_2016_904.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2016_904.json) | [2/4](analizy/kontrola/DU_2016_904.md) | 2026-12-13 05:47 |
| 328 | 2016-06-10 | [DU/2016/996](analizy/DU_2016_996.md) | 6 | [5/6 (83%)](analizy/weryfikacja/DU_2016_996.json) | [3/6](analizy/kontrola/DU_2016_996.md) | 2026-12-13 05:35 |
| 327 | 2016-06-22 | [DU/2016/929](analizy/DU_2016_929.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2016_929.json) | [2/3](analizy/kontrola/DU_2016_929.md) | 2026-12-13 05:23 |
| 326 | 2016-07-06 | [DU/2016/1155](analizy/DU_2016_1155.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2016_1155.json) | [0/1](analizy/kontrola/DU_2016_1155.md) | 2026-12-13 05:16 |
| 325 | 2016-07-06 | [DU/2016/1206](analizy/DU_2016_1206.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2016_1206.json) | [0/3](analizy/kontrola/DU_2016_1206.md) | 2026-12-13 05:12 |
| 324 | 2016-07-19 | [DU/2016/1340](analizy/DU_2016_1340.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2016_1340.json) | [0/3](analizy/kontrola/DU_2016_1340.md) | 2026-12-13 05:06 |
| 323 | 2016-09-05 | [DU/2016/1444](analizy/DU_2016_1444.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2016_1444.json) | [1/3](analizy/kontrola/DU_2016_1444.md) | 2026-12-13 05:00 |
| 322 | 2016-09-05 | [DU/2016/1454](analizy/DU_2016_1454.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2016_1454.json) | [1/1](analizy/kontrola/DU_2016_1454.md) | 2026-12-13 04:54 |
| 321 | 2016-09-05 | [DU/2016/1579](analizy/DU_2016_1579.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2016_1579.json) | [2/3](analizy/kontrola/DU_2016_1579.md) | 2026-12-13 04:48 |
| 320 | 2016-09-23 | [DU/2016/1823](analizy/DU_2016_1823.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2016_1823.json) | [3/6](analizy/kontrola/DU_2016_1823.md) | 2026-12-13 04:39 |
| 319 | 2016-10-21 | [DU/2016/1920](analizy/DU_2016_1920.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2016_1920.json) | [3/4](analizy/kontrola/DU_2016_1920.md) | 2026-12-13 04:30 |
| 318 | 2016-11-04 | [DU/2016/1860](analizy/DU_2016_1860.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2016_1860.json) | [2/2](analizy/kontrola/DU_2016_1860.md) | 2026-12-13 04:21 |
| 317 | 2016-11-16 | [DU/2016/1947](analizy/DU_2016_1947.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2016_1947.json) | [2/5](analizy/kontrola/DU_2016_1947.md) | 2026-12-13 04:14 |
| 316 | 2016-11-16 | [DU/2016/1948](analizy/DU_2016_1948.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2016_1948.json) | [1/2](analizy/kontrola/DU_2016_1948.md) | 2026-12-13 04:06 |
| 315 | 2016-11-30 | [DU/2016/2072](analizy/DU_2016_2072.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 4 | [3/4 (75%)](analizy/weryfikacja/DU_2016_2072.json) | [3/4](analizy/kontrola/DU_2016_2072.md) | 2026-12-13 04:00 |
| 314 | 2016-11-30 | [DU/2016/2073](analizy/DU_2016_2073.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 5 | [5/5 (100%)](analizy/weryfikacja/DU_2016_2073.json) | [3/5](analizy/kontrola/DU_2016_2073.md) | 2026-12-13 03:52 |
| 313 | 2016-12-02 | [DU/2016/1984](analizy/DU_2016_1984.md) | 0 | – | – | 2026-12-13 03:44 |
| 312 | 2016-12-02 | [DU/2017/32](analizy/DU_2017_32.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2017_32.json) | [2/5](analizy/kontrola/DU_2017_32.md) | 2026-12-13 03:42 |
| 311 | 2016-12-13 | [DU/2016/2074](analizy/DU_2016_2074.md) | 0 | – | – | 2026-12-13 03:32 |
| 310 | 2016-12-14 | [DU/2017/59](analizy/DU_2017_59.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_59.json) | [2/3](analizy/kontrola/DU_2017_59.md) | 2026-12-13 03:29 |
| 309 | 2016-12-14 | [DU/2017/60](analizy/DU_2017_60.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2017_60.json) | [1/2](analizy/kontrola/DU_2017_60.md) | 2026-12-13 03:21 |
| 308 | 2016-12-15 | [DU/2016/2140](analizy/DU_2016_2140.md) | 0 | – | – | 2026-12-13 03:14 |
| 307 | 2016-12-15 | [DU/2016/2176](analizy/DU_2016_2176.md) | 0 | – | – | 2026-12-13 03:10 |
| 306 | 2016-12-15 | [DU/2016/2244](analizy/DU_2016_2244.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2016_2244.json) | [0/1](analizy/kontrola/DU_2016_2244.md) | 2026-12-13 03:07 |
| 305 | 2016-12-15 | [DU/2016/2261](analizy/DU_2016_2261.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 3 | [3/3 (100%)](analizy/weryfikacja/DU_2016_2261.json) | [2/3](analizy/kontrola/DU_2016_2261.md) | 2026-12-13 03:02 |
| 304 | 2016-12-15 | [DU/2017/8](analizy/DU_2017_8.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_8.json) | [1/3](analizy/kontrola/DU_2017_8.md) | 2026-12-13 02:54 |
| 303 | 2016-12-16 | [DU/2016/2259](analizy/DU_2016_2259.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2016_2259.json) | [3/4](analizy/kontrola/DU_2016_2259.md) | 2026-12-13 02:49 |
| 302 | 2016-12-16 | [DU/2016/2260](analizy/DU_2016_2260.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2016_2260.json) | [0/2](analizy/kontrola/DU_2016_2260.md) | 2026-12-13 02:41 |
| 301 | 2017-02-10 | [DU/2017/623](analizy/DU_2017_623.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2017_623.json) | [0/1](analizy/kontrola/DU_2017_623.md) | 2026-12-13 02:36 |
| 300 | 2017-02-10 | [DU/2017/624](analizy/DU_2017_624.md) | 0 | – | – | 2026-12-13 02:31 |
| 299 | 2017-02-24 | [DU/2017/599](analizy/DU_2017_599.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_599.json) | [3/3](analizy/kontrola/DU_2017_599.md) | 2026-12-13 02:30 |
| 298 | 2017-02-24 | [DU/2017/820](analizy/DU_2017_820.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2017_820.json) | [1/3](analizy/kontrola/DU_2017_820.md) | 2026-12-13 02:22 |
| 297 | 2017-03-09 | [DU/2017/648](analizy/DU_2017_648.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_648.json) | [2/3](analizy/kontrola/DU_2017_648.md) | 2026-12-13 02:13 |
| 296 | 2017-03-09 | [DU/2017/708](analizy/DU_2017_708.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_708.json) | [2/3](analizy/kontrola/DU_2017_708.md) | 2026-12-13 02:05 |
| 295 | 2017-03-09 | [DU/2017/718](analizy/DU_2017_718.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2017_718.json) | [2/4](analizy/kontrola/DU_2017_718.md) | 2026-12-13 01:56 |
| 294 | 2017-03-09 | [DU/2017/730](analizy/DU_2017_730.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2017_730.json) | [2/5](analizy/kontrola/DU_2017_730.md) | 2026-12-13 01:47 |
| 293 | 2017-03-23 | [DU/2017/819](analizy/DU_2017_819.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2017_819.json) | [3/4](analizy/kontrola/DU_2017_819.md) | 2026-12-13 01:37 |
| 292 | 2017-04-07 | [DU/2017/919](analizy/DU_2017_919.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2017_919.json) | [0/1](analizy/kontrola/DU_2017_919.md) | 2026-12-13 01:28 |
| 291 | 2017-04-07 | [DU/2017/973](analizy/DU_2017_973.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2017_973.json) | [1/2](analizy/kontrola/DU_2017_973.md) | 2026-12-13 01:24 |
| 290 | 2017-04-07 | [DU/2017/990](analizy/DU_2017_990.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2017_990.json) | [1/2](analizy/kontrola/DU_2017_990.md) | 2026-12-13 01:20 |
| 289 | 2017-04-07 | [DU/2017/993](analizy/DU_2017_993.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2017_993.json) | [1/2](analizy/kontrola/DU_2017_993.md) | 2026-12-13 01:15 |
| 288 | 2017-04-21 | [DU/2017/1051](analizy/DU_2017_1051.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_1051.json) | [2/3](analizy/kontrola/DU_2017_1051.md) | 2026-12-13 01:10 |
| 287 | 2017-04-21 | [DU/2017/1132](analizy/DU_2017_1132.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2017_1132.json) | [1/2](analizy/kontrola/DU_2017_1132.md) | 2026-12-13 01:04 |
| 286 | 2017-05-11 | [DU/2017/1089](analizy/DU_2017_1089.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_1089.json) | [1/3](analizy/kontrola/DU_2017_1089.md) | 2026-12-13 00:54 |
| 285 | 2017-05-25 | [DU/2017/1086](analizy/DU_2017_1086.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_1086.json) | [1/3](analizy/kontrola/DU_2017_1086.md) | 2026-12-13 00:46 |
| 284 | 2017-06-08 | [DU/2017/1473](analizy/DU_2017_1473.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2017_1473.json) | [0/2](analizy/kontrola/DU_2017_1473.md) | 2026-12-13 00:37 |
| 283 | 2017-07-07 | [DU/2017/1491](analizy/DU_2017_1491.md) | 0 | – | – | 2026-12-13 00:31 |
| 282 | 2017-07-07 | [DU/2017/1530](analizy/DU_2017_1530.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_1530.json) | [1/3](analizy/kontrola/DU_2017_1530.md) | 2026-12-13 00:26 |
| 281 | 2017-07-20 | [DU/2017/1529](analizy/DU_2017_1529.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2017_1529.json) | [3/5](analizy/kontrola/DU_2017_1529.md) | 2026-12-13 00:18 |
| 280 | 2017-07-20 | [DU/2017/1566](analizy/DU_2017_1566.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_1566.json) | [3/3](analizy/kontrola/DU_2017_1566.md) | 2026-12-13 00:09 |
| 279 | 2017-09-15 | [DU/2017/1774](analizy/DU_2017_1774.md) | 0 | – | – | 2026-12-13 00:01 |
| 278 | 2017-09-15 | [DU/2017/1909](analizy/DU_2017_1909.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_1909.json) | [2/3](analizy/kontrola/DU_2017_1909.md) | 2026-12-12 23:57 |
| 277 | 2017-09-15 | [DU/2017/2111](analizy/DU_2017_2111.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_2111.json) | [1/3](analizy/kontrola/DU_2017_2111.md) | 2026-12-12 23:51 |
| 276 | 2017-10-12 | [DU/2017/1971](analizy/DU_2017_1971.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_1971.json) | [0/3](analizy/kontrola/DU_2017_1971.md) | 2026-12-12 23:43 |
| 275 | 2017-10-27 | [DU/2017/2184](analizy/DU_2017_2184.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_2184.json) | [0/3](analizy/kontrola/DU_2017_2184.md) | 2026-12-12 23:36 |
| 274 | 2017-10-27 | [DU/2017/2203](analizy/DU_2017_2203.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2017_2203.json) | [1/1](analizy/kontrola/DU_2017_2203.md) | 2026-12-12 23:30 |
| 273 | 2017-10-27 | [DU/2017/2217](analizy/DU_2017_2217.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2017_2217.json) | [2/3](analizy/kontrola/DU_2017_2217.md) | 2026-12-12 23:23 |
| 272 | 2017-11-09 | [DU/2017/2303](analizy/DU_2017_2303.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2017_2303.json) | [2/2](analizy/kontrola/DU_2017_2303.md) | 2026-12-12 23:15 |
| 271 | 2017-11-24 | [DU/2017/2361](analizy/DU_2017_2361.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2017_2361.json) | [2/5](analizy/kontrola/DU_2017_2361.md) | 2026-12-12 23:08 |
| 270 | 2017-12-08 | [DU/2017/2371](analizy/DU_2017_2371.md) | 0 | – | – | 2026-12-12 22:58 |
| 269 | 2017-12-08 | [DU/2017/2383](analizy/DU_2017_2383.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2017_2383.json) | [1/1](analizy/kontrola/DU_2017_2383.md) | 2026-12-12 22:56 |
| 268 | 2017-12-08 | [DU/2018/5](analizy/DU_2018_5.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 3 | [3/3 (100%)](analizy/weryfikacja/DU_2018_5.json) | [1/3](analizy/kontrola/DU_2018_5.md) | 2026-12-12 22:52 |
| 267 | 2017-12-08 | [DU/2018/9](analizy/DU_2018_9.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2018_9.json) | [2/5](analizy/kontrola/DU_2018_9.md) | 2026-12-12 22:44 |
| 266 | 2017-12-08 | [DU/2018/138](analizy/DU_2018_138.md) | 6 | [5/6 (83%)](analizy/weryfikacja/DU_2018_138.json) | [2/6](analizy/kontrola/DU_2018_138.md) | 2026-12-12 22:34 |
| 265 | 2017-12-15 | [DU/2017/2486](analizy/DU_2017_2486.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2017_2486.json) | [3/4](analizy/kontrola/DU_2017_2486.md) | 2026-12-12 22:24 |
| 264 | 2018-01-10 | [DU/2018/305](analizy/DU_2018_305.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2018_305.json) | [3/4](analizy/kontrola/DU_2018_305.md) | 2026-12-12 16:00 |
| 263 | 2018-01-11 | [DU/2018/317](analizy/DU_2018_317.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2018_317.json) | [2/4](analizy/kontrola/DU_2018_317.md) | 2026-12-12 15:53 |
| 262 | 2018-01-26 | [DU/2018/416](analizy/DU_2018_416.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2018_416.json) | [1/2](analizy/kontrola/DU_2018_416.md) | 2026-12-12 15:45 |
| 261 | 2018-01-26 | [DU/2018/729](analizy/DU_2018_729.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2018_729.json) | [3/4](analizy/kontrola/DU_2018_729.md) | 2026-12-12 15:38 |
| 260 | 2018-01-26 | [DU/2018/730](analizy/DU_2018_730.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2018_730.json) | [1/2](analizy/kontrola/DU_2018_730.md) | 2026-12-12 14:29 |
| 259 | 2018-02-08 | [DU/2018/538](analizy/DU_2018_538.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2018_538.json) | [3/4](analizy/kontrola/DU_2018_538.md) | 2026-12-12 14:23 |
| 258 | 2018-02-28 | [DU/2018/770](analizy/DU_2018_770.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2018_770.json) | [1/2](analizy/kontrola/DU_2018_770.md) | 2026-12-12 14:16 |
| 257 | 2018-03-01 | [DU/2018/723](analizy/DU_2018_723.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 4 | [4/4 (100%)](analizy/weryfikacja/DU_2018_723.json) | [1/4](analizy/kontrola/DU_2018_723.md) | 2026-12-12 14:09 |
| 256 | 2018-03-06 | [DU/2018/646](analizy/DU_2018_646.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2018_646.json) | [2/3](analizy/kontrola/DU_2018_646.md) | 2026-12-12 13:59 |
| 255 | 2018-03-06 | [DU/2018/647](analizy/DU_2018_647.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2018_647.json) | [1/4](analizy/kontrola/DU_2018_647.md) | 2026-12-12 13:51 |
| 254 | 2018-03-06 | [DU/2018/648](analizy/DU_2018_648.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 2 | [2/2 (100%)](analizy/weryfikacja/DU_2018_648.json) | [1/2](analizy/kontrola/DU_2018_648.md) | 2026-12-12 13:40 |
| 253 | 2018-03-06 | [DU/2018/649](analizy/DU_2018_649.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2018_649.json) | [2/4](analizy/kontrola/DU_2018_649.md) | 2026-12-12 13:33 |
| 252 | 2018-03-22 | [DU/2018/771](analizy/DU_2018_771.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2018_771.json) | [1/3](analizy/kontrola/DU_2018_771.md) | 2026-12-12 13:24 |
| 251 | 2018-04-12 | [DU/2018/1130](analizy/DU_2018_1130.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2018_1130.json) | [2/2](analizy/kontrola/DU_2018_1130.md) | 2026-12-12 13:17 |
| 250 | 2018-04-12 | [DU/2018/1137](analizy/DU_2018_1137.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2018_1137.json) | [0/3](analizy/kontrola/DU_2018_1137.md) | 2026-12-12 13:11 |
| 249 | 2018-05-09 | [DU/2018/894](analizy/DU_2018_894.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2018_894.json) | [0/4](analizy/kontrola/DU_2018_894.md) | 2026-12-12 13:03 |
| 248 | 2018-05-09 | [DU/2018/932](analizy/DU_2018_932.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_2018_932.json) | [0/1](analizy/kontrola/DU_2018_932.md) | 2026-12-12 12:56 |
| 247 | 2018-05-10 | [DU/2018/1000](analizy/DU_2018_1000.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2018_1000.json) | [1/4](analizy/kontrola/DU_2018_1000.md) | 2026-12-12 12:51 |
| 246 | 2018-05-10 | [DU/2018/1089](analizy/DU_2018_1089.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2018_1089.json) | [2/5](analizy/kontrola/DU_2018_1089.md) | 2026-12-12 12:40 |
| 245 | 2018-05-10 | [DU/2018/1162](analizy/DU_2018_1162.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2018_1162.json) | [1/6](analizy/kontrola/DU_2018_1162.md) | 2026-12-12 12:31 |
| 244 | 2018-06-15 | [DU/2018/1293](analizy/DU_2018_1293.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2018_1293.json) | [3/5](analizy/kontrola/DU_2018_1293.md) | 2026-12-12 12:21 |
| 243 | 2018-06-15 | [DU/2018/1546](analizy/DU_2018_1546.md) | 0 | – | – | 2026-12-12 12:10 |
| 242 | 2018-07-03 | [DU/2018/1669](analizy/DU_2018_1669.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2018_1669.json) | [0/2](analizy/kontrola/DU_2018_1669.md) | 2026-12-12 12:07 |
| 241 | 2018-07-05 | [DU/2018/1432](analizy/DU_2018_1432.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2018_1432.json) | [0/2](analizy/kontrola/DU_2018_1432.md) | 2026-12-12 12:01 |
| 240 | 2018-07-05 | [DU/2018/1480](analizy/DU_2018_1480.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2018_1480.json) | [1/3](analizy/kontrola/DU_2018_1480.md) | 2026-12-12 11:54 |
| 239 | 2018-07-05 | [DU/2018/1560](analizy/DU_2018_1560.md) | 8 | [8/8 (100%)](analizy/weryfikacja/DU_2018_1560.json) | [4/8](analizy/kontrola/DU_2018_1560.md) | 2026-12-12 11:48 |
| 238 | 2018-07-05 | [DU/2018/1629](analizy/DU_2018_1629.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2018_1629.json) | [2/3](analizy/kontrola/DU_2018_1629.md) | 2026-12-12 11:39 |
| 237 | 2018-07-20 | [DU/2018/1668](analizy/DU_2018_1668.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2018_1668.json) | [3/3](analizy/kontrola/DU_2018_1668.md) | 2026-12-12 11:29 |
| 236 | 2018-07-20 | [DU/2018/1716](analizy/DU_2018_1716.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2018_1716.json) | [3/4](analizy/kontrola/DU_2018_1716.md) | 2026-12-12 11:20 |
| 235 | 2018-07-20 | [DU/2018/1735](analizy/DU_2018_1735.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2018_1735.json) | [2/2](analizy/kontrola/DU_2018_1735.md) | 2026-12-12 11:11 |
| 234 | 2018-09-13 | [DU/2018/2024](analizy/DU_2018_2024.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2018_2024.json) | [1/1](analizy/kontrola/DU_2018_2024.md) | 2026-12-12 11:05 |
| 233 | 2018-10-04 | [DU/2018/2073](analizy/DU_2018_2073.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2018_2073.json) | [2/2](analizy/kontrola/DU_2018_2073.md) | 2026-12-12 10:58 |
| 232 | 2018-10-04 | [DU/2018/2215](analizy/DU_2018_2215.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2018_2215.json) | [3/4](analizy/kontrola/DU_2018_2215.md) | 2026-12-12 10:52 |
| 231 | 2018-10-04 | [DU/2018/2227](analizy/DU_2018_2227.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2018_2227.json) | [1/2](analizy/kontrola/DU_2018_2227.md) | 2026-12-12 10:43 |
| 230 | 2018-10-23 | [DU/2018/2161](analizy/DU_2018_2161.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2018_2161.json) | [1/2](analizy/kontrola/DU_2018_2161.md) | 2026-12-12 10:36 |
| 229 | 2018-10-23 | [DU/2018/2192](analizy/DU_2018_2192.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2018_2192.json) | [1/1](analizy/kontrola/DU_2018_2192.md) | 2026-12-12 10:29 |
| 228 | 2018-11-09 | [DU/2018/2191](analizy/DU_2018_2191.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2018_2191.json) | [0/2](analizy/kontrola/DU_2018_2191.md) | 2026-12-12 10:23 |
| 227 | 2018-11-09 | [DU/2018/2212](analizy/DU_2018_2212.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2018_2212.json) | [2/3](analizy/kontrola/DU_2018_2212.md) | 2026-12-12 10:16 |
| 226 | 2018-11-09 | [DU/2018/2270](analizy/DU_2018_2270.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2018_2270.json) | [3/3](analizy/kontrola/DU_2018_2270.md) | 2026-12-12 10:09 |
| 225 | 2018-11-09 | [DU/2019/33](analizy/DU_2019_33.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_33.json) | [2/3](analizy/kontrola/DU_2019_33.md) | 2026-12-12 10:01 |
| 224 | 2018-11-09 | [DU/2019/50](analizy/DU_2019_50.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2019_50.json) | [3/5](analizy/kontrola/DU_2019_50.md) | 2026-12-12 09:54 |
| 223 | 2018-11-22 | [DU/2018/2529](analizy/DU_2018_2529.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2018_2529.json) | [2/3](analizy/kontrola/DU_2018_2529.md) | 2026-12-12 09:46 |
| 222 | 2018-11-22 | [DU/2019/37](analizy/DU_2019_37.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2019_37.json) | [2/2](analizy/kontrola/DU_2019_37.md) | 2026-12-12 09:39 |
| 221 | 2018-11-22 | [DU/2019/53](analizy/DU_2019_53.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_53.json) | [0/3](analizy/kontrola/DU_2019_53.md) | 2026-12-12 09:31 |
| 220 | 2018-11-23 | [DU/2019/29](analizy/DU_2019_29.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2019_29.json) | [0/1](analizy/kontrola/DU_2019_29.md) | 2026-12-12 09:23 |
| 219 | 2018-12-06 | [DU/2019/55](analizy/DU_2019_55.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_55.json) | [1/3](analizy/kontrola/DU_2019_55.md) | 2026-12-12 09:18 |
| 218 | 2018-12-14 | [DU/2019/42](analizy/DU_2019_42.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2019_42.json) | [2/4](analizy/kontrola/DU_2019_42.md) | 2026-12-12 09:08 |
| 217 | 2018-12-14 | [DU/2019/125](analizy/DU_2019_125.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2019_125.json) | [1/4](analizy/kontrola/DU_2019_125.md) | 2026-12-12 09:01 |
| 216 | 2019-01-31 | [DU/2019/303](analizy/DU_2019_303.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2019_303.json) | [2/4](analizy/kontrola/DU_2019_303.md) | 2026-12-12 08:54 |
| 215 | 2019-02-21 | [DU/2019/447](analizy/DU_2019_447.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_447.json) | [2/3](analizy/kontrola/DU_2019_447.md) | 2026-12-12 08:46 |
| 214 | 2019-02-21 | [DU/2019/534](analizy/DU_2019_534.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2019_534.json) | [1/4](analizy/kontrola/DU_2019_534.md) | 2026-12-12 08:36 |
| 213 | 2019-02-22 | [DU/2019/630](analizy/DU_2019_630.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2019_630.json) | [1/2](analizy/kontrola/DU_2019_630.md) | 2026-12-12 08:28 |
| 212 | 2019-03-15 | [DU/2019/620](analizy/DU_2019_620.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_2019_620.json) | [0/1](analizy/kontrola/DU_2019_620.md) | 2026-12-12 08:18 |
| 211 | 2019-03-15 | [DU/2019/621](analizy/DU_2019_621.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2019_621.json) | [0/1](analizy/kontrola/DU_2019_621.md) | 2026-12-12 08:14 |
| 210 | 2019-04-04 | [DU/2019/743](analizy/DU_2019_743.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_2019_743.json) | [0/1](analizy/kontrola/DU_2019_743.md) | 2026-12-12 08:11 |
| 209 | 2019-04-04 | [DU/2019/823](analizy/DU_2019_823.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2019_823.json) | [1/2](analizy/kontrola/DU_2019_823.md) | 2026-12-12 08:06 |
| 208 | 2019-04-04 | [DU/2019/848](analizy/DU_2019_848.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_848.json) | [2/3](analizy/kontrola/DU_2019_848.md) | 2026-12-12 08:00 |
| 207 | 2019-04-04 | [DU/2019/860](analizy/DU_2019_860.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_860.json) | [1/3](analizy/kontrola/DU_2019_860.md) | 2026-12-12 07:54 |
| 206 | 2019-04-12 | [DU/2019/1078](analizy/DU_2019_1078.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2019_1078.json) | [1/2](analizy/kontrola/DU_2019_1078.md) | 2026-12-12 07:45 |
| 205 | 2019-04-26 | [DU/2019/969](analizy/DU_2019_969.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2019_969.json) | [0/2](analizy/kontrola/DU_2019_969.md) | 2026-12-12 07:38 |
| 204 | 2019-05-16 | [DU/2019/1123](analizy/DU_2019_1123.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2019_1123.json) | [3/4](analizy/kontrola/DU_2019_1123.md) | 2026-12-12 07:31 |
| 203 | 2019-06-13 | [DU/2019/1214](analizy/DU_2019_1214.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2019_1214.json) | [1/4](analizy/kontrola/DU_2019_1214.md) | 2026-12-12 07:23 |
| 202 | 2019-06-13 | [DU/2019/1401](analizy/DU_2019_1401.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2019_1401.json) | [1/2](analizy/kontrola/DU_2019_1401.md) | 2026-12-12 07:16 |
| 201 | 2019-07-04 | [DU/2019/1572](analizy/DU_2019_1572.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2019_1572.json) | [2/4](analizy/kontrola/DU_2019_1572.md) | 2026-12-12 07:10 |
| 200 | 2019-07-19 | [DU/2019/1516](analizy/DU_2019_1516.md) | 0 | – | – | 2026-12-12 07:01 |
| 199 | 2019-07-19 | [DU/2019/1532](analizy/DU_2019_1532.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_1532.json) | [3/3](analizy/kontrola/DU_2019_1532.md) | 2026-12-12 06:58 |
| 198 | 2019-07-19 | [DU/2019/1589](analizy/DU_2019_1589.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_1589.json) | [2/3](analizy/kontrola/DU_2019_1589.md) | 2026-12-12 06:51 |
| 197 | 2019-07-19 | [DU/2019/1631](analizy/DU_2019_1631.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2019_1631.json) | [0/2](analizy/kontrola/DU_2019_1631.md) | 2026-12-12 06:43 |
| 196 | 2019-07-19 | [DU/2019/1680](analizy/DU_2019_1680.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_1680.json) | [3/3](analizy/kontrola/DU_2019_1680.md) | 2026-12-12 06:37 |
| 195 | 2019-07-19 | [DU/2019/1696](analizy/DU_2019_1696.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2019_1696.json) | [2/4](analizy/kontrola/DU_2019_1696.md) | 2026-12-12 06:31 |
| 194 | 2019-07-19 | [DU/2019/1818](analizy/DU_2019_1818.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_1818.json) | [2/3](analizy/kontrola/DU_2019_1818.md) | 2026-12-12 06:22 |
| 193 | 2019-07-31 | [DU/2019/1622](analizy/DU_2019_1622.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2019_1622.json) | [1/1](analizy/kontrola/DU_2019_1622.md) | 2026-12-12 06:15 |
| 192 | 2019-07-31 | [DU/2019/1728](analizy/DU_2019_1728.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_2019_1728.json) | [0/1](analizy/kontrola/DU_2019_1728.md) | 2026-12-12 06:08 |
| 191 | 2019-07-31 | [DU/2019/1901](analizy/DU_2019_1901.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2019_1901.json) | [0/2](analizy/kontrola/DU_2019_1901.md) | 2026-12-12 06:03 |
| 190 | 2019-08-09 | [DU/2019/1775](analizy/DU_2019_1775.md) | 0 | – | – | 2026-12-12 05:57 |
| 189 | 2019-08-09 | [DU/2019/1924](analizy/DU_2019_1924.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2019_1924.json) | [2/4](analizy/kontrola/DU_2019_1924.md) | 2026-12-12 05:53 |
| 188 | 2019-08-30 | [DU/2019/1820](analizy/DU_2019_1820.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 4 | [4/4 (100%)](analizy/weryfikacja/DU_2019_1820.json) | [3/4](analizy/kontrola/DU_2019_1820.md) | 2026-12-12 05:43 |
| 187 | 2019-08-30 | [DU/2019/1967](analizy/DU_2019_1967.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_1967.json) | [1/3](analizy/kontrola/DU_2019_1967.md) | 2026-12-12 05:33 |
| 186 | 2019-09-11 | [DU/2019/2019](analizy/DU_2019_2019.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_2019.json) | [1/3](analizy/kontrola/DU_2019_2019.md) | 2026-12-12 05:27 |
| 185 | 2019-09-11 | [DU/2019/2020](analizy/DU_2019_2020.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2019_2020.json) | [0/1](analizy/kontrola/DU_2019_2020.md) | 2026-12-12 05:20 |
| 184 | 2019-09-11 | [DU/2019/2197](analizy/DU_2019_2197.md) | 7 | [6/7 (86%)](analizy/weryfikacja/DU_2019_2197.json) | [3/7](analizy/kontrola/DU_2019_2197.md) | 2026-12-12 05:15 |
| 183 | 2019-10-16 | [DU/2019/2200](analizy/DU_2019_2200.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2019_2200.json) | [2/3](analizy/kontrola/DU_2019_2200.md) | 2026-12-12 05:01 |
| 182 | 2020-01-09 | [DU/2020/321](analizy/DU_2020_321.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2020_321.json) | [1/3](analizy/kontrola/DU_2020_321.md) | 2026-12-12 04:54 |
| 181 | 2020-02-13 | [DU/2020/424](analizy/DU_2020_424.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2020_424.json) | [2/4](analizy/kontrola/DU_2020_424.md) | 2026-12-12 04:46 |
| 180 | 2020-02-13 | [DU/2020/425](analizy/DU_2020_425.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2020_425.json) | [3/4](analizy/kontrola/DU_2020_425.md) | 2026-12-12 04:39 |
| 179 | 2020-03-02 | [DU/2020/374](analizy/DU_2020_374.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2020_374.json) | [2/4](analizy/kontrola/DU_2020_374.md) | 2026-12-12 04:30 |
| 178 | 2020-04-03 | [DU/2020/694](analizy/DU_2020_694.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2020_694.json) | [1/1](analizy/kontrola/DU_2020_694.md) | 2026-12-12 04:21 |
| 177 | 2020-04-16 | [DU/2020/695](analizy/DU_2020_695.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2020_695.json) | [1/3](analizy/kontrola/DU_2020_695.md) | 2026-12-12 04:16 |
| 176 | 2020-06-19 | [DU/2020/1068](analizy/DU_2020_1068.md) | 0 | – | – | 2026-12-12 04:08 |
| 175 | 2020-06-19 | [DU/2020/1086](analizy/DU_2020_1086.md) | 0 | – | – | 2026-12-12 04:04 |
| 174 | 2020-07-15 | [DU/2020/1262](analizy/DU_2020_1262.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2020_1262.json) | [1/2](analizy/kontrola/DU_2020_1262.md) | 2026-12-12 03:59 |
| 173 | 2020-07-15 | [DU/2020/1339](analizy/DU_2020_1339.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2020_1339.json) | [1/3](analizy/kontrola/DU_2020_1339.md) | 2026-12-12 03:53 |
| 172 | 2020-07-16 | [DU/2020/1298](analizy/DU_2020_1298.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2020_1298.json) | [1/4](analizy/kontrola/DU_2020_1298.md) | 2026-12-12 03:45 |
| 171 | 2020-07-16 | [DU/2020/1422](analizy/DU_2020_1422.md) | 0 | – | – | 2026-12-12 03:36 |
| 170 | 2020-08-14 | [DU/2020/1428](analizy/DU_2020_1428.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2020_1428.json) | [1/3](analizy/kontrola/DU_2020_1428.md) | 2026-12-12 03:32 |
| 169 | 2020-08-14 | [DU/2020/1454](analizy/DU_2020_1454.md) | 0 | – | – | 2026-12-12 03:25 |
| 168 | 2020-08-14 | [DU/2020/1610](analizy/DU_2020_1610.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2020_1610.json) | [1/1](analizy/kontrola/DU_2020_1610.md) | 2026-12-12 03:22 |
| 167 | 2020-10-07 | [DU/2020/1875](analizy/DU_2020_1875.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2020_1875.json) | [3/4](analizy/kontrola/DU_2020_1875.md) | 2026-12-12 03:16 |
| 166 | 2020-11-18 | [DU/2020/2320](analizy/DU_2020_2320.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2020_2320.json) | [1/4](analizy/kontrola/DU_2020_2320.md) | 2026-12-12 03:08 |
| 165 | 2020-12-10 | [DU/2021/36](analizy/DU_2021_36.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2021_36.json) | [4/6](analizy/kontrola/DU_2021_36.md) | 2026-12-12 02:58 |
| 164 | 2020-12-10 | [DU/2021/97](analizy/DU_2021_97.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2021_97.json) | [3/5](analizy/kontrola/DU_2021_97.md) | 2026-12-12 02:49 |
| 163 | 2020-12-16 | [DU/2021/223](analizy/DU_2021_223.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2021_223.json) | [1/1](analizy/kontrola/DU_2021_223.md) | 2026-12-12 02:39 |
| 162 | 2020-12-16 | [DU/2021/230](analizy/DU_2021_230.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2021_230.json) | [0/1](analizy/kontrola/DU_2021_230.md) | 2026-12-12 02:33 |
| 161 | 2020-12-17 | [DU/2021/234](analizy/DU_2021_234.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2021_234.json) | [4/6](analizy/kontrola/DU_2021_234.md) | 2026-12-12 02:28 |
| 160 | 2020-12-17 | [DU/2021/255](analizy/DU_2021_255.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2021_255.json) | [0/4](analizy/kontrola/DU_2021_255.md) | 2026-12-12 02:18 |
| 159 | 2021-01-21 | [DU/2021/432](analizy/DU_2021_432.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2021_432.json) | [0/2](analizy/kontrola/DU_2021_432.md) | 2026-12-12 02:10 |
| 158 | 2021-01-21 | [DU/2021/464](analizy/DU_2021_464.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2021_464.json) | [2/6](analizy/kontrola/DU_2021_464.md) | 2026-12-12 02:03 |
| 157 | 2021-05-20 | [DU/2021/1177](analizy/DU_2021_1177.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2021_1177.json) | [2/4](analizy/kontrola/DU_2021_1177.md) | 2026-12-12 01:52 |
| 156 | 2021-07-08 | [DU/2021/1494](analizy/DU_2021_1494.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2021_1494.json) | [2/2](analizy/kontrola/DU_2021_1494.md) | 2026-12-12 01:45 |
| 155 | 2021-07-23 | [DU/2021/1623](analizy/DU_2021_1623.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2021_1623.json) | [1/2](analizy/kontrola/DU_2021_1623.md) | 2026-12-12 01:39 |
| 154 | 2021-08-11 | [DU/2021/1551](analizy/DU_2021_1551.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2021_1551.json) | [2/3](analizy/kontrola/DU_2021_1551.md) | 2026-12-12 01:33 |
| 153 | 2021-08-11 | [DU/2021/1641](analizy/DU_2021_1641.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2021_1641.json) | [0/1](analizy/kontrola/DU_2021_1641.md) | 2026-12-12 01:24 |
| 152 | 2021-08-11 | [DU/2021/1666](analizy/DU_2021_1666.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 6 | [6/6 (100%)](analizy/weryfikacja/DU_2021_1666.json) | [5/6](analizy/kontrola/DU_2021_1666.md) | 2026-12-12 01:16 |
| 151 | 2021-08-11 | [DU/2021/1718](analizy/DU_2021_1718.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2021_1718.json) | [2/4](analizy/kontrola/DU_2021_1718.md) | 2026-12-12 01:05 |
| 150 | 2021-09-29 | [DU/2021/1803](analizy/DU_2021_1803.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2021_1803.json) | [2/2](analizy/kontrola/DU_2021_1803.md) | 2026-12-12 00:56 |
| 149 | 2021-10-01 | [DU/2021/2133](analizy/DU_2021_2133.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2021_2133.json) | [2/5](analizy/kontrola/DU_2021_2133.md) | 2026-12-12 00:48 |
| 148 | 2021-10-29 | [DU/2021/1992](analizy/DU_2021_1992.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2021_1992.json) | [2/2](analizy/kontrola/DU_2021_1992.md) | 2026-12-12 00:39 |
| 147 | 2021-10-29 | [DU/2021/2290](analizy/DU_2021_2290.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2021_2290.json) | [1/1](analizy/kontrola/DU_2021_2290.md) | 2026-12-12 00:33 |
| 146 | 2021-10-29 | [DU/2021/2314](analizy/DU_2021_2314.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2021_2314.json) | [1/1](analizy/kontrola/DU_2021_2314.md) | 2026-12-12 00:29 |
| 145 | 2021-11-17 | [DU/2021/2262](analizy/DU_2021_2262.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2021_2262.json) | [1/2](analizy/kontrola/DU_2021_2262.md) | 2026-12-12 00:22 |
| 144 | 2021-12-02 | [DU/2021/2333](analizy/DU_2021_2333.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2021_2333.json) | [0/3](analizy/kontrola/DU_2021_2333.md) | 2026-12-12 00:14 |
| 143 | 2021-12-02 | [DU/2021/2389](analizy/DU_2021_2389.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2021_2389.json) | [1/1](analizy/kontrola/DU_2021_2389.md) | 2026-12-12 00:07 |
| 142 | 2021-12-02 | [DU/2022/24](analizy/DU_2022_24.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2022_24.json) | [3/3](analizy/kontrola/DU_2022_24.md) | 2026-12-11 23:59 |
| 141 | 2021-12-17 | [DU/2021/2430](analizy/DU_2021_2430.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2021_2430.json) | [0/1](analizy/kontrola/DU_2021_2430.md) | 2026-12-11 23:51 |
| 140 | 2021-12-17 | [DU/2021/2448](analizy/DU_2021_2448.md) | 1 | [0/1 (0%)](analizy/weryfikacja/DU_2021_2448.json) | [0/1](analizy/kontrola/DU_2021_2448.md) | 2026-12-11 23:46 |
| 139 | 2021-12-17 | [DU/2021/2490](analizy/DU_2021_2490.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 5 | [5/5 (100%)](analizy/weryfikacja/DU_2021_2490.json) | [3/5](analizy/kontrola/DU_2021_2490.md) | 2026-12-11 23:41 |
| 138 | 2021-12-17 | [DU/2022/1](analizy/DU_2022_1.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2022_1.json) | [2/3](analizy/kontrola/DU_2022_1.md) | 2026-12-11 23:32 |
| 137 | 2022-01-26 | [DU/2022/202](analizy/DU_2022_202.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2022_202.json) | [2/2](analizy/kontrola/DU_2022_202.md) | 2026-12-11 23:24 |
| 136 | 2022-01-27 | [DU/2022/350](analizy/DU_2022_350.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2022_350.json) | [2/4](analizy/kontrola/DU_2022_350.md) | 2026-12-11 23:17 |
| 135 | 2022-02-24 | [DU/2022/501](analizy/DU_2022_501.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2022_501.json) | [2/2](analizy/kontrola/DU_2022_501.md) | 2026-12-11 23:08 |
| 134 | 2022-02-24 | [DU/2022/857](analizy/DU_2022_857.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2022_857.json) | [2/3](analizy/kontrola/DU_2022_857.md) | 2026-12-11 23:02 |
| 133 | 2022-03-11 | [DU/2022/655](analizy/DU_2022_655.md) | 7 | [7/7 (100%)](analizy/weryfikacja/DU_2022_655.json) | [2/7](analizy/kontrola/DU_2022_655.md) | 2026-12-11 22:56 |
| 132 | 2022-03-12 | [DU/2022/583](analizy/DU_2022_583.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 3 | [2/3 (67%)](analizy/weryfikacja/DU_2022_583.json) | [2/3](analizy/kontrola/DU_2022_583.md) | 2026-12-11 22:46 |
| 131 | 2022-03-23 | [DU/2022/684](analizy/DU_2022_684.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2022_684.json) | [0/2](analizy/kontrola/DU_2022_684.md) | 2026-12-11 22:39 |
| 130 | 2022-04-07 | [DU/2022/847](analizy/DU_2022_847.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2022_847.json) | [2/2](analizy/kontrola/DU_2022_847.md) | 2026-12-11 22:34 |
| 129 | 2022-04-07 | [DU/2022/974](analizy/DU_2022_974.md) | 5 | [4/5 (80%)](analizy/weryfikacja/DU_2022_974.json) | [2/5](analizy/kontrola/DU_2022_974.md) | 2026-12-11 22:29 |
| 128 | 2022-04-13 | [DU/2022/835](analizy/DU_2022_835.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2022_835.json) | [2/4](analizy/kontrola/DU_2022_835.md) | 2026-12-11 22:19 |
| 127 | 2022-04-28 | [DU/2022/1079](analizy/DU_2022_1079.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2022_1079.json) | [1/4](analizy/kontrola/DU_2022_1079.md) | 2026-12-11 22:12 |
| 126 | 2022-04-28 | [DU/2022/1459](analizy/DU_2022_1459.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2022_1459.json) | [3/5](analizy/kontrola/DU_2022_1459.md) | 2026-12-11 22:04 |
| 125 | 2022-05-12 | [DU/2022/1095](analizy/DU_2022_1095.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2022_1095.json) | [2/4](analizy/kontrola/DU_2022_1095.md) | 2026-12-11 21:54 |
| 124 | 2022-05-12 | [DU/2022/1250](analizy/DU_2022_1250.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2022_1250.json) | [2/3](analizy/kontrola/DU_2022_1250.md) | 2026-12-11 21:41 |
| 123 | 2022-05-26 | [DU/2022/1358](analizy/DU_2022_1358.md) | 0 | – | – | 2026-12-11 21:30 |
| 122 | 2022-06-09 | [DU/2022/1700](analizy/DU_2022_1700.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2022_1700.json) | [2/3](analizy/kontrola/DU_2022_1700.md) | 2026-12-11 21:23 |
| 121 | 2022-06-23 | [DU/2022/1370](analizy/DU_2022_1370.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2022_1370.json) | [3/4](analizy/kontrola/DU_2022_1370.md) | 2026-12-11 21:12 |
| 120 | 2022-06-23 | [DU/2022/1477](analizy/DU_2022_1477.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2022_1477.json) | [0/1](analizy/kontrola/DU_2022_1477.md) | 2026-12-11 21:03 |
| 119 | 2022-07-07 | [DU/2022/1488](analizy/DU_2022_1488.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2022_1488.json) | [2/4](analizy/kontrola/DU_2022_1488.md) | 2026-12-11 20:57 |
| 118 | 2022-07-22 | [DU/2022/1846](analizy/DU_2022_1846.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2022_1846.json) | [1/1](analizy/kontrola/DU_2022_1846.md) | 2026-12-11 20:46 |
| 117 | 2022-08-05 | [DU/2022/1692](analizy/DU_2022_1692.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2022_1692.json) | [0/1](analizy/kontrola/DU_2022_1692.md) | 2026-12-11 20:22 |
| 116 | 2022-08-05 | [DU/2022/1715](analizy/DU_2022_1715.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2022_1715.json) | [3/4](analizy/kontrola/DU_2022_1715.md) | 2026-12-11 20:09 |
| 115 | 2022-08-05 | [DU/2022/1812](analizy/DU_2022_1812.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2022_1812.json) | [1/2](analizy/kontrola/DU_2022_1812.md) | 2026-12-11 19:54 |
| 114 | 2022-09-02 | [DU/2022/2014](analizy/DU_2022_2014.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2022_2014.json) | [0/3](analizy/kontrola/DU_2022_2014.md) | 2026-12-11 17:06 |
| 113 | 2022-09-15 | [DU/2022/1967](analizy/DU_2022_1967.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2022_1967.json) | [1/2](analizy/kontrola/DU_2022_1967.md) | 2026-12-11 16:52 |
| 112 | 2022-09-15 | [DU/2022/2280](analizy/DU_2022_2280.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2022_2280.json) | [3/6](analizy/kontrola/DU_2022_2280.md) | 2026-12-11 16:37 |
| 111 | 2022-09-29 | [DU/2022/2088](analizy/DU_2022_2088.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2022_2088.json) | [0/1](analizy/kontrola/DU_2022_2088.md) | 2026-12-11 16:21 |
| 110 | 2022-09-29 | [DU/2022/2418](analizy/DU_2022_2418.md) | 0 | – | – | 2026-12-11 16:02 |
| 109 | 2022-10-07 | [DU/2022/2127](analizy/DU_2022_2127.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2022_2127.json) | [0/3](analizy/kontrola/DU_2022_2127.md) | 2026-12-11 15:54 |
| 108 | 2022-10-07 | [DU/2022/2417](analizy/DU_2022_2417.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2022_2417.json) | [1/2](analizy/kontrola/DU_2022_2417.md) | 2026-12-11 15:36 |
| 107 | 2022-10-07 | [DU/2022/2463](analizy/DU_2022_2463.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2022_2463.json) | [1/3](analizy/kontrola/DU_2022_2463.md) | 2026-12-11 15:22 |
| 106 | 2022-10-27 | [DU/2022/2236](analizy/DU_2022_2236.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2022_2236.json) | [1/2](analizy/kontrola/DU_2022_2236.md) | 2026-12-11 15:07 |
| 105 | 2022-10-27 | [DU/2022/2243](analizy/DU_2022_2243.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2022_2243.json) | [1/5](analizy/kontrola/DU_2022_2243.md) | 2026-12-11 14:52 |
| 104 | 2022-11-04 | [DU/2022/2375](analizy/DU_2022_2375.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2022_2375.json) | [1/3](analizy/kontrola/DU_2022_2375.md) | 2026-12-11 14:37 |
| 103 | 2022-11-04 | [DU/2022/2727](analizy/DU_2022_2727.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 2 | [2/2 (100%)](analizy/weryfikacja/DU_2022_2727.json) | [2/2](analizy/kontrola/DU_2022_2727.md) | 2026-12-11 14:22 |
| 102 | 2022-11-04 | [DU/2023/28](analizy/DU_2023_28.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2023_28.json) | [0/2](analizy/kontrola/DU_2023_28.md) | 2026-12-11 14:08 |
| 101 | 2022-11-16 | [DU/2022/2754](analizy/DU_2022_2754.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2022_2754.json) | [3/4](analizy/kontrola/DU_2022_2754.md) | 2026-12-11 13:52 |
| 100 | 2022-12-01 | [DU/2022/2698](analizy/DU_2022_2698.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2022_2698.json) | [1/1](analizy/kontrola/DU_2022_2698.md) | 2026-12-11 13:35 |
| 99 | 2022-12-01 | [DU/2022/2705](analizy/DU_2022_2705.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2022_2705.json) | [3/4](analizy/kontrola/DU_2022_2705.md) | 2026-12-11 13:22 |
| 98 | 2022-12-01 | [DU/2023/180](analizy/DU_2023_180.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2023_180.json) | [1/2](analizy/kontrola/DU_2023_180.md) | 2026-12-11 13:06 |
| 97 | 2022-12-15 | [DU/2022/2687](analizy/DU_2022_2687.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2022_2687.json) | [1/3](analizy/kontrola/DU_2022_2687.md) | 2026-12-11 12:52 |
| 96 | 2022-12-15 | [DU/2022/2731](analizy/DU_2022_2731.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2022_2731.json) | [1/2](analizy/kontrola/DU_2022_2731.md) | 2026-12-11 12:36 |
| 95 | 2023-01-13 | [DU/2023/203](analizy/DU_2023_203.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2023_203.json) | [2/3](analizy/kontrola/DU_2023_203.md) | 2026-12-11 12:21 |
| 94 | 2023-01-26 | [DU/2023/326](analizy/DU_2023_326.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2023_326.json) | [4/4](analizy/kontrola/DU_2023_326.md) | 2026-12-11 12:09 |
| 93 | 2023-01-26 | [DU/2023/332](analizy/DU_2023_332.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2023_332.json) | [2/3](analizy/kontrola/DU_2023_332.md) | 2026-12-11 11:51 |
| 92 | 2023-02-08 | [DU/2023/412](analizy/DU_2023_412.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2023_412.json) | [2/3](analizy/kontrola/DU_2023_412.md) | 2026-12-11 11:38 |
| 91 | 2023-02-08 | [DU/2023/658](analizy/DU_2023_658.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2023_658.json) | [3/3](analizy/kontrola/DU_2023_658.md) | 2026-12-11 11:23 |
| 90 | 2023-03-09 | [DU/2023/588](analizy/DU_2023_588.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2023_588.json) | [2/5](analizy/kontrola/DU_2023_588.md) | 2026-12-11 11:09 |
| 89 | 2023-03-09 | [DU/2023/605](analizy/DU_2023_605.md) | 7 | [7/7 (100%)](analizy/weryfikacja/DU_2023_605.json) | [4/7](analizy/kontrola/DU_2023_605.md) | 2026-12-11 10:55 |
| 88 | 2023-03-09 | [DU/2023/650](analizy/DU_2023_650.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 5 | [5/5 (100%)](analizy/weryfikacja/DU_2023_650.json) | [4/5](analizy/kontrola/DU_2023_650.md) | 2026-12-11 10:37 |
| 87 | 2023-04-14 | [DU/2023/839](analizy/DU_2023_839.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2023_839.json) | [0/1](analizy/kontrola/DU_2023_839.md) | 2026-12-11 10:18 |
| 86 | 2023-04-14 | [DU/2023/919](analizy/DU_2023_919.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2023_919.json) | [2/3](analizy/kontrola/DU_2023_919.md) | 2026-12-11 10:07 |
| 85 | 2023-04-14 | [DU/2023/1030](analizy/DU_2023_1030.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 6 | [6/6 (100%)](analizy/weryfikacja/DU_2023_1030.json) | [5/6](analizy/kontrola/DU_2023_1030.md) | 2026-12-11 09:54 |
| 84 | 2023-04-14 | [DU/2023/1113](analizy/DU_2023_1113.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2023_1113.json) | [3/5](analizy/kontrola/DU_2023_1113.md) | 2026-12-11 09:38 |
| 83 | 2023-04-14 | [DU/2023/1285](analizy/DU_2023_1285.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2023_1285.json) | [2/4](analizy/kontrola/DU_2023_1285.md) | 2026-12-11 09:22 |
| 82 | 2023-05-09 | [DU/2023/1130](analizy/DU_2023_1130.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2023_1130.json) | [1/4](analizy/kontrola/DU_2023_1130.md) | 2026-12-11 09:08 |
| 81 | 2023-05-26 | [DU/2023/1073](analizy/DU_2023_1073.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2023_1073.json) | [2/2](analizy/kontrola/DU_2023_1073.md) | 2026-12-11 08:50 |
| 80 | 2023-05-26 | [DU/2023/1114](analizy/DU_2023_1114.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2023_1114.json) | [3/4](analizy/kontrola/DU_2023_1114.md) | 2026-12-11 08:38 |
| 79 | 2023-05-26 | [DU/2023/1234](analizy/DU_2023_1234.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2023_1234.json) | [2/3](analizy/kontrola/DU_2023_1234.md) | 2026-12-11 08:21 |
| 78 | 2023-05-26 | [DU/2023/1273](analizy/DU_2023_1273.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2023_1273.json) | [2/4](analizy/kontrola/DU_2023_1273.md) | 2026-12-11 08:09 |
| 77 | 2023-05-26 | [DU/2023/1407](analizy/DU_2023_1407.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2023_1407.json) | [2/2](analizy/kontrola/DU_2023_1407.md) | 2026-12-11 07:51 |
| 76 | 2023-05-26 | [DU/2023/1784](analizy/DU_2023_1784.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2023_1784.json) | [3/4](analizy/kontrola/DU_2023_1784.md) | 2026-12-11 07:38 |
| 75 | 2023-06-16 | [DU/2023/1692](analizy/DU_2023_1692.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2023_1692.json) | [3/4](analizy/kontrola/DU_2023_1692.md) | 2026-12-11 07:23 |
| 74 | 2023-06-16 | [DU/2023/1719](analizy/DU_2023_1719.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2023_1719.json) | [2/5](analizy/kontrola/DU_2023_1719.md) | 2026-12-11 07:09 |
| 73 | 2023-07-07 | [DU/2023/1369](analizy/DU_2023_1369.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2023_1369.json) | [1/1](analizy/kontrola/DU_2023_1369.md) | 2026-12-11 06:50 |
| 72 | 2023-07-07 | [DU/2023/1429](analizy/DU_2023_1429.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2023_1429.json) | [3/5](analizy/kontrola/DU_2023_1429.md) | 2026-12-11 06:40 |
| 71 | 2023-07-07 | [DU/2023/1501](analizy/DU_2023_1501.md) | 5 | [4/5 (80%)](analizy/weryfikacja/DU_2023_1501.json) | [3/5](analizy/kontrola/DU_2023_1501.md) | 2026-12-11 06:25 |
| 70 | 2023-07-07 | [DU/2023/1843](analizy/DU_2023_1843.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2023_1843.json) | [3/3](analizy/kontrola/DU_2023_1843.md) | 2026-12-11 06:08 |
| 69 | 2023-07-07 | [DU/2023/1906](analizy/DU_2023_1906.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2023_1906.json) | [3/4](analizy/kontrola/DU_2023_1906.md) | 2026-12-11 05:52 |
| 68 | 2023-07-13 | [DU/2023/1537](analizy/DU_2023_1537.md) | 0 | – | – | 2026-12-11 05:30 |
| 67 | 2023-07-13 | [DU/2023/1597](analizy/DU_2023_1597.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2023_1597.json) | [2/2](analizy/kontrola/DU_2023_1597.md) | 2026-12-11 05:22 |
| 66 | 2023-07-13 | [DU/2023/1722](analizy/DU_2023_1722.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2023_1722.json) | [2/2](analizy/kontrola/DU_2023_1722.md) | 2026-12-11 05:08 |
| 65 | 2023-07-13 | [DU/2023/1963](analizy/DU_2023_1963.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2023_1963.json) | [2/2](analizy/kontrola/DU_2023_1963.md) | 2026-12-11 04:53 |
| 64 | 2023-07-28 | [DU/2023/1523](analizy/DU_2023_1523.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2023_1523.json) | [3/3](analizy/kontrola/DU_2023_1523.md) | 2026-12-11 04:36 |
| 63 | 2023-07-28 | [DU/2023/1703](analizy/DU_2023_1703.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2023_1703.json) | [2/5](analizy/kontrola/DU_2023_1703.md) | 2026-12-11 04:23 |
| 62 | 2023-08-17 | [DU/2023/1737](analizy/DU_2023_1737.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2023_1737.json) | [2/2](analizy/kontrola/DU_2023_1737.md) | 2026-12-11 04:06 |
| 61 | 2023-08-17 | [DU/2023/1831](analizy/DU_2023_1831.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2023_1831.json) | [1/3](analizy/kontrola/DU_2023_1831.md) | 2026-12-11 03:52 |
| 60 | 2023-08-17 | [DU/2023/1972](analizy/DU_2023_1972.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 4 | [3/4 (75%)](analizy/weryfikacja/DU_2023_1972.json) | [1/4](analizy/kontrola/DU_2023_1972.md) | 2026-12-11 03:39 |
| 59 | 2023-12-19 | [DU/2023/2768](analizy/DU_2023_2768.md) | 0 | – | – | 2026-12-11 03:16 |
| 58 | 2024-01-16 | [DU/2024/123](analizy/DU_2024_123.md) | 0 | – | – | 2026-12-11 03:04 |
| 57 | 2024-04-26 | [DU/2024/731](analizy/DU_2024_731.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2024_731.json) | [2/4](analizy/kontrola/DU_2024_731.md) | 2026-12-11 02:56 |
| 56 | 2024-05-15 | [DU/2024/858](analizy/DU_2024_858.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2024_858.json) | [3/4](analizy/kontrola/DU_2024_858.md) | 2026-12-11 02:37 |
| 55 | 2024-05-23 | [DU/2024/859](analizy/DU_2024_859.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2024_859.json) | [2/3](analizy/kontrola/DU_2024_859.md) | 2026-12-11 02:24 |
| 54 | 2024-06-14 | [DU/2024/928](analizy/DU_2024_928.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2024_928.json) | [3/4](analizy/kontrola/DU_2024_928.md) | 2026-12-11 02:10 |
| 53 | 2024-07-12 | [DU/2024/1221](analizy/DU_2024_1221.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2024_1221.json) | [2/4](analizy/kontrola/DU_2024_1221.md) | 2026-12-11 01:54 |
| 52 | 2024-07-12 | [DU/2024/1222](analizy/DU_2024_1222.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2024_1222.json) | [0/2](analizy/kontrola/DU_2024_1222.md) | 2026-12-11 01:36 |
| 51 | 2024-10-01 | [DU/2024/1572](analizy/DU_2024_1572.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2024_1572.json) | [3/4](analizy/kontrola/DU_2024_1572.md) | 2026-12-11 01:25 |
| 50 | 2024-10-18 | [DU/2024/1674](analizy/DU_2024_1674.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2024_1674.json) | [1/1](analizy/kontrola/DU_2024_1674.md) | 2026-12-11 01:09 |
| 49 | 2024-10-18 | [DU/2024/1688](analizy/DU_2024_1688.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2024_1688.json) | [1/4](analizy/kontrola/DU_2024_1688.md) | 2026-12-11 00:53 |
| 48 | 2024-11-06 | [DU/2024/1685](analizy/DU_2024_1685.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2024_1685.json) | [2/2](analizy/kontrola/DU_2024_1685.md) | 2026-12-11 00:37 |
| 47 | 2024-11-19 | [DU/2024/1823](analizy/DU_2024_1823.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2024_1823.json) | [1/1](analizy/kontrola/DU_2024_1823.md) | 2026-12-11 00:19 |
| 46 | 2024-11-21 | [DU/2024/1925](analizy/DU_2024_1925.md) | 0 | – | – | 2026-12-11 00:05 |
| 45 | 2024-11-27 | [DU/2024/1826](analizy/DU_2024_1826.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2024_1826.json) | [1/1](analizy/kontrola/DU_2024_1826.md) | 2026-12-10 23:48 |
| 44 | 2024-12-05 | [DU/2024/1907](analizy/DU_2024_1907.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2024_1907.json) | [3/6](analizy/kontrola/DU_2024_1907.md) | 2026-12-10 23:43 |
| 43 | 2024-12-20 | [DU/2025/39](analizy/DU_2025_39.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2025_39.json) | [3/4](analizy/kontrola/DU_2025_39.md) | 2026-12-10 22:33 |
| 42 | 2024-12-20 | [DU/2025/146](analizy/DU_2025_146.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2025_146.json) | [3/6](analizy/kontrola/DU_2025_146.md) | 2026-12-10 22:09 |
| 41 | 2025-01-09 | [DU/2025/165](analizy/DU_2025_165.md) | 0 | – | – | 2026-12-10 21:45 |
| 40 | 2025-03-07 | [DU/2025/368](analizy/DU_2025_368.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2025_368.json) | [0/2](analizy/kontrola/DU_2025_368.md) | 2026-12-10 21:29 |
| 39 | 2025-03-20 | [DU/2025/620](analizy/DU_2025_620.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2025_620.json) | [3/3](analizy/kontrola/DU_2025_620.md) | 2026-12-10 21:08 |
| 38 | 2025-03-20 | [DU/2025/621](analizy/DU_2025_621.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2025_621.json) | [3/4](analizy/kontrola/DU_2025_621.md) | 2026-12-10 21:00 |
| 37 | 2025-06-04 | [DU/2025/779](analizy/DU_2025_779.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 4 | [4/4 (100%)](analizy/weryfikacja/DU_2025_779.json) | [4/4](analizy/kontrola/DU_2025_779.md) | 2026-12-10 17:55 |
| 36 | 2025-06-04 | [DU/2025/891](analizy/DU_2025_891.md) | 0 | – | – | 2026-12-10 14:42 |
| 35 | 2025-06-25 | [DU/2025/1017](analizy/DU_2025_1017.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2025_1017.json) | [4/5](analizy/kontrola/DU_2025_1017.md) | 2026-12-10 13:40 |
| 34 | 2025-07-25 | [DU/2025/1080](analizy/DU_2025_1080.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2025_1080.json) | [2/3](analizy/kontrola/DU_2025_1080.md) | 2026-12-10 12:30 |
| 33 | 2025-07-25 | [DU/2025/1088](analizy/DU_2025_1088.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2025_1088.json) | [0/2](analizy/kontrola/DU_2025_1088.md) | 2026-12-10 11:23 |
| 32 | 2025-07-25 | [DU/2025/1187](analizy/DU_2025_1187.md) | 2 | [1/2 (50%)](analizy/weryfikacja/DU_2025_1187.json) | [0/2](analizy/kontrola/DU_2025_1187.md) | 2026-12-10 10:17 |
| 31 | 2025-08-05 | [DU/2025/1169](analizy/DU_2025_1169.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2025_1169.json) | [1/2](analizy/kontrola/DU_2025_1169.md) | 2026-12-10 09:11 |
| 30 | 2025-08-05 | [DU/2025/1235](analizy/DU_2025_1235.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2025_1235.json) | [3/3](analizy/kontrola/DU_2025_1235.md) | 2026-12-10 08:04 |
| 29 | 2025-09-12 | [DU/2025/1302](analizy/DU_2025_1302.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2025_1302.json) | [2/3](analizy/kontrola/DU_2025_1302.md) | 2026-12-10 06:57 |
| 28 | 2025-09-26 | [DU/2025/1540](analizy/DU_2025_1540.md) | ![wysoka: 1](https://img.shields.io/badge/wysoka-1-e05d44?style=flat-square) 5 | [5/5 (100%)](analizy/weryfikacja/DU_2025_1540.json) | [2/5](analizy/kontrola/DU_2025_1540.md) | 2026-12-10 05:48 |
| 27 | 2025-11-05 | [DU/2025/1661](analizy/DU_2025_1661.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2025_1661.json) | [3/3](analizy/kontrola/DU_2025_1661.md) | 2026-12-10 04:40 |
| 26 | 2025-11-07 | [DU/2025/1826](analizy/DU_2025_1826.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2025_1826.json) | [3/4](analizy/kontrola/DU_2025_1826.md) | 2026-12-10 03:33 |
| 25 | 2025-11-07 | [DU/2025/1840](analizy/DU_2025_1840.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2025_1840.json) | [1/1](analizy/kontrola/DU_2025_1840.md) | 2026-12-10 02:25 |
| 24 | 2025-11-21 | [DU/2025/1795](analizy/DU_2025_1795.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2025_1795.json) | [2/3](analizy/kontrola/DU_2025_1795.md) | 2026-12-10 01:20 |
| 23 | 2025-11-21 | [DU/2025/1810](analizy/DU_2025_1810.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2025_1810.json) | [0/1](analizy/kontrola/DU_2025_1810.md) | 2026-12-10 00:10 |
| 22 | 2025-12-04 | [DU/2025/1846](analizy/DU_2025_1846.md) | 3 | [2/3 (67%)](analizy/weryfikacja/DU_2025_1846.json) | [3/3](analizy/kontrola/DU_2025_1846.md) | 2026-12-09 23:05 |
| 21 | 2026-01-09 | [DU/2026/62](analizy/DU_2026_62.md) | 0 | – | – | 2026-12-09 21:56 |
| 20 | 2026-01-23 | [DU/2026/179](analizy/DU_2026_179.md) | 0 | – | – | 2026-12-09 20:50 |
| 19 | 2026-01-23 | [DU/2026/187](analizy/DU_2026_187.md) | 6 | [6/6 (100%)](analizy/weryfikacja/DU_2026_187.json) | [4/6](analizy/kontrola/DU_2026_187.md) | 2026-12-09 19:50 |
| 18 | 2026-01-23 | [DU/2026/203](analizy/DU_2026_203.md) | 5 | [4/5 (80%)](analizy/weryfikacja/DU_2026_203.json) | [4/5](analizy/kontrola/DU_2026_203.md) | 2026-12-09 18:37 |
| 17 | 2026-02-13 | [DU/2026/465](analizy/DU_2026_465.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2026_465.json) | [3/4](analizy/kontrola/DU_2026_465.md) | 2026-12-09 17:29 |
| 16 | 2026-02-27 | [DU/2026/451](analizy/DU_2026_451.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2026_451.json) | [2/4](analizy/kontrola/DU_2026_451.md) | 2026-12-09 16:22 |
| 15 | 2026-03-13 | [DU/2026/435](analizy/DU_2026_435.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2026_435.json) | [2/2](analizy/kontrola/DU_2026_435.md) | 2026-12-09 15:13 |
| 14 | 2026-03-27 | [DU/2026/548](analizy/DU_2026_548.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2026_548.json) | [1/3](analizy/kontrola/DU_2026_548.md) | 2026-12-09 14:07 |
| 13 | 2026-05-15 | [DU/2026/755](analizy/DU_2026_755.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2026_755.json) | [2/4](analizy/kontrola/DU_2026_755.md) | 2026-12-09 13:00 |
| 12 | 2026-05-15 | [DU/2026/760](analizy/DU_2026_760.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2026_760.json) | [2/5](analizy/kontrola/DU_2026_760.md) | 2026-12-09 11:51 |
| 11 | 2026-05-29 | [DU/2026/821](analizy/DU_2026_821.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2026_821.json) | [1/3](analizy/kontrola/DU_2026_821.md) | 2026-12-09 10:43 |
| 10 | 2026-05-29 | [DU/2026/830](analizy/DU_2026_830.md) | 1 | [1/1 (100%)](analizy/weryfikacja/DU_2026_830.json) | [1/1](analizy/kontrola/DU_2026_830.md) | 2026-12-09 09:31 |
| 9 | 2026-05-29 | [DU/2026/971](analizy/DU_2026_971.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2026_971.json) | [2/3](analizy/kontrola/DU_2026_971.md) | 2026-12-09 08:22 |
| 8 | 2026-05-29 | [DU/2026/985](analizy/DU_2026_985.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2026_985.json) | [1/2](analizy/kontrola/DU_2026_985.md) | 2026-12-09 07:15 |
| 7 | 2026-06-11 | [DU/2026/912](analizy/DU_2026_912.md) | 4 | [4/4 (100%)](analizy/weryfikacja/DU_2026_912.json) | [3/4](analizy/kontrola/DU_2026_912.md) | 2026-12-09 06:06 |
| 6 | 2026-06-11 | [DU/2026/986](analizy/DU_2026_986.md) | 2 | [2/2 (100%)](analizy/weryfikacja/DU_2026_986.json) | [2/2](analizy/kontrola/DU_2026_986.md) | 2026-12-09 04:56 |
| 5 | 2026-07-03 | [DU/2026/1003](analizy/DU_2026_1003.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2026_1003.json) | [4/5](analizy/kontrola/DU_2026_1003.md) | 2026-12-09 03:48 |
| 4 | 2026-07-03 | [DU/2026/1098](analizy/DU_2026_1098.md) | 4 | [3/4 (75%)](analizy/weryfikacja/DU_2026_1098.json) | [1/4](analizy/kontrola/DU_2026_1098.md) | 2026-12-09 02:36 |
| 3 | 2026-09-18 | [DU/2026/1287](analizy/DU_2026_1287.md) | 3 | [3/3 (100%)](analizy/weryfikacja/DU_2026_1287.json) | [1/3](analizy/kontrola/DU_2026_1287.md) | 2026-12-09 01:24 |
| 2 | 2026-09-18 | [DU/2026/1343](analizy/DU_2026_1343.md) | 5 | [4/5 (80%)](analizy/weryfikacja/DU_2026_1343.json) | [3/5](analizy/kontrola/DU_2026_1343.md) | 2026-12-09 00:17 |
| 1 | 2018-07-20 | [DU/2018/1540](analizy/DU_2018_1540-2026-12-08.md) | 5 | [5/5 (100%)](analizy/weryfikacja/DU_2018_1540.json) | [4/5](analizy/kontrola/DU_2018_1540.md) | 2026-12-08 |

<!-- analizy:end -->

## Co znalazła pogłębiona kontrola?

**1474 z 2990 problemów (49%) warto rozpatrzyć, w 772 ustawach.** To wynik kontroli końcowej ([S018](specs/S018-kontrola-koncowa.md)) z 2026-12-22. Objęła wszystkie problemy z analizy, w 986 ustawach.

| Decyzja | Problemy | Udział | Co oznacza |
| --- | ---: | ---: | --- |
| **rozpatrzyć** | **1474** | 49% | problem zasadny, waga wysoka (50) albo średnia (1424) |
| drobna | 1381 | 46% | problem zasadny, ale małej wagi; do poprawienia przy okazji |
| odrzucić | 76 | 3% | problem pozorny albo zamknięty innym przepisem |
| sprawdzić | 59 | 2% | wynik zależy od aktu lub orzeczenia spoza korpusu |

**Ocena wagi się zmieniła.** Z 42 problemów, którym analiza dała wagę wysoką, utrzymało ją 16. Kolejne 34 kontrola podniosła ze średniej do wysokiej.

**Przykłady problemów o wadze wysokiej:**

- [Rejestr sprawców przestępstw na tle seksualnym](analizy/kontrola/DU_2016_862.md): dla części wpisanych nieletnich, wobec których środek wychowawczy ustał z mocy prawa, ustawa nie podaje terminu usunięcia danych, więc zostają w rejestrze do śmierci.
- [Status sędziów Trybunału Konstytucyjnego](analizy/kontrola/DU_2016_2073.md): ustawa nie mówi, co dalej, gdy ślubowanie sędziego nie zostanie odebrane.
- [Choroby zakaźne](analizy/kontrola/DU_2008_1570.md): lekarz może zatrzymać osobę w szpitalu lub izolacji bez jej zgody i bez decyzji, a ustawa nie wskazuje sądu, który to zbada.
- [Trybunał Stanu](analizy/kontrola/DU_1982_84.md): po wyroku TK ustawa nie określa większości, jaką Sejm pociąga do odpowiedzialności Prezesa NBP.

**Przykłady problemów odrzuconych:**

- [Świadczenia z ubezpieczenia społecznego](analizy/kontrola/DU_1999_636.md), Z2: rzekomy brak organu odwoławczego zamyka ustawa o systemie ubezpieczeń społecznych (art. 66 ust. 5).
- [Zapasy ropy i gazu](analizy/kontrola/DU_2007_343.md), Z2: właściwy organ Policji wskazuje ustawa o Policji (art. 6a).

**Kto oceniał.** Każdą ustawę ocenił jeden model:

| Model | Ustawy | Problemy | Rozpatrzyć |
| --- | ---: | ---: | ---: |
| Claude Opus 5.6 | 540 | 1778 | 803 (45%) |
| Mistral Large 4 | 429 | 1144 | 628 (55%) |
| GPT-6.3 Astra | 17 | 68 | 43 (63%) |

**Jak czytać te liczby:**

- Przy 2880 z 2990 decyzji (96%) wszystkie cytaty zgadzają się z tekstem ustaw; sprawdza to skrypt.
- Modele nie są jednakowo surowe. Na tych samych ustawach GPT i Mistral częściej niż Claude wybierały „rozpatrzyć”, więc lista 1474 problemów może być za długa.
- Kontrola nie obejmuje orzecznictwa ani rozporządzeń. Część problemów mogły już rozstrzygnąć sądy; ma to sprawdzić [S019](specs/S019-orzecznictwo-SN-NSA-TK.md).
- To ocena AI, niesprawdzona przez prawnika. Powtarzalność decyzji nie została jeszcze zmierzona.

Pełna lista: [zestawienie](analizy/kontrola/zestawienie.md). Uzasadnienia i cytaty dla każdej ustawy: [`analizy/kontrola/`](analizy/kontrola/).

## Katalog pojęć — jak mówią polskie ustawy?

[Specyfikacja S009](specs/S009-katalog-jezykowy.md) · [kod i dane](katalog-pojec/) · [raport](katalog-pojec/wyniki/raport.md) · [katalog jako CSV](katalog-pojec/katalog.csv)

S009 zbudował z korpusu **katalog pojęć**: inwentarz zwrotów i konstrukcji, którymi polskie ustawy
wyrażają, **czym jest przepis** (rola `typ:*`) i **z czego się składa** (rola `skladnik:*`). To
wejście dla S010 (klasyfikacja zapisów). Katalog jest pełny w sensie mierzalnym: w losowej próbie
jednostek, których katalog nie pokrywa, nie ma już częstej konstrukcji, której by nie znał
(kryterium nasycenia, bramka G6).

- **18 309 wpisów** (11 426 przyjętych, 6 883 odrzuconych), wydobyte automatycznie w 12 warstwach
  (formuły, modalne, predykaty, konstrukcje bierne i z „się”, przeczenia, warunki, terminy,
  odesłania, spójniki wyliczeń, wprowadzenia do wyliczeń, tytuły).
- **Pokrycie:** 97,5% jednostek ma przyjęty wpis z rolą typu (licząc wprowadzenie rodzica wyliczenia).
- Przegląd wpisów (status + rola) zrobiły modele AI, z kontrolą jakości: walidacja partii, spójność
  między partiami i ślepa próba (zgodność statusu 89,5%, κ=0,78). Ekstrakcja i pokrycie działają
  bez modeli językowych.

**Typy** (czym jest przepis): `definicja`, `zakres`, `obowiązek`, `uprawnienie`, `zakaz`, `skutek`,
`właściwość`, `odesłanie`, `delegacja`, `sankcja`, `przejściowy`, `zmieniający`, `wejście_w_życie`,
`uchylony`, `ustrojowy`, `wartość`, `cecha`.

**Składniki** (części przepisu): `warunek`, `wyjątek`, `termin`, `modalność`, `skutek`, `odesłanie`,
`podmiot`, `spójnik_wyliczenia`.

## Jak publikuje się prawo w Polsce?

Ustawę po podpisie Prezydenta ogłasza się w Dzienniku Ustaw, który wydaje Prezes Rady Ministrów przez Rządowe Centrum Legislacji; od 2012 r. wyłącznie elektronicznie. Wiąże tylko tekst tam ogłoszony. Zmiana ustawy to osobna ustawa (nowelizacja) z poleceniami zapisanymi prozą, np. „w art. 6 uchyla się ust. 5”, a ogłoszony tekst pierwotny pozostaje bez zmian. Aktualne brzmienie trzeba więc złożyć z oryginału i wszystkich nowelizacji.

| Tekst | Kto publikuje | Gdzie i w jakim formacie | Status |
| --- | --- | --- | --- |
| ustawa i nowelizacje | Prezes Rady Ministrów (RCL) | Dziennik Ustaw, PDF | wiążący |
| tekst jednolity | Marszałek Sejmu (obwieszczenie) | Dziennik Ustaw, osobna pozycja, PDF | urzędowy, ale na dzień obwieszczenia; ogłaszany co jakiś czas |
| tekst ujednolicony | Kancelaria Sejmu | ISAP i API ELI, PDF | nieurzędowy, aktualizowany na bieżąco |
| tekst ogłoszony w HTML | Kancelaria Sejmu | API ELI, HTML ze strukturą jednostek, dla nowszych aktów | brzmienie z dnia ogłoszenia, bez późniejszych zmian |

Polska nadaje aktom identyfikatory według europejskiego standardu ELI (European Legislation Identifier) i udostępnia je przez [API ELI Sejmu](https://api.sejm.gov.pl/eli.html). Publicznie dostępnego, aktualnego tekstu ustaw w zapisie strukturalnym, np. według standardu Akoma Ntoso (OASIS LegalDocML), nie ma.

**Dlaczego to problem.** Nie istnieje tekst, który byłby jednocześnie urzędowy, aktualny i czytelny dla maszyny. Tekst urzędowy jest opóźniony, aktualny jest nieurzędowy, a oba są w PDF, z którego treść trzeba wyciągać z błędami: spłaszczone indeksy górne („§ 2¹” jako „§ 21”), sklejone ustępy, noty redakcyjne w treści przepisów. Nowelizacje są prozą, więc nic nie sprawdza automatycznie, co psują w innych przepisach: uchylenie ustępu nie poprawia odesłań do niego. Tak powstają martwe odesłania.

**Co z tego adresuje Nomystria.** Zamienia teksty ujednolicone na Markdown i strukturę w Lean, w której każde odesłanie jest sprawdzane w całym zbiorze naraz ([S004](specs/S004-lean-strukturalny.md)). Wyniki porównuje z tekstami jednolitymi z Dziennika Ustaw ([S006](specs/S006-przeglad-martwych-odeslan.md)) i weryfikuje niezależnie ([S007](specs/S007-niezalezna-weryfikacja-S006.md)). Przyczyny nie usuwa: źródłem dalej jest PDF, a stan prawny po ostatnim tekście jednolitym wymaga sięgnięcia do ustaw zmieniających. Następnym krokiem jest zapis strukturalny ustaw.

## Skąd dane i jaka metoda?

Teksty i metadane pochodzą z ISAP, pobrane przez API ELI Sejmu. Pliki PDF tekstów aktów zostały automatycznie przekonwertowane do Markdown, stan na 2026-11-05.

- `dane/ustawy/`, `dane/konstytucja.md`: teksty aktów,
- [`dane/indeks.csv`](dane/indeks.csv): lista aktów z metadanymi,
- [`prompty/analiza-ustawy.md`](prompty/analiza-ustawy.md): prompt do analizy ustawy pod kątem wad usuwalnych inicjatywą ustawodawczą,
- [`lean/`](lean/): struktura wszystkich aktów i ich odesłań w Lean 4; `lake build` sprawdza każde odesłanie ([S004](specs/S004-lean-strukturalny.md)), wyniki: [martwe odesłania](lean/wyniki/martwe-odeslania.md), [zdublowane numery](lean/wyniki/duplikaty.md),
- opis danych: [S001](specs/S001-readme-opis-danych.md), zmiany: [CHANGELOG](CHANGELOG.md).

### Jednostki i odesłania

**Jednostka redakcyjna** to fragment ustawy z własnym numerem: artykuł (`art. 16`), ustęp (`ust. 9`, w kodeksach paragraf `§ 2`), punkt (`pkt 2`), litera (`lit. a`) i tiret. Pełny adres łączy poziomy, np. `art. 16 ust. 9 pkt 2 lit. a`. Artykuły grupują jednostki systematyzujące: księga, tytuł, dział, rozdział, oddział. W Lean każda jednostka obu rodzajów to osobna stała ze statusem: obowiązuje, uchylona albo pominięta w tekście ujednoliconym, np. `«du_2018_1540».«art_16».«ust_9».«pkt_2».«lit_a»`.

**Odesłanie** to fragment przepisu, który zamiast powtarzać treść wskazuje inny przepis, np. „Przepis ust. 5 stosuje się odpowiednio” (art. 6 ust. 8 ustawy o działalności leczniczej). Odesłanie jest wewnętrzne (ta sama ustawa), zewnętrzne (inna ustawa, np. „art. 695 § 2 Kodeksu cywilnego”), do całego aktu lub działu, albo nowelizujące (w przepisach zmieniających; tych nie sprawdzamy). **Martwe odesłanie** wskazuje jednostkę uchyloną albo nieistniejącą: tak jest z art. 6 ust. 8, bo ust. 5 uchylono.

| Cel odesłania | Liczba | Zapis w Lean |
| --- | ---: | --- |
| jednostka obowiązująca | 356 285 | `theorem … : cel.status = .obecna := rfl` |
| cały akt | 23 813 | `example : Akt := ….akt` |
| jednostka uchylona | 2 335 | `theorem … : cel.status = .uchylona := rfl` |
| jednostka nieistniejąca | 11 118 | `#brak cel` |
| jednostka pominięta w tekście | 108 | `theorem … : cel.status = .pominieta := rfl` |

Z 461 269 odesłań wyciągniętych z tekstu do Lean trafia 393 659. Pozostałe to nowelizujące i cytowane brzmienia, odesłania do aktów spoza zbioru (rozporządzenia, prawo UE, umowy międzynarodowe) i takie, których celu nie udało się jednoznacznie ustalić.

## Co zostało wyspecyfikowane?

Pracujemy metodą [Rondo + CDD](https://workwithrondo.com): każda zmiana ma specyfikację w `specs/`, a dostarczone zmiany są w [CHANGELOG](CHANGELOG.md).

| Spec | Temat | Status |
| --- | --- | --- |
| [S001](specs/S001-readme-opis-danych.md) | Opis danych: zawartość, format plików, pola metadanych, ograniczenia | dostarczona |
| [S002](specs/S002-prompt-analizy-ustawy.md) | Prompt do analizy ustawy pod kątem wad usuwalnych inicjatywą ustawodawczą, próba na DU/2018/1540 | dostarczona |
| [S003](specs/S003-przebieg-analiz.md) | Przebieg promptu S002 po wszystkich ustawach, jedna po drugiej z przerwą do minuty, z tabelą wyników | dostarczona |
| [S004](specs/S004-lean-strukturalny.md) | Formalizacja strukturalna ustaw w Lean: jednostki, odesłania, martwe odesłania | dostarczona |
| [S005](specs/S005-weryfikacja-krzyzowa.md) | Weryfikacja krzyżowa analiz modelami Fable, GPT, Gemini i DeepSeek, z analizą równoległą i kalibracją; zastąpiona przez S013 | anulowana |
| [S006](specs/S006-przeglad-martwych-odeslan.md) | Przegląd wszystkich 585 pewnych martwych odesłań z werdyktem i porównaniem z tekstami jednolitymi | dostarczona |
| [S007](specs/S007-niezalezna-weryfikacja-S006.md) | Niezależna weryfikacja GPT: 515 trafień bez korekty, 7 korekt adresu, 63 fałszywe alarmy; precyzja 88,03% | dostarczona |
| [S008](specs/S008-przeglad-watpliwych-odeslan.md) | Przegląd 12 868 wątpliwych martwych odesłań: próba 161, świeża próba reguł i pełny przegląd 6 186 pozycji poza filtrem; 1 017 trafnych, w tym 187 w przepisach merytorycznych | dostarczona |
| [S009](specs/S009-katalog-jezykowy.md) | Katalog pojęć: pełny katalog językowy ustaw — zwroty i konstrukcje sygnalizujące rodzaj przepisu i jego składniki, z częstościami i przykładami | dostarczona |
| [S010](specs/S010-klasyfikacja-leksykalna.md) | Klasyfikacja zapisów: leksykalna klasyfikacja jednostek redakcyjnych na drzewie ustawy — typ przepisu i składniki (warunek, termin, skutek), z wyliczeniami | szkic |
| [S011](specs/S011-budowa-drzewa.md) | Budowa drzewa | szkic |
| [S012](specs/S012-testowa-implementacja-K1.md) | Testowa implementacja K-1 | szkic |
| [S013](specs/S013-weryfikacja-krzyzowa-gemini.md) | Weryfikacja krzyżowa analiz S003 modelem Gemini 4 Neon: kalibracja 12 z 12, 348 werdyktów (334 potwierdzone, 6 odrzucone, 8 niepewne), kontrola ręczna 34 pozycji | dostarczona |
| [S014](specs/S014-strona-katalogu-pojec.md) | Strona katalogu pojęć (lokalna): przeglądarka zwrotów z filtrami, mapy cieplne warstw, typów i składników według dekady; jeden plik HTML bez sieci | w realizacji |
| [S015](specs/S015-ci-lean.md) | CI: `lake build` całego korpusu Lean w GitHub Actions przy zmianie `lean/`, co tydzień i na żądanie | dostarczona |
| [S016](specs/S016-lake.md) | Kompilacja korpusu Lean poleceniem `lake build` z katalogu głównego | dostarczona |
| [S017](specs/S017-ranking-typowych-usterek.md) | Ranking typowych usterek: 2990 znalezisk S003 przypisanych do 23 typów, uszeregowanych według impaktu i liczebności ([ranking](analizy/usterki/ranking.md)) | dostarczona |
| [S018](specs/S018-kontrola-koncowa.md) | Kontrola końcowa (Claude Opus 5.6, GPT-6.3 Astra i Mistral Large 4): czy usterka jest zasadna, niepokryta innym kodeksem i warta rozpatrzenia, z oceną pierwszej kontroli ([zestawienie](analizy/kontrola/zestawienie.md)) | w realizacji |
| [S019](specs/S019-orzecznictwo-SN-NSA-TK.md) | Orzecznictwo SN, NSA i TK: czy sądy rozwiązały już problemy uznane w S018 za warte rozpatrzenia, z sygnaturą, linkiem i sprawdzonym cytatem | szkic |

## Jak wyglądała poprzednia postać projektu?

Do 2026-12-08 Nomystria była projektem „prawa, które da się sprawdzić jak program” (27 specyfikacji z listopada 2026, gałąź nieopublikowana). Obejmowała pobieranie ustaw z API ELI Sejmu i konwersję PDF do Markdown (z której pochodzą dane w tym repozytorium), parser całego korpusu do JSON z walidacją wobec HTML z ELI, pakiet danych dla Hugging Face, graf odesłań z listą martwych odesłań (podstawa S004), próbę analizy jednej ustawy przez AI wycofaną po pominięciu art. 42 KC (wnioski weszły do S002) oraz model współwłasności z art. 195–221 Kodeksu cywilnego: reguły w YAML z cytatami przepisów, silnik w Pythonie, sprawdzanie luk w Z3 i demo offline w przeglądarce. Repozytorium zawiera teraz same dane i to, co z nich wyrasta wprost.

## Licencja

- Kod i prompty (`lean/generator/`, definicje Lean w `lean/Nomystria.lean` i `lean/Nomystria/Podstawy.lean`, `narzedzia/`, `prompty/`): [MIT](LICENSE).
- Teksty ustaw w `dane/` nie podlegają prawu autorskiemu (art. 4 pkt 1 ustawy o prawie autorskim i prawach pokrewnych). Konwersja do Markdown, `dane/indeks.csv` oraz pliki wygenerowane w `lean/Nomystria/Akty/`, `lean/Nomystria/Odeslania/` i `lean/wyniki/`: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/deed.pl).
- Analizy w `analizy/`, specyfikacje w `specs/` i dokumentacja: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pl).

## Jak cytować repozytorium?

Proponowane cytowanie:

> Sobczak, Michał. *Nomystria: automatyczna analiza polskiego prawa za pomocą AI*. GitHub, 2026. https://github.com/michalasobczak/nomystria-polskie-prawo-lean (dostęp: 2026-12-15).

W formacie BibTeX:

```bibtex
@software{sobczak_nomystria_2026,
  author  = {Sobczak, Michał},
  title   = {Nomystria: automatyczna analiza polskiego prawa za pomocą AI},
  year    = {2026},
  url     = {https://github.com/michalasobczak/nomystria-polskie-prawo-lean},
  urldate = {2026-12-15}
}
```

Jeśli cytujesz konkretne wyniki, wskaż również użyty plik i datę jego stanu. Dla odtwarzalności podaj hash commita lub link do konkretnego commita, ponieważ zawartość repozytorium jest aktualizowana.
