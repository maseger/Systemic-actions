/* Quizkväll: kvällen är bestämd i förväg på startsidan (assets/startsidor/kvall.js), och spelkoden står i inbjudan.
   Värdens länk har #kvall=KOD.TID: då får spelet den koden, så att de som redan har tackat ja står i lobbyn. TID är minuter sedan 1970.
   Gästens länk har &tid=TID: före start står det på mobilen när spelet börjar. Laddas före tv.js och mobil.js.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var P = window.SPAR, S = P.S;
  function nar(t) { try { return new Date(t * 60000).toLocaleString(S('sv-SE', 'en-GB'), { weekday: 'long', day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' }); } catch (e) { return ''; } }
  function rad(text, fore) { var p = document.createElement('p'); p.className = 'utmaning kvallsrad'; p.setAttribute('role', 'status'); p.textContent = text; fore.parentNode.insertBefore(p, fore); return p; }
  if (P.mobil) {
    var t = +(/[?&]tid=(\d{8})\b/.exec(location.search) || [])[1], forst = document.getElementById('v-namn'); if (!t || !forst || t * 60000 - Date.now() < 600000) return;
    var p = rad(S('Spelet börjar ', 'The game starts ') + nar(t) + S('. Skriv ditt namn redan nu och öppna samma länk då.', '. Type your name now and open the same link then.'), forst);
    var v = setInterval(function () { if (t * 60000 - Date.now() < 600000) { p.remove(); clearInterval(v); } }, 30000);
    return;
  }
  var m = /^#kvall=([A-Z]{6})\.(\d{8})$/.exec(location.hash); if (!m) return;
  try {
    var LS = P.slug + '-tv', mem = JSON.parse(localStorage.getItem(LS) || '{}') || {};
    if (mem.kod !== m[1]) localStorage.setItem(LS, JSON.stringify({ kod: m[1], spel: Date.now(), del: 0, klar: 0, spelare: {}, solo: false, fart: mem.fart || 0, bonus: false }));   // annars är det samma kväll som laddas om
  } catch (e) {}
  history.replaceState(null, '', location.pathname + location.search);
  var val = document.querySelector('#v-val .val');
  if (val) rad(S('Quizkväll ', 'Quiz night ') + nar(+m[2]) + S('. Välj sällskap på mobilen eller på tv. De som har tackat ja står i lobbyn.', '. Choose a group on phones or on a TV. Those who have said yes are in the lobby.'), val);
})();
