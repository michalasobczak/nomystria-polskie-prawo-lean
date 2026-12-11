# S012 — weryfikacja krzyżowa analiz S003 modelem Gemini 4 Neon

- **Status:** szkic
- **Data:** 2026-12-11
- **Powiązane:** S002 (prompt analizy ustawy), S003 (przebieg analiz), S005 (weryfikacja krzyżowa: ta specyfikacja wykonuje jej część W dla pierwszego weryfikatora i pilot części R)

## 1. TL;DR

Każde znalezisko z raportów S003 ocenia ślepo Gemini 4 Neon według reguł weryfikacji W z S005: werdykt, uzasadnienie, cytaty sprawdzane mechanicznie w korpusie. Model przechodzi najpierw kalibrację na 12 znaleziskach fałszywych z założenia. Wynik to plik weryfikacji obok każdego raportu i zestawienie zbiorcze; raporty S003 się nie zmieniają.

## 2. Abstract

Raporty S003 pisze jeden model, a jedyną kontrolą jest sprawdzenie, czy cytaty występują w korpusie. S005 opisuje weryfikację czterema dostawcami, ale jest szkicem bez kodu i bez dostępu do wszystkich modeli.

Issue #6 prosi o pierwszy krok: automat, który dokłada weryfikację krzyżową do analiz modelem Gemini 4, bo do niego dostęp jest najtrudniejszy. Ta specyfikacja buduje część W z S005 tak, żeby kolejne modele dało się dołączyć wpisem w `narzedzia/modele.json`, bez zmiany kodu.

Jeden weryfikator nie wystarcza do statusu z S005 („potwierdzone” wymaga co najmniej 3 werdyktów od 2 dostawców spoza Anthropic). Dlatego S012 zapisuje werdykt Gemini przy każdym znalezisku, a statusu S005 nie liczy. Status policzy S005, gdy dojdą kolejne modele.

Historia decyzji: 2026-12-11 wybrano weryfikację W jako pierwszą, bo działa bez narzędzi agenta (cały materiał jest w zapytaniu), więc da się ją uruchomić w trybie tylko do odczytu. Analiza równoległa R tym samym promptem S002 dostaje pilot na 3 ustawach.

## 3. Objective

- **Cele:**
  - prompt `prompty/weryfikacja-znaleziska.md` 1.0 zgodny z S005 (neutralne pytanie, test falsyfikacji, cytat obowiązkowy przy odrzuceniu);
  - zestaw kontrolny 12 znalezisk fałszywych i kalibracja Gemini 4 Neon;
  - plik weryfikacji dla każdego raportu S003 ze znaleziskami;
  - pilot analizy równoległej R na 3 ustawach.
- **Poza zakresem:**
  - zmiana raportów S003 i `narzedzia/przebieg.py`, w tym kolumna „Weryfikacja” w tabeli README (tabelę przebudowuje przebieg S003; kolumna przyjdzie z S005);
  - pozostałe modele z S005 (Fable, GPT, DeepSeek) i status znaleziska;
  - harmonogram w repozytorium: weryfikację uruchamia osoba z dostępem do Gemini, a wyniki trafiają do repozytorium partiami.
- **Kryteria sukcesu:** kalibracja zaliczona (co najmniej 9 z 12), każde znalezisko z raportów objętych przebiegiem ma werdykt albo `brak` z przyczyną, bramki G1–G9 zaliczone, testy regresji przechodzą.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `specs/S012-weryfikacja-krzyzowa-gemini.md` | dokument | do utworzenia |
| `prompty/weryfikacja-znaleziska.md` | prompt weryfikatora 1.0 | do utworzenia |
| `narzedzia/modele.json` | lista weryfikatorów (identyfikator modelu, CLI, dostawca) | do utworzenia |
| `narzedzia/weryfikacja.py` | skrypt: zapytanie, wywołanie, kontrola odpowiedzi i cytatów, zapis (biblioteka standardowa) | do utworzenia |
| `narzedzia/test_weryfikacja.py` | testy regresji (`unittest`, bez sieci, atrapa CLI modelu) | do utworzenia |
| `analizy/weryfikacja/kontrolne/` | 12 znalezisk kontrolnych w formacie S002, każde z opisem, dlaczego jest fałszywe | do utworzenia |
| `analizy/weryfikacja/kalibracja.csv` | wynik kalibracji: model, data, wersja promptu, odrzucone lub niepewne z 12 | do utworzenia |
| `analizy/weryfikacja/DU_RRRR_POZ.json` | werdykty dla znalezisk jednego raportu, z `SHA-256` wejść | do utworzenia |
| `analizy/weryfikacja/zestawienie.md` | zestawienie: werdykty według raportu, kategorii i wagi | do utworzenia |
| `analizy/rownolegle/DU_RRRR_POZ-gemini.md` | pilot R: raport Gemini w formacie S002 | do utworzenia |
| `README.md`, `CHANGELOG.md` | wiersz w tabeli specyfikacji, wpis w dzienniku | do zmiany |
| `analizy/DU_*.md` | raporty S003 | bez zmian |

