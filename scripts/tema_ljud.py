#!/usr/bin/env python3
"""Temaresornas inledningar: byter "Del fem. Vart är vi på väg?" mot rätt delnummer.

    python3 scripts/tema_ljud.py        (kör före scripts/tema.py när assets/tema/teman.json har ändrats)

Tiopoängsklippet i ett spår börjar med delens nummer i SITT spår. I en temaresa står platsen på en annan plats i ordningen, så inledningen tas ur
samma spårs klipp för rätt del och resten ur platsens eget klipp. Skarven läggs i tystnaden efter frågan. Skriver assets/tema/ljud/<tema>-<språk>-d<n>_10.mp3
och assets/tema/ljud/sek.json. Kräver ffmpeg och faster-whisper. Direction, Ideas, text and design by MS, editing and generation by AI.
"""
import json, pathlib, re, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
ROT = pathlib.Path(__file__).resolve().parent.parent; UT = ROT / 'assets/tema/ljud'; UT.mkdir(parents=True, exist_ok=True)
T = json.loads((ROT / 'assets/tema/teman.json').read_text(encoding='utf-8')); M, LAST = {}, {}
def ladda(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, dtype=np.float32)
def skarv(f, l):
    """(början, slut) på tystnaden efter frågan, och det som sägs före den."""
    if f in LAST: return LAST[f]
    if l not in M: M[l] = WhisperModel('small' if l == 'sv' else 'base.en', device='cpu', compute_type='int8')
    a = ladda(f); w = [x for s in M[l].transcribe(a[:16000 * 7], language=l, word_timestamps=True)[0] for x in s.words]
    i = next((n for n, x in enumerate(w) if re.search(r'^\W*(väg|going)\b', x.word.strip().lower())), None)
    if i is None: LAST[f] = None; print('  ingen inledning i', f.relative_to(ROT), ' '.join(x.word.strip() for x in w[:12])); return None
    o = subprocess.run(['ffmpeg', '-t', '7', '-i', str(f), '-af', 'silencedetect=noise=-38dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
    ty = list(zip(map(float, re.findall(r'silence_start: ([\d.]+)', o)), map(float, re.findall(r'silence_end: ([\d.]+)', o))))
    s = min(ty, key=lambda t: abs(t[0] - w[i].end)); LAST[f] = (*s, ' '.join(x.word.strip() for x in w[:i + 3]), abs(s[0] - w[i].end)); return LAST[f]
SEK = {}
for slug, t in T.items():
    if slug == 'om': continue
    for l in ('sv', 'en'):
        for n, (s, d, *_) in enumerate(t['platser'], 1):
            if d == n: continue
            L = ROT / 'assets' / s / ('ljud' if l == 'sv' else 'ljud-en'); egen, ratt = L / ('d%d_10.mp3' % d), L / ('d%d_10.mp3' % n)
            a, b = skarv(ratt, l), skarv(egen, l)
            if not a or not b: print('SAKNAS', slug, l, n, s, d); continue
            namn = '%s-%s-d%d_10' % (slug, l, n); ut = UT / (namn + '.mp3')
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(ratt), '-i', str(egen), '-filter_complex',
                '[0:a]atrim=0:%.3f,asetpts=N/SR/TB,aresample=44100[x];[1:a]atrim=%.3f,asetpts=N/SR/TB,aresample=44100[y];[x][y]concat=n=2:v=0:a=1' % ((a[0] + a[1]) / 2, (b[0] + b[1]) / 2), '-ac', '1', '-ar', '44100', '-b:a', '96k', str(ut)], check=True)
            SEK[namn] = round(len(ladda(ut)) / 16000, 2); print('%-28s %-18s %d→%d  %s | %s%s' % (namn, s, d, n, a[2], b[2], '  KONTROLLERA' if max(a[3], b[3]) > .35 else ''), flush=True)
(UT / 'sek.json').write_text(json.dumps(SEK, indent=1) + '\n')
