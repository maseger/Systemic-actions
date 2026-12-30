#!/usr/bin/env python3
"""Samlar förlagor (foton) från Wikimedia Commons på ett ark, för att beskriva och granska quizbilder.
    python3 scripts/trail/forlagor.py <ut.jpg> "sökning" "Category:Namn" "sv:artik=Artikelnamn" ...
        en rad per sökning, fem foton per rad; artik= tar bilderna i en Wikipedia-artikel (sv, en …)
    python3 scripts/trail/forlagor.py <ut.jpg> --stor "Filnamn 1.jpg" "Filnamn 2.jpg" ...   valda foton i större format
Skriver filnamnen med nummer. Fotona används bara som underlag: de sparas inte i repot. Notera de valda i innehall.py (referens)."""
import io, json, sys, time, urllib.error, urllib.parse, urllib.request
from PIL import Image, ImageDraw
UA = {'User-Agent': 'systemicactions-trail/1.0'}
def hamta(u):
    for i in range(7):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503): raise
            time.sleep(min(60, int(e.headers.get('Retry-After') or 0) or 4 * 2 ** i))
    raise SystemExit('Commons svarar 429: vänta och kör igen')
def api(sajt='commons.wikimedia', **p):
    p.update(action='query', format='json', prop='imageinfo', iiprop='url|mime', iiurlwidth=p.pop('bredd'))
    for i in range(5):
        j = json.loads(hamta('https://%s.org/w/api.php?' % sajt + urllib.parse.urlencode(p))); time.sleep(1.2)
        if 'error' not in j: break
        print('  fel:', j['error'].get('info', '')[:120]); time.sleep(8 * (i + 1))
    s = list((j.get('query') or {}).get('pages', {}).values())
    return [(x['title'].split(':', 1)[1], x['imageinfo'][0]['thumburl']) for x in sorted(s, key=lambda a: a.get('index', 0)) if x.get('imageinfo') and x['imageinfo'][0]['mime'] in ('image/jpeg', 'image/png')]
ut, arg = sys.argv[1], sys.argv[2:]
stor = arg[0] == '--stor'
if stor: rader = [api(titles='|'.join('File:' + a for a in arg[1:]), bredd=960)]; rader = [rader[0][i:i + 3] for i in range(0, len(rader[0]), 3)]; namn = [''] * len(rader); W, H = 533, 400
else:
    W, H, rader, namn = 320, 230, [], arg
    for a in arg:
        if a.startswith('Category:'): r = api(generator='categorymembers', gcmtitle=a, gcmtype='file', gcmlimit=30, bredd=330)
        elif a[2:9] == ':artik=': r = api(sajt=a[:2] + '.wikipedia', generator='images', titles=a[9:], gimlimit=50, bredd=330)
        else: r = api(generator='search', gsrnamespace=6, gsrsearch=a + ' filetype:bitmap', gsrlimit=8, bredd=330)
        rader.append(r[:15] if ':artik=' in a else r[:: max(1, len(r) // 5)][:5] if a.startswith('Category:') else r[:5])
if not stor:   # tomma rader bort, långa rader delas
    nytt = [(namn[i], r[j:j + 5]) for i, r in enumerate(rader) for j in range(0, len(r), 5)]; [print('tom:', namn[i]) for i, r in enumerate(rader) if not r]
    namn, rader = [a for a, _ in nytt], [b for _, b in nytt]
kol = 3 if stor else 5; rader or sys.exit('inga foton'); im = Image.new('RGB', (W * kol, (H + 16) * len(rader)), 'white'); d = ImageDraw.Draw(im); n = 0
for y, r in enumerate(rader):
    print('#', namn[y])
    for x, (t, u) in enumerate(r):
        n += 1; print(n, t)
        try: b = Image.open(io.BytesIO(hamta(u))).convert('RGB')
        except Exception as e: print('  kunde inte hämtas', e); continue
        b.thumbnail((W - 4, H)); im.paste(b, (x * W, y * (H + 16) + 16)); d.text((x * W + 3, y * (H + 16) + 3), '%d %s' % (n, t[:46]), fill='black'); time.sleep(.4)
im.save(ut, quality=86)
