#!/usr/bin/env python3
"""Röstmanus -> 21 tagningar för ElevenLabs. python3 scripts/trail/tagningar.py tal.json utmapp
Tagning 0 = intro + välkommen + slut; sedan per del en tagning med de fem ledtrådarna och en med plats + frågor + facit.
Repliker skiljs med tom rad; ljud.py klipper sedan på tystnaden mellan dem."""
import json, pathlib, sys
PREFIX = '[calm, matter-of-fact television quiz host, clear and precise diction] '
def tagningar(tal):
    t = [['intro', 'valkommen', 'slut']]
    for n in range(1, 11):
        t.append(['d%d_%d' % (n, p) for p in (10, 8, 6, 4, 2)]); t.append(['d%d_plats' % n, 'd%d_fragor' % n, 'd%d_facit' % n])
    return t
if __name__ == '__main__':
    tal = json.load(open(sys.argv[1])); ut = pathlib.Path(sys.argv[2]); ut.mkdir(parents=True, exist_ok=True)
    for i, klipp in enumerate(tagningar(tal)):
        (ut / ('t%02d.txt' % i)).write_text(PREFIX + '\n\n'.join(tal[k] for k in klipp))
    print(len(tagningar(tal)), 'tagningar')
