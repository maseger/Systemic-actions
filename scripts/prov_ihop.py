#!/usr/bin/env python3
"""Provar Quizkväll och Ort mot ort lokalt med Playwright.   python3 scripts/prov_ihop.py [mapp för skärmbilder]
Quizkväll går mot den riktiga databasen (ett spel med slumpad kod, som i prov.py). Ort mot orts svar från databasen är påhittade här, så inga riktiga poäng ändras.
Direction, Ideas, text and design by MS, editing and generation by AI."""
import json, re, sys, datetime
from playwright.sync_api import sync_playwright
from provserver import starta
UT = sys.argv[1] if len(sys.argv) > 1 else '/tmp'; URL = starta(); fel = []; SPRAK = ['sv', 'en', 'es', 'fr', 'de', 'fi', 'ar']; VY = {'dator': (1280, 720), 'mobil': (390, 844)}
def se(v, t):
    if not v: fel.append(t); print('FEL', t)
def adr(l, d): return URL + '/sverigesparet' + ('' if l == 'sv' else '/' + l) + d
STALL = [dict(slug='nackasparet', antal=12, snitt=84.5), dict(slug='uppsalasparet', antal=7, snitt=79.2), dict(slug='vretasparet', antal=2, snitt=120)]
with sync_playwright() as pw:
    b = pw.chromium.launch(); skript = []
    def ny(vy='dator', **k):
        c = b.new_context(viewport=dict(zip(('width', 'height'), VY[vy])), locale='sv-SE', timezone_id='Europe/Stockholm', accept_downloads=True, **k); p = c.new_page(); p.on('pageerror', lambda e: skript.append(str(e))); return p
    def brett(p, vad): se(p.evaluate('document.documentElement.scrollWidth <= innerWidth'), vad + ': något sticker ut')
    for vy in VY:   # alla språk: inga fel, inget som sticker ut
        for l in SPRAK:
            for d in ('', '/kvall', '/match'):
                p = ny(vy); p.route('**/rpc/ortsstallning', lambda r: r.fulfill(json=STALL)); p.goto(adr(l, d) + ('#nackasparet.uppsalasparet' if d == '/match' else '')); p.wait_for_timeout(250); brett(p, '%s %s %s' % (vy, l, d))
                se('{' not in p.inner_text('main'), 'mall kvar i texten: %s %s' % (l, d))
                if d == '/match': se(p.locator('.snitt').count() == 2 and p.locator('#tabell li').count() == 2, 'match %s: ställning och tabell (bara orter med tre)' % l)
                if d and l in ('sv', 'ar'): p.screenshot(path='%s/%s-%s-%s.png' % (UT, d[1:], l, vy), full_page=True)
                p.context.close()
    p = ny(); p.route('**/rpc/ortsstallning', lambda r: r.abort()); p.goto(adr('sv', '/match')); p.wait_for_timeout(400); se(p.inner_text('#tabellfel').strip(), 'match: felet syns när databasen inte svarar')
    p.select_option('#orta', 'nackasparet'); p.select_option('#ortb', 'solnasparet'); se(p.url.endswith('#nackasparet.solnasparet'), 'match: valet i adressen'); se('Ingen har räknat' in p.inner_text('#sida'), 'match: tom ort')
    # Kvällen: fel, sedan rätt
    v = ny(); v.goto(adr('sv', '/kvall')); v.click('#kvallsform button'); se(v.inner_text('#formfel').strip(), 'kväll: felet visas')
    dag = datetime.date.today() + datetime.timedelta(days=14); v.select_option('#kspar', 'nackasparet'); v.fill('#kdag', dag.isoformat()); v.fill('#ktid', '19:00'); v.fill('#kvem', 'Åsa, <b>Bo</b>; & Co'); v.fill('#kvar', 'Hos oss; gatan 3, andra porten till vänster efter den stora eken vid ån'); v.click('#kvallsform button')
    v.wait_for_selector('#klar .inbjudan'); v.wait_for_timeout(300); v.screenshot(path=UT + '/klar.png', full_page=True); se(v.locator('#minakvallar li').count() == 1, 'kväll: listan över egna kvällar')
    with v.expect_download() as dl: v.click('#klar a[download]')
    raw = open(dl.value.path(), 'rb').read(); se(all(len(r) <= 75 for r in raw.split(b'\r\n')), 'ics: för lång rad'); ut = raw.decode().replace('\r\n ', ''); print(ut)
    start = datetime.datetime.combine(dag, datetime.time(19)).astimezone(__import__('zoneinfo').ZoneInfo('Europe/Stockholm')) if False else datetime.datetime(dag.year, dag.month, dag.day, 19, tzinfo=__import__('zoneinfo').ZoneInfo('Europe/Stockholm')).astimezone(datetime.timezone.utc)
    se('DTSTART:' + start.strftime('%Y%m%dT%H%M%SZ') in ut, 'ics: starttiden'); se('LOCATION:Hos oss\\; gatan 3\\, andra' in ut, 'ics: skiljetecken')
    host = v.get_attribute('#klar .kvallsknappar a[href*="#kvall="]', 'href'); lista = json.loads(v.evaluate('localStorage.getItem("sparkvall")')); lank = adr('sv', '/kvall') + '#' + lista[0]
    v.reload(); se(v.locator('#minakvallar li').count() == 1, 'kväll: listan finns kvar')
    gaster = []
    for vy, namn in (('mobil', 'Ann'), ('dator', 'Bo')):
        g = ny(vy); g.goto(lank); se('Åsa, <b>Bo</b>; & Co bjuder in' in g.inner_text('#gast'), 'inbjudan: namnet som text'); brett(g, 'inbjudan ' + vy); g.wait_for_timeout(300); g.screenshot(path='%s/inbjudan-%s.png' % (UT, vy), full_page=True)
        g.click('#gast a.knapp >> nth=0'); g.wait_for_selector('#namn', timeout=20000); g.wait_for_selector('.kvallsrad'); g.screenshot(path='%s/gast-%s.png' % (UT, vy)); g.fill('#namn', namn); g.click('#f-namn button'); g.wait_for_selector('#v-vanta:not([hidden])', timeout=20000); gaster.append(g)
    t = ny(); t.goto(host.replace('#', '&prov#')); t.wait_for_selector('.kvallsrad'); t.wait_for_timeout(1500); t.screenshot(path=UT + '/vard.png'); se(t.evaluate('document.getElementById("scen").scrollHeight <= innerHeight + 2'), 'värden: valet ryms på skärmen'); t.click('#valj-sallskap'); t.wait_for_function('document.querySelectorAll("#spelare li").length==2', timeout=30000); t.wait_for_timeout(1200); t.screenshot(path=UT + '/lobby.png')
    kod = re.search(r'#kvall=(\w+)', host)[1]; se(kod in t.inner_text('#kodruta'), 'värden: koden'); t.reload(); t.wait_for_timeout(1500); se(kod in t.text_content('#kodruta'), 'värden: koden finns kvar efter omladdning')
    t.goto(host.replace('#', '&prov#')); t.click('#valj-sallskap'); t.wait_for_function('document.querySelectorAll("#spelare li").length==2', timeout=30000); t.click('#starta'); gaster[0].wait_for_selector('#v-plats:not([hidden])', timeout=60000); print('spelet startar för gästen')
    q = ny('mobil'); q.goto(host.replace('#', '&prov#')); q.wait_for_timeout(1500); q.screenshot(path=UT + '/vard-mobil.png', full_page=True); brett(q, 'värden på mobil')
    g = ny(); g.goto(adr('sv', '/kvall') + '#k=ABC&s=nackasparet&t=1'); se('inte hel' in g.inner_text('#gast'), 'trasig länk'); g.goto(adr('sv', '/kvall') + '#k=ABCDEF&s=nackasparet&t=29000000&l=sv'); g.wait_for_timeout(200); se('redan varit' in g.inner_text('#gast'), 'gammal kväll')
    # Räkna in poängen: slutläget på en mobil, med påhittad databas
    for vy, l in (('mobil', 'sv'), ('dator', 'en')):
        m = ny(vy); sant = []; svar = [500, 201]
        lage = dict(fas='slut', spel=1, stallning=[['Ann', 91], ['Bo', 40]], **{'del': 10})
        m.route('**/rest/v1/vretasparet_spel*', lambda r: r.fulfill(json=[dict(lage=lage)])); m.route('**/rest/v1/ortspoang', lambda r: (sant.append(r.request.post_data_json), r.fulfill(status=svar.pop(0), body='')))
        m.add_init_script('localStorage.setItem("nackasparet-PROV", JSON.stringify({namn: "Ann", spel: 1}))'); m.goto(URL + '/nackasparet/spela?k=PROV&sprak=' + l); m.wait_for_selector('#ortsmatch button', timeout=20000)
        m.click('#ortsmatch button'); m.wait_for_function('/igen|again/.test(document.getElementById("ortsmatch").textContent)'); m.click('#ortsmatch button'); m.wait_for_selector('#ortsmatch a'); se(sant == [dict(slug='nackasparet', poang=91)] * 2, 'räkna in: %s' % sant); m.locator('#passrad').scroll_into_view_if_needed(); m.screenshot(path='%s/raknat-%s.png' % (UT, vy)); brett(m, 'räkna in')
        m.reload(); m.wait_for_selector('#ortsmatch a', timeout=20000); se(m.locator('#ortsmatch button').count() == 0, 'räkna in: en gång i månaden')
    se(not skript, 'skriptfel: %s' % skript[:3]); b.close()
print('PROV ihop', 'OK' if not fel else '%d FEL' % len(fel))
