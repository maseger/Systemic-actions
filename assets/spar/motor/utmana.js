/* Utmana en vän: en länk med ditt namn och din poäng. Den som öppnar länken ser vad som ska slås, och efter resan om det gick.
   Uppgifterna står efter # i länken och skickas aldrig till servern. Den som får länken kan ändra i den: det är en lek, ingen tävling med kontroll.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
window.SparUtmana = (function () {
  'use strict';
  var P = window.SPAR, S = P.S, NYCKEL = 'sparutmaning-' + P.slug, u = null;
  function tolka(t) { var m = /^(\d{1,3})\.(.+)$/.exec(t || ''); if (!m || +m[1] > 200) return null; var n = m[2].replace(/\s+/g, ' ').trim().slice(0, 24); return n ? { p: +m[1], namn: n } : null; }
  try {
    var h = location.hash;
    if (h.indexOf('#utmaning=') === 0) { h = decodeURIComponent(h.slice(10)); if (tolka(h)) sessionStorage.setItem(NYCKEL, h); history.replaceState(null, '', location.pathname + location.search); }
    u = tolka(sessionStorage.getItem(NYCKEL)) || tolka(h);
  } catch (e) {}
  var val = document.querySelector('#v-val .val');
  if (u && val) { var r = document.createElement('p'); r.className = 'utmaning'; r.textContent = u.namn + S(' utmanar dig: ', ' challenges you: ') + u.p + S(' poäng. Kan du slå det?', ' points. Can you beat it?'); val.parentNode.insertBefore(r, val); }
  function visa(ruta, namn, poang) {
    var d = document.getElementById('utmana'); if (!d) { d = document.createElement('div'); d.id = 'utmana'; d.className = 'utmana'; ruta.parentNode.insertBefore(d, ruta.nextSibling); }
    d.textContent = ''; d.hidden = false;
    if (u) { var svar = document.createElement('p'), diff = poang - u.p; svar.className = 'utmaning';
      svar.textContent = diff > 0 ? S('Du slog ', 'You beat ') + u.namn + S(' med ', ' by ') + diff + S(' poäng!', ' points!') : diff === 0 ? S('Oavgjort mot ', 'A tie with ') + u.namn + '!' : u.namn + S(' vann med ', ' won by ') + -diff + S(' poäng. Ta revansch på en annan ort?', ' points. Rematch on another trail?'); d.appendChild(svar); }
    var k = document.createElement('button'), b = document.createElement('p'), lank = 'https://systemicactions.com/' + P.slug + (P.oversatt ? '?sprak=' + P.sprak : '') + '#utmaning=' + encodeURIComponent(poang + '.' + namn);
    var text = S('Jag fick ', 'I scored ') + poang + S(' poäng på ', ' points on ') + P.namn + S('. Kan du slå det?', '. Can you beat it?');
    k.type = 'button'; k.className = 'knapp delaknapp'; k.textContent = S('Utmana en vän', 'Challenge a friend'); b.className = 'delanot'; b.setAttribute('role', 'status');
    function klar() { b.textContent = S('Länken är kopierad. Klistra in den i ett meddelande till din vän.', 'The link is copied. Paste it into a message to your friend.'); }
    function reserv() { var t = document.createElement('textarea'), ok = false; t.value = text + ' ' + lank; t.setAttribute('readonly', ''); t.style.cssText = 'position:fixed;opacity:0'; document.body.appendChild(t); t.select(); try { ok = document.execCommand('copy'); } catch (e) {} t.remove(); if (ok) klar(); else b.textContent = lank; }
    k.onclick = function () {
      if (navigator.share) { navigator.share({ title: P.namn, text: text, url: lank }).catch(function () {}); return; }
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text + ' ' + lank).then(klar, reserv); else reserv();
    };
    d.appendChild(k); d.appendChild(b);
  }
  return { visa: visa };
})();
