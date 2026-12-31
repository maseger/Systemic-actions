/* Skol- och föreningspaketet: skriver ut ett helt spår på papper. Frågorna hämtas ur spårets eget paket, så bladen följer alltid spelet.
   Adress: /skolpaket?spar=<slug>&sprak=sv|en. Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var q = new URLSearchParams(location.search), l = q.get('sprak') === 'en' ? 'en' : 'sv', S = function (a, b) { return l === 'sv' ? a : b; }, blad = document.getElementById('blad'), besked = document.getElementById('skolbesked'), O = null, omgang = 0;
  var DELAR = [['ledare', S('Ledarblad: så går det till', 'Leader’s sheet: how it works')], ['las', S('Ledtrådar, frågor och facit att läsa upp', 'Clues, questions and answers to read aloud')], ['svar', S('Svarsblad, ett per lag', 'Answer sheet, one per team')], ['fragor', S('Frågeblad utan facit, ett per lag', 'Question sheet without answers, one per team')], ['karta', S('Karta och facit', 'Map and answers')], ['eget', S('Gör ett eget spår', 'Make your own trail')]];
  document.documentElement.lang = l; document.title = S('Skol- och föreningspaket', 'School and club package') + ' · Sverigespåret';
  function el(t, x, c) { var e = document.createElement(t); if (x != null) e.textContent = x; if (c) e.className = c; return e; }
  function in_(p) { for (var i = 1; i < arguments.length; i++) p.appendChild(arguments[i]); return p; }
  function lista(t, rader) { var o = el(t); rader.forEach(function (r) { o.appendChild(el('li', r)); }); return o; }
  function ren(s) { return String(s).replace(/\s*\|\s*$/, ''); }

  /* Valen */
  var v = document.getElementById('val'), hem = el('nav', null, 'sprak'), a1 = el('a', S('Alla spår', 'All trails')), a2 = el('a', S('In English', 'På svenska')), f = el('form', null, 'onskan tipsform skolval'), val = el('select'), et = el('label', S('Spår', 'Trail')), fs = el('fieldset'), kn = el('button', S('Skriv ut', 'Print'), 'knapp');
  a1.href = '/sverigesparet' + S('', '/en'); a2.lang = S('en', 'sv'); in_(hem, a1, a2); val.id = 'skolspar'; et.htmlFor = 'skolspar'; kn.type = 'submit'; kn.disabled = true; fs.appendChild(el('legend', S('Vad ska med?', 'What should be included?')));
  DELAR.forEach(function (d) { var i = el('input'), lb = el('label'); i.type = 'checkbox'; i.checked = true; i.value = d[0]; in_(lb, i, el('span', d[1])); fs.appendChild(lb); i.addEventListener('change', function () { var b = document.querySelectorAll('[data-del="' + d[0] + '"]'); [].forEach.call(b, function (x) { x.hidden = !i.checked; }); kn.disabled = !fs.querySelector(':checked'); }); });
  in_(f, et, val, fs, el('p', S('Bladen skrivs ut på A4. Ett svarsblad och ett frågeblad behövs per lag, så skriv ut fler av dem.', 'The sheets are printed on A4. Each team needs one answer sheet and one question sheet, so print extra copies of those.'), 'not'), kn);
  in_(v, hem, el('p', S('För klassrummet, föreningen och träffpunkten', 'For classrooms, clubs and meeting places'), 'mono kicker'), el('h1', S('Skol- och föreningspaket', 'School and club package')), el('p', S('Ett helt spår på papper, utan skärmar och inloggning. Läs ledtrådarna högt, låt lagen gissa och prata om platserna efteråt.', 'A whole trail on paper, without screens or accounts. Read the clues aloud, let the teams guess and talk about the places afterwards.'), 'ingress'), f);
  function adress() { var s = '?spar=' + val.value + '&sprak='; history.replaceState(null, '', s + l); a2.href = s + S('en', 'sv'); }
  f.addEventListener('submit', function (e) { e.preventDefault(); window.print(); });

  /* Bladen */
  function nytt(del, rubrik, over) { var b = el('section', null, 'blad'); b.dataset.del = del; b.hidden = !fs.querySelector('[value="' + del + '"]').checked; if (over) b.appendChild(el('p', over, 'hogst')); b.appendChild(el('h2', rubrik)); blad.appendChild(b); return b; }
  function fot(b) { b.appendChild(el('p', 'sverigesparet.com · Direction, Ideas, text and design by MS, editing and generation by AI', 'fot')); }
  function laget() { return in_(el('p', null, 'lagrad'), el('span', S('Lag:', 'Team:')), el('span', S('Datum:', 'Date:'))); }
  function rita(P, D, K) {
    var n = l === 'en' && P.andra && P.andra.sprak === 'en' ? P.andra.namn : P.namn, b, t; blad.textContent = '';
    b = nytt('ledare', S('Så leder du ', 'How to lead ') + n, S('Ledarblad', 'Leader’s sheet'));
    in_(b, el('p', S('Resan går till tio platser. Till varje plats hör fem ledtrådar, från svår till lätt, och tre frågor. Räkna med ungefär en timme. Har ni kortare tid tar ni fem platser.', 'The journey visits ten places. Each place has five clues, from hard to easy, and three questions. Allow about an hour. If you have less time, use five places.')),
      el('h3', S('Före', 'Before')), lista('ul', [S('Dela in gruppen i lag med tre till fem i varje.', 'Divide the group into teams of three to five.'), S('Ge varje lag ett svarsblad och en penna. Spara frågebladen tills vidare.', 'Give each team an answer sheet and a pen. Keep the question sheets for now.')]),
      el('h3', S('Vart är vi på väg?', 'Where are we going?')), lista('ol', [S('Läs ledtråden för 10 poäng högt, två gånger. Vänta en halv minut.', 'Read the 10-point clue aloud, twice. Wait half a minute.'), S('Ett lag som tror sig veta skriver platsen och ringar in poängen. Då är svaret låst.', 'A team that thinks it knows writes the place and circles the points. The answer is then locked.'), S('Fortsätt med 8, 6, 4 och 2 poäng tills alla lag har svarat.', 'Go on with 8, 6, 4 and 2 points until every team has answered.'), S('Berätta svaret. Rätt plats ger poängen som är inringad, fel plats ger noll.', 'Tell them the answer. The right place gives the circled points, a wrong place gives none.')]),
      el('h3', S('Tre frågor om platsen', 'Three questions about the place')), el('p', S('Läs upp frågorna a, b och c. Lagen har en minut på sig. Varje rätt svar ger ett poäng. Fråga c är en ordlek med ett långt hopp, så uppmuntra fantasin. En hel resa kan ge 130 poäng.', 'Read questions a, b and c aloud. The teams have one minute. Each right answer gives one point. Question c is a wordplay with a long jump, so encourage some imagination. A whole journey can give 130 points.')),
      el('h3', S('Andra sätt att använda bladen', 'Other ways to use the sheets')), lista('ul', [S('Promenad: sätt upp frågebladet i tio delar längs en slinga ute.', 'Walk: cut the question sheet into ten parts and put them up along a loop outdoors.'), S('Lättare: börja på ledtråden för 6 poäng och låt lagen söka svaren på b i en bok eller på nätet.', 'Easier: start with the 6-point clue and let the teams look up the answers to b.'), S('Med skärm: samma resa finns med uppläsning och bilder på ', 'With a screen: the same journey has narration and pictures at ') + 'systemicactions.com/' + P.slug + '.']),
      el('h3', S('Prata efteråt', 'Talk afterwards')), lista('ul', [S('Vilken av platserna skulle ni helst åka till, och varför?', 'Which of the places would you most like to visit, and why?'), S('Vilken ledtråd avslöjade mest? Hur hade ni själva skrivit den?', 'Which clue gave away the most? How would you have written it?'), S('Vad i er egen trakt borde fler känna till?', 'What in your own area should more people know about?')])); fot(b);

    b = nytt('las', n + S(': läs högt', ': read aloud'), S('Bara för ledaren: här står alla svar', 'For the leader only: all the answers are here'));
    D.forEach(function (d, i) {
      var u = el('div', null, 'upplasning'), h = el('h3', (i + 1) + '. ' + ren(d.plats)); t = el('table'); var tb = el('tbody'); t.appendChild(tb);
      [10, 8, 6, 4, 2].forEach(function (x) { tb.appendChild(in_(el('tr'), el('td', x), el('td', d.steg[x]))); });
      d.fragor.forEach(function (x, j) { var td = el('td', x.q + ' '); td.appendChild(el('span', ren(x.facit), 'svar')); tb.appendChild(in_(el('tr', null, 'fr'), el('td', 'abc'[j]), td)); });
      b.appendChild(in_(u, h, t));
    }); fot(b);

    b = nytt('svar', S('Svarsblad', 'Answer sheet'), n); b.appendChild(laget()); t = el('table', null, 'rutnat'); var th = el('tr');
    [['', 'nr'], [S('Vart är vi på väg?', 'Where are we going?')], [S('Ringa in', 'Circle'), 'p'], ['a'], ['b'], ['c'], [S('Poäng', 'Points'), 's']].forEach(function (x) { th.appendChild(el('th', x[0], x[1])); }); t.appendChild(in_(el('thead'), th)); var kropp = el('tbody'); t.appendChild(kropp);
    D.forEach(function (d, i) { kropp.appendChild(in_(el('tr'), el('td', i + 1, 'nr'), el('td'), el('td', '10 · 8 · 6 · 4 · 2', 'niv'), el('td'), el('td'), el('td'), el('td'))); }); in_(b, t); b.appendChild(el('p')); b.appendChild(el('p', S('Summa: ', 'Total: ') + '______ / 130')); fot(b);

    b = nytt('fragor', S('Tre frågor om varje plats', 'Three questions about each place'), n + S(' · dela ut när platserna är avslöjade', ' · hand out once the places have been revealed')); b.appendChild(laget());
    D.forEach(function (d, i) { var u = el('div', null, 'frageblock'); u.appendChild(el('h3', S('Plats ', 'Place ') + (i + 1))); d.fragor.forEach(function (x, j) { u.appendChild(el('p', 'abc'[j] + ') ' + x.q)); u.appendChild(el('span', null, 'linje')); }); b.appendChild(u); }); fot(b);

    b = nytt('karta', S('Här har vi varit', 'Where we have been'), n + S(' · karta och facit', ' · map and answers'));
    if (K && K.punkter) { var r = el('div', null, 'skolkarta'), im = el('img'); r.style.aspectRatio = K.forhallande; r.style.width = Math.min(100, K.forhallande * 80) + '%'; im.src = '/assets/' + P.slug + '/bild/' + K.bild + '.jpg?v=' + P.v; im.alt = S('Karta över platserna', 'Map of the places'); r.appendChild(im); D.forEach(function (d, i) { var p = K.punkter[i], m = el('b', i + 1); m.style.left = p[0] + '%'; m.style.top = p[1] + '%'; r.appendChild(m); }); in_(b, r, el('p', S('Karta: ', 'Map: ') + 'Stamen Design, CC BY 4.0 · data © OpenStreetMap', 'hogst')); }
    var fa = el('ol', null, 'tvaspalt'); D.forEach(function (d) { var li = el('li', null); li.appendChild(el('strong', ren(d.plats))); li.appendChild(el('span', ': ' + d.fragor.map(function (x, j) { return 'abc'[j] + ') ' + ren(x.facit); }).join(', '))); fa.appendChild(li); }); b.appendChild(fa); fot(b);

    b = nytt('eget', S('Gör ett eget spår', 'Make your own trail'), S('En plats per blad. Lägg ihop bladen, så har ni en resa genom er egen trakt.', 'One place per sheet. Put the sheets together and you have a journey through your own area.')); b.appendChild(laget());
    in_(b, el('h3', S('Vår plats', 'Our place')), el('span', null, 'linje'), el('h3', S('Fem ledtrådar, den svåraste först', 'Five clues, the hardest first'))); [10, 8, 6, 4, 2].forEach(function (x) { b.appendChild(el('p', x + S(' poäng', ' points'))); b.appendChild(el('span', null, 'linje')); });
    b.appendChild(el('h3', S('Tre frågor med svar', 'Three questions with answers'))); ['a)', 'b)', S('c) en ordlek på platsens namn', 'c) a wordplay on the name of the place')].forEach(function (x) { b.appendChild(el('p', x)); b.appendChild(el('span', null, 'linje')); });
    in_(b, el('h3', S('Var hittade vi uppgifterna?', 'Where did we find the facts?')), el('span', null, 'linje')); fot(b);
    kn.disabled = !fs.querySelector(':checked'); besked.textContent = '';
  }
  function skript(u) { return new Promise(function (ok, nej) { var s = document.createElement('script'); s.src = u; s.onload = ok; s.onerror = function () { s.remove(); nej(); }; document.head.appendChild(s); }); }
  function hamta() {
    var slug = val.value, nr = ++omgang, P; adress(); kn.disabled = true; besked.textContent = S('Hämtar bladen …', 'Loading the sheets …');
    fetch('/assets/' + slug + '/paket.json', { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (p) {
      P = p; var A = '/assets/' + slug + '/', en = l === 'en' && p.andra && p.andra.sprak === 'en';
      return skript(A + (en ? 'innehall.en.js' : 'innehall.js') + '?v=' + p.v).then(function () { return skript(A + 'karta.js?v=' + p.v).catch(function () {}); }).then(function () { return !en && l === 'en'; });
    }).then(function (saknas) { if (nr !== omgang) return; rita(P, window[P.pfx + '_DELAR'].slice(0, 10), window[P.pfx + '_KARTA']); if (saknas) besked.textContent = 'The questions for this trail are only available in Swedish so far.'; })
      .catch(function () { if (nr === omgang) { blad.textContent = ''; besked.textContent = S('Bladen gick inte att hämta. Ladda om sidan.', 'The sheets could not be loaded. Please reload the page.'); } });
  }
  fetch('/assets/startsidor/orter.json').then(function (r) { return r.json(); }).then(function (o) {
    O = o; Object.keys(o).sort(function (a, b) { return o[a].ort.localeCompare(o[b].ort, 'sv'); }).forEach(function (k) { var x = new Option(o[k].ort, k); x.lang = 'sv'; val.appendChild(x); });
    val.value = o[q.get('spar')] ? q.get('spar') : 'vretasparet'; hamta();
  }).catch(function () { besked.textContent = S('Sidan laddades inte helt. Ladda om den.', 'This page did not load completely. Please reload it.'); });
  val.addEventListener('change', hamta);
})();
