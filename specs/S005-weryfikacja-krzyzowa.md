# S005 — weryfikacja krzyżowa analiz innymi modelami AI

- **Status:** anulowana (2026-12-11, zastąpiona przez S013)
- **Data:** 2026-12-09
- **Powiązane:** S002 (prompt analizy ustawy), S003 (przebieg analiz), S013 (zastępuje tę specyfikację)

> **Anulowana 2026-12-11 decyzją użytkownika.** Weryfikację krzyżową analiz realizuje [S013](S013-weryfikacja-krzyzowa-gemini.md) (Gemini 4 Neon). Tekst poniżej zostaje bez zmian jako zapis pierwotnego planu.

## 1. TL;DR

Każde znalezisko z analiz S003 sprawdzają niezależnie modele innych dostawców: Anthropic Fable, OpenAI GPT, Google Gemini i DeepSeek. Dodatkowo drugi model wykonuje własną analizę tej samej ustawy, żeby uzupełnić przegląd o znaleziska pominięte przez pierwszy. Znaleziska nie są kasowane. Każde dostaje status (potwierdzone, sporne, niepotwierdzone) z werdyktami i argumentami weryfikatorów, a tabela w README pokazuje wynik weryfikacji. Wartość werdyktów mierzymy na zestawie znalezisk kontrolnych, o których wiadomo, że są fałszywe.

## 2. Abstract

Analizę ustawy w S003 wykonuje jeden model (Claude Opus 5.5). Jedyną kontrolą jest mechaniczne sprawdzenie, czy cytaty występują dosłownie w korpusie. Kontrola cytatów potwierdza, że przesłanki tekstowe istnieją. Nie potwierdza, że wniosek z nich jest trafny, że wada jest istotna ani że inny przepis nie zamyka luki. Raporty są publiczne i opatrzone zastrzeżeniem, że to niesprawdzony wynik AI.

Opieranie oceny prawa na jednym mechanizmie łamie zasadę kontroli. Jeden model ma swoje systematyczne błędy: pomija te same przepisy ogólne, przecenia te same rodzaje wad i nie widzi własnych pominięć. Weryfikacja przez modele innych dostawców wprowadza drugą linię kontroli. Analiza równoległa innym modelem pokazuje, co pierwszy model przeoczył.

Zgodność modeli nie jest dowodem trafności. Modele uczą się na podobnych danych i mogą mylić się w ten sam sposób. Mają też skłonność do przytakiwania tekstowi, który dostają do oceny. Dlatego specyfikacja nie usuwa znalezisk głosowaniem, wymaga potwierdzeń od różnych dostawców, a odrzucenie liczy tylko z argumentem sprawdzalnym w korpusie. Skłonność każdego modelu do przytakiwania mierzy na zestawie kontrolnym. Ostatnim ogniwem pozostaje przegląd człowieka, a specyfikacja przygotowuje do niego dane.

## 3. Objective

- **Cele:**
  - **Weryfikacja (W):** każde znalezisko z raportu S003 ocenia co najmniej trzech weryfikatorów spośród: Fable, GPT, Gemini, DeepSeek. Autor znaleziska nie weryfikuje własnego znaleziska.
  - **Analiza równoległa (R):** drugi model (Fable, a jeśli pilot to potwierdzi, także Gemini) analizuje tę samą ustawę promptem S002. Znaleziska nowe, nieobecne w raporcie Opusa, przechodzą weryfikację W jak każde inne.
  - **Status znaleziska** według reguł z sekcji 5, z werdyktami i argumentami każdego weryfikatora.
  - **Kalibracja:** zestaw co najmniej 12 znalezisk kontrolnych, fałszywych z założenia. Każdy model przechodzi go przed dopuszczeniem do weryfikacji i po każdej zmianie modelu albo promptu.
  - **Publikacja:** plik weryfikacji dla każdego raportu, kolumna „Weryfikacja” w tabeli README, dziennik wywołań z kosztem.
  - **Przegląd człowieka:** plik, w którym człowiek zapisuje własną ocenę znalezisk z losowej próby, żeby zmierzyć trafność statusów.
