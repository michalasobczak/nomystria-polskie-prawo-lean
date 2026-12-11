# Przegląd kandydatów do katalogu językowego (S009)

Ten dokument jest instrukcją dla przeglądającego (Claude, także w agentach równoległych). Każda partia (`przeglad/partie/PNN.csv`) zawiera kandydatów jednej warstwy z identyfikatorem, wzorcem, liczbą fragmentów (`wystapienia`), liczbą ustaw (`ustawy`) i dosłownym przykładem z tekstu ustawy. Wynik zapisujesz w `przeglad/wyniki/PNN.csv`.

## Co oceniasz

Dla każdego kandydata odpowiadasz na pytanie: **czy ten zwrot jest sygnałem językowym, po którym da się rozpoznać, czym jest przepis (typ) albo z jakich części się składa (składnik)?**

- `przyjęty` — zwrot niesie taką informację sam z siebie albo w typowym użyciu w ustawach. Podajesz co najmniej jedną rolę.
- `odrzucony` — zwrot nie niesie takiej informacji: fraza rzeczownikowa o treści dziedzinowej („podatku od towarów”, „ochrony środowiska”), nazwa własna, fragment adresu publikacyjnego („dz”, „poz.”), szum konwersji z PDF, wyraz funkcyjny bez znaczenia normatywnego („w”, „na”, „który”), forma, która nie jest tym, czym miała być (rzeczownik w warstwie czasowników). Rola pusta.

Rozstrzygaj według **typowego użycia w ustawach**, nie według wszystkich możliwych znaczeń. Jeśli zwrot ma dwa częste użycia, podaj obie role i opisz to w `uwagi`.

## Role

Rola ma postać `typ:…` albo `skladnik:…`. Kilka ról rozdzielasz średnikiem bez spacji, np. `typ:obowiązek;skladnik:termin`.

### Typy (czym jest przepis)

| Rola | Kiedy | Przykłady sygnałów |
| --- | --- | --- |
| `typ:definicja` | ustala znaczenie pojęcia | „należy przez to rozumieć”, „oznacza”, „rozumie się”, „zwany dalej”, „ilekroć w ustawie jest mowa o” |
| `typ:zakres` | przedmiot ustawy albo zakres jej stosowania, także wyłączenia stosowania | „ustawa określa”, „ustawę stosuje się do”, „przepisów ustawy nie stosuje się” |
| `typ:obowiązek` | nakaz zachowania, także w trybie oznajmującym, którym ustawy zwykle wyrażają obowiązki | „obowiązany”, „powinien”, „składa się (wniosek)”, „przekazuje”, „sporządza”, „zawiadamia”, „być + przekazywane” |
| `typ:uprawnienie` | dozwolenie, prawo, kompetencja fakultatywna | „może”, „można”, „przysługuje”, „ma prawo”, „uprawniony” |
| `typ:zakaz` | zakaz zachowania | „zabrania się”, „nie może”, „nie wolno”, „jest zakazane” |
| `typ:skutek` | zdarzenie albo zmiana sytuacji prawnej z mocy ustawy, w tym fikcje i domniemania | „uważa się”, „wygasa”, „traci moc”, „pozostawia się bez rozpatrzenia”, „ulega przedłużeniu”, „staje się” |
| `typ:właściwość` | który organ lub podmiot działa | „organem właściwym jest”, „właściwy w sprawach”, „jest rozpatrywana przez” |
| `typ:odesłanie` | nakaz stosowania innych przepisów | „stosuje się odpowiednio”, „stosuje się przepisy” |
| `typ:delegacja` | upoważnienie do wydania aktu wykonawczego | „w drodze rozporządzenia”, „określi w drodze” |
| `typ:sankcja` | kara, grzywna, kara pieniężna, odpowiedzialność | „podlega karze”, „podlega grzywnie”, „nakłada karę pieniężną” |
| `typ:przejściowy` | przepis przejściowy, dostosowujący, epizodyczny | „do spraw wszczętych i niezakończonych”, „dotychczasowe przepisy”, tytuł „Przepisy przejściowe” |
| `typ:zmieniający` | zmiana innej ustawy | „wprowadza się następujące zmiany”, „otrzymuje brzmienie”, „dodaje się”, tytuł „Zmiany w przepisach obowiązujących” |
| `typ:wejście_w_życie` | wejście w życie, utrata mocy aktu | „wchodzi w życie”, „traci moc ustawa” |
| `typ:uchylony` | jednostka uchylona albo pominięta | „(uchylony)”, „(pominięty)” |
| `typ:ustrojowy` | tworzy, przekształca albo opisuje podmiot, organ, fundusz, rejestr | „tworzy się”, „jest państwową osobą prawną”, „działa na podstawie”, „powołuje się” |
| `typ:wartość` | ustala wielkość, wysokość, sposób obliczenia | „wynosi”, „stanowi … %”, „jest równa”, „oblicza się” |
| `typ:cecha` | przypisuje cechę albo sposób czegoś bez nakazu i skutku | „jest prowadzony w formie elektronicznej”, „są jawne”, „jest natychmiast wykonalna” |

