# S002 — prompt weryfikacyjny: analiza ustawy pod kątem wad usuwalnych inicjatywą ustawodawczą

- **Status:** dostarczona (prompt w wersji 1.1, próba G6 zaliczona 2026-12-08)
- **Data:** 2026-12-08
- **Powiązane:** S001 (opis danych); poprzedni projekt: S006 (wycofana), S010, S012, S027

## 1. TL;DR

Tworzymy prompt [`prompty/analiza-ustawy.md`](../prompty/analiza-ustawy.md) dla asystenta AI z dostępem do repozytorium. Prompt prowadzi analizę jednej ustawy pod kątem niespójności, luk, błędów logicznych, niedokończonych procesów, braków odpowiedzialności i martwych odesłań. Każde znalezisko musi kończyć się konstruktywną propozycją zmiany przepisu, którą da się przekształcić w inicjatywę ustawodawczą. Jakość promptu potwierdzi przegląd jego treści (G1–G5) i próba na jednej ustawie (G6).

## 2. Abstract

Celem projektu jest identyfikacja wad prawa, które można przekazać jako propozycje inicjatyw ustawodawczych. Repozytorium zawiera obowiązujące ustawy w Markdown (S001), ale nie ma żadnego narzędzia, które prowadziłoby analizę ich treści.

Poprzedni projekt próbował tego w S006: dwa przebiegi AI analizowały ustawę o fundacji rodzinnej. Specyfikację wycofano 2026-11-05. Oba przebiegi pominęły art. 42 Kodeksu cywilnego (kurator dla osoby prawnej bez organu) i uznały za lukę sytuację, którą ten przepis rozwiązuje. Wnioski: ograniczenie analizy do jednej ustawy ukrywa przepisy ogólne z innych aktów, a dwa modele z tym samym ograniczeniem kontekstu popełniają ten sam błąd. Późniejsze reguły (S010, S012, S027) pokazały też, że wiele „martwych odesłań” to w rzeczywistości artefakty konwersji, np. spłaszczone indeksy górne.

Użytkownik chce narzędzia, którego wynik nie jest listą zarzutów, tylko propozycją naprawy. Prompt łączy więc szerokie kategorie wad z mechanizmami, które odpowiadają na wnioski z S006: obowiązkową kontrolą przepisów ogólnych w korpusie, testem falsyfikacji każdego kandydata, wymogiem dosłownego cytatu i rozróżnieniem wad prawa od wad konwersji. Każde znalezisko kończy się projektem brzmienia zmiany i uzasadnieniem w układzie zbliżonym do uzasadnienia projektu ustawy.

## 3. Objective

- **Cele:**
  - Prompt `prompty/analiza-ustawy.md` po polsku, z parametrem `{{USTAWA}}` (ścieżka, ELI albo `losowo` z kryteriami wyboru i ziarnem losowania). Wersja 1.0, a po próbie wersja 1.1.
  - Kategorie wad z kodami i warunkami: `SPRZ`, `NSP`, `LUKA`, `PROC`, `ODP`, `ODS`, `LOG`, `RED`, `DEL`.
  - Procedura w sześciu krokach: rozpoznanie, przegląd kandydatów, kontrola przepisów ogólnych, test falsyfikacji, propozycja zmiany, ocena wagi i pewności.
  - Lista kontrolna przepisów ogólnych ze ścieżkami plików w korpusie.
  - Stały format raportu z sekcjami „Najlepsi kandydaci na inicjatywę”, „Znaleziska”, „Odrzucone”, „Do sprawdzenia poza korpusem” (od wersji 1.1) i „Ograniczenia analizy”.
- **Poza zakresem:**
  - automatyczna walidacja raportów (skrypt sprawdzający cytaty), bo repozytorium zawiera tylko dane;
  - analiza wielu ustaw naraz i ranking ustaw;
  - przygotowanie kompletnego projektu ustawy do złożenia w Sejmie;
  - ocena zgodności z prawem UE i z orzecznictwem TK (wymaga źródeł spoza korpusu);
  - wybór modelu AI.