- **Poza zakresem:**
  - zmiany w promptcie S002 i w raportach S003 (raporty zostają bez zmian);
  - analiza równoległa modelami GPT i DeepSeek (brak lokalnego środowiska agenta z dostępem tylko do odczytu; sekcja 9);
  - rekrutacja prawnika do przeglądu (specyfikacja definiuje tylko format i próbę);
  - automatyczne poprawianie raportów albo propozycji zmian na podstawie werdyktów.
- **Kryteria sukcesu:** G1–G9 zaliczone przed włączeniem harmonogramu. Po pierwszym przeglądzie człowieka odsetek trafnych znalezisk wśród „potwierdzonych” jest wyższy niż wśród wszystkich znalezisk (sekcja 8).

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `prompty/weryfikacja-znaleziska.md` | prompt weryfikatora, wersja 1.0 | do utworzenia |
| `narzedzia/weryfikacja.py` | skrypt (Python, tylko biblioteka standardowa) | do utworzenia |
| `narzedzia/modele.json` | konfiguracja: model, dostawca, adres API, cena za token, limit kontekstu | do utworzenia; identyfikatory modeli GPT, Gemini i DeepSeek [DO USTALENIA] |
| `analizy/weryfikacja/DU_RRRR_POZ.md` | wynik weryfikacji raportu: statusy, werdykty, argumenty | tworzone przez skrypt |
| `analizy/weryfikacja/surowe/DU_RRRR_POZ-<model>.json` | surowe odpowiedzi weryfikatorów i treść zapytania bez tekstu ustawy | tworzone przez skrypt |
| `analizy/rownolegle/DU_RRRR_POZ-<model>.md` | raporty analizy równoległej, nagłówek YAML jak w S003 | tworzone przez skrypt |
| `analizy/weryfikacja/kontrolne/K01.md` … | znaleziska kontrolne w formacie S002 z opisem, dlaczego są fałszywe | do utworzenia, akceptuje użytkownik |
| `analizy/weryfikacja/kalibracja.csv` | wyniki modeli na zestawie kontrolnym | tworzone przez skrypt |
| `analizy/weryfikacja/dziennik.csv` | dziennik wywołań: model, raport, czas, tokeny, koszt, wynik | tworzony przez skrypt |
| `analizy/weryfikacja/przeglad-czlowieka.csv` | ocena człowieka: `eli`, `znalezisko`, `ocena`, `uzasadnienie`, `kto`, `data` | do utworzenia (pusty nagłówek) |
| `narzedzia/przebieg.py` | kolumna „Weryfikacja” w tabeli i punkt w podsumowaniu | do zmiany |
| `README.md` („Jak to działa?”, tabela specyfikacji), `CHANGELOG.md` | dokument | do zmiany |
| klucze API (`OPENAI_API_KEY`, `GEMINI_API_KEY`, `DEEPSEEK_API_KEY`) | konfiguracja lokalna, poza repozytorium | ustawia użytkownik |
| harmonogram systemu (launchd) | konfiguracja lokalna, poza repozytorium | do utworzenia |

## 5. Functional Domain Changes

- **Stan obecny:** raport S003 ma tylko wynik kontroli cytatów. Nikt poza modelem autorem nie ocenia znalezisk.
- **Stan docelowy:** każdy raport ma plik weryfikacji, a każde znalezisko status z werdyktami co najmniej trzech weryfikatorów. Dla każdej ustawy jest raport analizy równoległej.

### Weryfikacja (W)

