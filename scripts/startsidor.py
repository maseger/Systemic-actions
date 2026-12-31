#!/usr/bin/env python3
"""Startsidorna för sverigesparet.com (/sverigesparet) och trailofplaces.com (/trailofplaces).

    python3 scripts/startsidor.py

Läser titel, bild och beskrivning ur varje spårs egen index.html, gör små omslagsbilder i assets/startsidor/ och skriver
de två sidorna, stödsidan (/sverigesparet/stod) samt domänernas omdirigeringar i vercel.json. Kör om när ett nytt spår läggs till.
Det som står på tur läses ur assets/startsidor/plan.json (landskap, huvudorter, kommuner; störst först). Önskningarna i kön hämtas av onska.js.
Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import glob, html, json, pathlib, re
from PIL import Image
ROT = pathlib.Path(__file__).resolve().parent.parent
UT = ROT / 'assets/startsidor'; UT.mkdir(parents=True, exist_ok=True)
SAJT = {'sv': 'sverigesparet.com', 'en': 'trailofplaces.com'}
KORT = {'gotlandssparet': 'gotland', 'norrmalmssparet': 'norrmalm', 'ostermalmssparet': 'ostermalm', 'siljanssparet': 'siljan',
        'danderydssparet': 'danderyd', 'adalssparet': 'adalen', 'saterhedemorasparet': 'sater-hedemora', 'nyarssparet': 'nyar', 'sodersparet': 'soder'}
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
VERSION = {'sodersparet': 2, 'detroit-trail': 2}   # höj när ett omslag har bytts: /assets cachas en vecka
e = html.escape
# Sverigespåret finns på flera språk: texterna i assets/startsidor/sprak.json, spårens korta beskrivningar i texter.json (saknas en visas den svenska).
SPRAK = json.loads((UT / 'sprak.json').read_text(encoding='utf-8')); TEXTER = json.loads((UT / 'texter.json').read_text(encoding='utf-8'))
def adr(l, del_=''): return '/sverigesparet' + ('' if l == 'sv' else '/' + l) + del_
def skript(l): return '<script type="application/json" id="spartext">%s</script>\n' % json.dumps(SPRAK[l]['js'], ensure_ascii=False).replace('<', '\\u003c') + '\n'.join(
    '<script src="%s"></script>' % x for x in ('/assets/julklapp/qr.js?v=1', '/assets/julklapp/gemensam.js?v=1', '/assets/startsidor/onska.js?v=2', '/assets/startsidor/brev.js?v=1'))
def sprakval(l, del_=''): return '    <nav class="sprak" aria-label="Language">' + ' '.join(
    '<a href="%s" lang="%s" hreflang="%s"%s>%s</a>' % (adr(x, del_), x, x, ' aria-current="page"' if x == l else '', SPRAK[x]['namn']) for x in SPRAK) + '</nav>\n'
def pa_tur(l, n=8):
    plan = [x for x in json.loads((UT / 'plan.json').read_text(encoding='utf-8')) if not (ROT / x['slug'] / 'index.html').exists()]
    return '\n'.join('        <li><b lang="sv"><bdi>%s</bdi></b><span>%s</span></li>' % (e(x['plats']), e(SPRAK[l]['typ'][('landskap', 'huvudort', 'kommun').index(x['typ'])])) for x in plan[:n])
def koer(l):
    a, b, c, d, f = map(e, SPRAK[l]['ko'])
    return f'''  <section class="del" id="ko">
    <h2>{a}</h2>
    <p>{b}</p>
    <div class="koer">
      <div><h3>{c}</h3>
      <ul class="ko" data-ko><li class="tom">{d}</li></ul></div>
      <div><h3>{f}</h3>
      <ul class="ko">
{pa_tur(l)}
      </ul></div>
    </div>
  </section>
'''
def brev(l):
    r, t, et, kn, fin, ok, fel, tr = map(e, SPRAK[l]['brev'])
    return f'''  <section class="del" id="brev">
    <h2>{r}</h2>
    <p>{t}</p>
    <form class="onskan" data-brev data-klart="{ok}" data-fel="{fel}" data-trasigt="{tr}" novalidate>
      <label for="epost">{et}</label>
      <div class="onskerad"><input id="epost" name="epost" type="email" autocomplete="email" inputmode="email" dir="ltr" maxlength="254" required><button class="knapp" type="submit">{kn}</button></div>
      <input class="falla" name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true">
      <p class="not">{fin}</p>
    </form>
    <p class="besked" role="status"></p>
  </section>
'''
def onska(l):
    a, b, c = map(e, SPRAK[l]['onska'])
    return koer(l) + f'''  <section class="del" id="onska">
    <h2>{a}</h2>
    <p>{b} <a href="{adr(l, '/stod')}">{c}</a></p>
    <div data-stod></div>
  </section>
'''
def las(slug):
    s = (ROT / slug / 'index.html').read_text(encoding='utf-8'); g = lambda p: html.unescape(re.search(p, s)[1])
    b = re.sub(r'-f$', '', g(r'og:image" content="[^"]*/([^"/]*)\.jpg')); d = g(r'og:description" content="([^"]*)')
    if slug.endswith('-trail'): text = re.sub(r'^A quiz journey through [^,]*, ', '', d.split(', in ten parts')[0])
    else: text = re.sub(r'^En frågeresa i tio delar ', '', d.split('. Spela')[0])
    kalla = ROT / 'assets' / slug / 'bild' / (b + '-a.jpg'); assert kalla.exists(), kalla
    Image.open(kalla).convert('RGB').resize((640, 360), Image.LANCZOS).save(UT / (slug + '.jpg'), quality=80, progressive=True)
    return dict(slug=slug, titel=g(r'<title>([^<]*)'), text=text[0].upper() + text[1:] + '.')
SV = 'abcdefghijklmnopqrstuvwxyzåäö–- '
def huvud(t, titel, besk, rot, vag, omslag, alt=''):
    return f'''<!doctype html>
<html lang="{t['lang']}"{' dir="rtl"' if t['lang'] == 'ar' else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#183229">
<title>{titel}</title>
<meta name="description" content="{e(besk)}">
<meta property="og:title" content="{titel}">
<meta property="og:description" content="{e(besk)}">
<meta property="og:image" content="{rot}/assets/startsidor/{omslag}.jpg">
<meta property="og:url" content="{rot}/{vag}">
<meta property="og:type" content="website">
{alt}<link rel="icon" href="/assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/julklapp/julklapp.css?v=1">
<link rel="stylesheet" href="/assets/startsidor/start.css?v=4">
</head>
<body>
'''
def alternativ(del_): return ''.join('<link rel="alternate" hreflang="%s" href="https://sverigesparet.com%s">\n' % (l, ('' if l == 'sv' else '/' + l) + del_ or '/') for l in SPRAK)
def stodsida(spar, l):
    a, k, ing, v, tack, alla_ = map(e, SPRAK[l]['stod']); n = len(spar)
    return huvud(dict(lang=l), a, SPRAK[l]['stod'][4], 'https://sverigesparet.com', ('' if l == 'sv' else l + '/') + 'stod', 'vretasparet', alternativ('/stod')) + f'''<main class="start">
  <header>
{sprakval(l, '/stod')}    <p class="mono kicker">{k}</p>
    <h1>{a}</h1>
    <p class="ingress">{ing}</p>
  </header>
  <section class="del" id="onska">
    <h2>{v}</h2>
    <p>{tack}</p>
    <div data-stod></div>
  </section>
{koer(l)}  <footer><a href="{adr(l)}">{alla_.format(n=n)}</a></footer>
</main>
{skript(l)}
</body>
</html>
'''
def kortlista(spar, l, spela):
    return '\n'.join('    <li%s><a href="/%s"><img src="/assets/startsidor/%s.jpg?v=%d" width="640" height="360" alt="" %s><span><b lang="%s"><bdi>%s</bdi></b><small>%s</small><i>%s</i></span></a></li>'
        % (' class="sasong"' if x['slug'] in FORST else '', x['slug'], x['slug'], VERSION.get(x['slug'], 1), 'loading="lazy"' if i > 2 else '', 'en' if x['slug'].endswith('-trail') else 'sv', e(x['titel']),
           e(TEXTER.get(x['slug'], {}).get(l) or x['text']), e(spela)) for i, x in enumerate(spar))
def sida_sv(spar, l):
    t = SPRAK[l]; n = len(spar); g = t['genvag']; sa = ''.join('<li><b>%s</b> %s</li>' % (e(a), e(b)) for a, b in t['sa'])
    not_ = '    <p class="sprakrad">%s <a href="https://trailofplaces.com/" lang="en"><bdi>Trail of Places</bdi></a></p>\n' % e(t['not']) if t['not'] else ''
    return huvud(dict(lang=l), 'Sverigespåret', t['beskr'].format(n=n), 'https://sverigesparet.com', '' if l == 'sv' else l, 'vretasparet', alternativ('')) + f'''<main class="start">
  <header>
{sprakval(l)}    <p class="mono kicker">{e(t['kicker'].format(n=n))}</p>
    <h1 lang="sv"><bdi>Sverige<em>spåret</em></bdi></h1>
    <p class="ingress">{e(t['ingress'])}</p>
{not_}    <ol class="sa">{sa}</ol>
    <p class="genvag"><a href="#ko">{e(g[0])}</a> <a href="#onska">{e(g[1])}</a> <a href="#brev">{e(g[2])}</a> <a href="{adr(l, '/stod')}">{e(g[3])}</a></p>
  </header>
  <h2>{e(t['rubrik'])}</h2>
  <ul class="spar">
{kortlista(spar, l, t['spela'])}
  </ul>
{brev(l)}{onska(l)}  <footer><a href="{adr(l, '/stod')}">{e(g[3])}</a> · <a href="https://trailofplaces.com/" lang="en">In English: Trail of Places</a></footer>
</main>
{skript(l)}
</body>
</html>
'''
def sida_en(spar):
    t = T['en']; n = len(spar); sa = ''.join('<li><b>%s</b> %s</li>' % (e(a), e(b)) for a, b in t['sa'])
    return huvud(t, t['titel'], t['beskr'].format(n=n), 'https://' + SAJT['en'], '', 'chicago-trail') + f'''<main class="start">
  <header>
    <p class="mono kicker">{t['kicker'].format(n=n)}</p>
    <h1>{t['h1']}</h1>
    <p class="ingress">{e(t['ingress'])}</p>
    <ol class="sa">{sa}</ol>
  </header>
  <h2>{t['rubrik']}</h2>
  <ul class="spar">
{kortlista(spar, 'en', t['spela'])}
  </ul>
  <footer><a href="{t['lank']}">{t['andra']}</a></footer>
</main>
</body>
</html>
'''
FORST = ['nyarssparet']   # säsongens quiz ligger överst; töm listan när säsongen är över
def ordna(x): return [0 if x['slug'] in FORST else 1] + [SV.index(c) if c in SV else 99 for c in x['titel'].lower()]
alla = {'sv': sorted((las(pathlib.Path(p).parent.name) for p in glob.glob(str(ROT / '*sparet/innehall*')) + glob.glob(str(ROT / '*sparet/spela.html'))), key=ordna),
        'en': sorted((las(pathlib.Path(p).parent.name) for p in glob.glob(str(ROT / '*-trail/spela.html'))), key=lambda x: x['titel'])}
red = []
def skriv(vag, text): (ROT / vag).mkdir(parents=True, exist_ok=True); (ROT / vag / 'index.html').write_text(text, encoding='utf-8')
for sp, spar in alla.items():
    t = T[sp]; har = [{'type': 'host', 'value': SAJT[sp]}]
    red.append(dict(source='/', has=har, destination='/' + t['sida'], permanent=False))
    if sp == 'en': skriv(t['sida'], sida_en(spar))
    else:
        for l in SPRAK:
            skriv(adr(l)[1:], sida_sv(spar, l)); skriv(adr(l, '/stod')[1:], stodsida(spar, l))
            if l != 'sv': red.append(dict(source='/' + l, has=har, destination=adr(l), permanent=False))
            red.append(dict(source=adr(l, '/stod').replace('/sverigesparet', ''), has=har, destination=adr(l, '/stod'), permanent=False))
    for x in spar:
        k = KORT.get(x['slug']) or (x['slug'][:-6] if sp == 'sv' else x['slug'][:-6])
        red.append(dict(source='/' + k, has=har, destination='/' + x['slug'], permanent=False))
    print(t['sida'], len(spar), 'spår')
p = ROT / 'vercel.json'; v = json.loads(p.read_text())
v['redirects'] = [r for r in v['redirects'] if not any(h.get('value') in SAJT.values() for h in r.get('has', []))] + red
p.write_text(json.dumps(v, ensure_ascii=False, indent=2) + '\n')
