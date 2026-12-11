# S008: wątpliwe martwe odesłania: próba i pełny przegląd

Materiał przeglądu [S008](../../../specs/S008-przeglad-watpliwych-odeslan.md). Wynik czytelny: próba 161 w [rozstrzygniecia.md](rozstrzygniecia.md); świeża próba reguł i pełny przegląd 6 186 pozycji (sekcja 9 specyfikacji, etapy 1 i 2) w [pelny_przeglad.md](pelny_przeglad.md); 187 trafnych w przepisach merytorycznych z dowodami w [trafne_merytoryczne.md](trafne_merytoryczne.md).

| Plik | Zawartość |
| --- | --- |
| `rozstrzygniecia.json` | 161 pozycji próby, jedna na `id` z `martwe-odeslania.json`: `werdykt`, `przyczyna`, `uzasadnienie`, `dowod` (plik ELI, cytat i zwykle strona), `eli` (linki do aktu na eli.gov.pl i do PDF z API ELI), `ocena_1` i `ocena_2` (obie oceny), `korekta` (werdykt pierwszej oceny poprawiony) |
| `przeglad_watpliwych.py` | `proba`: odtworzenie próby z ziarna; `zestaw`: szacunki, zgodność ocen, reguły i trzy pliki poniżej |
| `podsumowanie.json` | wszystkie liczby S008: szacunki w trzech wariantach, zgodność ocen, warstwy, reguły |
| `reguly.csv` | 6 752 pozycji objętych siedmioma regułami filtra: `id`, warstwa, liczba reguł, reguły |
| `rozstrzygniecia.md` | tabele i lista 161 rozstrzygnięć |
| `proba_regul.json` | etap 1: 105 pozycji świeżej próby reguł, pola jak w `rozstrzygniecia.json` bez `ocena_1` i `ocena_2` |
| `pelny_przeglad.json` | etap 2: 6 186 pozycji poza filtrem: `partia`, `werdykt`, `przyczyna`, `uzasadnienie`, `dowod`, `eli`; `kontrola` (ślepa druga ocena, 309 pozycji); `korekta` i `ocena_glowna` (werdykt poprawiony po ponownym sprawdzeniu) |
| `pelny_przeglad.py` | `proba-regul`: odtworzenie świeżej próby reguł z ziarna; `zestaw`: kontrola SHA-256 wejścia, liczby etapów 1 i 2 i cztery pliki poniżej |
| `test_s008.py` | testy regresji kodu i specyfikacji S008 (`unittest`, bez sieci), w tym bramki negatywne |
| `podsumowanie_pelne.json` | wszystkie liczby etapów 1 i 2: reguły, wynik przeglądu, warstwy, kontrola ślepa, porównanie z próbą 161 |
| `reguly_po_probie.csv` | 6 682 pozycji filtra po poprawce reguły 7 |
| `pelny_przeglad.md`, `trafne_merytoryczne.md` | wyniki etapów 1 i 2; lista trafnych merytorycznych według ustaw, z cytatem i dowodem |

Odtworzenie (biblioteka standardowa, bez sieci):

```bash
python3 lean/wyniki/s008/przeglad_watpliwych.py proba
python3 lean/wyniki/s008/przeglad_watpliwych.py zestaw
python3 lean/wyniki/s008/pelny_przeglad.py proba-regul
python3 lean/wyniki/s008/pelny_przeglad.py zestaw
python3 -m unittest lean/wyniki/s008/test_s008.py
```
