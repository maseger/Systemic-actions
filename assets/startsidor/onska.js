/* Sverigespåret: stödja, önska och se kön. Används på startsidan och stödsidan.
   <div data-stod></div> ritar beloppen och, efter "Klart, jag har swishat", rutan där man önskar nästa ort.
   <ul data-ko></ul> fylls med granskade önskningar ur tabellen quizko. Beloppen och gången är desamma som i spelens slutstation (assets/spar/stod.js).
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var NUMMER = '0735310131', VAL = [[9, '9 kr', 'En rälsspik'], [19, '19 kr', 'En sliper'], [99, '99 kr', 'En hel växel']];
  var STATUS = { planerad: 'I kö', byggs: 'Byggs nu', klar: 'Spela' }, ORDNING = ['byggs', 'planerad', 'klar'];
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }
  function adress(b) { return 'https://app.swish.nu/1/p/sw/?sw=' + NUMMER + '&amt=' + b + '&cur=SEK&msg=' + encodeURIComponent('Sverigespåret') + '&src=qr'; }
  var mobil = window.matchMedia && matchMedia('(pointer: coarse)').matches && Math.min(screen.width, screen.height) < 700;

  function stod(plats) {
    var rad = el('div', null, 'belopp'), kod = el('div', null, 'swishkod'), klar = el('button', 'Klart, jag har swishat', 'knapp'), form = el('form', null, 'onskan'), besked = el('p', null, 'besked');
    rad.setAttribute('role', 'group'); rad.setAttribute('aria-label', 'Välj belopp'); kod.hidden = klar.hidden = form.hidden = true; kod.setAttribute('aria-live', 'polite'); klar.type = 'button'; besked.setAttribute('role', 'status');
    VAL.forEach(function (v) {
      var k = el(mobil ? 'a' : 'button'); k.appendChild(el('b', v[1])); k.appendChild(el('span', v[2]));
      if (mobil) { k.href = adress(v[0]); k.rel = 'noopener'; k.addEventListener('click', function () { if (form.hidden) klar.hidden = false; }); }
      else { k.type = 'button'; k.setAttribute('aria-pressed', 'false'); k.addEventListener('click', function () {
        Array.prototype.forEach.call(rad.children, function (x) { x.setAttribute('aria-pressed', String(x === k)); });
        var ruta = el('div', null, 'kodruta'), q = qrcode(0, 'M'); q.addData(adress(v[0])); q.make(); ruta.innerHTML = q.createSvgTag({ scalable: true, margin: 0 });
        kod.textContent = ''; kod.appendChild(ruta); kod.appendChild(el('p', 'Skanna med mobilen, så öppnas Swish med ' + v[1] + ' ifyllt.')); kod.hidden = false; if (form.hidden) klar.hidden = false;
      }); }
      rad.appendChild(k);
    });
    var id = 'onskan', et = el('label', 'Tack! Vart ska nästa resa gå?'), falt = el('input'), sand = el('button', 'Skicka önskan', 'knapp'), par = el('div', null, 'onskerad');
    et.htmlFor = falt.id = id; falt.type = 'text'; falt.maxLength = 80; falt.autocomplete = 'off'; falt.placeholder = 'En plats eller ort i Sverige'; sand.type = 'submit';
    par.appendChild(falt); par.appendChild(sand); form.appendChild(et); form.appendChild(par);
    klar.addEventListener('click', function () { klar.hidden = kod.hidden = true; form.hidden = false; falt.focus(); });
    form.addEventListener('submit', function (e) {
      e.preventDefault(); var o = falt.value.replace(/\s+/g, ' ').trim();
      if (o.length < 2) { besked.textContent = 'Skriv en plats eller ort först.'; falt.focus(); return; }
      sand.disabled = true; besked.textContent = '';
      Jul.rest('quizko', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify({ onskan: o, spar: 'sverigesparet' }) })
        .then(function () { form.hidden = true; besked.textContent = 'Tack! Önskan om ' + o + ' är mottagen. Den syns i kön när den har lästs, oftast inom ett dygn.'; })
        .catch(function () { besked.textContent = 'Önskan kom inte fram. Försök igen.'; }).then(function () { sand.disabled = false; });
    });
    [rad, kod, klar, form, besked, el('p', 'Swish till Mattias Seger, 073-531 01 31. Helt frivilligt. Alla spår är gratis att spela.', 'not')].forEach(function (x) { plats.appendChild(x); });
  }

  function ko(lista) {
    Jul.rest('quizko?select=id,plats,slug,status&order=id.asc&limit=200').then(function (r) {
      lista.textContent = '';
      if (!r || !r.length) { lista.appendChild(el('li', 'Inga önskningar just nu.', 'tom')); return; }
      r.sort(function (a, b) { return ORDNING.indexOf(a.status) - ORDNING.indexOf(b.status) || a.id - b.id; });
      r.forEach(function (x) {
        var li = el('li'), lank = x.status === 'klar' && /^[a-z0-9-]+$/.test(x.slug || '');
        li.appendChild(el('b', x.plats));
        if (lank) { var a = el('a', STATUS.klar); a.href = '/' + x.slug; a.setAttribute('aria-label', 'Spela ' + x.plats); li.appendChild(a); } else li.appendChild(el('span', x.status === 'klar' ? 'Klar' : STATUS[x.status]));
        lista.appendChild(li);
      });
    }).catch(function () { lista.textContent = ''; lista.appendChild(el('li', 'Kön gick inte att hämta just nu.', 'tom')); });
  }
  Array.prototype.forEach.call(document.querySelectorAll('[data-stod]'), stod);
  Array.prototype.forEach.call(document.querySelectorAll('[data-ko]'), ko);
})();
