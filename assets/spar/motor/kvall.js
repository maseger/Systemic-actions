/* Quizkväll: värdens länk från inbjudan (startsidan, assets/startsidor/kvall.js) har spelkoden efter #vard=. Skärmen tar över den koden,
   så att gästerna som har fått länken i förväg kommer in i samma spel. Laddas före tv.js, som läser spelet ur webbläsaren.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var P = window.SPAR, S = P.S, NYCKEL = P.slug + '-tv', m = /^#vard=([A-Z0-9]{4,8})$/.exec(location.hash); if (P.mobil || !m) return;
  var kod = m[1], mem = {}, val = document.querySelector('#v-val .val');
  try { mem = JSON.parse(localStorage.getItem(NYCKEL) || '{}') || {}; } catch (e) {}
  if (mem.kod !== kod) {
    if (mem.del >= 1 && mem.del <= 10 && !window.confirm(S('Du har en påbörjad resa här. Ska quizkvällen ta dess plats?', 'You have a journey in progress here. Should the quiz night take its place?'))) { history.replaceState(null, '', location.pathname + location.search); return; }
    try { localStorage.setItem(NYCKEL, JSON.stringify({ kod: kod, spel: Date.now(), del: 0, klar: 0, spelare: {}, solo: false, fart: mem.fart || 0, bonus: false })); } catch (e) {}
  }
  history.replaceState(null, '', location.pathname + location.search);
  if (val) { var p = document.createElement('p'); p.className = 'utmaning'; p.textContent = S('Quizkväll! Välj ett av sällskapen här nedanför, så kommer de som har fått din inbjudan in i spelet.', 'Quiz night! Choose one of the groups below, and everyone with your invitation joins the game.'); val.parentNode.insertBefore(p, val); }
})();
