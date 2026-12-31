/* Ort mot ort: månadens tabell och duellen mellan två orter. Läser bara medelvärden (ortskamp_stallning); poängen läggs till i spelen
   (assets/spar/motor/ortskamp.js). Länken #ortskamp=<ort>.<ort> öppnar en duell. Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var del = document.getElementById('ortskamp'); if (!del || !window.Jul) return;
  var T = JSON.parse(document.getElementById('spartext').textContent).kamp, sprak = document.documentElement.lang, A = document.getElementById('kampa'), B = document.getElementById('kampb'), duell = document.getElementById('duell'), tab = document.getElementById('kamptabell'), besked = del.querySelector('.besked'), dela = document.getElementById('kampdela'), S = null, GRANS = 3;
  function el(t, x, c) { var e = document.createElement(t); if (x != null) e.textContent = x; if (c) e.className = c; return e; }
  function namn(k) { var o = A.querySelector('option[value="' + k + '"]'); return k && o ? o.textContent : ''; }
  function snitt(x) { return x && x.antal ? x.summa / x.antal : null; }
  function tal(n) { try { return n.toLocaleString(sprak === 'ar' ? 'ar-u-nu-latn' : sprak, { maximumFractionDigits: 1 }); } catch (e) { return String(Math.round(n * 10) / 10); } }
  function resor(n) { return n === 1 ? T.resa : T.resor.replace('{n}', n); }
  function manad() { var d = new Date(); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2); }
  function rita() {
    duell.textContent = ''; var a = A.value, b = B.value; dela.hidden = !(a && b && a !== b); if (dela.hidden || !S) return;
    var sa = snitt(S[a]), sb = snitt(S[b]);
    [[a, sa], [b, sb]].forEach(function (x) {
      var r = el('div', null, 'duellrad' + (x[1] !== null && x[1] === Math.max(sa === null ? -1 : sa, sb === null ? -1 : sb) ? ' frammest' : '')), h = el('b', namn(x[0])), m = el('span', x[1] === null ? T.inga : T.snitt.replace('{p}', tal(x[1])) + ' · ' + resor(S[x[0]].antal)), st = el('i'); h.lang = 'sv'; st.style.width = Math.max(1, (x[1] || 0) / 1.3) + '%'; st.setAttribute('aria-hidden', 'true');
      r.appendChild(h); r.appendChild(m); var bana = el('div', null, 'bana'); bana.appendChild(st); r.appendChild(bana); duell.appendChild(r);
    });
    if (sa !== null && sb !== null) duell.appendChild(el('p', Math.abs(sa - sb) < .05 ? T.lika : T.leder.replace('{ort}', namn(sa > sb ? a : b)), 'duellslut'));
  }
  function tabell() {
    var r = Object.keys(S).filter(function (k) { return S[k].antal >= GRANS && namn(k); }).sort(function (x, y) { return snitt(S[y]) - snitt(S[x]) || S[y].antal - S[x].antal; }).slice(0, 10); tab.textContent = '';
    if (!r.length) { tab.appendChild(el('li', T.tom, 'tom')); return; }
    r.forEach(function (k, i) { var li = el('li'), b = el('b', (i + 1) + '. '), n = el('bdi', namn(k)); n.lang = 'sv'; b.appendChild(n); li.appendChild(b); li.appendChild(el('span', T.snitt.replace('{p}', tal(snitt(S[k]))) + ' · ' + resor(S[k].antal))); tab.appendChild(li); });
  }
  function franLank() { var m = /^#ortskamp=([a-z0-9-]+)\.([a-z0-9-]+)$/.exec(location.hash); if (!m) return; if (namn(m[1])) A.value = m[1]; if (namn(m[2])) B.value = m[2]; rita(); del.scrollIntoView(); }
  try { var h = localStorage.getItem('sparhemort'); if (h && namn(h)) A.value = h; } catch (e) {}
  A.addEventListener('change', function () { try { if (A.value) localStorage.setItem('sparhemort', A.value); } catch (e) {} rita(); }); B.addEventListener('change', rita);
  dela.addEventListener('click', function () {
    var t = T.text.replace('{a}', namn(A.value)).replace('{b}', namn(B.value)), u = 'https://sverigesparet.com' + (location.pathname.replace('/sverigesparet', '').replace(/\/$/, '') || '/') + '#ortskamp=' + A.value + '.' + B.value;
    if (navigator.share) { navigator.share({ text: t, url: u }).catch(function () {}); return; }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t + ' ' + u).then(function () { besked.textContent = T.kopierad; }, function () { besked.textContent = t + ' ' + u; }); else besked.textContent = t + ' ' + u;
  });
  Jul.rest('ortskamp_stallning?select=hemort,antal,summa&manad=eq.' + manad()).then(function (r) { S = {}; (r || []).forEach(function (x) { S[x.hemort] = x; }); tabell(); rita(); }).catch(function () { tab.textContent = ''; tab.appendChild(el('li', T.fel, 'tom')); });
  franLank(); window.addEventListener('hashchange', franLank);
})();
