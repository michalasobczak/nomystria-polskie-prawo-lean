#!/usr/bin/env python3
"""S007: niezależna kontrola adresów i źródeł 585 wskazań S006.

    python3 narzedzia/weryfikuj_s006.py KATALOG_PODRECZNY
    python3 narzedzia/weryfikuj_s006.py KATALOG_PODRECZNY --pobierz --zapisz

Biblioteka standardowa i pdftotext. Domyślnie bez sieci i bez zapisu wyników.
Nie importuje parsera, ekstraktora, generatora Lean ani walidatorów S006.
Oceny kontekstu poniżej są jawnym zapisem przeglądu GPT z 2026-12-10,
a nie drugim automatycznym klasyfikatorem semantyki prawa.
"""
import argparse
import concurrent.futures
from collections import Counter
import csv
from functools import lru_cache
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import urllib.request

REPO = Path(__file__).resolve().parents[1]
WYNIKI = REPO / 'lean/wyniki'
API = 'https://api.sejm.gov.pl/eli/acts/'
WEJSCIE_SHA256 = 'ea4a7e1d1383fec17f2fccd855a6f7a488043a3f0a37dfd17b32087bad35cc9f'

# Sprawdzone w kontekście przepisu źródłowego: inny akt, załącznik,
# odziedziczony adres albo liczba, która nie jest numerem jednostki.
ZLY_KONTEKST = set('''
e0002418 e0018005 e0018597 e0036033 e0051799 e0056477 e0056487
e0076538 e0076542 e0076543 e0076548 e0076567
e0076794 e0076795 e0076796 e0076797 e0076798 e0076799 e0076800 e0076821 e0076822
e0089987 e0093304 e0096795 e0095466 e0100845 e0107166 e0107167 e0110522
e0145785 e0145825 e0146018 e0146019 e0146020 e0254887 e0262779 e0292965
e0302132 e0302134 e0348011 e0348013 e0399290 e0410773 e0427144 e0457429 e0457432
'''.split())
NOTY = set('e0044102 e0054772 e0055652 e0099611 e0354273 e0354274'.split())
KONWERSJA = set('''e0028801 e0051757 e0099922 e0243187 e0243327 e0243336
e0331822 e0397122 e0426838 e0451900 e0451901'''.split())
KOREKTY = {
    'e0051766': ('art. 39[2]', 'Indeks górny: art. 39² KPA, a nie art. 392.'),
    'e0100464': ('art. 28 ust. 1 pkt 1', 'Pkt 1 z odnośnikiem przypisu 10), a nie pkt 110.'),
    'e0195430': ('art. 20 ust. 4', 'Ust. 4 z odnośnikiem przypisu 2), a nie ust. 42.'),
    'e0195432': ('art. 11 ust. 1', 'Ust. 1 z odnośnikiem przypisu 2), a nie ust. 12.'),
    'e0195433': ('art. 11 ust. 1', 'Ust. 1 z odnośnikiem przypisu 2), a nie ust. 12.'),
    'e0195672': ('art. 4 pkt 23', 'Pkt 23 z odnośnikiem przypisu 2), a nie pkt 232.'),
    'e0195674': ('art. 11 ust. 1', 'Ust. 1 z odnośnikiem przypisu 2), a nie ust. 12.'),
}
# Ręcznie sprawdzone ograniczenia lokalizatora PDF: przypis na dole strony
# albo uchylony cały rozdział zamiast osobnych nagłówków artykułów.
CEL_RECZNIE = {
    'e0016836': ('missing', 'Art. 18 ustawy o RPO ma punkty 1–2, bez ustępów; odczyt 2. pochodził z przypisu.'),
    'e0038166': ('repealed', 'Art. 90 należał do uchylonego rozdziału 8 ustawy o systemie oświaty.'),
    'e0254294': ('repealed', 'PDF podaje zbiorczo: Art. 41a–Art. 41i. (uchylone).'),
    'e0287864': ('repealed', 'Art. 26 należał do uchylonego rozdziału 5 ustawy o systemie handlu uprawnieniami do emisji.'),
}
NOWELIZACJE = {
    'e0192877': ('DU/2025/303', 'art. 1 pkt 14 lit. b: uchylenie art. 23 ust. 1a–1c'),
    'e0192881': ('DU/2025/303', 'art. 1 pkt 14 lit. b: uchylenie art. 23 ust. 1a–1c'),
    'e0202057': ('DU/2026/815', 'art. 1 pkt 6: uchylenie art. 5–6d'),
    'e0202061': ('DU/2026/815', 'art. 1 pkt 6: uchylenie art. 5–6d'),
    'e0427630': ('DU/2026/815', 'art. 1 pkt 6: uchylenie art. 5–6d'),
    'e0334866': ('DU/2026/640', 'art. 1 pkt 1: uchylenie art. 136'),
    'e0407346': ('DU/2025/1844', 'art. 5: uchylenie art. 84'),
    'e0401889': ('DU/2025/1014', 'art. 1 pkt 29 lit. b: uchylenie art. 228 ust. 1 pkt 6'),
    'e0402251': ('DU/2025/1014', 'art. 1 pkt 29 lit. b: uchylenie art. 228 ust. 1 pkt 6'),
    'e0422363': ('DU/2026/305', 'art. 1 pkt 10: uchylenie art. 65 ust. 7'),
    'e0423904': ('DU/2026/1007', 'art. 1 pkt 10: nowe brzmienie art. 17 bez ust. 4'),
    'e0423936': ('DU/2026/1007', 'art. 1 pkt 12: nowe brzmienie art. 20 bez podziału na ustępy'),
    'e0423937': ('DU/2026/1007', 'art. 1 pkt 12: nowe brzmienie art. 20 bez podziału na ustępy'),
    'e0423938': ('DU/2026/1007', 'art. 1 pkt 12: nowe brzmienie art. 20 bez podziału na ustępy'),
}
NUMER = r'\d[a-z0-9]*(?:\[\d+\])?[a-z0-9]*'
ARTYKUL = re.compile(r'(?m)^\s*(?:\*\*)?[<\[]?Art\.\s*(' + NUMER + r'(?:\s*[–−-]\s*(?:Art\.\s*)?' + NUMER + r')?)\.')
MARTWA = re.compile(r'^\s*\((?:uchylon|skreślon|utracił|pominięt)', re.I)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalizuj(text):
    text = re.sub(r'\[\^\d+\]', '', text).replace('\u00ad', '').replace('\x02', '')
    return re.sub(r'\s+', '', text).lower().replace('–', '-').replace('—', '-')


