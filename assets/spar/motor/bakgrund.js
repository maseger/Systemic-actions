/* Spelmotorn: bakgrundsgrafik. Varje spår har ett eget motiv ur sin trakt, ritat som tunna linjer bakom innehållet, i stället för en helt grön platta.
   Ett spår som inte står i MOTIV får ett motiv som räknas fram ur dess slug, så att också nya spår skiljer sig åt. Startsidan har motivet "start".
   Motivet syns fullt på öppningssidan, i varje dels öppning och efter slutet, och svagt under själva spelet. Det stängs av i högkontrastläget,
   och står stilla när man har bett om mindre rörelse. Spelet går lika bra utan den här filen.
   Lägg till ett motiv: en rad i MOTIV med slug, rörelse (andas, vajar, driver, snurrar eller '') och en funktion som ger linjer i en ruta på 1400 × 900.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var d = document, eget = d.currentScript, P = window.SPAR, slug = (P && P.slug) || (eget && eget.getAttribute('data-bakgrund')) || '';
  if (!slug || d.querySelector('.bakgrund')) return;
  var JORD = '#B4C77A', GULD = '#D9BC72', LUFT = '#8CC6EA', VATTEN = '#7FCBD2', ELD = '#F29A70', KOPPAR = '#E0A57A', LJUS = '#F1EDE4';
  var fro = 7;
  function slump() { fro = (fro * 16807) % 2147483647; return fro / 2147483647; }
  function f(n) { return n.toFixed(0); }
  function L(dd, c, o, w) { return '<path d="' + dd + '" stroke="' + c + '" stroke-width="' + (w || 1.6) + '" opacity="' + Math.min(.75, o * 1.6).toFixed(2) + '"/>'; }
  function cirkel(cx, cy, r) { return 'M' + f(cx - r) + ' ' + f(cy) + 'a' + r + ' ' + r + ' 0 1 0 ' + 2 * r + ' 0a' + r + ' ' + r + ' 0 1 0 ' + (-2 * r) + ' 0'; }
  function ring(cx, cy, r, s, w) {   // en ojämn, sluten kurva: årsring, höjdkurva, holme
    var N = 14, p = [], k, a, rr, m, ut;
    for (k = 0; k < N; k++) { a = k / N * 6.283; rr = r * (1 + w * (Math.sin(3 * a + s) + .6 * Math.sin(5 * a + 1.7 * s))); p.push([cx + rr * Math.cos(a), cy + rr * Math.sin(a)]); }
    m = [(p[N - 1][0] + p[0][0]) / 2, (p[N - 1][1] + p[0][1]) / 2]; ut = 'M' + f(m[0]) + ' ' + f(m[1]);
    for (k = 0; k < N; k++) { m = [(p[k][0] + p[(k + 1) % N][0]) / 2, (p[k][1] + p[(k + 1) % N][1]) / 2]; ut += 'Q' + f(p[k][0]) + ' ' + f(p[k][1]) + ' ' + f(m[0]) + ' ' + f(m[1]); }
    return ut + 'Z';
  }
  function vag(y0, amp, lang, fas, amp2, lang2) {   // en böljande linje över hela bredden
    var ut = '', x; for (x = -60; x <= 1480; x += 20) ut += (ut ? 'L' : 'M') + x + ' ' + f(y0(x) + amp * Math.sin(x / lang + fas) + (amp2 || 0) * Math.sin(x / (lang2 || 1) + fas * 3));
    return ut;
  }
  var MOTIV = {
    start: ['vajar', function () {   // höjdkurvor och en guldtråd som löper som ett spår
      var o = '', i;
      [[1180, 200, .4, JORD], [150, 760, 2.1, VATTEN], [1330, 900, 3.3, KOPPAR]].forEach(function (c) { for (i = 1; i <= 15; i++) o += L(ring(c[0], c[1], i * 44, c[2] + i * .07, .09), i % 5 ? c[3] : GULD, (i % 5 ? .15 : .25) * (1 - i / 24)); });
      return o + '<path class="bg-trad" d="M760 -20C300 160 1180 320 640 520S160 760 720 940" stroke="' + GULD + '" stroke-width="3" stroke-dasharray="2 16" opacity=".4"/>';
    }],
    vretasparet: ['andas', function () { var o = '', i; for (i = 1; i <= 26; i++) o += L(ring(1010, 300, i * 34, .9 + i * .05, .05), i % 6 ? JORD : GULD, i % 6 ? .26 : .5); return o; }],   // årsringar
    uppsalasparet: ['vajar', function () {   // kungshögarna
      var o = ''; [[300, .8], [700, 1], [1100, .86]].forEach(function (h) { for (var r = 50; r <= 520; r += 42) o += L('M' + f(h[0] - r) + ' 900A' + r + ' ' + f(r * .72 * h[1]) + ' 0 0 1 ' + f(h[0] + r) + ' 900', r % 3 === 2 ? LJUS : GULD, .26); }); return o;
    }],
    sigtunasparet: ['andas', function () {   // runslingor
      var o = ''; [.82, .9, .98].forEach(function (k) { var a = '', b = '', t; for (t = 0; t <= 6.3; t += .05) { a += (a ? 'L' : 'M') + f(700 + 620 * k * Math.sin(t)) + ' ' + f(450 + 330 * k * Math.sin(2 * t)); b += (b ? 'L' : 'M') + f(700 + 330 * k * Math.sin(2 * t)) + ' ' + f(450 + 400 * k * Math.sin(t)); } o += L(a, GULD, .3, 2) + L(b, KOPPAR, .24, 2); }); return o;
    }],
    upplandssparet: ['vajar', function () { var o = '', i; for (i = 0; i < 11; i++) o += L(vag(function (x) { return 1150 - x * .55 + (i - 5) * 96; }, 64, 125, i * .8), i % 4 === 1 ? GULD : VATTEN, .26, i % 4 === 1 ? 2.4 : 1.6); return o; }],   // älvfåror
    vallentunasparet: ['vajar', function () {   // stensättningar
      var o = '', q = '', k;
      [[260, 240, 190, 70, .3], [820, 170, 230, 80, -.2], [1180, 520, 170, 60, .9], [520, 690, 240, 85, -.1]].forEach(function (e) { var dd = '', t, px, py; for (k = 0; k < 26; k++) { t = k / 26 * 6.283; px = e[2] * Math.cos(t); py = e[3] * Math.sin(t) * (1 - .35 * Math.abs(Math.cos(t))); dd += cirkel(e[0] + px * Math.cos(e[4]) - py * Math.sin(e[4]), e[1] + px * Math.sin(e[4]) + py * Math.cos(e[4]), 8); } o += L(dd, GULD, .34); });
      for (k = 0; k < 7; k++) q += cirkel(900 + k * 34, 380, 9) + cirkel(900 + k * 34, 584, 9) + cirkel(900, 380 + k * 34, 9) + cirkel(1104, 380 + k * 34, 9);
      return o + L(q, LJUS, .3);
    }],
    vaddosparet: ['snurrar', function () {   // fyrljus
      var o = '', k, a; for (k = 0; k < 24; k++) { a = k / 24 * 6.283; o += L('M' + f(1180 + 46 * Math.cos(a)) + ' ' + f(220 + 46 * Math.sin(a)) + 'L' + f(1180 + 1700 * Math.cos(a)) + ' ' + f(220 + 1700 * Math.sin(a)), k % 6 ? GULD : LJUS, k % 6 === 0 ? .36 : k % 2 ? .1 : .2, k % 6 ? 1.6 : 3); }
      [14, 28, 44].forEach(function (r) { o += L(cirkel(1180, 220, r), LJUS, .36); }); return o;
    }],
    sodersparet: ['vajar', function () { var o = '', x, y, w, h; for (x = -20; x < 1420; x += 92) for (y = -10; y < 900; y += 70) { if (slump() < .22) continue; w = 60 + slump() * 22; h = 40 + slump() * 20; o += L('M' + f(x) + ' ' + f(y) + 'h' + f(w) + 'v' + f(h) + 'h' + f(-w) + 'z', slump() < .12 ? GULD : LUFT, .24); } return o; }],   // kvarter
    norrmalmssparet: ['vajar', function () {   // rutnätsstaden
      var v = '', h = '', x, y; for (x = -40; x < 1460; x += 64) v += 'M' + x + ' -40V940'; for (y = -30; y < 940; y += 104) h += 'M-40 ' + y + 'H1460';
      return L(v, LUFT, .2) + L(h, LUFT, .26) + L('M600 -40V940', GULD, .4, 3) + L('M-40 386H1460', GULD, .36, 3) + L('M40 940L760 -40', LJUS, .24, 2);
    }],
    ostermalmssparet: ['driver', function () { var o = ''; [120, 400, 680].forEach(function (y, i) { var a = '', b = '', x; for (x = -280; x < 1700; x += 35) { a += cirkel(x, y, 12); b += cirkel(x + 17, y + 56, 12); } o += L(a, JORD, .3) + L(b, JORD, .3) + L('M-300 ' + (y + 28) + 'H1720', i === 1 ? GULD : LJUS, .24, 2); }); return o; }],   // alléer
    solnasparet: ['driver', function () {   // Koppartältens girlanger
      var o = '', y, i, x, dd, st, k; for (y = 60, i = 0; y < 940; y += 96, i++) { dd = 'M' + (-280 - (i % 2) * 70) + ' ' + y; st = ''; for (k = 0; k < 14; k++) dd += 'q70 58 140 0'; for (x = -280 - (i % 2) * 70; x < 1700; x += 140) st += 'M' + x + ' ' + y + 'v-34'; o += L(dd, i % 2 ? LUFT : ELD, .3, 2) + L(st, GULD, .26); } return o;
    }],
    danderydssparet: ['vajar', function () {   // Roslagsbanans räls och syllar
      var o = ''; [0, 1, 2].forEach(function (t) { var y = function (x) { return 170 + t * 280 + 55 * Math.sin(x / 230 + t * 1.3); }, a = '', b = '', s = '', x; for (x = -60; x <= 1480; x += 20) { a += (a ? 'L' : 'M') + x + ' ' + f(y(x) - 10); b += (b ? 'L' : 'M') + x + ' ' + f(y(x) + 10); } for (x = -60; x <= 1480; x += 28) s += 'M' + x + ' ' + f(y(x) - 18) + 'v36'; o += L(a, LJUS, .3) + L(b, LJUS, .3) + L(s, KOPPAR, .24, 3); }); return o;
    }],
    lidingosparet: ['vajar', function () {   // segel
      var o = '', gx, gy, x, y, h, w; for (gx = 0; gx < 6; gx++) for (gy = 0; gy < 3; gy++) { x = 90 + gx * 240 + slump() * 90; y = 250 + gy * 290 + slump() * 60; h = 110 + slump() * 90; w = h * .5;
        o += L('M' + f(x) + ' ' + f(y) + 'V' + f(y - h) + 'Q' + f(x + w * .95) + ' ' + f(y - h * .35) + ' ' + f(x + w) + ' ' + f(y) + 'Z', LJUS, .26) + L('M' + f(x - 9) + ' ' + f(y) + 'V' + f(y - h * .8) + 'L' + f(x - 9 - w * .55) + ' ' + f(y) + 'Z', LUFT, .26) + L('M' + f(x - w) + ' ' + f(y + 12) + 'q' + f(w) + ' 16 ' + f(w * 2.2) + ' 0', LUFT, .2); } return o;
    }],
    nackasparet: ['andas', function () { var o = ''; [[220, 200, 1], [640, 120, 2.2], [1120, 260, .4], [380, 620, 3.1], [860, 560, 4.4], [1240, 720, 5.2]].forEach(function (c) { for (var i = 1; i <= 7; i++) o += L(ring(c[0], c[1], i * 26, c[2] + i * .12, .13), i === 7 ? GULD : VATTEN, .34 - i * .025); }); return o; }],   // sjöarnas djupkurvor
    tyresosparet: ['vajar', function () { var o = '', i; for (i = 0; i < 19; i++) o += L(vag(function () { return 30 + i * 48; }, 42, 190, i * .33, 16, 61), i % 6 === 3 ? LJUS : VATTEN, .25); return o; }],   // strömmar
    varmdosparet: ['vajar', function () {   // skärgård
      var o = '', i, x, y, r, s; for (i = 0; i < 26; i++) { x = 40 + slump() * 1320; y = 30 + slump() * 840; r = 12 + slump() * 52; s = slump() * 6; o += L(ring(x, y, r, s, .2), JORD, .34) + L(ring(x, y, r + 13, s, .2), LUFT, .2) + L(ring(x, y, r + 27, s, .2), LUFT, .1); }
      return o + L('M-20 700C300 620 420 380 720 420S1100 200 1420 120', GULD, .4, 2);
    }],
    ekerosparet: ['andas', function () {   // Drottningholms parterrer
      var o = '', r, sq = function (cx, cy, r) { return 'M' + (cx - r) + ' ' + cy + 'Q' + (cx - r) + ' ' + (cy - r) + ' ' + cx + ' ' + (cy - r) + 'Q' + (cx + r) + ' ' + (cy - r) + ' ' + (cx + r) + ' ' + cy + 'Q' + (cx + r) + ' ' + (cy + r) + ' ' + cx + ' ' + (cy + r) + 'Q' + (cx - r) + ' ' + (cy + r) + ' ' + (cx - r) + ' ' + cy + 'Z'; };
      [[250, 230], [250, 670], [1150, 230], [1150, 670], [520, 450], [880, 450]].forEach(function (c) { for (r = 26; r <= 190; r += 27) o += L(sq(c[0], c[1], r), r % 2 ? JORD : GULD, .24); });
      o += L('M700 -20V920M690 -20V920M710 -20V920', LJUS, .2); for (r = 22; r <= 88; r += 22) o += L(cirkel(700, 450, r), LUFT, .3); return o;
    }],
    gotlandssparet: ['driver', function () { var o = '', y, i, dd, k; for (y = 40, i = 0; y < 900; y += 34, i++) { dd = 'M' + (-140 - (i % 2) * 70) + ' ' + y + 'q35 ' + (-10 - (i % 3) * 3) + ' 70 0'; for (k = 0; k < 26; k++) dd += 't70 0'; o += L(dd, i % 5 ? LUFT : LJUS, .26); } return o; }],   // vågor
    gavlesparet: ['vajar', function () {   // halmfläta
      var h = '', v = '', cx, cy, j; for (cx = -1; cx < 21; cx++) for (cy = -1; cy < 14; cy++) for (j = 0; j < 4; j++) { if ((cx + cy) % 2 === 0) h += 'M' + (cx * 72 + 6) + ' ' + (cy * 72 + 12 + j * 16) + 'h60'; else v += 'M' + (cx * 72 + 12 + j * 16) + ' ' + (cy * 72 + 6) + 'v60'; }
      return L(h, GULD, .26, 3) + L(v, KOPPAR, .22, 3);
    }],
    siljanssparet: ['andas', function () { var o = '', r; for (r = 26; r < 900; r += 30) o += L(cirkel(980, 330, r), r % 4 === 2 ? GULD : VATTEN, .1 + .3 * Math.max(0, 1 - r / 900), r < 200 ? 2 : 1.4); return o; }],   // nedslagsringar
    saterhedemorasparet: ['vajar', function () { var o = '', i, y; for (i = 0; i < 30; i++) { y = i * 48 - 520; o += L('M-80 ' + y + 'L380 ' + (y + 300) + 'L700 ' + (y + 180) + 'L1040 ' + (y + 420) + 'L1480 ' + (y + 40), i % 5 ? ELD : GULD, i % 5 ? .2 : .34); } return o; }],   // raviner
    fagerstasparet: ['vajar', function () { var o = '', i, k, dd; for (i = 0; i < 17; i++) { dd = 'M-40 ' + (980 - i * 30); for (k = 0; k < 7; k++) dd += 'h' + (150 + k * 14) + 'v-' + (22 + i); o += L(dd + 'h400', i % 4 ? KOPPAR : LUFT, .25); } return o; }],   // slusstrappor
    adalssparet: ['vajar', function () {   // brovalv
      var o = ''; [[250, 280, 120], [520, 320, 150], [800, 280, 110]].forEach(function (r, i) { var dd = '', v = '', x; for (x = -280 - i * 90; x < 1700; x += r[1]) dd += 'M' + x + ' ' + r[0] + 'a' + r[1] / 2 + ' ' + r[2] + ' 0 0 1 ' + r[1] + ' 0'; for (x = -280 - i * 90; x < 1700; x += r[1] / 4) v += 'M' + f(x) + ' ' + (r[0] - r[2] - 14) + 'v' + f(r[2] * .55);
        o += L(dd, ELD, .32, 2) + L('M-300 ' + (r[0] - r[2] - 14) + 'H1800', LJUS, .22) + L(v, ELD, .14); }); return o;
    }],
    alandssparet: ['andas', function () {   // kompassros
      var o = '', k, a, r2; [70, 150, 260, 400, 580].forEach(function (r, i) { o += L(cirkel(980, 315, r), LUFT, .3 - i * .04); });
      for (k = 0; k < 32; k++) { a = k / 32 * 6.283; r2 = k % 8 === 0 ? 580 : k % 4 === 0 ? 400 : k % 2 === 0 ? 260 : 150; o += L('M' + f(980 + 70 * Math.cos(a)) + ' ' + f(315 + 70 * Math.sin(a)) + 'L' + f(980 + r2 * Math.cos(a)) + ' ' + f(315 + r2 * Math.sin(a)), k % 8 ? LJUS : GULD, k % 8 ? .2 : .4, k % 8 ? 1.4 : 2.4); }
      return o + L('M-20 760C260 640 420 820 700 700S1160 760 1420 600', GULD, .3, 2);
    }],
    skanesparet: ['vajar', function () {   // åkerlappar
      var o = '', gx, gy, j, cx, cy, a, cs, sn, c, yo, F = [GULD, JORD, KOPPAR];
      for (gx = 0; gx < 5; gx++) for (gy = 0; gy < 3; gy++) { cx = 140 + gx * 280; cy = 150 + gy * 300; a = (slump() - .5) * 2.4; c = F[(gx + gy) % 3]; cs = Math.cos(a); sn = Math.sin(a); for (j = -5; j <= 5; j++) { yo = j * 24; o += L('M' + f(cx - 125 * cs - yo * sn) + ' ' + f(cy - 125 * sn + yo * cs) + 'L' + f(cx + 125 * cs - yo * sn) + ' ' + f(cy + 125 * sn + yo * cs), c, .24); } }
      return o;
    }],
    nyarssparet: ['andas', function () {   // fyrverkerier
      var o = ''; [[260, 220, 170, '#9CCBF5'], [1080, 180, 210, '#F4D58D'], [700, 430, 130, '#EAF1FA'], [1240, 600, 150, '#9CCBF5'], [180, 680, 140, '#F4D58D'], [860, 760, 110, '#9CCBF5']].forEach(function (b) {
        var dd = '', p = '', k, a, r1, r2; for (k = 0; k < 22; k++) { a = k / 22 * 6.283 + b[2]; r1 = b[2] * (.28 + .1 * (k % 2)); r2 = b[2] * (.78 + .22 * (k % 3 === 0)); dd += 'M' + f(b[0] + r1 * Math.cos(a)) + ' ' + f(b[1] + r1 * Math.sin(a)) + 'L' + f(b[0] + r2 * Math.cos(a)) + ' ' + f(b[1] + r2 * Math.sin(a)); p += cirkel(b[0] + (r2 + 16) * Math.cos(a), b[1] + (r2 + 16) * Math.sin(a), 2); }
        o += L(dd, b[3], .36, 2) + L(p, b[3], .44, 2); }); return o;
    }]
  };
  /* Spår utan eget motiv: ett av fem grundmönster, med läge, täthet och färg ur slugen */
  function standard() {
    var F = [JORD, LUFT, VATTEN, ELD, GULD, KOPPAR], c = F[Math.floor(slump() * 6)], c2 = F[Math.floor(slump() * 6)], sort = Math.floor(slump() * 5), o = '', i, k, a, n, x, y;
    if (sort === 0) { n = 2 + Math.floor(slump() * 3); for (k = 0; k < n; k++) { x = 100 + slump() * 1200; y = 80 + slump() * 740; a = slump() * 6; for (i = 1; i <= 12; i++) o += L(ring(x, y, i * (30 + n * 4), a + i * .08, .1), i % 4 ? c : c2, .3 - i * .015); } return ['andas', o]; }
    if (sort === 1) { n = 40 + slump() * 50; a = 90 + slump() * 160; k = slump() * 1.2; for (i = 0; i < 24; i++) o += L(vag(function () { return i * 40 - 10; }, n * .5, a, i * k), i % 5 ? c : c2, .25); return ['vajar', o]; }
    if (sort === 2) { x = 150 + slump() * 1100; y = 100 + slump() * 700; n = 16 + Math.floor(slump() * 5) * 4; for (k = 0; k < n; k++) { a = k / n * 6.283; o += L('M' + f(x + 50 * Math.cos(a)) + ' ' + f(y + 50 * Math.sin(a)) + 'L' + f(x + 1700 * Math.cos(a)) + ' ' + f(y + 1700 * Math.sin(a)), k % 4 ? c : c2, k % 2 ? .12 : .24); } for (i = 1; i < 6; i++) o += L(cirkel(x, y, i * 60), c2, .22); return ['andas', o]; }
    if (sort === 3) { for (x = 0; x < 5; x++) for (y = 0; y < 3; y++) { a = slump() * 3.14; n = Math.cos(a); k = Math.sin(a); for (i = -5; i <= 5; i++) o += L('M' + f(140 + x * 280 - 125 * n - i * 24 * k) + ' ' + f(150 + y * 300 - 125 * k + i * 24 * n) + 'L' + f(140 + x * 280 + 125 * n - i * 24 * k) + ' ' + f(150 + y * 300 + 125 * k + i * 24 * n), (x + y) % 2 ? c : c2, .24); } return ['vajar', o]; }
    n = 70 + Math.floor(slump() * 5) * 14; a = (slump() - .5) * 300; for (x = -400; x < 1800; x += n) o += L('M' + x + ' -40L' + f(x + a) + ' 940', c, .22); for (y = -20; y < 940; y += n * 1.3) o += L('M-40 ' + f(y) + 'H1460', c2, .24); return ['vajar', o];
  }
  var h = 0, i; for (i = 0; i < slug.length; i++) h = (h * 31 + slug.charCodeAt(i)) % 2147483646; fro = h + 1;
  var m = MOTIV[slug], rorelse, linjer; if (m) { rorelse = m[0]; linjer = m[1](); } else { m = standard(); rorelse = m[0]; linjer = m[1]; }
  var stil = d.createElement('style'), lager = d.createElement('div'), scen = d.getElementById('scen');
  stil.textContent = '.bakgrund{position:fixed;inset:0;z-index:1;pointer-events:none;overflow:hidden;opacity:0;transition:opacity 1.2s ease}.bakgrund.pa{opacity:1}.bakgrund.svag{opacity:.38}' +
    '.bakgrund svg{position:absolute;inset:0;width:100%;height:100%}.bakgrund path{fill:none;stroke-linecap:round}' +
    '.bakgrund i{position:absolute;inset:0;background:radial-gradient(70% 60% at 50% 46%,rgba(var(--forest-rgb,24,50,41),.8),rgba(var(--forest-rgb,24,50,41),.35) 62%,rgba(var(--forest-rgb,24,50,41),.05))}' +
    '.bg-andas{transform-origin:70% 35%;animation:bg-andas 14s ease-in-out infinite alternate}@keyframes bg-andas{to{transform:scale(1.06)}}' +
    '.bg-vajar{animation:bg-vajar 20s ease-in-out infinite alternate}@keyframes bg-vajar{to{transform:translate(-26px,16px)}}' +
    '.bg-driver{animation:bg-driver 26s linear infinite}@keyframes bg-driver{to{transform:translateX(-140px)}}' +
    '.bg-snurrar{transform-origin:84.3% 24.4%;animation:bg-snurrar 160s linear infinite}@keyframes bg-snurrar{to{transform:rotate(360deg)}}' +
    '.bg-trad{animation:bg-trad 3s linear infinite}@keyframes bg-trad{to{stroke-dashoffset:-18}}' +
    ':root[data-kontrast] .bakgrund{display:none}@media (prefers-reduced-motion:reduce){.bakgrund g,.bg-trad{animation:none}.bakgrund{transition:none}}@media print{.bakgrund{display:none}}';
  lager.className = 'bakgrund'; lager.setAttribute('aria-hidden', 'true');
  lager.innerHTML = '<svg viewBox="0 0 1400 900" preserveAspectRatio="xMidYMid slice" focusable="false"><g class="bg-' + rorelse + '">' + linjer + '</g></svg>' + (P ? '<i></i>' : '');
  d.head.appendChild(stil); d.body.insertBefore(lager, d.body.firstChild);
  var FULLT = ['v-val', 'v-text', 'v-tack'];
  function lage() { var fullt = scen ? FULLT.some(function (id) { var e = d.getElementById(id); return e && !e.hidden; }) : !P;   /* mobilens svarssida: svagt */ lager.className = 'bakgrund pa' + (fullt ? '' : ' svag'); }
  if (scen) new MutationObserver(lage).observe(scen, { attributes: true, attributeFilter: ['hidden'], subtree: true, childList: true });
  requestAnimationFrame(lage);
})();
