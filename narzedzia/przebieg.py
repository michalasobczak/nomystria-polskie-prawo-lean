"""S003: przebieg analiz ustawa po ustawie (prompt S002), jedna ustawa na uruchomienie.

Każde uruchomienie: wybiera najnowszą ustawę, której nie ma w dzienniku, uruchamia
Claude Code bez interfejsu z promptem `prompty/analiza-ustawy.md` (narzędzia tylko
do odczytu), zapisuje raport z nagłówkiem YAML w `analizy/`, sprawdza cytaty,
przebudowuje tabelę w README, robi commit i push.

Błąd przejściowy nie trafia do dziennika ani na GitHub: kolejne uruchomienie ponawia
tę samą ustawę (licznik prób w `.przebieg/proby.json`, po 3 próbach wiersz `blad`).
Limit konta Claude (HTTP 429) nie liczy się jako próba.

    python3 narzedzia/przebieg.py            # jedno uruchomienie
    python3 narzedzia/przebieg.py --sucho    # tylko pokaż, co zostałoby przeanalizowane
    python3 narzedzia/przebieg.py --tabela   # tylko przebuduj tabelę w README
    python3 narzedzia/przebieg.py --importuj analizy/X.md DU/RRRR/POZ RRRR-MM-DD WERSJA MODEL
"""

import csv
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANALIZY = os.path.join(REPO, "analizy")
DZIENNIK = os.path.join(ANALIZY, "przebieg.csv")
PROMPT = os.path.join(REPO, "prompty", "analiza-ustawy.md")
README = os.path.join(REPO, "README.md")
LOKALNE = os.path.join(REPO, ".przebieg")  # poza repozytorium: blokada, surowe odpowiedzi, licznik prób
BLOKADA = os.path.join(LOKALNE, "blokada")
PROBY = os.path.join(LOKALNE, "proby.json")

MODEL = "claude-opus-5-5"
WYSILEK = "medium"
LIMIT_S = 55 * 60
MAX_PROB = 3  # po tylu nieudanych próbach ustawa trafia do dziennika jako błąd
NARZEDZIA = "Read,Grep,Glob"
# Bezpieczeństwo (przegląd 2026-12-11). Model czyta tylko dane/: pilnuje tego hook, bo reguły
# allowedTools nie ograniczają odczytu w trybie dontAsk. Ustawienia projektu nie są wczytywane,
# żeby plik .claude/settings.json z PR nie mógł uruchomić hooków na tej maszynie.
STRAZNIK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "straznik_odczytu.py")
USTAWIENIA_AGENTA = json.dumps({"hooks": {"PreToolUse": [{"matcher": "*", "hooks": [
    {"type": "command", "command": "python3 -I %s" % STRAZNIK}]}]}})
PLIKI_AGENTA = {"CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", "GEMINI.md", ".mcp.json"}
KATALOGI_AGENTA = {".claude", ".gemini", ".codex"}
POMIJANE_PRZY_SZUKANIU = {".git", ".lake", ".przebieg", "__pycache__"}
RE_SEKRET = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY|\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{20,}"
    r"|\bsk-ant-[A-Za-z0-9_-]{10,}|\bsk-[A-Za-z0-9]{20,}|\bAIza[0-9A-Za-z_-]{30,}|\bxox[abprs]-[A-Za-z0-9-]{10,}"
    r"|\bhf_[A-Za-z0-9]{30,}|\bglpat-[A-Za-z0-9_-]{20}|ssh-(?:rsa|ed25519) AAAA")
POLA = ["eli", "start", "koniec", "status", "minuty", "model", "wysilek", "wersja_promptu", "koszt_usd", "plik", "uwagi"]
ZNACZNIK_OD = "<!-- analizy:start -->"
ZNACZNIK_DO = "<!-- analizy:end -->"
STOPKA = "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"


def log(m):
    print("%s %s" % (datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), m), flush=True)


