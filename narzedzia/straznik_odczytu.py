#!/usr/bin/env python3
"""Hook PreToolUse dla analizy S003: model może czytać i przeszukiwać tylko `dane/`.

Uruchamiany przez Claude Code przed każdym użyciem Read, Grep i Glob (`przebieg.py`
przekazuje go flagą `--settings`). Dostaje JSON wywołania na stdin. Kod wyjścia 2
blokuje wywołanie, a stderr trafia do modelu jako powód. Każde inne narzędzie też jest
blokowane: analiza nie potrzebuje niczego poza odczytem korpusu.

Powód: reguły `--allowedTools "Read(./dane/**)"` nie ograniczają narzędzi tylko do
odczytu w trybie `dontAsk` (sprawdzone 2026-12-11), więc bez tego strażnika polecenie
ukryte w tekście mogłoby kazać modelowi przepisać do publicznego raportu plik spoza repo.
"""
import json
import os
import sys

REPO = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DANE = os.path.join(REPO, "dane")


def w_danych(sciezka, cwd):
    if not sciezka:
        return False
    pelna = os.path.realpath(os.path.join(cwd, os.path.expanduser(sciezka)))
    return pelna == DANE or pelna.startswith(DANE + os.sep)


def ocen(wywolanie):
    """Zwraca None, gdy wywołanie jest dozwolone, albo powód odmowy."""
    narzedzie = wywolanie.get("tool_name", "")
    we = wywolanie.get("tool_input") or {}
    cwd = wywolanie.get("cwd") or REPO
    if narzedzie == "Read":
        if w_danych(we.get("file_path"), cwd):
            return None
        return "Read: wolno czytać tylko pliki w dane/ (podaj ścieżkę dane/…)."
    if narzedzie in ("Grep", "Glob"):
        wzorzec = we.get("pattern", "") if narzedzie == "Glob" else we.get("glob", "")
        if wzorzec and (os.path.isabs(os.path.expanduser(wzorzec)) or ".." in wzorzec.split("/")):
            return "%s: wzorzec nie może wychodzić poza path." % narzedzie
        if w_danych(we.get("path"), cwd):
            return None
        # Glob bez path z wzorcem zaczynającym się od dane/ (np. "dane/ustawy/2022/*akcyz*") też zostaje w dane/
        if narzedzie == "Glob" and not we.get("path") and w_danych(wzorzec.split("/", 1)[0], cwd) \
                and not any(z in wzorzec.split("/", 1)[0] for z in "*?[{"):
            return None
        return "%s: podaj parametr path wewnątrz dane/ (np. dane/ustawy)." % narzedzie
    return "%s: analiza może tylko czytać dane/." % (narzedzie or "nieznane narzędzie")


def main():
    try:
        wywolanie = json.load(sys.stdin)
    except ValueError:
        print("strażnik: nieczytelne wywołanie", file=sys.stderr)
        return 2
    powod = ocen(wywolanie)
    if powod:
        print(powod, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
