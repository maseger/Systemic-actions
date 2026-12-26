#!/usr/bin/env python3
"""Bygger data/adventskalender.json ur visdomsordssidorna b1/v0 … b1/v26.

Lucka 1 = 1 december = visdomsordet ur inledningen (v0), lucka 27 = 27 december = kapitel 26.
Texten tas ordagrant ur sidorna, som i sin tur är ordagranna ur bokens godkända filer.
Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import hashlib, html, json, re, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
START = datetime.date(2026, 12, 1)
ljud = set(json.loads((ROOT / 'b1/ljud.json').read_text())['filer'])

def bildv(rel):
    """Bildadress med kort innehållshash, så att en utbytt bild inte fastnar i webbläsarens cache (assets cachas en vecka)."""
    f = ROOT / rel.lstrip('/')
    return rel + '?v=' + hashlib.sha1(f.read_bytes()).hexdigest()[:8] if f.exists() else rel

def ren(s):
    s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(re.sub(r'\s+', ' ', s)).strip()

try:
    EN = json.loads((ROOT / 'data/jul-en.json').read_text())['luckor']
except FileNotFoundError:
    EN = {}

luckor = []
for n in range(27):
    s = (ROOT / f'b1/v{n}.html').read_text()
    kapitel = ren(re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1))
    rad = ren(re.findall(r'<span lang="sv">((?:Del|Inledning)[^<]*)</span>', s)[0]) if re.findall(r'<span lang="sv">((?:Del|Inledning)[^<]*)</span>', s) else ''
    plat = re.search(r'class="plate visdom" style="background:(#[0-9A-Fa-f]{6})', s)
    ord_ = ren(re.search(r'data-visdomsord="v%d">(.*?)</p>' % n, s, re.S).group(1))
    text = re.search(r'data-visdomstext="v%d">(.*?)</div>' % n, s, re.S).group(1)
    stycken = [ren(p) for p in re.findall(r'<p>(.*?)</p>', text, re.S)]
    datum = START + datetime.timedelta(days=n)
    luckor.append({
        'lucka': n + 1,
        'datum': datum.isoformat(),
        'kapitel': kapitel,
        'plats': rad,
        'farg': plat.group(1) if plat else '#1E4A36',
        'visdomsord': ord_,
        'stycken': stycken,
        'ljud': f'v{n}-sv.mp3' if f'v{n}-sv.mp3' in ljud else None,
        'sida': f'/b1/v{n}',
        'bild': bildv(f'/assets/jul/sidor/v{n}.jpg'),
    })
    e = EN.get(str(n))
    if e:
        luckor[-1]['en'] = {
            'kapitel': e['kapitel'], 'plats': e['plats'], 'visdomsord': e['visdomsord'], 'stycken': e['stycken'],
            'ljud': f'v{n}-en.mp3' if f'v{n}-en.mp3' in ljud else None,
            'bild': bildv(f'/assets/jul/sidor/v{n}-en.jpg') if (ROOT / f'assets/jul/sidor/v{n}-en.jpg').exists() else None,
        }

ut = {'om': 'Systemic Actions adventskalender 2026: 27 luckor, ett visdomsord ur band I per dag, 1–27 december. Genererad av scripts/adventskalender.py ur b1/v0–v26. Direction, Ideas, text and design by MS, editing and generation by AI.',
      'ljudversion': json.loads((ROOT / 'b1/ljud.json').read_text())['version'],
      'luckor': luckor}
(ROOT / 'data/adventskalender.json').write_text(json.dumps(ut, ensure_ascii=False, indent=1) + '\n')
print(len(luckor), 'luckor')
