# S016 — Kompilacja Lean z katalogu głównego

- **Status** — dostarczona
- **Data** — 2026-12-14
- **Powiązane** — S004, S015

## 1. TL;DR

Polecenie `lake build` w katalogu głównym kompiluje korpus z `lean/`. Obie lokalizacje korzystają z tych samych źródeł i tej samej wersji Lean.

## 2. Abstract

Dotąd projekt Lake znajdował się wyłącznie w `lean/`. Filtr „Lean registry rule” na mapie lean-law-map sprawdza obecność manifestu w katalogu głównym. Dodajemy w nim działający pakiet, który korzysta z istniejącego projektu jako lokalnej zależności.

## 3. Objective

Użytkownik może rozpocząć kompilację bez zmiany katalogu. Zachowujemy dotychczasowe polecenia generatora i CI.

## 4. Artefact Inventory

| Plik | Rola |
| --- | --- |
| `lakefile.toml` | Pakiet nomystria_root i zależność od lean/ |
| `lean-toolchain` | Wersja Lean zgodna z lean/lean-toolchain |
| `lake-manifest.json` | Manifest wygenerowany przez Lake |
| `Korpus.lean` | Import modułu Nomystria |
| `.gitignore` | Pominięcie lokalnego katalogu /.lake/ |

## 5. Functional Domain Changes

Domyślna biblioteka Korpus importuje moduł zbiorczy wygenerowany w S004. Dzięki temu błąd w którejkolwiek z importowanych ustaw przerywa kompilację z katalogu głównego.

## 6. Critical Path

Po zmianie wersji Lean należy zaktualizować oba pliki lean-toolchain. Po zmianie zależności należy wykonać `lake update` w lean/, a następnie w katalogu głównym.

## 7. Control Gates

| Bramka | Weryfikacja |
| --- | --- |
| Zgodność wersji | `cmp lean-toolchain lean/lean-toolchain` |
| Pełna kompilacja | `lake build` kończy się powodzeniem i powstaje `.lake/build/lib/lean/Korpus.olean` |
| Dotychczasowy sposób kompilacji | `(cd lean && lake build)` kończy się powodzeniem |
| Brak zmian w korpusie | `git diff --exit-code HEAD -- lean/` |

## 8. Expected Outcome

Oba polecenia wykorzystują wyniki kompilacji z lean/.lake/. Usunięcie pakietu głównego nie wymaga zmian w lean/.

## 9. Additional Information

Workflow S015 nadal buduje projekt w lean/. Przy aktualizacji Lake trzeba osobno sprawdzić kompilację z katalogu głównego.
