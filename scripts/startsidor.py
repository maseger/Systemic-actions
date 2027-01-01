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
    rubrik='All trails', spela='Play', andra='Trails in Sweden: Sverigespåret', lank='https://sverigesparet.com/en', karta='Watercolour from '),
 'ensv': dict(lang='sv', sida='trailofplaces', titel='Trail of Places', h1='Trail of <em>Places</em>', kicker='{n} frågeresor i USA · gratis i webbläsaren',
    ingress='Hur väl kan du USA:s städer? Varje spår går till tio platser. Fem ledtrådar tar dig dit, och sedan kommer tre frågor om platsen.',
    beskr='Frågeresor genom {n} amerikanska städer, med tio platser i varje. Spela själv eller tävla i ett sällskap.',
    sa=[('Välj ett spår', 'Börja i en stad du har besökt, eller någonstans du aldrig har varit.'), ('Gissa vart vi är på väg', 'Fem ledtrådar, från tio poäng ner till två.'), ('Spela själv eller ihop', 'Visa spelet på tv:n, så svarar alla på sin egen mobil.')],
    rubrik='Alla spår', spela='Spela', andra='Spår i Sverige: Sverigespåret', lank='https://sverigesparet.com/', karta='Akvarell från '),
}
VERSION = {'sodersparet': 2, 'detroit-trail': 2}   # höj när ett omslag har bytts: /assets cachas en vecka
e = html.escape
# Sverigespåret finns på flera språk: texterna i assets/startsidor/sprak.json, spårens korta beskrivningar i texter.json (saknas en visas den svenska).
SPRAK = json.loads((UT / 'sprak.json').read_text(encoding='utf-8')); TEXTER = json.loads((UT / 'texter.json').read_text(encoding='utf-8'))
def namn(x, l): return x['titel'] if (l == 'sv') == x['slug'].endswith('sparet') else x['andra']   # på alla språk utom svenska är spelen på engelska
def adr(l, del_=''): return '/sverigesparet' + ('' if l == 'sv' else '/' + l) + del_
def skript(l, spar=()): return '<script type="application/json" id="spartext">%s</script>\n' % json.dumps(dict(SPRAK[l]['js'], spar=[[x['slug'], x['pfx'], x['v'], namn(x, l)] for x in spar]), ensure_ascii=False).replace('<', '\\u003c') + '\n'.join(
    '<script src="%s"></script>' % x for x in ('/assets/startsidor/flikar.js?v=1', '/assets/julklapp/qr.js?v=1', '/assets/julklapp/gemensam.js?v=1', '/assets/spar/motor/pass.js?v=13', '/assets/startsidor/guld.js?v=1', '/assets/startsidor/pass.js?v=4', '/assets/startsidor/diplom.js?v=1', '/assets/startsidor/tips.js?v=2', '/assets/startsidor/kvall.js?v=1', '/assets/startsidor/ortskamp.js?v=1', '/assets/spar/motor/ratt.js?v=8', '/assets/startsidor/dagens.js?v=2', '/assets/startsidor/onska.js?v=3', '/assets/startsidor/brev.js?v=1', '/assets/startsidor/liv.js?v=1')) + '\n<script src="/assets/spar/motor/bakgrund.js?v=17" data-bakgrund="start"></script>'
PRICKAR = '<span class="prickar" aria-hidden="true">' + '<i></i>' * 9 + '</span>'
def topp(l, del_='', hemma=True):   # fast rad överst: namnet, de fyra flikarna och språken i en liten meny
    t = SPRAK[l]; hem = '' if hemma else adr(l)
    flikar = ''.join('<a href="%s#%s"%s>%s</a>' % (hem, mal, ' data-flik="%s"' % vy if hemma else '', e(txt)) for (vy, mal), txt in zip((('spela', 'spela'), ('karta', 'karta'), ('pass', 'pass'), ('sallskap', 'kvall')), t['flikar']))
    sprak = ''.join('<a href="%s" lang="%s" hreflang="%s"%s>%s</a>' % (adr(x, del_), x, x, ' aria-current="page"' if x == l else '', SPRAK[x]['namn']) for x in SPRAK)
    return f'''<div class="topp">
  <a class="namn" href="{hem or '#spela'}" lang="sv">{PRICKAR}<bdi>Sverige<em>spåret</em></bdi></a>
  <nav class="flikar">{flikar}</nav>
  <details class="sprakmeny"><summary aria-label="Language: {e(t['namn'])}"><span class="hel" lang="{l}">{e(t['namn'])}</span><span class="kod" aria-hidden="true">{l.upper()}</span></summary><nav class="sprak" aria-label="Language">{sprak}</nav></details>
</div>
'''
def grupp(text, g): return text.replace('<section class="del', '<section data-grupp="%s" class="del' % g)   # vilken flik delen hör till (flikar.js)
def sprakval(l, del_=''): return '    <nav class="sprak" aria-label="Language">' + ' '.join(
    '<a href="%s" lang="%s" hreflang="%s"%s>%s</a>' % (adr(x, del_), x, x, ' aria-current="page"' if x == l else '', SPRAK[x]['namn']) for x in SPRAK) + '</nav>\n'
