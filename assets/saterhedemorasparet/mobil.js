/* Säter–Hedemoraspåret: mobilen. Ansluter med namn och skickar svar. Vet inga rätta svar. */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var kod = (new URLSearchParams(location.search).get('k') || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
  var LS = 'saterhedemorasparet-' + kod, minne = {};
  try { minne = JSON.parse(localStorage.getItem(LS) || '{}'); } catch (e) {}
  function spara() { try { localStorage.setItem(LS, JSON.stringify(minne)); } catch (e) {} }
  var lage = null, delat = false, forskjutning = Infinity, visadOmgang = 0, autoSkickad = 0;
  var FALT = ['ta', 'tb', 'tc'];

  function visa(vy) { ['v-namn', 'v-vanta', 'v-plats', 'v-tre'].forEach(function (v) { $(v).hidden = v !== vy; }); }
  function fel(t) { $('fel').textContent = t || ''; }
  function skicka(rader) { return Jul.rest('vretasparet_svar', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify(rader) }); }

  if (!kod) { visa('v-vanta'); $('halsning').textContent = 'Ingen spelkod'; $('vantetext').textContent = 'Skanna QR-koden på skärmen en gång till.'; return; }

  $('f-namn').addEventListener('submit', function (e) {
    e.preventDefault();
    var n = $('namn').value.trim().slice(0, 24); if (!n) return;
    skicka({ kod: kod, spelare: n, typ: 'anslut' })
      .then(function () { minne.namn = n; spara(); fel(''); rita(); })
      .catch(function () { fel('Det gick inte att ansluta. Försök igen.'); });
  });

  /* Vart är vi på väg? Ett svar, byte kostar en poäng. */
  $('f-svar').addEventListener('submit', function (e) {
    e.preventDefault();
    if (!lage || lage.fas !== 'plats' || !lage.oppen) return;
    var s = $('svar').value.trim().slice(0, 80); if (!s) return;
    var o = lage.omgang, k = 'o' + o, tidigare = minne[k];
    if (tidigare && tidigare.svar.toLowerCase() === s.toLowerCase()) { fel('Det är samma svar som du redan har.'); return; }
    $('skicka').disabled = true;
    skicka({ kod: kod, spelare: minne.namn, typ: 'svar', omgang: o, niva: lage.niva, svar: s })
      .then(function () { minne[k] = { svar: s, niva: lage.niva, byten: tidigare ? tidigare.byten + 1 : 0 }; spara(); $('svar').value = ''; fel(''); rita(); })
      .catch(function () { fel('Svaret kom inte fram. Försök igen.'); })
      .then(function () { $('skicka').disabled = false; });
  });

  /* Tre frågor: a, b, c. Senaste svaret gäller, inget avdrag. */
  function skickaTre(tyst) {
    if (!lage || lage.fas !== 'tre') return Promise.resolve();
    var o = lage.omgang, k = 'o' + o, sparat = minne[k] || {}, rader = [], nytt = {};
    FALT.forEach(function (id, i) {
      var s = $(id).value.trim().slice(0, 80); nytt[i] = s;
      if (s && s !== sparat[i]) rader.push({ kod: kod, spelare: minne.namn, typ: 'svar', omgang: o, niva: i + 1, svar: s });
    });
    if (!rader.length) { if (!tyst) $('trestatus').textContent = sparat.skickat ? 'Inget nytt att skicka. Dina svar är inne.' : 'Skriv minst ett svar först.'; return Promise.resolve(); }
    $('skicka3').disabled = true;
    return skicka(rader)
      .then(function () { FALT.forEach(function (id, i) { if (nytt[i]) sparat[i] = nytt[i]; }); sparat.skickat = true; minne[k] = sparat; spara(); fel(''); $('trestatus').textContent = 'Skickat: ' + ['a', 'b', 'c'].filter(function (b, i) { return sparat[i]; }).join(', ') + '.'; })
      .catch(function () { fel('Svaren kom inte fram. Försök igen.'); })
      .then(function () { $('skicka3').disabled = !(lage && lage.oppen); });
  }
  $('f-tre').addEventListener('submit', function (e) { e.preventDefault(); skickaTre(false); });

  function tvNu() { return Date.now() - (isFinite(forskjutning) ? forskjutning : 0); }   // skärmens klocka, uppskattad
  function klocka() {
    if (!lage || lage.fas !== 'tre') return;
    var k = $('klocka');
    if (!lage.slutar) { k.textContent = lage.svarstid || 60; k.className = 'niva vantar'; $('klocktext').textContent = 'klockan startar när frågorna är upplästa'; return; }
    var kvar = Math.max(0, Math.ceil((lage.slutar - tvNu()) / 1000));
    k.textContent = kvar; k.className = 'niva'; $('klocktext').textContent = kvar ? 'sekunder kvar' : 'tiden är ute';
    if (kvar <= 0 && autoSkickad !== lage.omgang) { autoSkickad = lage.omgang; skickaTre(true); FALT.forEach(function (id) { $(id).disabled = true; }); $('skicka3').disabled = true; }
  }
  setInterval(klocka, 250);

  function ritaPoang() {
    var p = $('poangpanel'), ol = $('poanglista'); p.hidden = !minne.namn; ol.textContent = '';
    var s = (lage && lage.stallning) || [];
    if (!s.length) { var li = document.createElement('li'); li.textContent = 'Inga poäng än.'; ol.appendChild(li); return; }
    s.forEach(function (x, i) {
      var li = document.createElement('li'), n = document.createElement('span'), b = document.createElement('b');
      n.textContent = (i + 1) + '. ' + x[0]; b.textContent = x[1]; if (minne.namn && x[0].toLowerCase() === minne.namn.toLowerCase()) li.className = 'jag';
      li.appendChild(n); li.appendChild(b); ol.appendChild(li);
    });
  }

  function rita() {
    ritaPoang();
    if (!minne.namn) { visa('v-namn'); return; }
    $('halsning').innerHTML = 'Hej <em></em>!'; $('halsning').querySelector('em').textContent = minne.namn;
    var fas = lage && lage.fas;
    if (fas === 'plats') {
      visa('v-plats');
      var o = lage.omgang, m = minne['o' + o];
      $('platsrubrik').textContent = 'Del ' + lage.del + ' av 10 · Vart är vi på väg?';
      $('niva').textContent = lage.niva;
      $('skicka').disabled = !lage.oppen; $('svar').disabled = !lage.oppen;
      $('skicka').textContent = m ? 'Byt svar (−1 poäng)' : 'Svara';
      $('mitt').hidden = !m;
      if (m) { $('mitt').innerHTML = 'Ditt svar: <b></b><br><span class="liten"></span>'; $('mitt').querySelector('b').textContent = m.svar;
        $('mitt').querySelector('span').textContent = 'Lämnat på ' + m.niva + ' poäng' + (m.byten ? ' · ' + m.byten + ' byte' + (m.byten > 1 ? 'n' : '') : ''); }
      return;
    }
    if (fas === 'tre') {
      visa('v-tre');
      $('trerubrik').textContent = 'Del ' + lage.del + ' av 10 · Tre frågor';
      var q = lage.fragor || []; $('qa').textContent = q[0] || ''; $('qb').textContent = q[1] || ''; $('qc').textContent = q[2] || '';
      if (visadOmgang !== lage.omgang) {   // ny omgång: fyll i det som redan är skickat (om sidan laddats om), annars tomt
        visadOmgang = lage.omgang; var sp = minne['o' + lage.omgang] || {};
        FALT.forEach(function (id, i) { $(id).value = sp[i] || ''; }); $('trestatus').textContent = sp.skickat ? 'Dina svar är inne. Du kan ändra dem.' : ''; fel('');
      }
      var oppen = !!lage.oppen && autoSkickad !== lage.omgang;
      FALT.forEach(function (id) { $(id).disabled = !oppen; }); $('skicka3').disabled = !oppen;
      if (!lage.oppen) $('trestatus').textContent = 'Tiden är ute. Titta på skärmen.';
      klocka(); return;
    }
    visa('v-vanta');
    var t = 'Du är med. Titta på skärmen, snart börjar resan.';
    if (fas === 'facit') t = 'Titta på skärmen: nu kommer svaret.';
    if (fas === 'mellan' && lage.del) t = 'Gör dig redo för del ' + lage.del + '.';
    if (fas === 'slut') t = 'Resan är slut. Slutställningen står på skärmen.';
    if (fas === 'slut' && !delat && window.SaterHedemoraDela) {
      var st = lage.stallning || [], i = -1; st.forEach(function (x, n) { if (x[0].toLowerCase() === minne.namn.toLowerCase()) i = n; });
      if (i >= 0) { delat = true; SaterHedemoraDela.visa($('dela'), { rubrik: minne.namn + ': ' + st[i][1] + ' av ' + SaterHedemoraDela.MAX + ' poäng', under: 'Plats ' + (i + 1) + ' av ' + st.length + ' i sällskapet',
        text: 'Jag fick ' + st[i][1] + ' av ' + SaterHedemoraDela.MAX + ' poäng i Säter–Hedemoraspåret, en frågeresa genom Säter och Hedemora, från Östra Silvberg och Säterdalen till Garpenberg och Stjärnsund. Prova själv:' }); }
    }
    if (fas !== 'slut') { $('dela').hidden = true; delat = false; }
    $('vantetext').textContent = t;
  }

  function hamta() {
    Jul.rest('vretasparet_spel?kod=eq.' + kod + '&select=lage').then(function (r) {
      if (r && r[0]) {
        lage = r[0].lage;
        if (lage.nu) forskjutning = Math.min(forskjutning, Date.now() - lage.nu);
        if (lage.spel && minne.spel !== lage.spel) { minne = { namn: minne.namn, spel: lage.spel }; spara(); }
      }
      rita();
    }).catch(function () {}).then(function () { setTimeout(hamta, 1000); });
  }
  if (minne.namn) $('namn').value = minne.namn;
  rita(); hamta();
})();
