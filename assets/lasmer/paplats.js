/* På plats: den som står vid platsen får en bonusfråga, och rätt svar ger en guldstämpel i resepasset. Platstjänsten används bara när man trycker,
   avståndet räknas ut i telefonen och läget varken sparas eller skickas. Guldstämplarna finns i webbläsaren (localStorage sparguld).
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var D = JSON.parse(document.getElementById('paplats').textContent), sv = document.documentElement.lang === 'sv', S = function (a, b) { return sv ? a : b; }, guld = {};
  try { guld = JSON.parse(localStorage.getItem('sparguld') || '{}') || {}; } catch (e) {}
  function el(t, x, c) { var e = document.createElement(t); if (x != null) e.textContent = x; if (c) e.className = c; return e; }
  function idag() { var d = new Date(); return '' + d.getFullYear() + ('0' + (d.getMonth() + 1)).slice(-2) + ('0' + d.getDate()).slice(-2); }
  function avstand(a, b, c, d) { var r = Math.PI / 180, x = (d - b) * r * Math.cos((a + c) / 2 * r), y = (c - a) * r; return Math.sqrt(x * x + y * y) * 6371000; }
  function langt(m) { return m < 1000 ? Math.round(m / 50) * 50 + ' m' : (m / 1000).toLocaleString(S('sv', 'en'), { maximumFractionDigits: m < 1e4 ? 1 : 0 }) + ' km'; }
  function antal() { return Object.keys(guld[D.slug] || {}).length; }
  function har(id) { return (guld[D.slug] || {})[id]; }
  var rad = document.getElementById('guldrad');
  function summera() {
    rad.textContent = ''; var n = antal(); rad.hidden = !n; if (!n) return; rad.appendChild(document.createTextNode('★ ' + S('Guldstämplar: ', 'Gold stamps: ') + n + S(' av 10. ', ' of 10. ')));
    var a = el('a', S('Visa passet', 'Show the passport')); a.href = SparPass.lank().replace('https://sverigesparet.com/', /(^|\.)sverigesparet\.com$/.test(location.hostname) ? S('/', '/en') : S('https://sverigesparet.com/', 'https://sverigesparet.com/en')); rad.appendChild(a);
  }
  [].forEach.call(document.querySelectorAll('[data-paplats]'), function (ruta) {
    var id = ruta.dataset.paplats, p = D.platser[id], b = el('p', '', 'besked'), k = el('button', S('Jag är på plats', 'I am here'), 'knapp'); if (!p) return; b.setAttribute('role', 'status'); k.type = 'button';
    function klar() { ruta.textContent = ''; ruta.classList.add('guld'); ruta.appendChild(el('p', '★ ' + S('Guldstämpel. Du har varit här.', 'Gold stamp. You have been here.'))); }
    if (har(id)) { klar(); return; }
    ruta.appendChild(k); ruta.appendChild(b);
    function fraga() {
      k.remove(); b.textContent = ''; var f = el('form', null, 'onskan'), l = el('label', S('Bonusfråga: ', 'Bonus question: ') + p.q), i = el('input'), r = el('div', null, 'onskerad'), s = el('button', S('Svara', 'Answer'), 'knapp');
      i.id = 'svar-' + id; l.htmlFor = i.id; i.maxLength = 80; i.autocomplete = 'off'; s.type = 'submit'; r.appendChild(i); r.appendChild(s); f.appendChild(l); f.appendChild(r); ruta.insertBefore(f, b); i.focus();
      f.addEventListener('submit', function (e) {
        e.preventDefault(); if (!i.value.trim()) { i.focus(); return; }
        if (!SparRatt.stammer(p.ratt, i.value)) { b.textContent = S('Inte riktigt. Titta dig omkring och prova igen.', 'Not quite. Look around and try again.'); i.select(); return; }
        try { guld = JSON.parse(localStorage.getItem('sparguld') || '{}') || {}; } catch (x) {} (guld[D.slug] = guld[D.slug] || {})[id] = idag(); try { localStorage.setItem('sparguld', JSON.stringify(guld)); } catch (x) {}
        klar(); ruta.firstChild.textContent += S(' Rätt svar: ', ' Correct answer: ') + p.svar + '.'; ruta.firstChild.tabIndex = -1; ruta.firstChild.focus(); summera();
      });
    }
    k.addEventListener('click', function () {
      if (!navigator.geolocation) { b.textContent = S('Den här webbläsaren kan inte se var du är.', 'This browser cannot tell where you are.'); return; }
      k.disabled = true; b.textContent = S('Letar efter var du är …', 'Finding out where you are …');
      navigator.geolocation.getCurrentPosition(function (g) {
        k.disabled = false; var m = avstand(g.coords.latitude, g.coords.longitude, p.lat, p.lon), slack = Math.min(g.coords.accuracy || 0, 250);
        if (m - slack <= p.r) fraga(); else b.textContent = S('Du är ungefär ', 'You are about ') + langt(m) + S(' härifrån. Tryck igen när du är framme.', ' from here. Press again when you have arrived.');
      }, function (x) { k.disabled = false; b.textContent = x.code === 1 ? S('Platstjänsten är avstängd för den här sidan. Tillåt den i webbläsarens inställningar och försök igen.', 'Location is turned off for this page. Allow it in your browser settings and try again.') : S('Det gick inte att se var du är. Gå ut under öppen himmel och försök igen.', 'Your location could not be found. Go out under the open sky and try again.'); }, { enableHighAccuracy: true, timeout: 20000, maximumAge: 0 });
    });
  });
  summera();
})();
