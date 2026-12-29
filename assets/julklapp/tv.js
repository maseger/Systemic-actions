/* Julspåret: skärmen (TV). Styr spelet, läser upp ledtrådar, räknar poäng.
   Poäng: nivån (10, 8, 6, 4, 2) när det sista svaret lämnades, om det är rätt, minus 1 per byte av svar. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var LJUD = '/assets/julklapp/ljud/';
  var NIVAER = [10, 8, 6, 4, 2];
  var PROV = /[?&]prov\b/.test(location.search);   // snabb genomkörning utan ljud, för test
  var TANKE0 = PROV ? 1500 : 5000, TANKESTEG = PROV ? 1000 : 5000;
  /* Tempo: betänketiden efter varje ledtråd är 5, 10 eller 15 sekunder och går att byta när som helst i sidhuvudet. */
  var fart = 0; try { fart = Number(localStorage.getItem('julsparet-fart')) || 0; } catch (e) {} if (!(fart >= 0 && fart <= 2)) fart = 0;
  function tanketid() { return TANKE0 + fart * TANKESTEG; }

  /* ---------- Innehåll ---------- */
  /* Bilder: { img } = ChatGPT-bild i /assets/julklapp/bild/, { foto } = fritt foto från Wikimedia Commons (med byline), sträng = tecknad i kod. */
  var W = 'https://upload.wikimedia.org/wikipedia/commons/thumb/';
  var NATT = W + '8/88/Sergels_torg_November_2025_01.jpg/1280px-Sergels_torg_November_2025_01.jpg', NATTKRED = 'Foto: ArildV, CC BY-SA 4.0, Wikimedia Commons';
  var RESOR = {
    1: {
      rubrik: 'Del 1 · Vart är vi på väg?',
      ratt: function (s) { return /kulturhus|stadsteater|stads teater|sergel|plattan/.test(s); },
      steg: {
        10: { ljud: 'p10', sek: 14.5, text: 'Huset vi söker ritades för konsten, men lånades först ut till folkets valda, som blev kvar i tolv år. Utanför står åttio tusen glasbitar staplade till en pelare av ljus.', bilder: [{ img: 'plenum', reserv: 'plenum' }, 'pelare'] },
        8: { ljud: 'p8', sek: 10.6, text: 'Platsen har fått sitt namn av en skulptör som hade sin ateljé här på 1700-talet. Husets arkitekt hette Celsing. Inte Celsius.', bilder: [{ img: 'atelje', reserv: 'byst' }, 'termometer'] },
        6: { ljud: 'p6', sek: 11.5, text: 'Här spelas schack på bottenvåningen, och längst in väntar Stora scenen. Teatern som bor här föddes 1960 och flyttade in trettio år senare.', bilder: ['schack', 'rida'] },
        4: { ljud: 'p4', sek: 10.4, text: 'Marken utanför är svartvit och mönstrad i trianglar. Stockholmarna kallar den Plattan, och under den möts alla tunnelbanans linjer.', bilder: [{ foto: W + '9/99/Kulturhuset_and_Kristallvertikalaccent%2C_Sergels_Torg.jpg/1280px-Kulturhuset_and_Kristallvertikalaccent%2C_Sergels_Torg.jpg', kred: 'Foto: Rohan Pinto, CC BY-SA 4.0, Wikimedia Commons', reserv: 'trianglar' }, 'linjer'] },
        2: { ljud: 'p2', sek: 9.0, text: 'Kliv av vid T-Centralen och gå upp mot Sergels torg. Huset är stadens kulturhus, och teatern är stadens egen.', bilder: ['skylt', { foto: W + 'f/f0/Sergels_Torg.jpg/1280px-Sergels_Torg.jpg', kred: 'Foto: kallerna, CC BY-SA 3.0, Wikimedia Commons', reserv: 'glashus' }, { foto: NATT, kred: NATTKRED, reserv: 'glashus' }] }
      }
    },
    2: {
      rubrik: 'Del 1 · Vad är julklappen?',
      ratt: function (s) { return /superstar|super star|jesus chr|jesus kr|\bjcs\b/.test(s); },
      steg: {
        10: { ljud: 'm10', sek: 13.7, text: 'Det vi söker föddes som en brun dubbel-LP 1970, eftersom ingen ville sätta upp det på scen. Huvudrollen sjöngs av en hårdrockare som senare sjöng om rök på vattnet.', bilder: [{ img: 'vinyl', reserv: 'vinyl' }, 'rok'] },
        8: { ljud: 'm8', sek: 11.8, text: 'Berättelsen rymmer sju dagar, sedda genom ögonen på den som historien har kallat förrädare. Två unga engelsmän skrev den. En Andrew och en Tim.', bilder: ['sju', { img: 'mynt', reserv: 'mynt' }, 'at'] },
        6: { ljud: 'm6', sek: 10.6, text: 'När verket kom till Sverige 1972 sjöng en blivande ABBA-stjärna den kvinnliga huvudrollen. Hon undrade vart kärleken skulle föra.', bilder: ['sjuttiotva', 'stjarnor'] },
        4: { ljud: 'm4', sek: 10.5, text: 'I vinter spelas det på Stora scenen, med Magnus Uggla som kung Herodes. Det är rock, det är opera, och det slutar på ett kors.', bilder: [{ img: 'krona', reserv: 'krona' }, 'rockopera', { img: 'kors', reserv: 'kors' }] },
        2: { ljud: 'm2', sek: 10.1, text: 'Julklappen är en kväll på musikal. Titeln är tre ord: ett förnamn, ett efternamn, och superstjärna på engelska.', bilder: ['treord'] }
      }
    },
    3: {
      rubrik: 'Del 2 · Vart är vi på väg?',
      ratt: function (s) { return /hultsfred|hultfred/.test(s); },
      steg: {
        10: { ljud: 'h10', sek: 10, text: 'Orten vi söker växte upp kring en järnvägsknut. Men soldater hade övat på slätten här i över tvåhundra år innan tågen kom.', bilder: ['knut', 'talt'] },
        8: { ljud: 'h8', sek: 9, text: 'Härifrån går en smalspårig järnväg hela vägen ut till kusten och Västervik. Sjön intill heter Hulingen.', bilder: ['smalspar', 'sjo'] },
        6: { ljud: 'h6', sek: 9, text: 'I över tjugo somrar var det här platsen för en av Sveriges största rockfestivaler, alldeles vid sjökanten.', bilder: ['scenljus', 'sjo'] },
        4: { ljud: 'h4', sek: 7, text: 'Vi är i Småland, i Kalmar län, ett par mil från Astrid Lindgrens Vimmerby.', bilder: ['smaland'] },
        2: { ljud: 'h2', sek: 5, text: 'Ortens namn börjar på Hult, och slutar på fred.', bilder: ['hultfred'] }
      }
    },
    4: {
      rubrik: 'Del 2 · Vem söker vi?',
      ratt: function (s) { return /lundwall|lundvall|lundwal|lundval/.test(s); },
      steg: {
        10: { ljud: 'b10', sek: 10, text: 'Vi söker en man vars smålom hänger på ett museum i Wisconsin, och vars lommar har blivit Ålands vackraste frimärken.', bilder: ['frimarke', 'sjo'] },
        8: { ljud: 'b8', sek: 9, text: 'Han gick på Skånska målarskolan och på Beckmans, och hade i många år sin ateljé i Vallentuna, utanför Stockholm.', bilder: ['skolor', 'pensel'] },
        6: { ljud: 'b6', sek: 9, text: 'Han föddes 1953 på orten vi just besökte, och har flyttat hem igen. Ateljén ligger på en gammal gård.', bilder: ['femtiotre'] },
        4: { ljud: 'b4', sek: 10, text: 'Han räknas som en av Sveriges främsta djur- och naturmålare. Fåglar i akvarell och olja är hans signum, och i höstas kom hans nya bok.', bilder: ['pensel', 'frimarke'] },
        2: { ljud: 'b2', sek: 8, text: 'Förnamnet är bara två bokstäver: B och O. Efternamnet börjar som en lund, och slutar som en vall.', bilder: ['bolund'] }
      }
    }
  };

  /* ---------- Bilder: tecknade i kod (SVG), 400 × 250 ---------- */
  var C = '#E0A57A', P = '#F1EDE4', M = '#2E5548', N = '#0F211B', F = '#183229';
  function svg(inne, bg) {
    return '<svg viewBox="0 0 400 250" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">' +
      '<rect width="400" height="250" fill="' + (bg || N) + '"/>' + inne + '</svg>';
  }
  function txt(t, y, s, f) { return '<text x="200" y="' + y + '" text-anchor="middle" font-family="Newsreader, Georgia, serif" font-size="' + (s || 22) + '" fill="' + (f || P) + '">' + t + '</text>'; }
  function upprepa(n, fn) { var s = ''; for (var i = 0; i < n; i++) s += fn(i); return s; }
  var BILD = {
    plenum: function () {
      var s = '';
      for (var r = 0; r < 5; r++) { var n = 9 + r * 4; for (var i = 0; i < n; i++) { var a = Math.PI * (i + 0.5) / n, R = 50 + r * 22;
        s += '<circle cx="' + (200 - Math.cos(a) * R).toFixed(1) + '" cy="' + (190 - Math.sin(a) * R).toFixed(1) + '" r="5" fill="' + (r % 2 ? C : P) + '" opacity=".85"/>'; } }
      return svg(s + '<rect x="180" y="182" width="40" height="18" rx="3" fill="' + C + '"/>' + txt('12 år till låns', 232, 20));
    },
    pelare: function () {
      return svg('<defs><linearGradient id="g1" x1="0" x2="1"><stop offset="0" stop-color="#9fd4d0"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#9fd4d0"/></linearGradient>' +
        '<radialGradient id="g2"><stop offset="0" stop-color="#bfeee8" stop-opacity=".45"/><stop offset="1" stop-color="#bfeee8" stop-opacity="0"/></radialGradient></defs>' +
        '<ellipse cx="200" cy="120" rx="150" ry="130" fill="url(#g2)"/><rect x="189" y="14" width="22" height="206" fill="url(#g1)"/>' +
        upprepa(25, function (i) { return '<line x1="189" x2="211" y1="' + (22 + i * 8) + '" y2="' + (22 + i * 8) + '" stroke="#5fa8a2" stroke-width=".8"/>'; }) +
        '<ellipse cx="200" cy="222" rx="80" ry="9" fill="' + M + '"/>' + txt('80 000', 244, 18, C), '#0b1a1f');
    },
    byst: function () {
      return svg('<circle cx="200" cy="78" r="34" fill="' + P + '"/><path d="M150 168 q0 -52 50 -52 q50 0 50 52 z" fill="' + P + '"/><rect x="160" y="168" width="80" height="34" fill="' + C + '"/>' +
        '<rect x="146" y="202" width="108" height="10" fill="' + C + '"/><path d="M290 60 l34 34 -8 8 -34 -34 z" fill="' + C + '"/><path d="M276 46 l14 14 -8 8 z" fill="' + P + '"/>' + txt('1700-tal', 238, 20), F);
    },
    termometer: function () {
      return svg('<rect x="188" y="30" width="24" height="130" rx="12" fill="none" stroke="' + P + '" stroke-width="5"/><circle cx="200" cy="170" r="24" fill="#b5462f" stroke="' + P + '" stroke-width="5"/>' +
        '<rect x="196" y="80" width="8" height="80" fill="#b5462f"/><path d="M130 30 L270 200 M270 30 L130 200" stroke="' + C + '" stroke-width="9" stroke-linecap="round"/>' + txt('…ing, inte …ius', 236, 20));
    },
    schack: function () {
      var s = '';
      for (var y = 0; y < 4; y++) for (var x = 0; x < 6; x++) s += '<rect x="' + (80 + x * 40) + '" y="' + (40 + y * 40) + '" width="40" height="40" fill="' + ((x + y) % 2 ? M : P) + '"/>';
      return svg(s + '<g fill="' + N + '" stroke="' + C + '" stroke-width="3"><circle cx="220" cy="88" r="15"/><path d="M204 150 q16 -52 32 0 z"/><rect x="198" y="150" width="44" height="12" rx="3"/></g>' + txt('Bottenvåningen', 232, 20));
    },
    rida: function () {
      return svg('<rect x="40" y="26" width="320" height="170" fill="#1d0f0c"/><path d="M40 26 h120 q-30 80 -90 170 h-30z" fill="#8f2f23"/><path d="M360 26 h-120 q30 80 90 170 h30z" fill="#8f2f23"/>' +
        '<path d="M40 26 h320 v22 q-40 20 -80 0 q-40 20 -80 0 q-40 20 -80 0 q-40 20 -80 0z" fill="#b5462f"/>' + txt('1960 → 1990', 140, 34, C) + txt('Stora scenen', 232, 20));
    },
    trianglar: function () {
      var s = '';
      for (var y = 0; y < 6; y++) for (var x = 0; x < 10; x++) { var X = x * 40, Y = y * 42;
        s += '<path d="M' + X + ' ' + Y + ' h40 l-20 42z" fill="' + ((x + y) % 2 ? '#111' : '#f4f4f0') + '"/><path d="M' + (X + 40) + ' ' + Y + ' l20 42 h-40z" fill="' + ((x + y) % 2 ? '#f4f4f0' : '#111') + '"/>'; }
      return svg(s, '#777');
    },
    linjer: function () {
      return svg('<g fill="none" stroke-width="12" stroke-linecap="round"><path d="M20 40 Q200 120 380 60" stroke="#2f7f4f"/><path d="M30 210 Q200 110 370 200" stroke="#c0392b"/><path d="M200 10 V240" stroke="#2c6fb5"/></g>' +
        '<circle cx="200" cy="126" r="22" fill="' + P + '" stroke="' + N + '" stroke-width="6"/>' + txt('Här möts alla', 236, 20));
    },
    skylt: function () {
      return svg('<rect x="70" y="50" width="260" height="70" rx="10" fill="' + P + '"/>' + txt('T-Centralen', 97, 34, N) +
        '<path d="M200 205 V150 M180 168 l20 -22 20 22" fill="none" stroke="' + C + '" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' + txt('Uppgång Sergels torg', 236, 22, C), F);
    },
    glashus: function () {
      var s = '<rect x="50" y="50" width="300" height="150" fill="#16302b" stroke="' + P + '" stroke-width="3"/>';
      for (var y = 0; y < 5; y++) for (var x = 0; x < 12; x++) s += '<rect x="' + (56 + x * 24.5) + '" y="' + (56 + y * 29) + '" width="20" height="24" fill="' + ((x * 7 + y * 3) % 5 ? '#ffd58a' : '#9fd4d0') + '" opacity="' + (0.45 + ((x + y * 2) % 4) * 0.15) + '"/>';
      return svg(s + txt('Stadens kulturhus. Stadens teater.', 232, 20));
    },
    vinyl: function () {
      function skiva(x) { return '<circle cx="' + x + '" cy="118" r="80" fill="#17110d"/>' + upprepa(6, function (i) { return '<circle cx="' + x + '" cy="118" r="' + (36 + i * 8) + '" fill="none" stroke="#3a2a20" stroke-width="1"/>'; }) + '<circle cx="' + x + '" cy="118" r="26" fill="#7a4a2a"/><circle cx="' + x + '" cy="118" r="4" fill="' + P + '"/>'; }
      return svg(skiva(140) + skiva(262) + txt('1970', 236, 24, C), '#5b3a22');
    },
    rok: function () {
      return svg(upprepa(4, function (i) { return '<path d="M0 ' + (170 + i * 20) + ' q25 -14 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 V250 H0z" fill="#2c6fb5" opacity="' + (0.35 + i * 0.15) + '"/>'; }) +
        '<g fill="none" stroke="' + P + '" stroke-width="7" stroke-linecap="round" opacity=".7"><path d="M120 160 q-30 -30 0 -60 q30 -30 0 -60"/><path d="M200 160 q-30 -30 0 -60 q30 -30 0 -70"/><path d="M280 160 q-30 -30 0 -60 q30 -30 0 -60"/></g>');
    },
    sju: function () {
      return svg(upprepa(7, function (i) { return '<rect x="' + (34 + i * 48) + '" y="80" width="42" height="56" rx="6" fill="' + (i === 6 ? C : P) + '"/><text x="' + (55 + i * 48) + '" y="118" text-anchor="middle" font-family="Newsreader, serif" font-size="28" fill="' + N + '">' + (i + 1) + '</text>'; }) + txt('Sju dagar', 200, 26), F);
    },
    mynt: function () {
      var s = '';
      for (var y = 0; y < 3; y++) for (var x = 0; x < 10; x++) s += '<circle cx="' + (47 + x * 34) + '" cy="' + (60 + y * 38) + '" r="14" fill="#cfd3d6" stroke="#8d949a" stroke-width="2"/>';
      return svg(s + txt('Förrädarens blick', 216, 24));
    },
    at: function () { return svg(txt('A &amp; T', 150, 110, C) + txt('två unga engelsmän', 214, 22), F); },
    sjuttiotva: function () {
      return svg('<rect x="110" y="30" width="180" height="112" fill="#1f5fa8"/><rect x="160" y="30" width="26" height="112" fill="#f6c343"/><rect x="110" y="73" width="180" height="26" fill="#f6c343"/>' + txt('1972', 212, 54, P));
    },
    stjarnor: function () {
      function st(x, f) { return '<path transform="translate(' + x + ' 96) scale(1.5)" d="M0 -24 L6 -8 24 -8 10 3 15 20 0 10 -15 20 -10 3 -24 -8 -6 -8z" fill="' + f + '"/>'; }
      return svg(st(80, M) + st(160, C) + st(240, M) + st(320, M) + txt('Vart ska kärleken föra?', 210, 26), F);
    },
    krona: function () { return svg('<path d="M110 170 L96 70 150 120 200 50 250 120 304 70 290 170z" fill="' + C + '"/><rect x="108" y="170" width="184" height="22" fill="#b5462f"/>' + upprepa(5, function (i) { return '<circle cx="' + (128 + i * 36) + '" cy="181" r="6" fill="' + P + '"/>'; }) + txt('Kung Herodes', 232, 22)); },
    rockopera: function () { return svg('<path d="M215 20 L150 130 h44 l-18 96 82 -128 h-46z" fill="' + C + '"/>' + txt('rock', 120, 44, P).replace('x="200"', 'x="80"') + txt('opera', 120, 44, P).replace('x="200"', 'x="325"'), F); },
    kors: function () {
      function k(x, h) { return '<path d="M' + x + ' ' + (190 - h) + ' v' + h + ' M' + (x - h * 0.28) + ' ' + (190 - h * 0.7) + ' h' + (h * 0.56) + '" stroke="' + N + '" stroke-width="8"/>'; }
      return svg('<defs><radialGradient id="g3" cy=".75"><stop offset="0" stop-color="#f6c343"/><stop offset="1" stop-color="#b5462f"/></radialGradient></defs><rect width="400" height="250" fill="url(#g3)"/><path d="M0 250 Q200 130 400 250z" fill="' + N + '"/>' + k(130, 70) + k(200, 104) + k(270, 70));
    },
    knut: function () { return svg('<g fill="none" stroke="' + P + '" stroke-width="5"><path d="M0 125 H400"/><path d="M0 60 Q200 60 400 190"/><path d="M0 190 Q200 190 400 60"/></g>' + upprepa(20, function (i) { return '<rect x="' + (6 + i * 20) + '" y="117" width="4" height="16" fill="' + C + '"/>'; }) + '<circle cx="200" cy="125" r="16" fill="' + C + '"/>' + txt('Här möts spåren', 236, 20), F); },
    talt: function () { return svg('<rect y="170" width="400" height="80" fill="' + M + '"/>' + upprepa(6, function (i) { return '<path d="M' + (30 + i * 60) + ' 170 l26 -46 26 46z" fill="' + P + '"/><path d="M' + (52 + i * 60) + ' 170 l4 -20 4 20z" fill="' + N + '"/>'; }) + txt('Två hundra år på slätten', 226, 20)); },
    smalspar: function () { return svg('<path d="M170 250 L196 40 M230 250 L204 40" stroke="' + P + '" stroke-width="5" fill="none"/>' + upprepa(9, function (i) { var y = 240 - i * 24, w = 34 - i * 3.2; return '<rect x="' + (200 - w) + '" y="' + y + '" width="' + (w * 2) + '" height="5" fill="' + C + '"/>'; }) + '<path d="M0 40 q25 -10 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 V0 H0z" fill="#2c6fb5"/>' + txt('891 mm', 150, 18, C).replace('x="200"', 'x="320"'), F); },
    sjo: function () { return svg('<circle cx="300" cy="70" r="26" fill="' + C + '" opacity=".8"/>' + upprepa(5, function (i) { return '<path d="M0 ' + (120 + i * 26) + ' q25 -12 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 V250 H0z" fill="#2c6fb5" opacity="' + (0.3 + i * 0.14) + '"/>'; }) + '<path d="M0 118 l30 -40 20 26 26 -50 30 64z M300 118 l34 -46 22 30 20 -22 24 38z" fill="' + M + '"/>'); },
    scenljus: function () { return svg('<rect x="60" y="150" width="280" height="14" fill="' + P + '"/><rect x="80" y="60" width="240" height="8" fill="' + P + '"/><path d="M80 60 V164 M320 60 V164" stroke="' + P + '" stroke-width="6"/>' + upprepa(5, function (i) { return '<path d="M' + (110 + i * 45) + ' 68 l-34 96 h68z" fill="' + (i % 2 ? C : '#f6c343') + '" opacity=".45"/>'; }) + upprepa(18, function (i) { return '<circle cx="' + (20 + i * 21) + '" cy="' + (196 + (i % 3) * 8) + '" r="9" fill="' + N + '" stroke="' + M + '"/>'; }) + txt('Varje sommar', 244, 16, C), '#1b1030'); },
    smaland: function () { return svg('<path d="M150 30 q70 -10 90 40 q30 50 -10 110 q-40 50 -90 20 q-40 -40 -20 -100 q5 -50 30 -70z" fill="' + M + '" stroke="' + P + '" stroke-width="2"/><circle cx="222" cy="92" r="7" fill="' + C + '"/><circle cx="206" cy="74" r="4" fill="' + P + '"/>' + txt('Småland · Kalmar län', 232, 22)); },
    hultfred: function () { return svg(txt('HULT · · · FRED', 140, 44, C) + txt('nio bokstäver', 196, 20), F); },
    frimarke: function () { return svg('<rect x="130" y="40" width="140" height="170" fill="' + P + '" stroke="' + P + '" stroke-width="10" stroke-dasharray="3 9" stroke-linecap="round"/><rect x="142" y="52" width="116" height="146" fill="#9fc4d0"/><path d="M165 150 q30 -30 60 -6 q14 -34 24 -40 q-2 30 -8 52 q-30 20 -76 -6z" fill="' + N + '"/><path d="M150 168 h100" stroke="#2c6fb5" stroke-width="4"/>' + txt('Åland', 190, 14, N), F); },
    skolor: function () { return svg(txt('Malmö', 80, 30, P) + txt('↓', 112, 26, C) + txt('Stockholm', 148, 30, P) + txt('↓', 180, 26, C) + txt('Vallentuna', 216, 30, P), F); },
    femtiotre: function () { return svg('<path d="M110 200 V120 l90 -60 90 60 v80z" fill="#8f2f23"/><path d="M96 124 l104 -70 104 70" stroke="' + P + '" stroke-width="8" fill="none"/><rect x="182" y="150" width="36" height="50" fill="' + P + '"/><rect x="130" y="140" width="30" height="30" fill="#ffd58a"/><rect x="240" y="140" width="30" height="30" fill="#ffd58a"/>' + txt('1953 · hemma igen', 236, 22)); },
    pensel: function () { return svg('<ellipse cx="170" cy="130" rx="100" ry="72" fill="#c9a36a"/><circle cx="130" cy="150" r="16" fill="' + N + '"/>' + ['#b5462f', '#f6c343', '#2c6fb5', '#2f7f4f', '#fff'].map(function (f, i) { return '<circle cx="' + (130 + i * 30) + '" cy="' + (92 + (i % 2) * 14) + '" r="12" fill="' + f + '"/>'; }).join('') + '<path d="M250 200 L340 60" stroke="#7a4a2a" stroke-width="9" stroke-linecap="round"/><path d="M336 66 l14 -26 4 28z" fill="' + P + '"/>' + txt('Akvarell och olja', 236, 20), F); },
    bolund: function () { return svg(txt('B · O', 96, 60, C) + txt('LUND + VALL', 170, 40, P) + txt('två ord blir ett efternamn', 214, 18, C), F); },
    treord: function () {
      return svg('<path transform="translate(200 70) scale(2)" d="M0 -24 L6 -8 24 -8 10 3 15 20 0 10 -15 20 -10 3 -24 -8 -6 -8z" fill="' + C + '"/>' + txt('J · · · ·   C · · · · ·   S · · · · · · · ·', 170, 22) + txt('tre ord', 214, 20, C), F);
    }
  };

  /* ---------- Tillstånd ---------- */
  var LS = 'julsparet-tv', mem = {};
  try { mem = JSON.parse(localStorage.getItem(LS) || '{}'); } catch (e) {}
  function nyKod() { var a = 'ABCDEFGHJKLMNPRSTUVXYZ', s = ''; for (var i = 0; i < 4; i++) s += a[Math.floor(Math.random() * a.length)]; return s; }
  if (!mem.kod) { mem = { kod: nyKod(), spel: Date.now() }; localStorage.setItem(LS, JSON.stringify(mem)); }
  var kod = mem.kod;
  var spelare = {};            // nyckel (namn i gemener) -> { namn, svar: {1: [], 2: []}, dom: {} }
  var sistaId = 0;
  var lage = { fas: 'lobby', omgang: 0, niva: 0, oppen: false, spel: mem.spel };
  var forraNiva = 0, nivaStart = 0;

  function norm(s) { return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }
  function skickaLage() {
    lage.poang = {}; Object.keys(spelare).forEach(function (k) { lage.poang[k] = total(k); });
    return Jul.rest('julklapp_spel?on_conflict=kod', { method: 'POST', headers: { Prefer: 'resolution=merge-duplicates,return=minimal' }, body: JSON.stringify({ kod: kod, lage: lage, andrad: new Date().toISOString() }) }).catch(function () {});
  }
  function satt(andring) { Object.keys(andring).forEach(function (k) { lage[k] = andring[k]; }); return skickaLage(); }

  function poangFor(k, o) {
    var L = spelare[k].svar[o] || []; if (!L.length) return { p: 0, sist: null, ok: false, byten: 0 };
    var sist = L[L.length - 1], dom = spelare[k].dom[o];
    var ok = dom == null ? RESOR[o].ratt(norm(sist.svar)) : dom;
    return { p: (ok ? sist.niva : 0) - (L.length - 1), sist: sist, ok: ok, byten: L.length - 1 };
  }
  function total(k) { return [1, 2, 3, 4].reduce(function (a, o) { return a + poangFor(k, o).p; }, 0); }

  function taEmot(rader) {
    rader.forEach(function (r) {
      sistaId = Math.max(sistaId, r.id);
      var k = r.spelare.trim().toLowerCase(); if (!k) return;
      if (!spelare[k]) spelare[k] = { namn: r.spelare.trim(), svar: { 1: [], 2: [], 3: [], 4: [] }, dom: {} };
      if (r.typ !== 'svar') return;
      if (lage.fas !== 'fraga' || !lage.oppen || r.omgang !== lage.omgang) return;   // för sent eller fel resa
      var niva = lage.niva;
      if (r.niva === forraNiva && Date.now() - nivaStart < 2500) niva = forraNiva;     // skickat precis före nivåbytet
      spelare[k].svar[r.omgang].push({ svar: r.svar, niva: niva });
    });
    ritaSpelare();
  }
  function hamta() {
    Jul.rest('julklapp_svar?kod=eq.' + kod + '&id=gt.' + sistaId + '&order=id.asc&select=id,spelare,typ,omgang,niva,svar')
      .then(function (r) { if (r && r.length) taEmot(r); }).catch(function () {})
      .then(function () { setTimeout(hamta, 700); });
  }

  /* ---------- Vyer ---------- */
  function visa(vy) { ['v-lobby', 'v-text', 'v-fraga', 'v-tavla', 'v-bok'].forEach(function (v) { $(v).hidden = v !== vy; }); }
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }
  function ritaSpelare() {
    var ul = $('spelare'); ul.textContent = '';
    var ks = Object.keys(spelare);
    if (!ks.length) ul.appendChild(el('li', 'Väntar på resenärer …'));
    ks.forEach(function (k) { ul.appendChild(el('li', spelare[k].namn)); });
    var u2 = $('svarat'); u2.textContent = '';
    ks.forEach(function (k) {
      var L = (spelare[k].svar[lage.omgang] || []), li = el('li', spelare[k].namn, L.length ? 'klar' : '');
      if (L.length) li.appendChild(el('small', '✓ ' + L[L.length - 1].niva + 'p' + (L.length > 1 ? ' · −' + (L.length - 1) : '')));
      u2.appendChild(li);
    });
  }
  function ruta(b) {
    var d = el('div', null, 'bild');
    if (typeof b === 'string') { d.innerHTML = BILD[b](); return d; }
    var i = new Image(); i.alt = ''; i.decoding = 'async';
    i.onerror = function () { d.innerHTML = BILD[b.reserv](); };
    i.src = b.img ? '/assets/julklapp/bild/' + b.img + '.jpg?v=1' : b.foto;
    d.appendChild(i);
    if (b.kred) d.appendChild(el('span', b.kred, 'kred'));
    return d;
  }
  function forladda() { new Image().src = '/assets/julklapp/bild/jul.jpg?v=1'; [1, 2, 3, 4].forEach(function (o) { NIVAER.forEach(function (n) { RESOR[o].steg[n].bilder.forEach(function (b) { if (typeof b !== 'string') { new Image().src = b.img ? '/assets/julklapp/bild/' + b.img + '.jpg?v=1' : b.foto; } }); }); }); }
  function textvy(kicker, rubrik, under) { $('t-kicker').textContent = kicker; $('t-rubrik').innerHTML = rubrik; $('t-under').textContent = under || ''; visa('v-text'); }

  /* ---------- Ljud ---------- */
  var spelarLjud = new Audio(), riktigtLjud = false;
  function vanta(ms) { return new Promise(function (ok) { setTimeout(ok, ms); }); }
  function spela(namn, reservSek, text) {
    if (PROV) return vanta(2500);
    return new Promise(function (klar) {
      var gjort = false, reserv;
      function slut() { if (gjort) return; gjort = true; clearTimeout(reserv); spelarLjud.onended = spelarLjud.onerror = null; klar(); }
      function utan() {   // om filen saknas: webbläsarens röst, annars bara tid
        try { if (text && window.speechSynthesis) { var u = new SpeechSynthesisUtterance(text); u.lang = 'sv-SE'; u.onend = slut; speechSynthesis.speak(u); } } catch (e) {}
        reserv = setTimeout(slut, (reservSek || 8) * 1000 + 1500);
      }
      riktigtLjud = true; spelarLjud.muted = false;
      spelarLjud.onended = slut; spelarLjud.onerror = utan;
      spelarLjud.src = LJUD + namn + '.mp3?v=2';
      var p = spelarLjud.play(); if (p && p.catch) p.catch(utan);
      reserv = setTimeout(slut, ((reservSek || 8) + 12) * 1000);
    });
  }

  /* ---------- Spelets gång ---------- */
  async function steg(o, niva) {
    var s = RESOR[o].steg[niva];
    forraNiva = lage.niva; nivaStart = Date.now();
    await satt({ fas: 'fraga', omgang: o, niva: niva, oppen: true });
    $('resa').textContent = RESOR[o].rubrik;
    var n = $('niva'); n.textContent = niva; n.classList.remove('ny'); void n.offsetWidth; n.classList.add('ny');
    $('ledtrad').textContent = s.text;
    var box = $('bilder'); box.textContent = '';
    var bilder = s.bilder.map(function (b) { var d = ruta(b); box.appendChild(d); return d; });
    var i = 0, byt = function () { bilder.forEach(function (d, j) { d.classList.toggle('pa', j === i); }); };
    byt();
    var per = Math.max(3.5, (s.sek + 5) / bilder.length) * 1000;
    var klocka = setInterval(function () { if (i < bilder.length - 1) { i++; byt(); } }, per);
    $('tidbar').classList.remove('gar'); visa('v-fraga'); ritaSpelare();
    await spela(s.ljud, s.sek, niva + ' poäng. ' + s.text);
    var tanke = tanketid(); $('tidbar').style.animationDuration = tanke + 'ms'; void $('tidbar').offsetWidth; $('tidbar').classList.add('gar');
    await vanta(tanke);
    $('tidbar').classList.remove('gar'); clearInterval(klocka);
  }

  function tavla(omgangar, slut) {
    var t = $('tavla'); t.textContent = ''; t.className = omgangar.length > 2 ? 'fyra' : '';
    var hr = el('tr'); ['Resenär'].concat(omgangar.map(function (o) { return { 1: 'Platsen', 2: 'Musikalen', 3: 'Orten', 4: 'Konstnären' }[o]; })).forEach(function (h) { hr.appendChild(el('th', h)); });
    hr.appendChild(el('th', 'Totalt', 'n')); t.appendChild(hr);
    Object.keys(spelare).sort(function (a, b) { return total(b) - total(a); }).forEach(function (k) {
      var tr = el('tr'); tr.appendChild(el('td', spelare[k].namn));
      omgangar.forEach(function (o) {
        var r = poangFor(k, o), td = el('td');
        if (!r.sist) td.appendChild(el('small', 'inget svar'));
        else {
          var b = el('button', r.ok ? '✓' : '✗', 'dom ' + (r.ok ? 'ja' : 'nej')); b.title = 'Ändra bedömning';
          b.onclick = function () { spelare[k].dom[o] = !r.ok; tavla(omgangar, slut); skickaLage(); };
          td.appendChild(b); td.appendChild(document.createTextNode(' ' + r.sist.svar + ' '));
          td.appendChild(el('small', '(' + r.sist.niva + 'p' + (r.byten ? ', ' + r.byten + ' byte' + (r.byten > 1 ? 'n' : '') : '') + ') = ' + r.p));
        }
        tr.appendChild(td);
      });
      tr.appendChild(el('td', String(total(k)), 'n tot')); t.appendChild(tr);
    });
    if (!Object.keys(spelare).length) { var tr0 = el('tr'); tr0.appendChild(el('td', 'Inga resenärer ombord.')); t.appendChild(tr0); }
  }
  function klick(knapp) { return new Promise(function (ok) {
    function gor(e) { if (e.type === 'keydown' && e.key !== ' ' && e.key !== 'Enter') return; knapp.removeEventListener('click', gor); document.removeEventListener('keydown', gor); ok(); }
    knapp.addEventListener('click', gor); document.addEventListener('keydown', gor); }); }

  async function kor() {
    $('kodruta').textContent = '';
    await satt({ fas: 'intro', omgang: 1, niva: 10, oppen: false });
    textvy('Del 1 · fråga 1', 'Vart är vi <em>på väg?</em>', 'Skriv ditt svar i mobilen. Ju tidigare rätt svar, desto fler poäng. Byte av svar kostar 1 poäng.');
    await vanta(PROV ? 0 : 400);
    await spela('intro', 19.7, 'Välkomna till Julspåret! Första resan: vart är vi på väg?');
    for (var a = 0; a < NIVAER.length; a++) await steg(1, NIVAER[a]);
    await satt({ fas: 'facit', oppen: false, niva: 0 });
    $('f-kicker').textContent = 'Tåget är framme'; $('f-rubrik').innerHTML = 'Kulturhuset <em>Stadsteatern</em>'; $('f-under').textContent = 'Sergels torg, Stockholm';
    $('v-tavla').classList.remove('slut'); $('vidare').textContent = 'Nästa fråga'; $('vidare').hidden = false; $('f-tips').hidden = false; tavla([1]); visa('v-tavla'); $('resa').textContent = 'Del 1 · Facit';
    await spela('facit', 6.7, 'Rätt svar är Kulturhuset Stadsteatern, vid Sergels torg i Stockholm.');
    await klick($('vidare'));
    await satt({ fas: 'mellan', omgang: 2, niva: 10 });
    textvy('Del 1 · fråga 2', 'Vad är <em>julklappen?</em>', 'Nu vet vi vart vi ska. Men vad ska vi göra där?');
    await spela('mellan', 7.4, 'Andra resan: vad är julklappen?');
    for (var b = 0; b < NIVAER.length; b++) await steg(2, NIVAER[b]);
    await satt({ fas: 'slut', oppen: false, niva: 0 });
    textvy('Och julklappen är …', '★', ''); $('resa').textContent = '';
    await vanta(PROV ? 300 : 1800);
    $('f-kicker').textContent = 'Årets julklapp till Mamma, Amanda och Vendela';
    $('f-rubrik').textContent = 'Jesus Christ Superstar';
    $('f-under').textContent = 'En kväll på musikal · Stora scenen, Kulturhuset Stadsteatern, Sergels torg i Stockholm. God jul!';
    document.body.style.backgroundImage = 'linear-gradient(rgba(15,33,27,.78), rgba(15,33,27,.9)), url(' + NATT + ')'; document.body.style.backgroundSize = 'cover'; document.body.style.backgroundPosition = 'center';
    $('v-tavla').classList.add('slut'); $('vidare').hidden = true; tavla([1, 2], true); visa('v-tavla');
    await spela('final', 10.2, 'Julklappen är en kväll på musikalen Jesus Christ Superstar. God jul!');
    skickaLage();
    // Del 2: boken till William, Vendela, Amanda och Gabriel
    $('f-tips').hidden = true; $('vidare').textContent = 'Del 2'; $('vidare').hidden = false;
    await klick($('vidare'));
    document.body.style.backgroundImage = ''; $('v-tavla').classList.remove('slut');
    await satt({ fas: 'mellan', omgang: 3, niva: 10 });
    textvy('Del 2', 'En julklapp <em>till</em>', 'Till William, Vendela, Amanda och Gabriel. Samma regler. Vart är vi på väg nu?');
    await spela('intro2', 11, 'Del två. Det finns en julklapp till. Vart är vi på väg nu?');
    for (var c = 0; c < NIVAER.length; c++) await steg(3, NIVAER[c]);
    await satt({ fas: 'facit', oppen: false, niva: 0 });
    $('f-kicker').textContent = 'Tåget är framme'; $('f-rubrik').innerHTML = 'Hults<em>fred</em>'; $('f-under').textContent = 'Småland · Men vem bor här?';
    $('vidare').textContent = 'Sista frågan'; $('vidare').hidden = false; $('f-tips').hidden = false; tavla([3]); visa('v-tavla'); $('resa').textContent = 'Del 2 · Facit';
    await spela('facit3', 9, 'Rätt svar är Hultsfred, i Småland. Sista frågan: vem söker vi?');
    await klick($('vidare'));
    for (var d = 0; d < NIVAER.length; d++) await steg(4, NIVAER[d]);
    await satt({ fas: 'slut', oppen: false, niva: 0 });
    $('resa').textContent = ''; visa('v-bok');
    await spela('bok2', 12, 'Rätt svar är Bo Lundwall. Julklappen är hans bok Målade möten. God jul!');
    await klick($('slutknapp'));
    $('f-kicker').textContent = 'Slutställning'; $('f-rubrik').innerHTML = 'God <em>jul!</em>'; $('f-under').textContent = 'Jesus Christ Superstar på Kulturhuset Stadsteatern · Målade möten av Bo Lundwall';
    $('vidare').hidden = true; $('f-tips').hidden = false; tavla([1, 2, 3, 4]); visa('v-tavla');
    skickaLage();
  }

  /* ---------- Start ---------- */
  Jul.sno(46);
  var adress = location.origin + '/julklapp/spela?k=' + kod;
  try { var q = qrcode(0, 'M'); q.addData(adress); q.make(); $('qr').innerHTML = q.createSvgTag({ scalable: true, margin: 0 }); } catch (e) { $('qr').textContent = adress; }
  try { var q2 = qrcode(0, 'M'); q2.addData('https://bolundwall.com/books/'); q2.make(); $('bokqr').innerHTML = q2.createSvgTag({ scalable: true, margin: 0 }); } catch (e) {}
  $('adress').textContent = adress.replace(/^https?:\/\//, '');
  $('kodruta').textContent = 'Spelkod ' + kod;
  $('nytt').onclick = function () { if (window.confirm('Börja om med ny spelkod? Alla resenärer får skanna om.')) { localStorage.removeItem(LS); location.reload(); } };
  // iPhone och iPad (som speglas till Apple TV) spelar bara ljud som startats direkt av ett tryck:
  // lås upp ljudspelaren i samma tryck, håll skärmen vaken och gå till helskärm där det går.
  function lasUpp() {
    try { spelarLjud.muted = true; spelarLjud.src = LJUD + 'intro.mp3?v=2'; var p = spelarLjud.play();
      if (p && p.then) p.then(function () { if (!riktigtLjud) { spelarLjud.pause(); spelarLjud.currentTime = 0; spelarLjud.muted = false; } }).catch(function () { spelarLjud.muted = false; });
      else { spelarLjud.pause(); spelarLjud.muted = false; } } catch (e) { spelarLjud.muted = false; }
    try { if (navigator.wakeLock) { navigator.wakeLock.request('screen').catch(function () {}); document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') navigator.wakeLock.request('screen').catch(function () {}); }); } } catch (e) {}
    try { var d = document.documentElement; if (!document.fullscreenElement && d.requestFullscreen) d.requestFullscreen().catch(function () {}); } catch (e) {}
  }
  function ritaFart() { [].forEach.call(document.querySelectorAll('#fart button'), function (b) { b.setAttribute('aria-pressed', Number(b.getAttribute('data-fart')) === fart ? 'true' : 'false'); }); }
  $('fart').addEventListener('click', function (e) { var b = e.target.closest ? e.target.closest('button[data-fart]') : null; if (!b) return; fart = Number(b.getAttribute('data-fart')); try { localStorage.setItem('julsparet-fart', String(fart)); } catch (err) {} ritaFart(); });
  ritaFart();
  $('starta').onclick = function () { $('starta').disabled = true; if (!PROV) lasUpp(); kor(); };
  forladda(); ritaSpelare(); skickaLage(); hamta();
})();
