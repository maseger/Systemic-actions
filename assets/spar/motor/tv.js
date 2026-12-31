/* Spelmotorn: skärmen (tv). Gemensam för alla spår; varje spår är bara ett paket (window.SPAR + frågor, ljud, bilder, karta). Styr spelet, läser upp ledtrådar och frågor, räknar poäng.
   Tio delar. Varje del: (1) Vart är vi på väg? Poäng = nivån (10, 8, 6, 4, 2) när det sista svaret lämnades, om det är rätt, minus 1 per byte.
   (2) Tre frågor om platsen, 60 sekunder efter uppläsningen, 1 poäng per rätt svar.
   Omgång i databasen: 2·del − 1 = platsfrågan, 2·del = de tre frågorna (nivå 1–3 = a, b, c). */
(function () {
  'use strict';
  var P = window.SPAR, S = P.S;
  var $ = function (id) { return document.getElementById(id); };
  var HUVUD = window[P.pfx + '_DELAR'], BONUS = window[P.pfx + '_BONUS'] || [], DELAR = HUVUD.concat(BONUS), SEK = window[P.pfx + '_SEK'] || {}, ANTAL = HUVUD.length, ALLA = DELAR.length;
  function delnamn(d) { return d > ANTAL ? S('Bonusdel', 'Bonus part') : S('Del ', 'Part ') + d + S(' av ', ' of ') + ANTAL; }   // en bonusdel spelas på begäran efter slutställningen
  var LJUD = '/assets/' + P.slug + (P.oversatt ? '/ljud-' + P.sprak + '/' : '/ljud/'), BILD = '/assets/' + P.slug + '/bild/', OMG = P.omg || BILD, V = '?v=' + P.v;
  function sokvag(namn) { return (namn.indexOf('omg-') === 0 ? OMG : BILD) + namn + '.jpg' + V; }   // omgivningsbilderna delas av alla engelska spår
  var NIVAER = [10, 8, 6, 4, 2], BOKSTAV = ['a', 'b', 'c'];
  var PROV = /[?&]prov\b/.test(location.search);   // snabb genomkörning utan ljud, för test
  var TANKE0 = PROV ? 1200 : 5000, SVAR0 = PROV ? 6 : 60, TANKESTEG = PROV ? 1000 : 5000, SVARSTEG = PROV ? 2 : 15, NAD = PROV ? 1800 : 3500;
  var VISA_PLATS = PROV ? 1500 : 9000, VISA_TRE = PROV ? 1500 : 13000;

  /* ---------- Tillstånd ---------- */
  var LS = P.slug + '-tv', mem = {};
  try { mem = JSON.parse(localStorage.getItem(LS) || '{}'); } catch (e) {}
  function nyKod() { var a = 'ABCDEFGHJKLMNPRSTUVXYZ', s = ''; for (var i = 0; i < 4; i++) s += a[Math.floor(Math.random() * a.length)]; return s; }
  function nyttSpel() { mem = { kod: nyKod(), spel: Date.now(), del: 0, klar: 0, spelare: {}, solo: false, fart: mem.fart || 0, bonus: false }; }
  if (!mem.kod || !mem.spelare) nyttSpel();
  var kod = mem.kod;
  var spelare = mem.spelare;   // nyckel (namn i gemener) -> { namn, plats: {del: [{svar, niva}]}, tre: {del: {0,1,2: svar}}, dom: {} }
  var klar = mem.klar || 0;    // högsta omgång vars facit har visats; bara de räknas i poängen
  /* Tre sätt att spela. 'solo': allt på den här skärmen, inget nätverk. 'mobil': ett sällskap med var sin mobil; den här mobilen
     visar QR-koden, läser upp och är själv med och svarar. 'tv': en stor skärm som alla ser, alltid i liggande format. */
  var sorts = mem.lag || (mem.solo ? 'solo' : 'tv');
  var solo = sorts === 'solo', har = sorts !== 'tv';   // har: spelledaren svarar på den här skärmen
  /* Tempo: tre lägen som går att byta när som helst med reglaget i sidhuvudet. Svarstiden på de tre frågorna är
     60, 75 eller 90 sekunder, och pausen mellan poängnivåerna (10, 8, 6, 4, 2) är 5, 10 eller 15 sekunder. */
  var fart = mem.fart === 1 || mem.fart === 2 ? mem.fart : 0, fartAndrad = null;
  function tanketid() { return TANKE0 + fart * TANKESTEG; }
  function svarstid() { return SVAR0 + fart * SVARSTEG; }
  var sistaId = 0, forraNiva = 0, nivaStart = 0, nadTill = 0, nadOmgang = 0;
  var lage = { fas: 'lobby', del: 0, omgang: 0, niva: 0, oppen: false, spel: mem.spel };
  function spara() { try { mem.spelare = spelare; mem.klar = klar; localStorage.setItem(LS, JSON.stringify(mem)); } catch (e) {} }

  var stammer = window.SparRatt.stammer;   // ratt.js

  function platsRes(k, d) {
    var a = spelare[k].plats[d] || []; if (!a.length) return { p: 0, tom: true };
    var s = a[a.length - 1], dom = spelare[k].dom['p' + d], r = dom != null ? dom : stammer(DELAR[d - 1].ratt, s.svar), byten = a.length - 1;
    return { p: (r ? s.niva : 0) - byten, ratt: r, svar: s.svar, niva: s.niva, byten: byten };
  }
  function treRes(k, d) {
    var t = spelare[k].tre[d] || {};
    return [0, 1, 2].map(function (i) {
      var s = t[i] || '', dom = spelare[k].dom['t' + d + '_' + i];
      return { svar: s, ratt: dom != null ? dom : (!!s && stammer(DELAR[d - 1].fragor[i].ratt, s)) };
    });
  }
  function trePoang(k, d) { return treRes(k, d).filter(function (x) { return x.ratt; }).length; }
  function summa(k) {   // bara omgångar vars facit har visats, så att poängpanelen inte avslöjar något i förväg
    var pl = 0, tr = 0;
    for (var d = 1; d <= ALLA; d++) { if (2 * d - 1 <= klar) pl += platsRes(k, d).p; if (2 * d <= klar) tr += trePoang(k, d); }
    return { plats: pl, tre: tr, tot: pl + tr };
  }
  function stallning() {
    return Object.keys(spelare).map(function (k) { var s = summa(k); return { k: k, namn: spelare[k].namn, plats: s.plats, tre: s.tre, p: s.tot }; })
      .sort(function (a, b) { return b.p - a.p || a.namn.localeCompare(b.namn, S('sv', 'en')); });
  }

  /* ---------- Databasen ---------- */
  var ko = Promise.resolve();
  function skickaLage() {
    if (solo) return Promise.resolve();
    ko = ko.then(function () {
      lage.nu = Date.now(); lage.stallning = stallning().map(function (x) { return [x.namn, x.p]; });
      return Jul.rest('vretasparet_spel?on_conflict=kod', { method: 'POST', headers: { Prefer: 'resolution=merge-duplicates,return=minimal' }, body: JSON.stringify({ kod: kod, lage: lage, andrad: new Date().toISOString() }) }).catch(function () {});
    });
    return ko;
  }
  function satt(andring) { Object.keys(andring).forEach(function (k) { lage[k] = andring[k]; }); ritaPanel(); return skickaLage(); }

  function taEmot(rader) {
    var andrat = false;
    rader.forEach(function (r) {
      sistaId = Math.max(sistaId, r.id);
      var namn = String(r.spelare || '').trim(), k = namn.toLowerCase(); if (!k) return;
      if (!spelare[k]) { spelare[k] = { namn: namn, plats: {}, tre: {}, dom: {} }; andrat = true; }
      if (r.typ !== 'svar' || !r.svar) return;
      var oppet = lage.oppen && r.omgang === lage.omgang, nad = !oppet && r.omgang === nadOmgang && nu() < nadTill;
      if (!oppet && !nad) return;   // för sent, eller fel omgång
      var d = Math.ceil(r.omgang / 2);
      if (r.omgang % 2 === 1) {
        var niva = nad ? NIVAER[NIVAER.length - 1] : lage.niva;
        if (!nad && r.niva === forraNiva && Date.now() - nivaStart < 2500) niva = forraNiva;   // skickat precis före nivåbytet
        (spelare[k].plats[d] = spelare[k].plats[d] || []).push({ svar: r.svar, niva: niva });
      } else if (r.niva >= 1 && r.niva <= 3) {
        (spelare[k].tre[d] = spelare[k].tre[d] || {})[r.niva - 1] = r.svar;   // senaste svaret gäller, inget avdrag
      }
      andrat = true;
    });
    if (andrat) { ritaSpelare(); ritaPanel(); spara(); }
  }
  function hamta() {
    if (solo) { setTimeout(hamta, 2000); return; }
    Jul.rest('vretasparet_svar?kod=eq.' + kod + '&id=gt.' + sistaId + '&order=id.asc&select=id,spelare,typ,omgang,niva,svar')
      .then(function (r) { if (r && r.length) taEmot(r); }).catch(function () {})
      .then(function () { setTimeout(hamta, 700); });
  }

  /* ---------- Rita ---------- */
  var VYER = ['v-val', 'v-solo', 'v-lobby', 'v-text', 'v-fraga', 'v-tre', 'v-karta', 'v-tavla'];
  function visa(vy) { VYER.forEach(function (v) { $(v).hidden = v !== vy; }); }
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }
  function textvy(kicker, rubrik, under) { $('t-kicker').textContent = kicker; $('t-rubrik').innerHTML = rubrik; $('t-under').textContent = under || ''; visa('v-text'); }

  function gast(d, namn, extra) {   // mobiler utan stor skärm i närheten visar själva ledtråd, bild och facit
    var o = { ledtrad: '', facit: null, bild: '' }; if (solo) return o;
    o.bild = sokvag(namn); Object.keys(extra || {}).forEach(function (k) { o[k] = extra[k]; }); return o;
  }
  function med(a, b) { Object.keys(b).forEach(function (k) { a[k] = b[k]; }); return a; }

  function ritaSpelare() {
    var nycklar = Object.keys(spelare), d = lage.del;
    ['spelare', 'svarat', 'svarat3'].forEach(function (id) {
      var ul = $(id); ul.textContent = '';
      nycklar.forEach(function (k) {
        var li = el('li', spelare[k].namn);
        if (id === 'svarat') { var a = spelare[k].plats[d] || []; if (a.length) { li.className = 'klar'; li.appendChild(el('small', a[a.length - 1].niva + ' p')); } }
        if (id === 'svarat3') { var n = Object.keys(spelare[k].tre[d] || {}).length; if (n) { li.className = 'klar'; li.appendChild(el('small', n + S(' av 3', ' of 3'))); } }
        ul.appendChild(li);
      });
    });
    $('starta').disabled = !nycklar.length; $('fortsatt').disabled = !nycklar.length;
    $('lobbytips').textContent = nycklar.length ? nycklar.length + S(' med i spelet', ' in the game') : S('Väntar på att någon ansluter …', 'Waiting for someone to join …');
  }
  function ritaPanel() {
    var ol = $('panellista'); ol.textContent = '';
    var s = stallning(); if (!s.length) { ol.appendChild(el('li', S('Ingen har anslutit än.', 'No one has joined yet.'), 'tom')); return; }
    s.forEach(function (x, i) {
      var li = el('li'); li.appendChild(el('span', (i + 1) + '.', 'plac')); li.appendChild(el('span', x.namn, 'namn')); li.appendChild(el('b', String(x.p)));
      ol.appendChild(li);
    });
    $('panelnot').textContent = klar ? S('Efter ', 'After ') + (klar % 2 ? S('platsfrågan', 'the destination') : S('de tre frågorna', 'the three questions')) + S(' i ', ' in ') + (Math.ceil(klar / 2) > ANTAL ? S('bonusdelen', 'the bonus part') : S('del ', 'part ') + Math.ceil(klar / 2) + S(' av ', ' of ') + ANTAL) : S('Poängen räknas när första facit har visats', 'Points are counted once the first answers have been shown');
  }
  function panel(pa) {
    var p = $('panel'); if (pa == null) pa = p.hidden; p.hidden = !pa;
    $('poangknapp').setAttribute('aria-expanded', pa ? 'true' : 'false'); document.body.classList.toggle('medpanel', pa);
  }

  function bild(hallare, namn, klass) {
    var h = $(hallare), forra = klass === 'in' ? h.lastElementChild : null; if (!forra) h.textContent = '';   // ledtrådsbilderna tonar över i varandra
    h.classList.remove('vandbar'); var img = new Image(); img.alt = ''; img.className = klass || ''; img.src = sokvag(namn);
    img.onerror = function () { h.classList.add('utanbild'); img.remove(); }; h.classList.remove('utanbild');
    h.appendChild(img); if (forra) setTimeout(function () { while (h.firstElementChild && h.firstElementChild !== h.lastElementChild) h.firstElementChild.remove(); }, 800);
    return img;
  }
  function vandbild(hallare, id) {   // platsens bild: akvarellen först, sedan vänds den till fotot; går att vända igen
    var h = $(hallare), b = el('button', null, 'vand'), tips = el('p', S('Tryck på bilden för att vända den', 'Press the picture to turn it'), 'vandtips mono');
    if (h.getAttribute('data-id') === id && h.querySelector('.vand')) return;
    h.setAttribute('data-id', id); h.textContent = ''; h.classList.remove('utanbild'); h.classList.add('vandbar'); b.type = 'button'; b.setAttribute('aria-pressed', 'false'); b.setAttribute('aria-label', S('Vänd bilden: akvarell och foto', 'Turn the picture: watercolour and photo'));
    ['-a', '-f'].forEach(function (s) { var img = new Image(); img.alt = ''; img.src = BILD + id + s + '.jpg' + V; b.appendChild(img); });
    b.onclick = function () { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); clearTimeout(t); };
    var t = setTimeout(function () { b.setAttribute('aria-pressed', 'true'); }, 1400);
    h.appendChild(b); h.appendChild(tips);
  }
  /* Ledtrådsrundan visar en ny akvarell från trakten på varje nivå (16 stycken, olika urval för varje del); platsens egen bild kommer först på två poäng. */
  var OMGIVNING = 16;
  function nivabild(d, niva) {
    var i = NIVAER.indexOf(niva); if (niva <= 2 || i < 0) return DELAR[d - 1].id + '-a';
    if (DELAR[d - 1].vyer) return DELAR[d - 1].id + '-' + niva + '-a';   // delen har egna vyer av platsen, en per ledtråd
    var n = ((d - 1) * 7 + i * 3) % OMGIVNING + 1; return 'omg-' + (n < 10 ? '0' : '') + n;
  }
  function forladda(d) {
    if (d > ALLA) return;
    ['-a', '-f'].forEach(function (s) { new Image().src = BILD + DELAR[d - 1].id + s + '.jpg' + V; });
    NIVAER.forEach(function (niva) { if (niva > 2) new Image().src = sokvag(nivabild(d, niva)); });
  }

  /* ---------- Paus ----------
     Spelledaren (den som startade spelet på skärmen) pausar med knappen Paus eller mellanslag. Allt som går på tid i spelet
     mäts med nu() och efter(), och den klockan står stilla under pausen. Mobilerna får veta det genom lage.paus och lage.kvar. */
  var pausad = false, pausStart = 0, pausTid = 0, gar = false, klockslut = 0, ljudIgen = null, fokus = null;
  function nu() { return (pausad ? pausStart : Date.now()) - pausTid; }
  function efter(ms, f) {   // som setTimeout, men väntar ut pausen; svarar med en funktion som avbryter
    var mal = nu() + ms, t;
    (function tick() { var kvar = mal - nu(); if (!pausad && kvar <= 0) f(); else t = setTimeout(tick, pausad ? 100 : Math.min(kvar, 250)); })();
    return function () { clearTimeout(t); };
  }
  function sandKlocka(slut) { klockslut = slut; satt({ slutar: slut + pausTid, kvar: pausad ? slut - nu() : 0 }); }
  function sattGar(pa) { gar = pa; $('pausknapp').hidden = !pa; document.body.classList.toggle('gar', pa); }
  function paus(pa) {
    if (pa === undefined) pa = !pausad;
    if (pa === pausad || (pa && !gar)) return;
    if (pa) {
      pausStart = Date.now(); pausad = true; lage.kvar = klockslut ? Math.max(0, klockslut - nu()) : 0;
      if (ljudIgen) spelarLjud.pause();
      fokus = document.activeElement; panel(false);
      $('pausruta').style.top = Math.max(0, document.querySelector('.topp').getBoundingClientRect().bottom) + 'px';
    } else {
      pausTid += Date.now() - pausStart; pausad = false; lage.kvar = 0; if (klockslut) lage.slutar = klockslut + pausTid;
      if (ljudIgen) ljudIgen();
    }
    try { if (window.speechSynthesis) speechSynthesis[pa ? 'pause' : 'resume'](); } catch (e) {}
    document.body.classList.toggle('pausad', pa); $('pausruta').hidden = !pa;
    $('pausknapp').textContent = pa ? S('Fortsätt', 'Resume') : S('Paus', 'Pause'); $('pausknapp').setAttribute('aria-pressed', pa ? 'true' : 'false');
    if (pa) $('pausslut').focus(); else if (fokus && fokus.tagName === 'INPUT' && fokus.offsetParent) fokus.focus(); else if (document.activeElement) document.activeElement.blur();
    satt({ paus: pa });
  }

  /* ---------- Ljud ---------- */
  var spelarLjud = new Audio(), riktigtLjud = false;
  function vanta(ms) { return new Promise(function (ok) { efter(ms, ok); }); }
  function spela(namn, text) {
    if (window.SparLas) SparLas.sag(namn);   // textning för den som vill
    if (PROV) return vanta(500);
    var stum = P.oversatt && !P.rost; if (stum && !text) text = (P.tal || {})[namn];   // det andra språket läses av webbläsarens röst tills egna klipp finns
    if (pausad) return vanta(0).then(function () { return spela(namn, text); });
    return new Promise(function (klart) {
      var gjort = false, reserv, sek = SEK[namn] || 8;
      function slut() { if (gjort) return; gjort = true; ljudIgen = null; if (reserv) reserv(); spelarLjud.onended = spelarLjud.onerror = null; klart(); }
      function utan() {   // om filen saknas: webbläsarens röst, annars bara tid
        if (gjort) return; if (pausad) { efter(0, utan); return; } ljudIgen = null;
        try { if (text && window.speechSynthesis) { var u = new SpeechSynthesisUtterance(text); u.lang = S('sv-SE', 'en-US'); u.onend = slut; speechSynthesis.cancel(); speechSynthesis.speak(u); } } catch (e) {}
        if (reserv) reserv(); reserv = efter(Math.max(sek * 1000 + 1500, stum && text ? text.length * 85 + 2500 : 0), slut);
      }
      if (stum) { utan(); return; }
      riktigtLjud = true; spelarLjud.muted = false;
      spelarLjud.onended = slut; spelarLjud.onerror = utan;
      spelarLjud.src = (window.SparTema ? SparTema.ljud(namn) : LJUD + namn + '.mp3') + V;   // temaresorna lånar klippen av spåren (scripts/tema.py)
      ljudIgen = function () { var p = spelarLjud.play(); if (p && p.catch) p.catch(function (e) { if (!pausad && !(e && e.name === 'AbortError')) utan(); }); };   // pause() mitt i en start avbryter den: det är inget fel
      ljudIgen(); reserv = efter((sek + 10) * 1000, slut);
    });
  }
  function lasUpp() {   // måste ske i själva tryckningen: iPhone och iPad släpper annars inte fram ljud
    if (P.oversatt && !P.rost) { try { speechSynthesis.speak(new SpeechSynthesisUtterance(' ')); } catch (e) {} } else
    try { spelarLjud.muted = true; spelarLjud.src = (window.SparTema ? SparTema.las : LJUD + 'intro.mp3') + V; var p = spelarLjud.play();
      if (p && p.then) p.then(function () { if (!riktigtLjud) { spelarLjud.pause(); spelarLjud.currentTime = 0; spelarLjud.muted = false; } }).catch(function () { spelarLjud.muted = false; });
      else { spelarLjud.pause(); spelarLjud.muted = false; } } catch (e) { spelarLjud.muted = false; }
    try { if (navigator.wakeLock) { navigator.wakeLock.request('screen').catch(function () {}); document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') navigator.wakeLock.request('screen').catch(function () {}); }); } } catch (e) {}
    try {
      var d = document.documentElement, liggande = function () { try { if (!har && screen.orientation && screen.orientation.lock) screen.orientation.lock('landscape').catch(function () {}); } catch (e) {} };   // Android; iPhone vrids för hand
      if (!PROV && !document.fullscreenElement && d.requestFullscreen) d.requestFullscreen().then(liggande, function () {});
    } catch (e) {}
  }

  /* ---------- Går vidare av sig självt, men går att hålla kvar ---------- */
  var villVanta = false, pausaNu = null;
  function pausa() { villVanta = true; if (pausaNu) pausaNu(); }   // gäller även om facit fortfarande läses upp
  function nedrakning(ms) {
    return new Promise(function (ok) {
      var kvar = ms, senast = nu(), last = false, t, knapp = $('vanta'), bar = $('autobar');
      function stada() { clearTimeout(t); knapp.hidden = true; knapp.onclick = null; pausaNu = null; villVanta = false; $('auto').hidden = true; }
      function tick() { var n = nu(); if (!last) kvar -= n - senast; senast = n; bar.style.width = Math.max(0, 100 * kvar / ms) + '%'; if (kvar <= 0) { stada(); ok(); } else t = setTimeout(tick, 100); }
      pausaNu = function () { if (last) return; last = true; knapp.textContent = S('Fortsätt', 'Continue'); $('autotext').textContent = S('Spelet väntar', 'The game is waiting'); };
      knapp.textContent = S('Vänta', 'Wait'); $('autotext').textContent = S('Fortsätter strax', 'Continuing shortly'); knapp.hidden = false; $('auto').hidden = false;
      knapp.onclick = function () { if (last) { stada(); ok(); } else pausaNu(); };
      if (villVanta) pausaNu();
      tick();
    });
  }

  /* ---------- Facit ---------- */
  function domknapp(k, nyckel, ar, rita) {
    var b = el('button', ar ? '✓' : '✗', 'dom ' + (ar ? 'ja' : 'nej')); b.title = S('Ändra bedömning', 'Change the ruling'); b.setAttribute('aria-label', ar ? S('Rätt, tryck för att ändra till fel', 'Correct, press to change to wrong') : S('Fel, tryck för att ändra till rätt', 'Wrong, press to change to correct'));
    b.onclick = function () { spelare[k].dom[nyckel] = !ar; pausa(); spara(); rita(); ritaPanel(); skickaLage(); };
    return b;
  }
  function rad(celler) { var tr = el('tr'); celler.forEach(function (c) { var td = el(c.th ? 'th' : 'td', c.t, c.c); if (c.nod) td.appendChild(c.nod); tr.appendChild(td); }); return tr; }

  function platsTavla(d) {
    var D = DELAR[d - 1], t = $('tavla'); t.textContent = ''; t.className = '';
    $('f-kicker').textContent = delnamn(d) + S(' · Rätt svar', ' · Correct answer'); $('f-rubrik').textContent = D.plats; $('f-under').textContent = ''; $('f-under').hidden = true;
    t.appendChild(rad([{ th: 1, t: S('Spelare', 'Player') }, { th: 1, t: S('Svar', 'Answer') }, { th: 1, t: S('Rätt?', 'Correct?') }, { th: 1, t: S('Den här frågan', 'This question'), c: 'n' }, { th: 1, t: S('Totalt', 'Total'), c: 'n' }]));
    stallning().forEach(function (x) {
      var r = platsRes(x.k, d), svar = el('span', r.tom ? S('Inget svar', 'No answer') : r.svar);
      if (!r.tom) svar.appendChild(el('small', ' ' + r.niva + ' p' + (r.byten ? ', ' + r.byten + S(' byte', ' change') + (r.byten > 1 ? S('n', 's') : '') : '')));
      t.appendChild(rad([{ t: x.namn }, { nod: svar, c: r.tom ? 'tomt' : '' }, r.tom ? { t: '' } : { nod: domknapp(x.k, 'p' + d, r.ratt, function () { platsTavla(d); }) }, { t: (r.p > 0 ? '+' : '') + r.p, c: 'n' }, { t: String(x.p), c: 'n tot' }]));
    });
    $('tavelbild').hidden = false; vandbild('tavelbild', D.id);
    visa('v-tavla');
  }
  function treTavla(d) {
    var D = DELAR[d - 1], t = $('tavla'); t.textContent = ''; t.className = 'tre';
    $('f-kicker').textContent = delnamn(d) + ' · ' + D.plats + S(' · Rätt svar', ' · Correct answers'); $('f-rubrik').textContent = '';
    var u = $('f-under'); u.textContent = ''; u.hidden = false;
    D.fragor.forEach(function (f, i) { var s = el('span', null, 'facit'); s.appendChild(el('i', BOKSTAV[i] + ') ')); s.appendChild(document.createTextNode(f.facit)); u.appendChild(s); });
    t.appendChild(rad([{ th: 1, t: S('Spelare', 'Player') }, { th: 1, t: 'a' }, { th: 1, t: 'b' }, { th: 1, t: 'c' }, { th: 1, t: S('Rätt', 'Correct'), c: 'n' }, { th: 1, t: S('Totalt', 'Total'), c: 'n' }]));
    stallning().forEach(function (x) {
      var res = treRes(x.k, d), celler = [{ t: x.namn }];
      res.forEach(function (r, i) {
        var s = el('span', null, 'cell'); s.appendChild(domknapp(x.k, 't' + d + '_' + i, r.ratt, function () { treTavla(d); })); s.appendChild(el('span', r.svar || '–', r.svar ? '' : 'tomt'));
        celler.push({ nod: s });
      });
      celler.push({ t: '+' + trePoang(x.k, d), c: 'n' }); celler.push({ t: String(x.p), c: 'n tot' });
      t.appendChild(rad(celler));
    });
    $('tavelbild').hidden = true;
    visa('v-tavla');
  }
  function lagrad() { var p = $('lagrad'), l = har ? SparLag.lista() : ''; if (!p) { p = el('p', null, 'lagrad'); p.id = 'lagrad'; $('tavla').parentNode.insertBefore(p, $('tavla')); } p.textContent = l && jag() ? soloNamn() + ': ' + l : ''; p.hidden = !p.textContent; }
  function slutTavla() {
    lagrad(); var t = $('tavla'); t.textContent = ''; t.className = '';
    $('f-kicker').textContent = S('Tio delar · tio platser', 'Ten parts · ten places'); $('f-rubrik').textContent = S('Slutställning', 'Final standings'); $('f-under').hidden = true; $('tavelbild').hidden = true; $('domtips').hidden = true;
    t.appendChild(rad([{ th: 1, t: '' }, { th: 1, t: S('Spelare', 'Player') }, { th: 1, t: S('Vart är vi på väg?', 'Where are we going?'), c: 'n' }, { th: 1, t: S('Tre frågor', 'Three questions'), c: 'n' }, { th: 1, t: S('Totalt', 'Total'), c: 'n' }]));
    stallning().forEach(function (x, i) { t.appendChild(rad([{ t: (i + 1) + '.' }, { t: x.namn }, { t: String(x.plats), c: 'n' }, { t: String(x.tre), c: 'n' }, { t: String(x.p), c: 'n tot' }])); });
    visa('v-tavla');
  }

  /* ---------- Spelets gång ---------- */
  function steg(d, niva) {
    var D = DELAR[d - 1]; forraNiva = lage.niva; nivaStart = Date.now();
    var n = $('niva'); n.textContent = niva; n.classList.remove('ny'); void n.offsetWidth; n.classList.add('ny');
    $('ledtrad').textContent = D.steg[niva];
    bild('bilder', nivabild(d, niva), 'in');
    var bar = $('tidbar'); bar.classList.remove('gar'); bar.style.width = '0';
    satt(med({ fas: 'plats', del: d, omgang: 2 * d - 1, niva: niva, oppen: true }, gast(d, nivabild(d, niva), { ledtrad: D.steg[niva] })));
    ritaSpelare();
    return spela('d' + d + '_' + niva, D.steg[niva]).then(function () {
      return tanke(bar);
    });
  }
  function tanke(bar) {   // pausen efter en ledtråd; ändras tempot under tiden flyttas slutet direkt
    return new Promise(function (ok) {
      var hel = tanketid(), slut = nu() + hel;
      fartAndrad = function (steg) { hel += steg * TANKESTEG; slut += steg * TANKESTEG; };
      (function tick() {
        var kvar = slut - nu(); bar.style.width = Math.max(0, Math.min(100, 100 * kvar / hel)) + '%';
        if (kvar <= 0) { fartAndrad = null; ok(); } else setTimeout(tick, 100);
      })();
    });
  }
  function stang(o) { nadOmgang = o; nadTill = nu() + NAD; satt({ oppen: false }); return vanta(solo ? 700 : NAD + 400); }

  function platsRunda(d) {
    var D = DELAR[d - 1], kedja;
    $('resa').textContent = delnamn(d) + S(' · Vart är vi på väg?', ' · Where are we going?');
    textvy(delnamn(d), S('Vart är vi <em>på väg?</em>', 'Where are we <em>going?</em>'), har ? S('Tidigt svar ger mest: 10, 8, 6, 4 eller 2 poäng. Byte av svar kostar 1 poäng.', 'An early answer scores most: 10, 8, 6, 4 or 2 points. Changing your answer costs 1 point.') : S('Svara på mobilen. Tidigt svar ger mest: 10, 8, 6, 4 eller 2 poäng. Byte av svar kostar 1 poäng.', 'Answer on your phone. An early answer scores most: 10, 8, 6, 4 or 2 points. Changing your answer costs 1 point.'));
    satt({ facit: null, ledtrad: '', bild: '', fas: 'mellan', del: d, omgang: 0, niva: 0, oppen: false, fragor: null, slutar: 0 });
    bild('bilder', nivabild(d, 10), 'in'); forladda(d); forladda(d + 1);
    $('soloplats').hidden = !har; $('solosvar').value = ''; $('solosvar').disabled = false; $('solosvar').placeholder = har ? SparLag.rad(d, 0) : ''; $('solomitt').textContent = '';
    kedja = vanta(PROV ? 400 : 2200).then(function () { visa('v-fraga'); });
    NIVAER.forEach(function (niva) { kedja = kedja.then(function () { return steg(d, niva); }); });
    return kedja.then(function () { $('ledtrad').textContent = S('Sista chansen har gått. Nu kommer svaret.', 'The last chance has passed. Here comes the answer.'); $('solosvar').disabled = true; return stang(2 * d - 1); })
      .then(function () {
        klar = 2 * d - 1; spara(); villVanta = false; satt(med({ fas: 'facit' }, gast(d, D.id + '-a', { facit: [D.plats] }))); platsTavla(d);
        return spela('d' + d + '_plats', S('Rätt svar är ', 'The correct answer is ') + D.plats);
      }).then(function () { return nedrakning(VISA_PLATS); });
  }
  function treRunda(d) {
    var D = DELAR[d - 1], ol = $('trefragor'); ol.textContent = '';
    $('resa').textContent = delnamn(d) + S(' · Tre frågor om ', ' · Three questions about ') + D.plats;
    $('tre-rubrik').textContent = D.plats;
    D.fragor.forEach(function (f, i) {
      var li = el('li'), sp = el('span', f.q); li.appendChild(el('b', BOKSTAV[i] + ')')); li.appendChild(sp);
      if (har) { var inp = document.createElement('input'); inp.id = 'st' + i; inp.maxLength = 80; inp.autocomplete = 'off'; inp.placeholder = SparLag.rad(d, i + 1); inp.setAttribute('aria-label', S('Svar ', 'Answer ') + BOKSTAV[i] + (inp.placeholder ? ', ' + inp.placeholder : '')); sp.appendChild(inp); }
      ol.appendChild(li);
    });
    var klarTidigt = false; $('soloklar').hidden = !solo; $('soloklar').onclick = function () { klarTidigt = true; };
    var klocka = $('klocka'), bar = $('trebar'); klocka.textContent = svarstid(); klocka.className = 'klocka vantar'; bar.style.width = '100%';
    $('tre-status').textContent = S('Lyssna på frågorna. Klockan startar när de är upplästa.', 'Listen to the questions. The clock starts when they have been read.');
    bild('trebild', D.id + '-f'); visa('v-tre');
    satt({ fas: 'tre', del: d, omgang: 2 * d, niva: 0, oppen: true, fragor: D.fragor.map(function (f) { return f.q; }), slutar: 0, svarstid: svarstid(), bild: gast(d, D.id + '-f').bild });
    ritaSpelare();
    return spela('d' + d + '_fragor', D.fragor.map(function (f) { return f.q; }).join(' ')).then(function () {
      var hel = svarstid() * 1000, slut = nu() + hel; sandKlocka(slut);
      fartAndrad = function (steg) { hel += steg * SVARSTEG * 1000; slut += steg * SVARSTEG * 1000; sandKlocka(slut); };
      klocka.className = 'klocka'; $('tre-status').textContent = har ? S('Skriv dina svar. En poäng per rätt svar.', 'Type your answers. One point per correct answer.') : S('Svara på mobilen: a, b och c. En poäng per rätt svar.', 'Answer on your phone: a, b and c. One point per correct answer.');
      return new Promise(function (ok) {
        (function tick() {
          var kvar = slut - nu(), s = Math.max(0, Math.ceil(kvar / 1000));
          klocka.textContent = s; bar.style.width = Math.max(0, Math.min(100, 100 * kvar / hel)) + '%'; klocka.classList.toggle('snart', s <= 10);
          if (!pausad && (kvar <= 0 || klarTidigt)) { fartAndrad = null; klockslut = 0; ok(); } else setTimeout(tick, 200);
        })();
      });
    }).then(function () {
      $('soloklar').hidden = true;
      if (har) {   // samla in det som står i rutorna
        var r = []; [0, 1, 2].forEach(function (i) { var inp = $('st' + i), v = inp ? inp.value.trim().slice(0, 80) : ''; if (inp) inp.disabled = true; if (v) r.push({ id: 0, spelare: soloNamn(), typ: 'svar', omgang: 2 * d, niva: i + 1, svar: v }); });
        if (r.length) taEmot(r);
      }
      klocka.textContent = '0'; $('tre-status').textContent = har ? S('Svaren kontrolleras …', 'Checking the answers …') : S('Tiden är ute. Svaren kontrolleras …', 'Time is up. Checking the answers …'); return stang(2 * d);
    })
      .then(function () {
        klar = 2 * d; spara(); villVanta = false; satt(med({ fas: 'facit' }, gast(d, D.id + '-f', { facit: D.fragor.map(function (f, i) { return BOKSTAV[i] + ') ' + f.facit; }) }))); treTavla(d);
        return spela('d' + d + '_facit', D.fragor.map(function (f) { return f.facit; }).join('. '));
      }).then(function () { return nedrakning(VISA_TRE); });
  }

  /* Kartan över resan, visas före slutställningen. Punkterna kommer ur karta.js. */
  function kartvy() {
    var K = window[P.pfx + '_KARTA']; if (!K || !K.punkter) return Promise.resolve();
    $('resa').textContent = S('Kartan över resan', 'The map of the journey');
    var ruta = $('kartruta'), lista = $('kartlista'); ruta.innerHTML = ''; lista.innerHTML = '';
    ruta.style.setProperty('--f', K.forhallande);
    var img = new Image(); img.alt = S('Karta över de tio platserna', 'Map of the ten places'); img.src = BILD + K.bild + '.jpg' + V; ruta.appendChild(img);
    HUVUD.forEach(function (D, i) {
      var p = K.punkter[i]; if (!p) return;
      var m = document.createElement('span'); m.className = 'kartpunkt'; m.textContent = i + 1; m.style.left = p[0] + '%'; m.style.top = p[1] + '%'; m.style.animationDelay = (300 + i * 120) + 'ms'; ruta.appendChild(m);
      var li = document.createElement('li'); li.textContent = D.plats; lista.appendChild(li);
    });
    try {   // tråden genom resan, från första platsen till sista
      var ns = 'http://www.w3.org/2000/svg', sv = document.createElementNS(ns, 'svg'), pa = document.createElementNS(ns, 'path'); sv.setAttribute('class', 'karttrad'); sv.setAttribute('viewBox', '0 0 ' + 100 * K.forhallande + ' 100'); sv.setAttribute('aria-hidden', 'true');
      pa.setAttribute('d', 'M' + K.punkter.slice(0, ANTAL).map(function (p) { return p[0] * K.forhallande + ' ' + p[1]; }).join('L')); pa.setAttribute('pathLength', '1'); sv.appendChild(pa); ruta.insertBefore(sv, img.nextSibling);
    } catch (e) {}
    visa('v-karta');
    return vanta(PROV ? 1500 : 15000);
  }

  function kor(fran) {
    $('nytt').hidden = true; sattGar(true);
    var kedja = Promise.resolve();
    if (fran === 1) {
      textvy(S('Tio delar · tio platser ' + (P.omrade || 'i trakten'), 'Ten parts · ten places'), P.rubrik, S('Först: vart är vi på väg? Sedan tre frågor om platsen.', 'First: where are we going? Then three questions about the place.'));
      satt({ fas: 'mellan', del: 0 }); kedja = spela('intro');
    }
    for (var d = fran; d <= ANTAL; d++) (function (d) {
      kedja = kedja.then(function () { mem.del = d; spara(); return platsRunda(d); }).then(function () { return treRunda(d); });
    })(d);
    return kedja.then(kartvy).then(function () {
      mem.del = ANTAL + 1; spara(); sattGar(false); $('resa').textContent = S('Slutställning', 'Final standings');
      satt({ fas: 'slut', oppen: false, fragor: null, facit: null, bild: '' }); slutTavla(); $('bonus').hidden = !BONUS.length || !!mem.bonus; $('nytt2').hidden = false; delaResultat(); stampel();
      return spela('slut');
    });
  }

  /* Bonusdelen: spelas bara om någon ber om den, efter slutställningen. Poängen läggs till i en ny slutställning. */
  function korBonus() {
    var d = ALLA; mem.bonus = true; spara(); sattGar(true);
    $('bonus').hidden = true; $('nytt2').hidden = true; $('dela').hidden = true;
    return platsRunda(d).then(function () { return treRunda(d); }).then(function () {
      sattGar(false); $('resa').textContent = S('Slutställning med bonusdelen', 'Final standings with the bonus part');
      satt({ fas: 'slut', oppen: false, fragor: null, facit: null, bild: '' }); slutTavla(); $('f-kicker').textContent = S('Tio delar och en bonusdel', 'Ten parts and a bonus part'); $('nytt2').hidden = false; stampel();
    });
  }
  if (P.bonus) $('bonus').textContent = P.bonus;
  $('bonus').addEventListener('click', korBonus);

  /* ---------- Start ---------- */
  var adress = location.origin + '/' + P.slug + '/spela?k=' + kod + (P.andra ? '&sprak=' + P.sprak : '');   // gästerna får samma språk som skärmen
  if (P.oversatt && !P.rost) $('lyssna').hidden = true;
  try { var q = qrcode(0, 'M'); q.addData(adress); q.make(); $('qr').innerHTML = q.createSvgTag({ scalable: true, margin: 0 }); } catch (e) { $('qr').textContent = adress; }
  $('adress').textContent = adress.replace(/^https?:\/\//, '');
  $('kodruta').textContent = S('Kod ', 'Code ') + kod;

  var onskad = parseInt((/[?&]del=(\d+)/.exec(location.search) || [])[1], 10);
  var pagaende = onskad >= 1 && onskad <= ANTAL ? onskad : (mem.del >= 1 && mem.del <= ANTAL ? mem.del : 0);
  if (pagaende) {
    $('fortsatt').hidden = false; $('fortsatt').textContent = S('Fortsätt från del ', 'Continue from part ') + pagaende; $('starta').textContent = S('Börja om från del 1', 'Start over from part 1'); $('starta').className = 'lank';
  }

  /* Inledningen: spela själv eller i sällskap */
  function jag() { return mem.jag && spelare[mem.jag] ? mem.jag : solo ? Object.keys(spelare)[0] || '' : ''; }   // spelledarens egen nyckel när hen själv är med
  function soloNamn() { var k = jag(); return k ? spelare[k].namn : ''; }
  function sattLage(n) {
    sorts = n; solo = n === 'solo'; har = n !== 'tv'; mem.lag = n; mem.solo = solo; spara();
    ['solo', 'mobil', 'tv'].forEach(function (x) { document.body.classList.toggle('l-' + x, x === n); });
    document.body.classList.toggle('solo', solo); document.body.classList.toggle('staende', har);
    lage.mobil = n === 'mobil'; lage.vard = n === 'mobil' ? soloNamn() : '';
  }
  function valj() { introSlut(); ['l-solo', 'l-mobil', 'l-tv', 'solo'].forEach(function (x) { document.body.classList.remove(x); }); document.body.classList.add('staende'); visa('v-val'); }
  function lobby() { visa('v-lobby'); ritaSpelare(); skickaLage(); }
  function lageTv() { if (jag()) delete spelare[jag()]; mem.jag = ''; sattLage('tv'); lobby(); }   // spelledaren är inte själv med
  function namnvy(n) { sattLage(n); visa('v-solo'); $('solostart').textContent = n === 'mobil' ? S('Visa QR-koden', 'Show the QR code') : pagaende && soloNamn() ? S('Fortsätt från del ', 'Continue from part ') + pagaende : S('Starta resan', 'Start the journey'); if (soloNamn()) $('solonamn').value = soloNamn(); }
  $('valj-solo').addEventListener('click', function () { namnvy('solo'); $('solonamn').focus(); });
  $('valj-mobil').addEventListener('click', function () { namnvy('mobil'); $('solonamn').focus(); });
  $('valj-sallskap').addEventListener('click', lageTv);
  $('bytlage1').addEventListener('click', valj);
  $('bytlage2').addEventListener('click', valj);
  SparLag.form($('f-solo'), $('solonamn'));   // före spelets egen lyssnare: laget ska vara sparat när resan startar
  $('f-solo').addEventListener('submit', function (e) {
    e.preventDefault();
    var n = $('solonamn').value.trim().slice(0, 24), k = n.toLowerCase(); if (!n) return;
    var fortsatt = pagaende && jag() === k;
    if (!fortsatt) {
      if (solo) Object.keys(spelare).forEach(function (x) { delete spelare[x]; }); else if (jag()) delete spelare[jag()];
      spelare[k] = { namn: n, plats: {}, tre: {}, dom: {} };
    }
    mem.jag = k; spara();
    if (!solo) { lage.vard = n; lobby(); return; }
    lasUpp(); rensaFran(fortsatt ? pagaende : 1); ritaPanel(); kor(fortsatt ? pagaende : 1);
  });
  /* Länken till dem som sitter någon annanstans: &distans gör att deras skärm visar ledtråd, bild och facit även när spelet körs på tv */
  var lank = adress + '&distans';
  function kopiera(b) {
    var forr = S('Kopiera länken', 'Copy the link'), klart = function () { b.textContent = S('Länken är kopierad', 'Link copied'); setTimeout(function () { b.textContent = forr; }, 2500); };
    var reserv = function () { var t = document.createElement('textarea'); t.value = lank; t.setAttribute('readonly', ''); t.style.cssText = 'position:fixed;opacity:0'; document.body.appendChild(t); t.select(); var ok = false; try { ok = document.execCommand('copy'); } catch (e) {} t.remove(); if (ok) klart(); else window.prompt(forr, lank); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(lank).then(klart, reserv); else reserv();
  }
  [].forEach.call(document.querySelectorAll('.kopieralank'), function (b) { b.addEventListener('click', function () { kopiera(b); }); });
  [].forEach.call(document.querySelectorAll('.delalank'), function (b) {
    b.hidden = !navigator.share;
    b.addEventListener('click', function () { navigator.share({ title: P.namn, text: S('Var med och spela ', 'Come and play ') + P.namn + S(' med mig:', ' with me:'), url: lank }).catch(function () {}); });
  });
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden' && har && gar) paus(true); });   // telefonen låstes eller en annan app öppnades: ingen ska missa något
  $('soloplats').addEventListener('submit', function (e) {
    e.preventDefault();
    if (!har || pausad || !lage.oppen || lage.fas !== 'plats') return;
    var v = $('solosvar').value.trim().slice(0, 80), d = lage.del, k = jag(); if (!v) return;
    var a = spelare[k].plats[d] || [];
    if (a.length && a[a.length - 1].svar.toLowerCase() === v.toLowerCase()) { $('solomitt').textContent = S('Det är samma svar som du redan har.', 'That is the same answer you already have.'); return; }
    taEmot([{ id: 0, spelare: spelare[k].namn, typ: 'svar', omgang: lage.omgang, niva: lage.niva, svar: v }]);
    a = spelare[k].plats[d]; $('solosvar').value = '';
    $('solomitt').textContent = S('Ditt svar: ', 'Your answer: ') + v + S(' · lämnat på ', ' · given at ') + a[a.length - 1].niva + S(' poäng', ' points') + (a.length > 1 ? ' · ' + (a.length - 1) + S(' byte', ' change') + (a.length > 2 ? S('n', 's') : '') : '');
  });

  function stampel() {   // resepasset: den som spelar på den här skärmen får sin poäng, på en tv blir det en stämpel utan poäng
    if (!window.SparPass || !Object.keys(spelare).length) return;
    var k = jag(); SparPass.visa($('dela'), P.slug, k ? summa(k).tot : null);
    if (k && window.SparUtmana) SparUtmana.visa($('dela'), spelare[k].namn, summa(k).tot);
  }

  /* Dela poängen när resan är slut */
  function delaResultat() {
    var s = stallning(); if (!s.length || !window.SparDela) return;
    var o = solo || s.length === 1
      ? { rubrik: s[0].namn + ': ' + s[0].p + S(' av ', ' of ') + SparDela.MAX + S(' poäng', ' points'), under: S('Vart är vi på väg: ', 'Where are we going: ') + s[0].plats + S(' · Tre frågor: ', ' · Three questions: ') + s[0].tre, text: S('Jag fick ', 'I scored ') + s[0].p + S(' av ', ' of ') + SparDela.MAX + S(' poäng i ', ' points on ') + P.namn + S(', en ', ', a ') + P.resa + S('. Prova själv:', '. Try it yourself:') }
      : { rubrik: s[0].namn + S(' vann ', ' won ') + P.namn, under: S('Slutställning efter tio delar', 'Final standings after ten parts'), lista: s.map(function (x) { return [x.namn, x.p]; }), text: s[0].namn + S(' vann ', ' won ') + P.namn + S(' med ', ' with ') + s[0].p + S(' poäng. En ', ' points. It is a ') + P.resa + S('. Prova själv:', '. Try it yourself:') };
    SparDela.visa($('dela'), o);
  }

  function rensaFran(d) {   // börja om en del: ta bort svar och bedömningar från den delen och framåt
    Object.keys(spelare).forEach(function (k) {
      var s = spelare[k];
      for (var x = d; x <= ALLA; x++) { delete s.plats[x]; delete s.tre[x]; delete s.dom['p' + x]; [0, 1, 2].forEach(function (i) { delete s.dom['t' + x + '_' + i]; }); }
    });
    klar = 2 * (d - 1); spara();
  }
  /* Introduktionen i lobbyn: hur man visar på tv och ansluter med mobilen. Spelas på begäran, eftersom ljud kräver ett tryck. */
  var intro = new Audio(), introKnapp = $('lyssna');
  function introSlut() { intro.pause(); if (window.SparLas) SparLas.sag(''); introKnapp.textContent = S('Lyssna på introduktionen', 'Listen to the introduction'); introKnapp.setAttribute('aria-pressed', 'false'); }
  intro.onended = introSlut; intro.onerror = introSlut;
  introKnapp.addEventListener('click', function () {
    if (!intro.paused) { introSlut(); return; }
    intro.src = LJUD + 'valkommen.mp3' + V; intro.currentTime = 0; if (window.SparLas) SparLas.sag('valkommen');
    var p = intro.play(); if (p && p.catch) p.catch(introSlut);
    introKnapp.textContent = S('Stoppa introduktionen', 'Stop the introduction'); introKnapp.setAttribute('aria-pressed', 'true');
  });
  $('starta').addEventListener('click', function () { introSlut(); lasUpp(); rensaFran(1); kor(1); });
  $('fortsatt').addEventListener('click', function () { introSlut(); lasUpp(); rensaFran(pagaende); kor(pagaende); });
  function nytt() { if (!confirmNytt()) return; nyttSpel(); try { localStorage.setItem(LS, JSON.stringify(mem)); } catch (e) {} location.href = location.pathname; }
  var bekrafta = 0;
  function confirmNytt() {   // två tryck i stället för en dialogruta (dialogrutor stoppar helskärmsläget)
    if (Date.now() - bekrafta < 4000) return true; bekrafta = Date.now();
    [$('nytt'), $('nytt2')].forEach(function (b) { b.textContent = S('Tryck igen för nytt spel och ny kod', 'Press again for a new game and a new code'); }); return false;
  }
  $('nytt').addEventListener('click', nytt); $('nytt2').addEventListener('click', nytt);
  function ritaFart() { [].forEach.call(document.querySelectorAll('#fart button'), function (b) { b.setAttribute('aria-pressed', Number(b.getAttribute('data-fart')) === fart ? 'true' : 'false'); }); }
  function sattFart(n) {
    if (n === fart || !(n >= 0 && n <= 2)) return;
    var steg = n - fart; fart = n; mem.fart = n; spara(); ritaFart();
    if ($('klocka').classList.contains('vantar')) $('klocka').textContent = svarstid();
    if (lage.fas === 'tre') lage.svarstid = svarstid();
    if (fartAndrad) fartAndrad(steg); else if (lage.fas === 'tre') skickaLage();
  }
  $('fart').addEventListener('click', function (e) { var b = e.target.closest ? e.target.closest('button[data-fart]') : null; if (b) sattFart(Number(b.getAttribute('data-fart'))); });
  ritaFart();
  $('pausknapp').addEventListener('click', function () { paus(); });
  $('pausslut').addEventListener('click', function () { paus(false); });
  $('poangknapp').addEventListener('click', function () { panel(); });
  $('panelstang').addEventListener('click', function () { panel(false); });
  document.addEventListener('keydown', function (e) {
    if (e.target && /INPUT|TEXTAREA/.test(e.target.tagName) && e.target.type !== 'checkbox') return;
    if (e.target && e.target.type === 'checkbox' && e.key !== 'Escape') return;   // mellanslag kryssar i rutan, det pausar inte
    if (e.key === 'p' || e.key === 'P') panel();
    if (e.key === 'Escape') panel(false);
    if ((e.key === ' ' || e.code === 'Space') && gar && !(e.target && /BUTTON|A|SUMMARY/.test(e.target.tagName))) { e.preventDefault(); if (!e.repeat) paus(); }
  });

  if (window.SparDela && SparDela.quiz) SparDela.quiz($('delaquiz'));
  if (pagaende && sorts === 'solo') namnvy('solo'); else if (pagaende && sorts === 'mobil' && jag()) { sattLage('mobil'); visa('v-lobby'); } else if (pagaende) { sattLage('tv'); visa('v-lobby'); } else { sorts = 'tv'; solo = har = false; valj(); }
  ritaSpelare(); ritaPanel(); skickaLage(); hamta(); forladda(pagaende || 1);
})();
