# S007 — niezależna weryfikacja S006 przez GPT / Codex

Data: 2026-12-10. [Specyfikacja S007](../../../specs/S007-niezalezna-weryfikacja-S006.md) · [585 ocen i źródła w JSON](audyt-gpt.json).

**515 z 585 wskazań ma poprawny adres martwego celu: 88,03%.** Claude w S006 i GPT w S007 potwierdzili te same cele. Osobno pozostaje 7 wskazań z błędnym adresem, które po korekcie również prowadzą do martwego celu, oraz 63 fałszywe alarmy.

| Wynik | Liczba |
| --- | ---: |
| Poprawny adres martwego celu, bez korekty | **515 w 204 ustawach** |
| W tym kategoria merytoryczna S006 | **208 w 107 ustawach** |
| W tym kategoria bez skutku praktycznego S006 | **307** |
| Martwy właściwy cel dopiero po korekcie adresu | **7** |
| Fałszywy alarm | **63** |
| Razem | **585** |

Wcześniejsze **89,23% = 522/585** uwzględnia siedem ręcznych korekt. Precyzja adresów oryginalnego wyniku to **88,03% = 515/585**. Po usunięciu powtórzeń tych samych par źródło–cel: **506/575 = 88,00%**. To pomiar precyzji tej listy, bez pomiaru liczby błędów przeoczonych.

## Zakres potwierdzenia

GPT ponownie pobrał teksty i użył własnego lokalizatora, bez importowania ekstraktora, parsera korpusu lub walidatorów S006. Wyniki Claude były widoczne: audyt nie był ślepy. Wszystkie 585 ID i cytatów pod oryginalnymi offsetami zgadzają się z materiałem wejściowym. Pełny adres oceniano wraz z kontekstem aktu źródłowego.

Użyto tekstów jednolitych ogłoszonych w Dzienniku Ustaw (PDF O), tekstów ujednoliconych Sejmu (PDF U), HTML ELI w brzmieniu pierwotnym i PDF-ów nowelizacji. Są to różne wersje i formaty dokumentów jednego wydawcy. HTML kontroluje pierwotny kontekst i nie potwierdza późniejszych uchyleń. Nie każda pozycja ma potwierdzenie we wszystkich formatach; JSON zapisuje dostępne teksty i wyniki dla każdej pozycji.

Dosłowny cytat po normalizacji znaleziono dla 564/584 pozycji z dostępnym PDF źródła wskazanym w indeksie, 506/529 z PDF O i 328/581 z HTML. Pozostałe przypadki wymagają odczytu kontekstu: różnice obejmują przypisy, łamanie wyrazów, adresy publikacyjne i brzmienia po nowelizacji. Brak dosłownego dopasowania nie jest sam w sobie fałszywym alarmem.

Wynik dotyczy zamrożonego korpusu S006. W szczególności źródło e0370709 jest obecne w korpusie i t.j. DU/2025/602, ale w później pobranym PDF U jego art. 2 pkt 40 jest uchylony. Pozycja ma jawną uwagę czasową.

Podział 208/307 zachowuje kategorie Claude po odfiltrowaniu błędnych adresów. Nie oznacza 208 ani 515 udowodnionych wad legislacyjnych. Przykładowo [DU/2025/303](https://eli.gov.pl/eli/DU/2025/303/ogl), art. 18–19, wprost utrzymuje rozliczenia dawnych obowiązków i postępowania dotyczące kar. Odesłanie do uchylonego dziś przepisu może zatem być potrzebne dla przeszłych zdarzeń.

## Siedem korekt adresu

Te wskazania S006 zaliczała do trafnych. Oryginalny adres jest jednak artefaktem konwersji; trafny jest dopiero właściwy cel odczytany przez weryfikatora.

| ID | Źródło | Adres automatu | Właściwy adres |
| --- | --- | --- | --- |
| e0051766 | DU/1995/243 art. 35 ust. 2 | art. 392 | art. 39[2] |
| e0100464 | DU/2000/948 art. 28 ust. 3 | art. 28 ust. 1 pkt 110 | art. 28 ust. 1 pkt 1 |
| e0195430 | DU/2006/1592 art. 20 ust. 6 | art. 20 ust. 42 | art. 20 ust. 4 |
| e0195432 | DU/2006/1592 art. 20 ust. 6 | art. 11 ust. 12 | art. 11 ust. 1 |
| e0195433 | DU/2006/1592 art. 20 ust. 7 | art. 11 ust. 12 | art. 11 ust. 1 |
| e0195672 | DU/2006/1592 art. 57a | art. 4 pkt 232 | art. 4 pkt 23 |
| e0195674 | DU/2006/1592 art. 58 | art. 11 ust. 12 | art. 11 ust. 1 |

Potwierdzenie wizualne: [art. 35 ust. 2 — art. 39² KPA](dowody-pdf/DU_2024_1786-p28.png), [art. 28 ust. 3 — pkt 1 i przypis](dowody-pdf/DU_2026_967-p13.png), [art. 20 ust. 6–7 — ust. 4 i ust. 1 z przypisem 2)](dowody-pdf/DU_2025_1519-p13.png), [art. 57a i 58 — pkt 23 i ust. 1 z przypisem 2)](dowody-pdf/DU_2025_1519-p18.png). Numery stron i publikacji są widoczne na pełnych stronach PDF.

## Konkretne nowelizacje zamiast domniemania uchylenia

Dla 14 pozycji, których cele były obecne w starszym tekście jednolitym, sprawdzono konkretny przepis zmieniający. W S006 istnienie dowolnej późniejszej nowelizacji wystarczało do etykiety „zmiana po t.j.”.

