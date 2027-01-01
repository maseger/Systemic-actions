#!/usr/bin/env python3
"""Provkör ett spår (engelskt eller svenskt) lokalt med Playwright (?prov = snabbt och tyst).
    python3 scripts/trail/prov.py <slug> [grupp] [mobil] [intesolo] [andra]      andra = spårets andra språk
Kontrollerar att alla ljud- och bildfiler finns, spelar solo på dator (1280×720) och mobil (390×844) genom alla tio delar,
ser att kartvyn har tio punkter och tio namn, att Dela quizen finns, och (med 'grupp') ett gruppspel med skärm och två mobiler."""
import asyncio, functools, http.server, json, os, pathlib, re, sys, threading
from playwright.async_api import async_playwright
ROT = pathlib.Path(__file__).resolve().parent.parent.parent
slug = sys.argv[1]; A = ROT / 'assets' / slug; ANDRA = 'andra' in sys.argv; TEMA = 'SparTema' in (A / 'sek.js').read_text(); SV = (json.loads((A / 'paket.json').read_text())['sprak'] == 'sv') != ANDRA; SP = ('sv' if SV else 'en') if ANDRA else ''; SLUT = 'Slutställning' if SV else 'Final standings'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def translate_path(self, path):
        p = path.split('?')[0].rstrip('/')
        f = pathlib.Path(super().translate_path(p or '/'))
        if f.is_dir() and (f / 'index.html').exists(): return str(f / 'index.html')
        if not f.exists() and f.with_suffix('.html').exists(): return str(f.with_suffix('.html'))
        return str(f)
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(ROT))); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start(); URL = 'http://127.0.0.1:%d/%s' % (port, slug)
fel = []; Q = '&sprak=' + SP if SP else ''
js = (A / ('innehall.%s.js' % SP if SP else 'innehall.js')).read_text(); delar = json.JSONDecoder().raw_decode(js[js.index('['):])[0]
sek = json.loads(re.search(r'= (\{.*\});', (A / 'sek.js').read_text())[1])
vantade = ([] if TEMA else ['intro', 'valkommen', 'slut']) + ['d%d_%s' % (n, x) for n in range(1, 11) for x in (10, 8, 6, 4, 2, 'plats', 'fragor', 'facit')]
for k in vantade:
    if TEMA: continue   # temaresorna lånar klippen, se nedan
    if not (A / 'ljud' / (k + '.mp3')).exists() or (A / 'ljud' / (k + '.mp3')).stat().st_size < 4000: fel.append('ljud saknas: ' + k)
    if k not in sek and k != 'valkommen': fel.append('sek saknas: ' + k)
for d in delar:
    for s in ('-a', '-f'):
        if not os.path.exists(os.path.normpath(A / 'bild' / (d['id'] + s + '.jpg'))): fel.append('bild saknas: ' + d['id'] + s)
    for s in ('-10-a', '-8-a', '-6-a', '-4-a') if d.get('vyer') else ():
        if not os.path.exists(os.path.normpath(A / 'bild' / (d['id'] + s + '.jpg'))): fel.append('bild saknas: ' + d['id'] + s)
for f in ([] if TEMA else ['bild/karta.jpg']) + ['karta.js', 'innehall.js', 'sek.js', 'paket.json']:
    if not (A / f).exists(): fel.append('fil saknas: ' + f)
for f in ['tv.js', 'tv.css', 'mobil.js', 'dela.js']:
    if (A / f).exists(): fel.append('spåret har en egen kopia av motorn (%s): kör paket.py' % f)
for n in range(1, 17):
    if not (ROT / ('assets/%s/omg-%02d.jpg' % (slug + '/bild' if slug.endswith('sparet') else 'trail/omg', n))).exists(): fel.append('omg saknas: %d' % n)
for h in (ROT / slug / 'index.html', ROT / slug / 'spela.html'):
    for u in re.findall(r'(?:src|href)="(/[^"?]+)', h.read_text()):
        if not (ROT / u.lstrip('/')).exists(): fel.append('%s pekar på %s som saknas' % (h.name, u))

if TEMA:   # varje klipp som sek.js och sek.en.js pekar på ska finnas, och tiopoängsklippet ska komma från rätt del
    import subprocess
    for f in ('sek.js', 'sek.en.js'):
        kod = 'global.window=global;global.document={getElementById:()=>null};eval(require("fs").readFileSync(%s,"utf8"));console.log(JSON.stringify(%s.map(n=>[n,SparTema.ljud(n)])))' % (json.dumps(str(A / f)), json.dumps(vantade))
        for n, u in json.loads(subprocess.run(['node', '-e', kod], capture_output=True, text=True, check=True).stdout):
            if not u or not (ROT / u.lstrip('/')).exists(): fel.append('%s: klipp saknas: %s %s' % (f, n, u))
            if n.endswith('_10') and not u.endswith(n + '.mp3'): fel.append('%s: fel delnummer: %s %s' % (f, n, u))

