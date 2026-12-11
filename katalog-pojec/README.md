# Katalog językowy ustaw (S009)

Katalog zwrotów, którymi polskie ustawy wyrażają normy: formuł, wyrazów modalnych, predykatów, konstrukcji biernych i zwrotnych, przeczeń, warunków, terminów, odesłań, spójników wyliczeń, wprowadzeń do wyliczeń i tytułów jednostek systematyzujących. Każdy przyjęty wpis ma rolę z listy S010, czyli mówi, czym jest przepis (`typ:*`) albo jaką jego część oznacza (`skladnik:*`). Specyfikacja: [S009](../specs/S009-katalog-jezykowy.md).

## Pliki

| Plik | Co zawiera |
| --- | --- |
| `drzewo.py` | drzewo aktu z parsera S004 i fragmenty tekstu własnego węzłów (tekst, wprowadzenie, część wspólna, tytuł) |
| `normalizacja.py` | czyszczenie tekstu, łączenie przeniesień, tokeny |
| `kandydaci.py` | wydobycie kandydatów w warstwach W1–W12 → `kandydaci/W*.csv`, `kandydaci/podsumowanie.json` |
| `PRZEGLAD.md` | instrukcja przeglądu: role, wskazówki dla warstw, rozstrzygnięcia sporów |
| `przeglad.py` | partie przeglądu, walidacja, spójność, ślepa próba, scalenie → `katalog.csv` |
| `przeglad/partie/`, `przeglad/wyniki/` | wejście i wynik każdej partii |
| `przeglad/korekty/*.csv` | poprawki po kontroli spójności i ślepej próbie, nakładane przy scaleniu |
| `katalog.csv` | katalog: wszystkie wpisy ze statusem, rolą i przykładem |
| `pokrycie.py` | pokrycie korpusu przez katalog i próba reszty → `wyniki/pokrycie.json`, `wyniki/probka_*.csv` |
| `test_katalog.py` | testy bramek G1, G3, G4, G5, G8 |
| `wyniki/raport.md` | raport: liczby, przegląd, kontrola jakości, pokrycie, nasycenie |

## Uruchomienie

```sh
python3 katalog-pojec/kandydaci.py                 # kandydaci (ok. 1 min, 1,6 GB RAM)
python3 katalog-pojec/przeglad.py stan             # stan przeglądu
python3 katalog-pojec/przeglad.py scal             # katalog.csv
python3 katalog-pojec/pokrycie.py                  # pokrycie (ok. 2 min)
python3 katalog-pojec/pokrycie.py probka           # próba reszty z ziarnem z wyniki/ziarno.txt
python3 -m unittest katalog-pojec/test_katalog.py  # bramki
```

Wszystko działa na Pythonie 3 z biblioteką standardową, bez sieci i bez modeli językowych. Model językowy (Claude) występuje tylko w przeglądzie wpisów. Każda jego decyzja jest zapisana w `przeglad/wyniki/` z uzasadnieniem w `uwagi`.

## Jak czytać wpis

`wzorzec` jest w postaci znormalizowanej (małe litery, liczby jako `<n>`). `rodzaj_wzorca` mówi, jak go dopasować:

- `dokładny`: ciąg tokenów w zdaniu składowym (W1, W2, W7, W9, W11, W12);
- `warianty`: forma lp. lub lm. czasownika, np. `wydaje|wydają` (W3);
- `konstrukcja`: posiłkowy + imiesłów, wyraz + „się”, „nie” + wyraz (W4–W6);
- `szablon`: termin z liczbą i jednostką czasu (W8);
- `zakończenie`: ostatni wyraz lub znak przedostatniego elementu wyliczenia (W10).

Dopasowanie w `pokrycie.py` używa tych samych funkcji co wydobycie kandydatów, więc wpis pasuje dokładnie tam, gdzie był liczony. Wpis wieloznaczny ma kilka ról i uwagę. O tym, która rola obowiązuje w konkretnym przepisie, rozstrzyga kontekst w S010.
