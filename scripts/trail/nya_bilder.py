#!/usr/bin/env python3
"""Lägger in omgjorda platsbilder i ett färdigt spår (svenskt eller engelskt).

    python3 scripts/trail/nya_bilder.py <slug> <mapp med png> <motiv.json>

motiv.json: {"<id>-a": {"motiv": "detaljerad beskrivning", "forlagor": ["Filnamn på Commons.jpg", "..."]}, "<id>-f": {...}}
Bara bilder som finns i mappen (<slug>-<id>-a.png) läggs in, och varje bild måste ha minst två förlagor och vara jämförd med dem.
Skriver assets/<slug>/bild/<id>-a.jpg, för in motiv och förlagor i bild/motiv.json och bild/LOGG.md, och höjer versionen i
paketet (paket.json) så att de nya bilderna syns direkt. Kör sedan prov.py, och kort.py + startsidor.py om delningsbilden är bytt."""
import json, pathlib, re, sys
from PIL import Image
ROT = pathlib.Path(__file__).resolve().parent.parent.parent

def logga(slug):
    """För in bild/motiv.json i bild/LOGG.md. Anropas också av bygg.py och bygg_sv.py efter att de skrivit loggen."""
    B = ROT / 'assets' / slug / 'bild'
    if not (B / 'motiv.json').exists(): return
    M = json.loads((B / 'motiv.json').read_text()); L = (B / 'LOGG.md').read_text(); sv = slug.endswith('sparet')
    rub = '## Förlagor (Wikimedia Commons)' if sv else '## Reference photographs, image by image (Wikimedia Commons)'
    L = L.split('\n' + rub)[0].rstrip() + '\n'
    for k, m in M.items():
        ny = '| %s | %s |' % (k, m['motiv'].replace('|', '/'))
        L, n = re.subn(r'^\| *`?%s`? *\|.*$' % re.escape(k), lambda _: ny, L, count=1, flags=re.M)
        if not n: L = L.replace('|---|---|\n', '|---|---|\n' + ny + '\n', 1)
    L += '\n%s\n\n%s\n\n' % (rub, 'De här bilderna är målade efter en beskrivning av fotona nedan och jämförda med dem. Fotona finns inte i repot.' if sv else
                            'These images were made from a description of the photographs below and compared with them. The photographs are not in the repository.')
    L += '\n'.join('- %s: %s' % (k, '; '.join(m['forlagor'])) for k, m in M.items()) + '\n'
    (B / 'LOGG.md').write_text(L)

def main(slug, mapp, fil):
    A = ROT / 'assets' / slug; B = A / 'bild'; nya = json.loads(pathlib.Path(fil).read_text()); inlagda = {}
    for k, m in nya.items():
        f = pathlib.Path(mapp) / ('%s-%s.png' % (slug, k))
        if not f.exists(): print('saknas:', f.name); continue
        assert len(m['forlagor']) >= 2, k + ': minst två förlagor'
        im = Image.open(f).convert('RGB'); w, h = im.size; s = max(1600 / w, 900 / h)
        im = im.resize((round(w * s), round(h * s)), Image.LANCZOS); w, h = im.size
        im.crop(((w - 1600) // 2, (h - 900) // 2, (w - 1600) // 2 + 1600, (h - 900) // 2 + 900)).save(B / (k + '.jpg'), quality=82, progressive=True)
        inlagda[k] = m
    if not inlagda: sys.exit('inga nya bilder')
    p = B / 'motiv.json'; M = json.loads(p.read_text()) if p.exists() else {}; M.update(inlagda)
    p.write_text(json.dumps(dict(sorted(M.items())), ensure_ascii=False, indent=1) + '\n'); logga(slug)
    from paket import las, spara
    P = las(slug)
    if P['bild'] + '-a' in inlagda or P.get('ogbild', P['bild']) + '-f' in inlagda:
        P['ogv'] = P.get('ogv', 1) + 1; print('delningsbilden är bytt: kör kort.py %s, höj VERSION i startsidor.py och kör den' % slug)
    spara(P, hoj=True)
    print(slug, len(inlagda), 'nya bilder:', ' '.join(inlagda))

if __name__ == '__main__': main(*sys.argv[1:4])