ORTER = json.loads((UT / 'orter.json').read_text(encoding='utf-8'))   # ortens namn, landskap och läge; ett nytt spår läggs till här, annars syns det varken på kartan eller i passet
def punkter(spar):   # varje ort hamnar på den mest detaljerade kartan som rymmer den; ortklungan blir en bubbla på kartan ovanför
    ut = {k: [] for k in KARTOR}; n = list(KARTOR); inne = lambda k, o: 3 < proc(k, o['lat'], o['lon'])[0] < 97 and 3 < proc(k, o['lat'], o['lon'])[1] < 97
    for x in spar:
        o = ORTER[x['slug']]
        if 'lat' in o: k = [k for k in n if inne(k, o)][-1]; ut[k].append(dict(slug=x['slug'], ort=o['ort'], xy=list(proc(k, o['lat'], o['lon']))))
    for i in range(len(n) - 1, 0, -1):
        v, sy, os, no = KARTOR[n[i]][:4]; antal = sum(1 for k in n[i:] for q in ut[k] if 'slug' in q); ut[n[i - 1]].append(dict(till=n[i], antal=antal, xy=list(proc(n[i - 1], (sy + no) / 2, (v + os) / 2))))   # antalet är orterna, inte bubblan för nästa karta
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
BAND = '<div class="band" aria-hidden="true">' + '<i></i>' * 9 + '</div>'   # Vreta Collectives nio teamfärger (start.css)
def rubriknamn(n): return re.sub(r'(spåret|Trail)$', r'<em>\1</em>', e(n))   # sista ledet kursivt, som i spelens rubriker
def rad(x, l): return TEXTER.get(x['slug'], {}).get(l) or (x['text'] if namn(x, l) == x['titel'] else x['andratext'])
def kartfigur(k, titel, P, forst=False):
    H = hojd(k); ut = '      <figure class="karta k-%s" id="karta-%s"><figcaption>%s</figcaption><div dir="ltr"><img src="/assets/startsidor/karta-%s.jpg?v=1" width="%d" height="%d" alt=""%s>\n' % (k, k, e(titel), k, KARTOR[k][5], round(KARTOR[k][5] * H), '' if forst else ' loading="lazy"')
    nav = [p for p in P[k] if 'till' in p]
    if forst and nav:   # räls från ortklungan ut till varje ort; pass.js tänder den som är vald
        nx, ny = nav[0]['xy'][0], nav[0]['xy'][1] * H; ut += '        <svg class="rals" viewBox="0 0 100 %.2f" preserveAspectRatio="none" aria-hidden="true" focusable="false">\n' % (100 * H)
        for n, p in enumerate(x for x in P[k] if 'slug' in x):
            x, y = p['xy'][0], p['xy'][1] * H; dx, dy = x - nx, y - ny; b = .16 if n % 2 else -.16
            ut += '          <path pathLength="1" data-till="%s" d="M%.2f %.2fQ%.2f %.2f %.2f %.2f"/>\n' % (p['slug'], nx, ny, (nx + x) / 2 - dy * b, (ny + y) / 2 + dx * b, x, y)
        ut += '        </svg>\n'
    for p in P[k]:
        st = 'left:%.2f%%;top:%.2f%%' % tuple(p['xy'])
        if 'till' in p: ut += '        <a class="klunga" href="#karta-%s" style="%s"><bdi>%s</bdi></a>\n' % (p['till'], st, e(p['nn'].format(n=p['antal'])))
        else: ut += '        <a class="punkt" href="/%s" data-punkt="%s" data-ort="%s" aria-label="%s" style="%s"><span lang="sv">%s</span></a>\n' % (p['slug'], p['slug'], e(p['ort']), e(p['ort']), st, e(p['ort']))
    return ut + '      </div></figure>\n'
