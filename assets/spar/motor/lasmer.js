/* Läs mer efteråt: länken till berättelserna, källorna, kartan och besökstipsen när resan är slut. Sidorna skrivs av scripts/lasmer.py.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var P = window.SPAR, S = P.S, E = window.SparEfterat, FINNS = ['nackasparet', 'norrmalmssparet', 'sodersparet', 'uppsalasparet', 'vretasparet']; if (!E || FINNS.indexOf(P.slug) < 0) return;
  E.del('lasmer', function (ruta) {
    var p = E.el('p', S('Berättelserna bakom de tio platserna, med källor, karta och tips för den som vill dit. ', 'The stories behind the ten places, with sources, a map and tips for those who want to go. ')), a = E.el('a', S('Läs mer om platserna', 'Read more about the places'));
    a.href = '/' + P.slug + S('/las-mer', '/read-more'); a.target = '_blank'; a.rel = 'noopener'; p.appendChild(a); ruta.appendChild(E.el('h2', S('Läs mer efteråt', 'Read more afterwards'))); ruta.appendChild(p);
  });
})();
