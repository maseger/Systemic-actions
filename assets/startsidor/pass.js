/* Sverigekartan och resepasset på startsidan. Stämplarna finns i webbläsaren (SparPass i assets/spar/motor/pass.js).
   En länk med #pass=… lägger ihop sina stämplar med dem som redan finns här. Utan skript är punkterna vanliga länkar till spåren.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var T = JSON.parse(document.getElementById('spartext').textContent).pass, ark = document.getElementById('stamplar'), P = window.SparPass; if (!ark || !P) return;
  var antal = document.getElementById('passantal'), besked = document.getElementById('passbesked'), kort = document.getElementById('kartkort'), sprak = document.documentElement.lang;
  function alla(q, r) { return Array.prototype.slice.call((r || document).querySelectorAll(q)); }
  function datum(d) { try { return new Date(+d.slice(0, 4), d.slice(4, 6) - 1, +d.slice(6)).toLocaleDateString(sprak === 'ar' ? 'ar-u-nu-latn' : sprak, { day: 'numeric', month: 'short', year: 'numeric' }); } catch (e) { return d; } }
  function rita() {
    var s = P.las(), n = 0, li = alla('li', ark);
    li.forEach(function (x) {
      var m = s[x.dataset.spar], t = x.querySelector('small'); x.classList.toggle('har', !!m); if (!m) return; n++;
      t.textContent = (m.p === null ? '' : m.p + ' ' + T.p + ' · ') + datum(m.d);
    });
    alla('[data-punkt]').forEach(function (a) { var m = s[a.dataset.punkt]; a.classList.toggle('har', !!m); a.setAttribute('aria-label', a.dataset.ort + (m ? ', ' + T.spelad : '')); });
    antal.textContent = T.antal.replace('{n}', n).replace('{m}', li.length); document.getElementById('passflytt').hidden = !n;
    document.dispatchEvent(new CustomEvent('sparpass'));   // diplomen räknas om (diplom.js)
  }
  function hamta() {
    var h = location.hash; if (h.indexOf('#pass=') !== 0) return;
    var ny = P.lagg(P.tolka(decodeURIComponent(h.slice(6)))); history.replaceState(null, '', location.pathname + location.search + '#pass');
    rita(); besked.textContent = ny ? T.inne.replace('{n}', ny) : ''; document.getElementById('pass').scrollIntoView();
  }
  alla('[data-punkt]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (e.ctrlKey || e.metaKey || e.shiftKey || !kort) return; e.preventDefault();
      alla('[data-punkt][aria-current]').forEach(function (x) { x.removeAttribute('aria-current'); }); a.setAttribute('aria-current', 'true');
      var u = document.querySelector('.spar a[href="/' + a.dataset.punkt + '"]').cloneNode(true); u.querySelector('img').loading = 'eager';
      kort.textContent = ''; kort.appendChild(u); u.focus({ preventScroll: true });
      var r = kort.getBoundingClientRect(); if (r.bottom > innerHeight || r.top < 0) kort.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    });
  });
  document.getElementById('passflytt').addEventListener('click', function () {
    var l = P.lank(), klar = function () { besked.textContent = T.kopierad; };
    function hand() { var i = document.createElement('input'); i.value = l; i.readOnly = true; i.className = 'passlank'; besked.textContent = T.sjalv; besked.appendChild(i); i.select(); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(l).then(klar, hand); else hand();
  });
  rita(); hamta(); window.addEventListener('hashchange', hamta);
})();