def kartor(spar, l):   # (kartan i sidhuvudet, delen med närkartorna, spåren per karta)
    r, ing, *namn, nn = SPRAK[l]['karta']; P = punkter(spar); titlar = dict(zip(KARTOR, namn))
    for k in P:
        for p in P[k]: p['nn'] = nn
    forsta, *ovriga = KARTOR
    hjalte = f'''    <div class="h-karta kartgrupp" id="karta" data-grupp="karta spela">
{kartfigur(forsta, titlar[forsta], P, True)}      <div class="kartkort" aria-live="polite"></div>
      <p class="not" dir="ltr">Stamen Design, CC BY 4.0 · data © OpenStreetMap</p>
    </div>
'''
    nara = f'''  <section class="del kartgrupp" id="narkartor">
    <h2>{e(r)}</h2>
    <p>{e(ing)}</p>
    <div class="kartor">
{''.join(kartfigur(k, titlar[k], P) for k in ovriga)}    </div>
    <div class="kartkort" aria-live="polite"></div>
    <p class="not" dir="ltr">Stamen Design, CC BY 4.0 · data © OpenStreetMap</p>
  </section>
'''
    grupp = {k: [x for x in spar if x['slug'] in {p.get('slug') for p in P[k]}] for k in KARTOR}
    grupp[forsta] += [x for x in spar if x['slug'] not in FORST and not any(x in g for g in grupp.values())]   # ett spår utan läge hamnar under hela landet
    return hjalte, nara, [(k, titlar[k], nn, grupp[k]) for k in ovriga + [forsta] if grupp[k]]
def affischer(spar, l, spela, klass=''):   # höga kort med akvarellen i full höjd; raden sveps i sidled
    return '  <ul class="affischer%s">\n' % (' ' + klass if klass else '') + '\n'.join('    <li><a href="/%s" data-kort="%s"><img src="/assets/startsidor/%s.jpg?v=%d" width="640" height="360" alt="" loading="lazy"><span><b lang="%s"><bdi>%s</bdi></b><small>%s</small><i>%s</i></span></a></li>'
        % (x['slug'], x['slug'], x['slug'], VERSION.get(x['slug'], 1), 'sv' if l == 'sv' else 'en', rubriknamn(namn(x, l)), e(rad(x, l)), e(spela)) for x in spar) + '\n  </ul>\n'
