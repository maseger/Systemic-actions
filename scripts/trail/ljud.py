#!/usr/bin/env python3
"""Klipper berättarrösten till ett mp3-klipp per replik.

    python3 scripts/trail/ljud.py <slug> tal.json status1.json [status2.json ...]

status*.json är svaren från ElevenLabs creative_get_flow_run_status (media[] med prompt och url). Varje tagning är
flera repliker skilda med tom rad. Tagningen skrivs av med faster-whisper (ordtider), avskriften passas mot manuset,
och klippet läggs i den verkliga tystnaden (ffmpeg silencedetect) före nästa repliks första ord.
Skriver ljud/*.mp3 och sek.js, och säger hur väl avskriften stämmer med manuset. Kräver: pip install faster-whisper.
"""
import difflib, json, pathlib, re, subprocess, sys, urllib.request
import numpy as np
from faster_whisper import WhisperModel
ROT = pathlib.Path(__file__).resolve().parent.parent.parent
slug, talfil, statusar = sys.argv[1], sys.argv[2], [a for a in sys.argv[3:] if a != '--plan']
MEDPLAN = '--plan' in sys.argv
tal = json.load(open(talfil)); A = ROT / 'assets' / slug
ARB = pathlib.Path(talfil).parent / 'ratt'; ARB.mkdir(exist_ok=True)
meta = json.load(open(pathlib.Path(talfil).parent / 'meta.json'))
ANDRA = meta.get('andra')   # 'en' eller 'sv': spårets andra språk (rost_andra.py), eget manus, egen ljudmapp och egen sek-fil
LJUD = A / ('ljud-' + ANDRA if ANDRA else 'ljud'); LJUD.mkdir(parents=True, exist_ok=True)
SV = meta.get('sprak') == 'sv'   # svenska spår (bygg_sv.py): flerspråkig modell och svenska räkneord
pfx = meta['pfx'] if SV or ANDRA else re.sub(r'[^A-Z]', '', meta['stad'].upper())
platt = lambda s: re.sub(r'\s+', ' ', s).strip()
SIFFRA = {'10': 'ten', '8': 'eight', '6': 'six', '4': 'four', '2': 'two', '1': 'one', '3': 'three', '5': 'five', '7': 'seven', '9': 'nine'}
if SV: SIFFRA = {'10': 'tio', '8': 'åtta', '6': 'sex', '4': 'fyra', '2': 'två', '1': 'ett', '3': 'tre', '5': 'fem', '7': 'sju', '9': 'nio'}
enkel = lambda w: (lambda x: SIFFRA.get(x, x))(re.sub(r'[^a-zåäöé0-9]', '', w.lower()))
medier, skapad = {}, {}
for f in statusar:
    d = json.load(open(f))
    for m in d.get('media', []): medier[m['generation_id']] = m
    for g in d.get('generations', []): skapad[g['id']] = g.get('created_at_unix_ms', 0)
# Sex tagningar i den ordning de spelades in: (intro, välkommen, slut, del 1), (del 2–3), (4–5), (6–7), (8–9), (10).
# Då behöver tagningens text inte vara tecken för tecken den i tal.json (siffror kan stå som siffror); manuset passas mot avskriften.
DEL = lambda n: ['d%d_%s' % (n, x) for x in (10, 8, 6, 4, 2, 'plats', 'fragor', 'facit')]
PLAN = [['intro', 'valkommen', 'slut'] + DEL(1), DEL(2) + DEL(3), DEL(4) + DEL(5), DEL(6) + DEL(7), DEL(8) + DEL(9), DEL(10)]
plan = {}
if MEDPLAN:
    ordning = sorted(medier, key=lambda g: skapad.get(g, 0))
    if len(ordning) != len(PLAN): sys.exit('Väntade %d tagningar, fick %d' % (len(PLAN), len(ordning)))
    plan = dict(zip(ordning, PLAN))
