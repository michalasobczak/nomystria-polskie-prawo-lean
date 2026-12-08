# Struktura ustaw w Lean 4

Każda jednostka redakcyjna to stała Lean, a każde odesłanie to twierdzenie o jej statusie albo polecenie `#brak` dla celu, którego nie ma. Opis, wyniki i ograniczenia: [S004](../specs/S004-lean-strukturalny.md).

```sh
cd lean/generator
python3 -m odeslania potok --zrodlo md --wyjscie ../wyniki
python3 -m odeslania martwe --krawedzie ../wyniki/edges.jsonl --wyjscie ../wyniki
python3 generuj_lean.py
cd .. && lake build
```
