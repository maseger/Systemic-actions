#!/usr/bin/env python3
"""Lätt läge för barn: enklare ledtrådar och frågor med tre val, på svenska och engelska.

    python3 scripts/barn.py

Läser assets/barn/<slug>.txt (första valet i parentesen är alltid rätt svar; ordningen blandas här) och skriver assets/barn/<slug>.sv.js och .en.js.
Platserna, bilderna och kartan är spårets egna. Ett nytt spår läggs också till i BARN i assets/spar/motor/start.js, och HÖJ MOTOR.
Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import json, pathlib, random, re, unicodedata
ROT = pathlib.Path(__file__).resolve().parent.parent
EGENNAMN = {'Stockholm'}
def norm(s): return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not '\u0300' <= c <= '\u036f')).strip()
def karna(s): return re.sub(r'^(en|ett|the|a) ', '', norm(s))
start = (ROT / 'assets/spar/motor/start.js').read_text(encoding='utf-8')
for f in sorted((ROT / 'assets/barn').glob('*.txt')):
    ut = {'sv': {}, 'en': {}}; i = None; assert "'%s'" % f.stem in start.split('BARN = ')[1].split(']')[0], f.stem
    for r in f.read_text(encoding='utf-8').splitlines():
        if not r.strip() or r.startswith('#'): continue
        if r.startswith('== '): i = r[3:].strip(); [ut[l].__setitem__(i, dict(steg={}, fragor=[])) for l in ut]; continue
        d = [x.strip() for x in r.split(' | ')]
        if d[0] != '?': assert len(d) == 3, r; ut['sv'][i]['steg'][d[0]] = d[1]; ut['en'][i]['steg'][d[0]] = d[2]; continue
        d[5:] = [' | '.join(d[5:])] if len(d) > 5 else []; extra = d[5].replace(' | ', '|') if len(d) > 5 else ''
        for l, q, a, el in (('sv', d[1], d[2], ' eller '), ('en', d[3], d[4], ' or ')):
            m = re.match(r'(.+\?) \((.+)\)$', q); v = [x.strip() for x in re.split(', |' + el, m[2])]; assert len(v) == 3 and karna(v[0]) == karna(a), (q, v, a)
            monster = '|'.join(dict.fromkeys(filter(None, [r'\b' + karna(a), extra]))); assert not any(re.search(monster, norm(x)) for x in v[1:]) and re.search(monster, norm(v[0])), (q, monster)
            if v[0] not in EGENNAMN: v[0] = v[0][0].lower() + v[0][1:]   # annars avslöjar den stora bokstaven svaret
            random.Random(f.stem + i + d[1]).shuffle(v); ut[l][i]['fragor'].append(dict(q='%s (%s, %s%s%s)' % (m[1], v[0], v[1], el, v[2]), facit=a, ratt=monster))
    t = (ROT / 'assets' / f.stem / 'innehall.js').read_text(encoding='utf-8'); D = json.JSONDecoder().raw_decode(t[t.index('['):])[0]
    for l in ut:
        assert [d['id'] for d in D[:10]] == list(ut[l]) and all(len(x['steg']) == 5 and len(x['fragor']) == 3 for x in ut[l].values()), (f.stem, l)
        (ROT / 'assets/barn' / ('%s.%s.js' % (f.stem, l))).write_text('/* Lätt läge. Skapad av scripts/barn.py ur %s. */\nSparBarn.byt(%s);\n' % (f.name, json.dumps(ut[l], ensure_ascii=False, indent=1)), encoding='utf-8')
    print(f.stem, len(ut['sv']), 'platser')