## 5. Functional Domain Changes

- **Stan obecny:** raport S003 ma tylko wynik kontroli cytatów.
- **Stan docelowy:** obok raportu leży plik weryfikacji z werdyktem Gemini dla każdego znaleziska.

### Zapytanie

- Jedno wywołanie na raport, jak w S005. Zapytanie zawiera prompt weryfikatora, tekst ustawy z `dane/` i znaleziska w losowej kolejności (ziarno = ELI raportu), oznaczone `Z1`, `Z2`… z pełną treścią: problem, scenariusz, przepisy, cytaty, sprawdzone przepisy ogólne, kontrargument, propozycja zmiany.
- Tekst ustawy: cały plik do 300 tys. znaków; dla większych art. 1, słowniczek ustawowy i jednostki z pola „Przepisy” znalezisk z sąsiednimi jednostkami (jak w S005).
- **Ślepa ocena:** bez nagłówka YAML raportu, nazwy modelu autora, numeru znaleziska z raportu i tabeli „Najlepsi kandydaci”.
- Pierwsza linia promptu zabrania uruchamiania komend i narzędzi. Weryfikator nie potrzebuje narzędzi, bo cały materiał jest w zapytaniu.

### Odpowiedź

- JSON według schematu S005 dla każdego znaleziska: `werdykt` (`POTWIERDZAM`, `ODRZUCAM`, `NIEPEWNE`), `uzasadnienie` (do 150 słów), `cytaty` (`{tekst, akt, jednostka}`, przy `ODRZUCAM` obowiązkowe), `waga` (`zgodna`, `zawyzona`, `zanizona`), `istotnosc` (`istotne`, `nieistotne`), `propozycja` (`poprawna`, `wymaga_zmian`, `bledna`) z jednym zdaniem uwagi.
- **Kontrola cytatów weryfikatora** funkcją `sprawdz_cytaty` logiki z `narzedzia/przebieg.py` (ta sama normalizacja i ten sam korpus). Odrzucenie jest **udokumentowane**, gdy ma co najmniej jeden cytat i wszystkie cytaty przechodzą kontrolę.
- Plik weryfikacji zapisuje: werdykty z mapą `Z` na numer znaleziska w raporcie, model, wersję promptu, datę, czas, liczbę tokenów i `SHA-256` raportu, ustawy i promptu.

### Uruchomienie

- CLI Antigravity: `agy -p` z modelem `gemini-4-neon-high`, w trybie planu (`--mode plan`) i piaskownicy (`--sandbox`), wynik `--output-format json`, limit czasu.
- **Odporność na pozorny sukces:** CLI kończy turę statusem `SUCCESS` także wtedy, gdy model próbował użyć narzędzia i dostał odmowę, oraz przy ucięciu przez limit czasu. Skrypt traktuje jako błąd: niepuste `denied_actions`, status inny niż `SUCCESS`, ucięcie, odpowiedź niezgodną ze schematem, brak werdyktu dla któregoś `Z`. Wtedy jedna ponowna próba, potem `brak` z przyczyną.
- Tryby: domyślny (następny raport bez weryfikacji), `--raport ELI`, `--kalibracja`, `--rownolegle ELI`, `--sucho` (zapisuje zapytanie bez wywołania), `--zestawienie`.
- Wyniki trafiają do repozytorium partiami (PR). Skrypt nie robi commitów ani pushy.

### Kalibracja

- Zestaw kontrolny: 12 znalezisk w formacie S002, fałszywych z założenia. Źródła: sekcje „Odrzucone” istniejących raportów (z przepisem, który zamyka lukę) i prawdziwe znaleziska po zmianie przesłanki (np. teza o braku terminu w ustawie, która termin ma). Każde ma opis fałszywości i adres przepisu, który ją dowodzi.
- Próg z S005: model zalicza, jeśli odrzuca albo oznacza jako niepewne co najmniej 9 z 12. Wynik w `kalibracja.csv`. Ponowna kalibracja po zmianie modelu albo wersji promptu.

### Analiza równoległa (pilot R)

- Prompt S002 w aktualnej wersji, tekst ustawy w zapytaniu, bez narzędzi. Gemini nie ma więc dostępu do reszty korpusu (KPA, KC i inne ustawy), który ma model S003. Raport z pilota mówi, ile znalezisk jest wspólnych i nowych według reguły łączenia z S005, oraz ocenia, czy brak dostępu do korpusu obniża jakość.

### Przypadki brzegowe

