/* Julspåret: mobilen. Ansluter med namn, skickar svar. Vet inga rätta svar. */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var kod = (new URLSearchParams(location.search).get('k') || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
  var LS = 'julsparet-' + kod, minne = {};
  try { minne = JSON.parse(localStorage.getItem(LS) || '{}'); } catch (e) {}
  function spara() { try { localStorage.setItem(LS, JSON.stringify(minne)); } catch (e) {} }
  var lage = null;
  Jul.sno(18);

  function visa(vy) { ['v-namn', 'v-vanta', 'v-fraga'].forEach(function (v) { $(v).hidden = v !== vy; }); }
  function fel(t) { $('fel').textContent = t || ''; }

  if (!kod) { visa('v-vanta'); $('halsning').textContent = 'Ingen spelkod'; $('vantetext').textContent = 'Skanna QR-koden på skärmen en gång till.'; return; }

  $('f-namn').addEventListener('submit', function (e) {
    e.preventDefault();
    var n = $('namn').value.trim().slice(0, 24); if (!n) return;
    Jul.rest('julklapp_svar', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify({ kod: kod, spelare: n, typ: 'anslut' }) })
      .then(function () { minne.namn = n; spara(); fel(''); rita(); })
      .catch(function () { fel('Det gick inte att ansluta. Försök igen.'); });
  });

  $('f-svar').addEventListener('submit', function (e) {
    e.preventDefault();
    if (!lage || !lage.oppen) return;
    var s = $('svar').value.trim().slice(0, 80); if (!s) return;
    var o = lage.omgang, k = 'o' + o, tidigare = minne[k];
    if (tidigare && tidigare.svar.toLowerCase() === s.toLowerCase()) { fel('Det är samma svar som du redan har.'); return; }
    $('skicka').disabled = true;
    Jul.rest('julklapp_svar', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify({ kod: kod, spelare: minne.namn, typ: 'svar', omgang: o, niva: lage.niva, svar: s }) })
      .then(function () { minne[k] = { svar: s, niva: lage.niva, byten: tidigare ? tidigare.byten + 1 : 0 }; spara(); $('svar').value = ''; fel(''); rita(); })
      .catch(function () { fel('Svaret kom inte fram. Försök igen.'); })
      .then(function () { $('skicka').disabled = false; });
  });

  function rita() {
    if (!minne.namn) { visa('v-namn'); return; }
    $('halsning').innerHTML = 'God jul, <em></em>!'; $('halsning').querySelector('em').textContent = minne.namn;
    if (!lage || lage.fas !== 'fraga') {
      visa('v-vanta');
      var t = 'Du är med. Titta på skärmen, snart rullar tåget.';
      if (lage && lage.fas === 'facit') t = 'Titta på skärmen: nu kommer svaret.';
      if (lage && lage.fas === 'mellan') t = 'Gör dig redo för nästa fråga.';
      if (lage && lage.fas === 'slut') t = 'Titta på skärmen: där står svaret.';
      if (lage && lage.poang && minne.namn && lage.poang[minne.namn.toLowerCase()] != null) t += ' Du har ' + lage.poang[minne.namn.toLowerCase()] + ' poäng.';
      $('vantetext').textContent = t; return;
    }
    visa('v-fraga');
    var o = lage.omgang, m = minne['o' + o];
    $('fragerubrik').textContent = ['', 'Del 1 · Vart är vi på väg?', 'Del 1 · Vad är julklappen?', 'Del 2 · Vart är vi på väg?', 'Del 2 · Vem söker vi?'][o] || '';
    $('svarlabel').textContent = ['', 'Vilken plats är det?', 'Vad är julklappen? Vilken musikal?', 'Vilken ort är det?', 'Vem är det?'][o] || '';
    $('niva').textContent = lage.niva;
    $('skicka').disabled = !lage.oppen; $('svar').disabled = !lage.oppen;
    $('skicka').textContent = m ? 'Byt svar (−1 poäng)' : 'Svara';
    $('mitt').hidden = !m;
    if (m) { $('mitt').innerHTML = 'Ditt svar: <b></b><br><span class="liten"></span>'; $('mitt').querySelector('b').textContent = m.svar;
      $('mitt').querySelector('span').textContent = 'Lämnat på ' + m.niva + ' poäng' + (m.byten ? ' · ' + m.byten + ' byte' + (m.byten > 1 ? 'n' : '') : ''); }
  }

  function hamta() {
    Jul.rest('julklapp_spel?kod=eq.' + kod + '&select=lage').then(function (r) {
      if (r && r[0]) { lage = r[0].lage; if (lage.spel && minne.spel !== lage.spel) { minne = { namn: minne.namn, spel: lage.spel }; spara(); } }
      rita();
    }).catch(function () {}).then(function () { setTimeout(hamta, 1200); });
  }
  if (minne.namn) $('namn').value = minne.namn;
  rita(); hamta();
})();
