#!/usr/bin/env python3
"""De engelska spåren (/<stad>-trail): ett bibliotek som varje stads innehall.py anropar.

    python3 assets/chicago-trail/innehall.py            skriver innehall.js, koden (ur scripts/trail/mall) och LOGG.md
    python3 assets/chicago-trail/innehall.py tal.json   skriver dessutom röstmanuset dit

Stadens fil har META (slug, stad, tagline, blurb, delningsbild) och DELAR (tio platser). En del kan ha vyer = {10: motiv, 8: …, 6: …, 4: …}:
egna akvareller av platsen till ledtrådarna (<id>-10-a.jpg …) i stället för den delade bildbanken. Texten på skärmen har siffror,
uppläsningen får dem i ord av tala() nedan; ange en egen uppläsningstext (t) där det inte räcker.
Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import json, pathlib, re, sys, unicodedata

ROT = pathlib.Path(__file__).resolve().parent.parent.parent
MALL = pathlib.Path(__file__).resolve().parent / 'mall'

ETT = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TIO = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
ORDN = {'one': 'first', 'two': 'second', 'three': 'third', 'five': 'fifth', 'eight': 'eighth', 'nine': 'ninth', 'twelve': 'twelfth'}

def under100(n): return ETT[n] if n < 20 else TIO[n // 10] + ('-' + ETT[n % 10] if n % 10 else '')
def heltal(n):
    if n < 100: return under100(n)
    if n < 1000: return ETT[n // 100] + ' hundred' + (' ' + under100(n % 100) if n % 100 else '')
    for varde, namn in ((10**9, 'billion'), (10**6, 'million'), (1000, 'thousand')):
        if n >= varde: return heltal(n // varde) + ' ' + namn + (' ' + heltal(n % varde) if n % varde else '')
def artal(n):
    a, b = divmod(n, 100)
    if n % 1000 == 0: return heltal(n)
    if 2000 < n < 2010: return 'two thousand ' + ETT[b]
    if b == 0: return under100(a) + ' hundred'
    return under100(a) + (' oh ' + ETT[b] if b < 10 else ' ' + under100(b))
def ordning(s):
    huvud, _, sist = s.rpartition('-') if '-' in s.split(' ')[-1] else s.rpartition(' ')
    skilje = s[len(huvud):len(s) - len(sist)]
    o = ORDN.get(sist) or (sist[:-1] + 'ieth' if sist.endswith('y') else sist + 'th')
    return huvud + skilje + o
def tiotal(n):   # 1890s -> eighteen nineties, 1900s -> nineteen hundreds
    a, b = divmod(n, 100)
    if b == 0: return under100(a) + ' hundreds'
    return (under100(a) + ' ' if a else '') + TIO[b // 10][:-1] + 'ies'

def tala(s):
    """Skärmtext -> uppläsningstext: tal och årtal i ord."""
    s = s.replace('–', ' to ').replace('&', ' and ')
    s = re.sub(r'\$(\d[\d,]*)(?:\.(\d+))? (million|billion)', lambda m: heltal(int(m[1].replace(',', ''))) + (' point ' + ' '.join(ETT[int(c)] for c in m[2]) if m[2] else '') + ' ' + m[3] + ' dollars', s)
    s = re.sub(r'\$(\d[\d,]*)', lambda m: heltal(int(m[1].replace(',', ''))) + (' dollar' if m[1] == '1' else ' dollars'), s)
    s = re.sub(r'\b(\d{3,4})s\b', lambda m: tiotal(int(m[1])), s)
    s = re.sub(r"\b'?(\d0)s\b", lambda m: TIO[int(m[1]) // 10][:-1] + 'ies', s)
    s = re.sub(r'\b(January|February|March|April|May|June|July|August|September|October|November|December) (\d{1,2})\b(?!,?\d)', lambda m: m[1] + ' ' + ordning(heltal(int(m[2]))), s)
    s = re.sub(r'\b(\d[\d,]*)(st|nd|rd|th)\b', lambda m: ordning(heltal(int(m[1].replace(',', '')))), s)
    s = re.sub(r'\b(\d{1,3}(?:,\d{3})+)\b', lambda m: heltal(int(m[1].replace(',', ''))), s)
    s = re.sub(r'\b(\d+)\.(\d+)\b', lambda m: heltal(int(m[1])) + ' point ' + ' '.join(ETT[int(c)] for c in m[2]), s)
    s = re.sub(r'\b(1[0-9]{3}|20[0-9]{2})\b', lambda m: artal(int(m[1])), s)
    s = re.sub(r'\b(\d+)\b', lambda m: heltal(int(m[1])), s)
    s = s.replace('%', ' percent')
    return re.sub(r'  +', ' ', s).strip()

def norm(s):
    s = unicodedata.normalize('NFD', str(s).lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()

ORD = 'one two three four five six seven eight nine ten'.split()
POANG = {10: 'Ten', 8: 'Eight', 6: 'Six', 4: 'Four', 2: 'Two'}

def kontroll(DELAR):
    fel = []
    assert len(DELAR) == 10, 'tio delar'
    for d in DELAR:
        assert [p for p, *_ in d['steg']] == [10, 8, 6, 4, 2] and len(d['fragor']) == 3, d['id']
        if not re.search(d['ratt'], norm(d['plats'])): fel.append('%s: platsen matchar inte sitt eget mönster' % d['id'])
        for alt in d.get('aven', []):
            if not re.search(d['ratt'], norm(alt)): fel.append('%s: "%s" matchar inte mönstret' % (d['id'], alt))
        for e in DELAR:
            if e is not d and re.search(d['ratt'], norm(e['plats'])): fel.append('%s: mönstret matchar även %s' % (d['id'], e['plats']))
        ledtradar = ' '.join(norm(s) for _, s, _ in d['steg'])
        for namn in [d['plats']] + d.get('forbjudna', []):
            if norm(namn) in ledtradar: fel.append('%s: "%s" står i ledtrådarna' % (d['id'], namn))
        if re.search(d['ratt'], ledtradar): fel.append('%s: mönstret träffar i de egna ledtrådarna' % d['id'])
        for q, facit, ratt, _ in d['fragor']:
            if not re.search(ratt, norm(facit)): fel.append('%s: facit "%s" matchar inte sitt mönster' % (d['id'], facit))
            if norm(facit) and norm(facit) in ledtradar and len(norm(facit)) > 3: fel.append('%s: facit "%s" står i ledtrådarna' % (d['id'], facit))
            for e in DELAR:
                if re.search(ratt, norm(e['plats'])): fel.append('%s: frågemönstret %s matchar platsnamnet %s' % (d['id'], ratt, e['plats']))
    return fel

def bygg(META, DELAR, argv=()):
    slug, stad = META['slug'], META['stad']
    namn = 'The %s Trail' % stad
    pfx = re.sub(r'[^A-Z]', '', stad.upper()); camel = re.sub(r'[^A-Za-z]', '', stad.title())
    fel = kontroll(DELAR)
    for f in fel: print('FEL', f)
    tal, js = {}, []
    tal['intro'] = ('Welcome to %s. Ten journeys through %s, %s. ' % (namn, META.get('trakt', stad), META['franTill'])
                    + 'Every part begins with the question: where are we going? Answer early for high points: ten, eight, six, four or two. Changing your answer costs one point. '
                    'Then come three questions about the place. You then have sixty seconds, and every correct answer gives one point.')
    tal['valkommen'] = ('Welcome to %s. Show this screen on a TV or a big screen, for example by sharing the screen from your computer or phone. ' % namn
                        + 'Each player joins on their own phone: scan the code on the screen, or type in the address and the game code. When everyone is in, press start.')
    tal['slut'] = 'That was the last journey. Here are the final standings. Thank you for travelling with us on %s.' % namn
    for i, d in enumerate(DELAR):
        n = i + 1; steg = {}
        for p, s, t in d['steg']:
            steg[p] = s
            pre = ('Part %s. Where are we going? ' % ORD[i]) if p == 10 else ''
            tal['d%d_%d' % (n, p)] = pre + POANG[p] + ' points. ' + (t or tala(s))
        pt = d.get('platstal') or tala(d['plats'])
        tal['d%d_plats' % n] = 'The correct answer is %s.' % pt
        ft = d.get('fragetal', [None, None, None])
        tal['d%d_fragor' % n] = 'Three questions about %s. ' % pt + ' '.join('Question %s. %s' % (b, ft[k] or tala(f[0])) for k, (b, f) in enumerate(zip('ABC', d['fragor']))) + ' You have sixty seconds.'
        tal['d%d_facit' % n] = 'The correct answers. ' + ' '.join('%s: %s.' % (b, (f[3] or tala(f[1])).rstrip('.')) for b, f in zip('ABC', d['fragor']))
        js.append(dict(id=d['id'], plats=d['plats'], ratt=d['ratt'], steg=steg, fragor=[dict(q=f[0], facit=f[1], ratt=f[2]) for f in d['fragor']], **({'vyer': 1} if d.get('vyer') else {})))
    kvar = [k for k, v in tal.items() if re.search(r'\d', v)]
    if kvar: print('FEL siffror kvar i uppläsningen:', kvar)
    A = ROT / 'assets' / slug; (A / 'bild').mkdir(parents=True, exist_ok=True); (A / 'ljud').mkdir(exist_ok=True); (ROT / slug).mkdir(exist_ok=True)
    (A / 'innehall.js').write_text('/* %s: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.%s_DELAR = ' % (namn, pfx) + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
    byt = {'@@SLUG@@': slug, '@@PFX@@': pfx, '@@CAMEL@@': camel, '@@NAMEUP@@': namn.upper(), '@@NAME@@': namn, '@@CITY@@': stad, '@@TAG@@': META['tagline'],
           '@@BLURBCAP@@': META['blurb'][0].upper() + META['blurb'][1:], '@@BLURB@@': META['blurb'], '@@IMG@@': META['delningsbild'],
           '@@VB@@': str(META.get('version', 2)), '@@VT@@': str(META.get('version', 3))}   # höj META['version'] när bilder, frågor eller kod ändras: filerna ligger kvar i webbläsaren en vecka
    def stansa(fil, mal):
        s = (MALL / fil).read_text()
        for a, b in byt.items(): s = s.replace(a, b.replace("'", "\\'") if fil.endswith('.js') and a in ('@@BLURB@@', '@@TAG@@') else b)
        assert '@@' not in s, fil; mal.write_text(s)
    stansa('index.html', ROT / slug / 'index.html'); stansa('spela.html', ROT / slug / 'spela.html')
    for f in ('tv.js', 'tv.css', 'mobil.js', 'dela.js'): stansa(f, A / f)
    logg = ['# Image log, %s' % namn, '',
            'Place images made in ChatGPT, cropped to 1600 × 900 JPEG. `-a` is a watercolour, `-f` a photographic image. A motif that begins with the name of the place and says "painted from photographs" or "made from photographs" was written from, and the finished image compared with, photographs of the real place (Wikipedia and Wikimedia Commons); the others are illustrations from a written description and have not been compared with photographs.', '',
            'Style block `-a`: Loose, luminous watercolour painting on textured paper, wet-on-wet washes, soft edges, muted palette of forest green, moss, warm copper and cream. Motif: … No people, no text, no signature. Wide landscape format 16:9.', '',
            'Style block `-f`: Photorealistic photograph, natural light, documentary style. Motif: … No people, no text. Wide landscape format 16:9.', '',
            '| File | Motif in the prompt |', '|---|---|']
    for d in DELAR:
        logg += ['| %s-a | %s |' % (d['id'], d['bild'][0]), '| %s-f | %s |' % (d['id'], d['bild'][1])]
        logg += ['| %s-%s-a (shown with the %s-point clue) | %s |' % (d['id'], p, p, t) for p, t in d.get('vyer', {}).items()]
    logg += ['', '## Sources', ''] + ['- %s: %s' % (d['plats'], d.get('kallor', '')) for d in DELAR]
    ref = [(d['plats'], d['referens']) for d in DELAR if d.get('referens')]
    if ref: logg += ['', '## Reference photographs (Wikimedia Commons)', ''] + ['- %s: %s' % r for r in ref]
    logg += ['', '## Map', '', 'Coordinates from OpenStreetMap (Nominatim) unless noted:', ''] + ['- %s: %s' % (d['plats'], d.get('punkt', '')) for d in DELAR]
    (A / 'bild' / 'LOGG.md').write_text('\n'.join(logg) + '\n')
    from nya_bilder import logga; logga(slug)   # omgjorda bilder med egna motiv och förlagor
    if argv:
        json.dump(tal, open(argv[0], 'w'), ensure_ascii=False, indent=1)
        json.dump(META, open(pathlib.Path(argv[0]).parent / 'meta.json', 'w'), ensure_ascii=False)
    print(slug, len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken,', len(fel), 'fel')
    return tal

if __name__ == '__main__':
    for prov in ['Built in 1871, on 5th Avenue; 110,000 seats, 1.5 miles, the 1890s, 1905, 2004, 2015, the 1900s, $5 and $1.2 million, 21st, 100th, 3rd, in the 60s, 1,450 feet, 50%']:
        print(tala(prov))
