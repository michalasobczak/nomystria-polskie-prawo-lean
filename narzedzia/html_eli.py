"""S006: HTML z API ELI obok tekstów w Markdown, tylko gdy to ta sama wersja tekstu.

Dla każdego aktu z `dane/indeks.csv` reguła wersji (sekcja 5 S006) wskazuje ELI,
którego HTML ma to samo brzmienie co plik Markdown: tekst aktu albo obwieszczenie
tekstu jednolitego. Porównanie ciągów słów potwierdza zgodność treści. HTML trafia
obok pliku `.md` w bajtach zwróconych przez API, a `dane/html.csv` ma jeden wiersz
na akt: plik HTML z sumą SHA-256 albo przyczynę braku.

    python3 narzedzia/html_eli.py --pobierz   # sieć: API ELI → .html-eli/ (poza repozytorium)
    python3 narzedzia/html_eli.py             # bez sieci: .html-eli/ → dane/**/*.html, dane/html.csv
    python3 narzedzia/html_eli.py --sprawdz   # bez sieci: bramki G1–G3 na plikach w dane/
"""

import concurrent.futures
import csv
import datetime
import hashlib
import html.parser
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEKS = os.path.join(REPO, "dane", "indeks.csv")
ZESTAWIENIE = os.path.join(REPO, "dane", "html.csv")
PODRECZNY = os.path.join(REPO, ".html-eli")  # poza repozytorium: odpowiedzi API
POBRANE = os.path.join(PODRECZNY, "pobrane.csv")
API = "https://api.sejm.gov.pl/eli/acts/"

# Progi z sekcji 5 S006; test_html_eli.py pilnuje, że są takie same jak w specyfikacji.
# PROG_HTML dotyczy tylko tekstu aktu, nie obwieszczenia tekstu jednolitego.
DLUGOSC_CIAGU = 5
PROG_MD = 0.80
PROG_HTML = 0.80
PROG_PUSTY = 0.10  # tylko do opisu przyczyny: HTML krótszy niż 10% słów MD

POLA = ["eli", "plik", "brzmienie", "html_eli", "html", "url", "sha256", "bajty",
        "pobrano", "zgodnosc_md", "zgodnosc_html", "przyczyna"]


# --- reguła wersji ------------------------------------------------------------------

def kandydat(w):
    """ELI, którego HTML ma to samo brzmienie co plik Markdown, albo (None, przyczyna)."""
    b, tj = w["brzmienie"], w["tekst_jednolity_eli"]
    if b in ("pierwotne", "pierwotne (zmieniana)"):
        return w["eli"], ""
    if b == "jednolite":
        return tj, ""
    if b != "ujednolicone":
        return None, "nieznane brzmienie: %s" % b
    if tj:
        zmian = int(w["zmian_po_tekscie_jednolitym"] or 0)
        if zmian:
            return None, "ISAP: %d zmian ogłoszonych po tekście jednolitym %s" % (zmian, tj)
        if not w["tekst_ujednolicony_z_dnia"]:
            return None, "brak daty tekstu ujednoliconego w indeksie; nie da się porównać z tekstem jednolitym %s" % tj
        if w["tekst_ujednolicony_z_dnia"] < w["tekst_jednolity_z_dnia"]:
            return None, "tekst ujednolicony starszy niż tekst jednolity %s" % tj
        return tj, ""
    if int(w["liczba_ustaw_zmieniajacych"] or 0) == 0:
        return w["eli"], ""
    return None, "tekst ujednolicony bez tekstu jednolitego; HTML aktu to tekst ogłoszony"


# --- porównanie ciągów słów --------------------------------------------------------

class _Tekst(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.czesci, self._pomin = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "head"):
            self._pomin += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "head") and self._pomin:
            self._pomin -= 1

    def handle_data(self, data):
        if not self._pomin:
            self.czesci.append(data)


def slowa_html(dane):
    p = _Tekst()
    p.feed(dane.decode("utf-8", errors="replace"))
    return re.findall(r"\w+", " ".join(p.czesci).lower())


def slowa_md(tekst):
    if tekst.startswith("---\n"):
        tekst = tekst[tekst.index("\n---\n", 4) + 5:]
    return re.findall(r"\w+", tekst.lower())


