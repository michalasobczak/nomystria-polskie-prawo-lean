# S003 — przebieg analiz: ustawa po ustawie, z tabelą wyników w README

- **Status:** dostarczona (przebieg zakończony 2026-12-21)
- **Data:** 2026-12-08
- **Powiązane:** S002 (prompt analizy ustawy), S001 (opis danych)

## 1. TL;DR

Prompt z S002 analizuje po kolei wszystkie 1176 ustaw z korpusu, od najnowszej, jedna po drugiej, kolejna do minuty po zakończeniu poprzedniej (do 2026-12-10: co godzinę, potem co 15 i co 5 minut). Każdy raport trafia do `analizy/`, a tabela wyników w `README.md` jest przebudowywana i publikowana po każdej analizie. Przebieg prowadzi skrypt [`narzedzia/przebieg.py`](../narzedzia/przebieg.py) uruchamiany co godzinę przez harmonogram systemu.

## 2. Abstract

S002 dostarczyła prompt i jedną próbę (`DU/2018/1540`). Użytkownik chce przejść przez cały korpus ustawa po ustawie i widzieć postęp w README. Analiza jednej ustawy to sesja agenta AI, który czyta ustawę i przepisy ogólne z korpusu, więc trwa od kilku do kilkudziesięciu minut. Tempo jednej ustawy na godzinę rozkłada koszt i obciążenie w czasie (ok. 49 dni dla całego korpusu) i daje czas na przegląd pierwszych wyników przed dalszym przebiegiem.

Skrypt robi tylko to, czego model nie powinien robić sam: wybiera kolejną ustawę, uruchamia agenta z uprawnieniami tylko do odczytu, zapisuje raport z metadanymi, mechanicznie sprawdza cytaty, przebudowuje tabelę i publikuje zmianę.

## 3. Objective

- **Cele:**
  - Kolejka: wszystkie ustawy z `dane/indeks.csv` bez Konstytucji (1176), posortowane po `data_aktu` od najnowszej, przy równej dacie po `eli` malejąco.
  - Jedna analiza na uruchomienie, uruchomienie co minutę z crona (`* * * * *`); gdy poprzednia analiza jeszcze trwa, blokada kończy uruchomienie bez działania. Ustawa obecna w dzienniku przebiegu nie jest analizowana ponownie.
  - Raport w `analizy/DU_RRRR_POZ.md` z nagłówkiem YAML dopisanym przez skrypt (sekcja 5).
  - Mechaniczne sprawdzenie cytatów: każdy cytat w formacie „> „…”” musi występować dosłownie (po normalizacji białych znaków) w korpusie. Wynik w nagłówku raportu i w tabeli.
  - Tabela w `README.md` między znacznikami `<!-- analizy:start -->` i `<!-- analizy:end -->`, posortowana po dacie ustawy od najnowszej, z linią postępu.
  - Dziennik `analizy/przebieg.csv`: każde uruchomienie z wynikiem, czasem, modelem i wersją promptu.
  - Commit i push po każdej analizie.
- **Poza zakresem:**
  - przegląd prawniczy znalezisk (wyniki są materiałem do przeglądu, nie gotowymi inicjatywami);
  - analiza Konstytucji (zmiana Konstytucji to inna procedura niż inicjatywa ustawodawcza);
  - podział dużych ustaw na części (do rozważenia po pierwszych wynikach, sekcja 9);
  - zmiany w promptcie S002.