# --- kolejka i dziennik -----------------------------------------------------------

def indeks():
    with open(os.path.join(REPO, "dane", "indeks.csv"), encoding="utf-8", newline="") as f:
        akty = [w for w in csv.DictReader(f) if "konstytucja" not in w["plik"]]
    akty.sort(key=lambda w: (w["data_aktu"], int(w["rok"]), int(w["pozycja"])), reverse=True)
    return akty


def wczytaj_dziennik():
    if not os.path.exists(DZIENNIK):
        return []
    with open(DZIENNIK, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def dopisz_dziennik(wiersz):
    nowy = not os.path.exists(DZIENNIK)
    with open(DZIENNIK, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=POLA)
        if nowy:
            w.writeheader()
        w.writerow({k: wiersz.get(k, "") for k in POLA})


def nastepna(akty, dziennik):
    zrobione = {w["eli"] for w in dziennik}
    return next((a for a in akty if a["eli"] not in zrobione), None)


def wczytaj_proby():
    try:
        with open(PROBY, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def zapisz_proby(proby):
    os.makedirs(LOKALNE, exist_ok=True)
    with open(PROBY, "w", encoding="utf-8") as f:
        json.dump(proby, f, ensure_ascii=False, sort_keys=True, indent=1)


def odnotuj_probe(eli):
    """Nieudana próba poza dziennikiem; zwraca (czy ponowić, numer próby)."""
    proby = wczytaj_proby()
    proby[eli] = proby.get(eli, 0) + 1
    zapisz_proby(proby)
    return proby[eli] < MAX_PROB, proby[eli]


def skasuj_probe(eli):
    proby = wczytaj_proby()
    if proby.pop(eli, None) is not None:
        zapisz_proby(proby)


def pliki_agenta():
    """Pliki konfiguracji lub instrukcji agentów w repozytorium. Mogłyby zmienić zachowanie
    analizy albo uruchomić kod, więc ich obecność wstrzymuje przebieg do decyzji człowieka."""
    znalezione = []
    for katalog, podkatalogi, pliki in os.walk(REPO):
        podkatalogi[:] = [d for d in podkatalogi if d not in POMIJANE_PRZY_SZUKANIU]
        rel = os.path.relpath(katalog, REPO)
        znalezione += [os.path.normpath(os.path.join(rel, d)) for d in podkatalogi if d in KATALOGI_AGENTA]
        znalezione += [os.path.normpath(os.path.join(rel, f)) for f in pliki if f in PLIKI_AGENTA]
    return sorted(znalezione)


def sekret_w_raporcie(raport):
    m = RE_SEKRET.search(raport)
    return m.group(0)[:12] + "…" if m else None


def limit_konta(dane):
    """Limit konta Claude (HTTP 429): próba się nie liczy, kolejny przebieg spróbuje ponownie."""
    if not isinstance(dane, dict):
        return False
    if dane.get("api_error_status") == 429 or dane.get("api_error_type") == "rate_limit_error":
        return True
    if dane.get("api_error") == "usage_limit_reached":
        return True
    tekst = ("%s %s" % (dane.get("result") or "", dane.get("api_error") or "")).lower()
    return "rate limit" in tekst or "hit your" in tekst


def nazwa_pliku(eli):
    return eli.replace("/", "_") + ".md"


# --- prompt i agent ---------------------------------------------------------------

def wersja_promptu():
    with open(PROMPT, encoding="utf-8") as f:
        m = re.search(r"Wersja (\d+\.\d+)", f.read())
    return m.group(1) if m else "?"


def tresc_promptu(plik, dzis):
    with open(PROMPT, encoding="utf-8") as f:
        tekst = f.read()
    tekst = tekst.split("\n---\n", 1)[1].strip()
    tekst = tekst.replace("{{USTAWA}}", plik)
    return tekst + (
        "\n\n---\n\nData analizy: %s. Oddaj wyłącznie raport w formacie z sekcji „Format wyniku”, "
        "w bloku ````markdown, bez komentarza przed nim i po nim." % dzis
    )


def uruchom_agenta(prompt, model=MODEL, wysilek=WYSILEK, limit_s=LIMIT_S):
    claude = shutil.which("claude") or os.path.expanduser("~/.local/bin/claude")
    polecenie = [
        claude, "-p",
        "--model", model, "--effort", wysilek,
        "--output-format", "json",
        "--tools", NARZEDZIA,
        "--allowedTools", NARZEDZIA,
        "--permission-mode", "dontAsk",
        "--strict-mcp-config", "--no-session-persistence",
        "--setting-sources", "",
        "--settings", USTAWIENIA_AGENTA,
        "--disable-slash-commands",
    ]
    wynik = subprocess.run(polecenie, input=prompt, capture_output=True, text=True, timeout=limit_s, cwd=REPO)
    return wynik


def wyjmij_raport(tekst):
    m = re.search(r"````markdown\n(.*?)\n````", tekst, re.S)
    if m:
        return m.group(1).strip() + "\n"
    i = tekst.find("# Analiza:")
    return tekst[i:].strip() + "\n" if i >= 0 else None


# --- liczenie i cytaty ------------------------------------------------------------

RE_ZNALEZISKO = re.compile(r"^### Z\d+\..*\[([^,\]]+),\s*waga:\s*([^,\]]+),\s*pewność:\s*([^\]]+)\]\s*$", re.M)


def sekcja(raport, naglowek):
    m = re.search(r"^## %s\s*$(.*?)(?=^## |\Z)" % re.escape(naglowek), raport, re.M | re.S)
    return m.group(1) if m else ""


def wiersze_tabeli(tekst):
    linie = [l for l in tekst.splitlines() if l.strip().startswith("|")]
    linie = [l for l in linie if not re.match(r"^\|\s*:?-", l.strip())]
    return max(0, len(linie) - 1)  # bez wiersza nagłówka


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


_KORPUS = None


def korpus():
    global _KORPUS
    if _KORPUS is None:
        teksty = []
        for kat, _, pliki in os.walk(os.path.join(REPO, "dane")):
            for p in pliki:
                if p.endswith(".md"):
                    with open(os.path.join(kat, p), encoding="utf-8") as f:
                        teksty.append(norm(f.read()))
        _KORPUS = "\n".join(teksty)
    return _KORPUS


def sprawdz_cytaty(raport, plik_ustawy):
    with open(os.path.join(REPO, plik_ustawy), encoding="utf-8") as f:
        ustawa = norm(f.read())
    cytaty, zgodne = 0, 0
    for linia in raport.splitlines():
        if not linia.startswith(">"):
            continue
        # cytat kończy się na „”” przed nawiasem z adresem albo na końcu linii (wewnętrzne „…” zostają w cytacie)
        m = re.search(r"„(.*?)”(?=\s*\(|\s*$)", linia)
        if not m:
            continue
        cytaty += 1
        fragmenty = [norm(x) for x in re.split(r"…|\.\.\.|\[\s*…\s*\]", m.group(1)) if len(norm(x)) >= 8]
        if fragmenty and all(x in ustawa or x in korpus() for x in fragmenty):
            zgodne += 1
    return cytaty, zgodne


def policz(raport, plik_ustawy):
    wagi = [w.strip().lower() for _, w, _ in RE_ZNALEZISKO.findall(raport)]
    wagi = ["średnia" if w in ("srednia", "średnia") else w for w in wagi]
    cytaty, zgodne = sprawdz_cytaty(raport, plik_ustawy)
    return {
        "znaleziska": len(wagi),
        "waga_wysoka": wagi.count("wysoka"),
        "waga_srednia": wagi.count("średnia"),
        "waga_niska": wagi.count("niska"),
        "odrzucone": wiersze_tabeli(sekcja(raport, "Odrzucone")),
        "do_sprawdzenia": wiersze_tabeli(sekcja(raport, "Do sprawdzenia poza korpusem")),
        "cytaty": cytaty,
        "cytaty_zgodne": zgodne,
    }


# --- nagłówek raportu -------------------------------------------------------------

def naglowek(meta):
    linie = ["---"]
    for k, v in meta.items():
        linie.append("%s: %s" % (k, json.dumps(v, ensure_ascii=False)))
    linie.append("---")
    return "\n".join(linie) + "\n\n"


def czytaj_naglowek(sciezka):
    with open(sciezka, encoding="utf-8") as f:
        tekst = f.read()
    if not tekst.startswith("---\n"):
        return None
    meta = {}
    for linia in tekst[4:tekst.index("\n---\n", 4)].splitlines():
        k, _, v = linia.partition(": ")
        meta[k] = json.loads(v)
    return meta


def zapisz_raport(akt, raport, dzis, wersja, model, wysilek):
    meta = {
        "eli": akt["eli"],
        "tytul": akt["tytul"],
        "data_aktu": akt["data_aktu"],
        "plik": akt["plik"],
        "data_analizy": dzis,
        "model": model,
        "wysilek": wysilek,
        "wersja_promptu": wersja,
    }
    meta.update(policz(raport, akt["plik"]))
    with open(os.path.join(ANALIZY, nazwa_pliku(akt["eli"])), "w", encoding="utf-8") as f:
        f.write(naglowek(meta) + raport)
    return meta


# --- tabela w README --------------------------------------------------------------

def krotki_tytul(t, n=110):
    t = re.sub(r"^Ustawa z dnia .+? r\.\s*[-–]?\s*", "", t).strip().rstrip(".")
    t = t.replace("|", "\\|")
    return t[:n].rstrip() + "…" if len(t) > n else t


def weryfikacja_krzyzowa(eli):
    """Kolumna „Weryfikacja” (S013): znaleziska potwierdzone w weryfikacji krzyżowej / wszystkie, z odsyłaczem."""
    nazwa = eli.replace("/", "_") + ".json"
    sciezka = os.path.join(ANALIZY, "weryfikacja", nazwa)
    if not os.path.exists(sciezka):
        return "", 0, 0
    try:  # plik pisze osobny proces (weryfikacja.py); uszkodzony nie może zatrzymać przebiegu
        with open(sciezka, encoding="utf-8") as f:
            wynik = json.load(f)
        if wynik.get("status") != "ok" or not wynik.get("znaleziska"):
            return "", 0, 0
        potwierdzone = sum(v["werdykt"] == "POTWIERDZAM" for v in wynik["werdykty"].values())
        n = int(wynik["znaleziska"])
        if n <= 0 or not 0 <= potwierdzone <= n:
            raise ValueError("liczby poza zakresem: %d/%d" % (potwierdzone, n))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        log("weryfikacja %s: pominięta, uszkodzony plik (%s: %s)" % (eli, type(e).__name__, e))
        return "", 0, 0
    return ("[%d/%d (%d%%)](analizy/weryfikacja/%s)" % (potwierdzone, n, round(100 * potwierdzone / n), nazwa)), potwierdzone, n


def komorka_weryfikacji(meta):
    """Komórka kolumny „Weryfikacja”: wynik, „–” (brak problemów do weryfikacji) albo „czeka”."""
    if not meta["znaleziska"]:
        return "–"
    return weryfikacja_krzyzowa(meta["eli"])[0] or "czeka"


def kontrola_koncowa(eli):
    """Kolumna „Kontrola” (S018): liczniki decyzji {decyzja: liczba}, pusty bez wyniku."""
    sciezka = os.path.join(ANALIZY, "kontrola", eli.replace("/", "_") + ".json")
    if not os.path.exists(sciezka):
        return {}
    try:
        with open(sciezka, encoding="utf-8") as f:
            wynik = json.load(f)
        liczniki = {}
        for o in (wynik["oceny"].values() if wynik.get("status") == "ok" else ()):
            liczniki[o["decyzja"]] = liczniki.get(o["decyzja"], 0) + 1
        return liczniki
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        log("kontrola %s: pominięta, uszkodzony plik (%s: %s)" % (eli, type(e).__name__, e))
        return {}


def komorka_kontroli(meta):
    """Komórka „Kontrola”: problemy warte rozpatrzenia / wszystkie, „–” (brak problemów) albo „czeka”."""
    if not meta["znaleziska"]:
        return "–"
    k = kontrola_koncowa(meta["eli"])
    if not k:
        return "czeka"
    return "[%d/%d](analizy/kontrola/%s.md)" % (k.get("ROZPATRZYC", 0), sum(k.values()), meta["eli"].replace("/", "_"))


def przebuduj_tabele():
    akty = indeks()
    po_eli = {a["eli"]: a for a in akty}
    dziennik = wczytaj_dziennik()
    wiersze = []
    for p in sorted(os.listdir(ANALIZY)):
        if p.startswith("DU_") and p.endswith(".md"):
            meta = czytaj_naglowek(os.path.join(ANALIZY, p))
            if meta:
                wiersze.append((meta, p))
    analizowane = {m["eli"] for m, _ in wiersze}
    bledy = [w for w in dziennik if w["status"] == "blad" and w["eli"] not in analizowane]
    suma = {k: sum(m[k] for m, _ in wiersze) for k in ("znaleziska", "waga_wysoka", "waga_srednia", "waga_niska")}
    nast = nastepna(akty, dziennik)

    out = [ZNACZNIK_OD, ""]
    out.append("> Wyniki analizy AI (Claude Opus 5.5) promptem [S002](prompty/analiza-ustawy.md), niesprawdzone przez prawnika. "
               "To materiał do przeglądu, a nie gotowe inicjatywy. Przebieg: [S003](specs/S003-przebieg-analiz.md).")
    out.append("")
    out.append("- **Przeanalizowano:** %d z %d ustaw (od najnowszej, kolejna do minuty po zakończeniu poprzedniej)" % (len(wiersze), len(akty)))
    out.append("- **Problemy:** %d (waga wysoka: %d, średnia: %d, niska: %d)"
               % (suma["znaleziska"], suma["waga_wysoka"], suma["waga_srednia"], suma["waga_niska"]))
    wysokie = sorted(((m, p) for m, p in wiersze if m["waga_wysoka"] > 0), key=lambda x: x[0]["data_aktu"], reverse=True)
    if wysokie:
        out.append("- **Ustawy z problemem o wadze wysokiej:** " + ", ".join(
            "[%s](analizy/%s) (%d)" % (krotki_tytul(m["tytul"], 70), p, m["waga_wysoka"]) for m, p in wysokie))
    zweryfikowane = [weryfikacja_krzyzowa(m["eli"]) for m, _ in wiersze]
    if any(n for _, _, n in zweryfikowane):
        ze_znaleziskami = sum(1 for m, _ in wiersze if m["znaleziska"] > 0)
        out.append("- **Weryfikacja krzyżowa** ([S013](specs/S013-weryfikacja-krzyzowa-gemini.md), Gemini 4 Neon): "
                   "%d z %d ocenionych problemów potwierdzonych; zweryfikowano %d z %d ustaw z problemami "
                   "([zestawienie](analizy/weryfikacja/zestawienie.md))"
                   % (sum(p for _, p, _ in zweryfikowane), sum(n for _, _, n in zweryfikowane),
                      sum(1 for _, _, n in zweryfikowane if n), ze_znaleziskami))
    kontrole = [k for k in (kontrola_koncowa(m["eli"]) for m, _ in wiersze) if k]
    if kontrole:
        razem = {d: sum(k.get(d, 0) for k in kontrole) for d in ("ROZPATRZYC", "DROBNA", "SPRAWDZIC", "ODRZUCIC")}
        out.append("- **Kontrola końcowa** ([S018](specs/S018-kontrola-koncowa.md), Claude Opus 5.6, GPT-6.3 Astra i Mistral Large 4): %d z %d ocenionych problemów "
                   "wartych rozpatrzenia, %d drobnych, %d do sprawdzenia poza korpusem, %d odrzuconych; skontrolowano %d z %d ustaw "
                   "z problemami ([zestawienie](analizy/kontrola/zestawienie.md))"
                   % (razem["ROZPATRZYC"], sum(razem.values()), razem["DROBNA"], razem["SPRAWDZIC"], razem["ODRZUCIC"],
                      len(kontrole), sum(1 for m, _ in wiersze if m["znaleziska"] > 0)))
    if nast:
        out.append("- **Następna:** %s (%s)" % (krotki_tytul(nast["tytul"]), nast["eli"]))
    out.append("")
    out.append("Najnowsza analiza na górze. „Lp”: numer kolejny analizy (najstarsza ma 1); „Data”: data uchwalenia ustawy; „Analiza”: kiedy skończyła się analiza. "
               "Czerwona etykieta „wysoka” oznacza liczbę problemów o wadze wysokiej. "
               "Pełny podział problemów według wagi jest w każdym raporcie. "
               "„Weryfikacja”: problemy potwierdzone przez drugi model w ślepej ocenie, z odsyłaczem do werdyktów; "
               "„–” gdy nie ma czego weryfikować (0 problemów), „czeka” gdy weryfikacja jeszcze nie objęła raportu. "
               "„Kontrola”: ile problemów po kontroli końcowej jest zasadnych i wartych rozpatrzenia, z odsyłaczem do uzasadnień.")
    out.append("")
    out.append("| Lp | Data | Nr ustawy | Problemy | Weryfikacja | Kontrola | Analiza |")
    out.append("| ---: | --- | --- | ---: | ---: | ---: | --- |")
    koniec = {}
    for w in dziennik:
        koniec[w["eli"]] = (w.get("koniec") or "").replace("T", " ")[:16]
    pozycje = []
    for m, p in wiersze:
        kiedy = koniec.get(m["eli"]) or str(m.get("data_analizy", ""))
        problemy = str(m["znaleziska"])
        if m["waga_wysoka"] > 0:
            problemy = ("![wysoka: %d](https://img.shields.io/badge/wysoka-%d-e05d44?style=flat-square) %s"
                        % (m["waga_wysoka"], m["waga_wysoka"], problemy))
        pozycje.append((kiedy, m["eli"], "| %s | [%s](analizy/%s) | %s | %s | %s | %s |" % (
            m["data_aktu"], m["eli"], p, problemy, komorka_weryfikacji(m), komorka_kontroli(m), kiedy)))
    for w in bledy:
        a = po_eli.get(w["eli"], {"data_aktu": "", "tytul": w["eli"]})
        kiedy = koniec.get(w["eli"], "")
        pozycje.append((kiedy, w["eli"], "| %s | %s | błąd | | | %s |" % (a["data_aktu"], w["eli"], kiedy)))
    pozycje.sort(key=lambda x: x[0], reverse=True)
    # Lp. w kolejności analiz: najstarsza ma 1, więc numer wiersza nie zmienia się po dopisaniu nowej
    out += ["| %d %s" % (len(pozycje) - i, x[2]) for i, x in enumerate(pozycje)]
    out += ["", ZNACZNIK_DO]

    with open(README, encoding="utf-8") as f:
        tekst = f.read()
    blok = "\n".join(out)
    if ZNACZNIK_OD in tekst:
        tekst = re.sub(re.escape(ZNACZNIK_OD) + r".*?" + re.escape(ZNACZNIK_DO), lambda _: blok, tekst, flags=re.S)
    else:
        sekcja_md = "## Co znalazła pogłębiona analiza ustaw?\n\n" + blok + "\n\n"
        tekst = tekst.replace("## Co zostało wyspecyfikowane?\n", sekcja_md + "## Co zostało wyspecyfikowane?\n", 1)
    with open(README, "w", encoding="utf-8") as f:
        f.write(tekst)
    return len(wiersze), suma


# --- git --------------------------------------------------------------------------

def git(*args, sprawdz=True):
    return subprocess.run(["git"] + list(args), cwd=REPO, capture_output=True, text=True, check=sprawdz)


def repo_gotowe():
    galaz = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if galaz != "main":
        return "gałąź %s zamiast main" % galaz
    gitdir = git("rev-parse", "--git-dir").stdout.strip()
    for p in ("rebase-merge", "rebase-apply", "MERGE_HEAD"):
        if os.path.exists(os.path.join(REPO, gitdir, p)):
            return "trwa %s" % p
    return None


def publikuj(pliki, wiadomosc):
    git("add", "--", *pliki)
    git("commit", "-q", "-m", wiadomosc, "--", *pliki)
    p = git("push", "-q", "origin", "main", sprawdz=False)
    if p.returncode != 0:
        log("push nieudany (commit zostaje lokalnie): %s" % p.stderr.strip()[-300:])
    else:
        log("push: ok")


# --- tryby ------------------------------------------------------------------------

def jedno_uruchomienie():
    os.makedirs(LOKALNE, exist_ok=True)
    try:
        os.mkdir(BLOKADA)
    except FileExistsError:
        if time.time() - os.path.getmtime(BLOKADA) < 2 * 3600:
            log("poprzednie uruchomienie trwa, koniec")
            return 0
        log("stara blokada (ponad 2 h), przejmuję")
    try:
        problem = repo_gotowe()
        if problem:
            log("repozytorium niegotowe: %s, koniec" % problem)
            return 0
        git("pull", "-q", "--ff-only", "origin", "main", sprawdz=False)
        obce = pliki_agenta()
        if obce:
            log("w repozytorium są pliki konfiguracji agentów (%s); analiza wstrzymana do ich usunięcia" % ", ".join(obce))
            return 1
        akt = nastepna(indeks(), wczytaj_dziennik())
        if akt is None:
            log("wszystkie ustawy przeanalizowane")
            return 0
        dzis = datetime.date.today().isoformat()
        wersja = wersja_promptu()
        start = datetime.datetime.now()
        log("analiza %s: %s" % (akt["eli"], akt["tytul"][:100]))
        wiersz = {"eli": akt["eli"], "start": start.isoformat(timespec="seconds"), "model": MODEL, "wysilek": WYSILEK,
                  "wersja_promptu": wersja}
        raport, uwagi = None, ""
        dane = {}
        try:
            w = uruchom_agenta(tresc_promptu(akt["plik"], dzis))
            surowe = os.path.join(LOKALNE, nazwa_pliku(akt["eli"]).replace(".md", ".json"))
            with open(surowe, "w", encoding="utf-8") as f:
                f.write(w.stdout + "\n--- stderr ---\n" + w.stderr)
            dane = json.loads(w.stdout) if w.stdout.strip().startswith("{") else {}
            wiersz["koszt_usd"] = "%.2f" % dane["total_cost_usd"] if "total_cost_usd" in dane else ""
            if w.returncode != 0 or dane.get("is_error"):
                uwagi = "kod %s, %s" % (w.returncode, (dane.get("subtype") or w.stderr.strip()[-200:]))
            else:
                raport = wyjmij_raport(dane.get("result", ""))
                if raport is None:
                    uwagi = "brak raportu w odpowiedzi"
                elif sekret_w_raporcie(raport):
                    uwagi = "raport zawiera wzorzec sekretu (%s), nieopublikowany" % sekret_w_raporcie(raport)
                    raport = None
        except subprocess.TimeoutExpired:
            uwagi = "przekroczony limit %d min" % (LIMIT_S // 60)
        koniec = datetime.datetime.now()
        wiersz.update(koniec=koniec.isoformat(timespec="seconds"), minuty="%.1f" % ((koniec - start).total_seconds() / 60))
        pliki = [os.path.relpath(DZIENNIK, REPO), "README.md"]
        if raport:
            skasuj_probe(akt["eli"])
            meta = zapisz_raport(akt, raport, dzis, wersja, MODEL, WYSILEK)
            wiersz.update(status="ok", plik="analizy/" + nazwa_pliku(akt["eli"]))
            pliki.append(wiersz["plik"])
            opis = "%d problemów (wysoka %d, średnia %d, niska %d), cytaty %d/%d" % (
                meta["znaleziska"], meta["waga_wysoka"], meta["waga_srednia"], meta["waga_niska"], meta["cytaty_zgodne"], meta["cytaty"])
            wiadomosc = "S003: analiza %s — %s" % (akt["eli"], opis)
        else:
            if limit_konta(dane):
                log("%s: limit konta Claude (%s), bez wpisu; ponowię w kolejnym przebiegu" % (akt["eli"], uwagi))
                return 0
            ponowic, proba = odnotuj_probe(akt["eli"])
            if ponowic:
                log("%s: %s (próba %d z %d), bez wpisu; ponowię w kolejnym przebiegu" % (akt["eli"], uwagi, proba, MAX_PROB))
                return 0
            skasuj_probe(akt["eli"])
            wiersz.update(status="blad", uwagi="%s (po %d próbach)" % (uwagi, MAX_PROB))
            opis = "błąd po %d próbach: %s" % (MAX_PROB, uwagi)
            wiadomosc = "S003: przebieg — %s pominięta po %d próbach (%s)" % (akt["eli"], MAX_PROB, uwagi)
        log("%s: %s, %s min" % (akt["eli"], opis, wiersz["minuty"]))
        dopisz_dziennik(wiersz)
        przebuduj_tabele()
        publikuj(pliki, "%s\n\n%s" % (wiadomosc, STOPKA))
        return 0
    finally:
        shutil.rmtree(BLOKADA, ignore_errors=True)


def importuj(sciezka, eli, data, wersja, model):
    akt = next(a for a in indeks() if a["eli"] == eli)
    with open(sciezka, encoding="utf-8") as f:
        raport = f.read()
    if raport.startswith("---\n"):
        raport = raport[raport.index("\n---\n", 4) + 5:].lstrip()
    meta = {"eli": eli, "tytul": akt["tytul"], "data_aktu": akt["data_aktu"], "plik": akt["plik"], "data_analizy": data,
            "model": model, "wysilek": "", "wersja_promptu": wersja}
    meta.update(policz(raport, akt["plik"]))
    with open(sciezka, "w", encoding="utf-8") as f:
        f.write(naglowek(meta) + raport)
    if eli not in {w["eli"] for w in wczytaj_dziennik()}:
        dopisz_dziennik({"eli": eli, "start": data, "koniec": data, "status": "ok", "model": model, "wersja_promptu": wersja,
                         "plik": os.path.relpath(sciezka, REPO), "uwagi": "próba G6 z S002 (agent w sesji Claude Code)"})
    print(json.dumps(meta, ensure_ascii=False, indent=2))


def main(argv):
    if "--sucho" in argv:
        akt = nastepna(indeks(), wczytaj_dziennik())
        print(akt["eli"], akt["data_aktu"], akt["plik"]) if akt else print("brak")
        return 0
    if "--tabela" in argv:
        print(przebuduj_tabele())
        return 0
    if "--importuj" in argv:
        i = argv.index("--importuj")
        importuj(*argv[i + 1:i + 6])
        return 0
    return jedno_uruchomienie()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
