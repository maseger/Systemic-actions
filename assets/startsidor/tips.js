/* Ortsbornas tips. Tipset läggs i tabellen spartips och syns först när det har lästs och godkänts (status visad, text i visning).
   Länken i spelens slutställning har ?ort=<spår>, så är orten redan vald.  Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var f = document.querySelector('form[data-tips]'); if (!f || !window.Jul) return;
  var val = f.elements.ort, tips = f.elements.tips, namn = f.elements.namn, knapp = f.querySelector('button'), besked = f.parentNode.querySelector('.besked'), lista = document.getElementById('tipslista');
  var m = /[?&]ort=([a-z0-9-]+)/.exec(location.search); if (m && val.querySelector('option[value="' + m[1] + '"]')) val.value = m[1];
  function ren(x) { return x.value.replace(/\s+/g, ' ').trim(); }
  function fel(x, t) { besked.textContent = t; x.setAttribute('aria-invalid', 'true'); x.focus(); }
  f.addEventListener('submit', function (e) {
    e.preventDefault(); [val, tips].forEach(function (x) { x.removeAttribute('aria-invalid'); }); if (f.elements.website.value) return;
    var t = ren(tips), n = ren(namn), o = { slug: val.value, tips: t }; if (!val.value) return fel(val, f.dataset.valj); if (t.length < 10) return fel(tips, f.dataset.kort); if (n) o.namn = n;
    knapp.disabled = true; besked.textContent = '';
    Jul.rest('spartips', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify(o) })
      .then(function () { tips.value = ''; besked.textContent = f.dataset.tack; }).catch(function () { besked.textContent = f.dataset.fel; }).then(function () { knapp.disabled = false; });
  });
  Jul.rest('spartips?select=id,slug,visning,namn&status=eq.visad&order=id.desc&limit=12').then(function (r) {
    (r || []).forEach(function (x) {
      var o = val.querySelector('option[value="' + x.slug + '"]'); if (!o) return;
      var li = document.createElement('li'), a = document.createElement('a'), p = document.createElement('p'); a.href = '/' + x.slug + (document.documentElement.lang === 'sv' ? '' : '?sprak=en'); a.textContent = o.textContent; a.lang = p.lang = 'sv'; p.dir = 'auto'; p.textContent = x.visning + (x.namn ? ' – ' + x.namn : '');
      li.appendChild(a); li.appendChild(p); lista.appendChild(li);
    });
    lista.hidden = !lista.children.length;
  }).catch(function () {});
})();
