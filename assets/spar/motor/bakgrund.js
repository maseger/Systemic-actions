/* Spelmotorn: bakgrund. I stället för en helt grön platta ligger spårets egen akvarell bakom innehållet: mjuk, beslöjad och svag,
   som en målad fond. Bilden är spårets omslag i /assets/startsidor/<slug>.jpg (görs av scripts/startsidor.py), så ett nytt spår får
   sin bakgrund av sig självt. Startsidan (data-bakgrund="start") växlar långsamt mellan spårens akvareller, och visar ortens när man
   trycker på en punkt på kartan (SparBakgrund.visa i assets/startsidor/pass.js).
   Fonden syns tydligast på öppningssidan, i varje dels öppning och efter slutet, och svagare under själva spelet. Den stängs av i
   högkontrastläget och i utskrift, och står stilla när man har bett om mindre rörelse. Saknas bilden blir ytan grön som förut.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var d = document, eget = d.currentScript, P = window.SPAR, slug = (P && P.slug) || (eget && eget.getAttribute('data-bakgrund')) || '';
  if (!slug || d.querySelector('.bakgrund')) return;
  var start = !P, stilla = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var F = 'var(--forest-rgb,24,50,41)', N = 'var(--night-rgb,15,33,27)';
  var stil = d.createElement('style'), lager = d.createElement('div'), scen = d.getElementById('scen');
  stil.textContent = '.bakgrund{position:fixed;inset:0;width:100%!important;max-width:none!important;margin:0!important;padding:0!important;z-index:1;pointer-events:none;overflow:hidden;opacity:0;transition:opacity 1.6s ease}.bakgrund.pa{opacity:1}.bakgrund.svag{opacity:.55}' +
    '.bakgrund b{position:absolute;inset:-8%;background:center/cover no-repeat;filter:blur(7px) saturate(.9);opacity:0;transition:opacity 2.6s ease;animation:bg-andas 38s ease-in-out infinite alternate}' +
    '.bakgrund b.syns{opacity:.5}.bakgrund b+b{animation-delay:-19s}@keyframes bg-andas{from{transform:scale(1)}to{transform:scale(1.09) translate(-1.5%,1%)}}' +
    /* slöjan: mörkare där texten står, så att bilden mest anas i kanterna */
    '.bakgrund i{position:absolute;inset:0;background:radial-gradient(80% 70% at 50% 46%,rgba(' + F + ',.72),rgba(' + F + ',.38) 68%,rgba(' + N + ',.5)),linear-gradient(180deg,rgba(' + F + ',.2),rgba(' + N + ',.7))}' +
    '.bakgrund.start i{background:linear-gradient(180deg,rgba(' + F + ',.6),rgba(' + N + ',.84))}.bakgrund.start b.syns{opacity:.46}' +
    ':root[data-kontrast] .bakgrund{display:none}@media (prefers-reduced-motion:reduce){.bakgrund b{animation:none;transition:none}.bakgrund{transition:none}}@media print{.bakgrund{display:none}}';
  lager.setAttribute('aria-hidden', 'true'); lager.innerHTML = '<b></b><b></b><i></i>';
  d.head.appendChild(stil); d.body.insertBefore(lager, d.body.firstChild);
  var rutor = lager.querySelectorAll('b'), tur = 0, visad = '';
  function visa(s) {   // tonar över till ett annat spårs akvarell
    if (!s || s === visad) return; var bild = new Image();
    bild.onload = function () { visad = s; tur = 1 - tur; rutor[tur].style.backgroundImage = 'url("' + bild.src + '")'; rutor[tur].classList.add('syns'); rutor[1 - tur].classList.remove('syns'); };
    bild.src = '/assets/startsidor/' + encodeURIComponent(s) + '.jpg?v=b2';
  }
  var FULLT = ['v-val', 'v-text', 'v-tack'];
  function lage() { var fullt = scen ? FULLT.some(function (id) { var e = d.getElementById(id); return e && !e.hidden; }) : start; lager.className = 'bakgrund pa' + (start ? ' start' : '') + (fullt ? '' : ' svag'); }
  if (scen) new MutationObserver(lage).observe(scen, { attributes: true, attributeFilter: ['hidden'], subtree: true, childList: true });
  requestAnimationFrame(lage);
  if (!start) { visa(slug); return; }
  /* Startsidan: spårens akvareller i tur och ordning, en ny var tjugonde sekund */
  var alla = ['vretasparet'], n = 0, klocka = 0;
  try { var t = JSON.parse(d.getElementById('spartext').textContent).spar; if (t && t.length) alla = t.map(function (x) { return x[0]; }); } catch (e) {}
  n = alla.indexOf('vretasparet'); if (n < 0) n = 0; visa(alla[n]);
  function nasta() { if (!d.hidden) { n = (n + 1 + Math.floor(Math.random() * (alla.length - 1))) % alla.length; visa(alla[n]); } }
  function ga() { clearInterval(klocka); if (!stilla && alla.length > 1) klocka = setInterval(nasta, 20000); }
  ga();
  window.SparBakgrund = { visa: function (s) { visa(s); ga(); } };
})();