def obejmuje(label, wanted):
    parts = re.split(r'\s*[–−-]\s*', label.replace('Art. ', ''))
    if len(parts) == 1:
        return label == wanted
    def key(s):
        m = re.fullmatch(r'(\d+)([a-z]*)', s)
        return (int(m[1]), m[2]) if m else None
    a, b, w = key(parts[0]), key(parts[-1]), key(wanted)
    return all(x is not None for x in [a, b, w]) and a <= w <= b


def jednostka(text, address):
    if not text:
        return {'stan': 'unavailable'}
    parts = re.findall(r'(art\.|ust\.|§|pkt|lit\.|tiret)\s*(' + NUMER + r'|[a-z]{1,2})', address)
    if not parts or parts[0][0] != 'art.':
        return {'stan': 'unresolved'}
    articles = list(ARTYKUL.finditer(text))
    found = [(i, m) for i, m in enumerate(articles) if obejmuje(m[1], parts[0][1])]
    if not found:
        return {'stan': 'article_missing'}
    outcomes = []
    for i, art in found:
        block = text[art.end():articles[i + 1].start() if i + 1 < len(articles) else len(text)]
        state, detail = 'present', 'art. ' + art[1]
        for depth, (level, wanted) in enumerate(parts):
            if depth:
                if level in ['ust.', '§']:
                    marker = (r'§\s*' if level == '§' else '') + '(' + NUMER + r'(?:\s*[–−-]\s*' + NUMER + r')?)\.'
                elif level in ['pkt', 'lit.']:
                    label = NUMER if level == 'pkt' else r'[a-z]{1,2}'
                    marker = '(' + label + r'(?:\s*[–−-]\s*' + label + r')?)\)'
                else:
                    state = 'unresolved'
                    break
                marks = list(re.finditer(r'(?m)(?:^|(?<=[.;!?]) )\s*[<\[]?' + marker + r'(?:\[\^\d+\]|\d+\))?(?=\s|\()', block))
                marks = [m for m in marks if not re.search(r'(?:art|ust|pkt|lit)\.\s*$', block[max(0, m.start(1) - 12):m.start(1)])]
                hit = next(((j, m) for j, m in enumerate(marks) if obejmuje(m[1], wanted)), None)
                if hit is None:
                    state, detail = 'missing', detail + ': brak ' + level + ' ' + wanted
                    break
                j, unit = hit
                block = block[unit.end():marks[j + 1].start() if j + 1 < len(marks) else len(block)]
                detail = level + ' ' + unit[1]
            lead = re.sub(r'^(?:\s|\*|\[\^\d+\]|\d+\))*(?=\S)', '', block)
            if MARTWA.match(lead):
                state, detail = 'repealed', detail + ' ' + lead.strip()[:100]
                break
        outcomes.append({'stan': state, 'dowod': detail, 'fragment': block.strip()[:220]})
    return outcomes[0] if len({x['stan'] for x in outcomes}) == 1 else {'stan': 'versions', 'warianty': outcomes}


