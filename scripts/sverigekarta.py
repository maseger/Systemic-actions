#!/usr/bin/env python3
"""Akvarellkartorna till Sverigekartan på startsidan: hela landet, Mälardalen och Stockholm.

    python3 scripts/sverigekarta.py

Hämtar rutor från Stamen/Cooper Hewitt och skriver assets/startsidor/karta-<id>.jpg. Behöver bara köras om när ett utsnitt i KARTOR ändras.
Punkterna läggs ut av scripts/startsidor.py ur assets/startsidor/orter.json. Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import io, math, pathlib, time, urllib.request
UT = pathlib.Path(__file__).resolve().parent.parent / 'assets/startsidor'
KARTOR = {  # väst, syd, öst, norr, zoom, bredd i bilden; den mest detaljerade sist
    'sverige': (10.6, 55.1, 24.4, 69.15, 7, 900),
    'malardalen': (16.95, 59.17, 19.25, 60.24, 10, 1100),
    'stockholm': (17.72, 59.205, 18.50, 59.43, 11, 1100)}
def xy(lat, lon, z=0):
    n = 256 * 2 ** z; return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
def proc(k, lat, lon):   # platsen i procent av kartbildens bredd och höjd
    v, s, o, n = KARTOR[k][:4]; (x0, y0), (x1, y1), (x, y) = xy(n, v), xy(s, o), xy(lat, lon); return 100 * (x - x0) / (x1 - x0), 100 * (y - y0) / (y1 - y0)
def hojd(k): v, s, o, n = KARTOR[k][:4]; (x0, y0), (x1, y1) = xy(n, v), xy(s, o); return (y1 - y0) / (x1 - x0)
def hamta(u):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'systemicactions-trail/1.0'}), timeout=30).read()
        except Exception:
            if i == 4: raise
            time.sleep(1.5 * (i + 1))
if __name__ == '__main__':
    from PIL import Image
    for k, (v, s, o, n, z, b) in KARTOR.items():
        (x0, y0), (x1, y1) = xy(n, v, z), xy(s, o, z); im = Image.new('RGB', (round(x1 - x0), round(y1 - y0)), '#d9d2c0')
        for tx in range(int(x0 // 256), int(x1 // 256) + 1):
            for ty in range(int(y0 // 256), int(y1 // 256) + 1):
                try: im.paste(Image.open(io.BytesIO(hamta('https://watercolormaps.collection.cooperhewitt.org/tile/watercolor/%d/%d/%d.jpg' % (z, tx, ty)))).convert('RGB'), (round(tx * 256 - x0), round(ty * 256 - y0)))
                except Exception as e: print('ruta saknas', k, tx, ty, e)
        im = im.resize((b, round(b * hojd(k))), Image.LANCZOS); im.save(UT / ('karta-%s.jpg' % k), quality=80, progressive=True); print(k, im.size)