modell = WhisperModel('small' if SV else 'base.en', device='cpu', compute_type='int8'); SPRAK = {'language': 'sv'} if SV else {}
kvar = dict(tal); sek = {}; varningar = []
def las(fil): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(fil), '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, dtype=np.float32)
def tystnader(fil):
    ut = subprocess.run(['ffmpeg', '-i', str(fil), '-af', 'silencedetect=noise=-38dB:d=0.2', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return list(zip([float(x) for x in re.findall(r'silence_start: ([\d.]+)', ut)], [float(x) for x in re.findall(r'silence_end: ([\d.]+)', ut)]))
for gid, m in medier.items():
    stycken = [platt(p) for p in re.sub(r'^\[[^\]]*\]\s*', '', m['prompt']).split('\n\n') if p.strip()]
    if plan:
        nycklar = plan[gid]
        if len(stycken) != len(nycklar): varningar.append('%s …: tagningen har %d stycken, planen %d' % (nycklar[0], len(stycken), len(nycklar)))
        stycken = [platt(tal[k]) for k in nycklar]
    else:
        nycklar = []
        for p in stycken:
            k = [k for k, v in tal.items() if platt(v) == p]
            if not k: sys.exit('Okänd replik i tagning %s: %s' % (gid, p[:80]))
            nycklar.append(k[0])
    if not any(k in kvar for k in nycklar): continue
    ra = ARB / (gid + '.mp3')
    if not ra.exists(): urllib.request.urlretrieve(m.get('master_url') or m['url'], ra)
    langd = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(ra)], capture_output=True, text=True).stdout)
    ljudet = las(ra); segs, _ = modell.transcribe(ljudet, word_timestamps=True, vad_filter=False, **SPRAK)
    hort = [(enkel(x.word), float(x.start), float(x.end)) for s in segs for x in s.words if enkel(x.word)]
    text, start = [], []
    for p in stycken: start.append(len(text)); text += [enkel(w) for w in p.split() if enkel(w)]
    sm = difflib.SequenceMatcher(None, text, [h[0] for h in hort], autojunk=False)
    karta = {}
    for a, b, n in sm.get_matching_blocks():
        for i in range(n): karta[a + i] = b + i
    if sm.ratio() < (0.8 if SV else 0.9): varningar.append('%s …: avskriften stämmer bara till %.0f %% med manuset' % (nycklar[0], 100 * sm.ratio()))
    def tid(i):   # första ordet i ett stycke -> index i avskriften (närmaste träff framåt, högst åtta ord bort)
        for d in range(9):
            if i + d in karta: return max(0, karta[i + d] - d)
        return None
    tyst = tystnader(ra); granser = [0.0]
    for n in range(1, len(stycken)):
        j = tid(start[n])
        if j is None:   # avskriften hoppade över stället: skriv av fönstret mellan närmaste träffar en gång till och leta där
            i = start[n]; js = [tid(x) for x in start]
            t0 = max([hort[q][1] for q in js[:n] if q is not None] or [0.0]); t1 = min([hort[q][2] for q in js[n + 1:] if q is not None] or [langd])
            seg2, _ = modell.transcribe(ljudet[int(t0 * 16000):int(t1 * 16000)], word_timestamps=True, vad_filter=False, **SPRAK)
            h2 = [(enkel(x.word), float(x.start) + t0, float(x.end) + t0) for s_ in seg2 for x in s_.words if enkel(x.word)]
            mal = text[i:i + 3]; traff = [q for q in range(1, len(h2) - 2) if [h[0] for h in h2[q:q + 3]] == mal]
            if not traff: varningar.append('%s: hittade inte början (%.1f-%.1f s): %s' % (nycklar[n], t0, t1, ' '.join(h[0] for h in h2)[:200])); granser.append(None); continue
            nasta, forra = h2[traff[0]][1], h2[traff[0] - 1][2]
        else:
            nasta, forra = hort[j][1], hort[j - 1][2] if j else 0.0
        kand = [(s, e) for s, e in tyst if e > forra - 0.35 and s < nasta + 0.35]
        if kand: s, e = max(kand, key=lambda x: x[1] - x[0]); granser.append((s + e) / 2)
        elif [1 for s, e in tyst if nasta < s < nasta + 1.2 and e - s >= 0.35]:   # ordtiderna låg lite för tidigt: ta nästa tydliga paus
            s, e = next((s, e) for s, e in tyst if nasta < s < nasta + 1.2 and e - s >= 0.35); granser.append((s + e) / 2); varningar.append('%s: klippt i nästa paus (%.1f s), kontrollera' % (nycklar[n], s))
        else: granser.append((forra + nasta) / 2); varningar.append('%s: ingen tydlig tystnad före repliken (%.1f s)' % (nycklar[n], nasta))
    for n in range(1, len(granser)):   # två gränser i samma paus: den senare hör hemma i nästa tydliga paus (en replik är minst 0,8 s)
        a, b = granser[n - 1], granser[n]
        if a is not None and b is not None and b - a < 0.8:
            s, e = next((s, e) for s, e in tyst if s > a + 0.8 and e - s >= 0.25); granser[n] = (s + e) / 2; varningar.append('%s: flyttad till nästa paus (%.1f s), kontrollera' % (nycklar[n], s))
    granser.append(langd)
    for n, k in enumerate(nycklar):
        a, b = granser[n], granser[n + 1]
        if a is None or b is None: continue
        # putsa bort tystnad i kanterna, men lämna lite luft
        for s, e in tyst:
            if s <= a + 0.05 and e > a: a = max(a, e - 0.12)
            if e >= b - 0.05 and s < b: b = min(b, s + 0.3)
        if b - a < 0.8: varningar.append('%s: bara %.2f s' % (k, b - a))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '%.3f' % a, '-to', '%.3f' % b, '-i', str(ra), '-af', 'afade=t=in:d=0.03,afade=t=out:st=%.3f:d=0.08' % (b - a - 0.08),
                        '-ac', '1', '-ar', '44100', '-b:a', '96k', str(LJUD / (k + '.mp3'))], check=True)
        sek[k] = round(b - a, 2); kvar.pop(k, None)
    print('  tagning %s: %d repliker, %.0f s, avskrift %.0f %%' % (gid[:6], len(nycklar), langd, 100 * sm.ratio()))
(A / ('sek.%s.js' % ANDRA if ANDRA else 'sek.js')).write_text('/* %s: klippens längd i sekunder (reservtid om ljudet inte går att spela). */\nwindow.%s_SEK = %s;\n' % (meta['namn'] if SV or ANDRA else 'The %s Trail' % meta['stad'], pfx, json.dumps(dict(sorted(sek.items())))))
for v in varningar: print('VARNING', v)
print(len(sek), 'klipp klippta,', len(kvar), 'saknas:', ' '.join(sorted(kvar))[:300])
