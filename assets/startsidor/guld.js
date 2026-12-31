/* Guldstämplar i resepasset: visar hur många av ett spårs platser man har besökt på riktigt (assets/lasmer/paplats.js). Finns i webbläsaren (sparguld).
   Länken till passet bär dem som g.<spår>.<plats>.<dag> bredvid de vanliga stämplarna. Laddas före pass.js, som tömmer adressen.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var ark = document.getElementById('stamplar'); if (!ark) return; var T = JSON.parse(document.getElementById('spartext').textContent).guld;
  function las() { try { return JSON.parse(localStorage.getItem('sparguld') || '{}') || {}; } catch (e) { return {}; } }
  function hamta() {
    var h = location.hash, g, n = 0; if (h.indexOf('#pass=') !== 0) return; g = las();
    try { h = decodeURIComponent(h.slice(6)); } catch (e) { return; }
    h.split('~').slice(0, 800).forEach(function (r) { var d = r.split('.'); if (d.length !== 4 || d[0] !== 'g' || !/^[a-z0-9-]{3,40}$/.test(d[1]) || !/^[a-z0-9]{3,40}$/.test(d[2]) || !/^20\d{6}$/.test(d[3])) return; var s = Object.prototype.hasOwnProperty.call(g, d[1]) ? g[d[1]] : (g[d[1]] = {}); if (!s[d[2]] || d[3] < s[d[2]]) { s[d[2]] = d[3]; n++; } });
    if (n) try { localStorage.setItem('sparguld', JSON.stringify(g)); } catch (e) {}
  }
  function rita() {
    var g = las(); [].forEach.call(ark.querySelectorAll('li'), function (li) {
      var n = Object.keys(g[li.dataset.spar] || {}).length, m = li.querySelector('.guldantal'); li.classList.toggle('guldstampel', n > 0); if (!n) { if (m) m.remove(); return; }
      if (!m) { m = document.createElement('small'); m.className = 'guldantal'; li.querySelector('a').appendChild(m); } m.textContent = '★ ' + T.replace('{n}', n);
    });
  }
  hamta(); window.addEventListener('hashchange', function () { hamta(); rita(); }); document.addEventListener('sparpass', rita);
})();
