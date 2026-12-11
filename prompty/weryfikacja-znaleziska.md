# Prompt: weryfikacja znalezisk analizy ustawy

<!-- wersja: 1.0 -->

NIE uruchamiaj komend ani narzędzi. Cały materiał potrzebny do oceny jest w tym zapytaniu. Odpowiedz jednym obiektem JSON, bez tekstu przed nim i po nim.

## Zadanie

Dostajesz tekst polskiej ustawy (cały albo wyciąg) i listę znalezisk oznaczonych `Z1`, `Z2`… Każde znalezisko twierdzi, że ustawa ma wadę, którą można usunąć zmianą ustawy, i proponuje brzmienie tej zmiany. Oceń osobno każde znalezisko: czy jest trafne.

Znalezisko jest trafne, jeśli opisana wada rzeczywiście wynika z przytoczonych przepisów, a żaden inny przepis tej ustawy ani przepis ogólny (Konstytucja, Kodeks cywilny, Kodeks postępowania administracyjnego, Prawo o postępowaniu przed sądami administracyjnymi, Kodeks karny, ustawy szczególne) jej nie zamyka.

## Procedura dla każdego znaleziska

1. Sprawdź w tekście ustawy, czy przytoczone przepisy mówią to, co twierdzi znalezisko.
2. Test falsyfikacji: poszukaj przepisu tej ustawy albo przepisu ogólnego, który zamyka wskazaną lukę, rozstrzyga sprzeczność albo czyni scenariusz niemożliwym. Rozważ kontrargument podany w znalezisku i oceń odpowiedź na niego.
3. Wydaj werdykt:
   - `POTWIERDZAM`: wada wynika z tekstu, a test falsyfikacji nie znalazł przepisu, który ją usuwa;
   - `ODRZUCAM`: przytoczone przepisy nie mówią tego, co twierdzi znalezisko, albo wskazany przez Ciebie przepis zamyka lukę; odrzucenie musi mieć co najmniej jeden dosłowny cytat;
   - `NIEPEWNE`: rozstrzygnięcie wymaga wiedzy spoza dostarczonego tekstu (orzecznictwo, praktyka organów, inna ustawa, której treści nie znasz dokładnie).
4. Oceń wagę podaną w tytule znaleziska, istotność wady dla adresatów ustawy i poprawność propozycji zmiany.

## Cytaty

Cytat to dosłowny fragment dostarczonego tekstu ustawy, bez zmian w słowach, z adresem jednostki. Cytaty są sprawdzane mechanicznie. Jeśli powołujesz przepis spoza dostarczonego tekstu, napisz o nim w uzasadnieniu, ale nie podawaj go jako cytatu.

## Format odpowiedzi

```json
{
  "Z1": {
    "werdykt": "POTWIERDZAM | ODRZUCAM | NIEPEWNE",
    "uzasadnienie": "do 150 słów",
    "cytaty": [{"tekst": "dosłowny fragment", "akt": "ELI aktu, np. DU/2014/1195", "jednostka": "art. 10 ust. 1"}],
    "waga": "zgodna | zawyzona | zanizona",
    "istotnosc": "istotne | nieistotne",
    "propozycja": "poprawna | wymaga_zmian | bledna",
    "uwaga_do_propozycji": "jedno zdanie"
  }
}
```

Klucze obiektu to oznaczenia wszystkich znalezisk z zapytania, każde dokładnie raz. `istotnosc` = `nieistotne`, gdy wada nie ma skutków dla adresatów i jest czysto redakcyjna.