### Składniki (części przepisu)

| Rola | Kiedy | Przykłady |
| --- | --- | --- |
| `skladnik:warunek` | wprowadza warunek zastosowania | „jeżeli”, „w przypadku gdy”, „w razie”, „o ile”, „pod warunkiem” |
| `skladnik:wyjątek` | wyjątek, zastrzeżenie | „z wyjątkiem”, „chyba że”, „z zastrzeżeniem”, „nie dotyczy” |
| `skladnik:termin` | termin, chwila, okres | „w terminie <n> dni od dnia”, „niezwłocznie”, „nie później niż”, „po upływie” |
| `skladnik:modalność` | wyraża powinność, możliwość albo zakaz | „może”, „powinien”, „obowiązany”, „nie może” |
| `skladnik:skutek` | wskazuje skutek w zdaniu warunkowym | „pozostawia się bez rozpatrzenia”, „wygasa” |
| `skladnik:odesłanie` | wskazuje inny przepis lub akt | „o którym mowa w”, „w rozumieniu”, „na podstawie”, „zgodnie z” |
| `skladnik:podmiot` | stały sposób wskazania podmiotu lub organu | „minister właściwy do spraw”, „organ właściwy”, „Prezes Rady Ministrów” |
| `skladnik:spójnik_wyliczenia` | zakończenie elementu wyliczenia, które mówi, czy elementy działają łącznie, czy alternatywnie | „lub”, „albo”, „oraz”, średnik |

Typ i składnik mogą wystąpić razem: „nie później niż” to `skladnik:termin`; „może” to `typ:uprawnienie;skladnik:modalność`; „jeżeli” to `skladnik:warunek`.

## Wskazówki dla warstw

