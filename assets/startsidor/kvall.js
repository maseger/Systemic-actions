/* Quizkväll: bestäm tid, skicka en inbjudan och få med den i kalendern. Allt ligger efter # i länken (spår, tid, spelkod, namn, hälsning)
   och skickas aldrig till servern. Värdens egna kvällar sparas i webbläsaren. Spelet tar emot koden med assets/spar/motor/kvall.js.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var f = document.querySelector('form[data-kvall]'), dialog = document.getElementById('inbjudan'); if (!f || !dialog) return;
  var T = JSON.parse(document.getElementById('spartext').textContent).kvall, sprak = document.documentElement.lang, NYCKEL = 'sparkvallar', falt = f.elements, val = falt.spar, besked = f.parentNode.querySelector('.besked'), lista = document.getElementById('kvallista');
  var vag = location.pathname.replace('/sverigesparet', '').replace(/\/$/, ''), HEM = 'https://sverigesparet.com' + (vag || '/'), SP = '?sprak=' + (sprak === 'sv' ? 'sv' : 'en');
  function el(t, x, c) { var e = document.createElement(t); if (x != null) e.textContent = x; if (c) e.className = c; return e; }
  function tva(n) { return ('0' + n).slice(-2); }
  function fyll(m, o) { return m.replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); }
  function ren(s, n) { return String(s || '').replace(/\s+/g, ' ').trim().slice(0, n); }
  function namnet(slug) { var o = val.querySelector('option[value="' + slug + '"]'); return o ? o.textContent : ''; }
  function kod() { var a = 'ABCDEFGHJKLMNPRSTUVXYZ', r = new Uint32Array(7), s = ''; crypto.getRandomValues(r); r.forEach(function (x) { s += a[x % a.length]; }); return s; }   // sju bokstäver: ska inte krocka med spelens egna fyra
  function kodat(s) { return encodeURIComponent(s).replace(/[!'()*.]/g, function (c) { return '%' + c.charCodeAt(0).toString(16).toUpperCase(); }); }   // även skiljetecken som mejlprogram klipper bort sist i en länk
  function text(k) { return [k.slug, Math.round(k.t / 6e4).toString(36), k.kod, kodat(k.namn), kodat(k.hej)].join('/'); }
  function tolka(s) {
    var d = String(s).split('/'), t = parseInt(d[1], 36) * 6e4; if (d.length < 3 || !/^[a-z0-9-]{3,40}$/.test(d[0]) || !namnet(d[0]) || !/^[A-Z]{4,8}$/.test(d[2]) || !(t > 1.7e12 && t < 5e12)) return null;
    try { return { slug: d[0], t: t, kod: d[2], namn: ren(decodeURIComponent(d[3] || ''), 40), hej: ren(decodeURIComponent(d[4] || ''), 140) }; } catch (e) { return null; }
  }
  function nar(t) { var d = new Date(t), l = sprak === 'ar' ? 'ar-u-nu-latn' : sprak; try { return d.toLocaleString(l, { weekday: 'long', day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' }); } catch (e) { return d.toLocaleString(); } }
  function lank(k) { return HEM + '#kvall=' + text(k); }
  function vard(k) { return '/' + k.slug + SP + '#vard=' + k.kod; }
  function gast(k) { return '/' + k.slug + '/spela?k=' + k.kod + '&distans&sprak=' + (sprak === 'sv' ? 'sv' : 'en'); }
  function meddelande(k) { return fyll(T.text, { spar: namnet(k.slug), tid: nar(k.t) }) + (k.hej ? ' ' + k.hej : ''); }
  function utc(t) { return new Date(t).toISOString().replace(/[-:]|\.\d{3}/g, ''); }
  function ics(k) {   // kalenderfil enligt RFC 5545: CRLF, undantagna tecken och rader på högst 75 byte
    function u(s) { return s.replace(/\\/g, '\\\\').replace(/([;,])/g, '\\$1').replace(/\n/g, '\\n'); }
    function vik(r) { var ut = '', b = 0; Array.from(r).forEach(function (c) { var n = unescape(encodeURIComponent(c)).length; if (b + n > 74) { ut += '\r\n '; b = 1; } ut += c; b += n; }); return ut; }
    var titel = fyll(T.titel, { spar: namnet(k.slug) });
    return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Sverigesparet//Quizkvall//SV', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'BEGIN:VEVENT', 'UID:' + k.kod + '-' + Math.round(k.t / 6e4) + '@sverigesparet.com', 'DTSTAMP:' + utc(Date.now()), 'DTSTART:' + utc(k.t), 'DTEND:' + utc(k.t + 54e5),
      'SUMMARY:' + u(titel), 'DESCRIPTION:' + u((k.hej ? k.hej + '\n' : '') + T.sahar + '\n' + lank(k)), 'URL:' + lank(k), 'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + u(titel), 'TRIGGER:-PT1H', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].map(vik).join('\r\n') + '\r\n';
  }
  function kopiera(s, klar) {
    var reserv = function () { var t = document.createElement('textarea'); t.value = s; t.setAttribute('readonly', ''); t.style.cssText = 'position:fixed;opacity:0'; (dialog.open ? dialog : document.body).appendChild(t); t.select(); var ok = false; try { ok = document.execCommand('copy'); } catch (e) {} t.remove(); klar(ok); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(s).then(function () { klar(true); }, reserv); else reserv();
  }
  function knapp(t, gor, c) { var b = el('button', t, c || 'lankknapp'); b.type = 'button'; b.addEventListener('click', gor); return b; }
  function kalender(k, i) {   // två vägar in i kalendern
    var fil = el('a', T.kalender, 'lankknapp'), g = el('a', T.google, 'lankknapp'); fil.download = 'quizkvall-' + k.slug + '.ics'; fil.href = URL.createObjectURL(new Blob([ics(k)], { type: 'text/calendar;charset=utf-8' }));
    g.href = 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(fyll(T.titel, { spar: namnet(k.slug) })) + '&dates=' + utc(k.t) + '/' + utc(k.t + 54e5) + '&details=' + encodeURIComponent((k.hej ? k.hej + '\n' : '') + T.sahar + '\n' + lank(k)); g.target = '_blank'; g.rel = 'noopener'; i.appendChild(fil); i.appendChild(g);
  }

  /* Gästens inbjudan */
  function oppna(k) {
    var i = dialog.querySelector('.inbjudan'); i.textContent = ''; var bild = el('img'), h = el('h2', k.namn ? fyll(T.bjuder, { namn: k.namn }) : T.bjudna), s = el('p', namnet(k.slug), 'i-spar'), r = el('p', null, 'i-knappar'), forbi = Date.now() > k.t + 864e5, g = el('a', T.gamed, 'knapp');
    bild.src = '/assets/startsidor/' + k.slug + '.jpg'; bild.alt = ''; h.id = 'inbjudanrubrik'; s.lang = sprak === 'sv' ? 'sv' : 'en'; s.dir = 'ltr'; i.appendChild(bild); i.appendChild(h); i.appendChild(s); i.appendChild(el('p', nar(k.t), 'i-tid'));
    if (k.hej) i.appendChild(el('p', k.hej, 'i-hej')).dir = 'auto';
    if (forbi) i.appendChild(el('p', T.forbi)); else { g.href = gast(k); r.appendChild(g); kalender(k, r); i.appendChild(el('p', T.sahar)); }
    r.appendChild(knapp(T.stang, function () { dialog.close ? dialog.close() : dialog.removeAttribute('open'); })); i.appendChild(r);
    if (dialog.showModal) dialog.showModal(); else dialog.setAttribute('open', '');
  }
  dialog.addEventListener('click', function (e) { if (e.target === dialog && dialog.close) dialog.close(); });
  function franLank() { var m = /^#kvall=(.+)$/.exec(location.hash), k = m && tolka(m[1]); if (k) oppna(k); }

  /* Värdens kvällar */
  function mina() { var a = []; try { a = JSON.parse(localStorage.getItem(NYCKEL) || '[]'); } catch (e) {} return (Array.isArray(a) ? a : []).map(tolka).filter(function (k) { return k && k.t > Date.now() - 864e5; }).sort(function (a, b) { return a.t - b.t; }); }
  function spara(a) { try { localStorage.setItem(NYCKEL, JSON.stringify(a.slice(0, 20).map(text))); } catch (e) {} }
  function rita(fokus) {
    var a = mina(); lista.textContent = ''; lista.hidden = !a.length; if (!a.length) return; lista.appendChild(el('h3', T.dina, 'under'));
    a.forEach(function (k) {
      var d = el('div', null, 'kvallkort'), h = el('h4', namnet(k.slug)), r = el('p', null, 'i-knappar'), b = el('p', '', 'besked'), st = el('a', T.starta, 'knapp'), u = meddelande(k) + ' ' + lank(k);
      h.lang = sprak === 'sv' ? 'sv' : 'en'; h.tabIndex = -1; b.setAttribute('role', 'status'); st.href = vard(k); d.appendChild(h); d.appendChild(el('p', nar(k.t), 'i-tid')); d.appendChild(el('p', T.vardrad));
      var kop = function (s) { return function () { kopiera(s, function (ok) { b.textContent = ok ? T.kopierad : s; }); }; };
      if (navigator.share) r.appendChild(knapp(T.dela, function () { navigator.share({ title: fyll(T.titel, { spar: namnet(k.slug) }), text: meddelande(k), url: lank(k) }).catch(function () {}); }, 'knapp'));
      r.appendChild(knapp(T.kopiera, kop(u), navigator.share ? 'lankknapp' : 'knapp')); r.appendChild(st); kalender(k, r); r.appendChild(knapp(T.vard, function () { var s = location.origin + vard(k); kopiera(s, function (ok) { b.textContent = ok ? '✓ ' + s : s; }); }));
      r.appendChild(knapp(T.bort, function () { spara(mina().filter(function (x) { return x.kod !== k.kod; })); rita(); val.focus(); })); d.appendChild(r); d.appendChild(b); lista.appendChild(d);
      if (fokus === k.kod) h.focus();
    });
  }
  var forst = new Date(); forst.setDate(forst.getDate() + ((6 - forst.getDay() + 7) % 7 || 7)); falt.dag.value = forst.getFullYear() + '-' + tva(forst.getMonth() + 1) + '-' + tva(forst.getDate()); falt.tid.value = '19:00';   // nästa lördag kl. 19
  function fel(x, t) { besked.textContent = t; x.setAttribute('aria-invalid', 'true'); x.focus(); }
  f.addEventListener('submit', function (e) {
    e.preventDefault(); besked.textContent = ''; [val, falt.dag, falt.tid].forEach(function (x) { x.removeAttribute('aria-invalid'); });
    if (!val.value) return fel(val, T.valj); var d = /^(\d{4})-(\d\d)-(\d\d)$/.exec(falt.dag.value), k = /^(\d\d):(\d\d)/.exec(falt.tid.value), t = d && k ? +new Date(+d[1], d[2] - 1, +d[3], +k[1], +k[2]) : 0; if (!(t > Date.now())) return fel(falt.dag, T.tid);
    var ny = { slug: val.value, t: t, kod: kod(), namn: ren(falt.namn.value, 40), hej: ren(falt.hej.value, 140) }; spara([ny].concat(mina())); rita(ny.kod);
  });
  rita(); franLank(); window.addEventListener('hashchange', franLank);
})();