async def frys(p, val, namn, vad):   # pausar från skärmen och ser att det som mäts står still i fem sekunder
    await p.click('#pausknapp'); await p.wait_for_selector('#pausruta:not([hidden])'); a = await p.evaluate(val); await p.wait_for_timeout(5000); b = await p.evaluate(val)
    if a != b: fel.append('%s: pausen fryser inte %s (%s blev %s)' % (namn, vad, a, b))

async def solo(pw, bredd, hojd, namn):
    b = await pw.chromium.launch(); c = await b.new_context(viewport={'width': bredd, 'height': hojd}); p = await c.new_page()
    skript = []; p.on('pageerror', lambda e: skript.append(str(e))); saknas = []
    p.on('response', lambda r: saknas.append(r.url) if r.status >= 400 and '127.0.0.1' in r.url else None)
    await p.goto(URL + '?prov' + Q + '#utmaning=87.Eva'); await p.click('#valj-solo'); await p.fill('#solonamn', 'Test'); await p.click('#solostart')
    karta = None
    for d in range(1, 11):
        await p.wait_for_selector('#v-fraga:not([hidden])', timeout=60000)
        await p.wait_for_function('document.getElementById("niva").textContent=="6" && !document.getElementById("solosvar").disabled', timeout=60000)
        if d == 1:
            await frys(p, 'document.getElementById("niva").textContent', namn, 'ledtrådarna')
            if namn == 'solo dator': await p.screenshot(path='/tmp/%s-paus.png' % slug)
            await p.click('#pausslut')
        await p.fill('#solosvar', delar[d - 1]['plats'] if d % 2 else 'wrong answer'); await p.keyboard.press('Enter')
        await p.wait_for_selector('#v-tre:not([hidden])', timeout=90000); await p.wait_for_selector('#st0', timeout=20000)
        await p.fill('#st0', delar[d - 1]['fragor'][0]['facit']); await p.fill('#st2', 'zzz')
        if d == 1: await frys(p, 'document.getElementById("klocka").textContent', namn, 'svarsklockan'); await p.keyboard.press('Space')
        await p.click('#soloklar') if await p.is_visible('#soloklar') else None
        await p.wait_for_selector('#v-tavla:not([hidden])', timeout=90000)
        if d == 1: await frys(p, 'document.getElementById("v-tavla").hidden', namn, 'facit'); await p.click('#pausknapp')
    await p.wait_for_selector('#v-karta:not([hidden])', timeout=120000)
    karta = await p.evaluate('({p: document.querySelectorAll(".kartpunkt").length, n: document.querySelectorAll("#kartlista li").length, bild: (document.querySelector("#kartruta img")||{}).naturalWidth||0})')
    await p.wait_for_function('document.getElementById("f-rubrik").textContent=="%s"' % SLUT, timeout=60000)
    tot = await p.evaluate('document.querySelector("#tavla tr:nth-child(2) td.tot").textContent')
    dela = await p.evaluate('!document.getElementById("dela").hidden')
    if karta['p'] != 10 or karta['n'] != 10 or karta['bild'] < (1000 if TEMA else 1200): fel.append('%s: kartvyn %s' % (namn, karta))
    if tot != '40': fel.append('%s: slutpoäng %s, väntade 40 (fem rätta platser på 6 poäng + tio rätta a-svar)' % (namn, tot))
    if not dela: fel.append('%s: delningsrutan visas inte' % namn)
    if not await p.evaluate('!!document.querySelector("#utmana button") && document.querySelector("#utmana .utmaning").textContent.indexOf("47") > 0'): fel.append('%s: Utmana en vän' % namn)
    st = await p.evaluate('({s: JSON.parse(localStorage.getItem("sparpass") || "{}")["%s"], r: (document.getElementById("passrad") || {}).textContent || ""})' % slug)
    if not st['s'] or st['s']['p'] != int(tot) or (slug.endswith('sparet') and ('stämpel' if SV else 'stamp') not in st['r']): fel.append('%s: stämpeln i resepasset %s' % (namn, st))
    if skript: fel.append('%s: skriptfel %s' % (namn, skript[:2]))
    if saknas: fel.append('%s: %d filer svarade inte, t.ex. %s' % (namn, len(saknas), saknas[0]))
    print(namn, 'klar: karta', karta, 'poäng', tot); await b.close()

