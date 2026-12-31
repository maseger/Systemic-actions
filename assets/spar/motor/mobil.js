/* Spelmotorn: mobilen. Gemensam för alla spår. Ansluter med namn och skickar svar. Vet inga rätta svar. */
(function () {
  var P = window.SPAR, S = P.S;
  var $ = function (id) { return document.getElementById(id); };
  var kod = (new URLSearchParams(location.search).get('k') || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
  var distans = /[?&]distans\b/.test(location.search);   // spelar från en annan plats och ser inte tv:n
  function egenSkarm() { return !!(lage && (lage.mobil || distans)); }
  var LS = P.slug + '-' + kod, minne = {};
  try { minne = JSON.parse(localStorage.getItem(LS) || '{}'); } catch (e) {}
  function spara() { try { localStorage.setItem(LS, JSON.stringify(minne)); } catch (e) {} }
  var lage = null, delat = false, forskjutning = Infinity, visadOmgang = 0, autoSkickad = 0;
  var FALT = ['ta', 'tb', 'tc'];

  function visa(vy) { ['v-namn', 'v-vanta', 'v-plats', 'v-tre'].forEach(function (v) { $(v).hidden = v !== vy; }); }
  function delnamn() { return lage.del > 10 ? S('Bonusdel', 'Bonus part') : S('Del ', 'Part ') + lage.del + S(' av 10', ' of 10'); }
  function fel(t) { $('fel').textContent = t || ''; }
  function skicka(rader) { return Jul.rest('vretasparet_svar', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify(rader) }); }

  if (!kod) { visa('v-vanta'); $('halsning').textContent = S('Ingen spelkod', 'No game code'); $('vantetext').textContent = S('Skanna QR-koden på skärmen en gång till.', 'Scan the QR code on the screen once more.'); return; }

  SparLag.form($('f-namn'), $('namn'));
  $('f-namn').addEventListener('submit', function (e) {
    e.preventDefault();
    var n = $('namn').value.trim().slice(0, 24); if (!n) return;
    if (lage && lage.vard && lage.vard.toLowerCase() === n.toLowerCase()) { fel(S('Spelledaren heter också så. Lägg till en bokstav.', 'The host has the same name. Add a letter.')); return; }
    skicka({ kod: kod, spelare: n, typ: 'anslut' })
      .then(function () { minne.namn = n; spara(); fel(''); rita(); })
      .catch(function () { fel(S('Det gick inte att ansluta. Försök igen.', 'Could not join. Try again.')); });
  });

  /* Vart är vi på väg? Ett svar, byte kostar en poäng. */
  $('f-svar').addEventListener('submit', function (e) {
    e.preventDefault();
    if (!lage || lage.fas !== 'plats' || !lage.oppen || lage.paus) return;
    var s = $('svar').value.trim().slice(0, 80); if (!s) return;
    var o = lage.omgang, k = 'o' + o, tidigare = minne[k];
    if (tidigare && tidigare.svar.toLowerCase() === s.toLowerCase()) { fel(S('Det är samma svar som du redan har.', 'That is the same answer you already have.')); return; }
    $('skicka').disabled = true;
    skicka({ kod: kod, spelare: minne.namn, typ: 'svar', omgang: o, niva: lage.niva, svar: s })
      .then(function () { minne[k] = { svar: s, niva: lage.niva, byten: tidigare ? tidigare.byten + 1 : 0 }; spara(); $('svar').value = ''; fel(''); rita(); })
      .catch(function () { fel(S('Svaret kom inte fram. Försök igen.', 'The answer did not get through. Try again.')); })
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
    if (!rader.length) { if (!tyst) $('trestatus').textContent = sparat.skickat ? S('Inget nytt att skicka. Dina svar är inne.', 'Nothing new to send. Your answers are in.') : S('Skriv minst ett svar först.', 'Type at least one answer first.'); return Promise.resolve(); }
    $('skicka3').disabled = true;
    return skicka(rader)
      .then(function () { FALT.forEach(function (id, i) { if (nytt[i]) sparat[i] = nytt[i]; }); sparat.skickat = true; minne[k] = sparat; spara(); fel(''); $('trestatus').textContent = S('Skickat: ', 'Sent: ') + ['a', 'b', 'c'].filter(function (b, i) { return sparat[i]; }).join(', ') + '.'; })
      .catch(function () { fel(S('Svaren kom inte fram. Försök igen.', 'The answers did not get through. Try again.')); })
      .then(function () { $('skicka3').disabled = !(lage && lage.oppen && !lage.paus); });
  }
  $('f-tre').addEventListener('submit', function (e) { e.preventDefault(); skickaTre(false); });

  function tvNu() { return Date.now() - (isFinite(forskjutning) ? forskjutning : 0); }   // skärmens klocka, uppskattad
  function klocka() {
    if (!lage || lage.fas !== 'tre') return;
    var k = $('klocka');
    if (!lage.slutar) { k.textContent = lage.svarstid || 60; k.className = 'niva vantar'; $('klocktext').textContent = S('klockan startar när frågorna är upplästa', 'the clock starts when the questions have been read'); return; }
    if (lage.paus) { k.textContent = Math.ceil((lage.kvar || 0) / 1000); k.className = 'niva vantar'; $('klocktext').textContent = S('klockan står stilla', 'the clock is stopped'); return; }
    var kvar = Math.max(0, Math.ceil((lage.slutar - tvNu()) / 1000));
    k.textContent = kvar; k.className = 'niva'; $('klocktext').textContent = kvar ? S('sekunder kvar', 'seconds left') : S('tiden är ute', 'time is up');
    if (kvar <= 0 && autoSkickad !== lage.omgang) { autoSkickad = lage.omgang; skickaTre(true); FALT.forEach(function (id) { $(id).disabled = true; }); $('skicka3').disabled = true; }
  }
  setInterval(klocka, 250);

  function ritaPoang() {
    var p = $('poangpanel'), ol = $('poanglista'); p.hidden = !minne.namn; ol.textContent = '';
    var s = (lage && lage.stallning) || [];
    if (!s.length) { var li = document.createElement('li'); li.textContent = S('Inga poäng än.', 'No points yet.'); ol.appendChild(li); return; }
    s.forEach(function (x, i) {
      var li = document.createElement('li'), n = document.createElement('span'), b = document.createElement('b');
      n.textContent = (i + 1) + '. ' + x[0]; b.textContent = x[1]; if (minne.namn && x[0].toLowerCase() === minne.namn.toLowerCase()) li.className = 'jag';
      li.appendChild(n); li.appendChild(b); ol.appendChild(li);
    });
  }

  function gast(id, pa) {   // spelet har ingen stor skärm: visa bilden här
    var g = $(id), u = pa && egenSkarm() && lage.bild || ''; if (u && g.getAttribute('src') !== u) g.src = u; g.hidden = !u;
  }
  function rita() {
    ritaPoang(); var egen = !!(egenSkarm() && minne.namn);
    document.querySelector('main').classList.toggle('medbild', egen && lage.fas === 'plats'); document.querySelector('main').classList.toggle('medfacit', egen && lage.fas === 'facit');
    gast('gbild1', egen); gast('gbild2', egen && lage.fas === 'facit'); $('gledtrad').hidden = !(egen && lage.ledtrad); $('gledtrad').textContent = lage && lage.ledtrad || '';
    if (!minne.namn) { visa('v-namn'); return; }
    $('halsning').innerHTML = S('Hej <em></em>!', 'Hello <em></em>!'); $('halsning').querySelector('em').textContent = minne.namn;
    var fas = lage && lage.fas; $('pausrad').hidden = !(lage && lage.paus);
    if (fas === 'plats') {
      visa('v-plats');
      var o = lage.omgang, m = minne['o' + o];
      $('platsrubrik').textContent = delnamn() + S(' · Vart är vi på väg?', ' · Where are we going?');
      $('svar').placeholder = SparLag.rad(lage.del, 0);
      $('niva').textContent = lage.niva;
      $('skicka').disabled = $('svar').disabled = !lage.oppen || !!lage.paus;
      $('skicka').textContent = m ? S('Byt svar (−1 poäng)', 'Change answer (−1 point)') : S('Svara', 'Answer');
      $('mitt').hidden = !m;
      if (m) { $('mitt').innerHTML = S('Ditt svar: <b></b><br><span class="liten"></span>', 'Your answer: <b></b><br><span class="liten"></span>'); $('mitt').querySelector('b').textContent = m.svar;
        $('mitt').querySelector('span').textContent = S('Lämnat på ', 'Given at ') + m.niva + S(' poäng', ' points') + (m.byten ? ' · ' + m.byten + S(' byte', ' change') + (m.byten > 1 ? S('n', 's') : '') : ''); }
      return;
    }
    if (fas === 'tre') {
      visa('v-tre');
      $('trerubrik').textContent = delnamn() + S(' · Tre frågor', ' · Three questions');
      var q = lage.fragor || []; $('qa').textContent = q[0] || ''; $('qb').textContent = q[1] || ''; $('qc').textContent = q[2] || '';
      if (visadOmgang !== lage.omgang) {   // ny omgång: fyll i det som redan är skickat (om sidan laddats om), annars tomt
        visadOmgang = lage.omgang; var sp = minne['o' + lage.omgang] || {};
        FALT.forEach(function (id, i) { $(id).value = sp[i] || ''; $(id).placeholder = SparLag.rad(lage.del, i + 1); }); $('trestatus').textContent = sp.skickat ? S('Dina svar är inne. Du kan ändra dem.', 'Your answers are in. You can change them.') : ''; fel('');
      }
      if (autoSkickad === lage.omgang && lage.oppen && (lage.paus ? lage.kvar : lage.slutar - tvNu()) > 1500) autoSkickad = 0;   // spelledaren pausade eller gav mer tid just när klockan gick ut
      var oppen = !!lage.oppen && !lage.paus && autoSkickad !== lage.omgang;
      FALT.forEach(function (id) { $(id).disabled = !oppen; }); $('skicka3').disabled = !oppen;
      if (!lage.oppen) $('trestatus').textContent = egenSkarm() ? S('Tiden är ute. Svaren kommer strax.', 'Time is up. The answers are coming.') : S('Tiden är ute. Titta på skärmen.', 'Time is up. Look at the screen.');
      klocka(); return;
    }
    visa('v-vanta');
    var t = S('Du är med. Titta på skärmen, snart börjar resan.', 'You are in. Look at the screen, the journey starts soon.');
    if (fas === 'facit') t = S('Titta på skärmen: nu kommer svaret.', 'Look at the screen: here comes the answer.');
    if (fas === 'mellan' && lage.del) t = S('Gör dig redo för del ', 'Get ready for part ') + lage.del + '.';
    if (fas === 'slut') t = S('Resan är slut. Slutställningen står på skärmen.', 'The journey is over. The final standings are on the screen.');
    if (fas === 'slut' && !delat && window.SparDela) {
      var st = lage.stallning || [], i = -1; st.forEach(function (x, n) { if (x[0].toLowerCase() === minne.namn.toLowerCase()) i = n; });
      if (i >= 0) { delat = true; SparDela.visa($('dela'), { rubrik: minne.namn + ': ' + st[i][1] + S(' av ', ' of ') + SparDela.MAX + S(' poäng', ' points'), under: S('Plats ', 'Place ') + (i + 1) + S(' av ', ' of ') + st.length + S(' i sällskapet', ' in the group'),
        text: S('Jag fick ', 'I scored ') + st[i][1] + S(' av ', ' of ') + SparDela.MAX + S(' poäng i ', ' points on ') + P.namn + S(', en ', ', a ') + P.resa + S('. Prova själv:', '. Try it yourself:') }); if (window.SparPass) SparPass.visa($('dela'), P.slug, Number(st[i][1])); if (window.SparUtmana) SparUtmana.visa($('dela'), minne.namn, Number(st[i][1])); }
    }
    if (fas !== 'slut') { $('dela').hidden = true; delat = false; if ($('passrad')) $('passrad').hidden = true; if ($('utmana')) $('utmana').hidden = true; }
    if (egen) {   // ingen stor skärm att titta på
      if (fas === 'lobby') t = S('Du är med. Resan börjar när alla är här.', 'You are in. The journey starts when everyone is here.');
      if (fas === 'facit') t = (lage.facit || []).join('\n');
      if (fas === 'slut') t = S('Resan är slut. Öppna Visa poäng här nedanför för slutställningen.', 'The journey is over. Open Show points below for the final standings.');
      if (fas === 'facit') $('halsning').textContent = S('Rätt svar', 'Correct answer');
    }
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
