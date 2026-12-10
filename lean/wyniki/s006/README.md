# S006: werdykty i kontrole

Materiał źródłowy przeglądu [S006](../../../specs/S006-przeglad-martwych-odeslan.md). Wynik zbiorczy: [martwe-odeslania-przeglad.md](../martwe-odeslania-przeglad.md).

| Plik | Zawartość |
| --- | --- |
| `werdykty_01.jsonl` … `werdykty_08.jsonl` | werdykty agentów AI, po jednej paczce (75 pozycji, ostatnia 60), jedna linia na pozycję: `id`, `werdykt`, `przyczyna`, `uzasadnienie` |
| `proba.txt` | 20 id próbki S004 (`random.Random(20261208).sample`) |
| `proba_s004_oczekiwane.json` | wynik ręcznego przeglądu tej próbki z S004 (17 trafnych, 3 fałszywe alarmy), wzorzec dla G2 |
| `kontrola_g3.txt` | 20 id spoza próbki do niezależnej kontroli (`random.Random(20261210)`) |
| `kontrola_g3_moje.json` | niezależna ocena tych 20 pozycji przed porównaniem z agentami: lista dopuszczalnych werdyktów, pierwszy to preferowany |

Jedna zmiana po fakcie: w `werdykty_05.jsonl` cztery pozycje (e0202444, e0222788, e0222789, e0215503) zmieniono z „fałszywy alarm / inne” na `trafne_merytoryczne`. Uzasadnienie zaczyna się wtedy od „Wadliwy adres w tekście ustawy (ujednolicone z regułą S006…)”. Reguła: błąd adresu w samym tekście ustawy to wada prawa, a nie fałszywy alarm (S006, sekcja 5).

## Odtworzenie

```bash
python3 narzedzia/przeglad_odeslan.py zestaw lean/wyniki/s006   # G1 i pliki wynikowe
python3 narzedzia/przeglad_odeslan.py kontrole                  # G2 i G3
python3 narzedzia/sprawdz_eli.py KATALOG_PODRĘCZNY              # G5, pobiera teksty jednolite z API ELI
```

Paczki z kontekstem dla agentów odtwarza `python3 narzedzia/przeglad_odeslan.py kontekst KATALOG`.
