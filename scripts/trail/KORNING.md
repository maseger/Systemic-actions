# One run per city: how to build an English trail

Read this first in a new run. It carries what the `ortsparet-quiz` skill does not say about the English trails (`/<city>-trail`, "The <City> Trail"). The skill's standing rules still hold: merge a PR only on Mattias's explicit yes to that PR, nothing about AI in Facebook posts, post on Facebook only after the page is live, and always say what is tested and what is not.

## State (27 Dec 2026)

- Done, PR open, not merged: `chicago-trail` (#66, also carries the template, tools, shared surroundings images and README section), `detroit-trail` (#68).
- Half done: `boston-trail` (branch pushed: content, narration 83 clips, map; no PR). Place images: 12 of 20 were downloaded to `Downloads\luminus-foton` (`boston-trail-<id>-a|f.png`); missing or unverified: constitution-f, bunkerhill-f, library-a, library-f, fenway-a, fenway-f, arboretum-a, arboretum-f. None staged or converted. All twenty must pass the image rule below before the PR.
- Not started: Denver, Seattle, Ithaca (NY), Schenectady (NY), San Diego, Atlanta, Naples (Florida), Los Angeles, Lake Placid, Grand Rapids (Michigan), Buffalo (NY), Virginia Beach, Chesapeake, and Virginia's third city (Norfolk by the 2020 census; Richmond by the 2024 estimates: ask Mattias if he has not said).
- Chicago's and Detroit's watercolours were painted from written descriptions and were not compared with photographs of the places. They need the check in "Images" too.

## Branches

- `trail-bas` = `main` + template (`scripts/trail/mall/`), tools (`scripts/trail/*.py`), shared surroundings images (`assets/trail/omg/`), README section. Start each city with `git checkout -b <city>-trail origin/trail-bas`. If #66 has been merged, start from `origin/main` and take anything still missing from `trail-bas`.
- One PR per city against `main`. If `README.md` conflicts, keep both sides (other sessions add Swedish tracks at the same place).
- Commit as `git -c user.name=Claude -c user.email=noreply@anthropic.com`, with `PYTHONDONTWRITEBYTECODE=1` (never commit `__pycache__`).

## Steps

1. **Places and facts.** Ten places that together cover the city. Check every fact against a source, one page per place (en.wikipedia.org works with WebFetch; prefer the place's own site, the city, the National Park Service or the National Register where there is one). Check that the place still exists.
2. **Content.** `assets/<city>-trail/innehall.py`, same shape as `assets/chicago-trail/innehall.py`: `META` and ten `DELAR` with five clues (10, 8, 6, 4, 2), three questions with answer regexes, `bild=(watercolour motif, photo motif)`, `kallor`, `punkt`. `python3 assets/<city>-trail/innehall.py /home/claude/work/<city>-trail` builds `innehall.js`, stamps the code from the template, and writes `tal.json` and `meta.json`. It must report 0 errors.
3. **Narration.** ElevenLabs voice `wQAxcy6Lt3471wIcuqzG`, model `eleven_v4`, `generations_count: 1`, one flow per city, prefix `[calm, matter-of-fact television quiz host, clear and precise diction] `. Six takes: (intro, valkommen, slut, part 1), (2–3), (4–5), (6–7), (8–9), (10); `ljud.py <slug> tal.json status*.json --plan` prints the plan and later cuts the clips (it aligns with faster-whisper `base.en`; `pip install faster-whisper`). About 6,500 credits per city. Never record a take twice without a reason.
4. **Images.** See below.
5. **Map.** `karta.py <slug> <PFX> punkter.json prov.jpg`; Nominatim with a generic User-Agent (`systemicactions-trail/1.0`, never an e-mail address), one query at a time. Look at the preview with numbered points. Say which points are your own choice.
6. **Test.** `python3 scripts/trail/prov.py <slug> grupp` (about six minutes; run it with a long timeout). Expect solo score 40 on desktop and phone, and the group line `1.|Ann|100|10|110`.
7. **PR.** Say what is tested and what is not (nobody has listened to the audio; the live site is untested). Then wait for Mattias.

## Images: every watercolour is painted from the real motif

Mattias's rule (27 Dec 2026): all watercolours must have real motifs as their basis and be specific, just like the Swedish tracks. A generic "old brick factory" or "a lighthouse on a lake" is a failed image.

- Before writing a motif, look at real photographs of the place (image search, Wikimedia Commons, the place's own site). Write the motif from what is actually there: the named building or view, its materials and colours, the number of towers, arches or storeys, what stands beside it, the vantage point a visitor has, the season.
- The same holds for the photo-style image (`-f`): the same real place from another real vantage point.
- After each image is generated, put it next to a real photograph. Would someone from the city recognise the place? If not, tighten the motif and make it again. Log the final prompt and the reference you compared with in `bild/LOGG.md`.
- Paint the place, not a protected work: no reproductions of artworks, sculptures by living artists, logos, mascots or signage text. No text in the image and no AI marking. No people.
- The sixteen `assets/trail/omg/` surroundings images are generic American scenes shared by all trails (the Swedish tracks share Vretaspåret's in the same way). If Mattias wants those tied to each city too, they become sixteen named views per city under `assets/<city>-trail/bild/` and `OMG` in `tv.js` points there.

Making them (ChatGPT through Claude in Chrome, workspace "Luminus Business"): the helper is `scripts/trail/chatgpt.js` (rewritten from memory after the first run and not yet tried in this form: test it on one image first). One image per new chat, at most two images per browser call, about 60 s per image. Files land in `Downloads\luminus-foton` as `<slug>-<id>-a|f.png`; list that folder with a specific name prefix (a broad listing is huge), stage them, then `python3 scripts/trail/bilder.py <staged dir> <slug>` makes 1600×900 JPEGs.

Downloads were silently lost (the script said ok, no file arrived) while another session used ChatGPT in the same Chrome. Run images only when no other session is using the browser, and confirm every file by listing the folder before moving on.
