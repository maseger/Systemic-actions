#!/usr/bin/env python3
"""Startsidorna för sverigesparet.com (/sverigesparet) och trailofplaces.com (/trailofplaces).

    python3 scripts/startsidor.py

Läser titel, bild och beskrivning ur varje spårs egen index.html, gör små omslagsbilder i assets/startsidor/ och skriver
de två sidorna, stödsidan (/sverigesparet/stod) samt domänernas omdirigeringar i vercel.json. Kör om när ett nytt spår läggs till.
Det som står på tur läses ur assets/startsidor/plan.json (landskap, huvudorter, kommuner; störst först). Önskningarna i kön hämtas av onska.js.
Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import glob, html, json, math, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from sverigekarta import KARTOR, hojd, proc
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
def skript(l, spar=()): return '<script type="application/json" id="spartext">%s</script>\n' % json.dumps(dict(SPRAK[l]['js'], spar=[[x['slug'], x['pfx'], x['v'], x['titel']] for x in spar]), ensure_ascii=False).replace('<', '\\u003c') + '\n'.join(
    '<script src="%s"></script>' % x for x in ('/assets/julklapp/qr.js?v=1', '/assets/julklapp/gemensam.js?v=1', '/assets/spar/motor/pass.js?v=8', '/assets/startsidor/pass.js?v=2', '/assets/startsidor/diplom.js?v=1', '/assets/startsidor/tips.js?v=1', '/assets/spar/motor/ratt.js?v=8', '/assets/startsidor/dagens.js?v=1', '/assets/startsidor/onska.js?v=2', '/assets/startsidor/brev.js?v=1'))
def sprakval(l, del_=''): return '    <nav class="sprak" aria-label="Language">' + ' '.join(
    '<a href="%s" lang="%s" hreflang="%s"%s>%s</a>' % (adr(x, del_), x, x, ' aria-current="page"' if x == l else '', SPRAK[x]['namn']) for x in SPRAK) + '</nav>\n'
ORTER = json.loads((UT / 'orter.json').read_text(encoding='utf-8'))   # ortens namn, landskap och läge; ett nytt spår läggs till här, annars syns det varken på kartan eller i passet
def punkter(spar):   # varje ort hamnar på den mest detaljerade kartan som rymmer den; ortklungan blir en bubbla på kartan ovanför
    ut = {k: [] for k in KARTOR}; n = list(KARTOR); inne = lambda k, o: 3 < proc(k, o['lat'], o['lon'])[0] < 97 and 3 < proc(k, o['lat'], o['lon'])[1] < 97
    for x in spar:
        o = ORTER[x['slug']]
        if 'lat' in o: k = [k for k in n if inne(k, o)][-1]; ut[k].append(dict(slug=x['slug'], ort=o['ort'], xy=list(proc(k, o['lat'], o['lon']))))
    for i in range(len(n) - 1, 0, -1):
        v, sy, os, no = KARTOR[n[i]][:4]; antal = sum(len(ut[k]) for k in n[i:]); ut[n[i - 1]].append(dict(till=n[i], antal=antal, xy=list(proc(n[i - 1], (sy + no) / 2, (v + os) / 2))))
    for k, p in ut.items():   # punkter som ligger tätt skjuts isär så att de går att trycka på i mobilen
        H = hojd(k)
        for _ in range(400):
            rort = False
            for i in range(len(p)):
                for j in range(i + 1, len(p)):
                    a, b = p[i]['xy'], p[j]['xy']; mal = 14 if 'till' in p[i] or 'till' in p[j] else 10.5; dx, dy = b[0] - a[0], (b[1] - a[1]) * H; d = math.hypot(dx, dy) or .01
                    if d < mal:
                        q = (mal - d) / 2 / d + .005; rort = True
                        a[0] -= dx * q; a[1] -= dy * q / H; b[0] += dx * q; b[1] += dy * q / H
            if not rort: break
    return ut
def karta(spar, l):
    r, ing, *namn, nn = SPRAK[l]['karta']; ut = ''; P = punkter(spar)
    for k, titel in zip(KARTOR, namn):
        ut += '      <figure class="karta k-%s" id="karta-%s"><figcaption>%s</figcaption><div dir="ltr"><img src="/assets/startsidor/karta-%s.jpg?v=1" width="%d" height="%d" alt="" loading="lazy">\n' % (k, k, e(titel), k, KARTOR[k][5], round(KARTOR[k][5] * hojd(k)))
        for p in P[k]:
            st = 'left:%.2f%%;top:%.2f%%' % tuple(p['xy'])
            if 'till' in p: ut += '        <a class="klunga" href="#karta-%s" style="%s"><bdi>%s</bdi></a>\n' % (p['till'], st, e(nn.format(n=p['antal'])))
            else: ut += '        <a class="punkt" href="/%s" data-punkt="%s" data-ort="%s" aria-label="%s" style="%s"><span lang="sv">%s</span></a>\n' % (p['slug'], p['slug'], e(p['ort']), e(p['ort']), st, e(p['ort']))
        ut += '      </div></figure>\n'
    return f'''  <section class="del" id="karta">
    <h2>{e(r)}</h2>
    <p>{e(ing)}</p>
    <div class="kartor">
{ut}      <div id="kartkort" class="spar" aria-live="polite"></div>
    </div>
    <p class="not" dir="ltr">Stamen Design, CC BY 4.0 · data © OpenStreetMap</p>
  </section>
'''
def resepass(spar, l):
    r, ing, kn = map(e, SPRAK[l]['pass']); n = len(spar)
    li = '\n'.join('      <li data-spar="%s"%s><a href="/%s"><b lang="sv"><bdi>%s</bdi></b><small></small></a></li>' % (x['slug'], ' data-landskap="%s"' % e(ORTER[x['slug']]['landskap']) if 'landskap' in ORTER[x['slug']] else '', x['slug'], e(ORTER[x['slug']]['ort'])) for x in spar)
    return f'''  <section class="del" id="pass">
    <h2>{r}</h2>
    <p>{ing}</p>
    <p class="passantal" id="passantal"></p>
    <ul class="stamplar" id="stamplar">
{li}
    </ul>
    <button class="knapp" id="passflytt" type="button" hidden>{kn}</button>
    <p class="besked" id="passbesked" role="status"></p>
{diplom(l)}  </section>
'''
def diplom(l):
    r, ing, falt, tr, st = map(e, SPRAK[l]['diplom'])
    return f'''    <h3 class="under">{r}</h3>
    <p class="undertext">{ing}</p>
    <ul class="ko landskapen" id="landskapen"></ul>
    <dialog class="diplom" id="diplom" aria-label="{r}">
      <div class="diplomark"></div>
      <form class="onskan"><label for="diplomnamn">{falt}</label>
        <div class="onskerad"><input id="diplomnamn" type="text" maxlength="60" autocomplete="name"><button class="knapp" type="submit">{tr}</button><button class="lankknapp" type="button" data-stang>{st}</button></div></form>
    </dialog>
'''
def tips(spar, l):
    r, t, ort, valj, tp, nm, kn, fin, tack, kort, vfel, fel = map(e, SPRAK[l]['tips'])
    val = ''.join('<option value="%s" lang="sv">%s</option>' % (x['slug'], e(ORTER[x['slug']]['ort'])) for x in spar if 'landskap' in ORTER[x['slug']])
    return f'''  <section class="del" id="tips">
    <h2>{r}</h2>
    <p>{t}</p>
    <ul class="tipslista" id="tipslista" hidden></ul>
    <form class="onskan tipsform" data-tips data-tack="{tack}" data-kort="{kort}" data-valj="{vfel}" data-fel="{fel}" novalidate>
      <label for="tipsort">{ort}</label><select id="tipsort" name="ort" required><option value="">{valj}</option>{val}</select>
      <label for="tipstext">{tp}</label><textarea id="tipstext" name="tips" rows="4" maxlength="400" required dir="auto"></textarea>
      <label for="tipsnamn">{nm}</label><input id="tipsnamn" name="namn" type="text" maxlength="40" autocomplete="given-name" dir="auto">
      <input class="falla" name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true">
      <p class="not">{fin}</p>
      <button class="knapp" type="submit">{kn}</button>
    </form>
    <p class="besked" role="status"></p>
  </section>
'''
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
    pk = json.loads((ROT / 'assets' / slug / 'paket.json').read_text(encoding='utf-8'))
    return dict(slug=slug, pfx=pk['pfx'], v=pk['v'], titel=g(r'<title>([^<]*)'), text=text[0].upper() + text[1:] + '.')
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
<link rel="stylesheet" href="/assets/startsidor/start.css?v=8">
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
def ihop(l):   # Ort mot ort och Quizkväll har egna sidor
    s = SPRAK[l]
    return '  <section class="del" id="ihop">\n    <h2>%s</h2>\n    <ul class="ihop">\n%s    </ul>\n  </section>\n' % (e(s['ihop']), ''.join('      <li><a href="%s"><b>%s</b><span>%s</span></a></li>\n' % (adr(l, d), e(s[k]['r']), e(s[k]['kort'])) for d, k in (('/kvall', 'kvall'), ('/match', 'match'))))
def ortval(spar, ort): return ''.join('<option value="%s" lang="sv">%s</option>' % (x['slug'], e(ORTER[x['slug']]['ort'] if ort else x['titel'])) for x in spar if not ort or 'landskap' in ORTER[x['slug']])
def undersida(l, del_, t, skript_, inne, omslag, n):
    return huvud(dict(lang=l), t['r'] + ' · Sverigespåret', t['kort'], 'https://sverigesparet.com', ('' if l == 'sv' else l + '/') + del_[1:], omslag, alternativ(del_)) + f'''<main class="start">
  <header>
{sprakval(l, del_)}    <p class="mono kicker" lang="sv">Sverigespåret</p>
    <h1 class="mindre">{e(t['r'])}</h1>
  </header>
{inne}  <footer><a href="{adr(l)}">{e(SPRAK[l]['stod'][5].format(n=n))}</a></footer>
</main>
<script type="application/json" id="sidtext">{json.dumps(t, ensure_ascii=False).replace('<', chr(92) + 'u003c')}</script>
{skript_}
</body>
</html>
'''
def matchsida(spar, l):
    t = SPRAK[l]['match']; f = lambda k: e(t[k]); v = ortval(spar, True)
    return undersida(l, '/match', t, '<script src="/assets/julklapp/gemensam.js?v=1"></script>\n<script src="/assets/startsidor/match.js?v=1"></script>', f'''  <p class="ingress">{f('ing')}</p>
  <div class="onskan matchval"><div><label for="orta">{f('din')}</label><select id="orta"><option value="">{f('valj')}</option>{v}</select></div><div><label for="ortb">{f('mot')}</label><select id="ortb"><option value="">{f('valj')}</option>{v}</select></div></div>
  <div class="matchen" aria-live="polite"><div class="matchsida" id="sida" hidden></div><p id="kontra" hidden>{f('kontra')}</p><div class="matchsida" id="sidb" hidden></div></div>
  <p class="leder" id="leder" role="status"></p>
  <p class="kvallsknappar"><button class="knapp" id="utmana" type="button" hidden></button></p>
  <p class="besked" id="besked" role="status"></p>
  <section class="del"><h2>{f('tabell')}</h2><p>{f('tabellnot')}</p><ol class="ko matchtabell" id="tabell" hidden></ol><p class="besked" id="tabellfel" role="status"></p></section>
  <section class="del"><h2>{f('hur')}</h2><p>{f('hurtext')}</p></section>
''', 'nackasparet', len(spar))
def kvallsida(spar, l):
    t = dict(SPRAK[l]['kvall'], spela=SPRAK[l]['spela'] + ': {spar}'); f = lambda k: e(t[k])
    return undersida(l, '/kvall', t, '<script src="/assets/startsidor/kvall.js?v=1"></script>', f'''  <section id="gast" class="kvall" hidden></section>
  <div id="ordna">
  <p class="ingress">{f('ing')}</p>
  <section class="del" id="mina" hidden><h2>{f('dina')}</h2><ul class="ko minakvallar" id="minakvallar"></ul></section>
  <form class="onskan tipsform" id="kvallsform" novalidate>
    <label for="kspar">{f('spar')}</label><select id="kspar" name="spar" required><option value="">{f('valj')}</option>{ortval(spar, False)}</select>
    <div class="matchval"><div><label for="kdag">{f('dag')}</label><input id="kdag" name="dag" type="date" required></div><div><label for="ktid">{f('tid')}</label><input id="ktid" name="tid" type="time" value="19:00" required></div></div>
    <label for="kvem">{f('vem')}</label><input id="kvem" name="vem" type="text" maxlength="40" autocomplete="name" dir="auto">
    <label for="kvar">{f('var')}</label><input id="kvar" name="var" type="text" maxlength="80" placeholder="{f('varph')}" dir="auto">
    <p class="besked" id="formfel" role="alert"></p>
    <button class="knapp" type="submit">{f('knapp')}</button>
    <p class="not">{f('not')}</p>
  </form>
  <section class="del kvall" id="klar" hidden></section>
  </div>
''', 'uppsalasparet', len(spar))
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
    <p class="genvag"><a href="#dagens">{e(t['dagens'][0])}</a> <a href="#karta">{e(t['karta'][0])}</a> <a href="#pass">{e(t['pass'][0])}</a> <a href="{adr(l, '/kvall')}">{e(t['kvall']['r'])}</a> <a href="{adr(l, '/match')}">{e(t['match']['r'])}</a> <a href="#tips">{e(t['tips'][0])}</a> <a href="#ko">{e(g[0])}</a> <a href="#onska">{e(g[1])}</a> <a href="#brev">{e(g[2])}</a> <a href="{adr(l, '/stod')}">{e(g[3])}</a></p>
  </header>
  <ul class="spar">
{kortlista([x for x in spar if x['slug'] in FORST], l, t['spela'])}
  </ul>
  <section class="del" id="dagens" hidden>
    <h2>{e(t['dagens'][0])}</h2>
    <p>{e(t['dagens'][1])}</p>
    <div id="dagensruta"></div>
  </section>
{karta(spar, l)}  <section class="del" id="alla">
  <h2>{e(t['rubrik'])}</h2>
  <ul class="spar">
{kortlista([x for x in spar if x['slug'] not in FORST], l, t['spela'])}
  </ul>
  </section>
{ihop(l)}{resepass(spar, l)}{tips(spar, l)}{brev(l)}{onska(l)}  <footer><a href="{adr(l, '/stod')}">{e(g[3])}</a> · <a href="https://trailofplaces.com/" lang="en">In English: Trail of Places</a></footer>
</main>
{skript(l, [x for x in spar if x['slug'] not in FORST])}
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
            skriv(adr(l)[1:], sida_sv(spar, l)); skriv(adr(l, '/stod')[1:], stodsida(spar, l)); skriv(adr(l, '/match')[1:], matchsida(spar, l)); skriv(adr(l, '/kvall')[1:], kvallsida(spar, l))
            if l != 'sv': red.append(dict(source='/' + l, has=har, destination=adr(l), permanent=False))
            for u in ('/stod', '/match', '/kvall'): red.append(dict(source=adr(l, u).replace('/sverigesparet', ''), has=har, destination=adr(l, u), permanent=False))
    for x in spar:
        k = KORT.get(x['slug']) or (x['slug'][:-6] if sp == 'sv' else x['slug'][:-6])
        red.append(dict(source='/' + k, has=har, destination='/' + x['slug'], permanent=False))
    print(t['sida'], len(spar), 'spår')
p = ROT / 'vercel.json'; v = json.loads(p.read_text())
v['redirects'] = [r for r in v['redirects'] if not any(h.get('value') in SAJT.values() for h in r.get('has', []))] + red
p.write_text(json.dumps(v, ensure_ascii=False, indent=2) + '\n')
