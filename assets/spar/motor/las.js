/* Läsbarhet: större text, hög kontrast och textning av det rösten säger men som annars inte står på skärmen (inledning och avslut).
   Valen gäller alla spår i den här webbläsaren (localStorage sparlas). Färger och storlekar står sist i tema.css.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
window.SparLas = (function () {
  'use strict';
  var P = window.SPAR, S = P.S, rot = document.documentElement, val = {}, rad = null, sagt = '';
  try { val = JSON.parse(localStorage.getItem('sparlas') || '{}') || {}; } catch (e) {}
  var LAGEN = [['stor', S('Större text', 'Larger text')], ['kontrast', S('Hög kontrast', 'High contrast')]].concat(P.mobil ? [] : [['text', S('Texta rösten', 'Caption the voice')]]);
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }
  function satt() {
    ['stor', 'kontrast'].forEach(function (k) { if (val[k]) rot.setAttribute('data-' + k, ''); else rot.removeAttribute('data-' + k); });
    if (rad) { rad.textContent = sagt; rad.hidden = !(val.text && sagt); }
  }
  function sag(namn) { sagt = (P.tal || {})[namn] || ''; satt(); }   // anropas när ett klipp börjar; utan text (eller utan namn) töms raden
  satt();
  var topp = document.querySelector(P.mobil ? 'main' : '.topp'); if (!topp) return { sag: sag };
  var knapp = el('button', 'Aa', 'lasknapp'), ruta = el('div', null, 'lasruta');
  knapp.type = 'button'; knapp.setAttribute('aria-label', S('Läsbarhet', 'Readability')); knapp.setAttribute('aria-expanded', 'false'); knapp.setAttribute('aria-controls', 'lasruta');
  ruta.id = 'lasruta'; ruta.hidden = true; ruta.setAttribute('role', 'group'); ruta.setAttribute('aria-label', S('Läsbarhet', 'Readability'));
  LAGEN.forEach(function (x) {
    var l = el('label'), i = el('input'); i.type = 'checkbox'; i.checked = !!val[x[0]]; i.name = 'las-' + x[0];
    i.addEventListener('change', function () { val[x[0]] = i.checked; try { localStorage.setItem('sparlas', JSON.stringify(val)); } catch (e) {} satt(); });
    l.appendChild(i); l.appendChild(el('span', x[1])); ruta.appendChild(l);
  });
  if (!P.mobil) ruta.appendChild(el('p', S('Tangentbord: mellanslag pausar, P visar poängen, Tabb flyttar mellan knapparna.', 'Keyboard: space pauses, P shows the points, Tab moves between the buttons.')));
  function oppna(pa) { ruta.hidden = !pa; knapp.setAttribute('aria-expanded', String(pa)); if (pa) ruta.querySelector('input').focus(); }
  knapp.addEventListener('click', function () { oppna(ruta.hidden); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !ruta.hidden) { oppna(false); knapp.focus(); } });
  document.addEventListener('click', function (e) { if (!ruta.hidden && !ruta.contains(e.target) && e.target !== knapp) oppna(false); });
  if (P.mobil) topp.insertBefore(knapp, topp.firstChild); else topp.appendChild(knapp);
  if (P.sprakande && !P.mobil) {   // byt språk innan spelet har börjat; texten står på det språk man byter till
    var byt = el('a', P.sprakande === 'sv' ? 'På svenska' : 'In English', 'sprakbyte mono'); byt.lang = P.sprakande;
    byt.href = location.pathname + '?sprak=' + P.sprakande + (/[?&]prov\b/.test(location.search) ? '&prov' : ''); topp.insertBefore(byt, knapp);
  }
  document.body.appendChild(ruta);
  if (!P.mobil) { rad = el('p', null, 'textrad'); rad.hidden = true; document.body.appendChild(rad); }
  return { sag: sag };
})();
