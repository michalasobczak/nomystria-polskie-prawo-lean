"""S009/S010: dopasowanie wpisów katalogu do fragmentów, z pozycjami tokenów.

`klucze_wydobycia` powtarza dokładnie wydobycie kandydatów (`kandydaci.klucze_fragmentu`,
`ngramy_w1`), zapamiętując zakres tokenów (test: identyczne zbiory kluczy). Wydobycie jest
zamrożone, bo identyfikatory przejrzanych wpisów zależą od kolejności w `kandydaci/*.csv`.

`klucze_dopasowania` daje nadzbiór: klucze wydobycia oraz rozszerzenia wykryte w pętli nasycenia:
- W3: forma lm. dopasowana także do najczęstszej formy lp. (np. „powstają” → `powstaje|powstają`,
  a nie przypadkowe `powsta|powstają`) oraz pary z uzupełnień katalogu (np. `wynosi|wynoszą`);
- W4: szyk odwrócony strony biernej („pokrywane jest”, „składany jest”) daje ten sam klucz,
  co szyk prosty („jest pokrywane”).
"""

import collections
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import kandydaci as K  # noqa: E402
import normalizacja as N  # noqa: E402


class Pary(object):
    """Pary czasowników do dopasowania W3: z wydobycia, z poprawioną formą lp. i z uzupełnień."""

    def __init__(self, slownik, dodatkowe=()):
        self.pary, self.lp = K.pary_czasownikow(slownik)
        kand = collections.defaultdict(list)
        for f, lm in self.pary.items():
            if f != lm:
                kand[lm].append(f)
        # najczęstsza forma lp. dla każdej lm.; remis rozstrzyga kolejność alfabetyczna
        self.lp_najczestsza = {lm: sorted(fs, key=lambda f: (-slownik.get(f, 0), f))[0] for lm, fs in kand.items()}
        self.dodatkowe = {}
        for klucz in dodatkowe:
            lp_, lm = klucz.split("|")
            self.dodatkowe[lp_] = klucz
            self.dodatkowe[lm] = klucz


def pozycje_tokenow(czysty):
    """Zakresy znakowe tokenów, w tej samej kolejności co `normalizacja.tokeny`."""
    return [m.span() for m in N.TOKEN.finditer(czysty)]


def odcinki_z_indeksami(toks):
    """Jak `normalizacja.zdania_skladowe`, ale z indeksami tokenów."""
    odc = []
    for i, t in enumerate(toks):
        if t in N.PRZESTANKOWE:
            if odc:
                yield odc
            odc = []
        else:
            odc.append(i)
    if odc:
        yield odc


def klucze_wydobycia(f, pary, lp):
    """Lista (warstwa, klucz, i, j): klucz z tokenów toks[i:j] (dla W11 – od i do j z pominięciem znaków)."""
    toks = f["toks"]
    out = []
    if f["rola"] == "tytul":
        slowa = [i for i, t in enumerate(toks) if t not in N.PRZESTANKOWE]
        if slowa:
            out.append(("W12", " ".join(toks[i] for i in slowa), slowa[0], slowa[-1] + 1))
        return out
    pierwsze_terminowe = set()
    for i, t in enumerate(toks):
        nast = toks[i + 1] if i + 1 < len(toks) else ""
        poprz = toks[i - 1] if i > 0 else ""
        if K.MODALNE.match(t):
            out.append(("W2", t, i, i + 1))
        if t in pary:
            klucz = "%s|%s" % (lp.get(t, t), pary[t]) if t in lp else "%s|%s" % (t, pary[t])
            out.append(("W3", klucz, i, i + 1))
        if t in K.POSILKOWE_BYC or t in K.POSILKOWE_ZOSTAC:
            for d, kand in ((1, nast), (2, toks[i + 2] if i + 2 < len(toks) else "")):
                if kand and kand[0].isalpha() and K.IMIESLOW.search(kand) and len(kand) > 4:
                    out.append(("W4", "%s + %s" % ("być" if t in K.POSILKOWE_BYC else "zostać", kand), i, i + d + 1))
                    break
        if t == "się":
            if poprz and poprz[0].isalpha() and poprz not in K.STOP_SIE:
                out.append(("W5", "%s się" % poprz, i - 1, i + 1))
            elif nast and nast[0].isalpha():
                out.append(("W5", "się %s" % nast, i, i + 2))
        if t == "nie" and nast and nast[0].isalpha():
            out.append(("W6", "nie %s" % nast, i, i + 2))
        if t == "<n>" and nast in K.JEDNOSTKI_CZASU:
            przed = []
            j = i - 1
            while j >= 0 and len(przed) < 3 and toks[j] not in N.PRZESTANKOWE:
                przed.insert(0, toks[j])
                j -= 1
            po = []
            j = i + 2
            if j < len(toks) and toks[j] in ("roboczych", "kalendarzowych"):
                po.append(toks[j])
                j += 1
            if j + 1 < len(toks) and (toks[j], toks[j + 1]) in (("od", "dnia"), ("od", "daty"), ("przed", "dniem"), ("po", "dniu")):
                po.extend(toks[j:j + 2])
            out.append(("W8", " ".join(przed + ["<n>", nast] + po), i - len(przed), i + 2 + len(po)))
        if t in K.ADRESOWE and poprz and poprz not in K.ADRESOWE and poprz not in N.PRZESTANKOWE and poprz != "<n>":
            przed = []
            j = i - 1
            while j >= 0 and len(przed) < 4 and toks[j] not in N.PRZESTANKOWE and toks[j] != "<n>" and toks[j] not in K.ADRESOWE:
                przed.insert(0, toks[j])
                j -= 1
            for d in range(1, len(przed) + 1):
                out.append(("W9", " ".join(przed[-d:]), i - d, i))
    for wz in K.TERMINOWE:
        n = len(wz)
        for i in range(len(toks) - n + 1):
            if tuple(toks[i:i + n]) == wz and wz not in pierwsze_terminowe:
                out.append(("W8", " ".join(wz), i, i + n))
                pierwsze_terminowe.add(wz)
                break
    for odc in odcinki_z_indeksami(toks):
        for d in range(1, min(4, len(odc)) + 1):
            klucz = " ".join(toks[i] for i in odc[:d])
            if K.bez_adresow(klucz):
                out.append(("W7", klucz, odc[0], odc[d - 1] + 1))
        for n in range(3, 7):
            for a in range(len(odc) - n + 1):
                klucz = " ".join(toks[i] for i in odc[a:a + n])
                if K.bez_adresow(klucz):
                    out.append(("W1", klucz, odc[a], odc[a + n - 1] + 1))
    if f["rola"] == "wprowadzenie" and f["czysty"].rstrip().endswith(":"):
        slowa = [i for i, t in enumerate(toks) if t not in N.PRZESTANKOWE]
        for d in range(1, min(5, len(slowa)) + 1):
            out.append(("W11", " ".join(toks[i] for i in slowa[-d:]), slowa[-d], slowa[-1] + 1))
    return out


