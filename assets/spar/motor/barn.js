/* Lätt läge för barn (?barn): enklare ledtrådar och frågor med tre val att trycka på. Samma platser, bilder och karta som i det vanliga spelet.
   Frågorna ligger i assets/barn/<slug>.<språk>.js, som laddas strax före tv.js och kallar på SparBarn.byt. Läses upp av webbläsarens röst.
   Ett påbörjat vanligt spel läggs åt sidan medan lätt läge är på, och tvärtom. Poängen räknas inte i Ort mot ort eller Utmana en vän.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
window.SparBarn = (function () {
  'use strict';
  var P = window.SPAR, S = P.S, $ = function (id) { return document.getElementById(id); };
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }
  function valen(q) { var m = /\?\s*\(([^()]+)\)\s*$/.exec(q || ''); if (!m) return []; var v = m[1].split(/, | eller | or /); return v.length === 3 ? v : []; }
  function knappar(v, valj) {
    var r = el('span', null, 'barnval'); r.setAttribute('role', 'group'); r.setAttribute('aria-label', S('Välj svar', 'Choose an answer'));
    v.forEach(function (t) { var b = el('button', t.charAt(0).toUpperCase() + t.slice(1)); b.type = 'button'; b.setAttribute('aria-pressed', 'false'); b.addEventListener('click', function () { [].forEach.call(r.children, function (x) { x.setAttribute('aria-pressed', String(x === b)); }); valj(b.textContent); }); r.appendChild(b); });
    return r;
  }
  function vakta(nod, f) { if (nod && window.MutationObserver) new MutationObserver(f).observe(nod, { childList: true, characterData: true, subtree: true }); }

  if (P.mobil) {   // gästens mobil: valen står i frågan, så de går att göra till knappar
    [['qa', 'ta'], ['qb', 'tb'], ['qc', 'tc']].forEach(function (x) {
      var q = $(x[0]), i = $(x[1]), senast = ''; if (!q || !i) return;
      vakta(q, function () { if (q.textContent === senast) return; senast = q.textContent; var g = i.nextElementSibling; if (g && g.className === 'barnval') g.remove(); var v = valen(senast); if (v.length) i.parentNode.insertBefore(knappar(v, function (t) { if (!i.disabled) i.value = t; }), i.nextSibling); });
    });
    return { byt: function () {} };
  }

  /* Byt sparat spel när läget byts */
  var TV = P.slug + '-tv', LAGE = P.slug + '-lage', nu = P.barn ? 'barn' : 'vanligt';
  try {
    if (P.barn) sessionStorage.setItem('sparbarn', P.slug); else if (sessionStorage.getItem('sparbarn') === P.slug) sessionStorage.removeItem('sparbarn');
    var forr = localStorage.getItem(LAGE) || 'vanligt';
    if (forr !== nu) {
      var t = localStorage.getItem(TV), n = localStorage.getItem(TV + '-' + nu); if (t) localStorage.setItem(TV + '-' + forr, t); localStorage.setItem(LAGE, nu);
      if (n) localStorage.setItem(TV, n); else localStorage.removeItem(TV);
    }
    if (P.barn && !localStorage.getItem(TV)) localStorage.setItem(TV, '{"fart":2}');   // lugnaste tempot från början; tv.js skapar resten
  } catch (e) {}

  var val = document.querySelector('#v-val .val'), sp = '?sprak=' + P.sprak;
  if (val) {
    var p = el('p', null, P.barn ? 'utmaning' : 'barnrad'), a = el('a', P.barn ? S('Byt till vanligt läge', 'Switch to the normal game') : S('Lätt läge för barn', 'Easy mode for children'));
    a.href = location.pathname + sp + (P.barn ? '&vanligt' : '&barn');
    if (P.barn) { p.appendChild(document.createTextNode(S('Lätt läge är på: enklare ledtrådar och svar att välja på. ', 'Easy mode is on: simpler clues and answers to choose from. '))); p.appendChild(a); val.parentNode.insertBefore(p, val); }
    else { p.appendChild(a); p.appendChild(document.createTextNode(S(': enklare ledtrådar och svar att välja på.', ': simpler clues and answers to choose from.'))); val.parentNode.insertBefore(p, val.nextSibling); }
  }

  function byt(data) {
    var D = window[P.pfx + '_DELAR']; window[P.pfx + '_BONUS'] = [];
    D.forEach(function (d) { var b = data[d.id]; if (b) { d.steg = b.steg; d.fragor = b.fragor; } });
    P.bonus = ''; P.tal = { intro: S('Välkomna! Nu ska vi ut och resa till tio platser. Lyssna på ledtrådarna och gissa vart vi är på väg. Sedan kommer tre lätta frågor. Det gör ingenting om det blir fel. Häng med!', 'Welcome! We are going on a journey to ten places. Listen to the clues and guess where we are going. Then come three easy questions. It does not matter if you get one wrong. Come along!'),
      slut: S('Nu är resan slut. Bra jobbat, allihop!', 'The journey is over. Well done, everyone!') };
    if (window.SparPass) { var visa = SparPass.visa; SparPass.visa = function (r, s) { visa(r, s, null); }; }   // stämpel, men utan poäng
    if (window.SparUtmana) SparUtmana.visa = function () {};
    /* Tre platser att välja på. Samma tre under hela platsfrågan. */
    var form = $('soloplats'), svar = $('solosvar'), resa = $('resa'), senast = '';
    vakta(resa, function () {
      var m = /(\d+)/.exec(resa.textContent), i = m ? +m[1] - 1 : -1, nyckel = resa.textContent; if (nyckel === senast) return; senast = nyckel;
      var g = form.querySelector('.barnval'); if (g) g.remove(); if (i < 0 || i > 9 || !/\?$/.test(nyckel)) return;
      var v = [D[i].plats, D[(i + 3) % 10].plats, D[(i + 7) % 10].plats], k = (i * 7 + 1) % 3; v = v.slice(k).concat(v.slice(0, k));
      form.insertBefore(knappar(v, function (t) { if (svar.disabled) return; svar.value = t; if (form.requestSubmit) form.requestSubmit(); else form.querySelector('button.knapp').click(); }), form.querySelector('label').nextSibling);
    });
    vakta($('trefragor'), function () {
      [].forEach.call(document.querySelectorAll('#trefragor li'), function (li) {
        var inp = li.querySelector('input'), sp = li.querySelector('span'); if (!inp || li.querySelector('.barnval')) return; var v = valen(sp.firstChild && sp.firstChild.nodeValue); if (!v.length) return;
        sp.firstChild.nodeValue = sp.firstChild.nodeValue.replace(/\s*\([^()]*\)\s*$/, ''); inp.classList.add('barninput'); sp.appendChild(knappar(v, function (t) { if (!inp.disabled) inp.value = t; }));
      });
    });
  }
  return { byt: byt };
})();