def ciagi(slowa):
    n = DLUGOSC_CIAGU
    return {tuple(slowa[i:i + n]) for i in range(len(slowa) - n + 1)}


def zgodnosc(slowa_a, slowa_b):
    """Część ciągów słów A obecnych w B i część ciągów B obecnych w A."""
    a, b = ciagi(slowa_a), ciagi(slowa_b)
    if not a or not b:
        return 0.0, 0.0
    wspolne = len(a & b)
    return wspolne / len(a), wspolne / len(b)


def ocena(md, dane_html, obwieszczenie=False):
    """Obwieszczenie ma w HTML także wykaz zmian i przypisy, więc liczy się tylko PROG_MD."""
    s_md, s_html = slowa_md(md), slowa_html(dane_html)
    z_md, z_html = zgodnosc(s_md, s_html)
    if z_md >= PROG_MD and (obwieszczenie or z_html >= PROG_HTML):
        return z_md, z_html, ""
    if len(s_html) < PROG_PUSTY * len(s_md):
        return z_md, z_html, "HTML w API ELI bez tekstu aktu (%d słów wobec %d w MD)" % (len(s_html), len(s_md))
    return z_md, z_html, "zgodność ciągów słów poniżej progu (MD %.3f, HTML %.3f)" % (z_md, z_html)


# --- pobieranie (sieć) -------------------------------------------------------------

def _plik(eli, rodzaj):
    return os.path.join(PODRECZNY, eli.replace("/", "_") + rodzaj)


def _get(url):
    for proba in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "nomystria"}), timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if proba == 5:
                raise
        except OSError:
            if proba == 5:
                raise
        time.sleep(2 ** proba)


def _pobierz_akt(eli):
    wiersze = []
    for rodzaj, url in ((".json", API + eli), (".html", API + eli + "/text.html")):
        if rodzaj == ".html":
            with open(_plik(eli, ".json"), "rb") as f:
                if not json.load(f).get("textHTML"):
                    break
        sciezka = _plik(eli, rodzaj)
        if not os.path.exists(sciezka):  # wznowienie przerwanego pobierania
            dane = _get(url)
            if dane is None:
                break
            with open(sciezka + ".tmp", "wb") as f:
                f.write(dane)
            os.replace(sciezka + ".tmp", sciezka)
        with open(sciezka, "rb") as f:
            dane = f.read()
        pobrano = datetime.datetime.fromtimestamp(os.path.getmtime(sciezka), datetime.timezone.utc)
        wiersze.append({"url": url, "plik": os.path.basename(sciezka),
                        "sha256": hashlib.sha256(dane).hexdigest(),
                        "pobrano": pobrano.strftime("%Y-%m-%dT%H:%M:%SZ")})
    return wiersze


def pobierz():
    os.makedirs(PODRECZNY, exist_ok=True)
    elis = sorted({k for k, _ in map(kandydat, wczytaj_indeks()) if k})
    wiersze = []
    with concurrent.futures.ThreadPoolExecutor(2) as pula:
        for i, w in enumerate(pula.map(_pobierz_akt, elis), 1):
            wiersze += w
            if i % 100 == 0:
                print("pobrano %d z %d" % (i, len(elis)), flush=True)
    wiersze.sort(key=lambda w: w["plik"])
    with open(POBRANE, "w", encoding="utf-8", newline="") as f:
        z = csv.DictWriter(f, ["plik", "url", "sha256", "pobrano"], lineterminator="\n")
        z.writeheader()
        z.writerows(wiersze)
    print("akty: %d, pliki: %d" % (len(elis), len(wiersze)))


# --- budowa (bez sieci) ------------------------------------------------------------

