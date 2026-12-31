/* Ort mot ort: efter resan kan spelaren lägga sin poäng till sin hemort. Medelpoängen per ort och månad visas på startsidan (assets/startsidor/ortskamp.js).
   Inget skickas utan ett tryck, och då bara hemort, spår och poäng: inget namn. Samma spår räknas en gång i månaden från samma webbläsare.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var P = window.SPAR, S = P.S, E = window.SparEfterat; if (!E || !window.Jul || !/sparet$/.test(P.slug)) return;
  var HEM = 'https://sverigesparet.com/' + (P.sprak === 'sv' ? '' : 'en') + '#ortskamp';
  function las(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  function skriv(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function manad() { var d = new Date(); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2); }
  E.del('ortskamp', function (ruta, slut) {
    if (slut.p === null) return;
    var p = Math.max(0, Math.min(143, Math.round(slut.p))), gjort = las('sparkamp-' + P.slug) === manad(), h = E.el('h2', S('Ort mot ort', 'Place against place')), lank = E.el('a', S('Se tabellen', 'See the table')), rad = E.el('p');
    lank.href = HEM; ruta.appendChild(h);
    if (gjort) { rad.textContent = S('Din poäng från det här spåret är redan med den här månaden. ', 'Your score from this trail already counts this month. '); rad.appendChild(lank); ruta.appendChild(rad); return; }
    var f = E.el('form'), et = E.el('label', S('Lägg dina ', 'Add your ') + p + S(' poäng till din hemort:', ' points to your home place:')), val = E.el('select'), kn = E.el('button', S('Lägg till', 'Add'), 'knapp'), r = E.el('div', null, 'efterrad'), b = E.el('p', S('Bara orten och poängen skickas, inget namn.', 'Only the place and the score are sent, no name.'));
    val.id = 'hemort'; et.htmlFor = 'hemort'; kn.type = 'submit'; b.setAttribute('role', 'status'); val.appendChild(new Option(S('Välj ort', 'Choose a place'), ''));
    r.appendChild(val); r.appendChild(kn); f.appendChild(et); f.appendChild(r); ruta.appendChild(f); ruta.appendChild(b);
    fetch('/assets/startsidor/orter.json').then(function (x) { return x.json(); }).then(function (o) {
      Object.keys(o).filter(function (k) { return o[k].landskap; }).sort(function (a, c) { return o[a].ort.localeCompare(o[c].ort, 'sv'); }).forEach(function (k) { var x = new Option(o[k].ort, k); x.lang = 'sv'; val.appendChild(x); });
      val.value = las('sparhemort') || (P.slug in o && o[P.slug].landskap ? P.slug : ''); if (val.selectedIndex < 0) val.value = '';
    }).catch(function () { ruta.hidden = true; });
    f.addEventListener('submit', function (e) {
      e.preventDefault(); if (!val.value) { b.textContent = S('Välj en ort först.', 'Choose a place first.'); val.focus(); return; }
      var hem = val.value, namn = val.options[val.selectedIndex].text; kn.disabled = true;
      Jul.rest('ortskamp', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify({ hemort: hem, spar: P.slug, poang: p }) }).then(function () {
        skriv('sparhemort', hem); skriv('sparkamp-' + P.slug, manad()); f.remove(); b.textContent = S('Tack! Dina poäng räknas nu för ', 'Thank you! Your points now count for ') + namn + '. '; b.appendChild(lank);
      }).catch(function () { kn.disabled = false; b.textContent = S('Poängen kom inte fram. Försök igen.', 'The score did not get through. Please try again.'); });
    });
  });
})();