def resepass(spar, l):
    r, ing, kn = map(e, SPRAK[l]['pass']); n = len(spar)
    li = '\n'.join('      <li data-spar="%s"%s><a href="/%s"><b><bdi>%s</bdi></b><small></small></a></li>' % (x['slug'], ' data-landskap="%s"' % e(ORTER[x['slug']]['landskap']) if 'landskap' in ORTER[x['slug']] else '', x['slug'], e(ORTER[x['slug']]['ort'])) for x in spar)
    return f'''  <section class="del" id="pass">
    <h2>{r}</h2>
    <p>{ing}</p>
    <p class="passantal" id="passantal"></p>
    <ul class="stamplar" id="stamplar">
{li}
    </ul>
    <button class="knapp" id="passflytt" type="button" hidden>{kn}</button>
    <p class="besked" id="passbesked" role="status"></p>
{guld(l)}{diplom(l)}  </section>
'''
def guld(l):   # spåren med sidan Läs mer har också bonusfrågor på plats
    a, b = map(e, SPRAK[l]['guld']); s = sorted(p.stem for p in (ROT / 'assets/lasmer').glob('*.txt')); f = 'las-mer' if l == 'sv' else 'read-more'
    return '    <p class="guldrad">%s %s. %s</p>\n' % (a, ', '.join('<a href="/%s/%s"><bdi>%s</bdi></a>' % (x, f, e(ORTER[x]['ort'])) for x in s), b)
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
def kvall(spar, l):
    r, t, sp, dag, tid, nm, hej, kn, fin = map(e, SPRAK[l]['kvall'])
    val = ''.join('<option value="%s" lang="%s">%s</option>' % (x['slug'], 'sv' if l == 'sv' else 'en', e(namn(x, l))) for x in spar)
    return f'''  <section class="del" id="kvall">
    <h2>{r}</h2>
    <p>{t}</p>
    <form class="onskan tipsform" data-kvall novalidate>
      <label for="kvallspar">{sp}</label><select id="kvallspar" name="spar" required><option value=""></option>{val}</select>
      <div class="tvafalt"><div><label for="kvalldag">{dag}</label><input id="kvalldag" name="dag" type="date" required></div><div><label for="kvalltid">{tid}</label><input id="kvalltid" name="tid" type="time" required></div></div>
      <label for="kvallnamn">{nm}</label><input id="kvallnamn" name="namn" type="text" maxlength="40" autocomplete="given-name" dir="auto">
      <label for="kvallhej">{hej}</label><input id="kvallhej" name="hej" type="text" maxlength="140" dir="auto">
      <p class="not">{fin}</p>
      <button class="knapp" type="submit">{kn}</button>
    </form>
    <p class="besked" role="status"></p>
    <div id="kvallista" hidden></div>
    <dialog class="bjudkort" id="inbjudan" aria-labelledby="inbjudanrubrik"><div class="inbjudan"></div></dialog>
  </section>
'''
def ortskamp(spar, l):
    r, t, a, b, dela, tab = map(e, SPRAK[l]['kamp'])
    val = '<option value="">%s</option>' % e(SPRAK[l]['js']['kamp']['valj']) + ''.join('<option value="%s" lang="sv">%s</option>' % (x['slug'], e(ORTER[x['slug']]['ort'])) for x in sorted(spar, key=lambda x: [SV.index(c) if c in SV else 99 for c in ORTER[x['slug']]['ort'].lower()]) if 'landskap' in ORTER[x['slug']])
    return f'''  <section class="del" id="ortskamp">
    <h2>{r}</h2>
    <p>{t}</p>
    <div class="tipsform kampval tvafalt"><div><label for="kampa">{a}</label><select id="kampa">{val}</select></div><div><label for="kampb">{b}</label><select id="kampb">{val}</select></div></div>
    <div id="duell" aria-live="polite"></div>
    <button class="knapp" id="kampdela" type="button" hidden>{dela}</button>
    <p class="besked" role="status"></p>
    <h3 class="under">{tab}</h3>
    <ul class="ko" id="kamptabell"></ul>
    <p class="not">{e(SPRAK[l]['js']['kamp']['behov'])}</p>
  </section>
'''
def tema(l):   # temaresorna (scripts/tema.py); kort på sidans språk, spelet på svenska eller engelska
    r, t = map(e, SPRAK[l]['tema']); li = ''
    for slug, x in json.loads((ROT / 'assets/tema/teman.json').read_text(encoding='utf-8')).items():
        if slug == 'om': continue
        n, b = (x[l][0], x[l][1][0].upper() + x[l][1][1:] + '.') if l in ('sv', 'en') else x['kort'][l]
        li += '    <li><a href="/%s?sprak=%s" data-kort="%s"><img src="/assets/startsidor/%s.jpg?v=1" width="640" height="360" alt="" loading="lazy"><span><b>%s</b><small>%s</small><i>%s</i></span></a></li>\n' % (slug, 'sv' if l == 'sv' else 'en', slug, slug, e(n), e(b), e(SPRAK[l]['spela']))
    return f'''  <section class="del" id="tema">
    <h2>{r}</h2>
    <p>{t}</p>
    <ul class="affischer t-tema">
{li}    </ul>
  </section>
'''
def skola(l):
    r, t, kn = map(e, SPRAK[l]['skola'])
    return f'''  <section class="del" id="skola">
    <h2>{r}</h2>
    <p>{t}</p>
    <p><a class="knapp lankad" href="/skolpaket?sprak={'sv' if l == 'sv' else 'en'}">{kn}</a></p>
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
    andra = pk.get('andra') or {}
    if not andra: print('OBS', slug, 'finns bara på ett språk: skriv %s.txt och kör scripts/trail/sprak.py' % ('sv' if slug.endswith('-trail') else 'en'))
    return dict(slug=slug, pfx=pk['pfx'], v=pk['v'], titel=g(r'<title>([^<]*)'), text=text[0].upper() + text[1:] + '.', andra=andra.get('namn') or g(r'<title>([^<]*)'), andratext=(lambda r: r[0].upper() + r[1:] + '.')(re.sub(r'^(quiz journey|frågeresa) ', '', andra.get('resa') or text)))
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
<link rel="stylesheet" href="/assets/startsidor/start.css?v=12">
</head>
<body>
'''
def alternativ(del_): return ''.join('<link rel="alternate" hreflang="%s" href="https://sverigesparet.com%s">\n' % (l, ('' if l == 'sv' else '/' + l) + del_ or '/') for l in SPRAK)
def stodsida(spar, l):
    a, k, ing, v, tack, alla_ = map(e, SPRAK[l]['stod']); n = len(spar)
    return huvud(dict(lang=l), a, SPRAK[l]['stod'][4], 'https://sverigesparet.com', ('' if l == 'sv' else l + '/') + 'stod', 'vretasparet', alternativ('/stod')) + topp(l, '/stod', False) + f'''<main class="start vc">
  <header>
    <p class="mono kicker">{k}</p>
    <h1>{a}</h1>
    <p class="ingress">{ing}</p>
  </header>
  <section class="del" id="onska">
    <h2>{v}</h2>
    <p>{tack}</p>
    <div data-stod></div>
  </section>
{koer(l)}  <footer class="fot"><p class="fotlankar"><a href="{adr(l)}">{alla_.format(n=n)}</a></p>{fot(l)}</footer>
</main>
{skript(l)}
</body>
</html>
'''
def kortlista(spar, l, spela):
    return '\n'.join('    <li%s><a href="/%s"><img src="/assets/startsidor/%s.jpg?v=%d" width="640" height="360" alt="" %s><span><b lang="%s"><bdi>%s</bdi></b><small>%s</small><i>%s</i></span></a></li>'
        % (' class="sasong"' if x['slug'] in FORST else '', x['slug'], x['slug'], VERSION.get(x['slug'], 1), 'loading="lazy"' if i > 2 else '', 'sv' if l == 'sv' else 'en', e(namn(x, l)),
           e(TEXTER.get(x['slug'], {}).get(l) or (x['text'] if namn(x, l) == x['titel'] else x['andratext'])), e(spela)) for i, x in enumerate(spar))