- **Kryteria sukcesu:** bramki G1–G5 zaliczone przeglądem. G6 (próba) wykonana przed pierwszym użyciem wyników na zewnątrz.

## 4. Artefact Inventory

| Artefakt | Rodzaj | Stan |
| --- | --- | --- |
| `prompty/analiza-ustawy.md` | dokument | do utworzenia |
| `specs/S002-prompt-analizy-ustawy.md` | dokument | do utworzenia |
| `CHANGELOG.md`, `README.md` (stan prac, odsyłacz do promptu) | dokument | do zmiany |
| `dane/` (wejście, w tym przepisy ogólne: Konstytucja, KC, KPA, PPSA, KK) | dane | istnieje, bez zmian |
| ISAP i PDF-y z pola `zrodlo_pdf` (sprawdzenia przed złożeniem propozycji) | zewnętrzne | istnieje |
| [`analizy/DU_2018_1540-2026-12-08.md`](../analizy/DU_2018_1540-2026-12-08.md) (raport z próby G6) | dokument | opublikowany 2026-12-08 |

## 5. Functional Domain Changes

- **Stan obecny:** brak narzędzia do analizy treści ustaw. Wnioski z S006 są tylko w historii poprzedniego repozytorium.
- **Stan docelowy:** każdy może uruchomić analizę jednej ustawy, wklejając prompt do asystenta AI pracującego na tym repozytorium. Wynikiem jest raport w stałym formacie.
- **Reguły promptu:**
  - Znalezisko bez dosłownego cytatu z pliku jest nieważne.
  - Kandydat z kategorii `LUKA`, `PROC` lub `ODP` wymaga zapisanej kontroli przepisów ogólnych: Konstytucja (art. 45, 77, 78, 131), KC (art. 42, 417), KPA (art. 1, 35, 37, 127), PPSA (art. 3 § 2 pkt 8 i 9), KK (art. 231), ustawy ustrojowe dziedziny. Wszystkie wymienione przepisy sprawdzono w korpusie 2026-12-08.
  - Każdy kandydat przechodzi test falsyfikacji. Odrzuceni trafiają do sekcji „Odrzucone” z przyczyną.
  - Znalezisko bez propozycji zmiany trafia do „Odrzucone” („brak konstruktywnej propozycji”).
  - Od wersji 1.1 kandydaci, których nie da się ocenić bez źródeł spoza korpusu (delegacje, usterki niesprawdzone w PDF-ie, odesłania do aktów spoza korpusu), trafiają do osobnej sekcji „Do sprawdzenia poza korpusem”.
  - Projekty zmian zapisuje się w bloku `text`, a nie w cudzysłowach, żeby cytaty dało się sprawdzić mechanicznie.
  - Różnice poglądów politycznych i oceny celowości nie są wadami.
  - Raport bez znalezisk jest poprawnym wynikiem.
- **Przypadki brzegowe:**
  - Brzmienie `pierwotne (zmieniana)`: analiza się zatrzymuje, bo tekst nie uwzględnia nowelizacji.
  - Przepisy przejściowe i końcowe nowelizacji nie są w tekście ujednoliconym, więc ich brak nie jest znaleziskiem bez sprawdzenia w ISAP.
  - Odesłanie do aktu spoza korpusu (rozporządzenie, umowa międzynarodowa, prawo UE, ustawa nowelizująca) nie jest martwe automatycznie. Wymaga sprawdzenia w ISAP, a pewność jest obniżona.
  - Wady redakcyjne i martwe odesłania mogą być artefaktami konwersji (spłaszczony indeks górny, sklejone wyrazy). Wymagają sprawdzenia w PDF-ie.
  - `losowo`: wybór z indeksu według kryteriów (ujednolicone, 15–80 stron, co najmniej 5 nowelizacji, ujednolicenie nie starsze niż trzy lata przed dniem analizy), z ziarnem losowania równym dacie analizy. Na 2026-12-08 kryteria spełnia 300 aktów.
