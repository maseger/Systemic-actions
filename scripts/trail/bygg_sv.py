#!/usr/bin/env python3
"""De svenska spåren (/<ort>sparet): ett bibliotek som ortens innehall.py anropar. Svensk motsvarighet till bygg.py.

    python3 assets/<ort>sparet/innehall.py            skriver innehall.js, paketet (paket.json och de två tunna sidorna), omgivningsbilderna och LOGG.md
    python3 assets/<ort>sparet/innehall.py tal.json   skriver dessutom röstmanuset och meta.json dit

Ortens fil börjar så här:
    import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts/trail'))
    from bygg_sv import bygg
    META = dict(slug='skanesparet', namn='Skånespåret', trakt='Skåne',            # "Tio resor genom <trakt>", "Hur väl kan du <kort>?"
                franTill='från Kullaberg i väster till Stenshuvud i öster',       # läses upp i introt
                blurb='genom Skåne, från Kullaberg till Stenshuvud',              # "En frågeresa i tio delar <blurb>."
                tagline='Skåne, från Kullaberg till Stenshuvud', delningsbild='<id>')   # valfritt: kort, prep, pfx, kicker, slut, tema (motor/tema.css), omrade ("i trakten" på startvyn)
    DELAR = [dict(id=..., plats=..., ratt=r'mönster', steg=[(10, skärm, uppläst eller None), 8, 6, 4, 2],
                  fragor=[(fråga, facit, mönster, uppläst facit eller None)] * 3,
                  bild=(akvarellmotiv, fotomotiv), kallor='...'), ...]            # valfritt: platstal, fragetal, aven, forbjudna, punkt
    bygg(META, DELAR, sys.argv[1:])
Texten på skärmen har siffror; tala() gör dem till ord i uppläsningen. Ange egen uppläsningstext där det inte räcker.
Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import json, pathlib, re, shutil, unicodedata
from bygg import kontroll
from paket import bygg_paket, textning

ROT = pathlib.Path(__file__).resolve().parent.parent.parent
ETT = 'noll ett två tre fyra fem sex sju åtta nio tio elva tolv tretton fjorton femton sexton sjutton arton nitton'.split()
TIO = 'x x tjugo trettio fyrtio femtio sextio sjuttio åttio nittio'.split()
ORDN = dict(zip(range(1, 13), 'första andra tredje fjärde femte sjätte sjunde åttonde nionde tionde elfte tolfte'.split()))
MANAD = 'januari|februari|mars|april|maj|juni|juli|augusti|september|oktober|november|december'
KUNG = 'Karl|Carl|Gustav|Gustaf|Erik|Johan|Oscar|Kristian|Fredrik|Magnus|Adolf'
ROMER = dict(zip('I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI'.split(),
                 'förste andre tredje fjärde femte sjätte sjunde åttonde nionde tionde elfte tolfte trettonde fjortonde femtonde sextonde'.split()))
MATT = 'meter|kilometer|kilo|ton|kvadratmeter|kvadratkilometer|hektar|personer|människor|invånare|besökare|kronor|platser|män|kvinnor|hus|träd|öar|sjöar|gravar'
def under100(n): return ETT[n] if n < 20 else TIO[n // 10] + (ETT[n % 10] if n % 10 else '')
def heltal(n):
    if n < 100: return under100(n)
    if n < 1000: return ETT[n // 100] + 'hundra' + (under100(n % 100) if n % 100 else '')
    if n < 10 ** 6:
        a, b = divmod(n, 1000); return ('ettusen' if a == 1 else heltal(a) + 'tusen') + (heltal(b) if b else '')
    for varde, en, fler in ((10 ** 9, 'en miljard', ' miljarder'), (10 ** 6, 'en miljon', ' miljoner')):
        if n >= varde: a, b = divmod(n, varde); return (en if a == 1 else heltal(a) + fler) + (' ' + heltal(b) if b else '')
def artal(n):
    a, b = divmod(n, 100)
    if 1100 <= n < 2000 or 2010 <= n < 2100: return under100(a) + 'hundra' + (under100(b) if b else '')
    return heltal(n)
def ordning(n):
    if n in ORDN: return ORDN[n]
    if n < 20: return ETT[n] + 'de'
    return TIO[n // 10] + (ORDN[n % 10] if n % 10 else 'nde')
def tala(s):
    """Skärmtext -> uppläsningstext: tal, årtal, datum och kungar i ord."""
    s = re.sub(r'(?<=\d)[ \u00a0](?=\d{3}\b)', '', s)
    s = re.sub(r'(?<=\d)–(?=\d)', ' till ', s).replace('&', ' och ')
    s = re.sub(r'\b(%s) (XVI|XIV|XIII|XII|XI|XV|X|IX|VIII|VII|VI|IV|V|III|II|I)\b' % KUNG, lambda m: m[1] + ' den ' + ROMER[m[2]], s)
    s = re.sub(r'\b(\d{4})-tal(et|ets)?\b', lambda m: artal(int(m[1])) + 'tal' + (m[2] or ''), s)
    s = re.sub(r'\b(\d{2})-tal(et|ets)?\b', lambda m: under100(int(m[1])) + 'tal' + (m[2] or ''), s)
    s = re.sub(r'\b([Dd]en )?(\d{1,2}) (%s)\b' % MANAD, lambda m: (m[1] or 'den ') + ordning(int(m[2])) + ' ' + m[3], s)
    s = re.sub(r'\b(\d{1,2}):[ae]\b', lambda m: ordning(int(m[1])), s)
    s = re.sub(r'\b(\d+),(\d+)\b', lambda m: heltal(int(m[1])) + ' komma ' + ' '.join(ETT[int(c)] for c in m[2]), s)
    s = re.sub(r'\b(1[1-9]\d\d|20\d\d)\b(?! (?:%s)\b)' % MATT, lambda m: artal(int(m[1])), s)
    s = re.sub(r'\b(\d+)\b', lambda m: heltal(int(m[1])), s)
    for a, b in (('%', ' procent'), (' f.Kr.', ' före Kristus'), (' e.Kr.', ' efter Kristus'), ('t.ex.', 'till exempel'), ('bl.a.', 'bland annat')): s = s.replace(a, b)
    return re.sub(r'  +', ' ', s).strip()

ORD = 'ett två tre fyra fem sex sju åtta nio tio'.split()
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}
STIL_TEMA = {'nyar': ('forest green, moss, warm copper and cream', 'midnight blue, ice blue, silver and small touches of warm gold')}
STIL = ['Stilblock `-a`: Loose, luminous watercolour painting on textured paper, wet-on-wet washes, soft edges, muted palette of forest green, moss, warm copper and cream. Motif: … No people, no text, no signature. Wide landscape format 16:9.', '',
        'Stilblock `-f`: Photorealistic photograph, natural light, documentary style. Motif: … No people, no text. Wide landscape format 16:9.']

def bygg(META, DELAR, argv=()):
    slug, namn = META['slug'], META['namn']; assert slug.endswith('sparet') and namn.endswith('spåret'), slug
    assert re.fullmatch(r'[a-z0-9]+', slug), 'bara a-z och siffror i adressen'
    assert META['delningsbild'] in [d['id'] for d in DELAR], 'delningsbild'
    pfx = META.get('pfx') or slug[:-6].upper(); camel = pfx.title(); trakt = META['trakt']
    fel = kontroll(DELAR)
    for f in fel: print('FEL', f)
    tal, js = {}, []
    tal['intro'] = ('Välkomna till %s. Tio resor %s %s, %s. ' % (namn, META.get('prep', 'genom'), trakt, META['franTill'])
                    + 'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                    'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
    tal['valkommen'] = 'Välkomna till %s. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.' % namn
    tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på %s.%s' % (namn, META.get('slut', ''))
    for i, d in enumerate(DELAR):
        n = i + 1; steg = {}
        for p, s, t in d['steg']:
            steg[p] = s; pre = ('Del %s. Vart är vi på väg? ' % ORD[i]) if p == 10 else ''
            tal['d%d_%d' % (n, p)] = pre + POANG[p] + ' poäng. ' + (t or tala(s))
        pt = d.get('platstal') or tala(d['plats']); ft = d.get('fragetal', [None, None, None])
        tal['d%d_plats' % n] = 'Rätt svar är %s.' % pt
        tal['d%d_fragor' % n] = 'Tre frågor om %s. ' % pt + ' '.join('Fråga %s. %s' % (b, ft[k] or tala(f[0])) for k, (b, f) in enumerate(zip('ABC', d['fragor']))) + ' Ni har sextio sekunder.'
        tal['d%d_facit' % n] = 'Rätt svar. ' + ' '.join('%s: %s.' % (b, (f[3] or tala(f[1])).rstrip('.')) for b, f in zip('ABC', d['fragor']))
        js.append(dict(id=d['id'], plats=d['plats'], ratt=d['ratt'], steg=steg, fragor=[dict(q=f[0], facit=f[1], ratt=f[2]) for f in d['fragor']]))
    kvar = [k for k, v in tal.items() if re.search(r'\d', v)]
    if kvar: print('FEL siffror kvar i uppläsningen:', kvar)
    A = ROT / 'assets' / slug; (A / 'bild').mkdir(parents=True, exist_ok=True); (A / 'ljud').mkdir(exist_ok=True); (ROT / slug).mkdir(exist_ok=True)
    innehall = '/* %s: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.%s_DELAR = ' % (namn, pfx) + json.dumps(js, ensure_ascii=False, indent=1) + ';\n'
    kort = META.get('kort', trakt)
    bygg_paket(dict(slug=slug, sprak='sv', pfx=pfx, namn=namn, tag=META['tagline'], resa='frågeresa ' + META['blurb'],
                    quiztext='%s: en frågeresa i tio delar %s. Hur väl kan du %s?' % (namn, META['blurb'], kort),
                    beskrivning='En frågeresa i tio delar %s. Spela själv eller tävla i ett sällskap.' % META['blurb'],
                    kicker=META.get('kicker') or namn.upper() + ' · TIO PLATSER I TRAKTEN', bild=META['delningsbild'], tal=textning(tal), **{k: META[k] for k in ('tema', 'omrade') if META.get(k)}), innehall)
    for f in (ROT / 'assets/vretasparet/bild').glob('omg-*.jpg'):
        if not (A / 'bild' / f.name).exists(): shutil.copy(f, A / 'bild' / f.name)
    logg = ['# Bildlogg, %s' % namn, '', 'Platsbilder gjorda i ChatGPT, beskurna till 1600 × 900 JPEG. `-a` är akvarell, `-f` fotografisk bild. Motiv som säger "painted from photographs" eller "made from photographs" är skrivna efter foton av den verkliga platsen, och den färdiga bilden är jämförd med dem; övriga är illustrationer som inte har jämförts.', ''] + [x.replace(*STIL_TEMA[META['tema']]) if META.get('tema') else x for x in STIL] + ['', '| Fil | Motiv i prompten |', '|---|---|']
    for d in DELAR: logg += ['| %s-a | %s |' % (d['id'], d['bild'][0]), '| %s-f | %s |' % (d['id'], d['bild'][1])]
    logg += ['', '## Källor', ''] + ['- %s: %s' % (d['plats'], d.get('kallor', '')) for d in DELAR]
    logg += ['', '## Karta', '', 'Koordinater från OpenStreetMap (Nominatim) om inget annat sägs.', ''] + ['- %s: %s' % (d['plats'], d['punkt']) for d in DELAR if d.get('punkt')]
    (A / 'bild' / 'LOGG.md').write_text('\n'.join(logg).rstrip() + '\n')
    from nya_bilder import logga; logga(slug)   # omgjorda bilder med egna motiv och förlagor
    if argv:
        json.dump(tal, open(argv[0], 'w'), ensure_ascii=False, indent=1)
        json.dump(dict(META, stad=namn[:-6], pfx=pfx, sprak='sv'), open(pathlib.Path(argv[0]).parent / 'meta.json', 'w'), ensure_ascii=False)
    print(slug, len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken,', len(fel), 'fel')
    return tal

if __name__ == '__main__':
    print(tala('Byggd 1634 och 1871, på 1880-talet, den 9 juni 1827, 2004, 2015, 33 000 gravar, 1,5 kilometer, Karl XII, Gustav IV Adolf, 1200 meter, 20:e, 2000, 50%, 1600–1700, i 12 år, 1 250 000, 21 maj'))