def sasong(spar, l, spela):   # tom när ingen säsong pågår
    xs = [x for x in spar if x['slug'] in FORST]
    return '  <ul class="spar" data-grupp="spela">\n%s\n  </ul>\n' % kortlista(xs, l, spela) if xs else ''
def fot(l): return '<a class="avs" href="https://vretacollective.com/">%s<span>%s <em lang="sv">Vreta Collective</em></span></a><p class="mono kred" lang="en" dir="ltr">Direction, Ideas, text and design by MS, editing and generation by AI</p>' % (PRICKAR, e(SPRAK[l]['fran']))
def sida_sv(spar, l):
    t = SPRAK[l]; n = len(spar); g = t['genvag']; sa = ''.join('<li><b>%s</b> %s</li>' % (e(a), e(b)) for a, b in t['sa'])
    not_ = '      <p class="sprakrad">%s <a href="https://trailofplaces.com/%s" lang="en"><bdi>Trail of Places</bdi></a></p>\n' % (e(t['not']), 'sv' if l == 'sv' else '') if t['not'] else ''
    hjaltekarta, narkartor, trakter = kartor(spar, l)
    rader = ''.join('  <h3 class="trakt t-%s"><i aria-hidden="true"></i>%s <small>%s</small></h3>\n%s' % (k, e(titel), e(nn.format(n=len(xs))), affischer(xs, l, t['spela'], 't-' + k)) for k, titel, nn, xs in trakter)
    return huvud(dict(lang=l), 'Sverigespåret', t['beskr'].format(n=n), 'https://sverigesparet.com', '' if l == 'sv' else l, 'vretasparet', alternativ('')) + topp(l) + f'''<main class="start vc" data-vy="spela">
  <header class="hjalte" id="spela" data-grupp="spela karta">
    <div class="h-text">
      <p class="mono kicker">{e(t['kicker'].format(n=n))}</p>
      <h1 lang="sv"><bdi>Sverige<em>spåret</em></bdi></h1>
      {BAND}
      <p class="ingress">{e(t['ingress'])}</p>
{not_}      <p class="h-knappar"><a class="stor" href="#alla">{e(t['sa'][0][0])}</a> <a class="stor kant" href="#dagens">{e(t['dagens'][0])}</a></p>
      <ol class="sa">{sa}</ol>
    </div>
{hjaltekarta}  </header>
{sasong(spar, l, t['spela'])}  <section data-grupp="spela" class="del" id="dagens" hidden>
    <h2>{e(t['dagens'][0])}</h2>
    <p>{e(t['dagens'][1])}</p>
    <div id="dagensruta"></div>
  </section>
  <section data-grupp="spela" class="del" id="alla">
  <h2>{e(t['rubrik'])}</h2>
{rader}  </section>
{grupp(tema(l), 'spela')}{grupp(narkartor, 'karta')}{grupp(resepass(spar, l), 'pass')}{grupp(kvall(spar, l) + ortskamp(spar, l) + skola(l) + tips(spar, l), 'sallskap')}{grupp(brev(l) + onska(l), 'mer')}  <footer class="fot"><p class="fotlankar"><a href="#onska">{e(g[1])}</a> · <a href="#ko">{e(g[0])}</a> · <a href="#brev">{e(g[2])}</a> · <a href="{adr(l, '/stod')}">{e(g[3])}</a> · <a href="https://trailofplaces.com/{'sv' if l == 'sv' else ''}" lang="en">USA: Trail of Places</a></p>{fot(l)}</footer>
</main>
{skript(l, [x for x in spar if x['slug'] not in FORST])}
</body>
</html>
'''
def sida_en(spar, l='en'):
    t = T['ensv' if l == 'sv' else 'en']; n = len(spar); sa = ''.join('<li><b>%s</b> %s</li>' % (e(a), e(b)) for a, b in t['sa'])
    return huvud(t, t['titel'], t['beskr'].format(n=n), 'https://' + SAJT['en'], 'sv' if l == 'sv' else '', 'chicago-trail') + f'''<main class="start">
  <header>
    <nav class="sprak" aria-label="Language"><a href="/trailofplaces" lang="en" hreflang="en"{' aria-current="page"' if l == 'en' else ''}>English</a> <a href="/trailofplaces/sv" lang="sv" hreflang="sv"{' aria-current="page"' if l == 'sv' else ''}>Svenska</a></nav>
    <p class="mono kicker">{t['kicker'].format(n=n)}</p>
    <h1>{t['h1']}</h1>
    <p class="ingress">{e(t['ingress'])}</p>
    <ol class="sa">{sa}</ol>
  </header>
  <h2>{t['rubrik']}</h2>
  <ul class="spar">
{kortlista(sorted(spar, key=lambda x: namn(x, l)), l, t['spela'])}
  </ul>
  <footer><a href="{t['lank']}">{t['andra']}</a></footer>
</main>
</body>
</html>
'''
FORST = []   # säsongens quiz ligger överst; töm listan när säsongen är över
def ordna(x): return [0 if x['slug'] in FORST else 1] + [SV.index(c) if c in SV else 99 for c in x['titel'].lower()]
alla = {'sv': sorted((las(pathlib.Path(p).parent.name) for p in glob.glob(str(ROT / '*sparet/innehall*')) + glob.glob(str(ROT / '*sparet/spela.html'))), key=ordna),
        'en': sorted((las(pathlib.Path(p).parent.name) for p in glob.glob(str(ROT / '*-trail/spela.html'))), key=lambda x: x['titel'])}
