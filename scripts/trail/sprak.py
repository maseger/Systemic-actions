#!/usr/bin/env python3
"""Spårets andra språk: assets/<slug>/en.txt (svenska spår) eller sv.txt (amerikanska) blir innehall.en.js / innehall.sv.js och "andra" i paket.json.

    python3 scripts/trail/sprak.py <slug> [<slug> …] | alla

Textfilen:
    ! namn | tag | resan ("a quiz journey" + detta) | frågan i delningstexten ("How well do you know" + detta) | från … till … (inledningen)
    # id | platsens namn | extra mönster för rätt svar (får vara tomt; originalets mönster gäller alltid också)
    10 ledtråd … 8 … 6 … 4 … 2 …
    ? fråga = facit | mönster (tomt: originalets)
Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import json, pathlib, re, sys, unicodedata
from paket import ROT, las, spara
def norm(s): return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not '\u0300' <= c <= '\u036f')).strip()
def original(slug):
    s = (ROT / 'assets' / slug / 'innehall.js').read_text(); D = json.JSONDecoder(); a = D.raw_decode(s[s.index('['):])[0]; m = re.search(r'_BONUS = ', s)
    return a, (D.raw_decode(s[m.end():])[0] if m else [])
def bygg(slug):
    P = las(slug); l = 'en' if P['sprak'] == 'sv' else 'sv'; A = ROT / 'assets' / slug; huvud, bonus = original(slug); alla = {d['id']: d for d in huvud + bonus}; fel = []; ut = {}; M = None; d = None
    for rad in (A / (l + '.txt')).read_text().splitlines():
        rad = rad.strip()
        if not rad: continue
        if rad[0] == '!': M = [x.strip() for x in rad[1:].split('|')]
        elif rad[0] == '#':
            i, plats, extra = [x.strip() for x in (rad[1:] + '||').split('|', 2)]; extra = extra.rstrip('| ')
            o = alla[i]; d = ut[i] = dict(id=i, plats=plats, ratt=o['ratt'] + ('|' + extra if extra else ''), steg={}, fragor=[])
            if o.get('vyer'): d['vyer'] = o['vyer']
        elif rad[0] == '?':
            q, r = rad[1:].rsplit(' = ', 1); f, _, m = r.partition(' | '); o = alla[d['id']]['fragor'][len(d['fragor'])]
            d['fragor'].append(dict(q=q.strip(), facit=f.rstrip('| ').strip(), ratt=m.strip() or o['ratt']))
        else: n, t = rad.split(' ', 1); d['steg'][n] = t.strip()
    for i, d in ut.items():
        if list(d['steg']) != ['10', '8', '6', '4', '2'] or len(d['fragor']) != 3: fel.append('%s: %s, %d frågor' % (i, list(d['steg']), len(d['fragor'])))
        if not re.search(d['ratt'], norm(d['plats'])): fel.append('%s: platsen %s träffar inte sitt mönster' % (i, d['plats']))
        for t in d['steg'].values():
            if norm(d['plats']) in norm(t): fel.append('%s: namnet står i ledtråden: %s' % (i, t))
        for q in d['fragor']:
            if not re.search(q['ratt'], norm(q['facit'])): fel.append('%s: facit %s träffar inte %s' % (i, q['facit'], q['ratt']))
    if set(ut) != set(alla): fel.append('platser saknas: %s' % (set(alla) - set(ut)))
    if fel or len(M or []) != 5: print(slug, 'FEL', *(fel or ['raden ! har inte fem delar']), sep='\n  '); return False
    js = lambda x: json.dumps([ut[d['id']] for d in x], ensure_ascii=False, indent=1)
    text = '/* %s: frågor och facit på andra språket. Laddas bara av skärmen. Skapad av sprak.py ur %s.txt. */\nwindow.%s_DELAR = %s;\n' % (M[0], l, P['pfx'], js(huvud)) + ('window.%s_BONUS = %s;\n' % (P['pfx'], js(bonus)) if bonus else '')
    namn, tag, resa, omr, fran = M
    if l == 'en':
        a = dict(namn=namn, tag=tag, resa='quiz journey ' + resa, quiztext='%s: a quiz journey %s, in ten parts. How well do you know %s?' % (namn, resa, omr), kicker=namn.upper() + ' · TEN PLACES', omrade=P.get('omradeen') or 'around ' + omr)
        if bonus: a['bonus'] = 'Bonus part: ' + ut[bonus[0]['id']]['plats'] if not P.get('bonusandra') else P['bonusandra']
        tal = dict(intro='Welcome to %s. Ten journeys %s. Every part begins with the question: where are we going? Answer early for high points: ten, eight, six, four or two. Changing your answer costs one point. Then come three questions about the place. You then have sixty seconds, and every correct answer gives one point.' % (namn, fran),
                   valkommen='Welcome to %s. Show this screen on a TV or a big screen, for example by sharing the screen from your computer or phone. Each player joins on their own phone: scan the code on the screen, or type in the address and the game code. When everyone is in, press start.' % namn,
                   slut='That was the last journey. Here are the final standings. Thank you for travelling with us on %s.' % namn)
    else:
        a = dict(namn=namn, tag=tag, resa='frågeresa ' + resa, quiztext='%s: en frågeresa i tio delar %s. Hur väl kan du %s?' % (namn, resa, omr), kicker=namn.upper() + ' · TIO PLATSER', omrade='genom ' + omr)
        tal = dict(intro='Välkomna till %s. Tio resor %s. Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.' % (namn, fran),
                   valkommen='Välkomna till %s. Visa den här skärmen på en tv eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.' % namn,
                   slut='Det var den sista resan. Här är slutställningen. Tack för att ni följde med på %s.' % namn)
    a = dict(sprak=l, rubrik=re.sub(r'(spåret|Trail)$', r'<em>\1</em>', namn), **a, tal=tal)
    if (A / ('ljud-' + l) / 'slut.mp3').exists(): a['rost'] = 1
    f = A / ('innehall.%s.js' % l); andrat = not f.exists() or f.read_text() != text or P.get('andra') != a
    f.write_text(text); P['andra'] = a; spara(P, hoj=andrat); return True
if __name__ == '__main__':
    slugs = sorted(p.parent.name for p in (ROT / 'assets').glob('*/*.txt') if p.name in ('en.txt', 'sv.txt')) if sys.argv[1:] == ['alla'] else sys.argv[1:]
    ok = [bygg(s) for s in slugs]; print(sum(ok), 'av', len(ok), 'klara')
