"""Indeks jednostek całego korpusu i rozwiązywanie celu odesłania.

Status celu:
- `istnieje` — pełna ścieżka występuje w drzewie aktu jako jednostka obecna,
- `uchylona` — jednostka (albo jej przodek) ma status `uchylona`,
- `pominieta` — jednostka (albo przodek) ma status `pominieta` (wątpliwe z definicji),
- `nie_istnieje` — akt rozpoznany, ścieżki brak w drzewie,
- `spoza_korpusu` — akt rozpoznany albo opisany, ale nie ma go w korpusie,
- `nierozstrzygniete` — nie da się ustalić aktu docelowego albo brak jednostki
  wynika prawdopodobnie z luki segmentacji (etykieta jest w tekście Markdown,
  a nie ma jej w drzewie JSON; `powod: luka_segmentacji_*`).
"""

import os
import re
from collections import OrderedDict

from .wzorce import rozwin_liste_alfabetycznie

RE_ETYKIETA_ART = re.compile(r"(?m)^(?:\*\*)?Art\.\s*(\d+[a-z]{0,4}(?:\[\d+\])?)\s*\.")

MAKS_ZAKRES_POZA_INDEKSEM = 30
STATUS_JEDNOSTKI = {"obecna": "istnieje", "uchylona": "uchylona", "pominieta": "pominieta"}


class IndeksAktu:
    __slots__ = ("eli", "id", "klucze", "kolizje", "dzieci", "plik_md", "zrodlo_rekordu", "zakres_art", "etykiety_art", "org", "org_zakresy")

    def __init__(self, akt):
        self.eli = akt.adres_du
        self.id = akt.id
        self.plik_md = akt.plik_md
        self.zrodlo_rekordu = akt.zrodlo_rekordu
        self.klucze = {}
        self.kolizje = set()
        for klucz, reks in akt.po_kluczu.items():
            if klucz.split(".")[-1].startswith("zd_"):
                continue
            self.klucze[klucz] = reks[0]["status"]
            if len(reks) > 1:
                self.kolizje.add(klucz)
        self.dzieci = {k: tuple(v) for k, v in akt.dzieci.items()}
        self.zakres_art = {}
        self.org = {}  # v2: ("dzial"|"rozdzial", oznaczenie małymi) -> (status, id)
        self.org_zakresy = []  # v2: (od, do, typ, oznaczenie) do ustalenia „niniejszego rozdziału”
        for j in akt.jednostki:
            if j["typ"] in ("dzial", "rozdzial") and j["oznaczenie"]:
                self.org.setdefault((j["typ"], str(j["oznaczenie"]).lower()), (j["status"], j["id"]))
                self.org_zakresy.append((j["od"], j["do"], j["typ"], str(j["oznaczenie"])))
            if j["typ"] == "art" and j["klucz"] and "." not in j["klucz"]:
                self.zakres_art.setdefault(j["klucz"], (j["od"], j["do"]))
        self.etykiety_art = {"art_" + re.sub(r"\[(\d+)\]", r"^\1", m.group(1)) for m in RE_ETYKIETA_ART.finditer(akt.tekst)}


WZOR_ETYKIETY = {
    "ust": r"(?m)(?:^\s*|^Art\.\s*\S+\.\s*){}\.\s",
    "par": r"(?m)^\s*§\s*{}\.\s",
    "pkt": r"(?m)^\s*{}\)\s",
    "lit": r"(?m)^\s*{}\)\s",
}


