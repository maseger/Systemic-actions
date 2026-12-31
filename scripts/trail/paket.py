#!/usr/bin/env python3
"""Ett spår är ett paket: assets/<slug>/ med paket.json (namn, texter, version), innehall.js, sek.js, karta.js, ljud/ och bild/.
Själva spelet är en enda motor för alla spår, assets/spar/motor/. Det här skriptet skriver de två tunna sidorna ur paket.json.

    python3 scripts/trail/paket.py <slug>          skriver <slug>/index.html och <slug>/spela.html
    python3 scripts/trail/paket.py <slug> hoj      höjer dessutom versionen, så att nya frågor, ljud eller bilder syns direkt
    python3 scripts/trail/paket.py alla

Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import html, json, pathlib, re, sys
ROT = pathlib.Path(__file__).resolve().parent.parent.parent
TEMAN = {None: '#183229', 'nyar': '#12264A'}   # sidans bakgrund innan spelet har laddats; färgerna i övrigt i assets/spar/motor/tema.css
GAMLA = ('tv.js', 'tv.css', 'mobil.js', 'dela.js')   # före den gemensamma motorn hade varje spår egna kopior

def las(slug):
    p = ROT / 'assets' / slug / 'paket.json'; return json.loads(p.read_text()) if p.exists() else {}
def spara(P, hoj=False):
    if hoj: P['v'] = P.get('v', 0) + 1
    (ROT / 'assets' / P['slug'] / 'paket.json').write_text(json.dumps(P, ensure_ascii=False, indent=1) + '\n'); sidor(P)

def sidor(P):
    sv = P['sprak'] == 'sv'; e = html.escape; slug = P['slug']; A = ROT / 'assets' / slug; (ROT / slug).mkdir(exist_ok=True)
    for f in GAMLA: (A / f).unlink(missing_ok=True)
    def paket(mobil):
        nycklar = ['slug', 'sprak', 'pfx', 'namn', 'tag', 'resa', 'quiztext', 'kicker', 'bild', 'omg', 'bonus', 'tema', 'omrade', 'v']
        d = {k: P[k] for k in nycklar if k in P}
        if mobil: d['mobil'] = 1
        elif P.get('tal'): d['tal'] = P['tal']   # textning av inledning och avslut (las.js)
        if P.get('andra'): d['andra'] = {k: x for k, x in P['andra'].items() if not (mobil and k == 'tal')}   # det andra språket, skrivet av sprak.py
        return json.dumps(d, ensure_ascii=False).replace('<', '\\u003c')
    slut = lambda mobil: '''</head>
<body>
<noscript>%s</noscript>
<script>
window.SPAR = %s;
(function ladda(n) { var s = document.createElement('script'); s.src = '/assets/spar/motor/start.js' + (n ? '?r=' + n : ''); s.onerror = function () { s.remove(); if (n < 4) setTimeout(function () { ladda(n + 1); }, 1200 * (n + 1)); else document.body.textContent = '%s'; }; document.head.appendChild(s); })(0);
</script>
</body>
</html>
''' % (('Spelet behöver JavaScript.', paket(mobil), 'Sidan laddades inte. Ladda om den.') if sv else ('The game needs JavaScript.', paket(mobil), 'This page did not load. Please reload it.'))
    topp = '''<!doctype html>
<html lang="%s" style="background:%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="%s">
''' % (P['sprak'], TEMAN[P.get('tema')], TEMAN[P.get('tema')])
    bild = '/assets/%s/bild/%s-f.jpg%s' % (slug, P.get('ogbild', P['bild']), '?v=%d' % P['ogv'] if P.get('ogv') else '')
    (ROT / slug / 'index.html').write_text(topp + '''<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="{n}">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<title>{n}</title>
<meta property="og:title" content="{n}">
<meta property="og:description" content="{b}">
<meta property="og:image" content="https://systemicactions.com{i}">
<meta property="og:url" content="https://systemicactions.com/{s}">
<meta property="og:type" content="website">
<link rel="icon" href="/assets/img/apple-touch-icon.png">
'''.format(n=e(P['namn']), b=e(P['beskrivning'], quote=True).replace('&#x27;', "'"), i=bild, s=slug) + slut(False))
    (ROT / slug / 'spela.html').write_text(topp + '''<title>%s · %s</title>
<link rel="icon" href="/assets/img/apple-touch-icon.png">
''' % (e(P['namn']), 'spela' if sv else 'play') + slut(True))

def textning(tal):
    """Det rösten säger men som annars inte står på skärmen: inledning, lobbyns introduktion och avslut. Visas av motorns las.js."""
    ut = {k: re.sub(r'\bteve\b', 'tv', re.sub(r'\bteven\b', 'tv:n', tal[k])) for k in ('intro', 'valkommen', 'slut') if tal.get(k)}
    return ut

def bygg_paket(P, innehall):
    """Anropas av bygg.py och bygg_sv.py: skriver innehall.js och paketet, och höjer versionen om något har ändrats."""
    gammal = las(P['slug']); f = ROT / 'assets' / P['slug'] / 'innehall.js'
    andrat = not f.exists() or f.read_text() != innehall or any(gammal.get(k) != x for k, x in P.items())
    f.write_text(innehall); spara({**gammal, **P, 'v': gammal.get('v', 0)}, hoj=andrat)

if __name__ == '__main__':
    slugs = sorted(p.parent.name for p in (ROT / 'assets').glob('*/paket.json')) if sys.argv[1] == 'alla' else [sys.argv[1]]
    for s in slugs: spara(las(s), 'hoj' in sys.argv[2:])
    print(len(slugs), 'paket')
