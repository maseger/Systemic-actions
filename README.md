# systemicactions.com

Home of the book series *Systemic Actions – Systems Thinking for Leaders, From Theory to Mastery* by Mattias Seger.

A static, bilingual (English/Swedish) single page, deployed on Vercel.

- `index.html` – the page. Text in both languages sits side by side as `lang="en"` / `lang="sv"` elements; CSS shows the active one.
- `assets/site.js` – language switch (`?lang=sv`, saved choice, or browser language) and the free-resource cards. Each card posts to `/api/subscribe` and then links straight to the PDF on Drive.
- `assets/site.css` – styles. Colours and type follow the design system *Mattias Seger · Ledarskapsböcker* (lb- tokens: paper, forest, copper; Newsreader and IBM Plex Mono, self-hosted). It is separate from Luminus Böcker and Vreta.

No build step. Preview locally with `python3 -m http.server`.

## Sign-up (Resend)

Double opt-in through Resend (EU region, domain systemicactions.com).

- `api/subscribe.js` – checks the address and sends a bilingual confirmation email with a signed link.
- `api/confirm.js` – verifies the link, adds the contact to the segment *SA · Lista · EN/SV* and fires two events: `sa.freebie.confirmed` (payload `key`, `lang`) starts the automation *SA · Leverans av gratismaterial*; `sa.subscriber.new.en|sv` starts *SA · Välkomstserie · EN/SV* the first time an address confirms.
- `api/_lib/shared.js` – resource keys (F1_EN … F5_EN, F1_SV … F5_SV), segment ids, token signing.

Needs one environment variable in Vercel: `RESEND_API_KEY` (sending + contacts). The confirmation tokens are signed with a key derived from it.

## Band I: the pages behind the QR codes (`/b1/`)

The Swedish Standard edition of Volume I prints nine QR codes. They point to fixed short addresses, which carry no page or figure numbers because those may change: `/b1/p0` … `/b1/p4` (the poems) and `/b1/f1` … `/b1/f4` (the live figures). `/b1` lists them, and `b1/adresser.json` says what each one is, the book file and the pages in today's layout. The ten pages carry `noindex` until the book is out.

- Poem text and the words in the book's QR boxes are taken verbatim from the book files (the Standard is the master).
- `assets/b1/` – `b1.css`, `lang.js` (language before first paint, same `sa-lang` key as the home page), `b1.js` (switch and audio), `figurer.js` (the four figures; nothing external).
- Recordings: put `p0-sv.mp3` … `p4-sv.mp3` in `assets/b1/ljud/` **and** add the file name to `"filer"` in `b1/ljud.json`. The player appears only then; without it the page is complete. Files under `/assets/` are cached for a week, so give a replaced recording a new name.
- Words of wisdom: `/b1/v0`, `/b1/v1`, `/b1/v2`, `/b1/v5` … `/b1/v26` (N = chapter), one page per chapter with the saying and Mattias Seger's three paragraphs, verbatim from the approved text files and in Swedish only (English mode shows the Swedish text with one line saying the English comes with the English edition). A reading is added by copying `vN-sv.mp3` to `assets/b1/ljud/`, adding the name to `"filer"` in `b1/ljud.json` and raising `"version"`; the team's `ljud.py` does exactly that from the folder of chosen takes.

## Julspåret (`/julklapp`)

A family Christmas quiz in the style of *På spåret*, Swedish only and `noindex`. `/julklapp` is the screen (TV, or a laptop mirrored to Apple TV): it shows a QR code, reads the clues aloud and keeps score. `/julklapp/spela?k=KOD` is the phone page behind the QR code: name first, then answers.

- Two parts with two questions each: part 1 is the musical (the venue, then the musical), part 2 is the book (Hultsfred, then the artist Bo Lundwall). Five levels per question (10, 8, 6, 4, 2 points). Points are the level at which the last answer was given, if it is right, minus 1 for every change of answer. The host can flip a judgement on the scoreboard.
- `assets/julklapp/tv.js` holds clues, answers and the slides: ChatGPT images in `assets/julklapp/bild/` (originals in Mattias' Drive image folder), photos of Sergels torg hot-linked from Wikimedia Commons with a byline (Rohan Pinto and ArildV, CC BY-SA 4.0; kallerna, CC BY-SA 3.0), and SVG drawn in code, which is also the fallback if an image fails to load; `mobil.js` knows no answers. `ljud/` has the narration (ElevenLabs, Mattias Seger's cloned voice, directed as a matter-of-fact quiz host); if a file is missing the browser's own Swedish voice reads instead.
- State lives in two tables in the Supabase project *Commander-champs*: `julklapp_spel` (one row per game code) and `julklapp_svar` (joins and answers). They are open to the publishable key by design; nothing personal beyond first names is stored. Drop both tables when the game is no longer needed.
- After the reveal, *En sak till* shows a closing Christmas picture (ChatGPT) with the title of Bo Lundwall's book *Målade möten* and a QR code to his own page; the book's cover and paintings are his and are not copied here.
- Apple TV has no browser, so the screen page is shown by AirPlay screen mirroring from a Mac, iPad or iPhone in landscape. The start button unlocks audio for iOS, keeps the screen awake and asks for full screen; the page can also be added to the Home Screen to run without Safari's bars.
- `/julklapp?prov` runs a fast silent rehearsal. `assets/julklapp/qr.js` is qrcode-generator 1.4.4 (MIT).
