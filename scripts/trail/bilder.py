#!/usr/bin/env python3
"""ChatGPT-original (png, 1672 × 941) -> 1600 × 900 JPEG q82.
    python3 scripts/trail/bilder.py <källmapp> <slug>        chicago-trail-<id>-a.png -> assets/<slug>/bild/<id>-a.jpg
    python3 scripts/trail/bilder.py <källmapp> omg           trail-omg-NN.png -> assets/trail/omg/omg-NN.jpg"""
import pathlib, sys
from PIL import Image
ROT = pathlib.Path(__file__).resolve().parent.parent.parent
src, slug = pathlib.Path(sys.argv[1]), sys.argv[2]
mal = ROT / 'assets' / ('trail/omg' if slug == 'omg' else slug + '/bild'); mal.mkdir(parents=True, exist_ok=True)
pre = 'trail-' if slug == 'omg' else slug + '-'
n = 0
for f in sorted(src.glob(pre + '*.png')):
    im = Image.open(f).convert('RGB'); w, h = im.size; k = max(1600 / w, 900 / h)
    im = im.resize((round(w * k), round(h * k)), Image.LANCZOS); w, h = im.size
    im = im.crop(((w - 1600) // 2, (h - 900) // 2, (w - 1600) // 2 + 1600, (h - 900) // 2 + 900))
    im.save(mal / (f.stem[len(pre):] + '.jpg'), quality=82, optimize=False, progressive=True); n += 1
print(n, 'bilder ->', mal)
