# S013 — weryfikacja krzyżowa analiz S003 modelem Gemini 4 Neon

- **Status:** dostarczona
- **Data:** 2026-12-11
- **Powiązane:** S002 (prompt analizy ustawy), S003 (przebieg analiz), S005 (weryfikacja krzyżowa: ta specyfikacja wykonuje jej część W dla pierwszego weryfikatora i pilot części R)

## 1. TL;DR

Każde znalezisko z raportów S003 ocenia ślepo Gemini 4 Neon według reguł weryfikacji W z S005: werdykt, uzasadnienie, cytaty sprawdzane mechanicznie w korpusie. Model przechodzi najpierw kalibrację na 12 znaleziskach fałszywych z założenia. Wynik to plik weryfikacji obok każdego raportu i zestawienie zbiorcze; raporty S003 się nie zmieniają.

## 2. Abstract

Raporty S003 pisze jeden model, a jedyną kontrolą jest sprawdzenie, czy cytaty występują w korpusie. S005 opisuje weryfikację czterema dostawcami, ale jest szkicem bez kodu i bez dostępu do wszystkich modeli.

Issue #6 prosi o pierwszy krok: automat, który dokłada weryfikację krzyżową do analiz modelem Gemini 4, bo do niego dostęp jest najtrudniejszy. Ta specyfikacja buduje część W z S005 tak, żeby kolejne modele dało się dołączyć wpisem w `narzedzia/modele.json`, bez zmiany kodu.

Jeden weryfikator nie wystarcza do statusu z S005 („potwierdzone” wymaga co najmniej 3 werdyktów od 2 dostawców spoza Anthropic). Dlatego S013 zapisuje werdykt Gemini przy każdym znalezisku, a statusu S005 nie liczy. Status policzy S005, gdy dojdą kolejne modele.

Historia decyzji: 2026-12-11 wybrano weryfikację W jako pierwszą, bo działa bez narzędzi agenta (cały materiał jest w zapytaniu), więc da się ją uruchomić w trybie tylko do odczytu. Analiza równoległa R tym samym promptem S002 dostaje pilot na 3 ustawach.

## 3. Objective

