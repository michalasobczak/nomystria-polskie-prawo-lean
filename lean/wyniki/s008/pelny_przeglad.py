#!/usr/bin/env python3
"""Świeża próba reguł i pełny przegląd pozostałych wątpliwych martwych odesłań (S008, etapy 1 i 2).

    python3 lean/wyniki/s008/pelny_przeglad.py proba-regul
        losuje świeżą próbę z pozycji objętych regułami (bez pozycji próby 161) i wypisuje jej id

Wejście: lean/wyniki/martwe-odeslania.json (sekcja `watpliwe`), rozstrzygniecia.json (próba 161).
Tylko biblioteka standardowa, bez sieci.
"""
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from przeglad_watpliwych import HERE, RULES, SRC, load_json  # noqa: E402

# Ziarno świeżej próby reguł, ustalone przed losowaniem.
RULE_SEED, PER_RULE = 202612101800, 15
RULE_KEYS = [k for k, _, _ in RULES]
# Ziarno próby kontrolnej pełnego przeglądu (ok. 5% każdej partii), ustalone przed oceną pierwszej partii.
CONTROL_SEED, CONTROL_SHARE = 202612101830, 0.05


def draw_control(partia_of):
    """Próba kontrolna: z każdej partii round(5%) pozycji, co najmniej jedna; partia_of = {id: partia}."""
    by = {}
    for i, p in partia_of.items():
        by.setdefault(p, []).append(i)
    rng = random.Random(CONTROL_SEED)
    out = []
    for p in sorted(by):
        pop = sorted(by[p])
        out += rng.sample(pop, max(1, round(CONTROL_SHARE * len(pop))))
    return out


def rule_keys(x):
    return [k for k, _, pred in RULES if pred(x)]


def first_rule(x):
    """Warstwa próby reguł: pierwsza reguła z listy RULES, która obejmuje pozycję."""
    keys = rule_keys(x)
    return keys[0] if keys else None


def draw_rules(items, old_ids):
    strata = {}
    for x in items:
        k = first_rule(x)
        if k and x["id"] not in old_ids:
            strata.setdefault(k, []).append(x)
    rng = random.Random(RULE_SEED)
    out = []
    for k in RULE_KEYS:
        pop = sorted(strata.get(k, []), key=lambda x: x["id"])
        out += [x["id"] for x in rng.sample(pop, min(PER_RULE, len(pop)))]
    return out, {k: len(v) for k, v in strata.items()}


def main_proba_regul(items, old_ids):
    ids, sizes = draw_rules(items, old_ids)
    print(json.dumps({"ziarno": RULE_SEED, "na_regule": PER_RULE, "warstwy": sizes, "id": ids}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("proba-regul",):
        sys.exit(__doc__)
    items = load_json(SRC)["watpliwe"]
    old = {v["id"] for v in load_json(os.path.join(HERE, "rozstrzygniecia.json"))}
    sys.exit(main_proba_regul(items, old))
