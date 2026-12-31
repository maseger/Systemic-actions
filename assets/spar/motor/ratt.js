/* Är svaret rätt? Jämför ett svar med platsens mönster och har överseende med små felstavningar. Används av spelen (tv.js) och av Dagens ledtråd på startsidan.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
window.SparRatt = (function () {
  'use strict';
  function norm(s) { return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }
  function avstand(a, b) {
    var rad = [], i, j, forra, ny;
    for (i = 0; i <= a.length; i++) rad[i] = i;
    for (j = 1; j <= b.length; j++) {
      forra = rad[0]; rad[0] = j;
      for (i = 1; i <= a.length; i++) { ny = Math.min(rad[i] + 1, rad[i - 1] + 1, forra + (a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1)); forra = rad[i]; rad[i] = ny; }
    }
    return rad[a.length];
  }
  function stammer(monster, s) {
    var n = norm(s); if (!n) return false;
    try { if (new RegExp(monster).test(n)) return true; } catch (e) { return false; }
    /* Överseende med felstavning: om mönstret inte träffar får ett vanligt alternativ på minst fem bokstäver avvika från lika många hela ord i svaret med en bokstav (två från nio bokstäver). Första bokstaven måste stämma. */
    var ord = n.split(' ');
    return String(monster).split('|').some(function (alt) {
      var m = alt.replace(/\\b/g, '').trim(); if (!/^[a-z0-9 ]+$/.test(m) || m.length < 5) return false;
      var antal = m.split(' ').length, k = m.length >= 9 ? 2 : 1, i, j, bit;
      for (i = 0; i + antal <= ord.length; i++) { bit = ord.slice(i, i + antal).join(' '); if (bit.charAt(0) !== m.charAt(0)) continue; if (avstand(m, bit) <= k) return true; if (antal === 1) for (j = m.length - k; j <= m.length + k; j++) if (avstand(m, bit.slice(0, j)) <= k) return true; }   // mönstret kan vara en ordstam
      return false;
    });
  }
  return { stammer: stammer };
})();