async def start(pw):
    b = await pw.chromium.launch(); p = await b.new_page(viewport={'width': 1280, 'height': 720}); await p.goto(URL + '?' + Q[1:])
    q = await p.evaluate('({quiz: !document.getElementById("delaquiz").hidden && document.querySelectorAll("#delaquiz button").length, sv: /[åäö]/i.test(document.body.innerText.replace(/på svenska/i, '')), titel: document.title})')
    if not q['quiz']: fel.append('Dela quizen saknas på startsidan')
    if q['sv'] and not SV and slug.endswith('-trail'): fel.append('svensk text på startsidan')
    await p.screenshot(path='/tmp/%s-start.png' % slug); print('start', q); await b.close()

async def grupp(pw):
    b = await pw.chromium.launch(); tv = await b.new_page(viewport={'width': 1280, 'height': 720}); await tv.goto(URL + '?prov' + Q); await tv.click('#valj-sallskap')
    kod = (await tv.text_content('#kodruta')).split()[-1]; mob = []
    for namn in ('Ann', 'Bo'):
        m = await (await b.new_context(viewport={'width': 390, 'height': 844}, reduced_motion='reduce')).new_page(); await m.goto(URL + '/spela?k=' + kod + Q + ('&distans' if namn == 'Ann' else '')); await m.fill('#namn', namn); await m.click('#f-namn button'); mob.append(m)
    await tv.wait_for_function('document.querySelectorAll("#spelare li").length==2', timeout=30000); await tv.click('#starta')
    for d in range(1, 11):
        for i, m in enumerate(mob):
            await m.wait_for_selector('#v-plats:not([hidden])', timeout=90000); await m.wait_for_function('!document.getElementById("svar").disabled')
            if d == 1 and (await m.is_visible('#gledtrad') and await m.is_visible('#gbild1')) != (i == 0): fel.append('gruppspel: ledtråden ska synas på mobilen bara för den som spelar på distans')
            if d == 1 and i == 0: await m.screenshot(path='/tmp/%s-distans.png' % slug)
            await m.fill('#svar', delar[d - 1]['plats'] if i == 0 else 'wrong'); await m.click('#skicka')
        for i, m in enumerate(mob):
            await m.wait_for_selector('#v-tre:not([hidden])', timeout=90000); await m.wait_for_function('!document.getElementById("ta").disabled')
            if d == 1 and i == 0:
                await tv.wait_for_function('+document.getElementById("klocka").textContent < 6', timeout=60000); await tv.click('#pausknapp')
                for x in mob: await x.wait_for_selector('#pausrad:not([hidden])', timeout=15000)
                a = await m.text_content('#klocka'); await m.wait_for_timeout(8000)
                if a != await m.text_content('#klocka') or not await m.is_disabled('#ta') or await tv.is_visible('#v-tavla'): fel.append('gruppspel: mobilen eller skärmen gick vidare under pausen')
                await m.screenshot(path='/tmp/%s-paus-mobil.png' % slug); await tv.click('#pausslut'); await m.wait_for_function('!document.getElementById("ta").disabled')
            await m.fill('#ta', delar[d - 1]['fragor'][0]['facit'] if i == 0 else 'x'); await m.click('#skicka3')
    await tv.wait_for_function('document.getElementById("f-rubrik").textContent=="%s"' % SLUT, timeout=180000)
    rader = await tv.evaluate('[...document.querySelectorAll("#tavla tr")].slice(1).map(r=>[...r.children].map(c=>c.textContent).join("|"))')
    for m in mob:
        try: await m.wait_for_selector('#dela:not([hidden])', timeout=20000)   # mobilen hämtar slutläget med några sekunders mellanrum
        except Exception: fel.append('grupp: delningsrutan visas inte på mobilen')
        r = await m.evaluate('({s: JSON.parse(localStorage.getItem("sparpass") || "{}")["%s"], r: (document.getElementById("passrad") || {}).textContent || ""})' % slug)
        if not r['s'] or r['s']['p'] is None or (slug.endswith('sparet') and ('stämpel' if SV else 'stamp') not in r['r']): fel.append('grupp: stämpeln på mobilen %s' % r)
    print('grupp', rader)
    if not rader or not rader[0].startswith('1.|Ann|100|10|110'): fel.append('gruppspel: oväntad slutställning %s' % rader)
    await b.close()

