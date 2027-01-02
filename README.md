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

## Sverigespåret in seven languages, and the newsletter

`scripts/startsidor.py` writes `/sverigesparet` (Swedish) and `/sverigesparet/{en,es,fr,de,fi,ar}` plus a support page each; on sverigesparet.com they are `/`, `/en`, `/ar` … Texts: `assets/startsidor/sprak.json`; each trail's one-line description: `texter.json` (add the new trail there, otherwise the Swedish line is shown). Arabic is right-to-left. The quizzes themselves stay in Swedish. Season quizzes listed in `FORST` sit on top.

The sign-up form posts to `/api/sparbrev` (double opt-in, nothing stored before the link is opened). Confirmed addresses go to Resend with the topic *Sverigespåret · Nya orter* and `spar_sprak`; letters are sent as a broadcast to the General segment with that topic, so unsubscribing is handled by Resend.

### The look: Vreta Collective

The Sverigespåret pages carry the class `vc` on `<main>` (Trail of Places does not): big capitals in Instrument Sans with the last part of the name in Bodoni Moda italic, the nine team colours of Vreta Collective as a band, the map of the whole country in the page header with rails out to every place, and the watercolours as tall posters in one row per map. The rules are at the end of `assets/startsidor/start.css`; `liv.js` lets posters and headings glide in. A dot on a map shows that trail's card under the same map (`pass.js` copies the poster marked `data-kort`).

The bar at the top (`topp()` in `startsidor.py`) has the name, four tabs and the languages in a small menu. The tabs (Play, Map, Passport, Together) each show their part of the page, so it stays short: every part carries `data-grupp`, `<main data-vy>` says which one is shown, and `assets/startsidor/flikar.js` switches. Newsletter, queue and wishes belong to the group `mer` and are reached from the footer. A link to anything on the page (`#pass=…`, `#tips`, `#kvall=…`, `#karta-stockholm`) opens the right tab first, so **give a new part a `data-grupp`**, or it shows under every tab. `flikar.js` must stay first among the page's scripts. Without scripts the whole page is shown.

`assets/spar/motor/bakgrund.js` puts the trail's own watercolour behind the content instead of a plain green surface: soft, veiled and faint, like a painted backdrop. It uses the cover in `assets/startsidor/<slug>.jpg`, so **a new trail gets its background by itself** once `startsidor.py` has run. The start page fades slowly between the trails' watercolours and shows a place's own when its dot on the map is pressed. The backdrop is clearest on the opening page of a game and fainter during play, off in high-contrast mode and in print, and still when reduced motion is asked for.

### The map of Sweden and the travel passport

`assets/startsidor/orter.json` holds each trail's place name, province and position. **Add a new trail there**, or `startsidor.py` stops with a KeyError. The three watercolour maps come from `scripts/sverigekarta.py` (run again only when a crop changes); each dot lands on the most detailed map that has room for it.

The passport (`assets/spar/motor/pass.js`) stamps a trail when the final standings are shown. Stamps live in the browser's own storage: no account, nothing sent to a server. The games also run on systemicactions.com, a different origin from sverigesparet.com, so the link to the passport carries the stamps after `#pass=` and the start page merges them. The same link moves a passport to another device.

### Clue of the day and Challenge a friend

`assets/startsidor/dagens.js` picks one place a day from the date, so everyone gets the same one; season quizzes are left out and a place does not return within 30 days. The result and the streak stay in the browser. `?dag=20270101` shows another day when testing. Answers are judged by `assets/spar/motor/ratt.js`, the same code as in the games.

`assets/spar/motor/utmana.js` adds *Utmana en vän* after the final standings: a link with the name and score after `#utmaning=`, never sent to a server. The receiver sees what to beat, and afterwards who won.

### Province diploma and tips from the locals

`assets/startsidor/diplom.js` counts the stamps per province (`landskap` in `orter.json`) and offers a diploma to print when all of them are there. The name stays in the browser. The printout uses a copy outside the dialog, since not every browser prints dialogs.

`assets/startsidor/tips.js` sends tips to the Supabase table `spartips` (place, tip, optional name). Visitors can only add rows. **Nothing is shown before review:** read `tips`, write the text to show in `visning` and set `status` to `visad` (or `nej`). The final standings of each place trail link to the form with the place already chosen (`?ort=<slug>#tips`).

### Place against place and quiz night

After the final standings a player can add the score to a home place (`assets/spar/motor/ortskamp.js`, only on a press, once per trail and month and browser). Only place, trail and points go to the Supabase table `ortskamp`: visitors can add rows but not read them. A trigger adds them up in `ortskamp_stallning` (count and sum per place and month), which is all the start page reads (`assets/startsidor/ortskamp.js`). Three journeys are needed for the table; `#ortskamp=<slug>.<slug>` opens a duel. To take out a bad row, delete it in `ortskamp` and correct the sum by hand. It is a game without control: anyone can add points.

`assets/startsidor/kvall.js` makes an invitation to a quiz night. Trail, time, game code, name and greeting sit after `#kvall=` in the link and are never sent to a server; the host's own evenings stay in the browser. The guest gets a calendar file and joins with a code that is seven letters long, so that it never meets the four-letter codes the games make themselves. The host's link ends in `#vard=<code>`; `assets/spar/motor/kvall.js` hands that code to the screen before `tv.js` starts.

**After the journey.** `pass.js` fires `sparslut` when the final standings are shown, and `assets/spar/motor/efterat.js` collects what comes after in one place. New things there register with `SparEfterat.del(id, fn)` in a file of their own.

### Read more afterwards, and the school package

`python3 scripts/lasmer.py` turns `assets/lasmer/<slug>.txt` into `/<slug>/las-mer` (Swedish) and `/<slug>/read-more` (English): a short story, visiting tips, a map link and the sources for each of the ten places. Every fact must be found in a listed source. Five trails have it so far (Nacka, Norrmalm, Söder, Uppsala, Vreta); a new one also goes into the list in `assets/spar/motor/lasmer.js`, which shows the link after the final standings. Run the script again when a trail's images, names or map change.

`/skolpaket?spar=<slug>&sprak=sv|en` (`assets/skolpaket/`) prints any trail on paper: leader's sheet, clues and answers to read aloud, answer sheet, question sheet, map with answers and a sheet for making a trail of one's own. It reads the trail's own package, so nothing needs updating when a trail is added.

### Easy mode for children, and On the spot

`?barn` starts a trail in easy mode: simpler clues, questions with three answers to press, the slowest pace and the browser's own voice. The texts are in `assets/barn/<slug>.txt` (the first choice in the brackets is always the right one); `python3 scripts/barn.py` mixes the order, checks the answers and writes one file per language, which `assets/spar/motor/barn.js` puts in the place of the ordinary questions just before `tv.js` starts. An ordinary game in progress is put aside and comes back. Guests' phones turn the three choices in the question text into buttons. The stamp in the passport has no points, and the score does not count in Place against place or Challenge a friend. A new trail is also added to `BARN` in `start.js`.