def pobierz(url, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        req = urllib.request.Request(url, headers={'User-Agent': 'Nomystria-S007/1.0'})
        with urllib.request.urlopen(req, timeout=60) as response:
            data = response.read()
        tmp = path.with_suffix(path.suffix + '.part')
        tmp.write_bytes(data)
        tmp.replace(path)
    return path


class HTMLTekst(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out = []
    def handle_starttag(self, tag, attrs):
        if tag in ['p', 'div', 'br', 'li', 'section', 'article', 'h1', 'h2', 'h3']:
            self.out.append('\n')
    def handle_endtag(self, tag):
        if tag in ['p', 'div', 'li', 'section', 'article']:
            self.out.append('\n')
    def handle_data(self, data):
        self.out.append(data)


def uzupelnij_cache(cache, index, acts):
    def pdf(act, kind, url=None):
        name = act.replace('/', '_')
        if kind == 'O':
            meta = json.loads(pobierz(API + act, cache / 'meta' / (name + '.json')).read_text())
            filename = next(t['fileName'] for t in meta['texts'] if t['type'] == 'O')
            url = API + act + '/text/O/' + filename
        if not url or url.endswith('text.html'):
            return
        source = pobierz(url, cache / 'pdf' / (name + '_' + kind + '.pdf'))
        target = cache / 'txt' / (name + '_' + kind + '.txt')
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            subprocess.run(['pdftotext', '-layout', '-enc', 'UTF-8', str(source), str(target)], check=True)
    def html(act):
        name = act.replace('/', '_')
        meta = json.loads(pobierz(API + act, cache / 'meta' / (name + '.json')).read_text())
        if meta.get('textHTML'):
            source = pobierz(API + act + '/text.html', cache / 'html' / (name + '.html'))
            parser = HTMLTekst()
            parser.feed(source.read_text())
            target = cache / 'txt' / (name + '_H.txt')
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(''.join(parser.out))
    jobs = {}
    for act in acts:
        row = index[act]
        jobs[(act, 'U')] = (act, 'U', row['zrodlo_pdf'])
        if row.get('tekst_jednolity_eli'):
            tj = row['tekst_jednolity_eli']
            jobs[(tj, 'O')] = (tj, 'O', None)
    for act in {v[0] for v in NOWELIZACJE.values()}:
        jobs[(act, 'O')] = (act, 'O', None)
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(lambda job: pdf(*job), jobs.values()))
        list(pool.map(html, sorted(acts)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache', type=Path)
    parser.add_argument('--pobierz', action='store_true')
    parser.add_argument('--zapisz', action='store_true')
    args = parser.parse_args()
    source = WYNIKI / 'martwe-odeslania-przeglad.json'
    if sha(source) != WEJSCIE_SHA256:
        raise SystemExit('S006 zmieniło się od przeglądu; oceny kontekstu wymagają ponownej weryfikacji.')
    ps = json.loads(source.read_text())['pozycje']
    original = json.loads((WYNIKI / 'martwe-odeslania.json').read_text())['pewne']
    original = {x['id']: x for x in original}
    index = {x['eli']: x for x in csv.DictReader((REPO / 'dane/indeks.csv').open())}
    acts = {p[k]['akt'] for p in ps for k in ['zrodlo', 'cel']}
    if args.pobierz:
        uzupelnij_cache(args.cache, index, acts)

    @lru_cache(None)
    def text(act, kind):
        if kind == 'MD':
            return (REPO / index[act]['plik']).read_text()
        doc = index[act].get('tekst_jednolity_eli') if kind == 'O' else act
        path = args.cache / 'txt' / ((doc or '').replace('/', '_') + '_' + kind + '.txt')
        if not doc or not path.exists():
            return ''
        value = path.read_text().replace('\f', '\n')
        if kind == 'O':
            match = re.search(r'Załącznik\s+do\s+obwieszczenia', value, re.I)
            if match:
                value = value[match.end():]
        return value

    assert len(ps) == 585 and len({p['id'] for p in ps}) == 585
    assert set(original) == {p['id'] for p in ps}
    assert (len(ZLY_KONTEKST), len(NOTY), len(KONWERSJA), len(KOREKTY)) == (46, 6, 11, 7)
    groups = [ZLY_KONTEKST, NOTY, KONWERSJA, set(KOREKTY)]
    assert sum(map(len, groups)) == len(set.union(*groups))
    results, quote_counts = [], {k: Counter() for k in ['U', 'O', 'H']}
    for p in ps:
        ident, old = p['id'], original[p['id']]
        src, dst = p['zrodlo'], p['cel']
        md = text(src['akt'], 'MD')
        start, end = old['offset']['od'], old['offset']['do']
        assert md[start:end] == p['cytat'], ident
        assert all(old[k] == p[k] for k in ['zrodlo', 'cel', 'cytat', 'powod', 'link']), ident
        target = {k: jednostka(text(dst['akt'], k), dst['adres']) for k in ['MD', 'U', 'O']}
        if ident in CEL_RECZNIE:
            state, detail = CEL_RECZNIE[ident]
            target['U'] = {'stan': state, 'dowod': detail, 'ocena_reczna': True}
        if ident in ZLY_KONTEKST:
            verdict, reason = 'falszywy_alarm', 'Kontekst źródła wskazuje inny akt, inną jednostkę, załącznik albo liczbę niebędącą adresem.'
        elif ident in NOTY:
            verdict, reason = 'falszywy_alarm', 'Źródłem wskazania jest nota redakcyjna, a nie odesłanie w przepisie.'
        elif ident in KONWERSJA:
            verdict, reason = 'falszywy_alarm', 'Właściwy cel istnieje; indeks górny lub oznaczenie jednostki zniekształcono przy konwersji.'
        elif ident in KOREKTY:
            verdict, reason = 'wymaga_korekty_adresu', KOREKTY[ident][1]
        else:
            verdict, reason = 'potwierdzone_bez_korekty', 'Adres w kontekście źródła odpowiada wskazaniu; cel uchylony albo brak jednostki w jego hierarchii.'
            assert target['U']['stan'] in ['repealed', 'missing'], (ident, target['U'])
        quotes = {}
        for kind in quote_counts:
            value = text(src['akt'], kind)
            quotes[kind] = None if not value else normalizuj(p['cytat']) in normalizuj(value)
            quote_counts[kind][str(quotes[kind])] += 1
        row = {'id': ident, 'werdykt_gpt': verdict, 'uzasadnienie_gpt': reason,
               'werdykt_claude_s006': p['werdykt'], 'zrodlo': src, 'cel': dst,
               'cytat': p['cytat'], 'cytat_w_korpusie': True,
               'zrodlo_md': index[src['akt']]['plik'] + '#L' + str(md.count('\n', 0, start) + 1),
               'cel_kontrola_niezalezna': target, 'cytat_w_formatach': quotes,
               'zrodlo_html': API + src['akt'] + '/text.html',
               'zrodlo_pdf_ujednolicony': index[src['akt']]['zrodlo_pdf'],
               'cel_pdf_ujednolicony': index[dst['akt']]['zrodlo_pdf'],
               'tekst_jednolity_celu': index[dst['akt']]['tekst_jednolity_eli']}
        if ident in KOREKTY:
            row['wlasciwy_adres'] = KOREKTY[ident][0]
            row['cel_po_korekcie_martwy'] = True
        if ident in NOWELIZACJE:
            act, detail = NOWELIZACJE[ident]
            row['potwierdzenie_nowela'] = {'akt': act, 'przepis': detail, 'url': 'https://eli.gov.pl/eli/' + act + '/ogl'}
        if ident == 'e0370709':
            row['uwaga_czasowa'] = 'Źródło obecne w korpusie i t.j. DU/2025/602; pobrany późniejszy PDF U ma pkt 40 uchylony. Wynik odnosi się do korpusu S006.'
        results.append(row)
    good = [p for p in results if p['werdykt_gpt'] == 'potwierdzone_bez_korekty']
    material = [p for p in good if p['werdykt_claude_s006'] == 'trafne_merytoryczne']
    pairs = {(p['zrodlo']['akt'], p['zrodlo']['adres'], p['cel']['akt'], p['cel']['adres']) for p in results}
    good_pairs = {(p['zrodlo']['akt'], p['zrodlo']['adres'], p['cel']['akt'], p['cel']['adres']) for p in good}
    summary = {'wszystkie': len(results), 'potwierdzone_bez_korekty': len(good),
               'wymaga_korekty_adresu': 7, 'falszywe_alarmy': 63,
               'trafnosc_adresow_procent': len(good) / len(results) * 100,
               'trafnosc_po_korektach_procent': (len(good) + 7) / len(results) * 100,
               'potwierdzone_w_kategorii_merytorycznej_s006': len(material),
               'ustawy_kategorii_merytorycznej': len({p['zrodlo']['akt'] for p in material}),
               'potwierdzone_w_kategorii_bez_skutku_s006': len(good) - len(material),
               'ustawy_z_potwierdzonymi': len({p['zrodlo']['akt'] for p in good}),
               'unikalne_pary': len(pairs), 'potwierdzone_unikalne_pary': len(good_pairs),
               'trafnosc_unikalnych_par_procent': len(good_pairs) / len(pairs) * 100,
               'sprawdzone_nowele_dla_pozycji': len(NOWELIZACJE),
               'kontrola_cytatow': {k: dict(v) for k, v in quote_counts.items()}}
    assert (len(good), len(material), len(pairs), len(good_pairs)) == (515, 208, 575, 506)
    files = [source, WYNIKI / 'martwe-odeslania.json', REPO / 'dane/indeks.csv']
    files += [REPO / index[a]['plik'] for a in sorted(acts)]
    inputs = [{'plik': str(p.relative_to(REPO)), 'sha256': sha(p)} for p in files]
    sources = []
    for path in sorted((args.cache / 'pdf').glob('DU_*_*.pdf')):
        parts = path.stem.split('_')
        if len(parts) != 4:
            continue
        act, kind = '/'.join(parts[:3]), parts[3]
        with path.open('rb') as handle:
            if handle.read(4) != b'%PDF':
                continue
        if kind == 'U':
            url = index[act]['zrodlo_pdf']
        else:
            meta = json.loads((args.cache / 'meta' / ('_'.join(parts[:3]) + '.json')).read_text())
            filename = next(t['fileName'] for t in meta['texts'] if t['type'] == 'O')
            url = API + act + '/text/O/' + filename
        sources.append({'act': act, 'kind': kind, 'url': url, 'sha256': sha(path), 'bytes': path.stat().st_size})
    for path in sorted((args.cache / 'html').glob('DU_*.html')):
        act = path.stem.replace('_', '/')
        sources.append({'act': act, 'kind': 'H', 'url': API + act + '/text.html',
                        'sha256': sha(path), 'bytes': path.stat().st_size})
    # U jest rolą pliku w cache (PDF wskazany w indeksie). Sam zasób może
    # być typu T albo O; dwa akty mogą wskazywać ten sam opublikowany PDF.
    unique_sources = {}
    for item in sources:
        role = item['kind']
        actual = re.search(r'/text/([OUT])/', item['url'])
        item['kind'] = actual[1] if actual else 'H'
        item['role_cache'] = [role]
        item['powiazane_akty'] = [item['act']]
        if item['url'] in unique_sources:
            previous = unique_sources[item['url']]
            assert previous['sha256'] == item['sha256']
            previous['role_cache'] = sorted(set(previous['role_cache'] + [role]))
            previous['powiazane_akty'] = sorted(set(previous['powiazane_akty'] + [item['act']]))
        else:
            unique_sources[item['url']] = item
    sources = list(unique_sources.values())
    result = {'specyfikacja': 'S007', 'data_weryfikacji': '2026-12-10',
              'weryfikator': 'GPT / Codex', 'przedmiot': 'Adresy wskazań w zamrożonym korpusie S006; bez opinii prawnej o potrzebie nowelizacji.',
              'metoda': 'Własny lokalizator tekstu + przegląd kontekstu. O: PDF tekstu jednolitego; U: rola cache oznaczająca PDF wskazany w indeksie (rzeczywisty typ O/U/T i URL zapisane w źródłach); H: HTML ELI w brzmieniu pierwotnym, bez wnioskowania o późniejszych uchyleniach.',
              'podsumowanie': summary, 'wejscia': inputs, 'zrodla_pobrane': sources, 'pozycje': results}
    if args.zapisz:
        out = WYNIKI / 's007' / 'audyt-gpt.json'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, ensure_ascii=False, indent=1) + '\n')
        print(out.relative_to(REPO))
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