def pary_rozszerzone(slownik, min_n=2):
    """Kandydaci na pary lp./lm. 3. osoby spoza `kandydaci.czasowniki_3os`, bez wykluczeń
    rzeczowników: każda forma na -a/-i/-y z liczbą mnogą wyznaczoną morfologicznie (z wymianą
    głosek: wynosi/wynoszą, płaci/płacą, wozi/wożą); forma lm. z korpusu, jeśli jest. Służy do
    wykrywania luk w reszcie – rzeczowniki i przymiotniki odsiewa przegląd uzupełnień."""
    znane = K.czasowniki_3os(slownik)
    out = set()
    for f, n in slownik.items():
        if n < min_n or len(f) < 4 or f in znane:
            continue
        if f.endswith(("i", "y")):
            lm = [f[:-1] + "ą"]
            for a, b in (("ździ", "żdżą"), ("dzi", "dzą"), ("si", "szą"), ("zi", "żą"), ("ci", "cą")):
                if f.endswith(a):
                    lm.insert(0, f[:-len(a)] + b)
                    break
        elif f.endswith("a"):
            lm = [f + "ją"]
        else:
            continue
        wybor = next((x for x in lm if slownik.get(x)), lm[0])
        out.add("%s|%s" % (f, wybor))
    return sorted(out)


def klucze_dopasowania(f, pary):
    """Klucze wydobycia i rozszerzenia (W3, W4) z zakresami tokenów: lista (warstwa, klucz, i, j)."""
    out = klucze_wydobycia(f, pary.pary, pary.lp)
    toks = f["toks"]
    if f["rola"] == "tytul":
        return out
    for i, t in enumerate(toks):
        if t in pary.pary and pary.pary[t] == t and t in pary.lp_najczestsza:
            klucz = "%s|%s" % (pary.lp_najczestsza[t], t)
            if klucz != "%s|%s" % (pary.lp.get(t, t), t):
                out.append(("W3", klucz, i, i + 1))
        if t in pary.dodatkowe and t not in pary.pary:
            out.append(("W3", pary.dodatkowe[t], i, i + 1))
        nast = toks[i + 1] if i + 1 < len(toks) else ""
        poprz = toks[i - 1] if i > 0 else ""
        if (nast in K.POSILKOWE_BYC or nast in K.POSILKOWE_ZOSTAC) and t and t[0].isalpha() \
                and K.IMIESLOW.search(t) and len(t) > 4 \
                and poprz not in K.POSILKOWE_BYC and poprz not in K.POSILKOWE_ZOSTAC:
            out.append(("W4", "%s + %s" % ("być" if nast in K.POSILKOWE_BYC else "zostać", t), i, i + 2))
    return out
