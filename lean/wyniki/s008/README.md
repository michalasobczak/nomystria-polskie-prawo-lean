# S008: próba wątpliwych martwych odesłań

Materiał przeglądu [S008](../../../specs/S008-przeglad-watpliwych-odeslan.md). Wynik czytelny: [rozstrzygniecia.md](rozstrzygniecia.md).

| Plik | Zawartość |
| --- | --- |
| `rozstrzygniecia.json` | 161 pozycji próby, jedna na `id` z `martwe-odeslania.json`: `werdykt`, `przyczyna`, `uzasadnienie`, `dowod` (plik ELI, cytat i zwykle strona), `eli` (linki do aktu na eli.gov.pl i do PDF z API ELI), `ocena_1` i `ocena_2` (obie oceny), `korekta` (werdykt pierwszej oceny poprawiony) |
| `przeglad_watpliwych.py` | `proba`: odtworzenie próby z ziarna; `zestaw`: szacunki, zgodność ocen, reguły i trzy pliki poniżej |
| `podsumowanie.json` | wszystkie liczby S008: szacunki w trzech wariantach, zgodność ocen, warstwy, reguły |
| `reguly.csv` | 6 752 pozycji objętych siedmioma regułami filtra: `id`, warstwa, liczba reguł, reguły |
| `rozstrzygniecia.md` | tabele i lista 161 rozstrzygnięć |

Odtworzenie (biblioteka standardowa, bez sieci):

```bash
python3 lean/wyniki/s008/przeglad_watpliwych.py proba
python3 lean/wyniki/s008/przeglad_watpliwych.py zestaw
```
