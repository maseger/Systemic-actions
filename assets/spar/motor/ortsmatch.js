/* Ort mot ort: efter slutställningen kan den som vill räkna in sina poäng för spårets ort. Bara orten och poängen skickas (tabellen ortspoang).
   En gång i månaden per ort; det minns bara webbläsaren. Knappen läggs i resepassets rad, så den kommer och går med den.
   Ställningen visas av assets/startsidor/match.js.  Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var P = window.SPAR, S = P.S, pass = window.SparPass, NYCKEL = 'sparmatch', forsta = null; if (!pass || !window.Jul || P.tema || !/^[a-z]{2,40}sparet$/.test(P.slug)) return;
  var visaPass = pass.visa;
  function manad() { var d = new Date(); return '' + d.getFullYear() + ('0' + (d.getMonth() + 1)).slice(-2); }
  function las() { try { return JSON.parse(localStorage.getItem(NYCKEL) || '{}') || {}; } catch (e) { return {}; } }
  function inraknad() { var m = las(); m[P.slug] = manad(); try { localStorage.setItem(NYCKEL, JSON.stringify(m)); } catch (e) {} }
  function rita(poang) {
    var rad = document.getElementById('passrad'); if (!rad) return;
    var ruta = document.createElement('span'), text = document.createElement('span'), sv = document.documentElement.lang === 'sv'; ruta.id = 'ortsmatch'; ruta.className = 'ortsmatch'; text.setAttribute('role', 'status'); ruta.appendChild(text); rad.appendChild(ruta);
    function klar(t) {
      var a = document.createElement('a'); text.textContent = t + ' '; a.href = 'https://sverigesparet.com/' + (sv ? '' : 'en/') + 'match#' + P.slug; a.textContent = S('Se ställningen', 'See the table'); text.appendChild(a);
    }
    if (las()[P.slug] === manad()) { klar(S('Du är inräknad i Ort mot ort den här månaden.', 'You are counted in Town against town this month.')); return; }
    var b = document.createElement('button'); b.type = 'button'; b.className = 'knapp delaknapp'; b.textContent = S('Räkna in mina poäng', 'Count my points in');
    text.textContent = S('Spelar du för den här orten? Var med i Ort mot ort. ', 'Do you play for this place? Join Town against town. '); ruta.appendChild(b);
    b.onclick = function () {
      b.disabled = true;
      Jul.rest('ortspoang', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify({ slug: P.slug, poang: Math.max(0, Math.min(150, Math.round(poang))) }) })
        .then(function () { inraknad(); b.remove(); klar(S('Tack! Dina poäng är inräknade.', 'Thank you! Your points are counted in.')); })
        .catch(function () { b.disabled = false; text.textContent = S('Poängen kom inte fram. Försök igen. ', 'The points did not get through. Try again. '); });
    };
  }
  pass.visa = function (ruta, slug, poang) {
    visaPass(ruta, slug, poang); if (typeof poang !== 'number') return;   // på en tv finns ingen egen poäng: var och en räknar in på sin mobil
    if (P.mobil || forsta === null) forsta = poang;   // bonusdelen räknas inte med
    rita(forsta);
  };
})();
