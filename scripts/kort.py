#!/usr/bin/env python3
"""Presentationskort för ett ortsspår: 1080 x 1350 px (Facebook, Instagram 4:5).

Mallen är Vretaspårets kort och ligger i designsystemet Ortsspåren (komponenten Presentationskort).
Allt läses ur spårets egen sida, så kortet följer sidan:
  rubrik   = <title>
  bild     = og:image, men akvarellen (-a) i stället för fotot (-f)
  ingress  = og:description utan första och sista meningen
Kör från repots rot:
  python3 scripts/kort.py vretasparet
  python3 scripts/kort.py alla
  python3 scripts/kort.py sodersparet --bild slottet-a --ingress "Hur väl kan du stan? ..."
Skriver assets/<slug>/bild/kort.jpg. Kräver: pip install qrcode pillow playwright (+ chromium).
"""
import argparse, base64, glob, html as H, io, json, os, re, sys
import qrcode
from PIL import Image
from playwright.sync_api import sync_playwright

SV = dict(kicker='En frågeresa i tio delar · gratis i webbläsaren', fraga='Hur väl kan du {}? Tio platser ',
          rader=[('Vart är vi på väg?', 'Fem ledtrådar, 10 till 2 poäng'), ('Tre frågor', 'om platsen, 60 sekunder'),
                 ('Spela själv', 'eller tävla i sällskap framför tv:n')])
EN = dict(kicker='A quiz journey in ten parts · free online', fraga='How well do you know {}? Ten stops ',
          rader=[('Where are we going?', 'Five clues, 10 to 2 points'), ('Three questions', 'about the place, 60 seconds'),
                 ('Play solo', 'or compete in a group around the TV')])
VAD = {'nyarssparet': 'året som gick', 'sodersparet': 'stan', 'ostermalmssparet': 'stan', 'norrmalmssparet': 'stan', 'gotlandssparet': 'ön', 'lidingosparet': 'ön'}

# Kortets färger följer spårets tema ("tema" i paket.json, färgerna i assets/spar/motor/tema.css). Grönt om inget sägs.
FARG = {None: dict(grund='#183229', rgb='24,50,41', ljus='#E0A57A', text='#ECE7DC', papper='#F1EDE4'),
        'nyar': dict(grund='#12264A', rgb='18,38,74', ljus='#9CCBF5', text='#EAF1FA', papper='#F0F5FB')}
def farg(slug):
    p = f'assets/{slug}/paket.json'; return FARG[json.load(open(p, encoding='utf-8')).get('tema') if os.path.exists(p) else None]

def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
def meta(s, n): return H.unescape(re.search(n + r'" content="([^"]*)', s).group(1))

def uppgifter(slug, bild=None, ingress=None):
    s = open(f'{slug}/index.html', encoding='utf-8').read()
    titel = H.unescape(re.search(r'<title>([^<]*)', s).group(1))
    en = slug.endswith('-trail'); T = EN if en else SV
    if en: bas, svans = titel.rsplit(' ', 1)[0] + ' ', titel.rsplit(' ', 1)[1]
    else: bas, svans = titel[:-6], 'spåret'
    bild = bild or re.sub(r'-f$', '-a', re.search(r'bild/([\w-]+)\.jpg', meta(s, 'og:image')).group(1))
    if not ingress:
        d = meta(s, 'og:description')
        if en: rest = re.sub(r'^A quiz journey ', '', d.split(', in ten parts')[0]); ingress = T['fraga'].format('the city') + rest + '.'
        else: rest = re.sub(r'^En frågeresa i tio delar ', '', d.split(' Spela själv')[0]); ingress = T['fraga'].format(VAD.get(slug, 'trakten')) + rest
    return dict(slug=slug, titel=titel, bas=bas, svans=svans, bild=bild, ingress=ingress, T=T)