*On the spot*: on the Read more pages, whoever stands at the place gets a bonus question and a gold stamp. `assets/lasmer/paplats.json` holds position, radius, question and answer. The browser's location is asked for only on a press, compared in the phone and never stored or sent. Gold stamps live in `localStorage` (`sparguld`); the passport link carries them as `g.<slug>.<place>.<date>`, and `assets/startsidor/guld.js` shows them. Private houses have a large radius so that nobody needs to go up to them.

### Theme trips, and the letter about new trails

`assets/tema/teman.json` gathers ten places from different trails around a theme: Slottsresan, Kyrkoresan, Bruksresan, Naturresan and Forntidsresan. `python3 scripts/tema.py` writes each one as a thin package (`/slottsresan` and so on). Clues and questions are copied from the trails, pictures and narration are used where they already are: the image names point into the trails' folders, and `SparTema` in `sek.js` tells `tv.js` where each clip is. **Run it again, and then `startsidor.py`, when a trail that is part of a theme has changed.** The ten-point clip says the number of the part, which is another one in the trail it comes from, so `scripts/tema_ljud.py` splices the right opening onto it (`assets/tema/ljud/`); run it before `tema.py` when the order in `teman.json` or the trails' clips have changed. The introduction and the closing line have no narration. Theme trips do not count in the passport or Place against place.

