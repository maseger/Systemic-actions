/* The Los Angeles Trail: mobilen. Ansluter med namn och skickar svar. Vet inga rätta svar. */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var kod = (new URLSearchParams(location.search).get('k') || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
  var LS = 'los-angeles-trail-' + kod, minne = {};
  try { minne = JSON.parse(localStorage.getItem(LS) || '{}'); } catch (e) {}
  function spara() { try { localStorage.setItem(LS, JSON.stringify(minne)); } catch (e) {} }
  var lage = null, delat = false, forskjutning = Infinity, visadOmgang = 0, autoSkickad = 0;
  var FALT = ['ta', 'tb', 'tc'];

  function visa(vy) { ['v-namn', 'v-vanta', 'v-plats', 'v-tre'].forEach(function (v) { $(v).hidden = v !== vy; }); }
  function fel(t) { $('fel').textContent = t || ''; }
  function skicka(rader) { return Jul.rest('vretasparet_svar', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify(rader) }); }

  if (!kod) { visa('v-vanta'); $('halsning').textContent = 'No game code'; $('vantetext').textContent = 'Scan the QR code on the screen once more.'; return; }

  $('f-namn').addEventListener('submit', function (e) {
    e.preventDefault();
    var n = $('namn').value.trim().slice(0, 24); if (!n) return;
    skicka({ kod: kod, spelare: n, typ: 'anslut' })
      .then(function () { minne.namn = n; spara(); fel(''); rita(); })
      .catch(function () { fel('Could not join. Try again.'); });
  });

  /* Vart är vi på väg? Ett svar, byte kostar en poäng. */
  $('f-svar').addEventListener('submit', function (e) {
    e.preventDefault();
    if (!lage || lage.fas !== 'plats' || !lage.oppen) return;
    var s = $('svar').value.trim().slice(0, 80); if (!s) return;
    var o = lage.omgang, k = 'o' + o, tidigare = minne[k];
    if (tidigare && tidigare.svar.toLowerCase() === s.toLowerCase()) { fel('That is the same answer you already have.'); return; }
    $('skicka').disabled = true;
    skicka({ kod: kod, spelare: minne.namn, typ: 'svar', omgang: o, niva: lage.niva, svar: s })
      .then(function () { minne[k] = { svar: s, niva: lage.niva, byten: tidigare ? tidigare.byten + 1 : 0 }; spara(); $('svar').value = ''; fel(''); rita(); })
      .catch(function () { fel('The answer did not get through. Try again.'); })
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
    if (!rader.length) { if (!tyst) $('trestatus').textContent = sparat.skickat ? 'Nothing new to send. Your answers are in.' : 'Type at least one answer first.'; return Promise.resolve(); }
    $('skicka3').disabled = true;
    return skicka(rader)
      .then(function () { FALT.forEach(function (id, i) { if (nytt[i]) sparat[i] = nytt[i]; }); sparat.skickat = true; minne[k] = sparat; spara(); fel(''); $('trestatus').textContent = 'Sent: ' + ['a', 'b', 'c'].filter(function (b, i) { return sparat[i]; }).join(', ') + '.'; })
      .catch(function () { fel('The answers did not get through. Try again.'); })
      .then(function () { $('skicka3').disabled = !(lage && lage.oppen); });
  }
  $('f-tre').addEventListener('submit', function (e) { e.preventDefault(); skickaTre(false); });

  function tvNu() { return Date.now() - (isFinite(forskjutning) ? forskjutning : 0); }   // skärmens klocka, uppskattad
  function klocka() {
    if (!lage || lage.fas !== 'tre') return;
    var k = $('klocka');
    if (!lage.slutar) { k.textContent = lage.svarstid || 60; k.className = 'niva vantar'; $('klocktext').textContent = 'the clock starts when the questions have been read'; return; }
    var kvar = Math.max(0, Math.ceil((lage.slutar - tvNu()) / 1000));
    k.textContent = kvar; k.className = 'niva'; $('klocktext').textContent = kvar ? 'seconds left' : 'time is up';
    if (kvar <= 0 && autoSkickad !== lage.omgang) { autoSkickad = lage.omgang; skickaTre(true); FALT.forEach(function (id) { $(id).disabled = true; }); $('skicka3').disabled = true; }
  }
  setInterval(klocka, 250);

  function ritaPoang() {
    var p = $('poangpanel'), ol = $('poanglista'); p.hidden = !minne.namn; ol.textContent = '';
    var s = (lage && lage.stallning) || [];
    if (!s.length) { var li = document.createElement('li'); li.textContent = 'No points yet.'; ol.appendChild(li); return; }
    s.forEach(function (x, i) {
      var li = document.createElement('li'), n = document.createElement('span'), b = document.createElement('b');
      n.textContent = (i + 1) + '. ' + x[0]; b.textContent = x[1]; if (minne.namn && x[0].toLowerCase() === minne.namn.toLowerCase()) li.className = 'jag';
      li.appendChild(n); li.appendChild(b); ol.appendChild(li);
    });
  }

  function rita() {
    ritaPoang();
    if (!minne.namn) { visa('v-namn'); return; }
    $('halsning').innerHTML = 'Hello <em></em>!'; $('halsning').querySelector('em').textContent = minne.namn;
    var fas = lage && lage.fas;
    if (fas === 'plats') {
      visa('v-plats');
      var o = lage.omgang, m = minne['o' + o];
      $('platsrubrik').textContent = 'Part ' + lage.del + ' of 10 · Where are we going?';
      $('niva').textContent = lage.niva;
      $('skicka').disabled = !lage.oppen; $('svar').disabled = !lage.oppen;
      $('skicka').textContent = m ? 'Change answer (−1 point)' : 'Answer';
      $('mitt').hidden = !m;
      if (m) { $('mitt').innerHTML = 'Your answer: <b></b><br><span class="liten"></span>'; $('mitt').querySelector('b').textContent = m.svar;
        $('mitt').querySelector('span').textContent = 'Given at ' + m.niva + ' points' + (m.byten ? ' · ' + m.byten + ' change' + (m.byten > 1 ? 's' : '') : ''); }
      return;
    }
    if (fas === 'tre') {
      visa('v-tre');
      $('trerubrik').textContent = 'Part ' + lage.del + ' of 10 · Three questions';
      var q = lage.fragor || []; $('qa').textContent = q[0] || ''; $('qb').textContent = q[1] || ''; $('qc').textContent = q[2] || '';
      if (visadOmgang !== lage.omgang) {   // ny omgång: fyll i det som redan är skickat (om sidan laddats om), annars tomt
        visadOmgang = lage.omgang; var sp = minne['o' + lage.omgang] || {};
        FALT.forEach(function (id, i) { $(id).value = sp[i] || ''; }); $('trestatus').textContent = sp.skickat ? 'Your answers are in. You can change them.' : ''; fel('');
      }
      var oppen = !!lage.oppen && autoSkickad !== lage.omgang;
      FALT.forEach(function (id) { $(id).disabled = !oppen; }); $('skicka3').disabled = !oppen;
      if (!lage.oppen) $('trestatus').textContent = 'Time is up. Look at the screen.';
      klocka(); return;
    }
    visa('v-vanta');
    var t = 'You are in. Look at the screen, the journey starts soon.';
    if (fas === 'facit') t = 'Look at the screen: here comes the answer.';
    if (fas === 'mellan' && lage.del) t = 'Get ready for part ' + lage.del + '.';
    if (fas === 'slut') t = 'The journey is over. The final standings are on the screen.';
    if (fas === 'slut' && !delat && window.LosAngelesDela) {
      var st = lage.stallning || [], i = -1; st.forEach(function (x, n) { if (x[0].toLowerCase() === minne.namn.toLowerCase()) i = n; });
      if (i >= 0) { delat = true; LosAngelesDela.visa($('dela'), { rubrik: minne.namn + ': ' + st[i][1] + ' of ' + LosAngelesDela.MAX + ' points', under: 'Place ' + (i + 1) + ' of ' + st.length + ' in the group',
        text: 'I scored ' + st[i][1] + ' of ' + LosAngelesDela.MAX + ' points on The Los Angeles Trail, a quiz journey through Los Angeles, from the old plaza and Broadway to the Hollywood Hills and the sea. Try it yourself:' }); }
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