def sida(u):
    F = 'assets/fonts/'; T = u['T']; C = farg(u['slug'])
    q = qrcode.QRCode(border=2, box_size=10, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data('https://systemicactions.com/' + u['slug']); q.make()
    bio = io.BytesIO(); q.make_image(fill_color=C['grund'], back_color=C['papper']).save(bio, 'PNG')
    n = len(u['titel']); h1 = 150 if n <= 12 else 128 if n <= 14 else 108 if n <= 17 else 92
    adr = 'systemicactions.com/' + u['slug']; apx = min(33, int(700 / (len(adr) * 0.6)))
    rader = '<br>'.join(f'<b>{H.escape(a)}</b> {H.escape(b)}' for a, b in T['rader'])
    return f"""<html><head><meta charset=utf-8><style>
@font-face{{font-family:N;src:url(data:font/woff2;base64,{b64(F+'newsreader-latin-500-normal.woff2')});font-weight:500}}
@font-face{{font-family:N;src:url(data:font/woff2;base64,{b64(F+'newsreader-latin-400-normal.woff2')});font-weight:400}}
@font-face{{font-family:N;src:url(data:font/woff2;base64,{b64(F+'newsreader-latin-400-italic.woff2')});font-weight:400;font-style:italic}}
@font-face{{font-family:M;src:url(data:font/woff2;base64,{b64(F+'ibm-plex-mono-latin-400-normal.woff2')})}}
*{{box-sizing:border-box}}
body{{margin:0;width:1080px;height:1350px;background:{C['grund']};color:{C['text']};font-family:N,serif;position:relative;overflow:hidden}}
.bild{{height:600px;background:url(data:image/jpeg;base64,{b64(f"assets/{u['slug']}/bild/{u['bild']}.jpg")}) center/cover}}
.ton{{position:absolute;top:440px;left:0;right:0;height:160px;background:linear-gradient(rgba({C['rgb']},0),{C['grund']})}}
.text{{padding:0 80px}}
.kicker{{font-family:M;font-size:25px;letter-spacing:.14em;color:{C['ljus']};text-transform:uppercase;margin:14px 0 0;white-space:nowrap}}
h1{{font-weight:500;font-size:{h1}px;line-height:1;margin:{34 if u['titel'][0] in 'ÅÄÖ' else 6}px 0 0;letter-spacing:-.01em;white-space:nowrap}} h1 em{{font-style:italic;font-weight:400;color:{C['ljus']}}}
.ingress{{font-size:42px;line-height:1.32;margin:30px 0 0}}
.rader{{font-size:32px;line-height:1.5;margin:34px 0 0;max-width:700px}} .rader b{{font-weight:400;color:{C['ljus']}}}
.adress{{position:absolute;left:80px;bottom:84px;font-family:M;font-size:{apx}px;color:{C['text']}}}
.qr{{position:absolute;right:80px;bottom:44px;width:190px;height:190px;border-radius:14px;background:{C['papper']}}}
</style></head><body><div class=bild></div><div class=ton></div><div class=text>
<p class=kicker>{H.escape(T['kicker'])}</p>
<h1>{H.escape(u['bas'])}<em>{H.escape(u['svans'])}</em></h1>
<p class=ingress>{H.escape(u['ingress'])}</p>
<p class=rader>{rader}</p>
</div><div class=adress>systemicactions.com/{u['slug']}</div>
<img class=qr src="data:image/png;base64,{base64.b64encode(bio.getvalue()).decode()}">
</body></html>"""

KOLL = """(()=>{const r=s=>document.querySelector(s).getBoundingClientRect(); const f=[];
if(r('.rader').bottom>r('.adress').top-14) f.push('texten krockar med adressen: korta ingressen');
if(r('.rader').right>r('.qr').left-16&&r('.rader').bottom>r('.qr').top) f.push('raderna går in i QR-koden');
if(document.querySelector('h1').scrollWidth>920) f.push('rubriken är för bred');
if(document.querySelector('.kicker').scrollWidth>920) f.push('överraden är för bred');
if(r('.adress').right>r('.qr').left-20) f.push('adressen går in i QR-koden'); return f;})()"""

def rendera(slugs, bild=None, ingress=None, utdir=None):
    fel = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={'width': 1080, 'height': 1350})
        for slug in slugs:
            u = uppgifter(slug, bild, ingress); pg.set_content(sida(u)); pg.wait_for_timeout(500)
            f = pg.evaluate(KOLL)
            if f: fel[slug] = f
            ut = f'{utdir}/{slug}-kort.jpg' if utdir else f'assets/{slug}/bild/kort.jpg'
            Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(ut, quality=88, optimize=False)
            print(slug, '->', ut, '|', u['bild'], '|', u['ingress'], '|', 'FEL: ' + '; '.join(f) if f else 'ok')
        br.close()
    return fel

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('slug'); p.add_argument('--bild'); p.add_argument('--ingress'); p.add_argument('--ut')
    a = p.parse_args()
    slugs = sorted(d for d in glob.glob('*sparet') + glob.glob('*-trail') if os.path.isfile(d + '/index.html')) if a.slug == 'alla' else [a.slug]
    sys.exit(1 if rendera(slugs, a.bild, a.ingress, a.ut) else 0)
