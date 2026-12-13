# S015 — CI: kompilacja korpusu Lean w GitHub Actions

- **Status:** dostarczona
- **Data:** 2026-12-13
- **Powiązane:** S004 (struktura ustaw w Lean 4)

## 1. TL;DR

Workflow GitHub Actions uruchamia `lake build` na projekcie `lean/` przy każdej zmianie w `lean/`, raz w tygodniu i na żądanie. Zielony przebieg jest publicznym dowodem, że cały korpus (wszystkie odesłania) się kompiluje.

## 2. Abstract

Zestawienie projektów prawa w Lean (lean-law-map) ocenia każde repozytorium m.in. polem `replication.ci`: `green`, gdy build Lean przechodzi w GitHub Actions, `none`, gdy repozytorium nie ma CI dla Lean. Nomystria jest w zestawieniu, ale bez workflow, więc dostaje `none`, choć `lake build` przechodzi lokalnie (S004, G2: 8 min 49 s na Apple Silicon).

Historia decyzji: 2026-12-13 użytkownik poprosił o „CI pass” widoczne w lean-law-map.

## 3. Objective

- **Cele:** workflow `.github/workflows/lean.yml` z `lake build` w `lean/`; odznaka statusu w README.
- **Poza zakresem:** testy Pythona w CI, odtwarzanie generatora (`generuj_lean.py`) w CI, zmiany w `lean/` i `dane/`.
- **Kryteria sukcesu:** przebieg workflow na `main` kończy się sukcesem.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `.github/workflows/lean.yml` | konfiguracja CI | do utworzenia |
| `README.md` | odznaka statusu | zmiana |
| `lean/` | wejście | bez zmian |

## 5. Functional Domain Changes

- Akcja `leanprover/lean-action` (v1.7.1) instaluje toolchain z `lean/lean-toolchain` i uruchamia `lake build`; wyniki `.lake` trafiają do cache GitHub.
- Checkout tylko katalogu `lean/` (sparse), bo `dane/` i `analizy/` nie są potrzebne do kompilacji.
- Wyzwalacze: push na `main` i PR ze zmianą w `lean/` lub w workflow, harmonogram tygodniowy (poniedziałek 03:17 UTC), ręcznie. Commity analiz S003 (kilka na godzinę) nie uruchamiają buildu.

## 6. Critical Path

- **Odrzucone alternatywy:** build przy każdym pushu na `main` (kilka pełnych kompilacji na godzinę bez zmiany w `lean/`); kompilacja z odtworzeniem generatora (wymaga `dane/` i Pythona, osobna decyzja).
- **Bezpieczeństwo:** uprawnienia `contents: read`, akcje przypięte do SHA commitu, `persist-credentials: false`, brak sekretów.
- **Ryzyko:** czas i pamięć runnera `ubuntu-latest` przy 2282 plikach Lean; limit zadania 120 min.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Build w CI | przebieg workflow `Lean` na `main` ze statusem `success` | GitHub Actions | zamknięcie |
| G2 | Odznaka | odznaka w README pokazuje status workflow | podgląd README | zamknięcie |

## 8. Expected Outcome

Zielony przebieg w zakładce Actions i odznaka „Lean: passing” w README; przy następnym odświeżeniu lean-law-map pole `replication.ci` może zmienić się na `green` (decyzja należy do autora zestawienia).

## 9. Additional Information

- 2026-12-13: workflow dodany. Pierwszy przebieg ([49164239175](https://github.com/michalasobczak/nomystria-polskie-prawo-lean/actions/runs/49164239175), commit `d3870ed`): `success`, `lake build` całego korpusu 18 min 19 s, całe zadanie 18 min 23 s na `ubuntu-latest`. G1 i G2 zaliczone.