- **Wpływ na dane:** brak.

## 6. Critical Path

1. Zebrać wnioski z S006 (wycofanie), S012 (wzorzec poprawnego rozwiązania) i S027 (fałszywe martwe odesłania).
2. Sprawdzić w korpusie przepisy ogólne, na które powołuje się lista kontrolna.
3. Napisać prompt i tę specyfikację, zaktualizować CHANGELOG i README.
4. Przegląd treści promptu według G1–G5. Commit i push.
5. Próba: uruchomić prompt na jednej ustawie, przejrzeć raport według G6 i zapisać wnioski w sekcji 9. W razie potrzeby wydać wersję 1.1 promptu.

Warunek ukończenia: G1–G5 zaliczone (prompt dostarczony). Pełne zamknięcie po G6.

## 7. Control Gates

| # | Bramka | Warunek zaliczenia | Weryfikacja | Blokuje |
| --- | --- | --- | --- | --- |
| G1 | Kategorie z zadania | prompt obejmuje wszystkie kategorie z prośby użytkownika: niespójności, luki, wady i usterki, błędy logiczne, niedokończone procesy, braki odpowiedzialności, odesłania do nieistniejących aktów i jednostek | przegląd | commit |
| G2 | Konstruktywny wynik | format znaleziska wymaga propozycji brzmienia zmiany i uzasadnienia, a znalezisko bez propozycji jest odrzucane | przegląd | commit |
| G3 | Wnioski z S006 | prompt wymaga kontroli przepisów ogólnych z listą konkretnych plików i przepisów oraz testu falsyfikacji | przegląd | commit |
| G4 | Przepisy z listy kontrolnej istnieją | każdy przepis wymieniony w liście kontrolnej i przykładach jest w korpusie pod podaną ścieżką | `grep` po wskazanych plikach | commit |
| G5 | Bramka negatywna: bez polityki i porad | prompt wprost wyklucza oceny celowości, spory polityczne, porady prawne i oceny osób | przegląd | commit |
| G6 | Próba na jednej ustawie | raport ma wymagany format; każdy cytat występuje dosłownie w pliku; każde znalezisko `LUKA`/`PROC`/`ODP` ma zapisaną kontrolę przepisów ogólnych; ręczny przegląd nie znajduje znaleziska obalonego przez przepis z listy kontrolnej | przegląd raportu i `grep` cytatów | użycie wyników na zewnątrz |

## 8. Expected Outcome

- **Efekt bezpośredni:** gotowy do użycia prompt i opis metody.
- **Efekt mierzalny:** po próbie (G6) liczba znalezisk, odrzuconych kandydatur i znalezisk, które przetrwały ręczny przegląd.
- **Skutki uboczne:** analiza AI może dawać przekonujące, ale błędne wnioski. Wyniki są materiałem do przeglądu przez człowieka, a nie gotowymi inicjatywami. Sekcja „Do sprawdzenia przed złożeniem” jest obowiązkowa.
- **Wycofanie:** usunięcie pliku promptu i tej specyfikacji. Dane bez zmian.

## 9. Additional Information

- **Odrzucone alternatywy:**
  - prompt „znajdź wady” bez kontroli przepisów ogólnych: powtarza błąd S006;
  - analiza ograniczona do tekstu jednej ustawy (jak w S006): usuwa halucynacje przepisów, ale ukrywa reguły ogólne;
  - weryfikacja krzyżowa dwoma modelami jako główne zabezpieczenie: w S006 nie wykryła błędu, bo oba przebiegi miały ten sam kontekst. Niezależność kontekstu jest ważniejsza niż niezależność modelu;
  - wiele promptów, po jednym na kategorię (podejście „jedna reguła naraz” z poprzedniego projektu): dokładniejsze, ale użytkownik chce jednego narzędzia do przeglądu całej ustawy. Do rozważenia, jeśli próba pokaże za dużo szumu.
