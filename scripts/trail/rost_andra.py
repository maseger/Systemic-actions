#!/usr/bin/env python3
"""Röstmanus för spårets andra språk: innehall.en.js / innehall.sv.js och paketets "andra" blir tal.json, meta.json och fem tagningar.

    python3 scripts/trail/rost_andra.py <arbetsmapp> <slug> [<slug> …] | alla

Skriver <arbetsmapp>/<slug>/tal.json, meta.json och t1.txt … t5.txt. Sedan: spela in tagningarna, spara svaren som status*.json och kör
    python3 scripts/trail/ljud.py <slug> <arbetsmapp>/<slug>/tal.json <arbetsmapp>/<slug>/status*.json     (-> ljud-<språk>/ och sek.<språk>.js)
    python3 scripts/trail/sprak.py <slug>                                                                   (ser klippen och sätter "rost")
Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import json, pathlib, re, sys
import bygg, bygg_sv
from paket import ROT, las
from tagningar import PREFIX
ROMER = dict(zip('I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI'.split(), 'first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth'.split()))
MAN = 'January|February|March|April|May|June|July|August|September|October|November|December'
SEKEL = {n: o for n, o in zip(range(1, 11), 'second third fourth fifth sixth seventh eighth ninth tenth eleventh'.split())}
def engelska(s):
    s = re.sub(r'\b(Karl|Carl|Charles|Gustav|Gustaf|Erik|Eric|Johan|John|Oscar|Christian|Kristian|Valdemar|Fredrik|Frederick|Magnus|Adolf|Birger|Alexander) (XVI|XIV|XIII|XII|XI|XV|IX|VIII|VII|VI|IV|III|II|X|V|I)\b', lambda m: m[1] + ' the ' + ROMER[m[2]], s)
    s = re.sub(r'\b([Tt]he )?(\d{1,2}) (%s)\b' % MAN, lambda m: (m[1] or 'the ') + bygg.ordning(bygg.heltal(int(m[2]))) + ' of ' + m[3], s)
    s = re.sub(r'\bthe (1000|[1-9]00)s\b', lambda m: 'the ' + SEKEL[int(m[1]) // 100] + ' century', s)
    s = re.sub(r'\bE(\d+)\b', lambda m: 'E ' + bygg.heltal(int(m[1])), s)
    s = s.replace('3–0', 'three nil').replace('A0', 'A zero').replace('Artemis II', 'Artemis two').replace('AC/DC', 'A C D C')
    return bygg.tala(s)
def svenska(s): return bygg_sv.tala(s.replace('V2-raket', 've-två-raket'))
def manus(slug):
    P = las(slug); X = P['andra']; l = X['sprak']; s = (ROT / 'assets' / slug / ('innehall.%s.js' % l)).read_text(); D = json.JSONDecoder()
    delar = D.raw_decode(s[s.index('['):])[0]; m = re.search(r'_BONUS = ', s); bonus = D.raw_decode(s[m.end():])[0] if m else []
    en = l == 'en'; T = engelska if en else svenska; tal = {k: (T(v) if en else re.sub(r'\btv\b', 'teve', T(v))) for k, v in X['tal'].items()}
    ORD, POANG = (bygg.ORD, bygg.POANG) if en else (bygg_sv.ORD, bygg_sv.POANG)
    for i, d in enumerate(delar + bonus):
        n = i + 1; pt = T(d['plats'])
        for p in (10, 8, 6, 4, 2):
            pre = '' if p != 10 else (('Bonus part. ' if i >= 10 else 'Part %s. ' % ORD[i]) + 'Where are we going? ' if en else ('Bonusdel. ' if i >= 10 else 'Del %s. ' % ORD[i]) + 'Vart är vi på väg? ')
            tal['d%d_%d' % (n, p)] = pre + POANG[p] + (' points. ' if en else ' poäng. ') + T(d['steg'][str(p)])
        tal['d%d_plats' % n] = ('The correct answer is %s.' if en else 'Rätt svar är %s.') % pt
        tal['d%d_fragor' % n] = ('Three questions about %s. ' if en else 'Tre frågor om %s. ') % pt + ' '.join(('Question %s. %s' if en else 'Fråga %s. %s') % (b, T(f['q'])) for b, f in zip('ABC', d['fragor'])) + (' You have sixty seconds.' if en else ' Ni har sextio sekunder.')
        tal['d%d_facit' % n] = ('The correct answers. ' if en else 'Rätt svar. ') + ' '.join('%s: %s.' % (b, T(f['facit']).rstrip('.')) for b, f in zip('ABC', d['fragor']))
    kvar = [(k, v) for k, v in tal.items() if re.search(r'\d|\b[XVI]{2,}\b|\bies\b|\|', v)]
    if kvar: print('FEL', slug, kvar)
    return tal, dict(andra=l, sprak=l, pfx=P['pfx'], namn=X['namn'], stad=X['namn']), len(delar + bonus)
def dela(tal, n, A):
    """Fem ungefär lika långa tagningar. Används också för spårets eget språk: dela(json.load(open('tal.json')), 10, mapp)."""
    DEL = lambda x: ['d%d_%s' % (x, y) for y in (10, 8, 6, 4, 2, 'plats', 'fragor', 'facit')]
    ordning = ['intro', 'valkommen', 'slut'] + sum((DEL(x) for x in range(1, n + 1)), []); hel = sum(len(tal[k]) for k in ordning); PLAN = [[] for _ in range(5)]; gjort = 0
    assert sorted(ordning) == sorted(tal)
    for k in ordning: PLAN[min(4, int((gjort + len(tal[k]) / 2) * 5 / hel))].append(k); gjort += len(tal[k])
    T = [PREFIX + '\n\n'.join(tal[k] for k in p) for p in PLAN]
    for i, t in enumerate(T): (A / ('t%d.txt' % (i + 1))).write_text(t)
    return T
if __name__ == '__main__':
    mapp = pathlib.Path(sys.argv[1]); slugs = sys.argv[2:]; tot = 0; storst = 0
    if slugs == ['alla']: slugs = sorted(p.parent.name for p in (ROT / 'assets').glob('*/paket.json') if json.loads(p.read_text()).get('andra'))
    for slug in slugs:
        tal, meta, n = manus(slug); A = mapp / slug; A.mkdir(parents=True, exist_ok=True)
        T = dela(tal, n, A); tot += sum(map(len, T)); storst = max(storst, max(map(len, T)))
        (A / 'tal.json').write_text(json.dumps(tal, ensure_ascii=False, indent=1)); (A / 'meta.json').write_text(json.dumps(meta, ensure_ascii=False))
    print(len(slugs), 'spår,', tot, 'tecken, längsta tagningen', storst)
