/* Diplom när alla spår i ett landskap är spelade. Räknas ur resepasset i webbläsaren; namnet skickas ingenstans.
   Dialogen visar diplomet. Vid utskrift används en kopia utanför dialogen, eftersom alla webbläsare inte skriver ut dialoger.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var plats = document.getElementById('landskapen'), P = window.SparPass; if (!plats || !P) return;
  var T = JSON.parse(document.getElementById('spartext').textContent).diplom, sprak = document.documentElement.lang, dialog = document.getElementById('diplom'), ark = dialog.querySelector('.diplomark'), falt = dialog.querySelector('input'), kopia = null, nu = null;
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }
  function datum(d) { try { return new Date(+d.slice(0, 4), d.slice(4, 6) - 1, +d.slice(6)).toLocaleDateString(sprak === 'ar' ? 'ar-u-nu-latn' : sprak, { day: 'numeric', month: 'long', year: 'numeric' }); } catch (e) { return d; } }
  function landskap() {   // ur stämplarna på sidan, så att listan alltid är densamma
    var m = {}, s = P.las();
    Array.prototype.forEach.call(document.querySelectorAll('#stamplar li[data-landskap]'), function (li) {
      var l = li.dataset.landskap, x = m[l] = m[l] || { namn: l, orter: [], har: 0, p: 0, d: '' }, st = s[li.dataset.spar];
      x.orter.push(li.querySelector('b').textContent); if (!x.bild) x.bild = li.dataset.spar; if (st) { x.har++; x.p += st.p || 0; if (st.d > x.d) x.d = st.d; }
    });
    return Object.keys(m).sort(function (a, b) { return a.localeCompare(b, 'sv'); }).map(function (k) { return m[k]; });
  }
  function med(mall, l) {   // {l} blir landskapets namn, alltid på svenska
    var p = el('p', null, 'd-text'), d = mall.split('{l}'), b = el('b', l); b.lang = 'sv'; p.appendChild(document.createTextNode(d[0])); p.appendChild(document.createElement('bdi')).appendChild(b); p.appendChild(document.createTextNode(d[1] || '')); return p;
  }
  function fyll() {
    ark.textContent = ''; var bild = el('img'), t = el('div', null, 'd-inne'), namn = falt.value.replace(/\s+/g, ' ').trim(), orter = el('p', null, 'd-orter');
    bild.src = '/assets/startsidor/' + nu.bild + '.jpg'; bild.alt = ''; orter.lang = 'sv'; orter.dir = 'ltr'; orter.textContent = nu.orter.join(' · ');
    t.appendChild(el('p', 'Sverigespåret', 'd-kicker')); t.appendChild(el('h3', T.diplom)); t.appendChild(el('p', namn || '\u00a0', 'd-namn' + (namn ? '' : ' tomt'))).dir = 'auto'; t.appendChild(med(T.rest, nu.namn)); t.appendChild(orter);
    t.appendChild(el('p', (nu.p ? T.poang.replace('{p}', nu.p) + ' · ' : '') + datum(nu.d), 'd-fot')); ark.appendChild(bild); ark.appendChild(t);
  }
  function rita() {
    plats.textContent = '';
    landskap().forEach(function (x) {
      var li = el('li'), b = el('b', x.namn), klar = x.har === x.orter.length; b.lang = 'sv'; li.appendChild(b); li.appendChild(el('span', T.antal.replace('{n}', x.har).replace('{m}', x.orter.length)));
      if (klar) { var k = el('button', T.visa, 'lankknapp'); k.type = 'button'; k.setAttribute('aria-label', T.visa + ': ' + x.namn); k.addEventListener('click', function () { nu = x; try { falt.value = falt.value || localStorage.getItem('sparnamn') || ''; } catch (e) {} fyll(); if (dialog.showModal) dialog.showModal(); else dialog.setAttribute('open', ''); }); li.appendChild(k); li.className = 'klar'; }
      plats.appendChild(li);
    });
  }
  function stang() { if (dialog.close) dialog.close(); else dialog.removeAttribute('open'); }
  function stada() { document.body.classList.remove('skriver'); if (kopia) { kopia.remove(); kopia = null; } }
  falt.addEventListener('input', function () { try { localStorage.setItem('sparnamn', falt.value); } catch (e) {} fyll(); });
  dialog.querySelector('[data-stang]').addEventListener('click', stang);
  dialog.addEventListener('click', function (e) { if (e.target === dialog) stang(); });
  dialog.querySelector('form').addEventListener('submit', function (e) {
    e.preventDefault(); stada(); kopia = ark.cloneNode(true); kopia.classList.add('tryck'); document.body.appendChild(kopia); document.body.classList.add('skriver');
    var i = kopia.querySelector('img'), tryck = function () { window.print(); }; if (i.complete) tryck(); else i.onload = i.onerror = tryck;
  });
  window.addEventListener('afterprint', stada);
  rita(); document.addEventListener('sparpass', rita);
})();