- **Odstępstwo od wcześniejszej zasady:** poprzedni projekt odłożył złożone analizy treści (MANIFEST M12 po wycofaniu S006). Ta specyfikacja świadomie do nich wraca na prośbę użytkownika, z zabezpieczeniami opisanymi w sekcji 5.
- **Zależności zewnętrzne:** asystent AI z dostępem do plików (np. Claude Code), ISAP, PDF-y z API ELI.
- **Ryzyka:** AI ma skłonność do potwierdzania hipotez („znajdź sprzeczności” daje sprzeczności). Przeciwdziałają temu: zgoda na pusty raport, test falsyfikacji, sekcja „Odrzucone” i zakaz zawyżania pewności.
- **Wynik próby (G6, 2026-12-08):**
  - Prompt w wersji 1.0 uruchomił osobny agent AI (Claude), który nie znał tej rozmowy, w trybie `losowo` (ziarno 20261208). Wylosowana ustawa: `DU/2018/1540`, czyli ustawa o pomocy państwa w ponoszeniu wydatków mieszkaniowych w pierwszych latach najmu mieszkania (31 stron, 7 nowelizacji, tekst z 2024-04-10).
  - Wynik: 5 znalezisk (2 × `LOG`, 2 × `NSP`, 1 × `PROC`), żadne o wadze wysokiej, wszystkie z pewnością średnią; 16 kandydatur odrzuconych z przyczyną.
  - Weryfikacja: 45 z 45 cytatów (30 blokowych i 15 w tekście) występuje dosłownie w korpusie (skrypt porównujący po normalizacji białych znaków). Znalezisko `PROC` (Z2) ma zapisaną kontrolę KPA (art. 37) i PPSA (art. 3 § 2). Przesłanki tekstowe Z1–Z3 potwierdzono w pliku ustawy: art. 16 ust. 9 pkt 2 lit. a wymaga zmiany liczby osób, art. 16 ust. 5 odsyła do art. 4 ust. 5 i 7 z pominięciem ust. 6, a ustawa nie nakłada obowiązku zawiadomienia o końcu najmu. Przegląd był tekstowy, nie był to przegląd prawnika.
  - Odrzucenia pokazują, że test falsyfikacji działa: 3 kandydatów obalono przepisami ogólnymi (KPA art. 35 § 5 i art. 61a, ustawa o postępowaniu egzekucyjnym w administracji), a 2 uznano za wybór polityki ustawodawcy.
- **Zmiany w wersji 1.1 (wnioski z próby):**
  - kryterium „ostatnie trzy lata” liczone od dnia analizy, z obowiązkowym ziarnem losowania;
  - nowa sekcja „Do sprawdzenia poza korpusem”: w wersji 1.0 delegacje i niesprawdzone usterki musiały trafiać do „Odrzucone”, bo nie da się dla nich napisać propozycji zmiany;
  - pewność oceniana w granicach korpusu: w wersji 1.0 standardowe sprawdzenia w ISAP obniżały pewność każdego znaleziska, przez co sekcja „Najlepsi kandydaci” zawsze była pusta;
  - projekty zmian w bloku `text` zamiast w cudzysłowach, a długie przepisy cytowane fragmentami, z kopiowaniem przez `grep`.
- **Otwarte pytania:**
  - Czy powtórzyć próbę na ustawie o fundacji rodzinnej (`DU/2023/326`), żeby sprawdzić, czy prompt nie powtórzy błędu z art. 42 KC z S006?
  - ~~Czy publikować raporty z analiz w repozytorium?~~ Rozstrzygnięte 2026-12-08: raport z próby opublikowany w `analizy/` na prośbę użytkownika. To wynik analizy AI, niesprawdzony przez prawnika.
  - Czy dodać prosty skrypt sprawdzający dosłowność cytatów w raporcie? Na razie poza zakresem.
