#!/usr/bin/env python3
"""Läs mer efteråt: berättelse, källor, karta och besökstips för varje plats i ett spår.

    python3 scripts/lasmer.py

Läser assets/lasmer/<slug>.txt och skriver <slug>/las-mer.html och <slug>/read-more.html. Platsernas namn, bilder och karta kommer ur spårets paket.
Ett nytt spår: skriv en textfil (samma form som nackasparet.txt, minst en källa per plats) och lägg till spåret i assets/spar/motor/lasmer.js.
Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import html, json, pathlib, re, sys, urllib.parse
ROT = pathlib.Path(__file__).resolve().parent.parent; e = html.escape
T = {
 'sv': dict(fil='las-mer', annan='read-more', byt='In English', titel='Läs mer om {n}', ing='Berättelserna bakom de tio platserna, med källor och tips för den som vill dit.', varning='Här står alla svar. Har du inte spelat än?', spela='Spela {n} först', plats='På plats', platsinfo='Åker du dit på riktigt får du en bonusfråga och en guldstämpel i resepasset. Tryck på Jag är på plats när du är framme. Din position stannar i telefonen.', besok='Åk dit', karta='Visa på kartan', kallor='Källor', kartrubrik='Kartan', hem='Alla spår', hemlank='https://sverigesparet.com/',
   fot='Direction, Ideas, text and design by MS, editing and generation by AI · bilderna är AI-genererade och visar inte platserna som de ser ut', koll='Källorna lästes i december 2026. Kontrollera alltid öppettider innan du åker.'),
 'en': dict(fil='read-more', annan='las-mer', byt='På svenska', titel='Read more about {n}', ing='The stories behind the ten places, with sources and tips for those who want to go.', varning='All the answers are here. Have you not played yet?', spela='Play {n} first', plats='On the spot', platsinfo='If you go there for real, you get a bonus question and a gold stamp in your passport. Press I am here when you have arrived. Your location stays in your phone.', besok='Go there', karta='Show on the map', kallor='Sources', kartrubrik='The map', hem='All trails', hemlank='https://sverigesparet.com/en',
   fot='Direction, Ideas, text and design by MS, editing and generation by AI · the images are AI-generated and do not show the places as they look', koll='The sources were read in December 2026. Always check opening hours before you go.'),
}
PAPLATS = json.loads((ROT / 'assets/lasmer/paplats.json').read_text(encoding='utf-8'))
def delar(f): s = f.read_text(encoding='utf-8'); return json.JSONDecoder().raw_decode(s[s.index('['):])[0]
def las(f):
    ut, nu = {}, None
    for i, r in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
        if not r.strip() or r.startswith('#'): continue
        if r.startswith('== '): nu = ut[r[3:].strip()] = {k: [] for k in ('SV', 'EN', 'BSV', 'BEN', 'OSM', 'K')}; continue
        k, x = r.split(': ', 1); nu[k].append(x.strip())
    for i, d in ut.items():
        assert len(d['SV']) == len(d['EN']) and d['SV'] and len(d['BSV']) == len(d['BEN']) == len(d['OSM']) == 1 and d['K'], (f.name, i)
        assert all(re.fullmatch(r'.+ \| https://\S+', k) for k in d['K']), (f.name, i)
    return ut
def sida(slug, l, data):
    t = T[l]; A = ROT / 'assets' / slug; P = json.loads((A / 'paket.json').read_text(encoding='utf-8')); n = P['andra']['namn'] if l == 'en' and P.get('andra') else P['namn']; v = P['v']
    f = A / ('innehall.en.js' if l == 'en' else 'innehall.js'); D = delar(f if f.exists() else A / 'innehall.js'); q = '?sprak=' + l
    assert [d['id'] for d in D[:10]] == list(data), slug
    K = (A / 'karta.js').read_text(encoding='utf-8'); K = json.loads(K[K.index('{', K.index('_KARTA')):K.rindex('}') + 1])
    punkter = ''.join('<a href="#%s" style="left:%s%%;top:%s%%" aria-label="%s">%d</a>' % (d['id'], p[0], p[1], e(d['plats']), i) for i, (d, p) in enumerate(zip(D, K['punkter']), 1))
    ut = ''
    for i, d in enumerate(D[:10], 1):
        x = data[d['id']]; L = l.upper()
        ut += f'''  <article class="lasplats" id="{d['id']}">
    <img src="/assets/{slug}/bild/{d['id']}-a.jpg?v={v}" width="1600" height="900" alt="" loading="lazy">
    <div><h2><span>{i}</span> {e(d['plats'])}</h2>
{''.join('    <p>%s</p>' % e(s) + chr(10) for s in x[L])}    <h3>{t['besok']}</h3>
    <p>{e(x['B' + L][0])} <a href="https://www.openstreetmap.org/search?query={urllib.parse.quote(x['OSM'][0])}" target="_blank" rel="noopener">{t['karta']}</a></p>
    <h3>{t['kallor']}</h3>
    <ul>{''.join('<li><a href="%s" target="_blank" rel="noopener" lang="sv">%s</a></li>' % (e(u), e(k)) for k, u in (z.split(' | ') for z in x['K']))}</ul>
    <div class="paplats" data-paplats="{d['id']}"><h3>{t['plats']}</h3></div></div>
  </article>
'''
    return f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#183229">
<title>{e(t['titel'].format(n=n))}</title>
<meta name="description" content="{e(t['ing'])}">
<link rel="alternate" hreflang="{'en' if l == 'sv' else 'sv'}" href="/{slug}/{t['annan']}">
<link rel="icon" href="/assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/julklapp/julklapp.css?v=1">
<link rel="stylesheet" href="/assets/startsidor/start.css?v=10">
<link rel="stylesheet" href="/assets/lasmer/lasmer.css?v=2">
</head>
<body>
<main class="start lasmer">
  <header>
    <nav class="sprak"><a href="{t['hemlank']}">{t['hem']}</a> <a href="/{slug}/{t['annan']}" lang="{'en' if l == 'sv' else 'sv'}">{t['byt']}</a></nav>
    <p class="mono kicker">{e(n)}</p>
    <h1>{e(t['titel'].format(n=n))}</h1>
    <p class="ingress">{t['ing']}</p>
    <p class="lasvarning">{t['varning']} <a href="/{slug}{q}">{e(t['spela'].format(n=n))}</a></p>
    <p class="guldinfo">★ {t['platsinfo']}</p>
    <p id="guldrad" hidden></p>
  </header>
  <section class="laskarta" aria-label="{t['kartrubrik']}"><div style="aspect-ratio:{K['forhallande']}"><img src="/assets/{slug}/bild/{K['bild']}.jpg?v={v}" alt="">{punkter}</div>
    <p class="not">Stamen Design, CC BY 4.0 · data © OpenStreetMap</p></section>
{ut}  <footer><p class="not">{t['koll']}</p><p class="not">{t['fot']}</p></footer>
</main>
<script type="application/json" id="paplats">{json.dumps(dict(slug=slug, platser={i: dict(lat=p[0], lon=p[1], r=p[2], q=p[3 if l == 'sv' else 4], svar=p[5], ratt=p[6]) for i, p in PAPLATS[slug].items()}), ensure_ascii=False).replace('<', chr(92) + 'u003c')}</script>
<script src="/assets/spar/motor/pass.js?v=13"></script>
<script src="/assets/spar/motor/ratt.js?v=8"></script>
<script src="/assets/lasmer/paplats.js?v=1"></script>
</body>
</html>
'''
motor = (ROT / 'assets/spar/motor/lasmer.js').read_text(encoding='utf-8')
for f in sorted((ROT / 'assets/lasmer').glob('*.txt')):
    d = las(f); assert list(PAPLATS[f.stem]) == list(d), f.stem; assert "'%s'" % f.stem in motor, 'lägg till %s i assets/spar/motor/lasmer.js' % f.stem
    for l in T: (ROT / f.stem / (T[l]['fil'] + '.html')).write_text(sida(f.stem, l, d), encoding='utf-8')
    print(f.stem, len(d), 'platser,', sum(len(x['K']) for x in d.values()), 'källor')
