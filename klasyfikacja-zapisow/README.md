# Klasyfikacja leksykalna przepisów (S010)

Każda ścieżka odczytu w korpusie dostaje typ (czym jest przepis) i składniki (fragmenty tekstu z rolą). Ścieżka to fragment tekstu własnego węzła razem z wprowadzeniami przodków i tytułami nadrzędnymi. Klasyfikujemy regułami ze zwrotów katalogu S009, bez modeli językowych i bez sieci. Specyfikacja: [S010](../specs/S010-klasyfikacja-leksykalna.md). Słownik typów, składników i kolejność pierwszeństwa: [slownik.md](slownik.md).

## Pliki

| Plik | Co zawiera |
| --- | --- |
| `slownik.md` | typy, składniki, kolejność pierwszeństwa, format wzorca |
| `sciezki.py` | ścieżki odczytu i szablon wzorca |
| `reguly.py` | dopasowanie wpisów katalogu z pozycjami, punktacja typów, dziedziczenie, składniki |
| `klasyfikuj.py` | polecenia `akt`, `ocena`, `korpus`, `proba` |
| `wzorzec/*.csv` | etykiety wzorcowe ustawy o petycjach (strojenie) i DU/2018/1540 (test) |
| `test_klasyfikacja.py` | testy bramek |
| `wyniki/raport.md`, `wyniki/statystyki.json` | ocena, pokrycie, rozkład typów, próba losowa |
| `wyniki/korpus.jsonl` | wynik dla całego korpusu (poza repozytorium) |

## Uruchomienie

```sh
python3 klasyfikacja-zapisow/klasyfikuj.py akt DU/2014/1195     # wynik jednego aktu, JSON w wierszach
python3 klasyfikacja-zapisow/klasyfikuj.py ocena DU/2018/1540   # miary względem wzorca
python3 klasyfikacja-zapisow/klasyfikuj.py korpus               # cały korpus (kilka minut)
python3 -m unittest klasyfikacja-zapisow/test_klasyfikacja.py
```

## Jak działa

1. Każdy fragment jest dopasowany do przyjętych wpisów `katalog-pojec/katalog.csv` tą samą procedurą, którą wpisy wydobyto, i z pozycjami w tekście. Test sprawdza, że zbiory kluczy są identyczne.
2. Typy z ról `typ:*` dostają punkty: waga warstwy dzielona przez liczbę typów wpisu. Najsilniejsze są wyrazy modalne, przeczenia i wprowadzenia do wyliczeń, potem formuły wielowyrazowe, na końcu pojedyncze predykaty. `cecha` ma wagę obniżoną, bo opisuje formę, a nie normę.
3. Element wyliczenia dostaje punkty wprowadzenia najbliższego przodka, który je ma. Tytuł nadrzędny „Przepisy przejściowe…”, „Zmiany w przepisach…” albo „Przepisy karne” wyznacza typ główny, gdy tekst nie ma własnego typu ramowego. Pozostałe tytuły liczą się tylko wtedy, gdy tekst i wprowadzenie nic nie dały.
4. Typ główny ma najwięcej punktów, a remis rozstrzyga kolejność pierwszeństwa. Bez sygnału typ to `nieustalony`.
5. Składniki to zakresy znakowe trafień z rolami `skladnik:*`. Zakresy tej samej roli łączymy, gdy się nakładają. Każdy składnik ma identyfikatory wpisów katalogu, które go dały.
