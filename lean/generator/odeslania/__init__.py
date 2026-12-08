"""Graf odesłań korpusu Nomystrii (S025).

Potok bez sieci: wczytanie korpusu JSON (albo Markdown w zastępstwie),
wyciągnięcie odesłań wzorcami, rozwiązanie celu względem indeksu jednostek
i zapis `edges.jsonl`, `nodes.json`, `statystyki.json`.
"""

WERSJA = "0.1.0"
