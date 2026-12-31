#!/usr/bin/env python3
"""Temaresor: tio platser ur olika spår blir en egen resa (slott, kyrkor, bruk, natur, forntid). Samma motor, inga nya bilder eller ljud.

    python3 scripts/tema.py        skriver alla teman i assets/tema/teman.json

Ett tema är ett tunt paket: ledtrådar och frågor kopieras ur spårens innehall.js (och .en.js), bilderna pekas ut i spårens egna mappar och ljudklippen
hämtas därifrån av SparTema i sek.js. KÖR OM när ett spår som ingår har ändrats; versionen höjs då av sig själv. Kör sedan scripts/startsidor.py.
Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import hashlib, json, math, pathlib, re, sys, unicodedata
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'trail'))
from sverigekarta import KARTOR, proc, xy
import paket
ROT = pathlib.Path(__file__).resolve().parent.parent; UT = ROT / 'assets/startsidor'
js = lambda x: json.dumps(x, ensure_ascii=False)
def delar(slug, l):
    t = (ROT / 'assets' / slug / ('innehall.js' if l == 'sv' else 'innehall.en.js')).read_text(encoding='utf-8'); return json.JSONDecoder().raw_decode(t[t.index('['):])[0]
def sek(slug): t = (ROT / 'assets' / slug / 'sek.js').read_text(encoding='utf-8'); return json.loads(re.search(r'= (\{.*\});', t, re.S)[1])
def norm(s): return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not '\u0300' <= c <= '\u036f')).strip()
# Kartan: södra Sverige ur Sverigekartan på startsidan
V, SY, O, N = 10.75, 55.2, 21.0, 63.35
def karta():
    im = Image.open(UT / 'karta-sverige.jpg').convert('RGB'); (a, b), (c, d) = proc('sverige', N, V), proc('sverige', SY, O)
    im = im.crop((round(a / 100 * im.width), round(b / 100 * im.height), round(c / 100 * im.width), round(d / 100 * im.height))); im = im.resize((1100, round(1100 * im.height / im.width)), Image.LANCZOS); im.save(ROT / 'assets/tema/karta.jpg', quality=80, progressive=True); return im.width / im.height
F = karta()
def punkter(P):   # procent av kartan; tätt liggande skjuts isär så att siffrorna går att läsa
    (x0, y0), (x1, y1) = xy(N, V), xy(SY, O); p = [[100 * (xy(a, b)[0] - x0) / (x1 - x0), 100 * (xy(a, b)[1] - y0) / (y1 - y0)] for a, b in P]
    for _ in range(600):
        lugnt = True
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                dx, dy = p[j][0] - p[i][0], (p[j][1] - p[i][1]) / F; d = math.hypot(dx, dy) or .01
                if d < 9.0: q = (9.0 - d) / 2 / d + .005; lugnt = False; p[i][0] -= dx * q; p[i][1] -= dy * q * F; p[j][0] += dx * q; p[j][1] += dy * q * F
        if lugnt: break
    assert all(2 < v < 98 for q in p for v in q); return [[round(a, 2), round(b, 2)] for a, b in p]
T = json.loads((ROT / 'assets/tema/teman.json').read_text(encoding='utf-8'))
for slug, t in T.items():
    if slug == 'om': continue
    A = ROT / 'assets' / slug; A.mkdir(exist_ok=True); ut = {'sv': [], 'en': []}; S = {'intro': 3, 'slut': 3}
    for n, (s, d, *_) in enumerate(t['platser'], 1):
        for l in ut:
            x = dict(delar(s, l)[d - 1]); x['fragor'] = [dict(f, facit=re.sub(r'\s*\|\s*$', '', f['facit'])) for f in x['fragor']]
            x['ratt'] = t['ratt'].get('%s %d' % (s, d), x['ratt']); x['id'] = '../../%s/bild/%s' % (s, x['id']); assert (A / 'bild' / (x['id'] + '-a.jpg')).resolve() and (ROT / 'assets' / s / 'bild' / (x['id'].split('/')[-1] + '-f.jpg')).exists(); ut[l].append(x)
        k = sek(s); S.update({'d%d_%s' % (n, y): k['d%d_%s' % (d, y)] for y in (10, 8, 6, 4, 2, 'plats', 'fragor', 'facit')})
        assert all((ROT / 'assets' / s / 'ljud' / ('d%d_%s.mp3' % (d, y))).exists() for y in (10, 8, 6, 4, 2, 'plats', 'fragor', 'facit')), (slug, s, d)
    for l in ut:   # rätt svar ska bara passa sin egen plats
        for a in ut[l]:
            for b in ut[l]: assert bool(re.search(a['ratt'], norm(b['plats']))) == (a is b), (slug, l, a['plats'], b['plats'])
        (A / ('innehall.js' if l == 'sv' else 'innehall.en.js')).write_text('/* %s: skapad av scripts/tema.py ur assets/tema/teman.json. */\nwindow.%s_DELAR = %s;\n' % (t[l][0], t['pfx'], json.dumps(ut[l], ensure_ascii=False, indent=1)), encoding='utf-8')
    (A / 'sek.js').write_text('/* %s: klippens längd, och var de finns (skapad av scripts/tema.py). */\nwindow.%s_SEK = %s;\nwindow.SparTema = (function () {\n  var D = %s, lyssna = document.getElementById(\'lyssna\'); if (lyssna) lyssna.style.display = \'none\';   // temat har ingen egen inspelad introduktion\n'
        '  return { las: \'/assets/%s/ljud/d%d_plats.mp3\', ljud: function (n) { var m = /^d(\\d+)_(.+)$/.exec(n), d = m && D[m[1] - 1]; return d ? \'/assets/\' + d[0] + \'/ljud/d\' + d[1] + \'_\' + m[2] + \'.mp3\' : \'\'; } };\n})();\n' % (t['sv'][0], t['pfx'], js(S), js([p[:2] for p in t['platser']]), *t['platser'][0][:2]), encoding='utf-8')
    (A / 'karta.js').write_text('/* Kartan före slutställningen, över södra Sverige (skapad av scripts/tema.py). */\nwindow.%s_KARTA = %s;\n' % (t['pfx'], js(dict(bild='../../tema/karta', forhallande=round(F, 4), punkter=punkter([p[2:] for p in t['platser']])))), encoding='utf-8')
    s, d, *_ = t['platser'][t['omslag']]; oid = delar(s, 'sv')[d - 1]['id']; bild = '../../%s/bild/%s' % (s, oid)
    Image.open(ROT / 'assets' / s / 'bild' / (oid + '-a.jpg')).convert('RGB').resize((640, 360), Image.LANCZOS).save(UT / (slug + '.jpg'), quality=80, progressive=True)
    def texter(l):
        n, tag, resa, om = t[l]; sv = l == 'sv'
        return dict(namn=n, tag=tag, resa=resa, omrade=om, quiztext=(n + ': en ' + resa + '. Hur många platser känner du igen?') if sv else (n + ': a ' + resa + '. How many of the places do you recognise?'), kicker=n.upper() + (' · TIO PLATSER I SVERIGE' if sv else ' · TEN PLACES IN SWEDEN'),
            tal=dict(intro=('Välkomna till %s. En %s. Varje del börjar med frågan: vart är vi på väg?' if sv else 'Welcome to %s. A %s. Every part begins with the question: where are we going?') % (n, resa), slut='Det var den sista resan. Här är slutställningen.' if sv else 'That was the last journey. Here are the final standings.'))
    P = dict(slug=slug, sprak='sv', pfx=t['pfx'], **texter('sv'), beskrivning='En ' + t['sv'][2] + '. Spela själv eller tävla i ett sällskap.', bild=bild, omg='/assets/vretasparet/bild/',
        andra=dict(sprak='en', rubrik=re.sub(r'Trail$', '<em>Trail</em>', t['en'][0]), **texter('en')))
    summa = hashlib.sha256(b''.join(f.read_bytes() for f in sorted(A.glob('*.js'))) + js([P, [json.loads((ROT / 'assets' / p[0] / 'paket.json').read_text())['v'] for p in t['platser']]]).encode()).hexdigest()[:12]
    g = paket.las(slug); P['v'] = g.get('v', 1) + (1 if g and g.get('summa') != summa else 0); P['summa'] = summa; paket.spara(P)
    h = ROT / slug / 'index.html'; h.write_text(re.sub(r'(og:image" content=")[^"]*', r'\1https://systemicactions.com/assets/%s/bild/%s-f.jpg' % (s, oid), h.read_text(encoding='utf-8')), encoding='utf-8')
    print(slug, len(ut['sv']), 'platser, version', P['v'])