- **W1 formuły** (n-gramy 3–6 wyrazów): przyjmuj zwroty techniki prawodawczej i stałe konstrukcje normatywne; odrzucaj frazy dziedzinowe. „minister właściwy do spraw” to `skladnik:podmiot`; „w związku z” bez kontekstu normatywnego odrzuć albo daj `skladnik:odesłanie`, jeśli w ustawach służy odsyłaniu.
- **W2 modalne:** prawie wszystkie przyjęte. Uwaga na rzeczowniki: „zobowiązania” (rzeczownik) odrzuć albo opisz; „ma/mają” daj `typ:uprawnienie` tylko z uwagą o wieloznaczności („ma prawo”, „ma zastosowanie”, „ma siedzibę”).
- **W3 predykaty osobowe** (forma lp. i lm., np. `wydaje|wydają`): czynność podmiotu w trybie oznajmującym to zwykle `typ:obowiązek` („przekazuje”, „sporządza”, „wydaje”, „informuje”). Czasowniki opisujące stan, relację albo wartość mają inne role: „wynosi” → `typ:wartość`, „stanowi” → `typ:wartość;typ:definicja` z uwagą, „obejmuje” → `typ:zakres` albo `typ:definicja`, „podlega” → zależnie od dopełnienia (karze → sankcja, opłacie → obowiązek) z uwagą, „traci” → `typ:skutek`, „wchodzi” → `typ:wejście_w_życie`, „stosuje” → `typ:odesłanie;typ:zakres`. Odrzucaj formy, które nie są czasownikami („swoje|swoją”).
- **W4 bierne** (`być + imiesłów`, `zostać + imiesłów`): „być + obowiązany” → `typ:obowiązek`; „być + uprawniony” → `typ:uprawnienie`; „zostać + wydane/złożony” → `typ:obowiązek` albo `typ:skutek` z uwagą; przymiotniki orzecznikowe („być + niezbędne”, „być + jawne”) → `typ:cecha` albo `skladnik:warunek`, jeśli zwykle stoją w warunku.
- **W5 z „się”:** forma bezosobowa czynności to zwykle `typ:obowiązek` („składa się”, „dołącza się”, „sporządza się”); „uważa się”, „uznaje się” → `typ:skutek`; „stosuje się” → `typ:odesłanie;typ:zakres`; „rozumie się” → `typ:definicja`; „tworzy się” → `typ:ustrojowy`. Zwrotne nienormatywne („odbywa się”, „znajduje się”) → `typ:cecha` albo odrzuć.
- **W6 przeczenia:** „nie może” → `typ:zakaz;skladnik:modalność`; „nie stosuje (się)” → `typ:zakres`; „nie przysługuje” → `typ:zakaz` albo `typ:zakres` z uwagą; „nie później”, „nie dłużej” → `skladnik:termin`; „nie dotyczy” → `skladnik:wyjątek`.
- **W7 początki zdań składowych:** przyjmuj spójniki i wyrażenia warunku, wyjątku, czasu, celu, odesłania („jeżeli”, „w przypadku”, „z zastrzeżeniem”, „w terminie”); odrzucaj zwykłe podmioty i przyimki („minister”, „w”, „na”), chyba że są stałym sposobem wskazania podmiotu.
- **W8 terminy:** prawie wszystkie `skladnik:termin`; odrzuć tylko szum (np. liczby niebędące okresem).
- **W9 odesłania** (zwroty przed adresem „art.”, „ust.”): zwykle `skladnik:odesłanie`; „stosuje się” → `typ:odesłanie`; „z zastrzeżeniem” → `skladnik:wyjątek;skladnik:odesłanie`.
- **W10 spójniki wyliczeń:** `skladnik:spójnik_wyliczenia`.
- **W11 wprowadzenia do wyliczeń** (końcówki przed dwukropkiem): rola to typ, który wprowadzenie nadaje elementom wyliczenia. „jest mowa o” → `typ:definicja`; „powinien zawierać” → `typ:obowiązek`; „jeżeli” → `skladnik:warunek`; samo „w szczególności” nie niesie typu, więc je odrzuć, chyba że wzorzec zawiera też sygnał typu (np. „obejmuje w szczególności” → `typ:zakres`).
- **W12 tytuły:** rola typu dla wszystkich przepisów pod tym tytułem: „przepisy karne” → `typ:sankcja`; „przepisy przejściowe…” → `typ:przejściowy`; „zmiany w przepisach obowiązujących” → `typ:zmieniający`; „przepisy końcowe” → `typ:wejście_w_życie;typ:przejściowy`; „przepisy ogólne” → `typ:zakres;typ:definicja`. Tytuły dziedzinowe („Podatek od nieruchomości”) odrzuć.

## Rozstrzygnięcia przypadków spornych (obowiązują wszystkie partie)