`api/sparutskick.js` makes the letter about new trails. After a push to `main` that changes `orter.json`, `.github/workflows/sparbrev.yml` waits for Vercel and calls it. It compares the trails on the site with the letters already in Resend (the slugs are in the broadcast's name), and makes one letter about what is new, at most one a day. The letter is in Swedish with a button to the English version, which opens in the browser (`?visa=<slug>&sprak=en`) and has a button back. **The letter stays a draft until the environment variable `SPARBREV_SKICKA` is `ja` in Vercel, which needs Mattias' yes.** `GET /api/sparutskick?visa=<slug>` shows what a letter looks like.

## Vretaspåret (`/vretasparet`)

The same *På spåret* format as Julspåret, for the area around Vreta, Ytternäs, Stabby, Bodarna, Hammarskog, Lurbo and Dalby. Swedish only and `noindex`. `/vretasparet` is the screen, `/vretasparet/spela?k=KOD` the phone page behind the QR code.

- Ten parts, one place each. Every part has two rounds: first *Vart är vi på väg?* (five clues at 10, 8, 6, 4 and 2 points; points are the level at which the last answer was given, if it is right, minus 1 for every change), then three free-text questions (a, b, c) about the place or a play on its name. The 60-second clock starts when the questions have been read; each right answer is 1 point and the last answer sent counts. The game runs through all ten parts by itself. After each reveal the host can flip a judgement (✓/✗), which holds the game until *Fortsätt* is pressed.
- The *Poäng* button in the top bar (or the P key) folds out the standings at any time, and the phone page has the same list under *Visa poäng*. Standings only count rounds whose answer has been shown, so the panel gives nothing away.
- `assets/vretasparet/innehall.py` is the single source for clues, questions, answers and the narration script; it writes `innehall.js`, which only the screen loads (`mobil.js` knows no answers). Answers are matched leniently with one pattern each. Facts come from Uppsala kommun's pages and reserve documents on Hammarskog, Naturkartan, Riksantikvarieämbetet's register for Dalby kyrka, Swedish Wikipedia and the Vreta-Ytternäs residents' association.
- `ljud/` has the narration (ElevenLabs, Mattias Seger's cloned voice, matter-of-fact quiz host). Parts 2–10 were recorded as two takes per part and cut at the pauses; all thirty questions were rewritten on 2026-12-26 at Mattias' request: none can be answered from the clues of the travel question, and each part's third question is a word play with a long jump from the place name (Lurbo → Lurpak, Dalby → Dolby). Question and answer clips were re-recorded for all ten parts. `sek.js` has each clip's length, used as fallback timing. `bild/` has one watercolour and one photographic image (reveal and question round) per place, plus sixteen watercolours of the surrounding countryside (`omg-01` … `omg-16`). The clue round shows a different surroundings image at 10, 8, 6 and 4 points (`nivabild` in `tv.js` picks four per part) and the place's own watercolour only at 2 points, so the picture gives nothing away early. All are AI-generated (Gemini and ChatGPT; prompts in `bild/LOGG.md`) and do not show the places as they look; the page footer says so (the caption on each image and the label line on the share image were removed at Mattias' request).
- State lives in `vretasparet_spel` and `vretasparet_svar` in the Supabase project *Commander-champs*, open to the publishable key by design; only first names are stored. Round `2·part − 1` is the place, `2·part` the three questions. The screen keeps the game in `localStorage`, so a reload offers *Fortsätt från del N*.
- The page opens with a choice. *Jag spelar själv* runs the whole game on one screen (computer, tablet or phone, portrait allowed) with answer fields on the page and no network; *Vi är ett sällskap* is the TV lobby with phones. After the final standings, `dela.js` draws a result image (1080 × 1350) and offers the phone's share sheet, a Facebook link share and *Spara bilden*; Instagram has no web share link, so it goes through the share sheet or the saved image. Phones in a group get the same box with their own score. The opening screen also has *Dela quizen* (share sheet, Facebook link share or *Kopiera länken*).
- The lobby explains the setup in three steps (share the screen to a TV, join by phone, start) and *Lyssna på introduktionen* reads it aloud (`ljud/valkommen.mp3`); it plays on request because browsers need a tap before audio.
- Before the final standings the screen shows a map of the ten places for 15 seconds (`karta.js` + `bild/karta.jpg`). The map is real geography: Stamen Design's watercolour tiles (CC BY 4.0, data © OpenStreetMap, credited on the page), stitched and cropped, with each marker placed from the place's OpenStreetMap coordinates. Nackaspåret has the same view.
- `/vretasparet?prov` runs a fast silent rehearsal and `?del=N` starts at part N. The page reuses `assets/julklapp/julklapp.css`, `gemensam.js` and `qr.js`.

## Nackaspåret (`/nackasparet`)

The Vretaspåret game for Nacka: Hellasgården, Nacka gård, Kristinas jaktslott at Stora Sickla, Svindersvik, Danvikshem, Nacka strand, Nyckelviken, Baggensstäket, Erstavik and Saltsjöbaden. Same code, copied to `nackasparet/` and `assets/nackasparet/` with its own content, narration and place images; see the Vretaspåret section for how it works.

- `assets/nackasparet/innehall.py` is the single source and writes `innehall.js` (`window.NACKA_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts come from Nacka kommun's culture programme and signs, Sjöhistoriska museet's reports on Svindersviken and general reference works. "Kristinas jaktslott" is the local name Mattias gave for the white house at Stora Sickla (about where Bauhaus stands now); the clues say "i folkmun" and the first question notes that some twenty houses in Sweden carry that name.
- It shares the Supabase tables `vretasparet_spel` and `vretasparet_svar` with Vretaspåret (games are keyed by their random code) but keeps its own `localStorage` key.
- The sixteen `omg-*` surroundings watercolours are the same files as Vretaspåret's; the twenty place images are logged in `assets/nackasparet/bild/LOGG.md`.

## Söderspåret (`/sodersparet`)

The Vretaspåret game for Gamla stan and Södermalm: Kungliga slottet, Storkyrkan, Stortorget, Mårten Trotzigs gränd, Riddarholmskyrkan, Slussen, Mosebacke, Katarina kyrka, Münchenbryggeriet and Långholmen. Same code as Nackaspåret, copied to `sodersparet/` and `assets/sodersparet/`; see the Vretaspåret section for how it works.

- `assets/sodersparet/innehall.py` is the single source and writes `innehall.js` (`window.SODER_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts were checked on 2026-12-26 against English Wikipedia and web searches; the ones that rest on general reference only are listed as unconfirmed in the pull request that added the game.
- The narration was recorded as 21 takes and cut at the pauses (`ljud/`, 83 clips).
- The map before the final standings is built from Stamen Design's watercolour tiles (zoom level 15).
- It shares the Supabase tables with the other games and keeps its own `localStorage` key. The `omg-*` surroundings watercolours are Vretaspåret's; the twenty place images, the map and the narration are logged in `assets/sodersparet/bild/LOGG.md`.

## Ålandsspåret (`/alandssparet`)

The same game for Åland: Märket, Eckerö post- och tullhus, Pommern, Jomala kyrka, Önningeby, Getabergen, Kastelholms slott, Bomarsunds fästning, Lumparn and Kökars kloster. Content in `assets/alandssparet/innehall.py` (Swedish) and `en.txt` (English), narration in both languages, images logged with their reference photographs in `bild/LOGG.md`. Åland has no Swedish province, so `orter.json` has no `landskap` for it. The map point for Lumparn is our own choice (the middle of the water).

## Väddöspåret (`/vaddosparet`)

The Vretaspåret game for Väddö and the country around it: Väddö kanal, Älmsta, Roslagens sjöfartsmuseum at Kaplansbacken, Ortala bruk, Väddö kyrka, Barnens ö, Hallstavik, Herräng, Singö and Grisslehamn. Same code, copied to `vaddosparet/` and `assets/vaddosparet/` with its own content, narration and place images; see the Vretaspåret section for how it works.

- `assets/vaddosparet/innehall.py` is the single source and writes `innehall.js` (`window.VADDO_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts come from Swedish Wikipedia (Väddö kanal, Älmsta, Grisslehamn, Barnens ö, Ortala, Väddö kyrka, Singö, Singö kyrka, Herräng, Hallstavik, Roslagens sjöfartsmuseum, read 2026-12-26), Roslagen's visitor pages, Upplands fornminnesförening's yearbook 1948 on the museum's opening and Sveriges runinskrifter on U 593.
- Narration: ElevenLabs, the same voice and tone as the other two. Parts 3–10 were recorded as two takes per part and cut at the silences between clips, located with the word timings.
- It shares the Supabase tables `vretasparet_spel` and `vretasparet_svar` with Vretaspåret (games are keyed by their random code) but keeps its own `localStorage` key.
- The sixteen `omg-*` surroundings watercolours are the same files as Vretaspåret's; the twenty place images are logged in `assets/vaddosparet/bild/LOGG.md`.
- Before the final standings the screen shows the map of the ten places (`karta.js` + `bild/karta.jpg`), built like Vretaspåret's from Stamen Design's watercolour tiles (zoom 12) and OpenStreetMap coordinates. Four places lie within three kilometres of each other around Älmsta, so their markers are pushed apart by up to about one kilometre to stay readable; the other six sit on their coordinates. Barnens ö is placed at the nature reserve's point and Singö at the island's.

## Fagerstaspåret (`/fagerstasparet`)

The same game for the Fagersta area, along Strömsholms kanal: Vad, Semla, Fagersta, Västanfors, Åmänningen, Västervåla, Engelsbergs bruk, Oljeön, Dunshammar and Trummelsberg. Same code, copied to `fagerstasparet/` and `assets/fagerstasparet/`; see the Vretaspåret section for how it works.

- `assets/fagerstasparet/innehall.py` is the single source and writes `innehall.js` (`window.FAGERSTA_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts come from Ekomuseum Bergslagen's pages (Västanfors, Fagersta, Semla, Strömsholms kanal, Engelsbergs bruk, Oljeön, Dunshammar, Trummelsberg), Svenska kyrkan's descriptions of Västanfors and Västervåla churches, Swedish Wikipedia (Västanfors, Trummelsbergs bruk, Åmänningen) and Naturkartan (Vad).
- It shares the Supabase tables `vretasparet_spel` and `vretasparet_svar` and keeps its own `localStorage` key. Narration, place images and the map are logged in `assets/fagerstasparet/bild/LOGG.md`.

## Gävlespåret (`/gavlesparet`)

The same game for Gävle, along Gavleån from Storsjön to the sea: Forsbacka bruk, Boulognerskogen, Heliga Trefaldighets kyrka, Gävlebocken, Gävle slott, Gamla Gefle, Gevalia, Sveriges Järnvägsmuseum, Furuviksparken and Limön. Same code, copied to `gavlesparet/` and `assets/gavlesparet/`; see the Vretaspåret section for how it works.

- `assets/gavlesparet/innehall.py` is the single source and writes `innehall.js` (`window.GAVLE_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts come from Länsstyrelsen Gävleborg (Gävle slott, Forsbacka herrgård, Tolvfors bruk, Limöns naturreservat and its skötselplan), Länsmuseet Gävleborg's report 2022:20 on Forsbacka herrgård, Svenska kyrkan Gävle's history of Heliga Trefaldighets kyrka and its renovation pages, Visit Gävle (the culture walk, Gävlebockens öde, the goat's FAQ, Boulognerskogen, Limön), Järnvägsmuseet's own pages, JDE's account of Gevalia's history and Parks and Resorts' press release on Furuvik, all read 2026-12-26.
- The map before the final score has two panels: an overview on the left (Forsbacka, Furuvik, Limön) and central Gävle on the right, because seven of the places lie within a few kilometres of each other.
- It shares the Supabase tables `vretasparet_spel` and `vretasparet_svar` and keeps its own `localStorage` key. Narration, place images and the map are logged in `assets/gavlesparet/bild/LOGG.md`.

## Östermalmsspåret (`/ostermalmssparet`)

The Vretaspåret game for Östermalm, Gärdet and Djurgården: Dramaten, Östermalms saluhall, Hedvig Eleonora kyrka, Humlegården, Stockholms stadion, Kaknästornet, Rosendals slott, Skansen, Gröna Lund and Vasamuseet. Same code as Nackaspåret, copied to `ostermalmssparet/` and `assets/ostermalmssparet/`; see the Vretaspåret section for how it works.

- `assets/ostermalmssparet/innehall.py` is the single source and writes `innehall.js` (`window.OSTERMALM_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts were checked on 2026-12-26 against English Wikipedia and web searches; the ones that rest on general reference only are listed as unconfirmed in the pull request that added the game.
- The narration was recorded as 21 takes and cut at the pauses (`ljud/`, 83 clips).
- The map before the final standings is built from Stamen Design's watercolour tiles (zoom level 15).
- It shares the Supabase tables with the other games and keeps its own `localStorage` key. The `omg-*` surroundings watercolours are Vretaspåret's; the twenty place images, the map and the narration are logged in `assets/ostermalmssparet/bild/LOGG.md`.

## Danderydsspåret (`/danderydssparet`)

The same game for Danderyd: Stocksundet, Cedergrenska tornet, Tranholmen, Danderyds sjukhus, Danderyds kyrka, Ekebysjön, Institut Mittag-Leffler, Djursholms slott, Djursholms kapell and Enebyberg. Same code, copied to `danderydssparet/` and `assets/danderydssparet/` with its own content, narration, place images and map; see the Vretaspåret section for how it works.

- `assets/danderydssparet/innehall.py` is the single source and writes `innehall.js` (`window.DANDERYD_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts come from Danderyds kommun (Djursholms slott, kulturmiljöhandboken, Ekebysjöns reserve leaflet), Svenska kyrkan (Danderyds kyrka, Djursholms kapell), Institut Mittag-Leffler's own history page, Stockholmskällan (Mörby lasarett), Riksantikvarieämbetet's rune register (U 128) and Wikipedia (Stocksundet, Tranholmen, Enebyberg). The tower clue says "nära hundra år" because sources disagree on when the interior was finished.
- The narration was recorded as 21 takes and cut at the pauses (`ljud/`, 83 clips). It shares the Supabase tables `vretasparet_spel` and `vretasparet_svar` and keeps its own `localStorage` key.
- The sixteen `omg-*` surroundings watercolours are the same files as Vretaspåret's; the twenty place images and the map are logged in `assets/danderydssparet/bild/LOGG.md`.

## Norrmalmsspåret (`/norrmalmssparet`)

The Vretaspåret game for Stockholm's northern inner city (Skeppsholmen, Blasieholmen, Norrmalm, Vasastan, Birkastan and Kungsholmen): af Chapman, Nationalmuseum, Kungsträdgården, Sergels torg, Adolf Fredriks kyrka, Observatorielunden, Stadsbiblioteket, Rörstrand, Rålambshovsparken and Stadshuset. Same code as Nackaspåret, copied to `norrmalmssparet/` and `assets/norrmalmssparet/`; see the Vretaspåret section for how it works.

- `assets/norrmalmssparet/innehall.py` is the single source and writes `innehall.js` (`window.NORRMALM_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts were checked on 2026-12-26 against English Wikipedia and web searches; the ones that rest on general reference only are listed as unconfirmed in the pull request that added the game.
- The narration was recorded as 21 takes and cut at the pauses (`ljud/`, 83 clips).
- The map before the final standings is built from Stamen Design's watercolour tiles (zoom level 15; the points for Stadsbiblioteket and Rörstrand were set by hand).
- It shares the Supabase tables with the other games and keeps its own `localStorage` key. The `omg-*` surroundings watercolours are Vretaspåret's; the twenty place images, the map and the narration are logged in `assets/norrmalmssparet/bild/LOGG.md`.

## Lidingöspåret (`/lidingosparet`)

The same game for Lidingö: Lidingöbron, Millesgården, Lidingö kyrka, the AGA factory in Skärsätra, Kappsta, Långängens gård, Elfviks gård, Fågelöudde, Bosön and Grönsta gärde. Same code, copied to `lidingosparet/` and `assets/lidingosparet/` with its own content, narration, place images and map; see the Vretaspåret section for how it works.

- `assets/lidingosparet/innehall.py` is the single source and writes `innehall.js` (`window.LIDINGO_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts come from Lidingö stad's kulturmiljöprogram, Naturkartan, Länsstyrelsen, Millesgården, Lidingöloppet and general reference works.
- It shares the Supabase tables `vretasparet_spel` and `vretasparet_svar` with the other games but keeps its own `localStorage` key.
- The sixteen `omg-*` surroundings watercolours are the same files as Vretaspåret's; the twenty place images and the map are logged in `assets/lidingosparet/bild/LOGG.md`. The place images show the settings, not the artworks at Millesgården or Kappsta.

## Solnaspåret (`/solnasparet`)

The Vretaspåret game for Solna, Sundbyberg and Haga: Karlbergs slott, Solna kyrka, Norra begravningsplatsen, Haga slott, Koppartälten, Ulriksdals slott, Strawberry Arena, Filmstaden, Lötsjön and Marabouparken. Same code as Nackaspåret, copied to `solnasparet/` and `assets/solnasparet/`; see the Vretaspåret section for how it works.

- `assets/solnasparet/innehall.py` is the single source and writes `innehall.js` (`window.SOLNA_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts were checked on 2026-12-26 against English Wikipedia and web searches; the ones that rest on general reference only are listed as unconfirmed in the pull request that added the game.
- The narration was recorded as 21 takes and cut at the pauses (`ljud/`, 83 clips).
- The map before the final standings is built from Stamen Design's watercolour tiles (zoom level 13).
- It shares the Supabase tables with the other games and keeps its own `localStorage` key. The `omg-*` surroundings watercolours are Vretaspåret's; the twenty place images, the map and the narration are logged in `assets/solnasparet/bild/LOGG.md`.

## Uppsalaspåret (`/uppsalasparet`)

The same game for Uppsala: Gamla Uppsala, Uppsala domkyrka, Gustavianum, Carolina Rediviva, Uppsala slott, Fyrisån, Ekeby bruk, Flogsta, Kungsängen and Linnés Hammarby. Same code, copied to `uppsalasparet/` and `assets/uppsalasparet/` with its own content, narration, place images and map; see the Vretaspåret section for how it works.

- `assets/uppsalasparet/innehall.py` is the single source and writes `innehall.js` (`window.UPPSALA_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump. Facts come from Svenska kyrkan's pages on the cathedral, Uppsala University's pages on Gustavianum, Carolina Rediviva, Silverbibeln and Linnés Hammarby, Länsstyrelsen and Naturkartan on Uppsala kungsäng, Uppsala kommun, SVT on Flogstavrålet, UTN on Forsränningen, and Wikipedia as support.
- It shares the Supabase tables `vretasparet_spel` and `vretasparet_svar` with the other games but keeps its own `localStorage` key.
- The sixteen `omg-*` surroundings watercolours are the same files as Vretaspåret's; the twenty place images, the map and the narration are logged in `assets/uppsalasparet/bild/LOGG.md`.

## Sigtunaspåret (`/sigtunasparet`)

The Vretaspåret game for Sigtuna kommun: Stora gatan, Mariakyrkan, S:t Olofs kyrkoruin, Sigtuna rådhus, Sigtunastiftelsen, Wenngarns slott, Steninge slott, Rosersbergs slott, Skånelaholms slott and Arlanda. Same code as Nackaspåret, copied to `sigtunasparet/` and `assets/sigtunasparet/`; see the Vretaspåret section for how it works.

- `assets/sigtunasparet/innehall.py` is the single source and writes `innehall.js` (`window.SIGTUNA_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump. `platstal` gives a place name as it is read aloud (S:t → Sankt).
- Facts come from Destination Sigtuna's guides and walking map, Sigtuna museum's reports (Stora gatan, S:t Olof, the town hall), Svenska kyrkan in Sigtuna, Sigtunastiftelsen, Kungliga slotten (Rosersberg), Vitterhetsakademien (Skånelaholm) and Swedavia (Arlanda), with Wikipedia as support for Wenngarn and Steninge. Skokloster is left out because it lies in Håbo kommun.
- The map (`bild/karta.jpg`, `karta.js`) is an overview at zoom 13 with an inset of Sigtuna town at zoom 16, because five of the places lie within a few hundred metres of each other; the first five points sit in the inset.
- It shares the Supabase tables with the other games and keeps its own `localStorage` key. The `omg-*` surroundings watercolours are Vretaspåret's; the twenty place images are logged in `assets/sigtunasparet/bild/LOGG.md`.

## Säter–Hedemoraspåret (`/saterhedemorasparet`)

The same game for Säter and Hedemora in southern Dalarna, five places in each: Östra Silvberg, Bispbergs klack, Säterdalen, Åsgårdarna, Säters sjukhus at Skönvik, Hovran, Teaterladan, Garpenbergs gruvkapell, Kloster with the Gudsberga ruin, and Stjärnsund. Same code, copied to `saterhedemorasparet/` and `assets/saterhedemorasparet/` with its own content, narration, place images and map; see the Vretaspåret section for how it works.

- `assets/saterhedemorasparet/innehall.py` is the single source and writes `innehall.js` (`window.SATERHEDEMORA_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump. Facts come from Länsstyrelsen Dalarna (reserve pages and byggnadsminne descriptions), Naturkartan, Visit Dalarna, Nationalencyklopedin, Läkartidningen, Dalarnas museum and Boliden.
- The narration was recorded as 21 takes and cut at the pauses (`ljud/`, 83 clips). It shares the Supabase tables `vretasparet_spel` and `vretasparet_svar` and keeps its own `localStorage` key.
- The sixteen `omg-*` surroundings watercolours are the same files as Vretaspåret's; the twenty place images, the narration and the map are logged in `assets/saterhedemorasparet/bild/LOGG.md`.

## Ådalsspåret (`/adalssparet`)

The same game for Kramfors and Ådalen, travelling up the Ångermanälven: Sandöbron, Lunde, Kramfors, Icktjärnsberget, Box kraftverk, Kungsgården in Bjärtrå, Sandslån, Ytterlännäs gamla kyrka, Häxberget and Styresholm. Same code, copied to `adalssparet/` and `assets/adalssparet/` with its own content, narration, place images and map; see the Vretaspåret section for how it works.

- `assets/adalssparet/innehall.py` is the single source and writes `innehall.js` (`window.ADALEN_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump. Facts come from Länsstyrelsen Västernorrland (Sandöbron, Icktjärnsberget, the cross-plan house at Kungsgården), Västernorrlands museum (Styresholm), Svenska kyrkan in Kramfors (Ytterlännäs gamla kyrka), hogakusten.com (Häxberget), High Coast Whisky (Box), SVT and Sveriges Radio (Ådalen 1931) and Swedish and English Wikipedia.
- The narration was recorded as 21 takes and cut at the pauses (`ljud/`, 83 clips). It shares the Supabase tables `vretasparet_spel` and `vretasparet_svar` and keeps its own `localStorage` key.
- The map is at zoom level 11, since the ten places span 22 km; markers closer than one marker's width are drawn slightly apart. The sixteen `omg-*` surroundings watercolours are the same files as Vretaspåret's; the twenty place images, the map and the narration are logged in `assets/adalssparet/bild/LOGG.md`.

## Siljansspåret (`/siljanssparet`)

The same game for Leksand and Rättvik, along the east side of Siljan from south to north: Insjön, Leksands kyrka, Hildasholm, Sammilsdalen, Holens gammelgård in Tällberg, Vidablick, Långbryggan, Nittsjö, Dalhalla and Styggforsen. Same code, copied from `nackasparet/` to `siljanssparet/` and `assets/siljanssparet/` with its own content, narration, place images and map; see the Vretaspåret section for how it works.

- `assets/siljanssparet/innehall.py` is the single source and writes `innehall.js` (`window.SILJAN_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts come from Länsstyrelsen Dalarna (the listed-building texts on Hildasholm and Hembygdsgården Holen, the reserve page on Styggforsen), Svenska kyrkan and Swedish Wikipedia on Leksands kyrka, hildasholm.org, Clas Ohlson's own history pages, dalhalla.se, Visit Dalarna and Naturkartan. Weaker sources: Vidablick's opening date and step count (a visitor guide; Visit Dalarna gives another year) and Nittsjö's early years (dealers' descriptions). Hildasholm's building year follows the house's own site (1910), not Länsstyrelsen's text (1906).
- The narration was recorded as 21 takes and cut at the pauses (`ljud/`, 83 clips). It shares the Supabase tables `vretasparet_spel` and `vretasparet_svar` with the other games but keeps its own `localStorage` key.
- The sixteen `omg-*` surroundings watercolours are the same files as Vretaspåret's; the twenty place images, the map and the narration are logged in `assets/siljanssparet/bild/LOGG.md`. The map is portrait, and the three places in central Leksand are drawn apart with leader lines.

## Vallentunaspåret (`/vallentunasparet`)

The same game for Vallentuna: Arkils tingstad, Vallentuna kyrka, Kvarnbadet, Lindholmens gård, Granbyhällen, Kårsta station, Vada sjökullar, Brottby kvarn, Össeby kyrkoruin and Angarnssjöängen. Same code, copied to `vallentunasparet/` and `assets/vallentunasparet/` with its own content, narration, place images and map; see the Vretaspåret section for how it works.

- `assets/vallentunasparet/innehall.py` is the single source and writes `innehall.js` (`window.VALLENTUNA_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts come from Stockholms läns museum's Runriket guide, Stockholms stift's church descriptions, Vallentuna församling and Össeby församling, Länsstyrelsen and Naturkartan (Angarnssjöängen, Vada sjökullar), Vallentuna kommun (Kvarnbadet), rundata.info and Wikipedia (Lindholmens gård, Brottby kvarn, Roslagsbanan).
- The narration was recorded as 21 takes and cut at the pauses (`ljud/`, 83 clips). It shares the Supabase tables `vretasparet_spel` and `vretasparet_svar` and keeps its own `localStorage` key.
- The sixteen `omg-*` surroundings watercolours are the same files as Vretaspåret's; the twenty place images and the map are logged in `assets/vallentunasparet/bild/LOGG.md`. The place images show invented serpent-band carvings, not the real inscriptions.

## Ekeröspåret (`/ekerosparet`)

The Vretaspåret game for Ekerö kommun: Drottningholms slott, Ekebyhovs slott, Helgö, Barnbyn Skå, Svartsjö slott, Stenhamra, Eldgarnsö, Munsö kyrka, Hovgården on Adelsö and Birka. Same code, copied from `nackasparet/` to `ekerosparet/` and `assets/ekerosparet/` with its own content, narration, place images and map; see the Vretaspåret section for how it works.

- `assets/ekerosparet/innehall.py` is the single source and writes `innehall.js` (`window.EKERO_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts come from Länsstyrelsen and Naturkartan (Eldgarnsö), Svenska kyrkan and Stockholms stift (Munsö kyrka), Statens fastighetsverk and the 1888 riksdag papers (Svartsjö), Unesco and Riksantikvarieämbetet (Birka, Hovgården, Drottningholm), Stockholm city documents (Barnbyn Skå) and Wikipedia as support (Ekebyhov, Helgö, Stenhamra).
- It shares the Supabase tables `vretasparet_spel` and `vretasparet_svar` with the other tracks (games are keyed by their random code) but keeps its own `localStorage` key.
- The map (`karta.js`, `bild/karta.jpg`) is Stamen Design's watercolour tiles at zoom 13, with markers from OpenStreetMap coordinates. Two markers are approximations: Barnbyn Skå sits on the hamlet Skå-Edeby, and Stenhamra on the village centre rather than the quarry.
- The sixteen `omg-*` surroundings watercolours are the same files as Vretaspåret's; the twenty place images are logged in `assets/ekerosparet/bild/LOGG.md`.

## Gotlandsspåret (`/gotlandssparet`)

The Vretaspåret game for Gotland: Visby ringmur, Almedalen, Lummelundagrottan, Slite, Bungemuseet, Langhammars on Fårö, Roma kloster, Torsburgen, Stora Karlsö and Hoburgen. Same code as Sigtunaspåret, copied to `gotlandssparet/` and `assets/gotlandssparet/`; see the Vretaspåret section for how it works.

- `assets/gotlandssparet/innehall.py` is the single source and writes `innehall.js` (`window.GOTLAND_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump. Facts come from Länsstyrelsen i Gotlands län's pages on the reserves and heritage sites, Naturkartan, Region Gotland, Sjöfartsverket, Heidelberg Materials, Bungemuseet and Wikipedia.
- The narration was recorded as 21 takes and cut at the pauses (`ljud/`, 83 clips).
- The map before the final standings shows the whole island with an inset of Visby's old town for the first two places.
- It shares the Supabase tables with the other games and keeps its own `localStorage` key. The `omg-*` surroundings watercolours are Vretaspåret's; the twenty place images, the map and the narration are logged in `assets/gotlandssparet/bild/LOGG.md`.

## Värmdöspåret (`/varmdosparet`)

The Vretaspåret game for Värmdö kommun: Gustavsbergs porslinsfabrik, Skeviks grotta, Artipelag, Björnö naturreservat, Strömma kanal, Värmdö kyrka, Siggesta gård, Fredriksborgs fästning, Sandhamn and Bullerön. Same code as Sigtunaspåret, copied to `varmdosparet/` and `assets/varmdosparet/`; see the Vretaspåret section for how it works.

- `assets/varmdosparet/innehall.py` is the single source and writes `innehall.js` (`window.VARMDO_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump.
- Facts come from Stockholms stift's church description (Värmdö kyrka), Länsstyrelsen and Naturkartan (Björnö, Skevik, Bullerö), Svenska kyrkan's text on the Skevik community, Artipelag's own site, Gustavsberg's company history and Nationalmuseum, Värmdö kommun's planning documents (Siggesta), Vaxholm's and Destination Vaxholm's fortress guides (Fredriksborg) and Sandhamn's own history page. Strömma kanal has no dated facts because no good source for its building years was found; Baggensstäket is left out because Nackaspåret has it.
- The map (`bild/karta.jpg`, `karta.js`) is one overview at zoom 12. The point for Björnö is the beach Torpesand.
- It shares the Supabase tables with the other games and keeps its own `localStorage` key. The `omg-*` surroundings watercolours are Vretaspåret's; the twenty place images are logged in `assets/varmdosparet/bild/LOGG.md`.

## Tyresöspåret (`/tyresosparet`)

The Vretaspåret game for Tyresö: Kumla herrgård, Tyresö centrum, Alby friluftsgård, Nyfors, Uddby kraftstation, Tyresö slott, Tyresö kyrka, Prinsvillan, Telegrafberget and Tyresta nationalpark. Same code as Sigtunaspåret, copied to `tyresosparet/` and `assets/tyresosparet/`; see the Vretaspåret section for how it works.

- `assets/tyresosparet/innehall.py` is the single source and writes `innehall.js` (`window.TYRESO_DELAR`). No question can be answered from the clues of its own travel question, and question c is a word play with a long jump. Facts come from Naturkartan and Tyresö kommun's signs (Nyfors, Uddby, Alby, Kumla, Telegrafberget), Svenska kyrkan Tyresö, Nordiska museet, Länsstyrelsen and Wikipedia.
- The narration was recorded as 21 takes and cut at the pauses (`ljud/`, 83 clips).
- It shares the Supabase tables with the other games and keeps its own `localStorage` key. The `omg-*` surroundings watercolours are Vretaspåret's; the twenty place images and the map are logged in `assets/tyresosparet/bild/LOGG.md`.

## Upplandsspåret (`/upplandssparet`)

The Vretaspåret game for the province of Uppland, from lake Mälaren to the river Dalälven: Härkeberga kyrka, Skoklosters slott, Örbyhus slott, Älvkarleby, Lövstabruk, Dannemora gruva, Öregrund, Arholma, Pythagoras in Norrtälje and Vaxholms kastell. A package on the shared engine, built with `bygg_sv.py`; places that already have a part in another trail in Uppland are left out.

- `assets/upplandssparet/innehall.py` is the single source. Sources for every part are listed in `assets/upplandssparet/bild/LOGG.md`: Länsstyrelsen i Uppsala län, Svenska kyrkan, Skoklosters slott, Örbyhus slott, Vattenfall, Norrtälje kommun and Wikipedia.
- The twenty place images are made from photographs of the real places on Wikimedia Commons and compared with them; addresses and motifs are in `bild/motiv.json` and `bild/LOGG.md`.

## Skånespåret (`/skanesparet`)

The Vretaspåret game for the province of Skåne, from Öresund to Hanöbukten: Kullens fyr, Sofiero slott, Ven, Söderåsens nationalpark, Lunds domkyrka, Malmöhus slott, Smygehuk, Ales stenar, Glimmingehus and Heliga Trefaldighetskyrkan in Kristianstad. A package on the shared engine, built with `bygg_sv.py`.

- `assets/skanesparet/innehall.py` is the single source. Sources for every part are listed in `assets/skanesparet/bild/LOGG.md`: Svenska kyrkan, Sveriges nationalparker, Länsstyrelsen Skåne, Malmö stad, Visit Trelleborg, Svenska Fyrsällskapet, Lex.dk and Wikipedia.

## Västergötlandsspåret (`/vastergotlandssparet`)

The Vretaspåret game for the province of Västergötland, from the river Göta älv to Lake Vättern: Trollhättefallen, Nääs slott, Torpa stenhus, Habo kyrka, Karlsborgs fästning, Ekornavallen, Hornborgasjön, Varnhems klosterkyrka, Kinnekulle and Läckö slott. A package on the shared engine, built with `bygg_sv.py`.

- `assets/vastergotlandssparet/innehall.py` is the single source. Sources for every part are listed in `assets/vastergotlandssparet/bild/LOGG.md`: Länsstyrelsen Västra Götaland, Naturvårdsverket, Trafikverket, Riksarkivet, Svenska kyrkan, Läckö slott, Västsverige and Wikipedia.

## Medelpadsspåret (`/medelpadssparet`)

The Vretaspåret game for the province of Medelpad, from the forests in the west to the Gulf of Bothnia: Haverö strömmar, Borgsjö kyrka, Flataklocken, Lidens gamla kyrka, Högoms gravfält, Stenstan in Sundsvall, Alnön, Merlo slott, Indalsälvens delta and Galtströms bruk. A package on the shared engine, built with `bygg_sv.py`.

- `assets/medelpadssparet/innehall.py` is the single source. Sources for every part are listed in `assets/medelpadssparet/bild/LOGG.md`: Länsstyrelsen Västernorrland, Uppsala universitet, Ånge kommun, SCA, Centrum för Näringslivshistoria, Visit Sweden and Wikipedia.

## Västmanlandsspåret (`/vastmanlandssparet`)

The Vretaspåret game for the province of Västmanland, from the forests of Bergslagen to the silver of Sala: Loka brunn, Nora, Ljusnarsbergs kyrka, Stripa gruva, Röda jorden, Arboga, Strömsholms slott, Anundshög, Västerås domkyrka and Sala silvergruva. A package on the shared engine, built with `bygg_sv.py`.

- `assets/vastmanlandssparet/innehall.py` is the single source. Sources for every part are listed in `assets/vastmanlandssparet/bild/LOGG.md`. `bild/motiv.json` holds the image prompts and their reference photographs; the images were made with GPT Image and compared with those photographs (results in `LOGG.md`). The map point for Röda jorden comes from Naturkartan.

## Södermanlandsspåret (`/sodermanlandssparet`)

The Vretaspåret game for the province of Södermanland, from the lakes in the west to the outermost archipelago: Julita gård, Malmköping, Rademachersmedjorna, Strängnäs domkyrka, Gripsholms slott, Nyköpingshus, Sankt Botvids kyrka, Stendörren, Trosa and Landsort. A package on the shared engine, built with `bygg_sv.py`.

- `assets/sodermanlandssparet/innehall.py` is the single source. Sources for every part are listed in `assets/sodermanlandssparet/bild/LOGG.md`. `bild/motiv.json` holds the image prompts and their reference photographs.

## Start pages for sverigesparet.com and trailofplaces.com

`/sverigesparet` lists the Swedish trails and `/trailofplaces` the English ones. `python3 scripts/startsidor.py` reads every trail's own `index.html`, makes the small cover images in `assets/startsidor/`, writes both pages and the redirects by host name in `vercel.json` (the domain root goes to its start page, `sverigesparet.com/nacka` to `/nackasparet`, `trailofplaces.com/boston` to `/boston-trail`). Run it again when a trail is added. All addresses on systemicactions.com work as before.

Below the trails the Swedish page shows the queue and lets a visitor wish for a place, and `/sverigesparet/stod` (`sverigesparet.com/stod`) is the support page. Both use `assets/startsidor/onska.js`: choose 9, 19 or 99 kr, Swish, press "Klart, jag har swishat", write a wish. As in the games the page cannot see the payment. Wishes go to `quizko`. Visitors can read only `id`, `skapad`, `plats`, `slug` and `status`, and only rows that have been read and given a `plats` and one of the statuses `planerad`, `byggs` or `klar`; the text they typed (`onskan`) is never shown. "Står på tur" is written by `startsidor.py` from `assets/startsidor/plan.json`: provinces, then their main towns, then municipalities, largest first (population from SCB), skipping what already has a trail. The main town is the county seat, or the largest town where there is none.

## Building a new Swedish trail (`scripts/trail/bygg_sv.py`)

**One engine, many packages.** All trails run on one engine, `assets/spar/motor/` (`start.js` loads the rest, `sida.js` holds the markup, `tv.js` the screen, `mobil.js` the phones, `dela.js` sharing). A trail is only a package: `assets/<slug>/paket.json` (names, texts, language, version), `innehall.js`, `sek.js`, `karta.js`, `ljud/` and `bild/`, plus two thin pages written by `python3 scripts/trail/paket.py <slug>|alla`. Swedish and English are the same engine; the package's `sprak` picks the language, and texts sit side by side as `S('svenska', 'English')` or `{svenska|English}`. When an engine file changes, raise `MOTOR` in `start.js` (never cached, see `vercel.json`) and every trail gets it at once. When a trail's content changes, run `paket.py <slug> hoj`. Never copy the engine into a trail. Julspåret (`/julklapp`) is an older game and not on the engine.

**Two languages.** Every trail exists in Swedish and English. The original sits in `innehall.py`; the other language is a plain text file, `assets/<slug>/en.txt` (or `sv.txt` for the American trails), turned into `innehall.en.js` / `innehall.sv.js` and the `andra` block of `paket.json` by `python3 scripts/trail/sprak.py <slug>|alla`, which also checks the answers. Puns are rewritten, not translated. `start.js` picks the language: `?sprak=en|sv` in the address first, then the player's earlier choice, then the trail's own language, except that a device in a US time zone gets English. Guests get the host's language through the join link. The narration in the other language lies in `ljud-en/` or `ljud-sv/` with its lengths in `sek.en.js` / `sek.sv.js`; until those exist (`sprak.py` sets `rost` when they do), the browser's own voice reads. `scripts/trail/rost_andra.py` writes the script for the recordings (numbers and years as words, five takes per trail) and `ljud.py` cuts them. Check afterwards that every `plats` and `facit` clip starts with its own first words. A new trail needs both languages; `startsidor.py` warns when one is missing. Test with `prov.py <slug> andra`.

**Readability and team play.** `las.js` adds the Aa button on every screen and phone: larger text, high contrast and, on the screen, a caption for what the voice says but the page does not show (the introduction and the closing line). The captions come from `tal` in `paket.json`, written by the build scripts from the same script the voice reads. The choices follow the browser across all trails (`sparlas`); sizes and colours sit last in `tema.css`. `lag.js` lets a table or a family play as one team on one device, on the shared screen or as one of several phones in a group: the team's name is in the standings, the members' names stay in the browser and only say whose turn it is to write.

**Three ways to play.** The start page offers *solo* (everything on one screen, no network), *a group on your phones* (`l-mobil`: the host's phone shows the QR code, reads aloud and plays too; the guests' phones show clue, picture and answers from `lage.ledtrad`, `lage.bild`, `lage.facit`) and *a group with a TV or computer* (`l-tv`: always landscape; on an upright phone the whole screen is drawn in an upright 16:9 frame). Sizes in `tv.css` and `stod.css` use `var(--vh)`/`var(--vw)` so that the frame can scale them; write new sizes the same way. If the host's own phone is locked or another app is opened, the game pauses.

**Motion.** `rorelse.css` and `rorelse.js` follow Vreta Collective 3.0, "Interaktivt och rörelse": views glide in once (700 ms, 60 ms apart), a thread is drawn under headings, in the time bars and between the ten places on the map (1.2 s), at most 40 seeds drift around headings, cards tilt at most 4° and only with a mouse, buttons answer with a ring, the place picture turns from watercolour to photo (280 ms), and hit areas are about 44 px. Everything is off with `prefers-reduced-motion`. Use the variables `--snabb`, `--lugn`, `--inglid`, `--trad` for new motion.

**Joining from elsewhere.** The lobby and the pause screen have *Kopiera länken* and *Dela länken* in both group modes. The link is the QR address plus `&distans`; with it a phone shows clue, picture and answers itself even when the game runs on a TV. The narration is only heard at the host's.

**Pause.** The person who started the game pauses from the screen: the Paus/Pause button in the header, or the space bar. Everything timed uses `nu()` and `efter()` in `tv.js`, so sound, clues, the answer clock and the countdown after the answers all stop. Phones learn it from `lage.paus` and `lage.kvar`, lock the answer boxes and show that the clock is stopped.

New Swedish trails are built with the same tools as the English ones. `assets/<ort>sparet/innehall.py` holds `META` and ten places and calls `bygg_sv.py`, which checks the answers, turns numbers into Swedish words for the narration, and writes the package. `ljud.py`, `bilder.py`, `karta.py` and `prov.py` work for both languages. The trails made before 2026-12-30 have their own copies of the code and are not generated.

## Last stop: support for the game (`assets/spar/stod.js`)

Shared by all trails and loaded last. It never opens by itself: when the final standings are shown, a quiet "Avsluta resan" link leads to a page with three amounts (9, 19 and 99 kr) through Swish, as a link on a phone and as a QR code on larger screens. The English trails show nothing until a payment link is set in `LANK`.

After choosing an amount the giver presses "Klart, jag har swishat" (Swish to a private number sends nothing back, so the page cannot see the payment). That opens a thank-you screen with a short fanfare made with Web Audio and the question which place should come next. The wish goes to the Supabase table `quizko` (`onskan`, `spar`, `status`), where visitors can insert but not read.

## The English trails (`/<city>-trail`)

The Vretaspåret game in English for American cities, at `/chicago-trail` and so on; see the Vretaspåret section for how the game works. Each city has its page in `<city>-trail/` and its content, narration, place images and map in `assets/<city>-trail/`.

- `assets/<city>-trail/innehall.py` is the single source for a city: `META` (name, tagline) and ten places with five clues, three questions, answer patterns, image motifs and sources. Running it writes `innehall.js`, writes the package (the code is the shared engine) and writes `bild/LOGG.md`. Numbers and years are written as digits on screen and turned into words for the narration by `scripts/trail/bygg.py`, which also checks that every answer matches its own pattern and no other place's.
- `scripts/trail/tagningar.py` splits the narration script into takes, `ljud.py` cuts the recorded takes into one clip per line (it transcribes each take with faster-whisper, fits the transcript to the script and cuts in the real silence before the next line) and writes `sek.js`, `bilder.py` turns the image originals into 1600 × 900 JPEGs, `karta.py` builds the map before the final standings, and `prov.py` plays a whole game locally with Playwright.
- The sixteen surroundings watercolours shown during the clues are American scenes shared by all English trails, in `assets/trail/omg/`. The trails share the Supabase tables `vretasparet_spel` and `vretasparet_svar` with the Swedish games and keep their own `localStorage` keys.

## Presentationskort (delning på Facebook)

Every trail has a share card, `assets/<slug>/bild/kort.jpg` (1080 × 1350). All cards follow one template, the Vretaspåret card: vignette watercolour, kicker, title with the last part in italic copper, one intro sentence, three lines on how the game works, the address and a QR code. The template is documented in the design system *Ortsspåren* (component Presentationskort).

`python3 scripts/kort.py <slug>` (or `alla`) reads the title, the cover image (`og:image`, the `-a` watercolour) and the description from the trail's `index.html` and draws the card; `--bild` and `--ingress` override. It exits with an error if text collides with the address or the QR code. Run it again whenever a trail's cover image or description changes. Needs `qrcode`, `pillow` and `playwright` with Chromium.
