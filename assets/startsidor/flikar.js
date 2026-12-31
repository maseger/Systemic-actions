/* Startsidan: de fyra flikarna i toppraden (Spela, Kartan, Passet, Sällskap) visar var sin del av sidan, så att den blir kort.
   Varje del har data-grupp (scripts/startsidor.py); <main data-vy> säger vilken som visas (start.css). Nyhetsbrev, kö och önskningar
   hör till gruppen "mer" och nås från sidfoten. En länk till något på sidan (#pass, #tips, #kvall=…, #karta-stockholm) öppnar rätt flik först.
   Den här filen ska ligga först bland sidans skript, så att delen syns innan de andra läser adressen. Utan skript visas hela sidan.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var d = document, main = d.querySelector('main[data-vy]'); if (!main) return;
  var flikar = Array.prototype.slice.call(d.querySelectorAll('[data-flik]'));
  function vyFor(id) { var e = id && d.getElementById(id), g = e && e.closest('[data-grupp]'); return g ? g.getAttribute('data-grupp').split(' ')[0] : ''; }
  function visa(vy) {
    main.setAttribute('data-vy', vy);
    flikar.forEach(function (a) { if (a.getAttribute('data-flik') === vy) { a.setAttribute('aria-current', 'true'); var r = a.parentNode; if (r && r.scrollWidth > r.clientWidth) r.scrollLeft = a.offsetLeft - r.offsetLeft - 12; } else a.removeAttribute('aria-current'); });
  }
  function ga(rulla) {
    var id = ''; try { id = decodeURIComponent(location.hash.slice(1)).split('=')[0]; } catch (e) {}
    var vy = vyFor(id); if (!vy) { if (!id) visa('spela'); return; }
    visa(vy); if (!rulla) return;
    var mal = d.getElementById(id), lugnt = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (id === 'spela') window.scrollTo(0, 0); else if (mal) mal.scrollIntoView({ block: 'start', behavior: lugnt ? 'auto' : 'smooth' });
  }
  main.classList.add('flikar-pa'); ga(false);
  if (location.hash.length > 1) requestAnimationFrame(function () { ga(true); });   // webbläsaren kunde inte rulla till en del som var dold
  window.addEventListener('hashchange', function () { ga(true); });
  d.addEventListener('click', function (e) {   // samma länk en gång till ändrar inte adressen, men ska ändå leda dit
    var a = e.target.closest && e.target.closest('a[href^="#"]'); if (a && a.getAttribute('href') === location.hash) ga(true);
    var m = e.target.closest && e.target.closest('.sprakmeny'); d.querySelectorAll('.sprakmeny[open]').forEach(function (x) { if (x !== m) x.removeAttribute('open'); });
  });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape') d.querySelectorAll('.sprakmeny[open]').forEach(function (x) { x.removeAttribute('open'); }); });
})();