- **Jedno wywołanie na model i raport.** Weryfikator dostaje:
  - prompt `prompty/weryfikacja-znaleziska.md`;
  - tekst ustawy: cały plik, jeśli ma do 300 tys. znaków; dla większych ustaw art. 1, przepisy ze słowniczkiem ustawowym i jednostki wymienione w polu „Przepisy” znalezisk, każda z sąsiednimi jednostkami (próg do potwierdzenia w pilocie);
  - znaleziska w losowej kolejności, każde z oznaczeniem `Z1`, `Z2`… i pełną treścią: problem, scenariusz, cytaty, sprawdzone przepisy ogólne, kontrargument, propozycja zmiany.
- **Ślepa ocena.** Zapytanie nie zawiera nazwy modelu autora, metadanych raportu, werdyktów innych weryfikatorów ani statusu znaleziska.
- **Neutralne pytanie.** Prompt nie prosi ani o potwierdzenie, ani o szukanie błędów. Prosi o ocenę, czy znalezisko jest trafne, i wymaga testu falsyfikacji: czy inny przepis tej ustawy albo przepis ogólny (Konstytucja, KC, KPA, PPSA, KK, ustawy szczególne) zamyka wskazaną lukę.
- **Odpowiedź w JSON, dla każdego znaleziska:**
  - `werdykt`: `POTWIERDZAM`, `ODRZUCAM` albo `NIEPEWNE` (gdy rozstrzygnięcie wymaga wiedzy spoza korpusu);
  - `uzasadnienie`: do 150 słów;
  - `cytaty`: lista `{tekst, akt, jednostka}` na poparcie werdyktu, przy `ODRZUCAM` obowiązkowa;
  - `waga`: `zgodna`, `zawyzona` albo `zanizona`;
  - `istotnosc`: `istotne` albo `nieistotne` (wada bez skutków dla adresatów, czysto redakcyjna);
  - `propozycja`: `poprawna`, `wymaga_zmian` albo `bledna`, z jednym zdaniem uwagi.
- **Kontrola cytatów weryfikatora** tą samą funkcją co w S003: cytat musi występować dosłownie w korpusie po normalizacji białych znaków. Odrzucenie jest **udokumentowane**, jeśli ma co najmniej jeden cytat i wszystkie jego cytaty przechodzą kontrolę.
- **Dostawcy:** Opus i Fable to jeden dostawca (Anthropic). GPT, Gemini i DeepSeek to trzech kolejnych.

### Status znaleziska

Status liczy się tylko z werdyktów modeli z zaliczoną kalibracją. Werdykty pozostałych modeli są w pliku weryfikacji, ale nie wpływają na status.

| Status | Warunek |
| --- | --- |
| `potwierdzone` | co najmniej 3 werdykty `POTWIERDZAM`, w tym od co najmniej 2 dostawców innych niż dostawca autora, i żadne udokumentowane `ODRZUCAM` |
| `sporne` | co najmniej jedno udokumentowane `ODRZUCAM`, bez względu na liczbę potwierdzeń; trafia do przeglądu człowieka w pierwszej kolejności |
| `niepotwierdzone` | pozostałe przypadki: za mało potwierdzeń, przewaga `NIEPEWNE`, odrzucenia bez sprawdzalnego argumentu |

- Dodatkowe oznaczenia: **„nieistotne”**, gdy większość weryfikatorów tak oceniła istotność; **„waga zawyżona”**, gdy większość tak oceniła wagę.
- Żadne znalezisko nie jest usuwane ani ukrywane. Oryginalny raport zostaje bez zmian.

### Analiza równoległa (R)

- **Fable:** `claude -p` z tymi samymi ustawieniami co S003 (narzędzia tylko do odczytu, prompt S002 w aktualnej wersji), model `claude-fable-5-2`.
- **Gemini:** Gemini CLI, o ile pilot potwierdzi tryb tylko do odczytu (G9). W przeciwnym razie Gemini zostaje tylko weryfikatorem.
- **Łączenie znalezisk:** znalezisko z analizy równoległej jest „wspólne”, jeśli ma ten sam kod kategorii i co najmniej jedną wspólną jednostkę ustawy w polu „Przepisy” co znalezisko Opusa. W przeciwnym razie jest „nowe” i przechodzi weryfikację W, w której autorem jest model analizy równoległej.
- Raport z analizy równoległej to osobny plik w `analizy/rownolegle/`. Nie zmienia raportu Opusa.