- **Nazwy organów i podmiotów** („Minister Obrony Narodowej”, „Zakład Ubezpieczeń Społecznych”, „rada gminy”, „wójt burmistrz prezydent miasta”) → `skladnik:podmiot`. Zakaz nazw własnych dotyczy nazw aktów, podatków, rejestrów, programów i miejsc, nie adresatów norm.
- **Stałe wymogi kwalifikacyjne** („nie była skazana prawomocnym wyrokiem”, „korzysta z pełni praw publicznych”, „posiada pełną zdolność do czynności prawnych”) → `skladnik:warunek`.
- **Forma i tryb działania** („w drodze decyzji”, „w drodze rozporządzenia” poza delegacją, „w formie elektronicznej”, „w formie pisemnej”, „z urzędu lub na wniosek”, „na wniosek”) → `typ:cecha`. „w drodze rozporządzenia” w zwrocie upoważniającym („określi, w drodze rozporządzenia”) → `typ:delegacja`.
- **Przypisy redakcyjne i metryki** („wejdzie w życie z dn.”, „zmiany tekstu jednolitego”, „ogłoszono w dniu”) → odrzuć: to nie jest tekst przepisu.
- **Rola z samej konstrukcji, nie z sąsiedniego modalu.** Modalne („może”, „nie może”, „powinien”) mają własne wpisy W2 i W6. W W4–W6 nie przypisuj `typ:uprawnienie`/`typ:zakaz`/`typ:obowiązek` tylko dlatego, że wzorzec zwykle stoi po „może” albo „nie może”. „być + zbyte” → `typ:cecha` albo odrzuć, nie `typ:zakaz`. Wyjątek: konstrukcja sama wyraża modalność („być + obowiązany”, „być + uprawniony”, „być + zabronione”).
- **„zostać + imiesłów” w czasie przeszłym** („został wydany”, „nie została zapłacona”) → `skladnik:warunek`; w czasie teraźniejszym lub przyszłym („zostaje wydana”, „zostanie zwrócony”) → `typ:skutek`. Wyjątek: forma przyszła, która w korpusie stoi zwykle w hipotezie („jeżeli … zostanie powiadomiona”), → `skladnik:warunek`. Opisowe „został/zostało” w zdaniu względnym bez funkcji warunku („nośnik, na którym został zapisany”) → odrzuć. Rozstrzyga typowe użycie w korpusie, nie sam czas gramatyczny.
- **Czyn w przepisie karnym** („kto niszczy”, „kto nie przestrzega”) → `typ:sankcja` tylko dla zwrotów typowych dla przepisów karnych („podlega karze”, „kto … podlega”); zwykły czasownik czynności → rola jak poza przepisami karnymi.
- **Wytyczne delegacji** („kierując się”, „mając na względzie”, „uwzględniając”) → `typ:delegacja`.
- **Cel** („w celu”, „aby”, „z przeznaczeniem na”) → odrzuć: słownik S010 nie ma roli celu.
- **Progi wieku** („nie ukończyła <n> lat”) → `skladnik:warunek`; **wymiar kary** („pozbawienia wolności do <n> lat”) → `typ:sankcja`.
- **Rzeczowniki normatywne bez orzeczenia** („obowiązek”, „uprawnienia”, „prawo do”) → odrzuć; typ niesie orzeczenie. Wyjątek: „termin”, „okres” → `skladnik:termin`, „kara”, „karę” → `typ:sankcja`.
- **Wyrazy funkcyjne** w W7, W9, W11 („w”, „o”, „na”, „<n>”) → odrzuć, nawet jeśli bardzo częste.

## Format wyniku

`przeglad/wyniki/PNN.csv`, UTF-8, separator przecinek, nagłówek dokładnie:

```
id,status,rola,uwagi
```

- jeden wiersz na każdy `id` z partii, w tej samej kolejności;
- `status`: `przyjęty` albo `odrzucony`;
- `rola`: role z tabel wyżej, rozdzielone `;`, pusta przy `odrzucony`;
- `uwagi`: krótko (do 150 znaków), obowiązkowo przy kilku rolach i przy wieloznaczności; pole w cudzysłowie, jeśli zawiera przecinek.

Po zapisaniu uruchom `python3 katalog-pojec/przeglad.py sprawdz PNN` i popraw błędy, aż polecenie zakończy się bez błędu.
