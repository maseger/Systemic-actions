/* Quizkväll: gör en inbjudan med spår, tid och spelkod, och visa den för den som får länken. Allt står efter # i länken och skickas aldrig till servern.
   Värdens egna kvällar minns bara webbläsaren (sparkvall). Kalenderfilen följer RFC 5545 med tiden i UTC, så den blir rätt även i ett annat land.
   Spelets del finns i assets/spar/motor/kvall.js.  Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var T = JSON.parse(document.getElementById('sidtext').textContent), $ = function (id) { return document.getElementById(id); }, f = $('kvallsform'), sprak = document.documentElement.lang, NYCKEL = 'sparkvall', LANGD = 60;
  function el(t, x, c) { var e = document.createElement(t); if (x != null) e.textContent = x; if (c) e.className = c; return e; }
  function ren(x, n) { return String(x || '').replace(/\s+/g, ' ').trim().slice(0, n); }
  function med(mall, o) { return mall.replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); }
  function spar(s) { var o = /^[a-z]+$/.test(s || '') && f.elements.spar.querySelector('option[value="' + s + '"]'); return o ? o.textContent : ''; }
  function nar(t) { return new Date(t * 60000).toLocaleString(sprak === 'ar' ? 'ar-u-nu-latn' : sprak, { weekday: 'long', day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' }); }
  function nyKod() { var a = 'ABCDEFGHJKLMNPRSTUVXYZ', r = new Uint32Array(6); crypto.getRandomValues(r); return Array.prototype.map.call(r, function (n) { return a[n % a.length]; }).join(''); }
  function tolka(h) {
    var q = new URLSearchParams(h), k = { k: q.get('k'), s: q.get('s'), t: +q.get('t'), l: q.get('l') === 'sv' ? 'sv' : 'en', v: ren(q.get('v'), 40), p: ren(q.get('p'), 80) };
    return /^[A-Z]{6}$/.test(k.k || '') && spar(k.s) && k.t > 2e7 && k.t < 1e8 ? k : null;
  }
  function inbjudan(k) { var q = new URLSearchParams({ k: k.k, s: k.s, t: k.t, l: k.l }); if (k.v) q.set('v', k.v); if (k.p) q.set('p', k.p); return location.origin + location.pathname + '#' + String(q).replace(/\+/g, '%20'); }
  function gast(k) { return location.origin + '/' + k.s + '/spela?k=' + k.k + '&sprak=' + k.l + '&distans&tid=' + k.t; }
  function vard(k) { return location.origin + '/' + k.s + '?sprak=' + k.l + '#kvall=' + k.k + '.' + k.t; }
  function utc(t) { return new Date(t * 60000).toISOString().replace(/[-:]|\.\d+/g, ''); }
  function rubrik(k) { return T.r + ': ' + spar(k.s); }
  function rad(namn, v) {   // högst 75 byte per rad; fortsättningen börjar med ett blanksteg
    var ut = '', n = 0; Array.from(namn + ':' + v).forEach(function (c) { var b = new TextEncoder().encode(c).length; if (n + b > 73) { ut += '\r\n '; n = 1; } ut += c; n += b; }); return ut;
  }
  function fly(s) { return s.replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\n/g, '\\n'); }
  function beskrivning(k, jagVard) { return (jagVard ? T.starta + ': ' + vard(k) + '\n' + T.r + ': ' + inbjudan(k) : T.ja + ': ' + inbjudan(k)); }
  function ics(k, jagVard) {
    var r = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Sverigesparet//Quizkvall//SV', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'BEGIN:VEVENT', 'UID:' + k.k + '-' + k.t + '@sverigesparet.com', 'DTSTAMP:' + utc(Math.floor(Date.now() / 60000)), 'DTSTART:' + utc(k.t), 'DTEND:' + utc(k.t + LANGD), rad('SUMMARY', fly(rubrik(k)))];
    if (k.p) r.push(rad('LOCATION', fly(k.p))); r.push(rad('DESCRIPTION', fly(beskrivning(k, jagVard))), rad('URL', jagVard ? vard(k) : inbjudan(k)), 'BEGIN:VALARM', 'ACTION:DISPLAY', 'TRIGGER:-PT1H', rad('DESCRIPTION', fly(T.larm)), 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'); return r.join('\r\n') + '\r\n';
  }
  function kalender(k, jagVard) {
    var p = el('p', null, 'kvallsknappar'), a = el('a', T.ics, 'knapp'), g = el('a', T.google);
    a.href = URL.createObjectURL(new Blob([ics(k, jagVard)], { type: 'text/calendar;charset=utf-8' })); a.download = 'quizkvall-' + k.s + '.ics';
    g.href = 'https://calendar.google.com/calendar/render?' + new URLSearchParams({ action: 'TEMPLATE', text: rubrik(k), dates: utc(k.t) + '/' + utc(k.t + LANGD), details: beskrivning(k, jagVard), location: k.p }); g.target = '_blank'; g.rel = 'noopener';
    p.appendChild(a); p.appendChild(g); return p;
  }
  function mina() { try { return (JSON.parse(localStorage.getItem(NYCKEL) || '[]') || []).map(function (x) { return tolka(x); }).filter(function (k) { return k && k.t * 60000 > Date.now() - 432e5; }).sort(function (a, b) { return a.t - b.t; }); } catch (e) { return []; } }
  function spara(l) { try { localStorage.setItem(NYCKEL, JSON.stringify(l.map(function (k) { return inbjudan(k).split('#')[1]; }))); } catch (e) {} }
  function ritaMina() {
    var l = mina(), ul = $('minakvallar'); ul.textContent = ''; $('mina').hidden = !l.length;
    l.forEach(function (k) {
      var li = el('li'), t = el('div'), b = el('b', spar(k.s)), s = el('a', T.starta), v = el('button', T.r, 'lankknapp'), x = el('button', T.bort, 'lankknapp'); b.lang = 'sv'; s.href = vard(k); v.type = x.type = 'button'; v.textContent = T.dela;
      v.onclick = function () { klar(k); }; x.onclick = function () { spara(mina().filter(function (y) { return y.k !== k.k; })); $('klar').hidden = true; ritaMina(); };
      x.setAttribute('aria-label', T.bort + ': ' + spar(k.s) + ', ' + nar(k.t)); t.appendChild(b); t.appendChild(el('span', nar(k.t))); li.appendChild(t); [s, v, x].forEach(function (y) { li.appendChild(y); }); ul.appendChild(li);
    });
  }
  function klar(k) {
    var r = $('klar'), text = med(T.text, { spar: spar(k.s), tid: nar(k.t) }), u = inbjudan(k), h = el('h2', T.klar), p = el('p', null, 'kvallsknappar'), d = el('button', T.dela, 'knapp'), c = el('button', T.kopiera, 'knapp'), b = el('p', '', 'besked'), s = el('p', null, 'kvallsknappar'), st = el('a', T.starta, 'knapp');
    r.textContent = ''; r.hidden = false; h.tabIndex = -1; b.setAttribute('role', 'status'); d.type = c.type = 'button'; d.hidden = !navigator.share; st.href = vard(k);
    function hand() { b.textContent = ''; var i = el('input', null, 'passlank'); i.readOnly = true; i.value = u; b.appendChild(i); i.select(); }
    d.onclick = function () { navigator.share({ title: rubrik(k), text: text, url: u }).catch(function () {}); };
    c.onclick = function () { if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text + ' ' + u).then(function () { b.textContent = T.kopierad; }, hand); else hand(); };
    r.appendChild(h); r.appendChild(kort(k)); p.appendChild(d); p.appendChild(c); r.appendChild(p); r.appendChild(b); r.appendChild(kalender(k, true)); s.appendChild(st); r.appendChild(s); r.appendChild(el('p', T.startanot, 'not')); h.focus({ preventScroll: true }); r.scrollIntoView({ block: 'start' });
  }
  function kort(k) {   // själva inbjudan
    var d = el('div', null, 'inbjudan'), i = el('img'), t = el('div'), s = med(T.vi, { spar: '\u0000' }).split('\u0000'), p = el('p'), n = el('b', spar(k.s)); i.src = '/assets/startsidor/' + k.s + '.jpg'; i.alt = ''; i.width = 640; i.height = 360; n.lang = 'sv';
    p.appendChild(document.createTextNode(s[0])); p.appendChild(document.createElement('bdi')).appendChild(n); p.appendChild(document.createTextNode(s[1] || ''));
    t.appendChild(el('h2', k.v ? med(T.bjuder, { namn: k.v }) : T.bjuden)).dir = 'auto'; t.appendChild(p); t.appendChild(el('p', nar(k.t), 'kvallstid')); if (k.p) t.appendChild(el('p', k.p)).dir = 'auto'; d.appendChild(i); d.appendChild(t); return d;
  }
  function visa() {
    var h = location.hash.slice(1), k = h && tolka(h), r = $('gast'), bara = !!(h && /(^|&)k=/.test(h)); r.textContent = ''; r.hidden = !bara; $('ordna').hidden = bara; if (!bara) return;
    if (!k) r.appendChild(el('p', T.trasig, 'besked')); else {
      r.appendChild(kort(k)); var varit = k.t * 60000 < Date.now() - 216e5, p = el('p', null, 'kvallsknappar'), a = el('a', varit ? med(T.spela, { spar: spar(k.s) }) : T.ja, 'knapp'); a.href = varit ? '/' + k.s : gast(k); p.appendChild(a);
      r.appendChild(el('p', varit ? T.varit : T.janot, 'not')); r.appendChild(p); if (!varit) r.appendChild(kalender(k, false));
    }
    var ny = el('p'), l = el('a', T.ny); l.href = location.pathname; ny.appendChild(l); r.appendChild(ny); l.onclick = function (e) { e.preventDefault(); history.pushState(null, '', location.pathname); visa(); };
  }
  f.addEventListener('submit', function (e) {
    e.preventDefault(); var x = f.elements, d = /^(\d{4})-(\d\d)-(\d\d)$/.exec(x.dag.value), c = /^(\d\d):(\d\d)/.exec(x.tid.value), t = d && c ? Math.round(new Date(+d[1], d[2] - 1, +d[3], +c[1], +c[2]).getTime() / 60000) : 0;
    var fel = !spar(x.spar.value) ? x.spar : !d ? x.dag : !c || t * 60000 < Date.now() ? x.tid : null; [x.spar, x.dag, x.tid].forEach(function (y) { y.removeAttribute('aria-invalid'); }); $('formfel').textContent = fel ? T.fel : '';
    if (fel) { fel.setAttribute('aria-invalid', 'true'); fel.focus(); return; }
    var k = { k: nyKod(), s: x.spar.value, t: t, l: sprak === 'sv' ? 'sv' : 'en', v: ren(x.vem.value, 40), p: ren(x.var.value, 80) }; spara(mina().concat(k)); ritaMina(); klar(k);
  });
  var m = /[?&]spar=([a-z]+)/.exec(location.search); if (m && spar(m[1])) f.elements.spar.value = m[1];
  (function () { var i = new Date(); f.elements.dag.min = i.getFullYear() + '-' + ('0' + (i.getMonth() + 1)).slice(-2) + '-' + ('0' + i.getDate()).slice(-2); })();
  ritaMina(); visa(); window.addEventListener('hashchange', visa); window.addEventListener('popstate', visa);
})();