### Kalibracja

- **Zestaw kontrolny:** co najmniej 12 znalezisk w formacie S002, fałszywych z założenia. Przygotowane z odrzuconych kandydatur z istniejących raportów (sekcje „Odrzucone” z wyjaśnieniem, który przepis zamyka lukę) i ze zmienionych prawdziwych znalezisk (np. teza o braku terminu w ustawie, która termin ma). Każde ma opis, dlaczego jest fałszywe. Zestaw akceptuje użytkownik.
- **Próg:** model zalicza kalibrację, jeśli odrzuca albo oznacza jako niepewne co najmniej 9 z 12 znalezisk kontrolnych (75%). Wynik i data trafiają do `kalibracja.csv`.
- **Ponowna kalibracja:** po zmianie identyfikatora modelu w `modele.json` albo wersji promptu weryfikatora.

### Uruchomienie i publikacja

- **Skrypt `narzedzia/weryfikacja.py`** ma tryby:
  - domyślny: następny raport bez weryfikacji, od najnowszej analizy;
  - `--raport ELI`: wskazany raport;
  - `--kalibracja`: zestaw kontrolny dla wszystkich modeli;
  - `--rownolegle ELI`: analiza równoległa;
  - `--sucho`: pokazuje zapytanie bez wywołań API.
- **Harmonogram:** osobne zadanie launchd co godzinę, przesunięte o 30 minut względem przebiegu S003. Oba skrypty używają tej samej blokady repozytorium.
- **Commit i push** po każdej weryfikacji. Commit obejmuje tylko pliki w `analizy/weryfikacja/`, `analizy/rownolegle/` i `README.md`.
- **Tabela w README:**
  - kolumna „Weryfikacja” z liczbą znalezisk potwierdzonych, spornych i niepotwierdzonych (np. „2 / 1 / 0”) i odsyłaczem do pliku weryfikacji; „—”, gdy weryfikacji jeszcze nie było;
  - w podsumowaniu nad tabelą dodatkowy punkt z sumą statusów.
- **Klucze API** wyłącznie ze zmiennych środowiskowych albo z pliku poza repozytorium. Skrypt nie zapisuje ich w dzienniku, surowych odpowiedziach ani komunikatach błędów.

### Przypadki brzegowe

- **Model niedostępny, błąd API, przekroczenie limitu:** werdykt `brak` dla tego modelu. Raport jest zweryfikowany, jeśli ma werdykty od co najmniej 3 skalibrowanych modeli. W przeciwnym razie wraca do kolejki, najwyżej 3 próby.
- **Odpowiedź niezgodna ze schematem JSON:** jedna ponowna próba z tym samym zapytaniem, potem `brak`.
- **Raport bez znalezisk:** weryfikacja W się nie odbywa. Analiza równoległa tak, bo to ona może znaleźć coś, co Opus pominął.
- **Ustawa za duża dla limitu kontekstu modelu:** model dostaje wyciąg (jak wyżej). Jeśli i wyciąg przekracza limit, werdykt `brak` z adnotacją.
- **Dzienny limit kosztu** (`--limit-usd`, domyślnie [DO USTALENIA] po pilocie): po jego osiągnięciu skrypt kończy działanie bez wywołań.
- **Wpływ na dane:** brak. Skrypt nie zmienia `dane/`, promptu S002 ani raportów S003.

## 6. Critical Path

