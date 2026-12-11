# Raport S009 — katalog pojęć (pełny katalog językowy ustaw)

Data zamknięcia: 2026-12-11. Bramki G1–G8 zaliczone.

## Co to jest

Katalog zwrotów i konstrukcji, którymi polskie ustawy wyrażają, **czym jest przepis** (rola `typ:*`)
albo **z jakich części się składa** (rola `skladnik:*`). Zbudowany wyłącznie z korpusu, bez modeli
językowych w ekstrakcji (bramka G7). AI występuje tylko jako przeglądający wpisy: nadaje status
i rolę, z kontrolą spójności i ślepą próbą.

## Korpus i fragmenty

- Jednostki tekstu (teksty własne węzłów drzewa, wprowadzenia do wyliczeń, części wspólne, tytuły): **506 983 fragmenty**.
- Kandydaci wydobyci automatycznie w warstwach W1–W12: **18 163** (progi per warstwa w `katalog-pojec/kandydaci/podsumowanie.json`).

## Przegląd

- Wszystkie 18 163 kandydatów przejrzane w **33 partiach** plus **3 uzupełnienia** (U01–U03).
- Przeglądający: **Claude Opus 5.5** (partie P01–P33, korekty K01–K05); ocena ostatniej próby
  nasycenia (próba 3): **DeepSeek** (zmiana przeglądającego na końcowym etapie, odnotowana dla
  przejrzystości).
- Każdy wpis ma status `przyjęty` albo `odrzucony` i uzasadnienie w kolumnie `uwagi`; żaden nie
  został z `do_przeglądu` (bramka G4).

### Kontrola jakości przeglądu (bez człowieka)

1. **Walidacja formalna każdej partii** (`przeglad.py sprawdz`) — wszystkie partie i korekty przechodzą.
2. **Spójność między partiami** (`przeglad.py spojnosc`): **268 zwrotów** z różnymi decyzjami w
   różnych warstwach; rozstrzygnięte w korekcie K03 (ujednolicenie albo uzasadniona różnica opisana w `uwagi`).
3. **Ślepa próba** — 400 wpisów ocenionych niezależnie (nowa sesja bez wglądu w pierwsze decyzje),
   ziarno `20261211` zapisane w repo przed losowaniem:

   | Miara | Zgodność | Kappa Cohena |
   | --- | ---: | ---: |
   | status (przyjęty/odrzucony) | 89,5% | 0,775 |
   | czy wpis niesie typ | 91,3% | 0,768 |
   | klasa roli | 83,5% | 0,768 |

- Korekty po kontrolach: K01 (W4, partie P10–P13), K02 (nazwy organów i tryb), K03 (spójność),
  K04 (nasycenie, próba 1), K05 (nasycenie, próba 2). Łącznie **918 wierszy korekt**.

## Katalog (`katalog-pojec/katalog.csv`)

| Miara | Wartość |
| --- | ---: |
| Wpisy łącznie | 18 309 |
| Przyjęte | 11 426 |
| Odrzucone | 6 883 |
| `do_przeglądu` | 0 |
| Przyjęte z rolą `typ:*` | 5 041 |

## Pokrycie (`katalog-pojec/wyniki/pokrycie.json`)

| Poziom | Fragmenty | ścieżka (typ z intro rodzica) |
| --- | ---: | ---: |
| art/ust/§ | 259 408 | 96,6% |
| pkt/lit/tiret | 247 575 | 98,5% |
| **razem** | **506 983** | **97,5%** |

- **Reszta** (fragmenty bez typu na ścieżce odczytu): **12 495** fragmentów.

## Nasycenie (bramka G6)

Warunek: w losowej próbie 200 jednostek z reszty nie ma konstrukcji sygnalizującej typ, która po
dopisaniu objęłaby ≥ 100 fragmentów reszty. Ziarna wszystkich prób w historii git **przed** losowaniem.

| Iteracja | Ziarno (commit) | Wynik | Działanie |
| --- | --- | --- | --- |
| próba 1 | 1 (`f0c5521`) | niespełnione | dziedziczenie z części wspólnej, szyk odwrócony W4, pary W3; korekta K04; uzupełnienia U01–U02 |
| próba 2 | 2 (`3249485`) | niespełnione | korekta K05 („Warunkiem X jest Y” → obowiązek); uzupełnienie U03 (wykreśla/skreśla) |
| próba 3 | 3 (`f241f42`) | **spełnione** | najczęstsza konstrukcja poza katalogiem: „organami” — **89** fragmentów reszty < 100 |

Po próbie 3 kryterium nasycenia jest spełnione: katalog jest pełny w sensie, który się liczy —
nie istnieje częsta (≥ 100) konstrukcja sygnalizująca typ, której katalog nie zna. Ocena próby 3:
`katalog-pojec/wyniki/probka_3_ocena.csv` (częstości: `probka_3_ocena_czestosc.csv`).

## Bramki

| Bramka | Wynik |
| --- | --- |
| G1 drzewo i tekst | ✅ 0 braków, 0 nakładek |
| G2 determinizm | ✅ SHA-256 identyczne przy powtórnym przebiegu |
| G3 dowód wystąpienia | ✅ każdy wpis ma przykład dosłownie w tekście pod adresem |
| G4 przegląd powyżej progu | ✅ 0 `do_przeglądu` |
| G5 rola przyjętych | ✅ 0 przyjętych bez roli |
| G6 nasycenie | ✅ spełnione w próbie 3 |
| G7 bez AI w ekstrakcji | ✅ reguły bez modeli; AI tylko w przeglądzie |
| G8 bez ingerencji w dane/parser | ✅ `dane/` i `lean/generator/nomystria/korpus/` niezmienione |

## Ograniczenia

- **Łącznik „jest/są”**: definicje i charakterystyki przez orzecznik rzeczownikowy („Wzorem użytkowym
  jest …”, „Stroną postępowania jest …”) niosą typ składnią, nie jednym zwrotem — nie są zapisywane
  jako osobne wpisy. To główna składowa reszty.
- **Rzadkie czasowniki W3** w trybie oznajmującym („poucza”, „prostuje”, „oznakowuje”) mają wpisy
  tylko jako W5 „… się”; formy osobowe poniżej progu nie są dodawane osobno.
- **„organami X są”** (89 fragmentów reszty) to najbliższa progu luka; poniżej 100, więc zostaje
  udokumentowana, a nie dopisana.
- Tekst pochodzi z konwersji PDF; błędy OCR mogą dzielić zwroty (odnotowane w próbie jako „OCR”).