async def mobil(pw):   # sällskap utan tv: värdens telefon läser upp och är med, två gäster ser ledtrådarna på sina egna
    b = await pw.chromium.launch(); vy = {'width': 390, 'height': 844}; skript = []
    async def ny():
        p = await (await b.new_context(viewport=vy, reduced_motion='reduce')).new_page(); p.on('pageerror', lambda e: skript.append(str(e))); return p   # hinner med provlägets korta tider, och prövar minskad rörelse
    v = await ny(); await v.goto(URL + '?prov' + Q); await v.screenshot(path='/tmp/%s-val.png' % slug, full_page=True); await v.click('#valj-mobil'); await v.fill('#solonamn', 'Eva'); await v.click('#solostart')
    adr = 'http://' + (await v.text_content('#adress')); gaster = []; await v.wait_for_timeout(1500)
    for namn in ('Eva', 'Ann', 'Bo'):   # Eva är upptaget
        m = await ny() if namn != 'Ann' else m
        await m.goto(adr) if namn != 'Ann' else None; await m.wait_for_timeout(1500); await m.fill('#namn', namn); await m.click('#f-namn button')
        if namn == 'Eva':
            if not (await m.text_content('#fel')).strip(): fel.append('mobilsällskap: gäst fick samma namn som värden')
        else: gaster.append(m)
    await v.wait_for_function('document.querySelectorAll("#spelare li").length==3', timeout=30000); await v.screenshot(path='/tmp/%s-qr.png' % slug, full_page=True); await v.click('#starta')
    for d in range(1, 11):
        for i, m in enumerate(gaster):
            await m.wait_for_selector('#v-plats:not([hidden])', timeout=90000); await m.wait_for_function('!document.getElementById("svar").disabled')
            if d == 1:
                if not (await m.text_content('#gledtrad')).strip() or await m.is_hidden('#gbild1'): fel.append('mobilsällskap: gästen ser inte ledtråden eller bilden')
                if i == 0: await m.wait_for_timeout(800); await m.screenshot(path='/tmp/%s-gast.png' % slug, full_page=True); await v.screenshot(path='/tmp/%s-vard.png' % slug, full_page=True)
            await m.fill('#svar', delar[d - 1]['plats'] if i == 0 else 'wrong'); await m.click('#skicka')
        await v.fill('#solosvar', delar[d - 1]['plats']); await v.keyboard.press('Enter')
        if d == 1: await gaster[0].wait_for_selector('#gbild2:not([hidden])', timeout=60000); await gaster[0].wait_for_timeout(500); await gaster[0].screenshot(path='/tmp/%s-gastfacit.png' % slug)
        for i, m in enumerate(gaster):
            await m.wait_for_selector('#v-tre:not([hidden])', timeout=90000); await m.wait_for_function('!document.getElementById("ta").disabled')
            await m.fill('#ta', delar[d - 1]['fragor'][0]['facit'] if i == 0 else 'x'); await m.click('#skicka3')
        await v.fill('#st0', delar[d - 1]['fragor'][0]['facit']); await v.fill('#st1', delar[d - 1]['fragor'][1]['facit'])
    await v.wait_for_function('document.getElementById("f-rubrik").textContent=="%s"' % SLUT, timeout=180000)
    rader = await v.evaluate('[...document.querySelectorAll("#tavla tr")].slice(1).map(r=>[...r.children].map(c=>c.textContent).join("|"))'); print('mobilsällskap', rader)
    if len(rader) != 3 or not any(re.search(r'\|Eva\|\d+\|20\|', r) for r in rader[:2]) or not any(re.search(r'\|Ann\|\d+\|10\|', r) for r in rader[:2]) or not rader[2].endswith('|Bo|0|0|0'): fel.append('mobilsällskap: oväntad slutställning %s' % rader)   # platspoängen beror på hur snabbt provet hinner skriva
    if skript: fel.append('mobilsällskap: skriptfel %s' % skript[:2])
    # tv-läget är liggande även när telefonen hålls upprätt
    t = await ny(); await t.goto(URL + '?' + Q[1:]); await t.click('#valj-sallskap'); await t.wait_for_timeout(400); r = await t.evaluate('(r=>[r.width,r.height])(document.getElementById("scen").getBoundingClientRect())'); await t.screenshot(path='/tmp/%s-tvstaende.png' % slug)
    if abs(r[0] / r[1] - 16 / 9) > .02: fel.append('tv-läget är inte liggande på upprätt telefon: %s' % r)
    await b.close()

async def main():
    async with async_playwright() as pw:
        await start(pw)
        if 'intesolo' not in sys.argv: await solo(pw, 1280, 720, 'solo dator'); await solo(pw, 390, 844, 'solo mobil')
        if 'grupp' in sys.argv: await grupp(pw)
        if 'mobil' in sys.argv: await mobil(pw)
asyncio.run(main())
for f in fel: print('FEL', f)
print('PROV', slug, 'OK' if not fel else '%d FEL' % len(fel))