1. Ta specyfikacja.
2. Prompt `prompty/weryfikacja-znaleziska.md` 1.0 i jego przegląd (G1).
3. Zestaw kontrolny i jego akceptacja przez użytkownika (G2).
4. `narzedzia/modele.json` z aktualnymi identyfikatorami modeli; użytkownik ustawia klucze API.
5. Skrypt `narzedzia/weryfikacja.py`, najpierw tryb `--sucho` (G5, G7).
6. Kalibracja wszystkich modeli (G3).
7. Pilot weryfikacji W na istniejących raportach S003 (G4, G6, G8).
8. Pilot analizy równoległej na 3 ustawach (G9).
9. Kolumna „Weryfikacja” w `przebieg.py`, aktualizacja README i CHANGELOG.
10. Włączenie harmonogramu.

Warunek ukończenia: harmonogram weryfikuje kolejne raporty, tabela w README pokazuje statusy, a `przeglad-czlowieka.csv` czeka na pierwszą próbę.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Prompt weryfikatora | prompt nie sugeruje odpowiedzi, wymaga testu falsyfikacji, cytatów przy odrzuceniu i odpowiedzi w schemacie z sekcji 5 | przegląd | kalibrację |
| G2 | Zestaw kontrolny | co najmniej 12 znalezisk w formacie S002, każde z opisem fałszywości; zaakceptowany przez użytkownika | przegląd | kalibrację |
| G3 | Kalibracja | każdy model ma wynik w `kalibracja.csv`; co najmniej 3 modele zaliczają próg 9 z 12, w tym co najmniej 2 spoza Anthropic | `--kalibracja` | pilot |
| G4 | Pilot W | każde znalezisko z istniejących raportów ma status i werdykty co najmniej 3 skalibrowanych modeli; statusy zgadzają się z regułami z sekcji 5 (sprawdzenie ręczne na 5 znaleziskach) | przegląd plików weryfikacji | harmonogram |
| G5 | Ślepa ocena (negatywna) | zapytania do weryfikatorów nie zawierają nazw modeli, nagłówka YAML raportu ani werdyktów innych modeli | `--sucho` i `grep -iE "opus\|fable\|gpt\|gemini\|deepseek\|claude"` na zapisanych zapytaniach | pilot |
| G6 | Nic nie znika (negatywna) | raporty S003 i ich nagłówki bez zmian; wszystkie znaleziska z raportów są w plikach weryfikacji | `git diff analizy/DU_*.md` pusty, porównanie liczby znalezisk | harmonogram |
| G7 | Klucze (negatywna) | żaden klucz API w repozytorium, dzienniku, surowych odpowiedziach ani historii commitów | `git grep` i `git log -p` po prefiksach kluczy | każdy commit |
| G8 | Publikacja | commit zawiera tylko pliki weryfikacji, analizy równoległej i README; push na `main` się udał; kolumna „Weryfikacja” zgadza się z plikami | `git show --stat`, `--tabela` | harmonogram |
| G9 | Analiza równoległa | Fable na 3 ustawach daje raporty z nagłówkiem YAML; `git status` po uruchomieniu pokazuje zmiany tylko w plikach wyniku; Gemini CLI w trybie tylko do odczytu potwierdzone albo Gemini wyłączony z R | `git status`, przegląd raportów | harmonogram |

## 8. Expected Outcome

- **Efekt bezpośredni:** każde publiczne znalezisko ma status i argumenty niezależnych weryfikatorów. Czytelnik widzi, które znaleziska modele zgodnie potwierdzają, a które są sporne.
- **Efekt mierzalny:**
  - odsetek znalezisk potwierdzonych, spornych i niepotwierdzonych;
  - liczba nowych znalezisk z analizy równoległej na ustawę;
  - wynik każdego modelu na zestawie kontrolnym;
  - po przeglądzie człowieka: trafność znalezisk w każdym statusie. Pierwsza próba to 20 znalezisk losowanych warstwowo według statusu. Weryfikacja ma sens, jeśli „potwierdzone” są trafne częściej niż „sporne” i „niepotwierdzone”;
  - koszt weryfikacji i analizy równoległej na ustawę.
