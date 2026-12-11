"""S009: normalizacja tekstu fragmentów i podział na wyrazy.

- usuwa odnośniki do przypisów i znaczniki wyróżnień,
- łączy wiersze w obrębie fragmentu,
- łączy przeniesienia wyrazów z PDF („roz-patrzenia”) tylko wtedy, gdy forma bez
  dywizu występuje w korpusie (słownik form podawany z zewnątrz),
- dzieli tekst na wyrazy, liczby i znaki przestankowe; skróty adresów („art.”,
  „ust.”, „lit.”) są jednym wyrazem, liczby zastępuje znacznik `<n>`.
"""

import re

PRZYPIS = re.compile(r"\[\^\d+\]")
DYWIZ = re.compile(r"([^\W\d_]+)-\s?([^\W\d_]+)")
WYRAZ = re.compile(r"[^\W\d_]+")
TOKEN = re.compile(
    r"art\.|ust\.|lit\.|poz\.|zd\.|§|"
    r"[^\W\d_]+(?:-[^\W\d_]+)*|"
    r"\d+(?:[.,]\d+)*[a-z]?|"
    r"[,;:.()–—\"„”]",
    re.IGNORECASE,
)
PRZESTANKOWE = set(",;:.()–—\"„”")
SKROTY = {"art.", "ust.", "lit.", "poz.", "zd.", "§"}


def oczysc(tekst):
    """Tekst bez przypisów, wyróżnień i podziałów wierszy."""
    s = PRZYPIS.sub("", tekst).replace("**", "")
    return " ".join(s.split())


def wyrazy(tekst):
    """Same wyrazy (małe litery), do budowy słownika form."""
    return [w.lower() for w in WYRAZ.findall(tekst)]


def polacz_przeniesienia(tekst, slownik):
    """„roz-patrzenia” → „rozpatrzenia”, jeśli „rozpatrzenia” jest w słowniku form."""
    def zamien(m):
        razem = m.group(1) + m.group(2)
        return razem if razem.lower() in slownik else m.group(0)
    return DYWIZ.sub(zamien, tekst)


def tokeny(tekst):
    """Wyrazy (małe litery), skróty adresów, `<n>` za liczby i znaki przestankowe."""
    out = []
    for t in TOKEN.findall(tekst):
        if t[0].isdigit():
            out.append("<n>")
        else:
            out.append(t.lower())
    return out


def zdania_skladowe(toks):
    """Dzieli tokeny na odcinki między znakami przestankowymi (bez kropek w skrótach)."""
    odcinek = []
    for t in toks:
        if t in PRZESTANKOWE:
            if odcinek:
                yield odcinek
            odcinek = []
        else:
            odcinek.append(t)
    if odcinek:
        yield odcinek