red = []
def spellankar(text, l):   # spelen öppnas på sidans språk: svenska på svenska sidor, annars engelska
    return re.sub(r'href="/([a-z-]+(?:sparet|-trail))"', lambda m: m[0] if m[1] == 'sverigesparet' else 'href="/%s?sprak=%s"' % (m[1], 'sv' if l == 'sv' else 'en'), text)
def skriv(vag, text):
    text = spellankar(text, re.search(r'<html lang="(\w+)"', text)[1])
    (ROT / vag).mkdir(parents=True, exist_ok=True); (ROT / vag / 'index.html').write_text(text, encoding='utf-8')
for sp, spar in alla.items():
    t = T[sp]; har = [{'type': 'host', 'value': SAJT[sp]}]
    if sp == 'sv': red.append(dict(source='/', has=har + [{'type': 'header', 'key': 'x-vercel-ip-country', 'value': 'US'}], destination=adr('en'), permanent=False))   # i USA är engelska standard
    red.append(dict(source='/', has=har, destination='/' + t['sida'], permanent=False))
    if sp == 'en':
        skriv(t['sida'], sida_en(spar)); skriv(t['sida'] + '/sv', sida_en(spar, 'sv')); red.append(dict(source='/sv', has=har, destination='/trailofplaces/sv', permanent=False))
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
