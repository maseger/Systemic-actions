/* Slutstationen: en sista sida där den som vill kan stödja spelet. Gemensam för alla spår och laddas efter tv.js.
   Den visar sig aldrig av sig själv: när slutställningen står framme finns knappen "Avsluta resan" bredvid "Nytt spel".
   Svenska spår: Swish. Engelska spår: en betallänk i LANK nedan; så länge den är tom visas varken knapp eller sida.
   Efter en gåva: tackskärm med fanfar och en fråga om nästa ort. Swish till ett privatnummer lämnar inget besked till sidan,
   så givaren säger själv till. Önskan sparas i tabellen quizko, som besökare kan skriva till men inte läsa.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var NUMMER = '0735310131', LANK = '';   // t.ex. 'https://ko-fi.com/NAMN' (givaren väljer beloppet där) eller 'https://paypal.me/NAMN/{belopp}USD' (tre fasta belopp)
  var sv = document.documentElement.lang === 'sv';
  if (!sv && !LANK) return;
  var T = sv ? {
    knapp: 'Avsluta resan', kicker: 'Slutstation', rubrik: 'Tack för <em>resan!</em>',
    text: 'Biljetten var gratis. Vill du ändå lägga en slant i konduktörens mössa hjälper du spåren att bli fler. Pengarna går också till andra goda gärningar för bildning, kultur och miljö runt om i hela Sverige.',
    val: [[9, '9 kr', 'En rälsspik'], [19, '19 kr', 'En sliper'], [99, '99 kr', 'En hel växel']],
    skanna: 'Skanna med mobilen, så öppnas Swish med {belopp} ifyllt.', grupp: 'Välj belopp',
    not: 'Swish till Mattias Seger, 073-531 01 31. Helt frivilligt, och resan är lika mycket din ändå.',
    till: 'Tillbaka till slutställningen', alla: 'Se alla spår', allaLank: 'https://sverigesparet.com/',
    klar: 'Klart, jag har swishat', tackKicker: 'Tut, tut, hurra!', tackRubrik: 'Tusen <em>tack!</em>',
    tackText: 'Vilken fin gest. Nu rullar spåren lite längre, tack vare dig.',
    fraga: 'Vart ska nästa resa gå?', ledtext: 'Önska en plats eller ort i Sverige', skicka: 'Skicka önskan',
    kort: 'Skriv en plats eller ort först.', fel: 'Önskan kom inte fram. Försök igen.', inne: 'Tack! {ort} står nu i kön för kommande spår.'
  } : {
    knapp: 'End the journey', kicker: 'Last stop', rubrik: 'Thanks for <em>riding along!</em>',
    text: 'The ticket was free. If you would still like to drop a coin in the conductor\u2019s hat, you help more trails get built. It also goes to other good work for learning, culture and nature.',
    val: [[1, '$1', 'A railroad spike'], [2, '$2', 'A crosstie'], [10, '$10', 'A whole switch']],
    skanna: 'Scan with your phone to give {belopp}.', grupp: 'Choose an amount',
    not: 'Goes to Mattias Seger in Sweden. Entirely optional, and the journey is just as much yours either way.',
    till: 'Back to the final standings', alla: 'See all trails', allaLank: 'https://trailofplaces.com/',
    klar: 'Done, I have sent it', tackKicker: 'Toot, toot, hooray!', tackRubrik: 'Thank you <em>so much!</em>',
    tackText: 'What a kind thing to do. The trails roll a little further because of you.',
    fraga: 'Where should the next trip go?', ledtext: 'Wish for a city or place', skicka: 'Send my wish',
    kort: 'Write a city or place first.', fel: 'Your wish did not get through. Please try again.', inne: 'Thank you! {ort} is now in the queue for coming trails.'
  };
  if (!sv && LANK.indexOf('{belopp}') < 0) { T.val = [[0, 'Ko-fi', 'You choose the amount']]; T.skanna = 'Scan with your phone and choose an amount. Card, Apple Pay, Google Pay or PayPal.'; }
  function adress(b) {
    return sv ? 'https://app.swish.nu/1/p/sw/?sw=' + NUMMER + '&amt=' + b + '&cur=SEK&msg=' + encodeURIComponent('Tack för resan') + '&src=qr' : LANK.replace('{belopp}', b);
  }
  var nytt = document.getElementById('nytt2'), tavla = document.getElementById('v-tavla'), scen = document.getElementById('scen');
  if (!nytt || !tavla || !scen) return;
  var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = '/assets/spar/stod.css?v=3'; document.head.appendChild(l);
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }

  var vy = el('section', null, 'vy'); vy.id = 'v-stod'; vy.hidden = true;
  var m = el('div', null, 'mitten bred'), h = el('h1'); h.innerHTML = T.rubrik; h.tabIndex = -1;
  var rad = el('div', null, 'stodval'), kod = el('div', null, 'stodkod'); rad.setAttribute('role', 'group'); rad.setAttribute('aria-label', T.grupp); kod.hidden = true; kod.setAttribute('aria-live', 'polite');
  var mobil = window.matchMedia && matchMedia('(pointer: coarse)').matches && Math.min(screen.width, screen.height) < 700;
  T.val.forEach(function (v) {
    var k = el(mobil ? 'a' : 'button', null, 'stodkort'); k.appendChild(el('b', v[1])); k.appendChild(el('span', v[2]));
    if (mobil) { k.href = adress(v[0]); k.rel = 'noopener'; k.addEventListener('click', function () { klar.hidden = false; }); }
    else { k.type = 'button'; k.setAttribute('aria-pressed', 'false'); k.addEventListener('click', function () {
      Array.prototype.forEach.call(rad.children, function (x) { x.setAttribute('aria-pressed', String(x === k)); });
      kod.textContent = ''; var ruta = el('div', null, 'stodqr'), q = qrcode(0, 'M'); q.addData(adress(v[0])); q.make(); ruta.innerHTML = q.createSvgTag({ scalable: true, margin: 0 });
      kod.appendChild(ruta); kod.appendChild(el('p', T.skanna.replace('{belopp}', v[1]))); kod.hidden = false; klar.hidden = false;
    }); }
    rad.appendChild(k);
  });
  var klar = el('button', T.klar, 'knapp stodklar'); klar.type = 'button'; klar.hidden = true;
  var slut = el('p', null, 'stodslut'), till = el('button', T.till, 'lank'), alla = el('a', T.alla, 'lank'); till.type = 'button'; alla.href = T.allaLank;
  slut.appendChild(till); slut.appendChild(alla);
  [el('p', T.kicker, 'mono kicker'), h, el('p', T.text, 'ingress'), rad, kod, klar, el('p', T.not, 'stodnot'), slut].forEach(function (x) { m.appendChild(x); });
  vy.appendChild(m); scen.appendChild(vy);

  /* ---------- Tackskärmen ---------- */
  var tack = el('section', null, 'vy'), tm = el('div', null, 'mitten bred'), th = el('h1'), form = el('form', null, 'onska'), falt = el('input'), sand = el('button', T.skicka, 'knapp'), besked = el('p', null, 'onskebesked');
  tack.id = 'v-tack'; tack.hidden = true; th.innerHTML = T.tackRubrik; th.tabIndex = -1;
  var hjarta = el('div', null, 'tackhjarta'); hjarta.setAttribute('aria-hidden', 'true');
  hjarta.innerHTML = '<svg viewBox="0 0 100 92"><path d="M50 88C20 66 4 48 4 28 4 13 15 4 27 4c10 0 18 5 23 14C55 9 63 4 73 4c12 0 23 9 23 24 0 20-16 38-46 60z"/></svg>';
  falt.type = 'text'; falt.id = 'onskan'; falt.maxLength = 80; falt.autocomplete = 'off'; sand.type = 'submit'; besked.setAttribute('role', 'status');
  var fr = el('h2', T.fraga, 'onskefraga');
  var et = el('label', T.ledtext); et.htmlFor = 'onskan';
  var par = el('div', null, 'onskerad'); par.appendChild(falt); par.appendChild(sand); form.appendChild(et); form.appendChild(par);
  var slut2 = el('p', null, 'stodslut'), till2 = el('button', T.till, 'lank'), alla2 = el('a', T.alla, 'lank'); till2.type = 'button'; alla2.href = T.allaLank; slut2.appendChild(till2); slut2.appendChild(alla2);
  [hjarta, el('p', T.tackKicker, 'mono kicker'), th, el('p', T.tackText, 'ingress'), fr, form, besked, slut2].forEach(function (x) { tm.appendChild(x); });
  tack.appendChild(tm); scen.appendChild(tack);

  var ljud = null;
  function fanfar() {   // en kort trumpetstöt, byggd i webbläsaren: ingen ljudfil behövs
    try {
      var AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
      ljud = ljud || new AC(); if (ljud.resume) ljud.resume();
      var t0 = ljud.currentTime + .05, ut = ljud.createGain(), f = ljud.createBiquadFilter(); ut.gain.value = .16; f.type = 'lowpass'; f.frequency.value = 2600; f.connect(ut); ut.connect(ljud.destination);
      [[0, .13, [392]], [.15, .13, [392]], [.3, .13, [392]], [.45, .34, [523.25, 329.63]], [.82, .15, [392, 261.63]], [.99, 1.3, [523.25, 659.25, 783.99, 261.63]]].forEach(function (n) {
        n[2].forEach(function (hz) { [-4, 4].forEach(function (d) {
          var o = ljud.createOscillator(), g = ljud.createGain(), a = t0 + n[0], b = a + n[1]; o.type = 'sawtooth'; o.frequency.value = hz; o.detune.value = d;
          g.gain.setValueAtTime(0, a); g.gain.linearRampToValueAtTime(.5 / n[2].length, a + .025); g.gain.setValueAtTime(.4 / n[2].length, Math.max(a + .03, b - .12)); g.gain.linearRampToValueAtTime(0, b);
          o.connect(g); g.connect(f); o.start(a); o.stop(b + .02);
        }); });
      });
    } catch (e) {}
  }
  function sprudla() {
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var F = ['#c9966b', '#e3b58d', '#efe9da', '#7f9a6b', '#d9694f'];
    for (var i = 0; i < 70; i++) {
      var b = el('i'), v = (Math.random() - .5) * (innerHeight > innerWidth ? 6.2 : 2.4), l = 16 + Math.random() * 34, st = .7 + Math.random() * 1.3;
      b.style.cssText = '--x:' + (Math.sin(v) * l).toFixed(1) + 'vmin;--y:' + (-Math.cos(v) * l * .8).toFixed(1) + 'vmin;--r:' + Math.round(Math.random() * 900 - 450) + 'deg;width:' + st + 'vmin;height:' + (st * (i % 3 ? 1 : .5)) + 'vmin;background:' + F[i % 5] + ';border-radius:' + (i % 3 ? '50%' : '2px') + ';animation-delay:' + (Math.random() * 1.1).toFixed(2) + 's';
      hjarta.appendChild(b); b.addEventListener('animationend', function () { this.remove(); });
    }
  }
  klar.addEventListener('click', function () { vy.hidden = true; tack.hidden = false; window.scrollTo(0, 0); th.focus(); fanfar(); sprudla(); });
  till2.addEventListener('click', function () { tack.hidden = true; tavla.hidden = false; knapp.focus(); });
  form.addEventListener('submit', function (e) {
    e.preventDefault(); var o = falt.value.replace(/\s+/g, ' ').trim();
    if (o.length < 2) { besked.textContent = T.kort; falt.focus(); return; }
    sand.disabled = true; besked.textContent = '';
    Jul.rest('quizko', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify({ onskan: o, spar: location.pathname.split('/')[1].replace('.html', '') }) })
      .then(function () { form.hidden = fr.hidden = true; besked.textContent = T.inne.replace('{ort}', function () { return o; }); })
      .catch(function () { besked.textContent = T.fel; }).then(function () { sand.disabled = false; });
  });

  var knapp = el('button', T.knapp, 'lank'); knapp.type = 'button'; knapp.id = 'tillstod'; knapp.hidden = true;
  nytt.parentNode.appendChild(document.createTextNode(' ')); nytt.parentNode.appendChild(knapp);
  knapp.addEventListener('click', function () { tavla.hidden = true; vy.hidden = false; window.scrollTo(0, 0); h.focus(); });
  till.addEventListener('click', function () { vy.hidden = true; tavla.hidden = false; knapp.focus(); });
  function folj() { knapp.hidden = nytt.hidden; }
  new MutationObserver(folj).observe(nytt, { attributes: true, attributeFilter: ['hidden'] }); folj();
})();
