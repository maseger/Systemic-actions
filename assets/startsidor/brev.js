/* Sverigespåret: anmälan till nyhetsbrevet. Skickar adressen till /api/sparbrev, som mejlar en bekräftelselänk. Inget sparas förrän länken har öppnats.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  Array.prototype.forEach.call(document.querySelectorAll('form[data-brev]'), function (f) {
    var falt = f.elements.epost, knapp = f.querySelector('button'), besked = f.parentNode.querySelector('.besked');
    function fel(t) { besked.textContent = t; falt.setAttribute('aria-invalid', 'true'); falt.focus(); }
    f.addEventListener('submit', function (e) {
      e.preventDefault(); var a = falt.value.trim(); falt.removeAttribute('aria-invalid');
      if (!/^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+$/.test(a)) return fel(f.dataset.fel);
      knapp.disabled = true; besked.textContent = '';
      fetch('/api/sparbrev', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email: a, lang: document.documentElement.lang, website: f.elements.website.value }) })
        .then(function (r) { if (r.status === 400) return fel(f.dataset.fel); if (!r.ok) throw 0; f.hidden = true; besked.textContent = f.dataset.klart; })
        .catch(function () { besked.textContent = f.dataset.trasigt; }).then(function () { knapp.disabled = false; });
    });
  });
})();