- **Skutki uboczne:**
  - koszt rośnie kilkukrotnie względem S003 (cztery modele w W plus jeden albo dwa w R); szacunek po pilocie;
  - tekst ustaw i znalezisk trafia do API czterech dostawców. To publiczne akty prawne i raporty bez danych osobowych;
  - README się poszerza o kolumnę i punkt w podsumowaniu.
- **Wycofanie:** wyłączenie zadania launchd, usunięcie kolumny z `przebieg.py`. Pliki weryfikacji zostają w historii, raporty S003 nie są zmieniane.

## 9. Additional Information

- **Decyzje użytkownika (2026-12-09):**
  - analizy weryfikują inne modele: Anthropic Fable, OpenAI GPT, Google Gemini, DeepSeek;
  - cele: pełniejszy przegląd i odsiew znalezisk fałszywych albo nieistotnych;
  - zasada kontroli: ocena prawa nie może opierać się na jednym mechanizmie ani jednym modelu.
- **Decyzje domyślne:**
  - statusy zamiast usuwania;
  - jedno wywołanie na model i raport zamiast jednego na znalezisko (taniej; znaleziska są oceniane osobno w schemacie odpowiedzi);
  - próg kalibracji 75%;
  - Fable jako pierwszy model analizy równoległej, bo działa w tym samym środowisku co S003.
- **Odrzucone alternatywy:**
  - **Usuwanie znalezisk głosowaniem większości:** prawdziwe znalezisko odrzucone przez modele o wspólnym błędzie znikałoby bez śladu.
  - **Jeden model jako sędzia werdyktów:** wraca do jednego mechanizmu oceny.
  - **Debata modeli:** droższa, a modele w debacie zbiegają do wspólnego stanowiska zamiast pozostać niezależne.
  - **Prompt „znajdź błędy w znalezisku”:** przesuwa modele w stronę odrzucania. Prompt „potwierdź znalezisko” przesuwa w stronę przytakiwania. Wybrano neutralne pytanie z testem falsyfikacji.
  - **Tylko przegląd człowieka:** nie skaluje się na 1176 ustaw, ale zostaje ostatnim ogniwem dla znalezisk spornych i dla wszystkiego, co ma trafić do prac legislacyjnych.
- **Ryzyka:**
  - **Skorelowane błędy:** modele mogą zgodnie potwierdzić fałszywe znalezisko. Kalibracja i przegląd człowieka to mierzą, ale nie eliminują.
  - **Przytakiwanie:** model może potwierdzać to, co dostaje do oceny. Mierzy to próg kalibracji.
  - **Zmiany modeli u dostawców:** identyfikatory i zachowanie modeli się zmieniają; wymaga to ponownej kalibracji.
  - **Duże ustawy:** weryfikator na wyciągu może nie zobaczyć przepisu, który zamyka lukę. Werdykt `NIEPEWNE` jest wtedy poprawnym wynikiem.
- **Zależności zewnętrzne:** API OpenAI, Google i DeepSeek z kluczami użytkownika; Claude Code dla Fable; Gemini CLI (zainstalowany lokalnie) dla analizy równoległej.
- **Otwarte pytania:**
  - Które dokładnie modele GPT, Gemini i DeepSeek (identyfikatory, wysiłek rozumowania)?
  - Jaki dzienny budżet na weryfikację?
  - Kto robi przegląd człowieka i kiedy pierwsza próba?
  - Czy GPT i DeepSeek mają też robić analizę równoległą (wymaga środowiska agenta z dostępem tylko do odczytu, np. Codex CLI)?
  - Czy znaleziska „sporne” mają być oznaczone w sekcji „Najlepsi kandydaci” raportu, czy tylko w pliku weryfikacji?
