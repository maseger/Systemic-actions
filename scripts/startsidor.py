#!/usr/bin/env python3
"""Startsidorna för sverigesparet.com (/sverigesparet) och trailofplaces.com (/trailofplaces).

    python3 scripts/startsidor.py

Läser titel, bild och beskrivning ur varje spårs egen index.html, gör små omslagsbilder i assets/startsidor/ och skriver
de två sidorna samt domänernas omdirigeringar i vercel.json. Kör om när ett nytt spår läggs till.
Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import glob, html, json, pathlib, re
from PIL import Image
ROT = pathlib.Path(__file__).resolve().parent.parent
UT = ROT / 'assets/startsidor'; UT.mkdir(parents=True, exist_ok=True)
SAJT = {'sv': 'sverigesparet.com', 'en': 'trailofplaces.com'}
KORT = {'gotlandssparet': 'gotland', 'norrmalmssparet': 'norrmalm', 'ostermalmssparet': 'ostermalm', 'siljanssparet': 'siljan',
        'danderydssparet': 'danderyd', 'adalssparet': 'adalen', 'saterhedemorasparet': 'sater-hedemora', 'sodersparet': 'soder'}
T = {
 'sv': dict(lang='sv', sida='sverigesparet', titel='Sverigespåret', h1='Sverige<em>spåret</em>', kicker='{n} frågeresor · gratis i webbläsaren',
    ingress='Hur väl kan du din trakt? Varje spår går till tio platser. Fem ledtrådar tar dig dit, och sedan kommer tre frågor om platsen.',
    beskr='Frågeresor genom {n} trakter i Sverige, med tio platser i varje. Spela själv eller tävla i ett sällskap.',
    sa=[('Välj ett spår', 'Börja hemma eller någonstans du aldrig har varit.'), ('Gissa vart vi är på väg', 'Fem ledtrådar, från tio poäng ner till två.'), ('Spela själv eller ihop', 'Visa spelet på tv:n, så svarar alla på sin egen mobil.')],
    rubrik='Alla spår', spela='Spela', andra='In English: Trail of Places', lank='https://trailofplaces.com/', karta='Akvarell från '),
 'en': dict(lang='en', sida='trailofplaces', titel='Trail of Places', h1='Trail of <em>Places</em>', kicker='{n} city quiz journeys · free online',
    ingress='How well do you know your city? Each trail visits ten places. Five clues take you there, then come three questions about the place.',
    beskr='Quiz journeys through {n} American cities, with ten places in each. Play on your own or compete in a group.',
    sa=[('Pick a trail', 'Start at home, or somewhere you have never been.'), ('Guess where we are going', 'Five clues, from ten points down to two.'), ('Play solo or together', 'Show the game on the TV and everyone answers on their own phone.')],
    rubrik='All trails', spela='Play', andra='På svenska: Sverigespåret', lank='https://sverigesparet.com/', karta='Watercolour from '),
}
e = html.escape
def las(slug):
    s = (ROT / slug / 'index.html').read_text(encoding='utf-8'); g = lambda p: html.unescape(re.search(p, s)[1])
    b = re.sub(r'-f$', '', g(r'og:image" content="[^"]*/([^"/]*)\.jpg')); d = g(r'og:description" content="([^"]*)')
    if slug.endswith('-trail'): text = re.sub(r'^A quiz journey through [^,]*, ', '', d.split(', in ten parts')[0])
    else: text = re.sub(r'^En frågeresa i tio delar ', '', d.split('. Spela')[0])
    kalla = ROT / 'assets' / slug / 'bild' / (b + '-a.jpg'); assert kalla.exists(), kalla
    Image.open(kalla).convert('RGB').resize((640, 360), Image.LANCZOS).save(UT / (slug + '.jpg'), quality=80, progressive=True)
    return dict(slug=slug, titel=g(r'<title>([^<]*)'), text=text[0].upper() + text[1:] + '.')
SV = 'abcdefghijklmnopqrstuvwxyzåäö–- '
def sida(sp, spar):
    t = T[sp]; n = len(spar); rot = 'https://' + SAJT[sp]
    kort = '\n'.join('    <li><a href="/%s"><img src="/assets/startsidor/%s.jpg?v=1" width="640" height="360" alt="" %s><span><b>%s</b><small>%s</small><i>%s</i></span></a></li>'
        % (x['slug'], x['slug'], 'loading="lazy"' if i > 2 else '', e(x['titel']), e(x['text']), t['spela']) for i, x in enumerate(spar))
    sa = ''.join('<li><b>%s</b> %s</li>' % (e(a), e(b)) for a, b in t['sa'])
    omslag = 'vretasparet' if sp == 'sv' else 'chicago-trail'; besk = t['beskr'].format(n=n)
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#183229">
<title>{t['titel']}</title>
<meta name="description" content="{e(besk)}">
<meta property="og:title" content="{t['titel']}">
<meta property="og:description" content="{e(besk)}">
<meta property="og:image" content="{rot}/assets/startsidor/{omslag}.jpg">
<meta property="og:url" content="{rot}/">
<meta property="og:type" content="website">
<link rel="icon" href="/assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/julklapp/julklapp.css?v=1">
<link rel="stylesheet" href="/assets/startsidor/start.css?v=1">
</head>
<body>
<main class="start">
  <header>
    <p class="mono kicker">{t['kicker'].format(n=n)}</p>
    <h1>{t['h1']}</h1>
    <p class="ingress">{e(t['ingress'])}</p>
    <ol class="sa">{sa}</ol>
  </header>
  <h2>{t['rubrik']}</h2>
  <ul class="spar">
{kort}
  </ul>
  <footer><a href="{t['lank']}">{t['andra']}</a></footer>
</main>
</body>
</html>
'''
def ordna(x): return [SV.index(c) if c in SV else 99 for c in x['titel'].lower()]
alla = {'sv': sorted((las(pathlib.Path(p).parent.name) for p in glob.glob(str(ROT / '*sparet/innehall*')) + glob.glob(str(ROT / '*sparet/spela.html'))), key=ordna),
        'en': sorted((las(pathlib.Path(p).parent.name) for p in glob.glob(str(ROT / '*-trail/spela.html'))), key=lambda x: x['titel'])}
red = []
for sp, spar in alla.items():
    t = T[sp]; (ROT / t['sida']).mkdir(exist_ok=True); (ROT / t['sida'] / 'index.html').write_text(sida(sp, spar), encoding='utf-8')
    har = [{'type': 'host', 'value': SAJT[sp]}]
    red.append(dict(source='/', has=har, destination='/' + t['sida'], permanent=False))
    for x in spar:
        k = KORT.get(x['slug']) or (x['slug'][:-6] if sp == 'sv' else x['slug'][:-6])
        red.append(dict(source='/' + k, has=har, destination='/' + x['slug'], permanent=False))
    print(t['sida'], len(spar), 'spår')
p = ROT / 'vercel.json'; v = json.loads(p.read_text())
v['redirects'] = [r for r in v['redirects'] if not any(h.get('value') in SAJT.values() for h in r.get('has', []))] + red
p.write_text(json.dumps(v, ensure_ascii=False, indent=2) + '\n')