| ID | Nowela i przepis |
| --- | --- |
| e0192877 | [DU/2025/303](https://eli.gov.pl/eli/DU/2025/303/ogl), art. 1 pkt 14 lit. b: uchylenie art. 23 ust. 1a–1c |
| e0192881 | [DU/2025/303](https://eli.gov.pl/eli/DU/2025/303/ogl), art. 1 pkt 14 lit. b: uchylenie art. 23 ust. 1a–1c |
| e0202057 | [DU/2026/815](https://eli.gov.pl/eli/DU/2026/815/ogl), art. 1 pkt 6: uchylenie art. 5–6d |
| e0202061 | [DU/2026/815](https://eli.gov.pl/eli/DU/2026/815/ogl), art. 1 pkt 6: uchylenie art. 5–6d |
| e0334866 | [DU/2026/640](https://eli.gov.pl/eli/DU/2026/640/ogl), art. 1 pkt 1: uchylenie art. 136 |
| e0407346 | [DU/2025/1844](https://eli.gov.pl/eli/DU/2025/1844/ogl), art. 5: uchylenie art. 84 |
| e0401889 | [DU/2025/1014](https://eli.gov.pl/eli/DU/2025/1014/ogl), art. 1 pkt 29 lit. b: uchylenie art. 228 ust. 1 pkt 6 |
| e0402251 | [DU/2025/1014](https://eli.gov.pl/eli/DU/2025/1014/ogl), art. 1 pkt 29 lit. b: uchylenie art. 228 ust. 1 pkt 6 |
| e0427630 | [DU/2026/815](https://eli.gov.pl/eli/DU/2026/815/ogl), art. 1 pkt 6: uchylenie art. 5–6d |
| e0422363 | [DU/2026/305](https://eli.gov.pl/eli/DU/2026/305/ogl), art. 1 pkt 10: uchylenie art. 65 ust. 7 |
| e0423904 | [DU/2026/1007](https://eli.gov.pl/eli/DU/2026/1007/ogl), art. 1 pkt 10: nowe brzmienie art. 17 bez ust. 4 |
| e0423936 | [DU/2026/1007](https://eli.gov.pl/eli/DU/2026/1007/ogl), art. 1 pkt 12: nowe brzmienie art. 20 bez podziału na ustępy |
| e0423937 | [DU/2026/1007](https://eli.gov.pl/eli/DU/2026/1007/ogl), art. 1 pkt 12: nowe brzmienie art. 20 bez podziału na ustępy |
| e0423938 | [DU/2026/1007](https://eli.gov.pl/eli/DU/2026/1007/ogl), art. 1 pkt 12: nowe brzmienie art. 20 bez podziału na ustępy |

## Lista 515 wskazań potwierdzonych bez korekty

Są to wystąpienia w korpusie, nie unikalne wady. „Merytoryczna” i „bez skutku” oznaczają wcześniejszą kategorię S006, nie niezależną opinię o potrzebie zmiany prawa. Link źródła prowadzi do tekstu korpusu; urzędowe źródła i skróty SHA-256 są w JSON.

| ID | Źródło | Cel | Kategoria S006 |
| --- | --- | --- | --- |
| e0006988 | [DU/1974/117 art. 41](../../../dane/ustawy/1974/1974-0117-o-zaopatrzeniu-inwalidow-wojennych-i-wojskowych-oraz-ich-rodzin.md#L356) | DU/1974/117 art. 13 | merytoryczna |
| e0007089 | [DU/1974/117 art. 59 ust. 4](../../../dane/ustawy/1974/1974-0117-o-zaopatrzeniu-inwalidow-wojennych-i-wojskowych-oraz-ich-rodzin.md#L533) | DU/1974/117 art. 13 | merytoryczna |
| e0010522 | [DU/1982/19 art. 91b ust. 2 pkt 3](../../../dane/ustawy/1982/1982-0019-karta-nauczyciela.md#L3353) | DU/1982/19 art. 70a ust. 9 | merytoryczna |
| e0010545 | [DU/1982/19 art. 91b ust. 2 pkt 4](../../../dane/ustawy/1982/1982-0019-karta-nauczyciela.md#L3355) | DU/1982/19 art. 70a ust. 9 | merytoryczna |
| e0012323 | [DU/1982/210 art. 257 § 1](../../../dane/ustawy/1982/1982-0210-prawo-spoldzielcze.md#L1387) | DU/1982/210 art. 33 | merytoryczna |
| e0013227 | [DU/1983/173 art. 36a pkt 3](../../../dane/ustawy/1983/1983-0173-o-narodowym-zasobie-archiwalnym-i-archiwach.md#L935) | DU/1983/173 art. 16 ust. 1 | merytoryczna |
| e0013234 | [DU/1983/173 art. 40 ust. 2](../../../dane/ustawy/1983/1983-0173-o-narodowym-zasobie-archiwalnym-i-archiwach.md#L947) | DU/2010/618 art. 42 | merytoryczna |
| e0013238 | [DU/1983/173 art. 40 ust. 2](../../../dane/ustawy/1983/1983-0173-o-narodowym-zasobie-archiwalnym-i-archiwach.md#L947) | DU/2010/618 art. 43 ust. 1 pkt 5 | merytoryczna |
| e0014190 | [DU/1985/49 art. 34 ust. 1](../../../dane/ustawy/1985/1985-0049-o-panstwowej-inspekcji-sanitarnej.md#L751) | DU/1985/49 art. 34 ust. 2 | merytoryczna |
| e0016317 | [DU/1985/85 art. 16](../../../dane/ustawy/1985/1985-0085-o-rozpoznawaniu-przez-sady-spraw-z-zakresu-prawa-pracy-i-ubezpieczen-spolecznych.md#L377) | DU/1985/85 art. 2 | bez skutku |
| e0016836 | [DU/1987/123 art. 28](../../../dane/ustawy/1987/1987-0123-o-rzeczniku-praw-obywatelskich.md#L323) | DU/1987/123 art. 18 ust. 2 | bez skutku |
| e0016962 | [DU/1989/92 art. 12 ust. 3](../../../dane/ustawy/1989/1989-0092-o-rzemiosle.md#L301) | DU/1989/92 art. 7 ust. 3 pkt 2 | merytoryczna |
| e0023369 | [DU/1990/462 art. 10aa ust. 1](../../../dane/ustawy/1990/1990-0462-o-strazy-granicznej.md#L775) | DU/1990/179 art. 20 ust. 2a pkt 5 | merytoryczna |
| e0023371 | [DU/1990/462 art. 10aa ust. 5](../../../dane/ustawy/1990/1990-0462-o-strazy-granicznej.md#L783) | DU/1990/179 art. 20 ust. 2a pkt 5 | merytoryczna |
| e0028499 | [DU/1991/179 art. 80](../../../dane/ustawy/1991/1991-0179-o-izbach-aptekarskich.md#L921) | DU/1991/179 art. 18 | bez skutku |
| e0028527 | [DU/1991/179 art. 80](../../../dane/ustawy/1991/1991-0179-o-izbach-aptekarskich.md#L921) | DU/1991/179 art. 78 | bez skutku |
| e0025933 | [DU/1991/24 art. 48 ust. 2b pkt 2](../../../dane/ustawy/1991/1991-0024-o-ubezpieczeniu-spolecznym-rolnikow.md#L1177) | DU/1991/24 art. 19a | merytoryczna |
| e0026012 | [DU/1991/24 art. 58 ust. 4](../../../dane/ustawy/1991/1991-0024-o-ubezpieczeniu-spolecznym-rolnikow.md#L1241) | DU/1964/93 art. 526 | merytoryczna |
| e0034425 | [DU/1991/350 art. 52o ust. 1](../../../dane/ustawy/1991/1991-0350-o-podatku-dochodowym-od-osob-fizycznych.md#L8501) | DU/1991/350 art. 31 | bez skutku |
| e0034578 | [DU/1991/350 art. 52zi](../../../dane/ustawy/1991/1991-0350-o-podatku-dochodowym-od-osob-fizycznych.md#L8681) | DU/2022/583 art. 13 | bez skutku |
| e0034579 | [DU/1991/350 art. 52zj](../../../dane/ustawy/1991/1991-0350-o-podatku-dochodowym-od-osob-fizycznych.md#L8683) | DU/2022/583 art. 1 ust. 1 | bez skutku |
| e0034589 | [DU/1991/350 art. 52zn](../../../dane/ustawy/1991/1991-0350-o-podatku-dochodowym-od-osob-fizycznych.md#L8705) | DU/2022/583 art. 1 ust. 1 | bez skutku |
| e0038166 | [DU/1991/425 art. 104 ust. 6](../../../dane/ustawy/1991/1991-0425-o-systemie-oswiaty.md#L5177) | DU/1991/425 art. 90 ust. 5 | bez skutku |
| e0038168 | [DU/1991/425 art. 105](../../../dane/ustawy/1991/1991-0425-o-systemie-oswiaty.md#L5181) | DU/1991/425 art. 5 ust. 5 | bez skutku |
| e0038536 | [DU/1991/444 art. 75 ust. 3](../../../dane/ustawy/1991/1991-0444-o-lasach.md#L1425) | DU/1991/444 art. 32 ust. 4 | bez skutku |
| e0038565 | [DU/1991/464 art. 13 ust. 2](../../../dane/ustawy/1991/1991-0464-o-gospodarowaniu-nieruchomosciami-rolnymi-skarbu-panstwa.md#L151) | DU/1991/464 art. 17 ust. 1 | bez skutku |
| e0038605 | [DU/1991/464 art. 19 ust. 1](../../../dane/ustawy/1991/1991-0464-o-gospodarowaniu-nieruchomosciami-rolnymi-skarbu-panstwa.md#L215) | DU/1991/464 art. 17 | merytoryczna |
| e0038750 | [DU/1991/464 art. 29 ust. 1g](../../../dane/ustawy/1991/1991-0464-o-gospodarowaniu-nieruchomosciami-rolnymi-skarbu-panstwa.md#L705) | DU/1964/93 art. 695 § 2 | merytoryczna |
| e0039264 | [DU/1992/86 art. 1a ust. 2 pkt 3](../../../dane/ustawy/1992/1992-0086-o-podatku-dochodowym-od-osob-prawnych.md#L115) | DU/1992/86 art. 1a ust. 2 pkt 1 lit. c | merytoryczna |
| e0044995 | [DU/1993/78 art. 4a ust. 2](../../../dane/ustawy/1993/1993-0078-o-planowaniu-rodziny-ochronie-plodu-ludzkiego-i-warunkach-dopuszczalnosci-przery.md#L71) | DU/1993/78 art. 4a ust. 1 pkt 2 | merytoryczna |
| e0044997 | [DU/1993/78 art. 4a ust. 2](../../../dane/ustawy/1993/1993-0078-o-planowaniu-rodziny-ochronie-plodu-ludzkiego-i-warunkach-dopuszczalnosci-przery.md#L71) | DU/1993/78 art. 4a ust. 1 pkt 4 | merytoryczna |
| e0044999 | [DU/1993/78 art. 4a ust. 3](../../../dane/ustawy/1993/1993-0078-o-planowaniu-rodziny-ochronie-plodu-ludzkiego-i-warunkach-dopuszczalnosci-przery.md#L73) | DU/1993/78 art. 4a ust. 1 pkt 2 | merytoryczna |
| e0045001 | [DU/1993/78 art. 4a ust. 5](../../../dane/ustawy/1993/1993-0078-o-planowaniu-rodziny-ochronie-plodu-ludzkiego-i-warunkach-dopuszczalnosci-przery.md#L77) | DU/1993/78 art. 4a ust. 1 pkt 2 | merytoryczna |
| e0045003 | [DU/1993/78 art. 4a ust. 6](../../../dane/ustawy/1993/1993-0078-o-planowaniu-rodziny-ochronie-plodu-ludzkiego-i-warunkach-dopuszczalnosci-przery.md#L77) | DU/1993/78 art. 4a ust. 1 pkt 4 | merytoryczna |
| e0045087 | [DU/1993/82 art. 28](../../../dane/ustawy/1993/1993-0082-o-restrukturyzacji-finansowej-przedsiebiorstw-i-bankow-oraz-o-zmianie-niektorych.md#L297) | DU/1993/82 art. 24 ust. 3 | bez skutku |
| e0047183 | [DU/1994/214 art. 66](../../../dane/ustawy/1994/1994-0214-o-zaopatrzeniu-emerytalnym-funkcjonariuszy-policji-agencji-bezpieczenstwa-wewnet.md#L1401) | DU/1994/214 art. 48 | bez skutku |
| e0045584 | [DU/1994/36 art. 60](../../../dane/ustawy/1994/1994-0036-o-zaopatrzeniu-emerytalnym-zolnierzy-zawodowych-oraz-ich-rodzin.md#L919) | DU/1994/36 art. 47 | bez skutku |
| e0047291 | [DU/1994/363 art. 4](../../../dane/ustawy/1994/1994-0363-o-zagospodarowaniu-nieruchomosci-skarbu-panstwa-przejetych-od-wojsk-federacji-ro.md#L47) | DU/1994/363 art. 16 ust. 1 | merytoryczna |
| e0047301 | [DU/1994/363 art. 15 ust. 3](../../../dane/ustawy/1994/1994-0363-o-zagospodarowaniu-nieruchomosci-skarbu-panstwa-przejetych-od-wojsk-federacji-ro.md#L87) | DU/1994/363 art. 15 ust. 2 | merytoryczna |
| e0047314 | [DU/1994/363 art. 23](../../../dane/ustawy/1994/1994-0363-o-zagospodarowaniu-nieruchomosci-skarbu-panstwa-przejetych-od-wojsk-federacji-ro.md#L115) | DU/1994/363 art. 16 | merytoryczna |
| e0047517 | [DU/1994/398 art. 11 ust. 2](../../../dane/ustawy/1994/1994-0398-o-ubezpieczeniach-gwarantowanych-przez-skarb-panstwa.md#L435) | DU/1994/398 art. 4 | merytoryczna |
| e0047541 | [DU/1994/398 art. 17 ust. 1 pkt 1](../../../dane/ustawy/1994/1994-0398-o-ubezpieczeniach-gwarantowanych-przez-skarb-panstwa.md#L557) | DU/1964/93 art. 810 | merytoryczna |
| e0048018 | [DU/1994/414 art. 33 ust. 5](../../../dane/ustawy/1994/1994-0414-prawo-budowlane.md#L1673) | DU/1994/414 art. 33 ust. 3 | merytoryczna |
| e0050475 | [DU/1994/600 art. 16 ust. 4](../../../dane/ustawy/1994/1994-0600-o-specjalnych-strefach-ekonomicznych.md#L265) | DU/1994/600 art. 19 ust. 2 | merytoryczna |
| e0050893 | [DU/1994/627 art. 39n ust. 2 pkt 1](../../../dane/ustawy/1994/1994-0627-o-autostradach-platnych-oraz-o-krajowym-funduszu-drogowym.md#L809) | DU/1994/627 art. 39f ust. 5 | merytoryczna |
| e0050914 | [DU/1994/627 art. 39w pkt 1](../../../dane/ustawy/1994/1994-0627-o-autostradach-platnych-oraz-o-krajowym-funduszu-drogowym.md#L941) | DU/2005/1538 art. 163 ust. 2 | merytoryczna |
| e0046390 | [DU/1994/83 art. 129](../../../dane/ustawy/1994/1994-0083-o-prawie-autorskim-i-prawach-pokrewnych.md#L1733) | DU/1994/83 art. 124 ust. 3 | bez skutku |
| e0051478 | [DU/1995/78 art. 32 ust. 2](../../../dane/ustawy/1995/1995-0078-o-ochronie-gruntow-rolnych-i-lesnych.md#L685) | DU/1995/78 art. 31 | merytoryczna |
| e0054580 | [DU/1996/350 art. 47a](../../../dane/ustawy/1996/1996-0350-o-wykonywaniu-mandatu-posla-i-senatora.md#L599) | DU/1996/350 art. 37 ust. 3 | merytoryczna |
| e0055191 | [DU/1996/475 art. 84 ust. 1](../../../dane/ustawy/1996/1996-0475-o-doradztwie-podatkowym.md#L1365) | DU/1996/475 art. 6 ust. 1 pkt 1 | bez skutku |
| e0055205 | [DU/1996/475 art. 84 ust. 3](../../../dane/ustawy/1996/1996-0475-o-doradztwie-podatkowym.md#L1367) | DU/1996/475 art. 6 ust. 1 pkt 1 | bez skutku |
| e0055232 | [DU/1996/475 art. 87](../../../dane/ustawy/1996/1996-0475-o-doradztwie-podatkowym.md#L1399) | DU/1996/475 art. 12 | bez skutku |
| e0055764 | [DU/1996/561 art. 3 ust. 3](../../../dane/ustawy/1996/1996-0561-o-komercjalizacji-i-niektorych-uprawnieniach-pracownikow.md#L105) | DU/1996/561 art. 3 ust. 4 | merytoryczna |
| e0055794 | [DU/1996/561 art. 12 ust. 1](../../../dane/ustawy/1996/1996-0561-o-komercjalizacji-i-niektorych-uprawnieniach-pracownikow.md#L217) | DU/1996/561 art. 12 ust. 2 | merytoryczna |
| e0055892 | [DU/1996/561 art. 57](../../../dane/ustawy/1996/1996-0561-o-komercjalizacji-i-niektorych-uprawnieniach-pracownikow.md#L477) | DU/1996/561 art. 4 ust. 1 pkt 3 | bez skutku |
| e0063113 | [DU/1997/348 art. 52 ust. 2 pkt 3](../../../dane/ustawy/1997/1997-0348-prawo-energetyczne.md#L9383) | DU/1997/348 art. 9e ust. 3 | merytoryczna |
| e0063114 | [DU/1997/348 art. 52 ust. 2 pkt 3](../../../dane/ustawy/1997/1997-0348-prawo-energetyczne.md#L9383) | DU/1997/348 art. 9o ust. 3 | merytoryczna |
| e0064333 | [DU/1997/348 art. 72](../../../dane/ustawy/1997/1997-0348-prawo-energetyczne.md#L10467) | DU/1997/348 art. 18 ust. 3 | bez skutku |
| e0064334 | [DU/1997/348 art. 72](../../../dane/ustawy/1997/1997-0348-prawo-energetyczne.md#L10467) | DU/1997/348 art. 18 ust. 4 | bez skutku |
| e0056915 | [DU/1997/43 art. 28](../../../dane/ustawy/1997/1997-0043-o-gospodarce-komunalnej.md#L213) | DU/1997/43 art. 11 | bez skutku |
| e0064629 | [DU/1997/484 art. 42b ust. 4](../../../dane/ustawy/1997/1997-0484-o-poreczeniach-i-gwarancjach-udzielanych-przez-skarb-panstwa-oraz-niektore-osoby.md#L563) | DU/1997/484 art. 45 pkt 1 | bez skutku |
| e0064800 | [DU/1997/491 art. 19a](../../../dane/ustawy/1997/1997-0491-o-stosowaniu-szczegolnych-rozwiazan-w-zwiazku-z-likwidacja-skutkow-powodzi-ktora.md#L313) | DU/1981/122 art. 49 ust. 3 | bez skutku |
| e0066259 | [DU/1997/554 art. 5 § 1 pkt 27](../../../dane/ustawy/1997/1997-0554-przepisy-wprowadzajace-kodeks-karny.md#L111) | DU/1991/234 art. 35 ust. 2 | bez skutku |
| e0066279 | [DU/1997/554 art. 5 § 1 pkt 33](../../../dane/ustawy/1997/1997-0554-przepisy-wprowadzajace-kodeks-karny.md#L123) | DU/1994/83 art. 120 | bez skutku |
| e0066292 | [DU/1997/554 art. 5 § 1 pkt 39](../../../dane/ustawy/1997/1997-0554-przepisy-wprowadzajace-kodeks-karny.md#L135) | DU/1995/702 art. 16 ust. 2 | bez skutku |
| e0070814 | [DU/1997/557 art. 259](../../../dane/ustawy/1997/1997-0557-kodeks-karny-wykonawczy.md#L4473) | DU/1997/557 art. 251 | bez skutku |
| e0070817 | [DU/1997/557 art. 259](../../../dane/ustawy/1997/1997-0557-kodeks-karny-wykonawczy.md#L4473) | DU/1997/557 art. 254 | bez skutku |
| e0070864 | [DU/1997/593 art. 10 ust. 3 pkt 2](../../../dane/ustawy/1997/1997-0593-o-sluzbie-medycyny-pracy.md#L241) | DU/1997/593 art. 2 ust. 2 pkt 1 lit. c | merytoryczna |
| e0073264 | [DU/1997/602 art. 131 ust. 2 pkt 2](../../../dane/ustawy/1997/1997-0602-prawo-o-ruchu-drogowym.md#L7515) | DU/1997/602 art. 130 ust. 1 | merytoryczna |
| e0073705 | [DU/1997/602 art. 152 pkt 3](../../../dane/ustawy/1997/1997-0602-prawo-o-ruchu-drogowym.md#L8311) | DU/1997/602 art. 77 | bez skutku |
| e0073855 | [DU/1997/604 art. 45 pkt 2](../../../dane/ustawy/1997/1997-0604-o-partiach-politycznych.md#L602) | DU/1997/604 art. 39 | merytoryczna |
| e0076965 | [DU/1997/753 art. 73 § 4 pkt 2](../../../dane/ustawy/1997/1997-0753-prawo-o-ustroju-sadow-wojskowych.md#L877) | DU/1997/753 art. 5 § 4 | bez skutku |
| e0077503 | [DU/1997/769 art. 88 pkt 1](../../../dane/ustawy/1997/1997-0769-o-krajowym-rejestrze-sadowym.md#L1405) | DU/1997/769 art. 48 | bez skutku |
| e0077504 | [DU/1997/769 art. 88 pkt 1](../../../dane/ustawy/1997/1997-0769-o-krajowym-rejestrze-sadowym.md#L1405) | DU/1997/769 art. 54 | bez skutku |
| e0077509 | [DU/1997/770 art. 1a ust. 2](../../../dane/ustawy/1997/1997-0770-przepisy-wprowadzajace-ustawe-o-krajowym-rejestrze-sadowym.md#L39) | DU/1997/770 art. 1a ust. 1 | bez skutku |
| e0077510 | [DU/1997/770 art. 1a ust. 3](../../../dane/ustawy/1997/1997-0770-przepisy-wprowadzajace-ustawe-o-krajowym-rejestrze-sadowym.md#L41) | DU/1997/770 art. 1a ust. 1 | bez skutku |
| e0080394 | [DU/1997/926 art. 48 § 1](../../../dane/ustawy/1997/1997-0926-ordynacja-podatkowa.md#L2045) | DU/1997/926 art. 77 § 3 | merytoryczna |
| e0082023 | [DU/1997/926 art. 119zzf § 5](../../../dane/ustawy/1997/1997-0926-ordynacja-podatkowa.md#L5907) | DU/2016/1947 art. 97 ust. 4 | merytoryczna |
| e0083227 | [DU/1997/926 art. 331 § 2](../../../dane/ustawy/1997/1997-0926-ordynacja-podatkowa.md#L9067) | DU/1997/926 art. 81 § 3 | bez skutku |
| e0083238 | [DU/1997/926 art. 338 § 2](../../../dane/ustawy/1997/1997-0926-ordynacja-podatkowa.md#L9087) | DU/1997/926 art. 250 | bez skutku |
| e0083249 | [DU/1997/926 art. 340](../../../dane/ustawy/1997/1997-0926-ordynacja-podatkowa.md#L9091) | DU/1997/926 art. 279 § 3 | bez skutku |
| e0083271 | [DU/1997/926 art. 344](../../../dane/ustawy/1997/1997-0926-ordynacja-podatkowa.md#L9115) | DU/1997/926 art. 303 | bez skutku |
| e0083260 | [DU/1997/926 art. 344](../../../dane/ustawy/1997/1997-0926-ordynacja-podatkowa.md#L9115) | DU/1997/926 art. 56 § 3 | bez skutku |
| e0083262 | [DU/1997/926 art. 344](../../../dane/ustawy/1997/1997-0926-ordynacja-podatkowa.md#L9115) | DU/1997/926 art. 67 § 3 | bez skutku |
| e0083264 | [DU/1997/926 art. 344](../../../dane/ustawy/1997/1997-0926-ordynacja-podatkowa.md#L9115) | DU/1997/926 art. 82 § 3 | bez skutku |
| e0083426 | [DU/1997/934 art. 39 ust. 2](../../../dane/ustawy/1997/1997-0934-o-organizacji-i-funkcjonowaniu-funduszy-emerytalnych.md#L627) | DU/1997/934 art. 209 | merytoryczna |
| e0084514 | [DU/1997/934 art. 197a ust. 3](../../../dane/ustawy/1997/1997-0934-o-organizacji-i-funkcjonowaniu-funduszy-emerytalnych.md#L3086) | DU/1997/934 art. 197a ust. 1 | bez skutku |
| e0084709 | [DU/1997/934 art. 231 pkt 2](../../../dane/ustawy/1997/1997-0934-o-organizacji-i-funkcjonowaniu-funduszy-emerytalnych.md#L3464) | DU/1997/934 art. 94 | bez skutku |
| e0086764 | [DU/1997/939 art. 54a](../../../dane/ustawy/1997/1997-0939-prawo-bankowe.md#L2981) | DU/2022/583 art. 13 ust. 1 | merytoryczna |
| e0094237 | [DU/1998/1118 art. 55a ust. 2](../../../dane/ustawy/1998/1998-1118-o-emeryturach-i-rentach-z-funduszu-ubezpieczen-spolecznych.md#L1093) | DU/1998/1118 art. 27 ust. 2 | merytoryczna |
| e0094238 | [DU/1998/1118 art. 55a ust. 2](../../../dane/ustawy/1998/1998-1118-o-emeryturach-i-rentach-z-funduszu-ubezpieczen-spolecznych.md#L1093) | DU/1998/1118 art. 27 ust. 3 | merytoryczna |
| e0094240 | [DU/1998/1118 art. 55a ust. 3](../../../dane/ustawy/1998/1998-1118-o-emeryturach-i-rentach-z-funduszu-ubezpieczen-spolecznych.md#L1095) | DU/1998/1118 art. 27 ust. 2 | merytoryczna |
| e0094241 | [DU/1998/1118 art. 55a ust. 3](../../../dane/ustawy/1998/1998-1118-o-emeryturach-i-rentach-z-funduszu-ubezpieczen-spolecznych.md#L1095) | DU/1998/1118 art. 27 ust. 3 | merytoryczna |
| e0095125 | [DU/1998/1118 art. 175 ust. 1](../../../dane/ustawy/1998/1998-1118-o-emeryturach-i-rentach-z-funduszu-ubezpieczen-spolecznych.md#L2429) | DU/1998/1118 art. 123 | bez skutku |
| e0095133 | [DU/1998/1118 art. 179](../../../dane/ustawy/1998/1998-1118-o-emeryturach-i-rentach-z-funduszu-ubezpieczen-spolecznych.md#L2445) | DU/1998/1118 art. 1 ust. 2 | bez skutku |
| e0095162 | [DU/1998/1118 art. 180 ust. 7 pkt 2](../../../dane/ustawy/1998/1998-1118-o-emeryturach-i-rentach-z-funduszu-ubezpieczen-spolecznych.md#L2469) | DU/1998/1118 art. 110 | merytoryczna |
| e0095409 | [DU/1998/1125 art. 3a ust. 2](../../../dane/ustawy/1998/1998-1125-o-pracownikach-sadow-i-prokuratury.md#L67) | DU/1998/1125 art. 5 pkt 5 | merytoryczna |
| e0095412 | [DU/1998/1125 art. 3a ust. 2](../../../dane/ustawy/1998/1998-1125-o-pracownikach-sadow-i-prokuratury.md#L67) | DU/1998/1125 art. 5 pkt 8 | merytoryczna |
| e0090856 | [DU/1998/887 art. 16 ust. 3](../../../dane/ustawy/1998/1998-0887-o-systemie-ubezpieczen-spolecznych.md#L807) | DU/1998/887 art. 16 ust. 1 pkt 10 | merytoryczna |
| e0091075 | [DU/1998/887 art. 22 ust. 3g](../../../dane/ustawy/1998/1998-0887-o-systemie-ubezpieczen-spolecznych.md#L1139) | DU/1998/1118 art. 26b | merytoryczna |
| e0092474 | [DU/1998/887 art. 111 ust. 2](../../../dane/ustawy/1998/1998-0887-o-systemie-ubezpieczen-spolecznych.md#L4571) | DU/1998/887 art. 39 ust. 2 | bez skutku |
| e0092484 | [DU/1998/887 art. 111 ust. 9](../../../dane/ustawy/1998/1998-0887-o-systemie-ubezpieczen-spolecznych.md#L4583) | DU/1998/887 art. 39 ust. 4 | bez skutku |
| e0092489 | [DU/1998/887 art. 112a ust. 2](../../../dane/ustawy/1998/1998-0887-o-systemie-ubezpieczen-spolecznych.md#L4593) | DU/1998/887 art. 18c ust. 11 pkt 6 | bez skutku |
| e0092494 | [DU/1998/887 art. 112a ust. 3](../../../dane/ustawy/1998/1998-0887-o-systemie-ubezpieczen-spolecznych.md#L4595) | DU/1998/887 art. 18c ust. 11 pkt 6 | bez skutku |
| e0092631 | [DU/1998/887 art. 127 pkt 3](../../../dane/ustawy/1998/1998-0887-o-systemie-ubezpieczen-spolecznych.md#L4703) | DU/1998/887 art. 39 ust. 4 | bez skutku |
| e0093397 | [DU/1998/930 art. 58](../../../dane/ustawy/1998/1998-0930-o-zryczaltowanym-podatku-dochodowym-od-niektorych-przychodow-osiaganych-przez-os.md#L1421) | DU/1998/930 art. 35 ust. 4 | bez skutku |
| e0097570 | [DU/1999/930 art. 56d § 1 pkt 1](../../../dane/ustawy/1999/1999-0930-kodeks-karny-skarbowy.md#L849) | DU/1992/86 art. 26 ust. 1ab | merytoryczna |
| e0101609 | [DU/2000/1037 art. 167 § 4](../../../dane/ustawy/2000/2000-1037-kodeks-spolek-handlowych.md#L1367) | DU/2000/1037 art. 167 § 3 | merytoryczna |
| e0103143 | [DU/2000/1037 art. 536 § 2](../../../dane/ustawy/2000/2000-1037-kodeks-spolek-handlowych.md#L6471) | DU/2000/1037 art. 536 § 3 | merytoryczna |
| e0103801 | [DU/2000/1099 art. 15 ust. 7](../../../dane/ustawy/2000/2000-1099-o-gieldach-towarowych.md#L465) | DU/2000/1099 art. 15 ust. 1 | merytoryczna |
| e0104076 | [DU/2000/1099 art. 53 ust. 1 pkt 4](../../../dane/ustawy/2000/2000-1099-o-gieldach-towarowych.md#L1019) | DU/2000/1099 art. 53 ust. 1 pkt 2a | merytoryczna |
| e0104319 | [DU/2000/1118 art. 16 ust. 1 pkt 4](../../../dane/ustawy/2000/2000-1118-o-repatriacji.md#L509) | DU/2006/1043 art. 16 ust. 1 pkt 3 | merytoryczna |
| e0104966 | [DU/2000/1158 art. 21 ust. 2](../../../dane/ustawy/2000/2000-1158-o-utworzeniu-polskiej-agencji-rozwoju-przedsiebiorczosci.md#L951) | DU/2000/1158 art. 14 ust. 8 | bez skutku |
| e0105541 | [DU/2000/1252 art. 29](../../../dane/ustawy/2000/2000-1252-o-funkcjonowaniu-bankow-spoldzielczych-ich-zrzeszaniu-sie-i-bankach-zrzeszajacyc.md#L675) | DU/2000/1252 art. 16 ust. 5 | bez skutku |
| e0105545 | [DU/2000/1252 art. 31](../../../dane/ustawy/2000/2000-1252-o-funkcjonowaniu-bankow-spoldzielczych-ich-zrzeszaniu-sie-i-bankach-zrzeszajacyc.md#L679) | DU/2000/1252 art. 12 | bez skutku |
| e0100074 | [DU/2000/718 art. 20b ust. 5](../../../dane/ustawy/2000/2000-0718-o-oglaszaniu-aktow-normatywnych-i-niektorych-innych-aktow-prawnych.md#L327) | DU/2000/718 art. 20b ust. 2 | merytoryczna |
| e0100124 | [DU/2000/718 art. 42b](../../../dane/ustawy/2000/2000-0718-o-oglaszaniu-aktow-normatywnych-i-niektorych-innych-aktow-prawnych.md#L517) | DU/2000/718 art. 15 ust. 3a | bez skutku |
| e0100126 | [DU/2000/718 art. 42b](../../../dane/ustawy/2000/2000-0718-o-oglaszaniu-aktow-normatywnych-i-niektorych-innych-aktow-prawnych.md#L517) | DU/2000/718 art. 20a | bez skutku |
| e0100381 | [DU/2000/948 art. 23 ust. 3](../../../dane/ustawy/2000/2000-0948-o-komercjalizacji-i-restrukturyzacji-przedsiebiorstwa-panstwowego-polskie-koleje.md#L405) | DU/2000/948 art. 28 ust. 1 pkt 1 | bez skutku |
| e0100724 | [DU/2000/948 art. 42 ust. 3](../../../dane/ustawy/2000/2000-0948-o-komercjalizacji-i-restrukturyzacji-przedsiebiorstwa-panstwowego-polskie-koleje.md#L1065) | DU/2000/948 art. 42 ust. 2 | merytoryczna |
| e0100890 | [DU/2000/948 art. 81 ust. 6](../../../dane/ustawy/2000/2000-0948-o-komercjalizacji-i-restrukturyzacji-przedsiebiorstwa-panstwowego-polskie-koleje.md#L1383) | DU/2000/948 art. 81 ust. 5 | bez skutku |
| e0118394 | [DU/2001/1070 art. 198 § 4](../../../dane/ustawy/2001/2001-1070-prawo-o-ustroju-sadow-powszechnych.md#L3847) | DU/2001/1070 art. 91 § 4 | bez skutku |
| e0118429 | [DU/2001/1070 art. 203 § 1](../../../dane/ustawy/2001/2001-1070-prawo-o-ustroju-sadow-powszechnych.md#L3875) | DU/2001/1070 art. 21 § 2 | bez skutku |
| e0118448 | [DU/2001/1070 art. 205a](../../../dane/ustawy/2001/2001-1070-prawo-o-ustroju-sadow-powszechnych.md#L3895) | DU/2001/1070 art. 149 § 1 pkt 4 | bez skutku |
| e0118471 | [DU/2001/1070 art. 212 pkt 1](../../../dane/ustawy/2001/2001-1070-prawo-o-ustroju-sadow-powszechnych.md#L3925) | DU/2001/1070 art. 91 § 2a | bez skutku |
| e0118476 | [DU/2001/1070 art. 212 pkt 2](../../../dane/ustawy/2001/2001-1070-prawo-o-ustroju-sadow-powszechnych.md#L3927) | DU/2001/1070 art. 13 § 2 pkt 4 | bez skutku |
| e0118478 | [DU/2001/1070 art. 212 pkt 2](../../../dane/ustawy/2001/2001-1070-prawo-o-ustroju-sadow-powszechnych.md#L3927) | DU/2001/1070 art. 91 § 3 | bez skutku |
| e0118479 | [DU/2001/1070 art. 212 pkt 2](../../../dane/ustawy/2001/2001-1070-prawo-o-ustroju-sadow-powszechnych.md#L3927) | DU/2001/1070 art. 91 § 4 | bez skutku |
| e0122267 | [DU/2001/1371 art. 14a ust. 4](../../../dane/ustawy/2001/2001-1371-o-transporcie-drogowym.md#L965) | DU/2001/1371 art. 14a ust. 5 | merytoryczna |
| e0122328 | [DU/2001/1371 art. 18 ust. 1 pkt 1 lit. c](../../../dane/ustawy/2001/2001-1371-o-transporcie-drogowym.md#L1175) | DU/2001/1371 art. 4 pkt 7a | merytoryczna |
| e0122329 | [DU/2001/1371 art. 18 ust. 1 pkt 1 lit. c](../../../dane/ustawy/2001/2001-1371-o-transporcie-drogowym.md#L1177) | DU/2001/1371 art. 4 pkt 7a lit. a | merytoryczna |
| e0122331 | [DU/2001/1371 art. 18 ust. 1 pkt 1 lit. d](../../../dane/ustawy/2001/2001-1371-o-transporcie-drogowym.md#L1181) | DU/2001/1371 art. 4 pkt 7a | merytoryczna |
| e0123648 | [DU/2001/1371 art. 110](../../../dane/ustawy/2001/2001-1371-o-transporcie-drogowym.md#L4971) | DU/2001/1371 art. 82 | bez skutku |
| e0125871 | [DU/2001/1381 art. 116 ust. 2](../../../dane/ustawy/2001/2001-1381-prawo-farmaceutyczne.md#L7081) | DU/2001/1381 art. 65 ust. 8 | merytoryczna |
| e0107539 | [DU/2001/18 art. 81](../../../dane/ustawy/2001/2001-0018-prawo-atomowe.md#L5605) | DU/2001/18 art. 92 ust. 3 | merytoryczna |
| e0108617 | [DU/2001/42 art. 63 pkt 2](../../../dane/ustawy/2001/2001-0042-o-samorzadach-zawodowych-architektow-oraz-inzynierow-budownictwa.md#L967) | DU/2001/42 art. 5 ust. 3 pkt 6 | bez skutku |
| e0109452 | [DU/2001/43 art. 70 ust. 2](../../../dane/ustawy/2001/2001-0043-o-zegludze-srodladowej.md#L2779) | DU/2001/43 art. 70 ust. 3 | merytoryczna |
| e0109804 | [DU/2001/44 art. 30c](../../../dane/ustawy/2001/2001-0044-o-jakosci-handlowej-artykulow-rolno-spozywczych.md#L1403) | DU/2001/44 art. 25 ust. 6 | merytoryczna |
| e0111836 | [DU/2001/574 art. 24 ust. 1](../../../dane/ustawy/2001/2001-0574-o-wykonywaniu-budzetu-panstwa-w-roku-2001-oraz-o-zmianie-ustawy-o-dochodach-jedn.md#L227) | DU/1981/122 art. 49 ust. 3 | bez skutku |
| e0114806 | [DU/2001/636 art. 34](../../../dane/ustawy/2001/2001-0636-prawo-o-miarach.md#L1155) | DU/2001/636 art. 16 pkt 10 | bez skutku |
| e0114808 | [DU/2001/636 art. 34](../../../dane/ustawy/2001/2001-0636-prawo-o-miarach.md#L1155) | DU/2001/636 art. 26 ust. 1 pkt 5 | bez skutku |
| e0114805 | [DU/2001/636 art. 34](../../../dane/ustawy/2001/2001-0636-prawo-o-miarach.md#L1155) | DU/2001/636 art. 9 pkt 8 | bez skutku |
| e0115518 | [DU/2001/733 art. 40](../../../dane/ustawy/2001/2001-0733-o-ochronie-praw-lokatorow-mieszkaniowym-zasobie-gminy-i-o-zmianie-kodeksu-cywiln.md#L899) | DU/2001/733 art. 18 ust. 4 | bez skutku |
| e0115615 | [DU/2001/734 art. 21 pkt 1](../../../dane/ustawy/2001/2001-0734-o-dodatkach-mieszkaniowych.md#L345) | DU/2001/734 art. 10 ust. 7 | bez skutku |
| e0115614 | [DU/2001/734 art. 21 pkt 1](../../../dane/ustawy/2001/2001-0734-o-dodatkach-mieszkaniowych.md#L345) | DU/2001/734 art. 6 ust. 2 | bez skutku |
| e0115616 | [DU/2001/734 art. 21 pkt 2](../../../dane/ustawy/2001/2001-0734-o-dodatkach-mieszkaniowych.md#L347) | DU/2001/734 art. 14 | bez skutku |
| e0116780 | [DU/2001/811 art. 44a ust. 2](../../../dane/ustawy/2001/2001-0811-o-mikroorganizmach-i-organizmach-genetycznie-zmodyfikowanych.md#L1405) | DU/2001/811 art. 41 ust. 1 | merytoryczna |
| e0135185 | [DU/2002/1301 art. 25a ust. 2 pkt 2](../../../dane/ustawy/2002/2002-1301-o-stanie-wojennym-oraz-o-kompetencjach-naczelnego-dowodcy-sil-zbrojnych-i-zasada.md#L307) | DU/2002/1301 art. 25a ust. 2 pkt 4 | merytoryczna |
| e0135186 | [DU/2002/1301 art. 25a ust. 2 pkt 3](../../../dane/ustawy/2002/2002-1301-o-stanie-wojennym-oraz-o-kompetencjach-naczelnego-dowodcy-sil-zbrojnych-i-zasada.md#L309) | DU/2002/1301 art. 25a ust. 2 pkt 4 | merytoryczna |
| e0135414 | [DU/2002/1360 art. 65 ust. 3](../../../dane/ustawy/2002/2002-1360-o-systemie-oceny-zgodnosci.md#L777) | DU/2002/1360 art. 43 | bez skutku |
| e0135571 | [DU/2002/1661 art. 16 ust. 1 pkt 1 lit. f](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L137) | DU/2000/1037 art. 585 | merytoryczna |
| e0135628 | [DU/2002/1661 art. 16 ust. 1 pkt 3 lit. b](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L181) | DU/2004/2135 art. 192b | merytoryczna |
| e0135629 | [DU/2002/1661 art. 16 ust. 1 pkt 3 lit. b](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L181) | DU/2004/2135 art. 192c | merytoryczna |
| e0135755 | [DU/2002/1661 art. 16 ust. 2 pkt 1](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L259) | DU/1999/930 art. 58 § 2 | merytoryczna |
| e0135756 | [DU/2002/1661 art. 16 ust. 2 pkt 1](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L259) | DU/1999/930 art. 58 § 3 | merytoryczna |
| e0135798 | [DU/2002/1661 art. 16 ust. 2 pkt 1](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L259) | DU/1999/930 art. 75 § 1 | merytoryczna |
| e0135799 | [DU/2002/1661 art. 16 ust. 2 pkt 1](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L259) | DU/1999/930 art. 75 § 2 | merytoryczna |
| e0135847 | [DU/2002/1661 art. 16 ust. 2 pkt 3](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L269) | DU/1999/930 art. 105 § 1 | merytoryczna |
| e0135848 | [DU/2002/1661 art. 16 ust. 2 pkt 3](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L269) | DU/1999/930 art. 106 § 1 | merytoryczna |
| e0135849 | [DU/2002/1661 art. 16 ust. 2 pkt 3](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L269) | DU/1999/930 art. 106a § 1 | merytoryczna |
| e0135850 | [DU/2002/1661 art. 16 ust. 2 pkt 3](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L269) | DU/1999/930 art. 106b § 1 | merytoryczna |
| e0135853 | [DU/2002/1661 art. 16 ust. 2 pkt 3](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L269) | DU/1999/930 art. 106i § 1 | merytoryczna |
| e0135840 | [DU/2002/1661 art. 16 ust. 2 pkt 3](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L269) | DU/1999/930 art. 98 § 1 | merytoryczna |
| e0135841 | [DU/2002/1661 art. 16 ust. 2 pkt 3](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L269) | DU/1999/930 art. 99 § 1 | merytoryczna |
| e0135842 | [DU/2002/1661 art. 16 ust. 2 pkt 3](../../../dane/ustawy/2002/2002-1661-o-odpowiedzialnosci-podmiotow-zbiorowych-za-czyny-zabronione-pod-grozba-kary.md#L269) | DU/1999/930 art. 99 § 2 | merytoryczna |
| e0136320 | [DU/2002/1800 art. 5 ust. 2](../../../dane/ustawy/2002/2002-1800-o-pomocy-publicznej-dla-przedsiebiorcow-o-szczegolnym-znaczeniu-dla-rynku-pracy.md#L83) | DU/2002/1800 art. 56 ust. 1 | bez skutku |
| e0136492 | [DU/2002/1800 art. 58 pkt 1](../../../dane/ustawy/2002/2002-1800-o-pomocy-publicznej-dla-przedsiebiorcow-o-szczegolnym-znaczeniu-dla-rynku-pracy.md#L749) | DU/2002/1800 art. 56 ust. 1 | bez skutku |
| e0136568 | [DU/2002/1956 art. 2 pkt 10](../../../dane/ustawy/2002/2002-1956-o-restrukturyzacji-zobowiazan-koncesyjnych-operatorow-stacjonarnych-publicznych.md#L69) | DU/1997/926 art. 67 | merytoryczna |
| e0136653 | [DU/2002/1956 art. 12 ust. 9](../../../dane/ustawy/2002/2002-1956-o-restrukturyzacji-zobowiazan-koncesyjnych-operatorow-stacjonarnych-publicznych.md#L269) | DU/1997/926 art. 67 | merytoryczna |
| e0136670 | [DU/2002/1956 art. 14 ust. 3](../../../dane/ustawy/2002/2002-1956-o-restrukturyzacji-zobowiazan-koncesyjnych-operatorow-stacjonarnych-publicznych.md#L291) | DU/1997/926 art. 67 | merytoryczna |
| e0128079 | [DU/2002/676 art. 39 ust. 6](../../../dane/ustawy/2002/2002-0676-o-agencji-bezpieczenstwa-wewnetrznego-oraz-agencji-wywiadu.md#L1067) | DU/1997/553 art. 105 § 1 | merytoryczna |
| e0145085 | [DU/2003/1152 art. 162](../../../dane/ustawy/2003/2003-1152-o-ubezpieczeniach-obowiazkowych-ubezpieczeniowym-funduszu-gwarancyjnym-i-polskim.md#L2173) | DU/2003/1152 art. 3 ust. 2 | bez skutku |
| e0145104 | [DU/2003/1152 art. 163 pkt 1](../../../dane/ustawy/2003/2003-1152-o-ubezpieczeniach-obowiazkowych-ubezpieczeniowym-funduszu-gwarancyjnym-i-polskim.md#L2177) | DU/2003/1152 art. 123 pkt 3 | bez skutku |
| e0145108 | [DU/2003/1152 art. 163 pkt 1](../../../dane/ustawy/2003/2003-1152-o-ubezpieczeniach-obowiazkowych-ubezpieczeniowym-funduszu-gwarancyjnym-i-polskim.md#L2177) | DU/2003/1152 art. 135 ust. 2 | bez skutku |
| e0145109 | [DU/2003/1152 art. 163 pkt 1](../../../dane/ustawy/2003/2003-1152-o-ubezpieczeniach-obowiazkowych-ubezpieczeniowym-funduszu-gwarancyjnym-i-polskim.md#L2177) | DU/2003/1152 art. 135 ust. 3 | bez skutku |
| e0145110 | [DU/2003/1152 art. 163 pkt 1](../../../dane/ustawy/2003/2003-1152-o-ubezpieczeniach-obowiazkowych-ubezpieczeniowym-funduszu-gwarancyjnym-i-polskim.md#L2177) | DU/2003/1152 art. 123 pkt 3 | bez skutku |
| e0145111 | [DU/2003/1152 art. 163 pkt 1](../../../dane/ustawy/2003/2003-1152-o-ubezpieczeniach-obowiazkowych-ubezpieczeniowym-funduszu-gwarancyjnym-i-polskim.md#L2177) | DU/2003/1152 art. 137 ust. 2 | bez skutku |
| e0148261 | [DU/2003/2255 art. 59a](../../../dane/ustawy/2003/2003-2255-o-swiadczeniach-rodzinnych.md#L1719) | DU/2003/2255 art. 11 | bez skutku |
| e0148262 | [DU/2003/2255 art. 59a](../../../dane/ustawy/2003/2003-2255-o-swiadczeniach-rodzinnych.md#L1719) | DU/2003/2255 art. 11 ust. 1 | bez skutku |
| e0148328 | [DU/2003/2273 art. 16 pkt 2](../../../dane/ustawy/2003/2003-2273-o-wspieraniu-rozwoju-obszarow-wiejskich-ze-srodkow-pochodzacych-z-sekcji-gwaranc.md#L169) | DU/2003/2273 art. 5 ust. 6 | bez skutku |
| e0137437 | [DU/2003/535 art. 206 ust. 2](../../../dane/ustawy/2003/2003-0535-prawo-upadlosciowe.md#L1703) | DU/2003/535 art. 206 ust. 1[1] | merytoryczna |
| e0138159 | [DU/2003/535 art. 491[2] ust. 1](../../../dane/ustawy/2003/2003-0535-prawo-upadlosciowe.md#L3853) | DU/2003/535 art. 168 ust. 3 | merytoryczna |
| e0138770 | [DU/2003/592 art. 19](../../../dane/ustawy/2003/2003-0592-o-ksztaltowaniu-ustroju-rolnego.md#L1023) | DU/2003/592 art. 7 ust. 3 | bez skutku |
| e0160747 | [DU/2004/1291 art. 63 pkt 2](../../../dane/ustawy/2004/2004-1291-o-postepowaniu-w-sprawach-dotyczacych-pomocy-publicznej.md#L559) | DU/2004/1291 art. 5 ust. 2 | bez skutku |
| e0165599 | [DU/2004/1546 art. 331](../../../dane/ustawy/2004/2004-1546-o-funduszach-inwestycyjnych-i-zarzadzaniu-alternatywnymi-funduszami-inwestycyjny.md#L11051) | DU/2004/1546 art. 61 ust. 3 | bez skutku |
| e0165785 | [DU/2004/2135 art. 11 ust. 1 pkt 4a](../../../dane/ustawy/2004/2004-2135-o-swiadczeniach-opieki-zdrowotnej-finansowanych-ze-srodkow-publicznych.md#L503) | DU/2004/2135 art. 97 ust. 8 | merytoryczna |
| e0169447 | [DU/2004/2135 art. 106 ust. 10 pkt 5](../../../dane/ustawy/2004/2004-2135-o-swiadczeniach-opieki-zdrowotnej-finansowanych-ze-srodkow-publicznych.md#L7485) | DU/2004/2135 art. 21 | merytoryczna |
| e0149190 | [DU/2004/287 art. 43 pkt 2](../../../dane/ustawy/2004/2004-0287-o-inspekcji-weterynaryjnej.md#L1801) | DU/2004/287 art. 12 ust. 5 | bez skutku |
| e0149582 | [DU/2004/386 art. 59](../../../dane/ustawy/2004/2004-0386-o-organizacji-niektorych-rynkow-rolnych.md#L1107) | DU/2004/386 art. 12 ust. 2 | bez skutku |
| e0149583 | [DU/2004/386 art. 59](../../../dane/ustawy/2004/2004-0386-o-organizacji-niektorych-rynkow-rolnych.md#L1107) | DU/2004/386 art. 16 | bez skutku |
| e0149584 | [DU/2004/386 art. 59](../../../dane/ustawy/2004/2004-0386-o-organizacji-niektorych-rynkow-rolnych.md#L1107) | DU/2004/386 art. 17 | bez skutku |
| e0154651 | [DU/2004/535 art. 146k ust. 2](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L9859) | DU/2004/535 art. 106h ust. 2 | bez skutku |
| e0154680 | [DU/2004/535 art. 151 ust. 1](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L9879) | DU/2004/535 art. 24 ust. 2 | bez skutku |
| e0154683 | [DU/2004/535 art. 151 ust. 2](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L9881) | DU/2004/535 art. 24 ust. 3 | bez skutku |
| e0154692 | [DU/2004/535 art. 153 ust. 1](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L9887) | DU/2004/535 art. 29 ust. 6 | bez skutku |
| e0154693 | [DU/2004/535 art. 153 ust. 1](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L9887) | DU/2004/535 art. 29 ust. 7 | bez skutku |
| e0154694 | [DU/2004/535 art. 153 ust. 2](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L9889) | DU/2004/535 art. 29 ust. 8 | bez skutku |
| e0154720 | [DU/2004/535 art. 159](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L9911) | DU/2004/535 art. 23 ust. 6 | bez skutku |
| e0154721 | [DU/2004/535 art. 159](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L9911) | DU/2004/535 art. 24 ust. 5 | bez skutku |
| e0154818 | [DU/2004/535 art. 176 pkt 1](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L10015) | DU/2004/535 art. 23 ust. 17 | bez skutku |
| e0154816 | [DU/2004/535 art. 176 pkt 1](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L10015) | DU/2004/535 art. 23 ust. 5 | bez skutku |
| e0154817 | [DU/2004/535 art. 176 pkt 1](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L10015) | DU/2004/535 art. 23 ust. 6 | bez skutku |
| e0154819 | [DU/2004/535 art. 176 pkt 1](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L10015) | DU/2004/535 art. 24 ust. 4 | bez skutku |
| e0154820 | [DU/2004/535 art. 176 pkt 1](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L10015) | DU/2004/535 art. 24 ust. 5 | bez skutku |
| e0155055 | [DU/2004/535 art. 176 pkt 3](../../../dane/ustawy/2004/2004-0535-o-podatku-od-towarow-i-uslug.md#L10019) | DU/2004/535 art. 95 | bez skutku |
| e0155371 | [DU/2004/593 art. 18 ust. 2](../../../dane/ustawy/2004/2004-0593-o-pomocy-spolecznej.md#L477) | DU/2004/593 art. 18 ust. 1 pkt 1 | merytoryczna |
| e0156393 | [DU/2004/593 art. 161 pkt 3](../../../dane/ustawy/2004/2004-0593-o-pomocy-spolecznej.md#L3759) | DU/2004/593 art. 86 ust. 2 | bez skutku |
| e0175218 | [DU/2005/1485 art. 86](../../../dane/ustawy/2005/2005-1485-o-przeciwdzialaniu-narkomanii.md#L2329) | DU/2005/1485 art. 27 ust. 1 | bez skutku |
| e0175254 | [DU/2005/1485 art. 89](../../../dane/ustawy/2005/2005-1485-o-przeciwdzialaniu-narkomanii.md#L2337) | DU/2005/1485 art. 12 ust. 4 | bez skutku |
| e0175257 | [DU/2005/1485 art. 89](../../../dane/ustawy/2005/2005-1485-o-przeciwdzialaniu-narkomanii.md#L2337) | DU/2005/1485 art. 24 ust. 6 | bez skutku |
| e0175258 | [DU/2005/1485 art. 89](../../../dane/ustawy/2005/2005-1485-o-przeciwdzialaniu-narkomanii.md#L2337) | DU/2005/1485 art. 27 ust. 12 | bez skutku |
| e0175259 | [DU/2005/1485 art. 89](../../../dane/ustawy/2005/2005-1485-o-przeciwdzialaniu-narkomanii.md#L2337) | DU/2005/1485 art. 27 ust. 13 | bez skutku |
| e0182433 | [DU/2005/1538 art. 214 ust. 1](../../../dane/ustawy/2005/2005-1538-o-obrocie-instrumentami-finansowymi.md#L9467) | DU/2005/1538 art. 165 ust. 3 | merytoryczna |
| e0182455 | [DU/2005/1538 art. 215 ust. 1](../../../dane/ustawy/2005/2005-1538-o-obrocie-instrumentami-finansowymi.md#L9477) | DU/2005/1538 art. 166 ust. 1 pkt 2 | merytoryczna |
| e0182456 | [DU/2005/1538 art. 215 ust. 1](../../../dane/ustawy/2005/2005-1538-o-obrocie-instrumentami-finansowymi.md#L9477) | DU/2005/1538 art. 166 ust. 1 pkt 3 | merytoryczna |
| e0182501 | [DU/2005/1538 art. 219 ust. 1](../../../dane/ustawy/2005/2005-1538-o-obrocie-instrumentami-finansowymi.md#L9509) | DU/2005/1538 art. 172 | bez skutku |
| e0184195 | [DU/2005/1539 art. 97 ust. 1 pkt 12](../../../dane/ustawy/2005/2005-1539-o-ofercie-publicznej-i-warunkach-wprowadzania-instrumentow-finansowych-do-zorgan.md#L2481) | DU/2005/1539 art. 97 ust. 1 pkt 1 | merytoryczna |
| e0184252 | [DU/2005/1539 art. 97 ust. 1h](../../../dane/ustawy/2005/2005-1539-o-ofercie-publicznej-i-warunkach-wprowadzania-instrumentow-finansowych-do-zorgan.md#L2523) | DU/2005/1539 art. 97 ust. 1 pkt 1 | merytoryczna |
| e0184430 | [DU/2005/1539 art. 128 ust. 7](../../../dane/ustawy/2005/2005-1539-o-ofercie-publicznej-i-warunkach-wprowadzania-instrumentow-finansowych-do-zorgan.md#L2721) | DU/2005/1539 art. 47 ust. 1 | bez skutku |
| e0172531 | [DU/2005/719 art. 3 pkt 7](../../../dane/ustawy/2005/2005-0719-nadzorze-uzupelniajacym-nad-instytucjami-kredytowymi-zakladami-ubezpieczen-zakla.md#L151) | DU/2000/1037 art. 7 § 1 | merytoryczna |
| e0172548 | [DU/2005/719 art. 3 pkt 15 lit. c](../../../dane/ustawy/2005/2005-0719-nadzorze-uzupelniajacym-nad-instytucjami-kredytowymi-zakladami-ubezpieczen-zakla.md#L175) | DU/2000/1037 art. 7 § 1 | merytoryczna |
| e0172553 | [DU/2005/719 art. 4 ust. 1 pkt 1 lit. a](../../../dane/ustawy/2005/2005-0719-nadzorze-uzupelniajacym-nad-instytucjami-kredytowymi-zakladami-ubezpieczen-zakla.md#L215) | DU/2000/1037 art. 7 § 1 | merytoryczna |
| e0172615 | [DU/2005/719 art. 19 pkt 3](../../../dane/ustawy/2005/2005-0719-nadzorze-uzupelniajacym-nad-instytucjami-kredytowymi-zakladami-ubezpieczen-zakla.md#L365) | DU/2000/1037 art. 7 § 1 | merytoryczna |
| e0172648 | [DU/2005/719 art. 42 ust. 2](../../../dane/ustawy/2005/2005-0719-nadzorze-uzupelniajacym-nad-instytucjami-kredytowymi-zakladami-ubezpieczen-zakla.md#L505) | DU/2005/1538 art. 98a ust. 12a | merytoryczna |
| e0172694 | [DU/2005/719 art. 57 ust. 1 pkt 1](../../../dane/ustawy/2005/2005-0719-nadzorze-uzupelniajacym-nad-instytucjami-kredytowymi-zakladami-ubezpieczen-zakla.md#L601) | DU/2005/1538 art. 98a ust. 12a | merytoryczna |
| e0189354 | [DU/2006/1045 art. 37 ust. 4 pkt 2](../../../dane/ustawy/2006/2006-1045-o-paszach.md#L679) | DU/2006/1045 art. 37 ust. 3 | merytoryczna |
| e0189565 | [DU/2006/1076 art. 4a ust. 3](../../../dane/ustawy/2006/2006-1076-o-przekazaniu-srodkow-finansowych-swiadczeniodawcom-na-wzrost-wynagrodzen.md#L111) | DU/2006/1076 art. 5 ust. 10 | bez skutku |
| e0189633 | [DU/2006/1076 art. 10a](../../../dane/ustawy/2006/2006-1076-o-przekazaniu-srodkow-finansowych-swiadczeniodawcom-na-wzrost-wynagrodzen.md#L173) | DU/2006/1076 art. 5 ust. 10 | bez skutku |
| e0189685 | [DU/2006/1076 art. 10d ust. 3](../../../dane/ustawy/2006/2006-1076-o-przekazaniu-srodkow-finansowych-swiadczeniodawcom-na-wzrost-wynagrodzen.md#L207) | DU/2006/1076 art. 5 ust. 10 | bez skutku |
| e0189734 | [DU/2006/1076 art. 10g ust. 3](../../../dane/ustawy/2006/2006-1076-o-przekazaniu-srodkow-finansowych-swiadczeniodawcom-na-wzrost-wynagrodzen.md#L229) | DU/2006/1076 art. 5 ust. 10 | merytoryczna |
| e0192877 | [DU/2006/1199 art. 35b pkt 1](../../../dane/ustawy/2006/2006-1199-o-biokomponentach-i-biopaliwach-cieklych.md#L2533) | DU/2006/1199 art. 23 ust. 1a | bez skutku |
| e0192881 | [DU/2006/1199 art. 35d ust. 1 pkt 1](../../../dane/ustawy/2006/2006-1199-o-biokomponentach-i-biopaliwach-cieklych.md#L2557) | DU/2006/1199 art. 23 ust. 1a | bez skutku |
| e0193210 | [DU/2006/1200 art. 35a pkt 7](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1057) | DU/2006/1200 art. 30b ust. 1 | merytoryczna |
| e0193211 | [DU/2006/1200 art. 35a pkt 7](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1057) | DU/2006/1200 art. 30b ust. 2 | merytoryczna |
| e0193230 | [DU/2006/1200 art. 35b ust. 1](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1079) | DU/2006/1200 art. 30b | merytoryczna |
| e0193255 | [DU/2006/1200 art. 35c ust. 3](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1095) | DU/2006/1200 art. 30b ust. 1 | merytoryczna |
| e0193256 | [DU/2006/1200 art. 35c ust. 3](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1095) | DU/2006/1200 art. 30b ust. 2 | merytoryczna |
| e0193257 | [DU/2006/1200 art. 35c ust. 3](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1097) | DU/2006/1200 art. 30b ust. 1 | merytoryczna |
| e0193258 | [DU/2006/1200 art. 35c ust. 3](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1097) | DU/2006/1200 art. 30b ust. 2 | merytoryczna |
| e0193293 | [DU/2006/1200 art. 37a ust. 1](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1139) | DU/2006/1200 art. 30b ust. 1 | bez skutku |
| e0193294 | [DU/2006/1200 art. 37a ust. 1](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1139) | DU/2006/1200 art. 30b ust. 2 | bez skutku |
| e0193298 | [DU/2006/1200 art. 37a ust. 3](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1151) | DU/2006/1200 art. 30b ust. 2 pkt 2 | bez skutku |
| e0193300 | [DU/2006/1200 art. 37a ust. 4 pkt 4](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1171) | DU/2006/1200 art. 30b ust. 1 | bez skutku |
| e0193301 | [DU/2006/1200 art. 37a ust. 4 pkt 4](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1171) | DU/2006/1200 art. 30b ust. 2 | bez skutku |
| e0193302 | [DU/2006/1200 art. 37a ust. 4 pkt 4](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1173) | DU/2006/1200 art. 30b ust. 1 | bez skutku |
| e0193303 | [DU/2006/1200 art. 37a ust. 4 pkt 4](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1173) | DU/2006/1200 art. 30b ust. 2 | bez skutku |
| e0193305 | [DU/2006/1200 art. 37a ust. 5](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1175) | DU/2006/1200 art. 30b ust. 1 | bez skutku |
| e0193306 | [DU/2006/1200 art. 37a ust. 5](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1175) | DU/2006/1200 art. 30b ust. 2 | bez skutku |
| e0193307 | [DU/2006/1200 art. 37a ust. 6](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1177) | DU/2006/1200 art. 30b ust. 1 | bez skutku |
| e0193308 | [DU/2006/1200 art. 37a ust. 6](../../../dane/ustawy/2006/2006-1200-o-systemie-monitorowania-i-kontrolowania-jakosci-paliw.md#L1177) | DU/2006/1200 art. 30b ust. 2 | bez skutku |
| e0193615 | [DU/2006/1225 art. 67 ust. 1 pkt 5](../../../dane/ustawy/2006/2006-1225-o-bezpieczenstwie-zywnosci-i-zywienia.md#L1585) | DU/2006/1225 art. 64 ust. 3 pkt 3 | merytoryczna |
| e0193867 | [DU/2006/1225 art. 126 ust. 1](../../../dane/ustawy/2006/2006-1225-o-bezpieczenstwie-zywnosci-i-zywienia.md#L2135) | DU/2006/1225 art. 50 ust. 1 | bez skutku |
| e0194468 | [DU/2006/1410 art. 21 ust. 16](../../../dane/ustawy/2006/2006-1410-o-panstwowym-ratownictwie-medycznym.md#L955) | DU/2006/1410 art. 21 ust. 3 pkt 5 | merytoryczna |
| e0194895 | [DU/2006/1410 art. 56a ust. 1](../../../dane/ustawy/2006/2006-1410-o-panstwowym-ratownictwie-medycznym.md#L2205) | DU/2006/1410 art. 46 ust. 3 | bez skutku |
| e0194904 | [DU/2006/1410 art. 58 ust. 1](../../../dane/ustawy/2006/2006-1410-o-panstwowym-ratownictwie-medycznym.md#L2245) | DU/2006/1410 art. 12 | merytoryczna |
| e0194922 | [DU/2006/1410 art. 67 pkt 2](../../../dane/ustawy/2006/2006-1410-o-panstwowym-ratownictwie-medycznym.md#L2275) | DU/2006/1410 art. 49 | bez skutku |
| e0196621 | [DU/2006/1658 art. 51 ust. 2](../../../dane/ustawy/2006/2006-1658-o-zasadach-prowadzenia-polityki-rozwoju.md#L2669) | DU/2006/1658 art. 11 | bez skutku |
| e0196922 | [DU/2006/1829 art. 18 ust. 1](../../../dane/ustawy/2006/2006-1829-o-polskiej-agencji-zeglugi-powietrznej.md#L415) | DU/2002/1112 art. 129 | bez skutku |
| e0185717 | [DU/2006/550 art. 25 ust. 1](../../../dane/ustawy/2006/2006-0550-o-informowaniu-pracownikow-i-przeprowadzaniu-z-nimi-konsultacji.md#L263) | DU/2006/550 art. 4 ust. 1 | bez skutku |
| e0185718 | [DU/2006/550 art. 25 ust. 1](../../../dane/ustawy/2006/2006-0550-o-informowaniu-pracownikow-i-przeprowadzaniu-z-nimi-konsultacji.md#L263) | DU/2006/550 art. 4 ust. 3 | bez skutku |
| e0185720 | [DU/2006/550 art. 25 ust. 2](../../../dane/ustawy/2006/2006-0550-o-informowaniu-pracownikow-i-przeprowadzaniu-z-nimi-konsultacji.md#L263) | DU/2006/550 art. 4 ust. 3 | bez skutku |
| e0185725 | [DU/2006/550 art. 26 ust. 2 pkt 1](../../../dane/ustawy/2006/2006-0550-o-informowaniu-pracownikow-i-przeprowadzaniu-z-nimi-konsultacji.md#L271) | DU/2006/550 art. 4 ust. 1 | bez skutku |
| e0185726 | [DU/2006/550 art. 26 ust. 2 pkt 1](../../../dane/ustawy/2006/2006-0550-o-informowaniu-pracownikow-i-przeprowadzaniu-z-nimi-konsultacji.md#L271) | DU/2006/550 art. 4 ust. 3 | bez skutku |
| e0185727 | [DU/2006/550 art. 26 ust. 2 pkt 2](../../../dane/ustawy/2006/2006-0550-o-informowaniu-pracownikow-i-przeprowadzaniu-z-nimi-konsultacji.md#L273) | DU/2006/550 art. 4 ust. 3 | bez skutku |
| e0185062 | [DU/2006/61 art. 12 pkt 4](../../../dane/ustawy/2006/2006-0061-o-funduszu-kolejowym.md#L267) | DU/2006/61 art. 7 ust. 6 | merytoryczna |
| e0185762 | [DU/2006/651 art. 6 ust. 1 pkt 5](../../../dane/ustawy/2006/2006-0651-o-spoldzielniach-socjalnych.md#L131) | DU/2003/2255 art. 16a ust. 1 | merytoryczna |
| e0203036 | [DU/2007/1033 art. 51](../../../dane/ustawy/2007/2007-1033-o-nawozach-i-nawozeniu.md#L1139) | DU/2007/1033 art. 18 ust. 7 | bez skutku |
| e0203041 | [DU/2007/1033 art. 53](../../../dane/ustawy/2007/2007-1033-o-nawozach-i-nawozeniu.md#L1143) | DU/2007/1033 art. 25 ust. 1 | bez skutku |
| e0203042 | [DU/2007/1033 art. 53](../../../dane/ustawy/2007/2007-1033-o-nawozach-i-nawozeniu.md#L1143) | DU/2007/1033 art. 25 ust. 2 | bez skutku |
| e0203388 | [DU/2007/1170 art. 46 pkt 1](../../../dane/ustawy/2007/2007-1170-o-udziale-rzeczypospolitej-polskiej-w-systemie-informacyjnym-schengen-oraz-wizow.md#L879) | DU/2007/1170 art. 13 | bez skutku |
| e0197906 | [DU/2007/136 art. 9 ust. 3](../../../dane/ustawy/2007/2007-0136-o-drogowych-spolkach-specjalnego-przeznaczenia.md#L187) | DU/2007/136 art. 4 ust. 2 pkt 8a | merytoryczna |
| e0203938 | [DU/2007/1367 art. 10 ust. 1](../../../dane/ustawy/2007/2007-1367-o-zasadach-nabywania-od-skarbu-panstwa-akcji-w-procesie-konsolidacji-spolek-sekt.md#L125) | DU/2000/1037 art. 336 § 1 | bez skutku |
| e0203939 | [DU/2007/1367 art. 10 ust. 1](../../../dane/ustawy/2007/2007-1367-o-zasadach-nabywania-od-skarbu-panstwa-akcji-w-procesie-konsolidacji-spolek-sekt.md#L125) | DU/2000/1037 art. 336 § 2 | bez skutku |
| e0204063 | [DU/2007/1378 art. 15 ust. 10 pkt 1](../../../dane/ustawy/2007/2007-1378-o-pomocy-osobom-uprawnionym-do-alimentow.md#L679) | DU/2005/565 art. 13 ust. 2 pkt 2 lit. a | merytoryczna |
| e0204192 | [DU/2007/1378 art. 48 pkt 1](../../../dane/ustawy/2007/2007-1378-o-pomocy-osobom-uprawnionym-do-alimentow.md#L1035) | DU/2007/1378 art. 12 ust. 3a | bez skutku |
| e0202057 | [DU/2007/590 art. 34 ust. 1](../../../dane/ustawy/2007/2007-0590-o-zarzadzaniu-kryzysowym.md#L2805) | DU/2007/590 art. 5 ust. 1 | bez skutku |
| e0202058 | [DU/2007/590 art. 34 ust. 1](../../../dane/ustawy/2007/2007-0590-o-zarzadzaniu-kryzysowym.md#L2805) | DU/2007/590 art. 6 ust. 2 | bez skutku |
| e0202061 | [DU/2007/590 art. 34 ust. 2](../../../dane/ustawy/2007/2007-0590-o-zarzadzaniu-kryzysowym.md#L2807) | DU/2007/590 art. 5 ust. 2 pkt 1 lit. a | bez skutku |
| e0202444 | [DU/2007/905 art. 28 ust. 1 pkt 4](../../../dane/ustawy/2007/2007-0905-o-zasadach-pokrywania-kosztow-powstalych-u-wytworcow-w-zwiazku-z-przedterminowym.md#L551) | DU/2007/905 art. 44 ust. 1 | merytoryczna |
| e0202585 | [DU/2007/905 art. 42 ust. 5](../../../dane/ustawy/2007/2007-0905-o-zasadach-pokrywania-kosztow-powstalych-u-wytworcow-w-zwiazku-z-przedterminowym.md#L815) | DU/2004/535 art. 29 ust. 1 | merytoryczna |
| e0202598 | [DU/2007/905 art. 45 ust. 5](../../../dane/ustawy/2007/2007-0905-o-zasadach-pokrywania-kosztow-powstalych-u-wytworcow-w-zwiazku-z-przedterminowym.md#L871) | DU/2004/535 art. 29 ust. 1 | merytoryczna |
| e0202668 | [DU/2007/905 art. 61](../../../dane/ustawy/2007/2007-0905-o-zasadach-pokrywania-kosztow-powstalych-u-wytworcow-w-zwiazku-z-przedterminowym.md#L1059) | DU/2007/905 art. 16 pkt 1 | bez skutku |
| e0202669 | [DU/2007/905 art. 61](../../../dane/ustawy/2007/2007-0905-o-zasadach-pokrywania-kosztow-powstalych-u-wytworcow-w-zwiazku-z-przedterminowym.md#L1059) | DU/2007/905 art. 16 pkt 2 | bez skutku |
| e0209122 | [DU/2008/1505 art. 196 ust. 3](../../../dane/ustawy/2008/2008-1505-o-sluzbie-cywilnej.md#L1601) | DU/2008/1505 art. 61 | bez skutku |
| e0209258 | [DU/2008/1505 art. 204 ust. 1](../../../dane/ustawy/2008/2008-1505-o-sluzbie-cywilnej.md#L1671) | DU/2008/1505 art. 54 ust. 2 | bez skutku |
| e0209808 | [DU/2008/1569 art. 138 ust. 2](../../../dane/ustawy/2008/2008-1569-o-postepowaniu-kompensacyjnym-w-podmiotach-o-szczegolnym-znaczeniu-dla-polskiego.md#L1093) | DU/2003/535 art. 28 | merytoryczna |
| e0205546 | [DU/2008/865 art. 59 ust. 1](../../../dane/ustawy/2008/2008-0865-o-odpadach-wydobywczych.md#L969) | DU/2008/865 art. 31 ust. 7 | merytoryczna |
| e0205603 | [DU/2008/894 art. 5 ust. 8](../../../dane/ustawy/2008/2008-0894-o-szczegolnych-rozwiazaniach-dla-podatnikow-uzyskujacych-niektore-przychody-poza.md#L135) | DU/1997/926 art. 76 § 2 | bez skutku |
| e0219231 | [DU/2009/1240 art. 86a](../../../dane/ustawy/2009/2009-1240-o-finansach-publicznych.md#L2237) | DU/2009/1240 art. 86 ust. 1 pkt 1 | bez skutku |
| e0219548 | [DU/2009/1240 art. 112e](../../../dane/ustawy/2009/2009-1240-o-finansach-publicznych.md#L2873) | DU/2009/1240 art. 112a | bez skutku |
| e0219549 | [DU/2009/1240 art. 112e](../../../dane/ustawy/2009/2009-1240-o-finansach-publicznych.md#L2873) | DU/2009/1240 art. 112b | bez skutku |
| e0222007 | [DU/2009/1540 art. 15f ust. 10](../../../dane/ustawy/2009/2009-1540-o-grach-hazardowych.md#L473) | DU/2002/1270 art. 52 § 4 | merytoryczna |
| e0222444 | [DU/2009/1540 art. 132 ust. 1](../../../dane/ustawy/2009/2009-1540-o-grach-hazardowych.md#L2123) | DU/2009/1540 art. 26 | bez skutku |
| e0222446 | [DU/2009/1540 art. 132 ust. 1](../../../dane/ustawy/2009/2009-1540-o-grach-hazardowych.md#L2123) | DU/2009/1540 art. 25 ust. 8 | bez skutku |
| e0214749 | [DU/2009/157 art. 75](../../../dane/ustawy/2009/2009-0157-o-krajowej-szkole-sadownictwa-i-prokuratury.md#L1227) | DU/2009/157 art. 65 ust. 1 | bez skutku |
| e0222788 | [DU/2009/1708 art. 82 ust. 1](../../../dane/ustawy/2009/2009-1708-o-izbach-lekarskich.md#L1115) | DU/2009/1708 art. 63 ust. 1 pkt 1 | merytoryczna |
| e0222789 | [DU/2009/1708 art. 82 ust. 1](../../../dane/ustawy/2009/2009-1708-o-izbach-lekarskich.md#L1115) | DU/2009/1708 art. 63 ust. 1 pkt 2 | merytoryczna |
| e0214928 | [DU/2009/340 art. 6 ust. 1 pkt 6](../../../dane/ustawy/2009/2009-0340-o-szczegolnych-zasadach-przygotowania-i-realizacji-inwestycji-w-zakresie-lotnisk.md#L93) | DU/1991/131 art. 23a | merytoryczna |
| e0215503 | [DU/2009/419 art. 8a ust. 2](../../../dane/ustawy/2009/2009-0419-o-konsultantach-w-ochronie-zdrowia.md#L111) | DU/2009/419 art. 8a ust. 8b | merytoryczna |
| e0216734 | [DU/2009/666 art. 114a](../../../dane/ustawy/2009/2009-0666-o-bateriach-i-akumulatorach.md#L1023) | DU/2009/666 art. 72 ust. 2 | bez skutku |
| e0216759 | [DU/2009/666 art. 120 ust. 2](../../../dane/ustawy/2009/2009-0666-o-bateriach-i-akumulatorach.md#L1055) | DU/2009/666 art. 72 ust. 2 | bez skutku |
| e0216761 | [DU/2009/666 art. 121 ust. 1](../../../dane/ustawy/2009/2009-0666-o-bateriach-i-akumulatorach.md#L1057) | DU/2009/666 art. 69 ust. 2 | bez skutku |
| e0216762 | [DU/2009/666 art. 121 ust. 1](../../../dane/ustawy/2009/2009-0666-o-bateriach-i-akumulatorach.md#L1057) | DU/2009/666 art. 69 ust. 1 | bez skutku |
| e0216785 | [DU/2009/666 art. 122 pkt 3](../../../dane/ustawy/2009/2009-0666-o-bateriach-i-akumulatorach.md#L1067) | DU/2009/666 art. 79 | bez skutku |
| e0216813 | [DU/2009/666 art. 122 pkt 4](../../../dane/ustawy/2009/2009-0666-o-bateriach-i-akumulatorach.md#L1069) | DU/2009/666 art. 100 | bez skutku |
| e0216807 | [DU/2009/666 art. 122 pkt 4](../../../dane/ustawy/2009/2009-0666-o-bateriach-i-akumulatorach.md#L1069) | DU/2009/666 art. 82 | bez skutku |
| e0216810 | [DU/2009/666 art. 122 pkt 4](../../../dane/ustawy/2009/2009-0666-o-bateriach-i-akumulatorach.md#L1069) | DU/2009/666 art. 85 | bez skutku |
| e0216840 | [DU/2009/666 art. 122 pkt 7](../../../dane/ustawy/2009/2009-0666-o-bateriach-i-akumulatorach.md#L1075) | DU/2009/666 art. 66 | bez skutku |
| e0216842 | [DU/2009/666 art. 122 pkt 7](../../../dane/ustawy/2009/2009-0666-o-bateriach-i-akumulatorach.md#L1075) | DU/2009/666 art. 68 | bez skutku |
| e0229912 | [DU/2010/1228 art. 26 ust. 3](../../../dane/ustawy/2010/2010-1228-o-ochronie-informacji-niejawnych.md#L625) | DU/1997/926 art. 82 § 2 | merytoryczna |
| e0230385 | [DU/2010/1427 art. 8 pkt 24](../../../dane/ustawy/2010/2010-1427-o-ewidencji-ludnosci.md#L189) | DU/2022/583 art. 1 ust. 1 | merytoryczna |
| e0231049 | [DU/2010/1427 art. 44a ust. 7 pkt 3 lit. b](../../../dane/ustawy/2010/2010-1427-o-ewidencji-ludnosci.md#L1155) | DU/2005/565 art. 5 pkt 14 | merytoryczna |
| e0225225 | [DU/2010/523 art. 258 ust. 1](../../../dane/ustawy/2010/2010-0523-o-sluzbie-wieziennej.md#L5535) | DU/2010/523 art. 237 ust. 2 | merytoryczna |
| e0226720 | [DU/2010/619 art. 53 ust. 5](../../../dane/ustawy/2010/2010-0619-o-polskiej-akademii-nauk.md#L565) | DU/2010/619 art. 89 ust. 8 | merytoryczna |
| e0227477 | [DU/2010/674 art. 1 ust. 3](../../../dane/ustawy/2010/2010-0674-o-przywroceniu-terminu-do-wyplaty-swiadczen-pracowniczych-z-funduszu-gwarantowan.md#L37) | DU/2002/1287 art. 29 ust. 2 | merytoryczna |
| e0228924 | [DU/2010/857 art. 91 ust. 1 pkt 1a](../../../dane/ustawy/2010/2010-0857-o-sporcie.md#L1051) | DU/2010/857 art. 39 ust. 5 | bez skutku |
| e0228927 | [DU/2010/857 art. 91 ust. 1 pkt 1b](../../../dane/ustawy/2010/2010-0857-o-sporcie.md#L1053) | DU/2010/857 art. 40 ust. 4 | bez skutku |
| e0232091 | [DU/2011/112 art. 42 § 6a pkt 2](../../../dane/ustawy/2011/2011-0112-kodeks-wyborczy.md#L961) | DU/2005/565 art. 19e ust. 1 | merytoryczna |
| e0232321 | [DU/2011/112 art. 103a § 2b pkt 2](../../../dane/ustawy/2011/2011-0112-kodeks-wyborczy.md#L1709) | DU/2005/565 art. 19e ust. 1 | merytoryczna |
| e0232806 | [DU/2011/112 art. 229](../../../dane/ustawy/2011/2011-0112-kodeks-wyborczy.md#L3721) | DU/2011/112 art. 69 § 3 | merytoryczna |
| e0252654 | [DU/2011/1175 art. 132b ust. 2](../../../dane/ustawy/2011/2011-1175-o-uslugach-platniczych.md#L3863) | DU/2011/1175 art. 64a ust. 5 | merytoryczna |
| e0231729 | [DU/2011/13 art. 80](../../../dane/ustawy/2011/2011-0013-o-publicznym-transporcie-zbiorowym.md#L1181) | DU/2011/13 art. 56 ust. 1 | bez skutku |
| e0254294 | [DU/2011/1367 art. 133 ust. 2 pkt 3](../../../dane/ustawy/2011/2011-1367-o-przewozie-towarow-niebezpiecznych.md#L1687) | DU/2001/43 art. 41d ust. 4 | bez skutku |
| e0255149 | [DU/2011/1368 art. 149 ust. 1](../../../dane/ustawy/2011/2011-1368-o-bezpieczenstwie-morskim.md#L2875) | DU/2011/1368 art. 107 ust. 10 | bez skutku |
| e0235426 | [DU/2011/151 art. 132](../../../dane/ustawy/2011/2011-0151-o-kierujacych-pojazdami.md#L4715) | DU/2011/151 art. 19 | bez skutku |
| e0235672 | [DU/2011/168 art. 24 ust. 3a](../../../dane/ustawy/2011/2011-0168-o-organizacji-rynku-rybnego.md#L389) | DU/1960/168 art. 46 § 4 | merytoryczna |
| e0237431 | [DU/2011/322 art. 88 pkt 1](../../../dane/ustawy/2011/2011-0322-o-substancjach-chemicznych-i-ich-mieszaninach.md#L771) | DU/2011/322 art. 19 ust. 5 | bez skutku |
| e0237432 | [DU/2011/322 art. 88 pkt 1](../../../dane/ustawy/2011/2011-0322-o-substancjach-chemicznych-i-ich-mieszaninach.md#L771) | DU/2011/322 art. 20 ust. 11 | bez skutku |
| e0237434 | [DU/2011/322 art. 88 pkt 1](../../../dane/ustawy/2011/2011-0322-o-substancjach-chemicznych-i-ich-mieszaninach.md#L771) | DU/2011/322 art. 22 ust. 7 | bez skutku |
| e0239442 | [DU/2011/654 art. 6 ust. 8](../../../dane/ustawy/2011/2011-0654-o-dzialalnosci-leczniczej.md#L231) | DU/2011/654 art. 6 ust. 5 | merytoryczna |
| e0239973 | [DU/2011/654 art. 88 ust. 3a](../../../dane/ustawy/2011/2011-0654-o-dzialalnosci-leczniczej.md#L1683) | DU/2011/654 art. 37 ust. 4a | merytoryczna |
| e0240393 | [DU/2011/654 art. 206](../../../dane/ustawy/2011/2011-0654-o-dzialalnosci-leczniczej.md#L2777) | DU/2011/654 art. 204 ust. 1 | bez skutku |
| e0240426 | [DU/2011/654 art. 212 ust. 1](../../../dane/ustawy/2011/2011-0654-o-dzialalnosci-leczniczej.md#L2799) | DU/2011/654 art. 100 ust. 4 | bez skutku |
| e0241588 | [DU/2011/657 art. 53 ust. 2](../../../dane/ustawy/2011/2011-0657-o-systemie-informacji-w-ochronie-zdrowia.md#L2333) | DU/2011/657 art. 19 ust. 3 | bez skutku |
| e0241589 | [DU/2011/657 art. 53 ust. 2](../../../dane/ustawy/2011/2011-0657-o-systemie-informacji-w-ochronie-zdrowia.md#L2333) | DU/2011/657 art. 19 ust. 4 | bez skutku |
| e0241593 | [DU/2011/657 art. 53 ust. 4](../../../dane/ustawy/2011/2011-0657-o-systemie-informacji-w-ochronie-zdrowia.md#L2335) | DU/2011/657 art. 19 ust. 9 | bez skutku |
| e0242936 | [DU/2011/696 art. 86 pkt 1](../../../dane/ustawy/2011/2011-0696-o-refundacji-lekow-srodkow-spozywczych-specjalnego-przeznaczenia-zywieniowego-or.md#L3094) | DU/2011/696 art. 48 ust. 6 | bez skutku |
| e0244681 | [DU/2011/814 art. 107 ust. 4 pkt 1](../../../dane/ustawy/2011/2011-0814-o-systemie-informacji-oswiatowej.md#L2115) | DU/1982/19 art. 1 ust. 1a | bez skutku |
| e0244688 | [DU/2011/814 art. 107 ust. 4 pkt 4](../../../dane/ustawy/2011/2011-0814-o-systemie-informacji-oswiatowej.md#L2149) | DU/1982/19 art. 1 ust. 1a | bez skutku |
| e0244754 | [DU/2011/814 art. 108 ust. 8 pkt 2](../../../dane/ustawy/2011/2011-0814-o-systemie-informacji-oswiatowej.md#L2209) | DU/1982/19 art. 1 ust. 1a | bez skutku |
| e0244792 | [DU/2011/814 art. 109 ust. 2](../../../dane/ustawy/2011/2011-0814-o-systemie-informacji-oswiatowej.md#L2255) | DU/2005/565 art. 13 ust. 2 pkt 2 lit. a | bez skutku |
| e0244897 | [DU/2011/814 art. 119 ust. 3](../../../dane/ustawy/2011/2011-0814-o-systemie-informacji-oswiatowej.md#L2331) | DU/2011/814 art. 69 ust. 3 pkt 4 | bez skutku |
| e0244926 | [DU/2011/814 art. 125 ust. 2](../../../dane/ustawy/2011/2011-0814-o-systemie-informacji-oswiatowej.md#L2377) | DU/1991/425 art. 9 ust. 1 | bez skutku |
| e0245734 | [DU/2011/887 art. 38f ust. 4](../../../dane/ustawy/2011/2011-0887-o-wspieraniu-rodziny-i-systemie-pieczy-zastepczej.md#L1413) | DU/2011/887 art. 38e ust. 1 pkt 18 | merytoryczna |
| e0245785 | [DU/2011/887 art. 38f ust. 11](../../../dane/ustawy/2011/2011-0887-o-wspieraniu-rodziny-i-systemie-pieczy-zastepczej.md#L1435) | DU/2011/887 art. 38e ust. 4 pkt 10 | merytoryczna |
| e0245808 | [DU/2011/887 art. 38f ust. 13](../../../dane/ustawy/2011/2011-0887-o-wspieraniu-rodziny-i-systemie-pieczy-zastepczej.md#L1439) | DU/2011/887 art. 38e ust. 5 pkt 10 | merytoryczna |
| e0245850 | [DU/2011/887 art. 38f ust. 17](../../../dane/ustawy/2011/2011-0887-o-wspieraniu-rodziny-i-systemie-pieczy-zastepczej.md#L1447) | DU/2011/887 art. 38e ust. 6 pkt 9 | merytoryczna |
| e0245857 | [DU/2011/887 art. 38f ust. 17](../../../dane/ustawy/2011/2011-0887-o-wspieraniu-rodziny-i-systemie-pieczy-zastepczej.md#L1447) | DU/2011/887 art. 38e ust. 6 pkt 9 | merytoryczna |
| e0246267 | [DU/2011/887 art. 99 ust. 1](../../../dane/ustawy/2011/2011-0887-o-wspieraniu-rodziny-i-systemie-pieczy-zastepczej.md#L2403) | DU/2011/887 art. 97 ust. 2 | merytoryczna |
| e0247111 | [DU/2011/887 art. 248](../../../dane/ustawy/2011/2011-0887-o-wspieraniu-rodziny-i-systemie-pieczy-zastepczej.md#L4453) | DU/2011/887 art. 86 ust. 1 | bez skutku |
| e0249155 | [DU/2011/981 art. 224](../../../dane/ustawy/2011/2011-0981-prawo-geologiczne-i-gornicze.md#L6435) | DU/2011/981 art. 14 ust. 4 | bez skutku |
| e0249157 | [DU/2011/981 art. 224](../../../dane/ustawy/2011/2011-0981-prawo-geologiczne-i-gornicze.md#L6435) | DU/2011/981 art. 35 ust. 4 | bez skutku |
| e0260719 | [DU/2012/1529 art. 37 ust. 4b](../../../dane/ustawy/2012/2012-1529-prawo-pocztowe.md#L659) | DU/2012/1529 art. 3 pkt 19 lit. e | merytoryczna |
| e0261137 | [DU/2012/1551 art. 1 ust. 14](../../../dane/ustawy/2012/2012-1551-o-umorzeniu-naleznosci-powstalych-z-tytulu-nieoplaconych-skladek-przez-osoby-pro.md#L69) | DU/1964/296 art. 823 | bez skutku |
| e0266909 | [DU/2013/1650 art. 21 ust. 2 pkt 3](../../../dane/ustawy/2013/2013-1650-o-cudzoziemcach.md#L683) | DU/1991/400 art. 28a ust. 2 | merytoryczna |
| e0266910 | [DU/2013/1650 art. 21 ust. 2 pkt 3](../../../dane/ustawy/2013/2013-1650-o-cudzoziemcach.md#L683) | DU/1991/400 art. 28a ust. 3 | merytoryczna |
| e0266912 | [DU/2013/1650 art. 21 ust. 2 pkt 4](../../../dane/ustawy/2013/2013-1650-o-cudzoziemcach.md#L685) | DU/1990/179 art. 36 ust. 5 | merytoryczna |
| e0266914 | [DU/2013/1650 art. 21 ust. 2 pkt 5](../../../dane/ustawy/2013/2013-1650-o-cudzoziemcach.md#L687) | DU/1990/462 art. 41 ust. 3 | merytoryczna |
| e0272159 | [DU/2013/1650 art. 520 pkt 1](../../../dane/ustawy/2013/2013-1650-o-cudzoziemcach.md#L12121) | DU/2013/1650 art. 139 | bez skutku |
| e0272160 | [DU/2013/1650 art. 520 pkt 1](../../../dane/ustawy/2013/2013-1650-o-cudzoziemcach.md#L12121) | DU/2013/1650 art. 146 | bez skutku |
| e0262798 | [DU/2013/21 art. 236 ust. 3](../../../dane/ustawy/2013/2013-0021-o-odpadach.md#L5543) | DU/2013/21 art. 68 ust. 1 | bez skutku |
| e0263066 | [DU/2013/21 art. 250 ust. 1](../../../dane/ustawy/2013/2013-0021-o-odpadach.md#L5817) | DU/2013/21 art. 7 ust. 2 | bez skutku |
| e0263318 | [DU/2013/403 art. 13i ust. 3](../../../dane/ustawy/2013/2013-0403-o-przeciwdzialaniu-nadmiernym-opoznieniom-w-transakcjach-handlowych.md#L373) | DU/2007/331 art. 105a ust. 3 | merytoryczna |
| e0276586 | [DU/2014/1863 art. 15 ust. 4](../../../dane/ustawy/2014/2014-1863-o-karcie-duzej-rodziny.md#L265) | DU/2014/1863 art. 15 ust. 1 pkt 3 | merytoryczna |
| e0287864 | [DU/2015/1223 art. 135 ust. 6](../../../dane/ustawy/2015/2015-1223-o-systemie-handlu-uprawnieniami-do-emisji-gazow-cieplarnianych.md#L2339) | DU/2015/1223 art. 26 ust. 4 | bez skutku |
| e0287880 | [DU/2015/1223 art. 135 ust. 10](../../../dane/ustawy/2015/2015-1223-o-systemie-handlu-uprawnieniami-do-emisji-gazow-cieplarnianych.md#L2347) | DU/2015/1223 art. 65 ust. 5 | bez skutku |
| e0287881 | [DU/2015/1223 art. 135 ust. 10](../../../dane/ustawy/2015/2015-1223-o-systemie-handlu-uprawnieniami-do-emisji-gazow-cieplarnianych.md#L2347) | DU/2015/1223 art. 65 ust. 6 | bez skutku |
| e0287951 | [DU/2015/1223 art. 141b ust. 5](../../../dane/ustawy/2015/2015-1223-o-systemie-handlu-uprawnieniami-do-emisji-gazow-cieplarnianych.md#L2417) | DU/2015/1223 art. 86 ust. 3 | bez skutku |
| e0287952 | [DU/2015/1223 art. 141b ust. 5](../../../dane/ustawy/2015/2015-1223-o-systemie-handlu-uprawnieniami-do-emisji-gazow-cieplarnianych.md#L2417) | DU/2015/1223 art. 86 ust. 4 | bez skutku |
| e0287966 | [DU/2015/1223 art. 141ba ust. 5](../../../dane/ustawy/2015/2015-1223-o-systemie-handlu-uprawnieniami-do-emisji-gazow-cieplarnianych.md#L2431) | DU/2015/1223 art. 86 ust. 3 | bez skutku |
| e0287967 | [DU/2015/1223 art. 141ba ust. 5](../../../dane/ustawy/2015/2015-1223-o-systemie-handlu-uprawnieniami-do-emisji-gazow-cieplarnianych.md#L2431) | DU/2015/1223 art. 86 ust. 4 | bez skutku |
| e0290292 | [DU/2015/1322 art. 123 ust. 2](../../../dane/ustawy/2015/2015-1322-o-agencji-mienia-wojskowego.md#L1465) | DU/2015/1322 art. 16 | bez skutku |
| e0292740 | [DU/2015/1688 art. 130](../../../dane/ustawy/2015/2015-1688-o-zuzytym-sprzecie-elektrycznym-i-elektronicznym.md#L1427) | DU/2015/1688 art. 89 | bez skutku |
| e0292811 | [DU/2015/1688 art. 139a](../../../dane/ustawy/2015/2015-1688-o-zuzytym-sprzecie-elektrycznym-i-elektronicznym.md#L1467) | DU/2015/1688 art. 88 ust. 1 | bez skutku |
| e0292818 | [DU/2015/1688 art. 140 ust. 1 pkt 1](../../../dane/ustawy/2015/2015-1688-o-zuzytym-sprzecie-elektrycznym-i-elektronicznym.md#L1475) | DU/2015/1688 art. 53 ust. 11 | bez skutku |
| e0292819 | [DU/2015/1688 art. 140 ust. 1 pkt 1](../../../dane/ustawy/2015/2015-1688-o-zuzytym-sprzecie-elektrycznym-i-elektronicznym.md#L1475) | DU/2015/1688 art. 59 | bez skutku |
| e0293022 | [DU/2015/1770 art. 1 ust. 1](../../../dane/ustawy/2015/2015-1770-o-finansowaniu-niektorych-swiadczen-zdrowotnych-w-latach-2015-2018.md#L33) | DU/2004/2135 art. 97 ust. 3 pkt 3b | bez skutku |
| e0293025 | [DU/2015/1770 art. 1 ust. 1](../../../dane/ustawy/2015/2015-1770-o-finansowaniu-niektorych-swiadczen-zdrowotnych-w-latach-2015-2018.md#L33) | DU/2004/2135 art. 97 ust. 3 pkt 3b | bez skutku |
| e0293290 | [DU/2015/1844 art. 3 ust. 1 pkt 12 lit. a](../../../dane/ustawy/2015/2015-1844-o-dzialalnosci-ubezpieczeniowej-i-reasekuracyjnej.md#L147) | DU/2000/1037 art. 7 § 1 | merytoryczna |
| e0297252 | [DU/2015/1994 art. 54 ust. 13](../../../dane/ustawy/2015/2015-1994-o-zawodzie-fizjoterapeuty.md#L1367) | DU/2015/1994 art. 16 ust. 11 pkt 1 | merytoryczna |
| e0281120 | [DU/2015/478 art. 70b ust. 15](../../../dane/ustawy/2015/2015-0478-o-odnawialnych-zrodlach-energii.md#L3535) | DU/2015/478 art. 70b ust. 11 | merytoryczna |
| e0281625 | [DU/2015/478 art. 76 ust. 4](../../../dane/ustawy/2015/2015-0478-o-odnawialnych-zrodlach-energii.md#L4347) | DU/2015/478 art. 75 ust. 5 pkt 5 | merytoryczna |
| e0281630 | [DU/2015/478 art. 76 ust. 5](../../../dane/ustawy/2015/2015-0478-o-odnawialnych-zrodlach-energii.md#L4349) | DU/2015/478 art. 75 ust. 5 pkt 5 | merytoryczna |
| e0284323 | [DU/2015/478 art. 213](../../../dane/ustawy/2015/2015-0478-o-odnawialnych-zrodlach-energii.md#L8673) | DU/2015/478 art. 6 ust. 3 | bez skutku |
| e0284342 | [DU/2015/478 art. 218 ust. 1](../../../dane/ustawy/2015/2015-0478-o-odnawialnych-zrodlach-energii.md#L8685) | DU/2015/478 art. 115 | bez skutku |
| e0284361 | [DU/2015/478 art. 223 pkt 1](../../../dane/ustawy/2015/2015-0478-o-odnawialnych-zrodlach-energii.md#L8773) | DU/2015/478 art. 130 | bez skutku |
| e0284389 | [DU/2015/478 art. 223 pkt 1 lit. b](../../../dane/ustawy/2015/2015-0478-o-odnawialnych-zrodlach-energii.md#L8777) | DU/2015/478 art. 115 | bez skutku |
| e0284390 | [DU/2015/478 art. 223 pkt 1 lit. c](../../../dane/ustawy/2015/2015-0478-o-odnawialnych-zrodlach-energii.md#L8779) | DU/2015/478 art. 41 ust. 14 | bez skutku |
| e0284394 | [DU/2015/478 art. 223 pkt 1 lit. c](../../../dane/ustawy/2015/2015-0478-o-odnawialnych-zrodlach-energii.md#L8779) | DU/2015/478 art. 73 ust. 7 | bez skutku |
| e0286296 | [DU/2015/978 art. 456 pkt 1](../../../dane/ustawy/2015/2015-0978-prawo-restrukturyzacyjne.md#L3447) | DU/2015/978 art. 5 | bez skutku |
| e0308304 | [DU/2016/1823 art. 5 pkt 5 lit. b](../../../dane/ustawy/2016/2016-1823-o-pozasadowym-rozwiazywaniu-sporow-konsumenckich.md#L93) | DU/2014/827 art. 3 ust. 1 pkt 7 | merytoryczna |
| e0309118 | [DU/2016/1947 art. 1 ust. 4](../../../dane/ustawy/2016/2016-1947-o-krajowej-administracji-skarbowej.md#L53) | DU/2016/1947 art. 36 ust. 1 pkt 7 | merytoryczna |
| e0310482 | [DU/2016/1947 art. 82 ust. 1](../../../dane/ustawy/2016/2016-1947-o-krajowej-administracji-skarbowej.md#L2337) | DU/2016/1947 art. 82a ust. 1 | merytoryczna |
| e0313156 | [DU/2016/1947 art. 278c ust. 3](../../../dane/ustawy/2016/2016-1947-o-krajowej-administracji-skarbowej.md#L6281) | DU/2016/1947 art. 97 ust. 4 | bez skutku |
| e0316217 | [DU/2016/1948 art. 198 ust. 1 pkt 5](../../../dane/ustawy/2016/2016-1948-przepisy-wprowadzajace-ustawe-o-krajowej-administracji-skarbowej.md#L6781) | DU/2004/535 art. 105c ust. 1 | bez skutku |
| e0300414 | [DU/2016/195 art. 49 ust. 1](../../../dane/ustawy/2016/2016-0195-o-pomocy-panstwa-w-wychowywaniu-dzieci.md#L989) | DU/2011/887 art. 115 ust. 2a | bez skutku |
| e0300415 | [DU/2016/195 art. 49 ust. 1](../../../dane/ustawy/2016/2016-0195-o-pomocy-panstwa-w-wychowywaniu-dzieci.md#L989) | DU/2011/887 art. 115 ust. 2a | bez skutku |
| e0300418 | [DU/2016/195 art. 49 ust. 2](../../../dane/ustawy/2016/2016-0195-o-pomocy-panstwa-w-wychowywaniu-dzieci.md#L989) | DU/2011/887 art. 115 ust. 2a | bez skutku |
| e0300431 | [DU/2016/195 art. 53 ust. 1](../../../dane/ustawy/2016/2016-0195-o-pomocy-panstwa-w-wychowywaniu-dzieci.md#L999) | DU/2016/195 art. 10 ust. 3 | bez skutku |
| e0316761 | [DU/2016/1984 art. 10](../../../dane/ustawy/2016/2016-1984-o-szczegolnych-rozwiazaniach-sluzacych-realizacji-ustawy-budzetowej-na-rok-2017.md#L77) | DU/2006/1199 art. 37a | bez skutku |
| e0316770 | [DU/2016/1984 art. 12 ust. 2](../../../dane/ustawy/2016/2016-1984-o-szczegolnych-rozwiazaniach-sluzacych-realizacji-ustawy-budzetowej-na-rok-2017.md#L87) | DU/2014/1863 art. 29 ust. 7 | bez skutku |
| e0300488 | [DU/2016/393 art. 7 ust. 2](../../../dane/ustawy/2016/2016-0393-o-szczegolnych-rozwiazaniach-zwiazanych-z-organizacja-wizyty-jego-swiatobliwosci.md#L157) | DU/1990/179 art. 20 ust. 2a | bez skutku |
| e0298270 | [DU/2016/64 art. 104 ust. 5](../../../dane/ustawy/2016/2016-0064-o-zintegrowanym-systemie-kwalifikacji.md#L1855) | DU/2016/64 art. 39 | bez skutku |
| e0298279 | [DU/2016/64 art. 104 ust. 6](../../../dane/ustawy/2016/2016-0064-o-zintegrowanym-systemie-kwalifikacji.md#L1857) | DU/2016/64 art. 34 | merytoryczna |
| e0301439 | [DU/2016/744 art. 3 ust. 4](../../../dane/ustawy/2016/2016-0744-o-zakazie-propagowania-komunizmu-lub-innego-ustroju-totalitarnego-przez-nazwy-je.md#L59) | DU/1990/95 art. 102a | merytoryczna |
| e0301442 | [DU/2016/744 art. 3 ust. 4](../../../dane/ustawy/2016/2016-0744-o-zakazie-propagowania-komunizmu-lub-innego-ustroju-totalitarnego-przez-nazwy-je.md#L59) | DU/1998/578 art. 90a | merytoryczna |
| e0301445 | [DU/2016/744 art. 3 ust. 4](../../../dane/ustawy/2016/2016-0744-o-zakazie-propagowania-komunizmu-lub-innego-ustroju-totalitarnego-przez-nazwy-je.md#L59) | DU/1998/576 art. 88a | merytoryczna |
| e0301964 | [DU/2016/862 art. 6 ust. 2](../../../dane/ustawy/2016/2016-0862-o-przeciwdzialaniu-zagrozeniom-przestepczoscia-na-tle-seksualnym-i-ochronie-malo.md#L111) | DU/1997/553 art. 197 § 3 pkt 2 | merytoryczna |
| e0302262 | [DU/2016/862 art. 29 ust. 1 pkt 1 lit. a](../../../dane/ustawy/2016/2016-0862-o-przeciwdzialaniu-zagrozeniom-przestepczoscia-na-tle-seksualnym-i-ochronie-malo.md#L971) | DU/1997/553 art. 197 § 3 pkt 2 | bez skutku |
| e0302863 | [DU/2016/927 art. 4 ust. 2](../../../dane/ustawy/2016/2016-0927-o-dokonczeniu-budowy-zbiornika-wodnego-swinna-poreba.md#L53) | DU/2001/627 art. 401c ust. 2 pkt 2 | bez skutku |
| e0332575 | [DU/2017/1051 art. 58 ust. 2](../../../dane/ustawy/2017/2017-1051-o-zwalczaniu-dopingu-w-sporcie.md#L1177) | DU/2017/1051 art. 12 pkt 5 | bez skutku |
| e0334864 | [DU/2017/1089 art. 284 ust. 2](../../../dane/ustawy/2017/2017-1089-o-bieglych-rewidentach-firmach-audytorskich-oraz-nadzorze-publicznym.md#L4533) | DU/2017/1089 art. 134 ust. 1 | bez skutku |
| e0334866 | [DU/2017/1089 art. 285 ust. 1](../../../dane/ustawy/2017/2017-1089-o-bieglych-rewidentach-firmach-audytorskich-oraz-nadzorze-publicznym.md#L4535) | DU/2017/1089 art. 136 | bez skutku |
| e0334870 | [DU/2017/1089 art. 286](../../../dane/ustawy/2017/2017-1089-o-bieglych-rewidentach-firmach-audytorskich-oraz-nadzorze-publicznym.md#L4539) | DU/2017/1089 art. 52 | bez skutku |
| e0334889 | [DU/2017/1089 art. 289 ust. 3](../../../dane/ustawy/2017/2017-1089-o-bieglych-rewidentach-firmach-audytorskich-oraz-nadzorze-publicznym.md#L4567) | DU/2017/1089 art. 94 | bez skutku |
| e0334891 | [DU/2017/1089 art. 289 ust. 4](../../../dane/ustawy/2017/2017-1089-o-bieglych-rewidentach-firmach-audytorskich-oraz-nadzorze-publicznym.md#L4569) | DU/2017/1089 art. 94 ust. 2 | bez skutku |
| e0334898 | [DU/2017/1089 art. 291](../../../dane/ustawy/2017/2017-1089-o-bieglych-rewidentach-firmach-audytorskich-oraz-nadzorze-publicznym.md#L4575) | DU/2017/1089 art. 108 ust. 5 | bez skutku |
| e0334899 | [DU/2017/1089 art. 291](../../../dane/ustawy/2017/2017-1089-o-bieglych-rewidentach-firmach-audytorskich-oraz-nadzorze-publicznym.md#L4575) | DU/2017/1089 art. 107 | bez skutku |
| e0334911 | [DU/2017/1089 art. 293 ust. 2](../../../dane/ustawy/2017/2017-1089-o-bieglych-rewidentach-firmach-audytorskich-oraz-nadzorze-publicznym.md#L4583) | DU/2017/1089 art. 56 ust. 1 | bez skutku |
| e0334912 | [DU/2017/1089 art. 293 ust. 2](../../../dane/ustawy/2017/2017-1089-o-bieglych-rewidentach-firmach-audytorskich-oraz-nadzorze-publicznym.md#L4583) | DU/2017/1089 art. 56 ust. 2 | bez skutku |
| e0341669 | [DU/2017/2203 art. 95 ust. 2](../../../dane/ustawy/2017/2017-2203-o-finansowaniu-zadan-oswiatowych.md#L1613) | DU/2017/2203 art. 31 ust. 1 pkt 2 | bez skutku |
| e0343455 | [DU/2017/2371 art. 23](../../../dane/ustawy/2017/2017-2371-o-szczegolnych-rozwiazaniach-sluzacych-realizacji-ustawy-budzetowej-na-rok-2018.md#L185) | DU/2006/1199 art. 37a | bez skutku |
| e0343458 | [DU/2017/2371 art. 26](../../../dane/ustawy/2017/2017-2371-o-szczegolnych-rozwiazaniach-sluzacych-realizacji-ustawy-budzetowej-na-rok-2018.md#L191) | DU/2009/1240 art. 156 | bez skutku |
| e0326294 | [DU/2017/60 art. 206 ust. 2 pkt 1](../../../dane/ustawy/2017/2017-0060-przepisy-wprowadzajace-ustawe-prawo-oswiatowe.md#L4181) | DU/2017/59 art. 88 ust. 2 | bez skutku |
| e0326295 | [DU/2017/60 art. 206 ust. 2 pkt 2](../../../dane/ustawy/2017/2017-0060-przepisy-wprowadzajace-ustawe-prawo-oswiatowe.md#L4183) | DU/2017/59 art. 88 ust. 2 | bez skutku |
| e0326303 | [DU/2017/60 art. 206 ust. 2 pkt 6](../../../dane/ustawy/2017/2017-0060-przepisy-wprowadzajace-ustawe-prawo-oswiatowe.md#L4205) | DU/2017/59 art. 88 ust. 2 | bez skutku |
| e0326358 | [DU/2017/60 art. 210 ust. 5](../../../dane/ustawy/2017/2017-0060-przepisy-wprowadzajace-ustawe-prawo-oswiatowe.md#L4247) | DU/2017/59 art. 88 ust. 2 | bez skutku |
| e0326470 | [DU/2017/60 art. 220 ust. 1 pkt 2](../../../dane/ustawy/2017/2017-0060-przepisy-wprowadzajace-ustawe-prawo-oswiatowe.md#L4351) | DU/1982/19 art. 19 | bez skutku |
| e0326560 | [DU/2017/60 art. 234 ust. 1](../../../dane/ustawy/2017/2017-0060-przepisy-wprowadzajace-ustawe-prawo-oswiatowe.md#L4453) | DU/2017/59 art. 15 ust. 7 | bez skutku |
| e0326563 | [DU/2017/60 art. 234 ust. 1](../../../dane/ustawy/2017/2017-0060-przepisy-wprowadzajace-ustawe-prawo-oswiatowe.md#L4453) | DU/2017/59 art. 15 ust. 7 | bez skutku |
| e0327426 | [DU/2017/60 art. 337 ust. 2 pkt 2](../../../dane/ustawy/2017/2017-0060-przepisy-wprowadzajace-ustawe-prawo-oswiatowe.md#L5211) | DU/2017/59 art. 47 ust. 1 pkt 2 | merytoryczna |
| e0332370 | [DU/2017/990 art. 5](../../../dane/ustawy/2017/2017-0990-o-inwestycjach-w-zakresie-budowy-lub-przebudowy-toru-wodnego-swinoujscie-szczeci.md#L75) | DU/2008/1227 art. 96 ust. 3 pkt 5 | merytoryczna |
| e0354916 | [DU/2018/1089 art. 61 ust. 6](../../../dane/ustawy/2018/2018-1089-o-centralnym-porcie-komunikacyjnym.md#L1269) | DU/2018/1089 art. 47 | merytoryczna |
| e0355858 | [DU/2018/1130 art. 3 ust. 1 pkt 19](../../../dane/ustawy/2018/2018-1130-o-zasadach-pozyskiwania-informacji-o-niekaralnosci-osob-ubiegajacych-sie-o-zatru.md#L309) | DU/2000/1099 art. 56a | merytoryczna |
| e0355866 | [DU/2018/1130 art. 3 ust. 1 pkt 19](../../../dane/ustawy/2018/2018-1130-o-zasadach-pozyskiwania-informacji-o-niekaralnosci-osob-ubiegajacych-sie-o-zatru.md#L309) | DU/2000/1099 art. 60 | merytoryczna |
| e0357290 | [DU/2018/1480 art. 44 ust. 4](../../../dane/ustawy/2018/2018-1480-o-tachografach.md#L1185) | DU/2018/1480 art. 44 ust. 3 pkt 1 lit. f | merytoryczna |
| e0367631 | [DU/2018/2024 art. 21 ust. 1 pkt 4](../../../dane/ustawy/2018/2018-2024-o-centrum-medycznego-ksztalcenia-podyplomowego.md#L421) | DU/2006/1410 art. 12a ust. 3 | bez skutku |
| e0367632 | [DU/2018/2024 art. 21 ust. 1 pkt 4](../../../dane/ustawy/2018/2018-2024-o-centrum-medycznego-ksztalcenia-podyplomowego.md#L421) | DU/2006/1410 art. 12a ust. 4 | bez skutku |
| e0367634 | [DU/2018/2024 art. 21 ust. 1 pkt 4](../../../dane/ustawy/2018/2018-2024-o-centrum-medycznego-ksztalcenia-podyplomowego.md#L421) | DU/2006/1410 art. 12c ust. 10 | bez skutku |
| e0367635 | [DU/2018/2024 art. 21 ust. 1 pkt 4](../../../dane/ustawy/2018/2018-2024-o-centrum-medycznego-ksztalcenia-podyplomowego.md#L421) | DU/2006/1410 art. 12c ust. 10a | bez skutku |
| e0367636 | [DU/2018/2024 art. 21 ust. 1 pkt 4](../../../dane/ustawy/2018/2018-2024-o-centrum-medycznego-ksztalcenia-podyplomowego.md#L421) | DU/2006/1410 art. 12c ust. 11 | bez skutku |
| e0367637 | [DU/2018/2024 art. 21 ust. 1 pkt 4](../../../dane/ustawy/2018/2018-2024-o-centrum-medycznego-ksztalcenia-podyplomowego.md#L421) | DU/2006/1410 art. 12c ust. 13a | bez skutku |
| e0367638 | [DU/2018/2024 art. 21 ust. 1 pkt 4](../../../dane/ustawy/2018/2018-2024-o-centrum-medycznego-ksztalcenia-podyplomowego.md#L421) | DU/2006/1410 art. 12c ust. 15 | bez skutku |
| e0367633 | [DU/2018/2024 art. 21 ust. 1 pkt 4](../../../dane/ustawy/2018/2018-2024-o-centrum-medycznego-ksztalcenia-podyplomowego.md#L421) | DU/2006/1410 art. 12c ust. 8 | bez skutku |
| e0348087 | [DU/2018/317 art. 72](../../../dane/ustawy/2018/2018-0317-o-elektromobilnosci-i-paliwach-alternatywnych.md#L1417) | DU/2018/317 art. 37 ust. 1 | bez skutku |
| e0344830 | [DU/2018/5 art. 127 § 1](../../../dane/ustawy/2018/2018-0005-o-sadzie-najwyzszym.md#L1439) | DU/2018/5 art. 27 § 1 pkt 1 | bez skutku |
| e0353577 | [DU/2018/771 art. 294](../../../dane/ustawy/2018/2018-0771-o-komornikach-sadowych.md#L3027) | DU/2018/771 art. 144 ust. 1 pkt 5 | bez skutku |
| e0353911 | [DU/2018/894 art. 56 pkt 1](../../../dane/ustawy/2018/2018-0894-o-przetwarzaniu-danych-dotyczacych-przelotu-pasazera.md#L1007) | DU/2018/894 art. 53 ust. 2 | merytoryczna |
| e0353981 | [DU/2018/894 art. 77](../../../dane/ustawy/2018/2018-0894-o-przetwarzaniu-danych-dotyczacych-przelotu-pasazera.md#L1173) | DU/2018/894 art. 10 ust. 4 | bez skutku |
| e0377749 | [DU/2019/1924 art. 22 ust. 1](../../../dane/ustawy/2019/2019-1924-o-inwestycjach-w-zakresie-budowy-portow-zewnetrznych.md#L451) | DU/2019/1924 art. 4 ust. 4 | merytoryczna |
| e0377827 | [DU/2019/1924 art. 29 ust. 7](../../../dane/ustawy/2019/2019-1924-o-inwestycjach-w-zakresie-budowy-portow-zewnetrznych.md#L561) | DU/2019/1924 art. 4 ust. 4 | merytoryczna |
| e0370709 | [DU/2019/42 art. 2 pkt 40](../../../dane/ustawy/2019/2019-0042-o-promowaniu-energii-elektrycznej-z-wysokosprawnej-kogeneracji.md#L197) | DU/2015/478 art. 48 ust. 1 | merytoryczna |
| e0370859 | [DU/2019/42 art. 15 ust. 6 pkt 6](../../../dane/ustawy/2019/2019-0042-o-promowaniu-energii-elektrycznej-z-wysokosprawnej-kogeneracji.md#L543) | DU/2019/42 art. 15 ust. 7 pkt 2 | merytoryczna |
| e0370861 | [DU/2019/42 art. 15 ust. 6 pkt 7](../../../dane/ustawy/2019/2019-0042-o-promowaniu-energii-elektrycznej-z-wysokosprawnej-kogeneracji.md#L545) | DU/2019/42 art. 15 ust. 7 pkt 2 | merytoryczna |
| e0370863 | [DU/2019/42 art. 15 ust. 6 pkt 8](../../../dane/ustawy/2019/2019-0042-o-promowaniu-energii-elektrycznej-z-wysokosprawnej-kogeneracji.md#L547) | DU/2019/42 art. 15 ust. 7 pkt 2 | merytoryczna |
| e0370865 | [DU/2019/42 art. 15 ust. 6 pkt 9](../../../dane/ustawy/2019/2019-0042-o-promowaniu-energii-elektrycznej-z-wysokosprawnej-kogeneracji.md#L549) | DU/2019/42 art. 15 ust. 7 pkt 2 | merytoryczna |
| e0370867 | [DU/2019/42 art. 15 ust. 6 pkt 10](../../../dane/ustawy/2019/2019-0042-o-promowaniu-energii-elektrycznej-z-wysokosprawnej-kogeneracji.md#L551) | DU/2019/42 art. 15 ust. 7 pkt 2 | merytoryczna |
| e0372017 | [DU/2019/53 art. 73 ust. 1 pkt 3](../../../dane/ustawy/2019/2019-0053-o-dokumentach-publicznych.md#L665) | DU/1997/602 art. 77 | bez skutku |
| e0374235 | [DU/2019/743 art. 8 ust. 1 pkt 6](../../../dane/ustawy/2019/2019-0743-o-jednorazowym-swiadczeniu-pienieznym-dla-emerytow-i-rencistow-w-2019-r.md#L107) | DU/2016/195 art. 5 ust. 3 | bez skutku |
| e0374236 | [DU/2019/743 art. 8 ust. 1 pkt 6](../../../dane/ustawy/2019/2019-0743-o-jednorazowym-swiadczeniu-pienieznym-dla-emerytow-i-rencistow-w-2019-r.md#L107) | DU/2016/195 art. 5 ust. 4 | bez skutku |
| e0374239 | [DU/2019/743 art. 9](../../../dane/ustawy/2019/2019-0743-o-jednorazowym-swiadczeniu-pienieznym-dla-emerytow-i-rencistow-w-2019-r.md#L111) | DU/2003/1268 art. 10 ust. 5 | bez skutku |
| e0389727 | [DU/2020/1262 art. 4 ust. 1 pkt 1 lit. b](../../../dane/ustawy/2020/2020-1262-o-polskim-bonie-turystycznym.md#L83) | DU/2011/887 art. 113a | bez skutku |
| e0389728 | [DU/2020/1262 art. 4 ust. 1 pkt 1 lit. b](../../../dane/ustawy/2020/2020-1262-o-polskim-bonie-turystycznym.md#L83) | DU/2011/887 art. 115 ust. 2a | bez skutku |
| e0389726 | [DU/2020/1262 art. 4 ust. 1 pkt 1 lit. b](../../../dane/ustawy/2020/2020-1262-o-polskim-bonie-turystycznym.md#L83) | DU/2011/887 art. 80 ust. 1a | bez skutku |
| e0392363 | [DU/2020/2320 art. 9 ust. 2](../../../dane/ustawy/2020/2020-2320-o-doreczeniach-elektronicznych.md#L185) | DU/2020/2320 art. 9 ust. 1 pkt 7 | merytoryczna |
| e0392659 | [DU/2020/2320 art. 164](../../../dane/ustawy/2020/2020-2320-o-doreczeniach-elektronicznych.md#L1693) | DU/2020/2320 art. 153 | bez skutku |
| e0382890 | [DU/2020/321 art. 9](../../../dane/ustawy/2020/2020-0321-o-dodatkowym-rocznym-swiadczeniu-pienieznym-dla-emerytow-i-rencistow.md#L107) | DU/2003/1268 art. 10 ust. 5 | merytoryczna |
| e0383023 | [DU/2020/374 art. 6 ust. 4](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L161) | DU/2020/374 art. 6 ust. 1 | merytoryczna |
| e0383024 | [DU/2020/374 art. 6 ust. 4](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L161) | DU/2020/374 art. 6 ust. 2 | merytoryczna |
| e0383052 | [DU/2020/374 art. 8b](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L223) | DU/2020/374 art. 8 | merytoryczna |
| e0384296 | [DU/2020/374 art. 15x ust. 2 pkt 4](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L1821) | DU/2020/374 art. 11 ust. 2 | merytoryczna |
| e0384442 | [DU/2020/374 art. 15zi pkt 7](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L2017) | DU/2009/1240 art. 177 ust. 8 | merytoryczna |
| e0384451 | [DU/2020/374 art. 15zo pkt 1](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L2043) | DU/2020/374 art. 15zn pkt 1 | merytoryczna |
| e0384452 | [DU/2020/374 art. 15zo pkt 1](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L2043) | DU/2020/374 art. 15zn pkt 2 | merytoryczna |
| e0385472 | [DU/2020/374 art. 15zzzj ust. 1](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L3643) | DU/2020/374 art. 8 | merytoryczna |
| e0385603 | [DU/2020/374 art. 15zzzzfj ust. 1](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L3857) | DU/2002/1112 art. 188a ust. 4 | merytoryczna |
| e0385748 | [DU/2020/374 art. 15zzzzl5 ust. 4 pkt 2](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L4053) | DU/2011/13 art. 54 ust. 2 pkt 1 | bez skutku |
| e0385751 | [DU/2020/374 art. 15zzzzl5 ust. 6](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L4057) | DU/2011/13 art. 50 ust. 1 pkt 2 lit. c | bez skutku |
| e0386058 | [DU/2020/374 art. 15zzzzzza pkt 1 lit. a](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L4479) | DU/2020/374 art. 7 | bez skutku |
| e0386221 | [DU/2020/374 art. 31i ust. 1 pkt 1](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L4641) | DU/1997/602 art. 71 ust. 7 | bez skutku |
| e0386230 | [DU/2020/374 art. 31ia pkt 1](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L4653) | DU/1997/602 art. 71 ust. 7 | bez skutku |
| e0386410 | [DU/2020/374 art. 31z ust. 2](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L4831) | DU/1991/350 art. 23y ust. 1 | bez skutku |
| e0386411 | [DU/2020/374 art. 31z ust. 2](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L4831) | DU/1992/86 art. 11m ust. 1 | bez skutku |
| e0386431 | [DU/2020/374 art. 31z3 ust. 1](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L4861) | DU/1991/350 art. 23y | bez skutku |
| e0386432 | [DU/2020/374 art. 31z3 ust. 1](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L4861) | DU/1992/86 art. 11m | bez skutku |
| e0386434 | [DU/2020/374 art. 31z3 ust. 2](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L4869) | DU/1991/350 art. 23y ust. 3 | bez skutku |
| e0386435 | [DU/2020/374 art. 31z3 ust. 2](../../../dane/ustawy/2020/2020-0374-o-szczegolnych-rozwiazaniach-zwiazanych-z-zapobieganiem-przeciwdzialaniem-i-zwal.md#L4869) | DU/1992/86 art. 11m ust. 3 | bez skutku |
| e0389028 | [DU/2020/695 art. 10 ust. 4](../../../dane/ustawy/2020/2020-0695-o-szczegolnych-instrumentach-wsparcia-w-zwiazku-z-rozprzestrzenianiem-sie-wirusa.md#L85) | DU/2020/695 art. 10 ust. 5 | merytoryczna |
| e0395313 | [DU/2021/432 art. 9](../../../dane/ustawy/2021/2021-0432-o-kolejnym-w-2021-r-dodatkowym-rocznym-swiadczeniu-pienieznym-dla-emerytow-i-ren.md#L109) | DU/2003/1268 art. 10 ust. 5 | bez skutku |
| e0407346 | [DU/2022/1079 art. 146 pkt 4](../../../dane/ustawy/2022/2022-1079-o-zasadach-realizacji-zadan-finansowanych-ze-srodkow-europejskich-w-perspektywie.md#L1601) | DU/2022/1079 art. 84 | bez skutku |
| e0408357 | [DU/2022/1459 art. 79](../../../dane/ustawy/2022/2022-1459-o-akademii-kopernikanskiej.md#L853) | DU/2022/1459 art. 61 | bez skutku |
| e0409108 | [DU/2022/1488 art. 93 pkt 1](../../../dane/ustawy/2022/2022-1488-o-finansowaniu-spolecznosciowym-dla-przedsiewziec-gospodarczych-i-pomocy-kredyto.md#L813) | DU/2022/1488 art. 79 | bez skutku |
| e0411183 | [DU/2022/1812 art. 2 pkt 6 lit. g](../../../dane/ustawy/2022/2022-1812-o-ekonomii-spolecznej.md#L123) | DU/2003/2255 art. 16a ust. 1 | merytoryczna |
| e0411226 | [DU/2022/1812 art. 5 ust. 4](../../../dane/ustawy/2022/2022-1812-o-ekonomii-spolecznej.md#L191) | DU/2003/2255 art. 16a ust. 1 | merytoryczna |
| e0415438 | [DU/2022/2236 art. 28 pkt 2](../../../dane/ustawy/2022/2022-2236-o-zakupie-preferencyjnym-paliwa-stalego-dla-gospodarstw-domowych.md#L435) | DU/2009/1240 art. 258 ust. 1 pkt 3 | merytoryczna |
| e0416008 | [DU/2022/2243 art. 19 ust. 3](../../../dane/ustawy/2022/2022-2243-o-srodkach-nadzwyczajnych-majacych-na-celu-ograniczenie-wysokosci-cen-energii-el.md#L817) | DU/2022/2243 art. 8 ust. 20 | merytoryczna |
| e0417951 | [DU/2022/2687 art. 6 ust. 7](../../../dane/ustawy/2022/2022-2687-o-szczegolnej-ochronie-niektorych-odbiorcow-paliw-gazowych-w-2023-r-oraz-w-2024.md#L353) | DU/2022/2687 art. 7 ust. 1 lit. a | bez skutku |
| e0417952 | [DU/2022/2687 art. 6 ust. 7](../../../dane/ustawy/2022/2022-2687-o-szczegolnej-ochronie-niektorych-odbiorcow-paliw-gazowych-w-2023-r-oraz-w-2024.md#L353) | DU/2022/2687 art. 7 ust. 1 lit. b | bez skutku |
| e0401129 | [DU/2022/583 art. 50 ust. 5c](../../../dane/ustawy/2022/2022-0583-o-pomocy-obywatelom-ukrainy-w-zwiazku-z-konfliktem-zbrojnym-na-terytorium-tego-p.md#L935) | DU/2022/583 art. 50 ust. 1 | bez skutku |
| e0401889 | [DU/2022/655 art. 105 ust. 5](../../../dane/ustawy/2022/2022-0655-o-obronie-ojczyzny.md#L2295) | DU/2022/655 art. 228 ust. 1 pkt 6 | merytoryczna |
| e0402251 | [DU/2022/655 art. 232 ust. 1](../../../dane/ustawy/2022/2022-0655-o-obronie-ojczyzny.md#L4055) | DU/2022/655 art. 228 ust. 1 pkt 6 | merytoryczna |
| e0404647 | [DU/2022/684 art. 15](../../../dane/ustawy/2022/2022-0684-o-szczegolnych-regulacjach-w-zakresie-transportu-i-gospodarki-morskiej-w-zwiazku.md#L231) | DU/1997/602 art. 71 ust. 5a | bez skutku |
| e0404662 | [DU/2022/684 art. 17](../../../dane/ustawy/2022/2022-0684-o-szczegolnych-regulacjach-w-zakresie-transportu-i-gospodarki-morskiej-w-zwiazku.md#L251) | DU/2022/583 art. 11 ust. 2 | merytoryczna |
| e0427630 | [DU/2023/1501 art. 18 ust. 2 pkt 1 lit. e](../../../dane/ustawy/2023/2023-1501-o-przygotowaniu-i-realizacji-inwestycji-w-zakresie-krajowego-centrum-przetwarzan.md#L557) | DU/2007/590 art. 5b ust. 7 pkt 1 | merytoryczna |
| e0427843 | [DU/2023/1501 art. 34 ust. 8](../../../dane/ustawy/2023/2023-1501-o-przygotowaniu-i-realizacji-inwestycji-w-zakresie-krajowego-centrum-przetwarzan.md#L805) | DU/2017/1566 art. 281 ust. 1 | merytoryczna |
| e0432910 | [DU/2023/1972 art. 108 pkt 1](../../../dane/ustawy/2023/2023-1972-o-niektorych-zawodach-medycznych.md#L1381) | DU/2023/1972 art. 105 | bez skutku |
| e0422363 | [DU/2023/412 art. 147a ust. 11](../../../dane/ustawy/2023/2023-0412-o-planie-strategicznym-dla-wspolnej-polityki-rolnej-na-lata-2023-2027.md#L1991) | DU/2023/412 art. 65 ust. 7 | bez skutku |
| e0423904 | [DU/2023/650 art. 49](../../../dane/ustawy/2023/2023-0650-o-krajowej-sieci-onkologicznej.md#L927) | DU/2023/650 art. 17 ust. 4 | bez skutku |
| e0423936 | [DU/2023/650 art. 58 pkt 2](../../../dane/ustawy/2023/2023-0650-o-krajowej-sieci-onkologicznej.md#L969) | DU/2023/650 art. 20 ust. 2 | bez skutku |
| e0423937 | [DU/2023/650 art. 58 pkt 2](../../../dane/ustawy/2023/2023-0650-o-krajowej-sieci-onkologicznej.md#L969) | DU/2023/650 art. 20 ust. 4 | bez skutku |
| e0423938 | [DU/2023/650 art. 58 pkt 2](../../../dane/ustawy/2023/2023-0650-o-krajowej-sieci-onkologicznej.md#L969) | DU/2023/650 art. 20 ust. 5 | bez skutku |
| e0432949 | [DU/2024/123 art. 6](../../../dane/ustawy/2024/2024-0123-o-szczegolnych-rozwiazaniach-sluzacych-realizacji-ustawy-budzetowej-na-rok-2024.md#L41) | DU/2019/1123 art. 9 | bez skutku |
| e0433088 | [DU/2024/123 art. 28](../../../dane/ustawy/2024/2024-0123-o-szczegolnych-rozwiazaniach-sluzacych-realizacji-ustawy-budzetowej-na-rok-2024.md#L305) | DU/2022/583 art. 50c ust. 6 | bez skutku |
| e0433089 | [DU/2024/123 art. 28](../../../dane/ustawy/2024/2024-0123-o-szczegolnych-rozwiazaniach-sluzacych-realizacji-ustawy-budzetowej-na-rok-2024.md#L305) | DU/2022/583 art. 50c ust. 7 | bez skutku |
| e0443001 | [DU/2024/1925 art. 6](../../../dane/ustawy/2024/2024-1925-o-szczegolnych-rozwiazaniach-sluzacych-realizacji-ustawy-budzetowej-na-rok-2025.md#L43) | DU/2019/1123 art. 9 | bez skutku |

## 63 odrzucone alarmy

| ID | Źródło | Przyczyna kontroli GPT |
| --- | --- | --- |
| e0002418 | [DU/1964/296 art. 174 § 1 pkt 2](../../../dane/ustawy/1964/1964-0296-kodeks-postepowania-cywilnego.md#L1419) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0018005 | [DU/1989/163 art. 54 pkt 3](../../../dane/ustawy/1989/1989-0163-prawo-geodezyjne-i-kartograficzne.md#L2357) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0018597 | [DU/1989/390 art. 7 ust. 1 pkt 3](../../../dane/ustawy/1989/1989-0390-o-amnestii.md#L83) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0028801 | [DU/1991/235 art. 1 ust. 2](../../../dane/ustawy/1991/1991-0235-o-organizacjach-pracodawcow.md#L39) | Właściwy cel istnieje; indeks górny lub oznaczenie jednostki zniekształcono przy konwersji. |
| e0036033 | [DU/1991/400 art. 126 ust. 1](../../../dane/ustawy/1991/1991-0400-o-panstwowej-strazy-pozarnej.md#L3791) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0044102 | [DU/1993/34 art. 6 ust. 2 pkt 10](../../../dane/ustawy/1993/1993-0034-o-radiofonii-i-telewizji.md#L285) | Źródłem wskazania jest nota redakcyjna, a nie odesłanie w przepisie. |
| e0051757 | [DU/1995/243 art. 34 ust. 2](../../../dane/ustawy/1995/1995-0243-o-zapobieganiu-zanieczyszczaniu-morza-przez-statki.md#L1199) | Właściwy cel istnieje; indeks górny lub oznaczenie jednostki zniekształcono przy konwersji. |
| e0051799 | [DU/1995/243 art. 36c](../../../dane/ustawy/1995/1995-0243-o-zapobieganiu-zanieczyszczaniu-morza-przez-statki.md#L1291) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0054772 | [DU/1996/475 art. 4 ust. 1 pkt 3 lit. b](../../../dane/ustawy/1996/1996-0475-o-doradztwie-podatkowym.md#L111) | Źródłem wskazania jest nota redakcyjna, a nie odesłanie w przepisie. |
| e0055652 | [DU/1996/497 art. 23 ust. 3](../../../dane/ustawy/1996/1996-0497-przepisy-wprowadzajace-ustawy-reformujace-funkcjonowanie-gospodarki-i-administra.md#L365) | Źródłem wskazania jest nota redakcyjna, a nie odesłanie w przepisie. |
| e0056477 | [DU/1996/622 art. 9zc ust. 1](../../../dane/ustawy/1996/1996-0622-o-utrzymaniu-czystosci-i-porzadku-w-gminach.md#L1637) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0056487 | [DU/1996/622 art. 9zc ust. 2](../../../dane/ustawy/1996/1996-0622-o-utrzymaniu-czystosci-i-porzadku-w-gminach.md#L1639) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076538 | [DU/1997/741 art. 214a ust. 1](../../../dane/ustawy/1997/1997-0741-o-gospodarce-nieruchomosciami.md#L3097) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076542 | [DU/1997/741 art. 214a ust. 1 pkt 5](../../../dane/ustawy/1997/1997-0741-o-gospodarce-nieruchomosciami.md#L3107) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076543 | [DU/1997/741 art. 214a ust. 1 pkt 5](../../../dane/ustawy/1997/1997-0741-o-gospodarce-nieruchomosciami.md#L3107) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076548 | [DU/1997/741 art. 214b ust. 1](../../../dane/ustawy/1997/1997-0741-o-gospodarce-nieruchomosciami.md#L3123) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076567 | [DU/1997/741 art. 216a pkt 1](../../../dane/ustawy/1997/1997-0741-o-gospodarce-nieruchomosciami.md#L3157) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076796 | [DU/1997/753 art. 70 § 1](../../../dane/ustawy/1997/1997-0753-prawo-o-ustroju-sadow-wojskowych.md#L837) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076797 | [DU/1997/753 art. 70 § 1](../../../dane/ustawy/1997/1997-0753-prawo-o-ustroju-sadow-wojskowych.md#L837) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076798 | [DU/1997/753 art. 70 § 1](../../../dane/ustawy/1997/1997-0753-prawo-o-ustroju-sadow-wojskowych.md#L837) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076799 | [DU/1997/753 art. 70 § 1](../../../dane/ustawy/1997/1997-0753-prawo-o-ustroju-sadow-wojskowych.md#L837) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076800 | [DU/1997/753 art. 70 § 1](../../../dane/ustawy/1997/1997-0753-prawo-o-ustroju-sadow-wojskowych.md#L837) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076821 | [DU/1997/753 art. 70 § 1](../../../dane/ustawy/1997/1997-0753-prawo-o-ustroju-sadow-wojskowych.md#L837) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076822 | [DU/1997/753 art. 70 § 1](../../../dane/ustawy/1997/1997-0753-prawo-o-ustroju-sadow-wojskowych.md#L837) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076794 | [DU/1997/753 art. 70 § 1](../../../dane/ustawy/1997/1997-0753-prawo-o-ustroju-sadow-wojskowych.md#L837) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0076795 | [DU/1997/753 art. 70 § 1](../../../dane/ustawy/1997/1997-0753-prawo-o-ustroju-sadow-wojskowych.md#L837) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0089987 | [DU/1998/578 art. 85a ust. 1](../../../dane/ustawy/1998/1998-0578-o-samorzadzie-powiatowym.md#L1329) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0093304 | [DU/1998/930 art. 54 ust. 1](../../../dane/ustawy/1998/1998-0930-o-zryczaltowanym-podatku-dochodowym-od-niektorych-przychodow-osiaganych-przez-os.md#L1265) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0096795 | [DU/1999/688 art. 6 ust. 1](../../../dane/ustawy/1999/1999-0688-o-wykonywaniu-inicjatywy-ustawodawczej-przez-obywateli.md#L53) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0095466 | [DU/1999/96 art. 2 ust. 5](../../../dane/ustawy/1999/1999-0096-przepisy-wprowadzajace-reforme-ustroju-szkolnego.md#L65) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0099611 | [DU/2000/580 art. 4 ust. 1 pkt 2](../../../dane/ustawy/2000/2000-0580-o-krajowym-rejestrze-karnym.md#L179) | Źródłem wskazania jest nota redakcyjna, a nie odesłanie w przepisie. |
| e0099922 | [DU/2000/580 art. 19 ust. 1b](../../../dane/ustawy/2000/2000-0580-o-krajowym-rejestrze-karnym.md#L1369) | Właściwy cel istnieje; indeks górny lub oznaczenie jednostki zniekształcono przy konwersji. |
| e0100845 | [DU/2000/948 art. 62 ust. 1 pkt 2](../../../dane/ustawy/2000/2000-0948-o-komercjalizacji-i-restrukturyzacji-przedsiebiorstwa-panstwowego-polskie-koleje.md#L1289) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0107166 | [DU/2001/18 art. 40 pkt 5](../../../dane/ustawy/2001/2001-0018-prawo-atomowe.md#L3641) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0107167 | [DU/2001/18 art. 40 pkt 8](../../../dane/ustawy/2001/2001-0018-prawo-atomowe.md#L3649) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0110522 | [DU/2001/508 art. 47 ust. 5](../../../dane/ustawy/2001/2001-0508-prawo-wlasnosci-przemyslowej.md#L371) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0145785 | [DU/2003/1176 art. 110c ust. 3 pkt 2](../../../dane/ustawy/2003/2003-1176-o-udzielaniu-cudzoziemcom-ochrony-na-terytorium-rzeczypospolitej-polskiej.md#L2437) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0145825 | [DU/2003/1176 art. 110f ust. 2](../../../dane/ustawy/2003/2003-1176-o-udzielaniu-cudzoziemcom-ochrony-na-terytorium-rzeczypospolitej-polskiej.md#L2517) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0146018 | [DU/2003/1176 art. 120 pkt 2](../../../dane/ustawy/2003/2003-1176-o-udzielaniu-cudzoziemcom-ochrony-na-terytorium-rzeczypospolitej-polskiej.md#L2993) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0146019 | [DU/2003/1176 art. 120 pkt 2](../../../dane/ustawy/2003/2003-1176-o-udzielaniu-cudzoziemcom-ochrony-na-terytorium-rzeczypospolitej-polskiej.md#L2993) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0146020 | [DU/2003/1176 art. 120 pkt 4](../../../dane/ustawy/2003/2003-1176-o-udzielaniu-cudzoziemcom-ochrony-na-terytorium-rzeczypospolitej-polskiej.md#L2997) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0254887 | [DU/2011/1368 art. 107a ust. 6](../../../dane/ustawy/2011/2011-1368-o-bezpieczenstwie-morskim.md#L2297) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0243187 | [DU/2011/715 art. 9a ust. 7](../../../dane/ustawy/2011/2011-0715-o-kredycie-konsumenckim.md#L259) | Właściwy cel istnieje; indeks górny lub oznaczenie jednostki zniekształcono przy konwersji. |
| e0243327 | [DU/2011/715 art. 33a](../../../dane/ustawy/2011/2011-0715-o-kredycie-konsumenckim.md#L595) | Właściwy cel istnieje; indeks górny lub oznaczenie jednostki zniekształcono przy konwersji. |
| e0243336 | [DU/2011/715 art. 36 ust. 4](../../../dane/ustawy/2011/2011-0715-o-kredycie-konsumenckim.md#L613) | Właściwy cel istnieje; indeks górny lub oznaczenie jednostki zniekształcono przy konwersji. |
| e0262779 | [DU/2013/21 art. 234 ust. 10](../../../dane/ustawy/2013/2013-0021-o-odpadach.md#L5529) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0292965 | [DU/2015/1712 art. 17 ust. 1 pkt 2](../../../dane/ustawy/2015/2015-1712-o-wykonywaniu-umowy-miedzy-rzadem-rzeczypospolitej-polskiej-a-rzadem-stanow-zjed.md#L235) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0302132 | [DU/2016/862 art. 22c ust. 6](../../../dane/ustawy/2016/2016-0862-o-przeciwdzialaniu-zagrozeniom-przestepczoscia-na-tle-seksualnym-i-ochronie-malo.md#L425) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0302134 | [DU/2016/862 art. 22c ust. 7](../../../dane/ustawy/2016/2016-0862-o-przeciwdzialaniu-zagrozeniom-przestepczoscia-na-tle-seksualnym-i-ochronie-malo.md#L427) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0331822 | [DU/2017/819 art. 36](../../../dane/ustawy/2017/2017-0819-o-kredycie-hipotecznym-oraz-o-nadzorze-nad-posrednikami-kredytu-hipotecznego-i-a.md#L629) | Właściwy cel istnieje; indeks górny lub oznaczenie jednostki zniekształcono przy konwersji. |
| e0354273 | [DU/2018/1000 art. 59 ust. 2](../../../dane/ustawy/2018/2018-1000-o-ochronie-danych-osobowych.md#L665) | Źródłem wskazania jest nota redakcyjna, a nie odesłanie w przepisie. |
| e0354274 | [DU/2018/1000 art. 59 ust. 2](../../../dane/ustawy/2018/2018-1000-o-ochronie-danych-osobowych.md#L665) | Źródłem wskazania jest nota redakcyjna, a nie odesłanie w przepisie. |
| e0348011 | [DU/2018/317 art. 46 ust. 1 pkt 2](../../../dane/ustawy/2018/2018-0317-o-elektromobilnosci-i-paliwach-alternatywnych.md#L1219) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0348013 | [DU/2018/317 art. 46 ust. 1 pkt 2a](../../../dane/ustawy/2018/2018-0317-o-elektromobilnosci-i-paliwach-alternatywnych.md#L1221) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0397122 | [DU/2021/1666 art. 2 pkt 1](../../../dane/ustawy/2021/2021-1666-o-kasach-zapomogowo-pozyczkowych.md#L41) | Właściwy cel istnieje; indeks górny lub oznaczenie jednostki zniekształcono przy konwersji. |
| e0399290 | [DU/2022/1 art. 17](../../../dane/ustawy/2022/2022-0001-o-dodatku-oslonowym.md#L175) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0410773 | [DU/2022/1715 art. 5](../../../dane/ustawy/2022/2022-1715-o-transporcie-materialow-niebezpiecznych-droga-powietrzna.md#L167) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0426838 | [DU/2023/1285 art. 14](../../../dane/ustawy/2023/2023-1285-o-konsumenckiej-pozyczce-lombardowej.md#L277) | Właściwy cel istnieje; indeks górny lub oznaczenie jednostki zniekształcono przy konwersji. |
| e0427144 | [DU/2023/1407 art. 26 pkt 2](../../../dane/ustawy/2023/2023-1407-o-kolejnym-dodatkowym-rocznym-swiadczeniu-pienieznym-dla-emerytow-i-rencistow.md#L179) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0451900 | [DU/2025/1661 art. 2 pkt 1](../../../dane/ustawy/2025/2025-1661-o-ukladach-zbiorowych-pracy-i-porozumieniach-zbiorowych.md#L45) | Właściwy cel istnieje; indeks górny lub oznaczenie jednostki zniekształcono przy konwersji. |
| e0451901 | [DU/2025/1661 art. 2 pkt 2](../../../dane/ustawy/2025/2025-1661-o-ukladach-zbiorowych-pracy-i-porozumieniach-zbiorowych.md#L47) | Właściwy cel istnieje; indeks górny lub oznaczenie jednostki zniekształcono przy konwersji. |
| e0457429 | [DU/2026/203 art. 54 pkt 1](../../../dane/ustawy/2026/2026-0203-o-wygaszeniu-rozwiazan-wynikajacych-z-ustawy-o-pomocy-obywatelom-ukrainy-w-zwiaz.md#L2657) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |
| e0457432 | [DU/2026/203 art. 54 pkt 2](../../../dane/ustawy/2026/2026-0203-o-wygaszeniu-rozwiazan-wynikajacych-z-ustawy-o-pomocy-obywatelom-ukrainy-w-zwiaz.md#L2659) | Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem. |

## Powtarzalność

Skrypt: [`narzedzia/weryfikuj_s006.py`](../../../narzedzia/weryfikuj_s006.py). Powtórzenie z zapisanym cache:

```sh
python3 narzedzia/weryfikuj_s006.py KATALOG_PODRECZNY
```

Z nowym cache: `python3 narzedzia/weryfikuj_s006.py KATALOG_PODRECZNY --pobierz --zapisz`. Wymagany `pdftotext`. Rejestr ocen kontekstu jest częścią kodu i wymaga ponownego przeglądu po zmianie korpusu.

SHA-256 badanego pliku S006: `ea4a7e1d1383fec17f2fccd855a6f7a488043a3f0a37dfd17b32087bad35cc9f`. Oryginalny plik S006 i teksty korpusu pozostają bez zmian.
