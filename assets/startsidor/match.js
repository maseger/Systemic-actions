/* Ort mot ort: två orters snitt den här månaden bredvid varandra, och månadens tabell. Snitten kommer ur databasens ortsstallning(); enskilda resultat går inte att läsa.
   Valet av orter står efter # i adressen, så att en utmaning kan delas som länk.  Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var T = JSON.parse(document.getElementById('sidtext').textContent), $ = function (id) { return document.getElementById(id); }, a = $('orta'), b = $('ortb'), S = {}, hamtat = false, MINST = 3, sprak = document.documentElement.lang;
  function el(t, x, c) { var e = document.createElement(t); if (x != null) e.textContent = x; if (c) e.className = c; return e; }
  function tal(n) { return Number(n).toLocaleString(sprak === 'ar' ? 'ar-u-nu-latn' : sprak, { minimumFractionDigits: 1, maximumFractionDigits: 1 }); }
  function ort(s) { var o = a.querySelector('option[value="' + s + '"]'); return o ? o.textContent : ''; }
  function med(mall, o) { return mall.replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); }
  function sida(id, slug) {
    var r = $(id), x = S[slug]; r.textContent = ''; r.hidden = !slug; if (!slug) return; var h = el('h3', ort(slug)); h.lang = 'sv'; r.appendChild(h);
    if (x) { r.appendChild(el('b', tal(x.snitt), 'snitt')); r.appendChild(el('span', T.snitt)); r.appendChild(el('small', med(T.spelare, { n: x.antal }))); } else r.appendChild(el('span', hamtat ? T.ingen : '…'));
    var l = el('a', med(T.spela, { ort: ort(slug) }), 'knapp'); l.href = '/' + slug; r.appendChild(l);
  }
  function rita() {
    [a, b].forEach(function (x, i) { var y = i ? a : b; Array.prototype.forEach.call(x.options, function (o) { o.disabled = !!o.value && o.value === y.value; }); });
    sida('sida', a.value); sida('sidb', b.value); $('kontra').hidden = !(a.value && b.value); $('utmana').hidden = !(a.value && b.value); $('besked').textContent = '';
    var x = S[a.value], y = S[b.value], l = $('leder'); l.textContent = '';
    if (x && y) { var d = Math.round((x.snitt - y.snitt) * 10) / 10; l.textContent = d ? med(T.leder, { ort: ort(d > 0 ? a.value : b.value), n: tal(Math.abs(d)) }) : T.lika; }
    if (b.value) $('utmana').textContent = med(T.utmana, { ort: ort(b.value) });
    history.replaceState(null, '', location.pathname + location.search + (a.value || b.value ? '#' + a.value + (b.value ? '.' + b.value : '') : ''));
  }
  function urAdressen() { var m = /^#([a-z]*)(?:\.([a-z]+))?$/.exec(location.hash); if (m) { if (ort(m[1])) a.value = m[1]; if (m[2] && m[2] !== m[1] && ort(m[2])) b.value = m[2]; } rita(); }
  function tabell() {
    var ol = $('tabell'), r = Object.keys(S).filter(function (k) { return S[k].antal >= MINST && ort(k); }).sort(function (x, y) { return S[y].snitt - S[x].snitt || S[y].antal - S[x].antal; });
    ol.textContent = ''; ol.hidden = !r.length;
    r.forEach(function (k) { var li = el('li'), n = el('a', ort(k)); n.href = '/' + k; n.lang = 'sv'; li.appendChild(n); li.appendChild(el('small', med(T.spelare, { n: S[k].antal }))); li.appendChild(el('b', tal(S[k].snitt))); ol.appendChild(li); });
  }
  [a, b].forEach(function (x) { x.addEventListener('change', rita); }); window.addEventListener('hashchange', urAdressen);
  $('utmana').addEventListener('click', function () {
    var t = med(T.delatext, { a: ort(a.value), b: ort(b.value) }), u = location.href, ok = function () { $('besked').textContent = med(T.kopierad, { ort: ort(b.value) }); }, hand = function () { $('besked').textContent = t + ' ' + u; };
    if (navigator.share) { navigator.share({ text: t, url: u }).catch(function () {}); return; }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t + ' ' + u).then(ok, hand); else hand();
  });
  urAdressen();
  Jul.rest('rpc/ortsstallning').then(function (r) { (r || []).forEach(function (x) { S[x.slug] = { antal: Number(x.antal), snitt: Number(x.snitt) }; }); hamtat = true; rita(); tabell(); }).catch(function () { hamtat = true; rita(); $('tabellfel').textContent = T.fel; });
})();
