#!/usr/bin/env python3
"""Lägger den engelska texten på sidorna bakom bokens QR-koder (b1/v0–v26 och b1/p0–p4).

Texten kommer ur data/jul-en.json (visdomsorden) och ur listan nedan (dikterna), som följer
den engelska upplagan. Skriptet går att köra om: det känner igen sidor som redan är klara.
Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import html, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
EN = json.loads((ROOT / 'data/jul-en.json').read_text())['luckor']
e = lambda s: html.escape(s, quote=False)

def huvud(s):
    s = s.replace('<script src="/assets/b1/lang.js"></script>', '<script src="/b1/sprak.js"></script>')
    s = re.sub(r'/assets/b1/b1\.css(\?v=\d+)?"', '/assets/b1/b1.css?v=5"', s)
    s = re.sub(r'/assets/b1/b1\.js(\?v=\d+)?"', '/assets/b1/b1.js?v=5"', s)
    return s

for n in range(27):
    f = ROOT / f'b1/v{n}.html'; s = f.read_text(); x = EN[str(n)]
    s = huvud(s)
    if 'data-visdomsord-en' not in s:
        s = re.sub(r'<h1 class="kapitel bok" lang="sv" id="kap-namn">(.*?)</h1>',
                   lambda m: f'<h1 class="kapitel bok har-en" lang="sv" id="kap-namn">{m.group(1)}</h1>\n    <h1 class="kapitel bok en-bok" lang="en" id="kap-namn-en">{e(x["kapitel"])}</h1>', s, count=1)
        s = s.replace('aria-labelledby="kap-namn"', 'aria-labelledby="kap-namn kap-namn-en"', 1)
        s = re.sub(r'<blockquote class="bok" lang="sv">(.*?)</blockquote>',
                   lambda m: f'<blockquote class="bok har-en" lang="sv">{m.group(1)}</blockquote>\n      <blockquote class="bok en-bok" lang="en"><p data-visdomsord-en="v{n}">{e(x["visdomsord"])}</p></blockquote>', s, count=1, flags=re.S)
        s = re.sub(r'\n\s*<p class="bara-sv" lang="en">.*?</p>', '', s, count=1, flags=re.S)
        en_div = f'<div class="visdomstext bok en-bok" lang="en" data-visdomstext-en="v{n}">\n' + ''.join(f'      <p>{e(p)}</p>\n' for p in x['stycken']) + '    </div>'
        s = re.sub(r'(<div class="visdomstext bok)(" lang="sv" data-visdomstext="v%d">.*?</div>)' % n,
                   lambda m: m.group(1) + ' har-en' + m.group(2) + '\n    ' + en_div, s, count=1, flags=re.S)
        s = s.replace(f'data-fil="v{n}-sv.mp3"', f'data-fil="v{n}-sv.mp3" data-fil-en="v{n}-en.mp3"', 1)
        sida = re.search(r'Page (\d+)', x['plats']).group(1)
        var = 'the Introduction' if n == 0 else f'chapter {n}'
        s = re.sub(r'(<p class="kalla"><span lang="en">).*?(</span><span lang="sv">)',
                   lambda m: m.group(1) + f'From {var}, <i>{e(x["kapitel"])}</i>, in <i>Systemic Actions</i>, Volume I: <i>Seeing the Whole</i>, page {sida}. Translated from the Swedish edition. By Mattias Seger.' + m.group(2), s, count=1, flags=re.S)
        s = re.sub(r'(<div class="dela" data-auto data-url="[^"]*")', lambda m: m.group(1) + ' data-text-en="' + html.escape('“' + x['visdomsord'] + '” From Systemic Actions, Volume I.', quote=True) + '"', s, count=1)
    assert s.count('data-visdomsord-en') == 1 and s.count('data-visdomstext-en') == 1 and 'bara-sv' not in s and 'data-fil-en' in s, n
    f.write_text(s)

DIKT = {
 0: ('Opening', 'The opening poem, in the author’s voice.', 'opening spread', ["She lays her hand on the whirling ground", "and feels how all things join as one.", "Who seeks the guilty, in words is bound –", "who sees the pattern, hope’s begun."]),
 1: ('Part I · Leading in a complex world', 'The poem for Part I, in the author’s voice.', 'part opening', ["When all is changing, fast and wide,", "what carried yesterday won’t do.", "Past quick-won gains and power’s tide,", "they build what holds – the long years through."]),
 2: ('Part II · From clockwork to web', 'The poem for Part II, in the author’s voice.', 'part opening', ["Where cogs once turned, grow vaults of light,", "a web that no one drew or planned.", "We mended engines day and night –", "what grew in silence we now understand."]),
 3: ('Part III · The roots in biology', 'The poem for Part III, in the author’s voice.', 'part opening', ["The veil follows wind, the water replies,", "and the body finds balance once more.", "No one at the centre, yet life never dies –", "it listens and answers, alive as before."]),
 4: ('Part IV · The roots in chemistry', 'The poem for Part IV, in the author’s voice.', 'part opening', ["The tail curls up, a spiral to the sun,", "that no one drew, commissioned or foretold.", "Where energy may flow, control needs none –", "there order, by itself, takes hold."]),
}
for n, (titel, last, var, rader) in DIKT.items():
    f = ROOT / f'b1/p{n}.html'; s = f.read_text()
    s = huvud(s)
    if 'data-poem-en' not in s:
        s = re.sub(r'<h1 class="bok" lang="sv" id="poem-namn">(.*?)</h1>',
                   lambda m: f'<h1 class="bok har-en" lang="sv" id="poem-namn">{m.group(1)}</h1>\n    <h1 class="bok en-bok" lang="en" id="poem-namn-en">{e(titel)}</h1>', s, count=1)
        s = s.replace('aria-labelledby="poem-namn"', 'aria-labelledby="poem-namn poem-namn-en"', 1)
        s = re.sub(r'<p class="bok" lang="sv" data-poem="p%d">(.*?)</p>' % n,
                   lambda m: f'<p class="bok har-en" lang="sv" data-poem="p{n}">{m.group(1)}</p>\n      <p class="bok en-bok" lang="en" data-poem-en="p{n}">' + ''.join(f'<span class="rad">{e(r)}</span>' for r in rader) + '</p>', s, count=1, flags=re.S)
        s = s.replace(f'data-fil="p{n}-sv.mp3"', f'data-fil="p{n}-sv.mp3" data-fil-en="p{n}-en.mp3"', 1)
        s = re.sub(r'<p class="rubrik bok" lang="sv" id="ljud-rubrik">(.*?)</p>\s*<p class="bok" lang="sv">(.*?)</p>',
                   lambda m: f'<p class="rubrik" id="ljud-rubrik"><span lang="en">The poem read aloud</span><span lang="sv">{m.group(1)}</span></p>\n      <p><span lang="en">{e(last)}</span><span lang="sv">{m.group(2)}</span></p>', s, count=1, flags=re.S)
        s = re.sub(r'(<p class="kalla"><span lang="en">).*?(</span><span lang="sv">)',
                   lambda m: m.group(1) + f'The poem is on the {var} of <i>Systemic Actions</i>, Volume I: <i>Seeing the Whole</i>, by Mattias Seger. Translated from the Swedish edition.' + m.group(2), s, count=1, flags=re.S)
    assert s.count('data-poem-en') == 1 and 'data-fil-en' in s, n
    f.write_text(s)

for f in list(ROOT.glob('b1/f*.html')) + [ROOT / 'b1/index.html']:
    f.write_text(huvud(f.read_text()))
print('klart')