- **Kryteria sukcesu:** G1–G5 zaliczone przed włączeniem harmonogramu.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `narzedzia/przebieg.py` | skrypt (Python, tylko biblioteka standardowa) | utworzony |
| `narzedzia/straznik_odczytu.py`, `narzedzia/test_bezpieczenstwo.py` | hook ograniczający odczyt do `dane/` i jego testy (przegląd bezpieczeństwa 2026-12-11) | utworzony |
| `analizy/DU_RRRR_POZ.md` | raporty | tworzone przez przebieg |
| `analizy/przebieg.csv` | dziennik przebiegu | tworzony przez przebieg |
| `analizy/DU_2018_1540-2026-12-08.md` | raport z próby G6 w S002, nagłówek YAML dopisany przez `--importuj` | opublikowany |
| `README.md` (tabela wyników), `CHANGELOG.md` | dokument | do zmiany |
| harmonogram systemu (launchd na macOS) | konfiguracja lokalna, poza repozytorium | do utworzenia |
| `prompty/analiza-ustawy.md`, `dane/` | wejście | bez zmian |

## 5. Functional Domain Changes

- **Stan obecny:** analizę jednej ustawy uruchamia się ręcznie. Wyniki nie są publikowane.
- **Stan docelowy:** co minutę (gdy poprzednia analiza się skończyła) skrypt analizuje kolejną ustawę i publikuje raport oraz zaktualizowaną tabelę.
- **Uruchomienie agenta:** `claude -p` (Claude Code bez interfejsu) w katalogu repozytorium, model `claude-opus-5-5`, wysiłek `medium` (do 2026-12-14 `high`, krótko `low`; wysiłek każdej analizy zapisany w jej metadanych), narzędzia tylko do odczytu (`Read`, `Grep`, `Glob`) ograniczone do `dane/` hookiem `narzedzia/straznik_odczytu.py` (przekazanym flagą `--settings`), bez wczytywania ustawień projektu i użytkownika (`--setting-sources ""`), bez serwerów MCP, bez zapisu sesji, limit czasu 55 minut. Przed analizą przebieg sprawdza, czy w repozytorium nie ma plików konfiguracji ani instrukcji agentów (`.claude/`, `.gemini/`, `.codex/`, `CLAUDE.md`, `CLAUDE.local.md`, `AGENTS.md`, `GEMINI.md`, `.mcp.json`); jeśli są, kończy bez analizy i bez wpisu. Raport ze wzorcem sekretu (klucz prywatny, token GitHub, Anthropic, OpenAI, Google, AWS, Slack, Hugging Face, GitLab, klucz publiczny SSH) nie jest publikowany i liczy się jako nieudana próba. Treść promptu to część pliku `prompty/analiza-ustawy.md` poniżej pierwszej linii `---`, z `{{USTAWA}}` zastąpionym ścieżką pliku ustawy.
- **Zapis raportu:** skrypt wyjmuje raport z bloku ````markdown (albo bierze całą odpowiedź, jeśli zaczyna się od „# Analiza:”). Odpowiedź bez nagłówka „# Analiza:” to błąd. Nagłówek YAML raportu:
  - `eli`, `tytul`, `data_aktu`, `plik`;
  - `data_analizy`, `model`, `wysilek`, `wersja_promptu`;
  - `znaleziska`, `waga_wysoka`, `waga_srednia`, `waga_niska` (z nagłówków „### Zn. … [KOD, waga: …, pewność: …]”);
  - `odrzucone`, `do_sprawdzenia` (liczba wierszy tabel w tych sekcjach);
  - `cytaty`, `cytaty_zgodne`.
- **Tabela w README:** kolumny: data uchwalenia ustawy, ustawa (odsyłacz do raportu), liczba problemów (podział według wagi w linii postępu i w raporcie), czas zakończenia analizy (z dziennika). Wiersze od najnowszej analizy. Wynik kontroli cytatów jest w nagłówku raportu, nie w tabeli. Nad tabelą linia postępu („Przeanalizowano N z 1176 ustaw”) i zastrzeżenie, że to wyniki analizy AI niesprawdzone przez prawnika. Ustawy z błędem analizy są w tabeli oznaczone i nie liczą się jako przeanalizowane.
- **Przypadki brzegowe:**
  - poprzednie uruchomienie jeszcze trwa: blokada (katalog `.przebieg/blokada`), nowe uruchomienie kończy się bez działania;
  - limit konta Claude (HTTP 429): przebieg kończy się bez wpisu w dzienniku i bez publikacji, a próba się nie liczy; kolejne uruchomienie ponawia tę samą ustawę;
  - inny błąd lub przekroczenie czasu: przebieg kończy się bez wpisu w dzienniku i bez publikacji, a kolejne uruchomienie ponawia (licznik prób w `.przebieg/proby.json`); po 3 próbach wiersz `blad` w dzienniku i publikacja, ustawa nie wraca do kolejki automatycznie (ponowienie: usunąć wiersz z dziennika);
  - repozytorium nie jest na gałęzi `main` albo trwa rebase/merge: uruchomienie kończy się bez działania;
  - push się nie udał: commit zostaje lokalnie i wyjdzie przy następnym pushu;
  - brzmienie `pierwotne (zmieniana)`: prompt każe zatrzymać analizę; raport bez znalezisk z wyjaśnieniem jest poprawnym wynikiem.
- **Wpływ na dane:** brak. Skrypt nie zmienia `dane/` ani promptu.

## 6. Critical Path

1. Ta specyfikacja.
2. Skrypt `narzedzia/przebieg.py` z trybami: jedno uruchomienie (domyślny), `--tabela` (tylko przebudowa tabeli), `--sucho` (wybór ustawy i polecenie bez uruchamiania agenta).
3. Przeniesienie raportu z próby G6 do `analizy/DU_2018_1540.md` z nagłówkiem i wpisem w dzienniku.
4. Próba: jedno ręczne uruchomienie na najnowszej ustawie, przegląd raportu, tabeli i commita.
5. Włączenie harmonogramu co godzinę.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Kolejka | `--sucho` wskazuje najnowszą nieprzeanalizowaną ustawę, kolejka ma 1176 pozycji bez Konstytucji | polecenie | włączenie harmonogramu |
| G2 | Agent tylko czyta | polecenie agenta zawiera wyłącznie narzędzia `Read`, `Grep`, `Glob`, hook strażnika i `--setting-sources ""`; strażnik odrzuca odczyt spoza `dane/` (`narzedzia/test_bezpieczenstwo.py`); po uruchomieniu `git status` pokazuje zmiany tylko w `analizy/` i `README.md` | przegląd polecenia, `git status` | włączenie harmonogramu |
| G3 | Raport i cytaty | raport z próby ma nagłówek YAML zgodny z sekcją 5, liczby w nagłówku zgadzają się z treścią, sprawdzenie cytatów daje wynik | przegląd raportu | włączenie harmonogramu |
| G4 | Tabela | tabela ma wiersz dla każdego raportu, posortowana od najnowszej ustawy, linia postępu zgadza się z dziennikiem, reszta README bez zmian | `--tabela`, `git diff README.md` | włączenie harmonogramu |
| G5 | Publikacja | commit zawiera tylko raport, dziennik i README; push na `main` się udał | `git show --stat` | włączenie harmonogramu |

## 8. Expected Outcome

- **Efekt bezpośredni:** publiczna, rosnąca tabela analiz ustaw z odsyłaczami do raportów.
- **Efekt mierzalny:** liczba przeanalizowanych ustaw, znalezisk według wagi, odsetek zgodnych cytatów, czas jednej analizy.
- **Skutki uboczne:**
  - Publiczne raporty zawierają niezweryfikowane wnioski AI o wadach obowiązującego prawa. Zastrzeżenie nad tabelą i w README to minimum; przegląd prawniczy jest warunkiem użycia znaleziska jako inicjatywy.
  - Przebieg zużywa limity konta Claude (albo budżet API) przez ok. 49 dni.
  - README rośnie do ok. 1200 linii. To świadomy wybór użytkownika (tabela w README, a nie w osobnym pliku).
- **Wycofanie:** zatrzymanie harmonogramu (`launchctl bootout`), usunięcie skryptu; raporty i tabela zostają w historii.

## 9. Additional Information

- **Zakończenie (2026-12-21):** przeanalizowano 1176 z 1176 ustaw, każda ze statusem `ok` w dzienniku; 2990 problemów (waga wysoka 42, średnia 1986, niska 962); cytaty zgodne 18886 z 18900. Wysiłek według metadanych: 533 raporty `high`, 642 `medium`, 1 bez zapisu (próba G6). Harmonogram wyłączony. Znaleziska nadal nie są sprawdzone przez prawnika.
- **Decyzje użytkownika (2026-12-08):** ustawa po ustawie; tabela w README aktualizowana na bieżąco; jedna ustawa na godzinę; sortowanie od najnowszej daty.
- **Decyzja użytkownika (2026-12-10):** tempo co 15 minut zamiast co godzinę, bez innych zmian w skrypcie.
- **Decyzja użytkownika (2026-12-11):** cron co 5 minut (`*/5`). Analiza trwa średnio 7,6 min, więc uruchomienie w trakcie trwającej analizy trafia na blokadę i kończy się bez działania; kolejna ustawa startuje do 5 minut po zakończeniu poprzedniej (około 10 minut na ustawę).
- **Decyzja użytkownika (2026-12-11, później):** cron co minutę (`* * * * *`), czyli przerwa między analizami do 1 minuty. Uruchomienia w trakcie analizy kończą się na blokadzie (wpis „poprzednie uruchomienie trwa” w logu).
- **Przegląd bezpieczeństwa (2026-12-11):** próba na modelu Haiku pokazała, że reguły `--allowedTools "Read(./dane/**)"` w trybie `dontAsk` nie blokują odczytu spoza repozytorium (model przeczytał plik testowy z `/tmp`), a `--setting-sources project` wykonuje hooki z `.claude/settings.json` repozytorium. Stąd strażnik odczytu jako hook PreToolUse, `--setting-sources ""`, wstrzymanie przy plikach konfiguracji agentów i kontrola sekretów w raporcie. Decyzja użytkownika: ograniczenia obowiązują, choć przebieg działa w wyizolowanej maszynie wirtualnej.
- **Decyzje użytkownika (2026-12-09):** wznowienie po S004; raporty w osobnych plikach w `analizy/`; w README liczba problemów z gradacją według wagi (wysoka, średnia, niska); start od razu, dalej automatycznie; węższa tabela; najnowsza analiza na górze, kolumna „Cytaty” zastąpiona datą analizy; bez kolumny „W / Ś / N”.
- **Kontrola cytatów:** liczy cytaty w liniach `> „…” (…)`. W raporcie z próby (prompt 1.0) 5 z 35 to projekty zmian zapisane w cudzysłowie, więc wynik 30/35 jest oczekiwany; od wersji 1.1 projekty są w blokach `text`.
- **Decyzje domyślne:** model Opus 5.5 (próba G6 była na tym modelu; porównanie z Sonnetem odłożone); zakres wszystkie ustawy bez Konstytucji; kolejność analizy i tabeli według `data_aktu`.
- **Odrzucone alternatywy:**
  - Message Batches API (50% taniej): prompt działa jako agent, który doczytuje przepisy ogólne, a batch obsługuje pojedyncze zapytania;
  - zaplanowane sesje Claude zamiast skryptu: mniej powtarzalne, metadane i tabela zależałyby od modelu;
  - osobny klon repozytorium dla przebiegu: bezpieczniejszy przy równoległej pracy, ale skrypt i tak commituje tylko swoje pliki.
- **Ryzyka:** największe ustawy (KC, KPA, ustawy podatkowe, do ok. 450 tys. tokenów) mogą przekroczyć limit czasu albo dać płytszą analizę. Kolejność od najnowszych odsuwa je w czasie; po pierwszych wynikach do rozstrzygnięcia podział na rozdziały.
- **Otwarte pytania:**
  - Czy po kilkudziesięciu analizach zrobić porównanie z Sonnetem 5.5 (koszt a trafność)?
  - Czy dodać do tabeli kolumnę z wynikiem przeglądu człowieka?
