/* Efter resan: en gemensam plats under delningen för det som visas när slutställningen är framme (Ort mot ort med flera).
   pass.js säger till med händelsen sparslut { slug, p }; p är null på en tv, där ingen enskild spelare har poängen.
   Varje del anmäler sig med SparEfterat.del(id, funktion(ruta, slutet)). Direction, Ideas, text and design by MS, editing and generation by AI. */
window.SparEfterat = (function () {
  'use strict';
  var delar = [], yta = null, skript = document.currentScript, v = (/\?v=.*/.exec(skript && skript.src || '') || [''])[0];
  var css = document.createElement('link'); css.rel = 'stylesheet'; css.href = '/assets/spar/motor/efterat.css' + v; document.head.appendChild(css);
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }
  function plats() {
    if (yta) return yta; var dela = document.getElementById('dela'); yta = el('div', null, 'efterat');
    var sist = ['utmana', 'passrad'].map(function (i) { return document.getElementById(i); }).filter(Boolean).sort(function (a, b) { return a.compareDocumentPosition(b) & 4 ? 1 : -1; })[0] || dela;
    sist.parentNode.insertBefore(yta, sist.nextSibling);
    if (window.MutationObserver) new MutationObserver(function () { yta.hidden = dela.hidden; }).observe(dela, { attributes: true, attributeFilter: ['hidden'] });   // ett nytt spel med samma mobil
    return yta;
  }
  document.addEventListener('sparslut', function (e) {
    var y = plats(); y.hidden = false;
    delar.forEach(function (d) {
      var r = document.getElementById(d.id); if (!r) { r = el('section', null, 'efterdel'); r.id = d.id; y.appendChild(r); }
      r.textContent = ''; try { d.visa(r, e.detail); } catch (x) { r.textContent = ''; }
      r.hidden = !r.firstChild;
    });
  });
  return { del: function (id, visa) { delar.push({ id: id, visa: visa }); }, el: el };
})();
