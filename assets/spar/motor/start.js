/* Spelmotorn: start. Varje spår har bara en tunn sida med sitt paket (window.SPAR) och den här raden; allt annat hämtas härifrån.
   Den här filen får inte ligga kvar i webbläsaren (se vercel.json). De andra filerna gör det en vecka: HÖJ MOTOR när någon av dem ändras.
   Skripten körs i tur och ordning, och ett som inte kommer fram provas igen upp till fyra gånger. Går det ändå inte säger sidan det.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var MOTOR = 17;
  var P = window.SPAR, ur = P.sprak, andra = P.andra && P.andra.sprak;
  /* Språk: varje spår finns på svenska och engelska (P.andra är det andra språkets paket). Adressen går först (?sprak=en), sedan det man
     valt förut. Annars gäller spårets eget språk, utom i USA där engelska är standard. Tidszonen avgör; inget skickas någonstans. */
  function valt() {
    var q = (/[?&]sprak=(sv|en)\b/.exec(location.search) || [])[1], z = '';
    try { if (q && !P.mobil) localStorage.setItem('sparsprak', q); q = q || (P.mobil ? '' : localStorage.getItem('sparsprak')); z = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    return q || (/^America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Detroit|Boise|Anchorage|Juneau|Sitka|Nome|Yakutat|Metlakatla|Adak|Menominee|Indiana|Indianapolis|Kentucky|Louisville|North_Dakota)|^Pacific\/Honolulu|^US\//.test(z) ? 'en' : ur);
  }
  if (andra && valt() === andra) { Object.keys(P.andra).forEach(function (k) { P[k] = P.andra[k]; }); P.oversatt = true; P.sprakande = ur; } else P.sprakande = andra;
  document.documentElement.lang = P.sprak; document.title = P.namn + (P.mobil ? (P.sprak === 'sv' ? ' · spela' : ' · play') : '');
  var sv = P.sprak === 'sv', A = '/assets/' + P.slug + '/', M = '/assets/spar/motor/', v = '?v=' + P.v, m = '?v=' + MOTOR;
  if (P.tema) document.documentElement.setAttribute('data-tema', P.tema);   // färgerna i tema.css; utan tema gäller ortsspårens skogsgröna
  P.S = function (a, b) { return sv ? a : b; };
  P.rubrik = P.rubrik || (sv ? P.namn.replace(/spåret$/, '<em>spåret</em>') : P.namn.replace(/Trail$/, '<em>Trail</em>'));
  var L = P.mobil
    ? [M + 'sida.js' + m, M + 'las.js' + m, M + 'lag.js' + m, '/assets/julklapp/gemensam.js?v=1', M + 'dela.js' + m, M + 'pass.js' + m, M + 'utmana.js' + m, M + 'mobil.js' + m, M + 'rorelse.js' + m]
    : [M + 'sida.js' + m, M + 'las.js' + m, M + 'lag.js' + m, '/assets/julklapp/qr.js?v=1', '/assets/julklapp/gemensam.js?v=1', A + (P.oversatt ? 'innehall.' + P.sprak + '.js' : 'innehall.js') + v, A + (P.oversatt && P.rost ? 'sek.' + P.sprak + '.js' : 'sek.js') + v, A + 'karta.js' + v, M + 'dela.js' + m, M + 'pass.js' + m, M + 'utmana.js' + m, M + 'ratt.js' + m, M + 'tv.js' + m, '/assets/spar/stod.js?v=4', M + 'rorelse.js' + m];
  L.splice(1, 0, M + 'kvall.js' + m); L.splice(L.length - 1, 0, M + 'efterat.js' + m, M + 'lasmer.js' + m, M + 'ortskamp.js' + m, M + 'bakgrund.js' + m);   // tillägg i egna filer; det sista i listan (rorelse.js) ska ligga sist
  var BARN = ['nackasparet', 'norrmalmssparet', 'sodersparet', 'uppsalasparet', 'vretasparet'], barn = /[?&]barn\b/.test(location.search); try { barn = barn || !/[?&]vanligt\b/.test(location.search) && sessionStorage.getItem('sparbarn') === P.slug; } catch (e) {}   // lätt läge (barn.js)
  if (BARN.indexOf(P.slug) >= 0) { L.splice(1, 0, M + 'barn.js' + m); if (barn && !P.mobil) { P.barn = P.oversatt = true; P.rost = false; L.splice(L.indexOf(M + 'tv.js' + m), 0, '/assets/barn/' + P.slug + '.' + P.sprak + '.js' + m); } }
  function fel() {
    var p = document.createElement('p'), b = document.createElement('button'); p.setAttribute('role', 'alert');
    p.style.cssText = 'position:fixed;left:0;right:0;top:0;z-index:99;margin:0;padding:14px 16px;background:#c9966b;color:#16261f;font:600 17px/1.3 system-ui,sans-serif;text-align:center';
    p.textContent = P.S('Sidan laddades inte helt. ', 'This page did not load completely. '); b.textContent = P.S('Ladda om', 'Reload');
    b.style.cssText = 'font:inherit;padding:6px 14px;margin-left:8px;border-radius:999px;border:0;background:#16261f;color:#efe9da';
    b.onclick = function () { location.reload(); }; p.appendChild(b); document.body.appendChild(p);
  }
  function hamta(gor, adress, klart) {   // lägger in elementet, provar igen om det inte kommer fram
    var forsok = 0;
    (function ladda() {
      var e = gor(adress + (forsok ? '&r=' + forsok : ''));
      e.onload = klart; e.onerror = function () { e.remove(); if (++forsok < 4) setTimeout(ladda, 1200 * forsok); else fel(); };
      document.head.appendChild(e);
    })();
  }
  function skript(u) { var s = document.createElement('script'); s.src = u; return s; }
  function stil(u) { var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = u; return l; }
  L.forEach(function (u) { var l = document.createElement('link'); l.rel = 'preload'; l.as = 'script'; l.href = u; document.head.appendChild(l); });
  hamta(stil, '/assets/julklapp/julklapp.css?v=1', function () { hamta(stil, M + 'tema.css' + m, function () { hamta(stil, M + (P.mobil ? 'mobil.css' : 'tv.css') + m, function () { hamta(stil, M + 'rorelse.css' + m, function () {
    var t = document.createElement('div'), i = 0; t.className = 'laddar'; t.setAttribute('aria-hidden', 'true'); document.body.appendChild(t);   // en tråd medan spelet laddas
    (function nasta() { if (i < L.length) hamta(skript, L[i++], nasta); else t.remove(); })();
  }); }); }); });
})();