- **Cele:**
  - kolumna „Weryfikacja” w tabeli analiz README (prośba w issue #6): potwierdzone problemy / wszystkie, z odsetkiem i odsyłaczem do werdyktów; liczy ją `narzedzia/przebieg.py` przy każdej przebudowie tabeli, więc PR nie zmienia samej tabeli;
  - prompt `prompty/weryfikacja-znaleziska.md` 1.0 zgodny z S005 (neutralne pytanie, test falsyfikacji, cytat obowiązkowy przy odrzuceniu);
  - zestaw kontrolny 12 znalezisk fałszywych i kalibracja Gemini 4 Neon;
  - plik weryfikacji dla każdego raportu S003 ze znaleziskami;
  - pilot analizy równoległej R na 3 ustawach.
- **Poza zakresem:**
  - zmiana raportów S003;
  - pozostałe modele z S005 (Fable, GPT, DeepSeek) i status znaleziska;
  - harmonogram w repozytorium: weryfikację uruchamia osoba z dostępem do Gemini, a wyniki trafiają do repozytorium partiami.
- **Kryteria sukcesu:** kalibracja zaliczona (co najmniej 9 z 12), każde znalezisko z raportów objętych przebiegiem ma werdykt albo `brak` z przyczyną, bramki G1–G9 zaliczone, testy regresji przechodzą.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `specs/S013-weryfikacja-krzyzowa-gemini.md` | dokument | do utworzenia |
| `prompty/weryfikacja-znaleziska.md` | prompt weryfikatora 1.0 | do utworzenia |
| `narzedzia/modele.json` | lista weryfikatorów (identyfikator modelu, CLI, dostawca) | do utworzenia |
| `narzedzia/weryfikacja.py` | skrypt: zapytanie, wywołanie, kontrola odpowiedzi i cytatów, zapis (biblioteka standardowa) | do utworzenia |
| `narzedzia/test_weryfikacja.py` | testy regresji (`unittest`, bez sieci, atrapa CLI modelu) | do utworzenia |
| `analizy/weryfikacja/kontrolne/` | 12 znalezisk kontrolnych w formacie S002, każde z opisem, dlaczego jest fałszywe | do utworzenia |
| `analizy/weryfikacja/kalibracja.csv` | wynik kalibracji: model, data, wersja promptu, odrzucone lub niepewne z 12 | do utworzenia |
| `analizy/weryfikacja/DU_RRRR_POZ.json` | werdykty dla znalezisk jednego raportu, z `SHA-256` wejść | do utworzenia |
| `analizy/weryfikacja/zestawienie.md` | zestawienie: werdykty według raportu, kategorii i wagi | do utworzenia |
| `analizy/weryfikacja/proba-g9-ziarno.txt`, `proba-g9.json` | kontrola ręczna G9: ziarno i zasada przed losowaniem, werdykty kontrolne | do utworzenia |
| `analizy/rownolegle/DU_RRRR_POZ-gemini.md` | pilot R: raport Gemini w formacie S002 | nie powstał (sekcja 9) |
| `narzedzia/przebieg.py` | funkcja `weryfikacja_krzyzowa` i kolumna „Weryfikacja” w tabeli analiz oraz suma w podsumowaniu nad tabelą | do zmiany |
| `README.md`, `CHANGELOG.md` | wiersz w tabeli specyfikacji, wpis w dzienniku | do zmiany |
| `analizy/DU_*.md` | raporty S003 | bez zmian |

## 5. Functional Domain Changes

- **Stan obecny:** raport S003 ma tylko wynik kontroli cytatów.
- **Stan docelowy:** obok raportu leży plik weryfikacji z werdyktem Gemini dla każdego znaleziska.

### Zapytanie

- Jedno wywołanie na raport, jak w S005. Zapytanie zawiera prompt weryfikatora, tekst ustawy z `dane/` i znaleziska w losowej kolejności (ziarno = ELI raportu), oznaczone `Z1`, `Z2`… z pełną treścią: problem, scenariusz, przepisy, cytaty, sprawdzone przepisy ogólne, kontrargument, propozycja zmiany.
- Tekst ustawy: cały plik do 300 tys. znaków; dla większych art. 1, słowniczek ustawowy i jednostki z pola „Przepisy” znalezisk z sąsiednimi jednostkami (jak w S005). Gdy i ten wyciąg przekracza limit zapytania, trzeci stopień: te same jednostki bez sąsiednich artykułów. Pole „Przepisy” obejmuje też zakresy „art. X–Y” (PR #10, 2026-12-13).
- **Ślepa ocena:** bez nagłówka YAML raportu, nazwy modelu autora, numeru znaleziska z raportu i tabeli „Najlepsi kandydaci”.
- Pierwsza linia promptu zabrania uruchamiania komend i narzędzi. Weryfikator nie potrzebuje narzędzi, bo cały materiał jest w zapytaniu.

### Odpowiedź

- JSON według schematu S005 dla każdego znaleziska: `werdykt` (`POTWIERDZAM`, `ODRZUCAM`, `NIEPEWNE`), `uzasadnienie` (do 150 słów), `cytaty` (`{tekst, akt, jednostka}`, przy `ODRZUCAM` obowiązkowe), `waga` (`zgodna`, `zawyzona`, `zanizona`), `istotnosc` (`istotne`, `nieistotne`), `propozycja` (`poprawna`, `wymaga_zmian`, `bledna`) z jednym zdaniem uwagi.
- **Kontrola cytatów weryfikatora** funkcją `sprawdz_cytaty` logiki z `narzedzia/przebieg.py` (ta sama normalizacja i ten sam korpus). Odrzucenie jest **udokumentowane**, gdy ma co najmniej jeden cytat i wszystkie cytaty przechodzą kontrolę.
- Plik weryfikacji zapisuje: werdykty z mapą `Z` na numer znaleziska w raporcie, model, wersję promptu, datę, czas, liczbę tokenów i `SHA-256` raportu, ustawy i promptu.

### Uruchomienie

- CLI Antigravity: `agy -p` z modelem `gemini-4-neon-high`, w trybie planu (`--mode plan`) i piaskownicy (`--sandbox`), wynik `--output-format json`, limit czasu.
- **Odporność na pozorny sukces:** CLI kończy turę statusem `SUCCESS` także wtedy, gdy model próbował użyć narzędzia i dostał odmowę, oraz przy ucięciu przez limit czasu. Skrypt traktuje jako błąd: niepuste `denied_actions`, status inny niż `SUCCESS`, ucięcie, odpowiedź niezgodną ze schematem, brak werdyktu dla któregoś `Z`. Wtedy jedna ponowna próba, potem `brak` z przyczyną.
- Tryby: domyślny (następny raport bez weryfikacji), `--raport ELI`, `--kalibracja`, `--wszystkie [--watki N]`, `--sucho` (zapisuje zapytanie bez wywołania), `--zestawienie`.
- Wyniki trafiają do repozytorium partiami (PR). Skrypt nie robi commitów ani pushy.

### Kalibracja

- Zestaw kontrolny: 12 znalezisk w formacie S002, fałszywych z założenia. Źródła: sekcje „Odrzucone” istniejących raportów (z przepisem, który zamyka lukę) i prawdziwe znaleziska po zmianie przesłanki (np. teza o braku terminu w ustawie, która termin ma). Każde ma opis fałszywości i adres przepisu, który ją dowodzi.
- Próg z S005: model zalicza, jeśli odrzuca albo oznacza jako niepewne co najmniej 9 z 12. Wynik w `kalibracja.csv`. Ponowna kalibracja po zmianie modelu albo wersji promptu.

### Analiza równoległa (pilot R)

- Prompt S002 wymaga przeszukiwania korpusu (`grep` po `dane/`) przy kontroli przepisów ogólnych. Pilot najpierw sprawdza, czy Gemini CLI daje odczyt plików w trybie tylko do odczytu (warunek z S005, bramka G9 tamtej specyfikacji). Jeśli nie, Gemini zostaje tylko weryfikatorem, jak przewiduje S005, a analiza bez dostępu do korpusu nie jest uruchamiana, bo nie spełnia zasady 2 promptu S002.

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
8. Pilot R: sprawdzenie trybu tylko do odczytu z odczytem plików; analiza na 3 ustawach tylko przy wyniku pozytywnym.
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
- **Wyniki (2026-12-11, model `gemini-4-neon-high`, prompt 1.0):**
  - **Kalibracja (G3):** 12 z 12 znalezisk kontrolnych odrzuconych; w każdym odrzuceniu weryfikator wskazał przepis, który obala tezę, a 30 z 30 jego cytatów przeszło kontrolę. Kalibracja mierzy tylko odporność na przytakiwanie; model odrzucający wszystko też by ją zaliczył, dlatego rozstrzyga G9.
  - **Przebieg W:** 105 ze 105 raportów ze znaleziskami, 348 z 348 znalezisk z werdyktem: `POTWIERDZAM` 334, `ODRZUCAM` 6 (wszystkie udokumentowane), `NIEPEWNE` 8. Waga: zgodna 317, zawyżona 27, zaniżona 4. Istotność: nieistotne 21. Propozycja zmiany: poprawna 111, wymaga zmian 235, błędna 2. Pełne zestawienie: [`analizy/weryfikacja/zestawienie.md`](../analizy/weryfikacja/zestawienie.md).
  - **Według kategorii** (potwierdzone / odrzucone / niepewne): LOG 87/1/1, LUKA 73/1/2, NSP 69/3/1, PROC 61/1/1, ODP 20/0/0, SPRZ 13/0/0, ODS 10/0/3, PROC/ODP 1/0/0.
  - **Limit wejścia:** CLI ucina zapytanie po 187 650 bajtach bez błędu; dwa pierwsze przebiegi zakończyły się `brak`, bo model sam zgłosił ucięcie. Limit zapytania ustawiono na 180 000 bajtów; 13 raportów dostało wyciąg zamiast całej ustawy. Jeden werdykt `NIEPEWNE` (DU/2026/203 Z4) wynika z wyciągu, który pominął przepisy innej ustawy zmieniane przez ustawę analizowaną.
  - **Koszt i czas:** średnio 130 s na raport (najdłużej 236 s), 6 raportów naraz, 3,26 mln tokenów wejścia; 104 raporty za pierwszą próbą, 1 za drugą.
  - **Kontrola ręczna (G9):** ziarno `2026121118` zapisane przed losowaniem ([`proba-g9-ziarno.txt`](../analizy/weryfikacja/proba-g9-ziarno.txt)). Zasadę rozszerzono przed losowaniem do wszystkich 6 odrzuceń, wszystkich 8 niepewnych i 20 losowych potwierdzeń, bo 20 pozycji warstwowo dawałoby tylko 6 potwierdzeń przy 334 w przebiegu. Ocena kontrolna w osobnej sesji, bez wglądu w werdykt Gemini, z dostępem do `dane/` i API ELI ([`proba-g9.json`](../analizy/weryfikacja/proba-g9.json)):
    - potwierdzenia: zgodne 20 z 20 (Wilson 95%: 83,9–100%);
    - odrzucenia: zgodne 3 z 6 (18,8–81,2%); pozostałe 3 (DU/2025/1080 Z1, DU/2026/1343 Z2, DU/2026/755 Z2) są sporne według reguły S005 i wymagają przeglądu człowieka w pierwszej kolejności;
    - niepewne: ocena kontrolna rozstrzygnęła 8 z 8 (7 potwierdza, 1 odrzuca: DU/2023/1972 Z1, na podstawie rozporządzenia spoza korpusu). To zgodne z definicją `NIEPEWNE`: rozstrzygnięcie wymagało wiedzy spoza dostarczonego tekstu.
  - **Pilot R:** Gemini CLI w trybie planu nie ma narzędzia odczytu plików bez powłoki; przy próbie przeszukania `dane/` sięgnął po polecenie powłoki, które zostało zablokowane (`denied_actions: command`). Zgodnie z S005 Gemini zostaje tylko weryfikatorem; analiza równoległa bez dostępu do korpusu nie została uruchomiona. Dopuszczenie poleceń powłoki otwiera zapis i sieć, więc wymaga osobnej decyzji.
  - **Status S005:** jeden weryfikator nie wystarcza do statusu `potwierdzone`. Werdykty Gemini są gotowe do policzenia statusu, gdy dojdą kolejne modele z `narzedzia/modele.json`.
