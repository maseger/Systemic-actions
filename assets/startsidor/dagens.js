/* Dagens ledtråd: en plats om dagen ur något av spåren. Fem ledtrådar, från tio poäng ner till två, ett svar per ledtråd.
   Vilken plats det blir räknas ut ur datumet, så alla får samma. Resultatet och sviten finns bara i webbläsaren.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var ruta = document.getElementById('dagensruta'), D = JSON.parse(document.getElementById('spartext').textContent), T = D.dagens; if (!ruta || !T || !window.SparRatt) return;
  var sv = document.documentElement.lang === 'sv';   // på alla andra språk visas de engelska ledtrådarna
  var NYCKEL = 'spardagens', N = [10, 8, 6, 4, 2], nu = new Date(), prov = /[?&]dag=(\d{8})/.exec(location.search);
  function dag(d) { return '' + d.getFullYear() + ('0' + (d.getMonth() + 1)).slice(-2) + ('0' + d.getDate()).slice(-2); }
  var idag = prov ? prov[1] : dag(nu), igar = dag(new Date(+idag.slice(0, 4), idag.slice(4, 6) - 1, idag.slice(6) - 1));
  function hash(s) { var h = 2166136261; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } h ^= h >>> 13; h = Math.imul(h, 1540483477); h ^= h >>> 15; return h >>> 0; }
  function hogst(d, spar) {   // högst tal vinner: ett nytt spår rubbar sällan dagens val
    var b = -1, v = null; D.spar.forEach(function (x) { for (var i = 0; i < 10; i++) { if (spar[x[0] + i]) continue; var h = hash(d + x[0] + i); if (h > b) { b = h; v = { slug: x[0], pfx: x[1], v: x[2], namn: x[3], i: i }; } } }); return v;
  }
  var nyss = {}; for (var j = 30; j > 0; j--) { var f = hogst(dag(new Date(+idag.slice(0, 4), idag.slice(4, 6) - 1, idag.slice(6) - j)), {}); nyss[f.slug + f.i] = 1; }   // inte samma plats två gånger på en månad
  var val = hogst(idag, nyss);
  var m = {}; try { m = JSON.parse(localStorage.getItem(NYCKEL) || '{}') || {}; } catch (e) {}
  if (m.dag !== idag) m = { dag: idag, steg: 0, klar: false, p: 0, svit: m.klar && m.dag === igar ? m.svit || 0 : 0 };
  function spara() { try { localStorage.setItem(NYCKEL, JSON.stringify(m)); } catch (e) {} }
  function el(t, x, c) { var e = document.createElement(t); if (x != null) e.textContent = x; if (c) e.className = c; return e; }
  function rita(P, fokus, fel) {
    ruta.textContent = ''; var ol = el('ol', null, 'dagsteg');
    N.slice(0, m.klar ? 5 : m.steg + 1).forEach(function (n, i) { var li = el('li', null, i === m.steg && !m.klar ? 'nu' : ''); li.appendChild(el('b', n)); var t = el('span', P.steg[n]); t.lang = sv ? 'sv' : 'en'; t.dir = 'ltr'; li.appendChild(t); ol.appendChild(li); });
    if (!m.klar) {
      ruta.appendChild(ol); var f = el('form', null, 'onskan'), et = el('label', T.fraga), inp = el('input'), rad = el('div', null, 'onskerad'), kn = el('button', T.svara, 'knapp'), vid = el('button', m.steg < 4 ? T.nasta : T.visa, 'lankknapp'), b = el('p', fel || '', 'besked');
      inp.id = 'dagsvar'; et.htmlFor = 'dagsvar'; inp.maxLength = 80; inp.autocomplete = 'off'; inp.dir = 'ltr'; kn.type = 'submit'; vid.type = 'button'; b.setAttribute('role', 'status');
      rad.appendChild(inp); rad.appendChild(kn); f.appendChild(et); f.appendChild(rad); f.appendChild(vid); ruta.appendChild(f); ruta.appendChild(b);
      var fram = function (t) { if (m.steg < 4) m.steg++; else { m.klar = true; m.p = 0; m.svit = 0; } spara(); rita(P, true, t); };
      vid.onclick = function () { fram(''); };
      f.onsubmit = function (e) { e.preventDefault(); var s = inp.value.trim(); if (!s) { inp.focus(); return; }
        if (SparRatt.stammer(P.ratt, s)) { m.klar = true; m.p = N[m.steg]; m.svit++; spara(); rita(P, true); } else fram(T.fel.replace('{s}', function () { return s; })); };
      if (fokus) inp.focus({ preventScroll: true }); return;
    }
    var k = el('div', null, 'dagklar'), img = el('img'), h = el('h3', P.plats), tx = el('div'), a = el('a', T.resa.replace('{spar}', val.namn), 'knapp'), dela = el('button', T.dela, 'lankknapp'), bs = el('p', '', 'besked');
    img.src = '/assets/' + val.slug + '/bild/' + P.id + '-a.jpg?v=' + val.v; img.alt = ''; img.width = 1600; img.height = 900; h.lang = sv ? 'sv' : 'en'; h.tabIndex = -1; a.href = '/' + val.slug + (sv ? '' : '?sprak=en'); dela.type = 'button'; bs.setAttribute('role', 'status');
    tx.appendChild(h); tx.appendChild(el('p', (m.p ? T.ratt.replace('{p}', m.p) : T.miss) + (m.svit > 1 ? ' ' + T.svit.replace('{n}', m.svit) : '') + ' ' + T.imorgon)); tx.appendChild(a); tx.appendChild(dela); tx.appendChild(bs); k.appendChild(img); k.appendChild(tx); ruta.appendChild(k); ruta.appendChild(ol);
    dela.onclick = function () {
      var t = T.delatext.replace('{p}', m.p), u = 'https://sverigesparet.com' + location.pathname.replace('/sverigesparet', '').replace(/\/$/, '') + '#dagens';
      if (navigator.share) { navigator.share({ text: t, url: u }).catch(function () {}); return; }
      var klar = function () { bs.textContent = T.kopierad; }; if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t + ' ' + u).then(klar, function () { bs.textContent = t + ' ' + u; }); else bs.textContent = t + ' ' + u;
    };
    if (fokus) h.focus({ preventScroll: true });
  }
  var s = document.createElement('script'); s.src = '/assets/' + val.slug + (sv ? '/innehall.js?v=' : '/innehall.en.js?v=') + val.v;
  s.onload = function () { var P = (window[val.pfx + '_DELAR'] || [])[val.i]; if (!P) return; document.getElementById('dagens').hidden = false; rita(P); if (location.hash === '#dagens') document.getElementById('dagens').scrollIntoView(); };
  document.head.appendChild(s);
})();
