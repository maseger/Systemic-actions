#!/usr/bin/env python3
"""Kartan före slutställningen: koordinater (Nominatim), akvarellrutor (Stamen via Cooper Hewitt), karta.jpg och karta.js.

    python3 scripts/trail/karta.py <slug> <PREFIX> punkter.json [prov.jpg]

punkter.json: en post per plats i spårets ordning, antingen en söksträng för Nominatim eller [lat, lon] (eget val).
Skriver assets/<slug>/bild/karta.jpg och karta.js, och en provbild med numrerade punkter om en fjärde sökväg ges.
"""
import io, json, math, pathlib, sys, time, urllib.parse, urllib.request
from PIL import Image, ImageDraw
ROT = pathlib.Path(__file__).resolve().parent.parent.parent
slug, pfx, fil = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3])
UA = {'User-Agent': 'systemicactions-trail/1.0'}
def hamta(u, forsok=5):
    for n in range(forsok):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read()
        except Exception:
            if n == forsok - 1: raise
            time.sleep(1.5 * (n + 1))
punkter, cache = [], fil.with_suffix('.koord.json')
kand = json.load(open(cache)) if cache.exists() else {}
for p in json.load(open(fil)):
    if isinstance(p, list): punkter.append((p[0], p[1], 'eget val')); continue
    if p not in kand:
        r = json.loads(hamta('https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=' + urllib.parse.quote(p))); time.sleep(1.1)
        if not r: sys.exit('Nominatim hittar inte: ' + p)
        kand[p] = [float(r[0]['lat']), float(r[0]['lon']), r[0]['display_name']]; json.dump(kand, open(cache, 'w'), ensure_ascii=False, indent=1)
    punkter.append((kand[p][0], kand[p][1], kand[p][2]))
def xy(lat, lon, z):
    n = 256 * 2 ** z; return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
F = 16 / 9
for z in range(15, 5, -1):
    P = [xy(a, b, z) for a, b, _ in punkter]
    x0, x1, y0, y1 = min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P)
    w, h = (x1 - x0) / 0.76, (y1 - y0) / (0.84 if z == 6 else 0.72)   # luft runt punkterna; mindre när kartan är ett helt land
    w, h = max(w, h * F, 900), max(h, w / F, 900 / F)
    if w <= 2600: break
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; vx, vy = cx - w / 2, cy - h / 2
bild = Image.new('RGB', (round(w), round(h)), '#d9d2c0')
for tx in range(int(vx // 256), int((vx + w) // 256) + 1):
    for ty in range(int(vy // 256), int((vy + h) // 256) + 1):
        try: bild.paste(Image.open(io.BytesIO(hamta('https://watercolormaps.collection.cooperhewitt.org/tile/watercolor/%d/%d/%d.jpg' % (z, tx, ty)))).convert('RGB'), (round(tx * 256 - vx), round(ty * 256 - vy)))
        except Exception as e: print('ruta saknas', z, tx, ty, e)
bild = bild.resize((1600, 900), Image.LANCZOS)
A = ROT / 'assets' / slug; bild.save(A / 'bild' / 'karta.jpg', quality=82, progressive=True)
proc = [[100 * (p[0] - vx) / w, 100 * (p[1] - vy) / h] for p in P]
# Punkter som hamnar på varandra (en tät stadskärna) skjuts isär tills siffrorna går att läsa; flytten är högst några procent av bilden.
MIN = 3.4
for varv in range(200):
    rort = False
    for i in range(len(proc)):
        for j in range(i + 1, len(proc)):
            dx, dy = proc[j][0] - proc[i][0], (proc[j][1] - proc[i][1]) / F; d = math.hypot(dx, dy)
            if d < MIN:
                if d < 1e-6: dx, dy, d = 0.01 * (j - i), 0.01, 0.014
                k = (MIN - d) / 2 / d + 0.01; proc[i][0] -= dx * k; proc[i][1] -= dy * k * F; proc[j][0] += dx * k; proc[j][1] += dy * k * F; rort = True
    if not rort: break
proc = [[round(x, 2), round(y, 2)] for x, y in proc]
(A / 'karta.js').write_text('/* Kartan före slutställningen. Punkterna är procent av bildens bredd och höjd, räknade ur platsernas koordinater (OpenStreetMap); punkter som låg på varandra är isärskjutna. */\nwindow.%s_KARTA = %s;\n' % (pfx, json.dumps({'bild': 'karta', 'forhallande': 1.7778, 'punkter': proc})))
for i, (a, b, n) in enumerate(punkter): print('%2d  %.5f, %.5f  %s' % (i + 1, a, b, n[:90]))
print('zoom', z, 'storlek', bild.size)
if len(sys.argv) > 4:
    d = ImageDraw.Draw(bild)
    for i, (px, py) in enumerate(proc):
        x, y = px * 16, py * 9; d.ellipse((x - 16, y - 16, x + 16, y + 16), fill='#b4532a', outline='white', width=3); d.text((x - 6 if i < 9 else x - 11, y - 8), str(i + 1), fill='white')
    bild.save(sys.argv[4], quality=75)