- Raport bez znalezisk: bez weryfikacji W.
- Ustawa za duża także po wyciągu: `brak` z adnotacją.
- Limit lub niedostępność modelu: `brak`, raport wraca do kolejki, najwyżej 3 próby.

## 6. Critical Path

1. Ta specyfikacja.
2. Prompt weryfikatora i jego przegląd (G1).
3. Zestaw kontrolny (G2).
4. Skrypt z trybem `--sucho` i testy regresji (G4, G6, G8).
5. Kalibracja (G3).
6. Przebieg W po wszystkich raportach ze znaleziskami (G5, G7).
7. Kontrola ręczna próby werdyktów (G9).
8. Pilot R na 3 ustawach.
9. Zestawienie, README, CHANGELOG.

Warunek ukończenia: każdy raport ze znaleziskami ma plik weryfikacji, zestawienie zgadza się z plikami, bramki zaliczone.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Prompt weryfikatora | nie sugeruje odpowiedzi, wymaga testu falsyfikacji i cytatów przy odrzuceniu, schemat odpowiedzi z sekcji 5 | przegląd | kalibrację |
| G2 | Zestaw kontrolny | 12 znalezisk w formacie S002, każde z opisem fałszywości i adresem przepisu, który ją dowodzi | przegląd, test | kalibrację |
| G3 | Kalibracja | co najmniej 9 z 12 odrzuconych albo niepewnych; wynik w `kalibracja.csv` | `--kalibracja` | przebieg W |
| G4 | Ślepa ocena (negatywna) | zapytania nie zawierają nazw modeli, nagłówka YAML ani numerów znalezisk z raportu | test na `--sucho`, `grep -iE "opus\|claude\|fable\|gpt\|deepseek"` | przebieg W |
| G5 | Nic nie znika (negatywna) | `git diff analizy/DU_*.md` pusty; liczba werdyktów w pliku = liczba znalezisk w raporcie | test, `--zestawienie` | publikację |
| G6 | Pozorny sukces (negatywna) | odpowiedź z `denied_actions`, ucięta albo niezgodna ze schematem nie daje werdyktu | test z atrapą CLI | przebieg W |
| G7 | Integralność wejść | każdy plik weryfikacji ma `SHA-256` raportu, ustawy i promptu zgodne z plikami w repozytorium | test | publikację |
| G8 | Testy regresji | `python3 -m unittest narzedzia/test_weryfikacja.py` przechodzi bez sieci i bez prawdziwego CLI modelu | polecenie | commit |
| G9 | Kontrola ręczna | wszystkie werdykty `ODRZUCAM` i `NIEPEWNE` oraz 20 losowych `POTWIERDZAM`, ziarno zapisane przed losowaniem; osobna ocena bez wglądu w werdykt Gemini; zgodność i przedział Wilsona w sekcji 9 | przegląd | publikację |

## 8. Expected Outcome

- **Efekt bezpośredni:** każde znalezisko S003 ma niezależną ocenę modelu innego dostawcy z argumentem sprawdzalnym w korpusie.
- **Efekt mierzalny:** liczba znalezisk potwierdzonych, odrzuconych (w tym udokumentowanie) i niepewnych; rozkład według kategorii i wagi; wynik kalibracji; zgodność w kontroli ręcznej; czas i tokeny na raport; w pilocie R liczba znalezisk wspólnych i nowych.
- **Skutki uboczne:** tekst ustaw i raportów trafia do API Google (akty publiczne, raporty bez danych osobowych).
- **Wycofanie:** usunięcie katalogu `analizy/weryfikacja/` i skryptu; raporty S003 bez zmian.

## 9. Additional Information

- **Decyzje:** issue #6 (Gemini 4 jako pierwszy weryfikator, dotychczasowy prompt analizy, automat tam, gdzie trafiają analizy).
- **Odrzucone alternatywy:**
  - **Jedno wywołanie na znalezisko:** kilkukrotnie droższe przy tej samej ślepocie; S005 wybrał jedno wywołanie na raport.
  - **Najpierw analiza równoległa R na całym korpusie:** bez narzędzi agent nie widzi przepisów ogólnych z innych ustaw, więc jego znaleziska byłyby słabsze niż S003; najpierw pilot na 3 ustawach.
  - **Czekanie na wszystkie modele z S005:** issue prosi o Gemini teraz, a kod jest gotowy na kolejne modele.
- **Czego bramki nie wyłapią:** czy werdykt jest trafny prawnie. Kontrola cytatów potwierdza, że przesłanki istnieją w korpusie, a nie że wniosek z nich jest poprawny. Zgodność dwóch modeli nie dowodzi trafności. Ostatnim ogniwem zostaje przegląd człowieka.
- **Wyniki:** uzupełniane po przebiegu.