class Resolver:
    def __init__(self, repo=None):
        self.akty = {}
        self.repo = repo
        self._teksty = OrderedDict()

    def tekst(self, eli):
        """Tekst Markdown aktu (leniwie, mała pamięć podręczna) do kontroli luk segmentacji."""
        if eli in self._teksty:
            self._teksty.move_to_end(eli)
            return self._teksty[eli]
        ind = self.akty[eli]
        sciezka = os.path.join(self.repo or "", ind.plik_md)
        try:
            with open(sciezka, encoding="utf-8") as f:
                t = f.read()
        except OSError:
            t = None
        self._teksty[eli] = t
        if len(self._teksty) > 8:
            self._teksty.popitem(last=False)
        return t

    def luka_segmentacji(self, eli, segs, n_istniejacych):
        """Czy brakujący segment ma etykietę w tekście (luka parsera, nie brak w prawie)?"""
        ind = self.akty[eli]
        if n_istniejacych == 0:
            return segs[0] in ind.etykiety_art
        art = segs[0]
        if not art.startswith("art_") or art not in ind.zakres_art:
            return False
        brak = segs[n_istniejacych]
        typ, _, ozn = brak.partition("_")
        wzor = WZOR_ETYKIETY.get(typ)
        tekst = self.tekst(eli)
        if not wzor or tekst is None:
            return False
        od, do = ind.zakres_art[art]
        ozn = re.escape(re.sub(r"\^(\d+)", r"[\1]", ozn))
        return re.search(wzor.format(ozn), tekst[od:do]) is not None

    @staticmethod
    def _typ_org(typ):
        return {"dział": "dzial", "rozdział": "rozdzial"}.get(typ, typ)

    def jednostka_org(self, eli, poz, typ):
        """Oznaczenie najwęższego działu/rozdziału obejmującego offset `poz` („niniejszego rozdziału”, v2)."""
        t = self._typ_org(typ)
        trafienia = [(do - od, ozn) for od, do, ty, ozn in self.akty[eli].org_zakresy if ty == t and od <= poz < do]
        return min(trafienia)[1] if trafienia else None

    def status_org(self, eli, typ, ozn):
        """Status działu/rozdziału w indeksie aktu (v2). Brak w indeksie -> nierozstrzygnięte (jednostki
        organizacyjne bywają pomijane przy segmentacji, więc nie twierdzimy, że nie istnieją)."""
        ind = self.akty[eli]
        hit = ind.org.get((self._typ_org(typ), ozn.lower()))
        if hit is None:
            return {"status": "nierozstrzygniete", "powod": "brak_jednostki_organizacyjnej_w_indeksie"}
        return {"status": STATUS_JEDNOSTKI.get(hit[0], hit[0]), "powod": "jednostka_org_" + hit[0], "jednostka": hit[1]}

    def dodaj(self, akt):
        self.akty[akt.adres_du] = IndeksAktu(akt)

    def rozwin_zakres(self, eli, rodzic_klucz, typ, od_seg, do_seg):
        """Rozwija zakres w kolejności jednostek celu. Zwraca (lista segmentów, diagnostyka)."""
        ind = self.akty.get(eli)
        if ind is not None:
            rodzenstwo = [k.rsplit(".", 1)[-1] for k in ind.dzieci.get(rodzic_klucz, ())]
            rodzenstwo = [s for s in rodzenstwo if s.split("_", 1)[0] == typ]
            if od_seg in rodzenstwo and do_seg in rodzenstwo:
                i, j = rodzenstwo.index(od_seg), rodzenstwo.index(do_seg)
                if i <= j:
                    return rodzenstwo[i:j + 1], None
        od = od_seg.split("_", 1)[1]
        do = do_seg.split("_", 1)[1]
        lista = rozwin_liste_alfabetycznie(od, do)
        if lista is not None and len(lista) > MAKS_ZAKRES_POZA_INDEKSEM:
            lista = None  # długi zakres bez potwierdzenia końców w indeksie: nie zgadujemy
        if lista is None:
            return [od_seg, do_seg], "zakres_nierozwiniety"
        return ["%s_%s" % (typ, x) for x in lista], ("zakres_poza_indeksem" if ind is not None else "zakres_numeryczny")

    def status(self, eli, klucz):
        """Zwraca dict: status, powod, kolizja, istniejacy_przodek."""
        ind = self.akty.get(eli)
        if ind is None:
            return {"status": "spoza_korpusu", "powod": "akt_spoza_korpusu"}
        if not klucz:
            return {"status": "istnieje", "powod": "akt"}
        if klucz in ind.klucze:
            st = ind.klucze[klucz]
            wynik = {"status": STATUS_JEDNOSTKI.get(st, st), "powod": "jednostka_" + st}
            if klucz in ind.kolizje:
                wynik["kolizja"] = True
            return wynik
        segs = klucz.split(".")
        for n in range(len(segs) - 1, 0, -1):
            przodek = ".".join(segs[:n])
            if przodek in ind.klucze:
                st = ind.klucze[przodek]
                if st in ("uchylona", "pominieta"):
                    return {"status": STATUS_JEDNOSTKI[st], "powod": "przodek_" + st, "istniejacy_przodek": przodek}
                typ_brak = segs[n].split("_", 1)[0]
                if self.luka_segmentacji(eli, segs, n):
                    return {"status": "nierozstrzygniete", "powod": "luka_segmentacji_" + typ_brak, "istniejacy_przodek": przodek}
                ma_typ = any(k.rsplit(".", 1)[-1].startswith(typ_brak + "_") for k in ind.dzieci.get(przodek, ()))
                return {
                    "status": "nie_istnieje",
                    "powod": "brak_jednostki" if ma_typ else "brak_poziomu_" + typ_brak,
                    "istniejacy_przodek": przodek,
                }
        if self.luka_segmentacji(eli, segs, 0):
            return {"status": "nierozstrzygniete", "powod": "luka_segmentacji_art"}
        if "^" in segs[0]:
            splaszczony = segs[0].replace("^", "")
            if splaszczony in ind.klucze or splaszczony in ind.etykiety_art:
                # indeks górny zapisany w korpusie jako zwykła cyfra (np. art. 9[2] -> „Art. 92.”)
                return {"status": "nierozstrzygniete", "powod": "indeks_gorny_splaszczony_w_korpusie",
                        "kandydat": ".".join([splaszczony] + segs[1:])}
        return {"status": "nie_istnieje", "powod": "brak_" + segs[0].split("_", 1)[0]}
