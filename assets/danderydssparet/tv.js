/* Danderydsspåret: skärmen (tv). Styr spelet, läser upp ledtrådar och frågor, räknar poäng.
   Tio delar. Varje del: (1) Vart är vi på väg? Poäng = nivån (10, 8, 6, 4, 2) när det sista svaret lämnades, om det är rätt, minus 1 per byte.
   (2) Tre frågor om platsen, 60 sekunder efter uppläsningen, 1 poäng per rätt svar.
   Omgång i databasen: 2·del − 1 = platsfrågan, 2·del = de tre frågorna (nivå 1–3 = a, b, c). */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var HUVUD = window.DANDERYD_DELAR, BONUS = window.DANDERYD_BONUS || [], DELAR = HUVUD.concat(BONUS), SEK = window.DANDERYD_SEK || {}, ANTAL = HUVUD.length, ALLA = DELAR.length;
  function delnamn(d) { return d > ANTAL ? 'Bonusdel' : 'Del ' + d + ' av ' + ANTAL; }   // bonusdelen spelas på begäran efter slutställningen
  var LJUD = '/assets/danderydssparet/ljud/', BILD = '/assets/danderydssparet/bild/', V = '?v=10';
  var NIVAER = [10, 8, 6, 4, 2], BOKSTAV = ['a', 'b', 'c'];
  var PROV = /[?&]prov\b/.test(location.search);   // snabb genomkörning utan ljud, för test
  var TANKE0 = PROV ? 1200 : 5000, SVAR0 = PROV ? 6 : 60, TANKESTEG = PROV ? 1000 : 5000, SVARSTEG = PROV ? 2 : 15, NAD = PROV ? 1800 : 3500;
  var VISA_PLATS = PROV ? 1500 : 9000, VISA_TRE = PROV ? 1500 : 13000;

  /* ---------- Tillstånd ---------- */
  var LS = 'danderydssparet-tv', mem = {};
  try { mem = JSON.parse(localStorage.getItem(LS) || '{}'); } catch (e) {}
  function nyKod() { var a = 'ABCDEFGHJKLMNPRSTUVXYZ', s = ''; for (var i = 0; i < 4; i++) s += a[Math.floor(Math.random() * a.length)]; return s; }
  function nyttSpel() { mem = { kod: nyKod(), spel: Date.now(), del: 0, klar: 0, spelare: {}, solo: false, fart: mem.fart || 0, bonus: false }; }
  if (!mem.kod || !mem.spelare) nyttSpel();
  var kod = mem.kod;
  var spelare = mem.spelare;   // nyckel (namn i gemener) -> { namn, plats: {del: [{svar, niva}]}, tre: {del: {0,1,2: svar}}, dom: {} }
  var klar = mem.klar || 0;    // högsta omgång vars facit har visats; bara de räknas i poängen
  var solo = !!mem.solo;       // spelar själv: svaren skrivs på den här skärmen, inget nätverk behövs
  /* Tempo: tre lägen som går att byta när som helst med reglaget i sidhuvudet. Svarstiden på de tre frågorna är
     60, 75 eller 90 sekunder, och pausen mellan poängnivåerna (10, 8, 6, 4, 2) är 5, 10 eller 15 sekunder. */
  var fart = mem.fart === 1 || mem.fart === 2 ? mem.fart : 0, fartAndrad = null;
  function tanketid() { return TANKE0 + fart * TANKESTEG; }
  function svarstid() { return SVAR0 + fart * SVARSTEG; }
  var sistaId = 0, forraNiva = 0, nivaStart = 0, nadTill = 0, nadOmgang = 0;
  var lage = { fas: 'lobby', del: 0, omgang: 0, niva: 0, oppen: false, spel: mem.spel };
  function spara() { try { mem.spelare = spelare; mem.klar = klar; localStorage.setItem(LS, JSON.stringify(mem)); } catch (e) {} }

  function norm(s) { return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }
  function avstand(a, b) {
    var rad = [], i, j, forra, ny;
    for (i = 0; i <= a.length; i++) rad[i] = i;
    for (j = 1; j <= b.length; j++) {
      forra = rad[0]; rad[0] = j;
      for (i = 1; i <= a.length; i++) { ny = Math.min(rad[i] + 1, rad[i - 1] + 1, forra + (a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1)); forra = rad[i]; rad[i] = ny; }
    }
    return rad[a.length];
  }
  function stammer(monster, s) {
    var n = norm(s); if (!n) return false;
    try { if (new RegExp(monster).test(n)) return true; } catch (e) { return false; }
    /* Överseende med felstavning: om mönstret inte träffar får ett vanligt alternativ på minst fem bokstäver avvika från lika många hela ord i svaret med en bokstav (två från nio bokstäver). Första bokstaven måste stämma. */
    var ord = n.split(' ');
    return String(monster).split('|').some(function (alt) {
      var m = alt.replace(/\\b/g, '').trim(); if (!/^[a-z0-9 ]+$/.test(m) || m.length < 5) return false;
      var antal = m.split(' ').length, k = m.length >= 9 ? 2 : 1, i, j, bit;
      for (i = 0; i + antal <= ord.length; i++) { bit = ord.slice(i, i + antal).join(' '); if (bit.charAt(0) !== m.charAt(0)) continue; if (avstand(m, bit) <= k) return true; if (antal === 1) for (j = m.length - k; j <= m.length + k; j++) if (avstand(m, bit.slice(0, j)) <= k) return true; }   // mönstret kan vara en ordstam
      return false;
    });
  }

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
      .sort(function (a, b) { return b.p - a.p || a.namn.localeCompare(b.namn, 'sv'); });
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
      var oppet = lage.oppen && r.omgang === lage.omgang, nad = !oppet && r.omgang === nadOmgang && Date.now() < nadTill;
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

  function ritaSpelare() {
    var nycklar = Object.keys(spelare), d = lage.del;
    ['spelare', 'svarat', 'svarat3'].forEach(function (id) {
      var ul = $(id); ul.textContent = '';
      nycklar.forEach(function (k) {
        var li = el('li', spelare[k].namn);
        if (id === 'svarat') { var a = spelare[k].plats[d] || []; if (a.length) { li.className = 'klar'; li.appendChild(el('small', a[a.length - 1].niva + ' p')); } }
        if (id === 'svarat3') { var n = Object.keys(spelare[k].tre[d] || {}).length; if (n) { li.className = 'klar'; li.appendChild(el('small', n + ' av 3')); } }
        ul.appendChild(li);
      });
    });
    $('starta').disabled = !nycklar.length; $('fortsatt').disabled = !nycklar.length;
    $('lobbytips').textContent = nycklar.length ? nycklar.length + ' med i spelet' : 'Väntar på att någon ansluter …';
  }
  function ritaPanel() {
    var ol = $('panellista'); ol.textContent = '';
    var s = stallning(); if (!s.length) { ol.appendChild(el('li', 'Ingen har anslutit än.', 'tom')); return; }
    s.forEach(function (x, i) {
      var li = el('li'); li.appendChild(el('span', (i + 1) + '.', 'plac')); li.appendChild(el('span', x.namn, 'namn')); li.appendChild(el('b', String(x.p)));
      ol.appendChild(li);
    });
    $('panelnot').textContent = klar ? 'Efter ' + (klar % 2 ? 'platsfrågan' : 'de tre frågorna') + ' i ' + (Math.ceil(klar / 2) > ANTAL ? 'bonusdelen' : 'del ' + Math.ceil(klar / 2) + ' av ' + ANTAL) : 'Poängen räknas när första facit har visats';
  }
  function panel(pa) {
    var p = $('panel'); if (pa == null) pa = p.hidden; p.hidden = !pa;
    $('poangknapp').setAttribute('aria-expanded', pa ? 'true' : 'false'); document.body.classList.toggle('medpanel', pa);
  }

  function bild(hallare, namn, klass) {
    var h = $(hallare); h.textContent = '';
    var img = new Image(); img.alt = ''; img.className = klass || ''; img.src = BILD + namn + '.jpg' + V;
    img.onerror = function () { h.classList.add('utanbild'); img.remove(); }; h.classList.remove('utanbild');
    h.appendChild(img);
    return img;
  }
  /* Ledtrådsrundan visar en ny akvarell från trakten på varje nivå (16 stycken, olika urval för varje del); platsens egen bild kommer först på två poäng. */
  var OMGIVNING = 16;
  function nivabild(d, niva) {
    var i = NIVAER.indexOf(niva); if (niva <= 2 || i < 0) return DELAR[d - 1].id + '-a';
    var n = ((d - 1) * 7 + i * 3) % OMGIVNING + 1; return 'omg-' + (n < 10 ? '0' : '') + n;
  }
  function forladda(d) {
    if (d > ALLA) return;
    ['-a', '-f'].forEach(function (s) { new Image().src = BILD + DELAR[d - 1].id + s + '.jpg' + V; });
    NIVAER.forEach(function (niva) { if (niva > 2) new Image().src = BILD + nivabild(d, niva) + '.jpg' + V; });
  }

  /* ---------- Ljud ---------- */
  var spelarLjud = new Audio(), riktigtLjud = false;
  function vanta(ms) { return new Promise(function (ok) { setTimeout(ok, ms); }); }
  function spela(namn, text) {
    if (PROV) return vanta(500);
    return new Promise(function (klart) {
      var gjort = false, reserv, sek = SEK[namn] || 8;
      function slut() { if (gjort) return; gjort = true; clearTimeout(reserv); spelarLjud.onended = spelarLjud.onerror = null; klart(); }
      function utan() {   // om filen saknas: webbläsarens röst, annars bara tid
        try { if (text && window.speechSynthesis) { var u = new SpeechSynthesisUtterance(text); u.lang = 'sv-SE'; u.onend = slut; speechSynthesis.speak(u); } } catch (e) {}
        clearTimeout(reserv); reserv = setTimeout(slut, sek * 1000 + 1500);
      }
      riktigtLjud = true; spelarLjud.muted = false;
      spelarLjud.onended = slut; spelarLjud.onerror = utan;
      spelarLjud.src = LJUD + namn + '.mp3' + V;
      var p = spelarLjud.play(); if (p && p.catch) p.catch(utan);
      reserv = setTimeout(slut, (sek + 10) * 1000);
    });
  }
  function lasUpp() {   // måste ske i själva tryckningen: iPhone och iPad släpper annars inte fram ljud
    try { spelarLjud.muted = true; spelarLjud.src = LJUD + 'intro.mp3' + V; var p = spelarLjud.play();
      if (p && p.then) p.then(function () { if (!riktigtLjud) { spelarLjud.pause(); spelarLjud.currentTime = 0; spelarLjud.muted = false; } }).catch(function () { spelarLjud.muted = false; });
      else { spelarLjud.pause(); spelarLjud.muted = false; } } catch (e) { spelarLjud.muted = false; }
    try { if (navigator.wakeLock) { navigator.wakeLock.request('screen').catch(function () {}); document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') navigator.wakeLock.request('screen').catch(function () {}); }); } } catch (e) {}
    try { var d = document.documentElement; if (!PROV && !document.fullscreenElement && d.requestFullscreen) d.requestFullscreen().catch(function () {}); } catch (e) {}
  }

  /* ---------- Går vidare av sig självt, men går att hålla kvar ---------- */
  var villVanta = false, pausaNu = null;
  function pausa() { villVanta = true; if (pausaNu) pausaNu(); }   // gäller även om facit fortfarande läses upp
  function nedrakning(ms) {
    return new Promise(function (ok) {
      var kvar = ms, senast = Date.now(), paus = false, t, knapp = $('vanta'), bar = $('autobar');
      function stada() { clearTimeout(t); knapp.hidden = true; knapp.onclick = null; pausaNu = null; villVanta = false; $('auto').hidden = true; }
      function tick() { var nu = Date.now(); if (!paus) kvar -= nu - senast; senast = nu; bar.style.width = Math.max(0, 100 * kvar / ms) + '%'; if (kvar <= 0) { stada(); ok(); } else t = setTimeout(tick, 100); }
      pausaNu = function () { if (paus) return; paus = true; knapp.textContent = 'Fortsätt'; $('autotext').textContent = 'Spelet väntar'; };
      knapp.textContent = 'Vänta'; $('autotext').textContent = 'Fortsätter strax'; knapp.hidden = false; $('auto').hidden = false;
      knapp.onclick = function () { if (paus) { stada(); ok(); } else pausaNu(); };
      if (villVanta) pausaNu();
      tick();
    });
  }

  /* ---------- Facit ---------- */
  function domknapp(k, nyckel, ar, rita) {
    var b = el('button', ar ? '✓' : '✗', 'dom ' + (ar ? 'ja' : 'nej')); b.title = 'Ändra bedömning'; b.setAttribute('aria-label', ar ? 'Rätt, tryck för att ändra till fel' : 'Fel, tryck för att ändra till rätt');
    b.onclick = function () { spelare[k].dom[nyckel] = !ar; pausa(); spara(); rita(); ritaPanel(); skickaLage(); };
    return b;
  }
  function rad(celler) { var tr = el('tr'); celler.forEach(function (c) { var td = el(c.th ? 'th' : 'td', c.t, c.c); if (c.nod) td.appendChild(c.nod); tr.appendChild(td); }); return tr; }

  function platsTavla(d) {
    var D = DELAR[d - 1], t = $('tavla'); t.textContent = ''; t.className = '';
    $('f-kicker').textContent = delnamn(d) + ' · Rätt svar'; $('f-rubrik').textContent = D.plats; $('f-under').textContent = ''; $('f-under').hidden = true;
    t.appendChild(rad([{ th: 1, t: 'Spelare' }, { th: 1, t: 'Svar' }, { th: 1, t: 'Rätt?' }, { th: 1, t: 'Den här frågan', c: 'n' }, { th: 1, t: 'Totalt', c: 'n' }]));
    stallning().forEach(function (x) {
      var r = platsRes(x.k, d), svar = el('span', r.tom ? 'Inget svar' : r.svar);
      if (!r.tom) svar.appendChild(el('small', ' ' + r.niva + ' p' + (r.byten ? ', ' + r.byten + ' byte' + (r.byten > 1 ? 'n' : '') : '')));
      t.appendChild(rad([{ t: x.namn }, { nod: svar, c: r.tom ? 'tomt' : '' }, r.tom ? { t: '' } : { nod: domknapp(x.k, 'p' + d, r.ratt, function () { platsTavla(d); }) }, { t: (r.p > 0 ? '+' : '') + r.p, c: 'n' }, { t: String(x.p), c: 'n tot' }]));
    });
    $('tavelbild').hidden = false; bild('tavelbild', D.id + '-f');
    visa('v-tavla');
  }
  function treTavla(d) {
    var D = DELAR[d - 1], t = $('tavla'); t.textContent = ''; t.className = 'tre';
    $('f-kicker').textContent = delnamn(d) + ' · ' + D.plats + ' · Rätt svar'; $('f-rubrik').textContent = '';
    var u = $('f-under'); u.textContent = ''; u.hidden = false;
    D.fragor.forEach(function (f, i) { var s = el('span', null, 'facit'); s.appendChild(el('i', BOKSTAV[i] + ') ')); s.appendChild(document.createTextNode(f.facit)); u.appendChild(s); });
    t.appendChild(rad([{ th: 1, t: 'Spelare' }, { th: 1, t: 'a' }, { th: 1, t: 'b' }, { th: 1, t: 'c' }, { th: 1, t: 'Rätt', c: 'n' }, { th: 1, t: 'Totalt', c: 'n' }]));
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
  function slutTavla() {
    var t = $('tavla'); t.textContent = ''; t.className = '';
    $('f-kicker').textContent = 'Tio delar · tio platser'; $('f-rubrik').textContent = 'Slutställning'; $('f-under').hidden = true; $('tavelbild').hidden = true; $('domtips').hidden = true;
    t.appendChild(rad([{ th: 1, t: '' }, { th: 1, t: 'Spelare' }, { th: 1, t: 'Vart är vi på väg?', c: 'n' }, { th: 1, t: 'Tre frågor', c: 'n' }, { th: 1, t: 'Totalt', c: 'n' }]));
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
    satt({ fas: 'plats', del: d, omgang: 2 * d - 1, niva: niva, oppen: true });
    ritaSpelare();
    return spela('d' + d + '_' + niva, D.steg[niva]).then(function () {
      return tanke(bar);
    });
  }
  function tanke(bar) {   // pausen efter en ledtråd; ändras tempot under tiden flyttas slutet direkt
    return new Promise(function (ok) {
      var hel = tanketid(), slut = Date.now() + hel;
      fartAndrad = function (steg) { hel += steg * TANKESTEG; slut += steg * TANKESTEG; };
      (function tick() {
        var kvar = slut - Date.now(); bar.style.width = Math.max(0, Math.min(100, 100 * kvar / hel)) + '%';
        if (kvar <= 0) { fartAndrad = null; ok(); } else setTimeout(tick, 100);
      })();
    });
  }
  function stang(o) { nadOmgang = o; nadTill = Date.now() + NAD; satt({ oppen: false }); return vanta(solo ? 700 : NAD + 400); }

  function platsRunda(d) {
    var D = DELAR[d - 1], kedja;
    $('resa').textContent = delnamn(d) + ' · Vart är vi på väg?';
    textvy(delnamn(d), 'Vart är vi <em>på väg?</em>', 'Svara på mobilen. Tidigt svar ger mest: 10, 8, 6, 4 eller 2 poäng. Byte av svar kostar 1 poäng.');
    satt({ fas: 'mellan', del: d, omgang: 0, niva: 0, oppen: false, fragor: null, slutar: 0 });
    bild('bilder', nivabild(d, 10), 'in'); forladda(d); forladda(d + 1);
    $('soloplats').hidden = !solo; $('solosvar').value = ''; $('solosvar').disabled = false; $('solomitt').textContent = '';
    kedja = vanta(PROV ? 400 : 2200).then(function () { visa('v-fraga'); });
    NIVAER.forEach(function (niva) { kedja = kedja.then(function () { return steg(d, niva); }); });
    return kedja.then(function () { $('ledtrad').textContent = 'Sista chansen har gått. Nu kommer svaret.'; $('solosvar').disabled = true; return stang(2 * d - 1); })
      .then(function () {
        klar = 2 * d - 1; spara(); villVanta = false; satt({ fas: 'facit' }); platsTavla(d);
        return spela('d' + d + '_plats', 'Rätt svar är ' + D.plats);
      }).then(function () { return nedrakning(VISA_PLATS); });
  }
  function treRunda(d) {
    var D = DELAR[d - 1], ol = $('trefragor'); ol.textContent = '';
    $('resa').textContent = delnamn(d) + ' · Tre frågor om ' + D.plats;
    $('tre-rubrik').textContent = D.plats;
    D.fragor.forEach(function (f, i) {
      var li = el('li'), sp = el('span', f.q); li.appendChild(el('b', BOKSTAV[i] + ')')); li.appendChild(sp);
      if (solo) { var inp = document.createElement('input'); inp.id = 'st' + i; inp.maxLength = 80; inp.autocomplete = 'off'; inp.setAttribute('aria-label', 'Svar ' + BOKSTAV[i]); sp.appendChild(inp); }
      ol.appendChild(li);
    });
    var klarTidigt = false; $('soloklar').hidden = !solo; $('soloklar').onclick = function () { klarTidigt = true; };
    var klocka = $('klocka'), bar = $('trebar'); klocka.textContent = svarstid(); klocka.className = 'klocka vantar'; bar.style.width = '100%';
    $('tre-status').textContent = 'Lyssna på frågorna. Klockan startar när de är upplästa.';
    bild('trebild', D.id + '-f'); visa('v-tre');
    satt({ fas: 'tre', del: d, omgang: 2 * d, niva: 0, oppen: true, fragor: D.fragor.map(function (f) { return f.q; }), slutar: 0, svarstid: svarstid() });
    ritaSpelare();
    return spela('d' + d + '_fragor', D.fragor.map(function (f) { return f.q; }).join(' ')).then(function () {
      var hel = svarstid() * 1000, slut = Date.now() + hel; satt({ slutar: slut });
      fartAndrad = function (steg) { hel += steg * SVARSTEG * 1000; slut += steg * SVARSTEG * 1000; satt({ slutar: slut }); };
      klocka.className = 'klocka'; $('tre-status').textContent = solo ? 'Skriv dina svar. En poäng per rätt svar.' : 'Svara på mobilen: a, b och c. En poäng per rätt svar.';
      return new Promise(function (ok) {
        (function tick() {
          var kvar = slut - Date.now(), s = Math.max(0, Math.ceil(kvar / 1000));
          klocka.textContent = s; bar.style.width = Math.max(0, Math.min(100, 100 * kvar / hel)) + '%'; klocka.classList.toggle('snart', s <= 10);
          if (kvar <= 0 || klarTidigt) { fartAndrad = null; ok(); } else setTimeout(tick, 200);
        })();
      });
    }).then(function () {
      $('soloklar').hidden = true;
      if (solo) {   // samla in det som står i rutorna
        var r = []; [0, 1, 2].forEach(function (i) { var inp = $('st' + i), v = inp ? inp.value.trim().slice(0, 80) : ''; if (inp) inp.disabled = true; if (v) r.push({ id: 0, spelare: soloNamn(), typ: 'svar', omgang: 2 * d, niva: i + 1, svar: v }); });
        if (r.length) taEmot(r);
      }
      klocka.textContent = '0'; $('tre-status').textContent = solo ? 'Svaren kontrolleras …' : 'Tiden är ute. Svaren kontrolleras …'; return stang(2 * d);
    })
      .then(function () {
        klar = 2 * d; spara(); villVanta = false; satt({ fas: 'facit' }); treTavla(d);
        return spela('d' + d + '_facit', D.fragor.map(function (f) { return f.facit; }).join('. '));
      }).then(function () { return nedrakning(VISA_TRE); });
  }

  /* Kartan över resan, visas före slutställningen. Punkterna kommer ur karta.js. */
  function kartvy() {
    var K = window.DANDERYD_KARTA; if (!K || !K.punkter) return Promise.resolve();
    $('resa').textContent = 'Kartan över resan';
    var ruta = $('kartruta'), lista = $('kartlista'); ruta.innerHTML = ''; lista.innerHTML = '';
    ruta.style.setProperty('--f', K.forhallande);
    var img = new Image(); img.alt = 'Karta över de tio platserna'; img.src = BILD + K.bild + '.jpg' + V; ruta.appendChild(img);
    HUVUD.forEach(function (D, i) {
      var p = K.punkter[i]; if (!p) return;
      var m = document.createElement('span'); m.className = 'kartpunkt'; m.textContent = i + 1; m.style.left = p[0] + '%'; m.style.top = p[1] + '%'; m.style.animationDelay = (i * 0.25) + 's'; ruta.appendChild(m);
      var li = document.createElement('li'); li.textContent = D.plats; lista.appendChild(li);
    });
    visa('v-karta');
    return vanta(PROV ? 1500 : 15000);
  }

  function kor(fran) {
    $('nytt').hidden = true;
    var kedja = Promise.resolve();
    if (fran === 1) {
      textvy('Tio delar · tio platser i trakten', 'Danderyds<em>spåret</em>', 'Först: vart är vi på väg? Sedan tre frågor om platsen.');
      satt({ fas: 'mellan', del: 0 }); kedja = spela('intro');
    }
    for (var d = fran; d <= ANTAL; d++) (function (d) {
      kedja = kedja.then(function () { mem.del = d; spara(); return platsRunda(d); }).then(function () { return treRunda(d); });
    })(d);
    return kedja.then(kartvy).then(function () {
      mem.del = ANTAL + 1; spara(); $('resa').textContent = 'Slutställning';
      satt({ fas: 'slut', oppen: false, fragor: null }); slutTavla(); $('nytt2').hidden = false; delaResultat();
      $('bonus').hidden = !BONUS.length || !!mem.bonus;
      return spela('slut');
    });
  }
  /* Bonusdelen: spelas bara om någon ber om den, efter slutställningen. Poängen läggs till i en ny slutställning. */
  function korBonus() {
    var d = ALLA; mem.bonus = true; spara();
    $('bonus').hidden = true; $('nytt2').hidden = true; $('dela').hidden = true;
    return platsRunda(d).then(function () { return treRunda(d); }).then(function () {
      $('resa').textContent = 'Slutställning med bonusdelen';
      satt({ fas: 'slut', oppen: false, fragor: null }); slutTavla(); $('f-kicker').textContent = 'Tio delar och en bonusdel'; $('nytt2').hidden = false;
    });
  }
  $('bonus').addEventListener('click', korBonus);

  /* ---------- Start ---------- */
  var adress = location.origin + '/danderydssparet/spela?k=' + kod;
  try { var q = qrcode(0, 'M'); q.addData(adress); q.make(); $('qr').innerHTML = q.createSvgTag({ scalable: true, margin: 0 }); } catch (e) { $('qr').textContent = adress; }
  $('adress').textContent = adress.replace(/^https?:\/\//, '');
  $('kodruta').textContent = 'Kod ' + kod;

  var onskad = parseInt((/[?&]del=(\d+)/.exec(location.search) || [])[1], 10);
  var pagaende = onskad >= 1 && onskad <= ANTAL ? onskad : (mem.del >= 1 && mem.del <= ANTAL ? mem.del : 0);
  if (pagaende) {
    $('fortsatt').hidden = false; $('fortsatt').textContent = 'Fortsätt från del ' + pagaende; $('starta').textContent = 'Börja om från del 1'; $('starta').className = 'lank';
    if (solo && soloNamn()) $('solostart').textContent = 'Fortsätt från del ' + pagaende;
  }

  /* Inledningen: spela själv eller i sällskap */
  function soloNamn() { var k = Object.keys(spelare)[0]; return k ? spelare[k].namn : ''; }
  function lageSallskap() { solo = false; mem.solo = false; spara(); document.body.classList.remove('staende', 'solo'); visa('v-lobby'); ritaSpelare(); skickaLage(); }
  function lageSolo() { solo = true; mem.solo = true; spara(); document.body.classList.add('staende', 'solo'); visa('v-solo'); if (soloNamn()) $('solonamn').value = soloNamn(); }
  $('valj-solo').addEventListener('click', function () { lageSolo(); $('solonamn').focus(); });
  $('valj-sallskap').addEventListener('click', lageSallskap);
  $('bytlage1').addEventListener('click', lageSallskap);
  $('bytlage2').addEventListener('click', function () { introSlut(); lageSolo(); });
  $('f-solo').addEventListener('submit', function (e) {
    e.preventDefault();
    var n = $('solonamn').value.trim().slice(0, 24); if (!n) return;
    var fortsatt = pagaende && soloNamn() && soloNamn().toLowerCase() === n.toLowerCase();
    if (!fortsatt) { Object.keys(spelare).forEach(function (k) { delete spelare[k]; }); spelare[n.toLowerCase()] = { namn: n, plats: {}, tre: {}, dom: {} }; }
    lasUpp(); rensaFran(fortsatt ? pagaende : 1); ritaPanel(); kor(fortsatt ? pagaende : 1);
  });
  $('soloplats').addEventListener('submit', function (e) {
    e.preventDefault();
    if (!solo || !lage.oppen || lage.fas !== 'plats') return;
    var v = $('solosvar').value.trim().slice(0, 80), d = lage.del, k = Object.keys(spelare)[0]; if (!v) return;
    var a = spelare[k].plats[d] || [];
    if (a.length && a[a.length - 1].svar.toLowerCase() === v.toLowerCase()) { $('solomitt').textContent = 'Det är samma svar som du redan har.'; return; }
    taEmot([{ id: 0, spelare: spelare[k].namn, typ: 'svar', omgang: lage.omgang, niva: lage.niva, svar: v }]);
    a = spelare[k].plats[d]; $('solosvar').value = '';
    $('solomitt').textContent = 'Ditt svar: ' + v + ' · lämnat på ' + a[a.length - 1].niva + ' poäng' + (a.length > 1 ? ' · ' + (a.length - 1) + ' byte' + (a.length > 2 ? 'n' : '') : '');
  });

  /* Dela poängen när resan är slut */
  function delaResultat() {
    var s = stallning(); if (!s.length || !window.DanderydDela) return;
    var o = solo || s.length === 1
      ? { rubrik: s[0].namn + ': ' + s[0].p + ' av ' + DanderydDela.MAX + ' poäng', under: 'Vart är vi på väg: ' + s[0].plats + ' · Tre frågor: ' + s[0].tre, text: 'Jag fick ' + s[0].p + ' av ' + DanderydDela.MAX + ' poäng i Danderydsspåret, en frågeresa genom Danderyd, från Stocksundet till Enebyberg. Prova själv:' }
      : { rubrik: s[0].namn + ' vann Danderydsspåret', under: 'Slutställning efter tio delar', lista: s.map(function (x) { return [x.namn, x.p]; }), text: s[0].namn + ' vann Danderydsspåret med ' + s[0].p + ' poäng. En frågeresa genom Danderyd, från Stocksundet till Enebyberg. Prova själv:' };
    DanderydDela.visa($('dela'), o);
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
  function introSlut() { intro.pause(); introKnapp.textContent = 'Lyssna på introduktionen'; introKnapp.setAttribute('aria-pressed', 'false'); }
  intro.onended = introSlut; intro.onerror = introSlut;
  introKnapp.addEventListener('click', function () {
    if (!intro.paused) { introSlut(); return; }
    intro.src = LJUD + 'valkommen.mp3' + V; intro.currentTime = 0;
    var p = intro.play(); if (p && p.catch) p.catch(introSlut);
    introKnapp.textContent = 'Stoppa introduktionen'; introKnapp.setAttribute('aria-pressed', 'true');
  });
  $('starta').addEventListener('click', function () { introSlut(); lasUpp(); rensaFran(1); kor(1); });
  $('fortsatt').addEventListener('click', function () { introSlut(); lasUpp(); rensaFran(pagaende); kor(pagaende); });
  function nytt() { if (!confirmNytt()) return; nyttSpel(); try { localStorage.setItem(LS, JSON.stringify(mem)); } catch (e) {} location.href = location.pathname; }
  var bekrafta = 0;
  function confirmNytt() {   // två tryck i stället för en dialogruta (dialogrutor stoppar helskärmsläget)
    if (Date.now() - bekrafta < 4000) return true; bekrafta = Date.now();
    [$('nytt'), $('nytt2')].forEach(function (b) { b.textContent = 'Tryck igen för nytt spel och ny kod'; }); return false;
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
  $('poangknapp').addEventListener('click', function () { panel(); });
  $('panelstang').addEventListener('click', function () { panel(false); });
  document.addEventListener('keydown', function (e) {
    if (e.target && /INPUT|TEXTAREA/.test(e.target.tagName)) return;
    if (e.key === 'p' || e.key === 'P') panel();
    if (e.key === 'Escape') panel(false);
  });

  if (window.DanderydDela && DanderydDela.quiz) DanderydDela.quiz($('delaquiz'));
  if (pagaende && solo) lageSolo(); else if (pagaende) { visa('v-lobby'); } else { solo = false; document.body.classList.add('staende'); visa('v-val'); }
  ritaSpelare(); ritaPanel(); skickaLage(); hamta(); forladda(pagaende || 1);
})();
