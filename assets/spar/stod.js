/* Slutstationen: en sista sida där den som vill kan stödja spelet. Gemensam för alla spår och laddas efter tv.js.
   Den visar sig aldrig av sig själv: när slutställningen står framme finns knappen "Avsluta resan" bredvid "Nytt spel".
   Svenska spår: Swish. Engelska spår: en betallänk i LANK nedan; så länge den är tom visas varken knapp eller sida.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var NUMMER = '0735310131', LANK = '';   // t.ex. 'https://paypal.me/NAMN/{belopp}USD'
  var sv = document.documentElement.lang === 'sv';
  if (!sv && !LANK) return;
  var T = sv ? {
    knapp: 'Avsluta resan', kicker: 'Slutstation', rubrik: 'Tack för <em>resan!</em>',
    text: 'Biljetten var gratis. Vill du ändå lägga en slant i konduktörens mössa hjälper du spåren att bli fler. Pengarna går också till andra goda gärningar för bildning, kultur och miljö runt om i hela Sverige.',
    val: [[9, '9 kr', 'En rälsspik'], [19, '19 kr', 'En sliper'], [99, '99 kr', 'En hel växel']],
    skanna: 'Skanna med mobilen, så öppnas Swish med {belopp} ifyllt.', grupp: 'Välj belopp',
    not: 'Swish till Mattias Seger, 073-531 01 31. Helt frivilligt, och resan är lika mycket din ändå.',
    till: 'Tillbaka till slutställningen', alla: 'Se alla spår', allaLank: 'https://sverigesparet.com/'
  } : {
    knapp: 'End the journey', kicker: 'Last stop', rubrik: 'Thanks for <em>riding along!</em>',
    text: 'The ticket was free. If you would still like to drop a coin in the conductor\u2019s hat, you help more trails get built. It also goes to other good work for learning, culture and nature.',
    val: [[1, '$1', 'A railroad spike'], [2, '$2', 'A crosstie'], [10, '$10', 'A whole switch']],
    skanna: 'Scan with your phone to give {belopp}.', grupp: 'Choose an amount',
    not: 'Goes to Mattias Seger in Sweden. Entirely optional, and the journey is just as much yours either way.',
    till: 'Back to the final standings', alla: 'See all trails', allaLank: 'https://trailofplaces.com/'
  };
  function adress(b) {
    return sv ? 'https://app.swish.nu/1/p/sw/?sw=' + NUMMER + '&amt=' + b + '&cur=SEK&msg=' + encodeURIComponent('Tack för resan') + '&src=qr' : LANK.replace('{belopp}', b);
  }
  var nytt = document.getElementById('nytt2'), tavla = document.getElementById('v-tavla'), scen = document.getElementById('scen');
  if (!nytt || !tavla || !scen) return;
  var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = '/assets/spar/stod.css?v=1'; document.head.appendChild(l);
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }

  var vy = el('section', null, 'vy'); vy.id = 'v-stod'; vy.hidden = true;
  var m = el('div', null, 'mitten bred'), h = el('h1'); h.innerHTML = T.rubrik; h.tabIndex = -1;
  var rad = el('div', null, 'stodval'), kod = el('div', null, 'stodkod'); rad.setAttribute('role', 'group'); rad.setAttribute('aria-label', T.grupp); kod.hidden = true; kod.setAttribute('aria-live', 'polite');
  var mobil = window.matchMedia && matchMedia('(pointer: coarse)').matches && Math.min(screen.width, screen.height) < 700;
  T.val.forEach(function (v) {
    var k = el(mobil ? 'a' : 'button', null, 'stodkort'); k.appendChild(el('b', v[1])); k.appendChild(el('span', v[2]));
    if (mobil) { k.href = adress(v[0]); k.rel = 'noopener'; }
    else { k.type = 'button'; k.setAttribute('aria-pressed', 'false'); k.addEventListener('click', function () {
      Array.prototype.forEach.call(rad.children, function (x) { x.setAttribute('aria-pressed', String(x === k)); });
      kod.textContent = ''; var ruta = el('div', null, 'stodqr'), q = qrcode(0, 'M'); q.addData(adress(v[0])); q.make(); ruta.innerHTML = q.createSvgTag({ scalable: true, margin: 0 });
      kod.appendChild(ruta); kod.appendChild(el('p', T.skanna.replace('{belopp}', v[1]))); kod.hidden = false;
    }); }
    rad.appendChild(k);
  });
  var slut = el('p', null, 'stodslut'), till = el('button', T.till, 'lank'), alla = el('a', T.alla, 'lank'); till.type = 'button'; alla.href = T.allaLank;
  slut.appendChild(till); slut.appendChild(alla);
  [el('p', T.kicker, 'mono kicker'), h, el('p', T.text, 'ingress'), rad, kod, el('p', T.not, 'stodnot'), slut].forEach(function (x) { m.appendChild(x); });
  vy.appendChild(m); scen.appendChild(vy);

  var knapp = el('button', T.knapp, 'lank'); knapp.type = 'button'; knapp.id = 'tillstod'; knapp.hidden = true;
  nytt.parentNode.appendChild(document.createTextNode(' ')); nytt.parentNode.appendChild(knapp);
  knapp.addEventListener('click', function () { tavla.hidden = true; vy.hidden = false; window.scrollTo(0, 0); h.focus(); });
  till.addEventListener('click', function () { vy.hidden = true; tavla.hidden = false; knapp.focus(); });
  function folj() { knapp.hidden = nytt.hidden; }
  new MutationObserver(folj).observe(nytt, { attributes: true, attributeFilter: ['hidden'] }); folj();
})();
