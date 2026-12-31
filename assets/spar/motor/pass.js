/* Resepasset: en stämpel per spelat spår, sparad i den här webbläsaren. Inget konto, inget skickas till någon server.
   Används av spelen (tv.js, mobil.js) och av startsidan (assets/startsidor/pass.js). Spelen kan ligga på en annan domän än startsidan,
   så länken till passet bär stämplarna efter # (det som står där skickas aldrig till servern) och startsidan lägger ihop dem.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
window.SparPass = (function () {
  'use strict';
  var NYCKEL = 'sparpass', HEM = 'https://sverigesparet.com/', minnet = null;
  function rent(o) {   // bara det som ser ut som stämplar
    var ut = {}; if (!o || typeof o !== 'object') return ut;
    Object.keys(o).slice(0, 400).forEach(function (k) {
      var x = o[k]; if (!/^[a-z0-9-]{3,40}$/.test(k) || !x || !/^20\d{6}$/.test(x.d)) return;
      ut[k] = { d: String(x.d), p: typeof x.p === 'number' && x.p >= 0 && x.p <= 200 ? Math.round(x.p) : null };
    });
    return ut;
  }
  function las() { if (minnet) return minnet; try { minnet = rent(JSON.parse(localStorage.getItem(NYCKEL) || '{}')); } catch (e) { minnet = {}; } return minnet; }
  function spara() { try { localStorage.setItem(NYCKEL, JSON.stringify(minnet)); } catch (e) {} }
  function lagg(nya) {   // bästa poängen och första dagen vinner; ger antalet nya stämplar
    var s = las(), n = 0; nya = rent(nya);
    Object.keys(nya).forEach(function (k) {
      var a = s[k], b = nya[k]; if (!a) { s[k] = b; n++; return; }
      if (b.p !== null && (a.p === null || b.p > a.p)) a.p = b.p;
      if (b.d < a.d) a.d = b.d;
    });
    spara(); return n;
  }
  function idag() { var d = new Date(); return '' + d.getFullYear() + ('0' + (d.getMonth() + 1)).slice(-2) + ('0' + d.getDate()).slice(-2); }
  function guld() { var ut = []; try { var g = JSON.parse(localStorage.getItem('sparguld') || '{}') || {}; Object.keys(g).forEach(function (k) { Object.keys(g[k]).forEach(function (i) { ut.push('g.' + k + '.' + i + '.' + g[k][i]); }); }); } catch (e) {} return ut; }   // På plats (guld.js); fyra delar, så tolka() hoppar över dem
  function text() { var s = las(); return Object.keys(s).map(function (k) { return k + '.' + s[k].d + '.' + (s[k].p === null ? '' : s[k].p); }).concat(guld()).join('~'); }
  function tolka(t) { var o = {}; String(t).split('~').forEach(function (r) { var d = r.split('.'); if (d.length === 3) o[d[0]] = { d: d[1], p: d[2] === '' ? null : Number(d[2]) }; }); return o; }
  function lank() { return HEM + '#pass=' + text(); }
  function stampla(slug, poang) { var o = {}; o[slug] = { d: idag(), p: typeof poang === 'number' ? poang : null }; return lagg(o); }
  function visa(ruta, slug, poang) {   // stämplar och skriver en rad vid slutställningen; bara de svenska spåren har en sida för passet
    var ny = stampla(slug, poang); setTimeout(function () { document.dispatchEvent(new CustomEvent('sparslut', { detail: { slug: slug, p: typeof poang === 'number' ? poang : null } })); }, 0);   // efterat.js
    if (!/sparet$/.test(slug)) return;
    var sv = document.documentElement.lang === 'sv', hem = HEM + (sv ? '' : 'en');
    var p = document.getElementById('passrad'); if (!p) { p = document.createElement('p'); p.id = 'passrad'; p.className = 'passrad'; ruta.parentNode.insertBefore(p, ruta.nextSibling); }
    var n = Object.keys(las()).filter(function (k) { return /sparet$/.test(k); }).length, a = document.createElement('a');
    p.textContent = !sv ? (ny ? 'A new stamp in your passport! You have ' + n + (n === 1 ? ' stamp. ' : ' stamps. ') : 'This place is already in your passport. ') : ny ? 'Ny stämpel i ditt resepass! Du har ' + n + (n === 1 ? ' stämpel. ' : ' stämplar. ') : 'Den här orten finns redan i ditt resepass. ';
    a.href = lank().replace(HEM, hem); a.textContent = sv ? 'Visa passet' : 'Show the passport'; p.appendChild(a); p.hidden = false;
    if (window.SPAR && !window.SPAR.tema) { var t = document.createElement('a'); t.href = hem + '?ort=' + slug + '#tips'; t.textContent = sv ? 'Tipsa om orten' : 'Share a local tip'; p.appendChild(document.createTextNode(sv ? '. Bor du här? ' : '. Do you live here? ')); p.appendChild(t); }
  }
  return { las: las, lagg: lagg, lank: lank, tolka: tolka, stampla: stampla, visa: visa };
})();