def wczytaj_indeks():
    with open(INDEKS, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _md(w):
    with open(os.path.join(REPO, w["plik"]), encoding="utf-8") as f:
        return f.read()


def _html_obok(w):
    return w["plik"][:-3] + ".html"


def buduj():
    with open(POBRANE, encoding="utf-8", newline="") as f:
        pobrane = {w["plik"]: w for w in csv.DictReader(f)}
    wynik = []
    for w in wczytaj_indeks():
        eli, przyczyna = kandydat(w)
        r = {k: "" for k in POLA}
        r.update(eli=w["eli"], plik=w["plik"], brzmienie=w["brzmienie"], html_eli=eli or "")
        if eli:
            meta = pobrane.get(os.path.basename(_plik(eli, ".html")))
            if meta is None:
                przyczyna = "API ELI nie udostępnia HTML dla %s" % eli
            else:
                with open(_plik(eli, ".html"), "rb") as f:
                    dane = f.read()
                if hashlib.sha256(dane).hexdigest() != meta["sha256"]:
                    sys.exit("suma pliku podręcznego różni się od pobrane.csv: %s" % meta["plik"])
                z_md, z_html, przyczyna = ocena(_md(w), dane, eli != w["eli"])
                r.update(zgodnosc_md="%.4f" % z_md, zgodnosc_html="%.4f" % z_html)
                if not przyczyna:
                    with open(os.path.join(REPO, _html_obok(w)), "wb") as f:
                        f.write(dane)
                    r.update(html=_html_obok(w), url=meta["url"], sha256=meta["sha256"],
                             bajty=str(len(dane)), pobrano=meta["pobrano"])
        r["przyczyna"] = przyczyna
        wynik.append(r)
    zostaja = {r["html"] for r in wynik if r["html"]}
    for sciezka in _html_w_danych():
        if sciezka not in zostaja:
            os.remove(os.path.join(REPO, sciezka))
    with open(ZESTAWIENIE, "w", encoding="utf-8", newline="") as f:
        z = csv.DictWriter(f, POLA, lineterminator="\n")
        z.writeheader()
        z.writerows(wynik)
    jest = len(zostaja)
    print("akty: %d, HTML: %d, bez HTML: %d" % (len(wynik), jest, len(wynik) - jest))


def _html_w_danych():
    dane = os.path.join(REPO, "dane")
    return sorted(os.path.relpath(os.path.join(k, p), REPO)
                  for k, _, pliki in os.walk(dane) for p in pliki if p.endswith(".html"))


# --- bramki (bez sieci) ------------------------------------------------------------

def sprawdz():
    """G1 kompletność, G2 zgodność wersji, G3 źródło i sumy. Zwraca listę błędów."""
    indeks = wczytaj_indeks()
    with open(ZESTAWIENIE, encoding="utf-8", newline="") as f:
        zest = list(csv.DictReader(f))
    bledy = []
    if [r["eli"] for r in zest] != [w["eli"] for w in indeks]:
        bledy.append("G1: html.csv nie ma tych samych aktów co indeks.csv w tej kolejności")
    for w, r in zip(indeks, zest):
        if bool(r["html"]) == bool(r["przyczyna"]):
            bledy.append("G1: %s ma HTML i przyczynę braku albo żadnego z nich" % r["eli"])
        eli, _ = kandydat(w)
        if (r["html_eli"] or None) != eli:
            bledy.append("G2: %s: html_eli %r, reguła wersji wskazuje %r" % (r["eli"], r["html_eli"], eli))
        if not r["html"]:
            continue
        if r["html"] != _html_obok(w):
            bledy.append("G1: %s: HTML nie leży obok pliku Markdown" % r["eli"])
            continue
        with open(os.path.join(REPO, r["html"]), "rb") as f:
            dane = f.read()
        if hashlib.sha256(dane).hexdigest() != r["sha256"] or str(len(dane)) != r["bajty"]:
            bledy.append("G3: %s: suma lub rozmiar pliku różni się od html.csv" % r["html"])
        if r["url"] != API + r["html_eli"] + "/text.html":
            bledy.append("G3: %s: adres spoza API ELI albo innego aktu: %s" % (r["eli"], r["url"]))
        _, _, przyczyna = ocena(_md(w), dane, r["html_eli"] != w["eli"])
        if przyczyna:
            bledy.append("G2: %s: %s" % (r["eli"], przyczyna))
    zbedne = set(_html_w_danych()) - {r["html"] for r in zest if r["html"]}
    bledy += ["G1: plik HTML spoza html.csv: %s" % p for p in sorted(zbedne)]
    return bledy


def main():
    if "--pobierz" in sys.argv:
        pobierz()
    elif "--sprawdz" in sys.argv:
        bledy = sprawdz()
        print("\n".join(bledy) or "G1–G3: bez błędów")
        sys.exit(1 if bledy else 0)
    else:
        buduj()


if __name__ == "__main__":
    main()
