/* Band I: the four live figures (III.1, III.2, III.13, IV.17), carried over from the book's
   live-figure page so they run on their own here: no external scripts, fonts or calls.
   Each page holds one figure; only the figure found on the page is started.
   Nothing moves by itself: the only running motion (III.1 "Play") is started and stopped by the reader. */
(function () {
  'use strict';
  var root = document.documentElement;
  var lang = function () { return root.getAttribute('data-lang') === 'en' ? 'en' : 'sv'; };
  var T = {
    sv: { repeat: function (n) { return 'Mönstret upprepar sig var ' + n + ':e steg'; }, step: function (n) { return 'Steg ' + n; },
          play: 'Spela', pause: 'Paus', on: 'tänd', off: 'släckt', lamp: 'Lampa',
          tDown: 'tid ↓', tRight: 'tid →', prey: 'byte (harar)', pred: 'rovdjur (lodjur)', daisy: 'temperatur med prästkragar', sun: 'solens styrka →',
          kk: function (K, s, n) { return 'K = ' + K + ' · ' + s + ' · ' + n + ' noder byter per steg'; },
          kkS: ['ordnat', 'kaosets kant', 'kaotiskt'],
          dw: function (L, a, b) { return 'Vid ' + L + ': ' + a + ' °C med liv, ' + b + ' °C utan'; } },
    en: { repeat: function (n) { return 'The pattern repeats every ' + n + ' steps'; }, step: function (n) { return 'Step ' + n; },
          play: 'Play', pause: 'Pause', on: 'on', off: 'off', lamp: 'Lamp',
          tDown: 'time ↓', tRight: 'time →', prey: 'prey (hares)', pred: 'predators (lynx)', daisy: 'temperature with daisies', sun: 'strength of the sun →',
          kk: function (K, s, n) { return 'K = ' + K + ' · ' + s + ' · ' + n + ' nodes change per step'; },
          kkS: ['ordered', 'edge of chaos', 'chaotic'],
          dw: function (L, a, b) { return 'At ' + L + ': ' + a + ' °C with life, ' + b + ' °C without'; } }
  };
  var t = function () { return T[lang()]; };
  var $ = function (id) { return document.getElementById(id); };

  var probe = document.createElement('i');
  probe.style.display = 'none';
  document.body.appendChild(probe);
  function css(n) { probe.style.color = 'var(' + n + ')'; return getComputedStyle(probe).color; }
  var dark = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;

  var redraw = [];
  function onResize(el, fn) {
    redraw.push(fn);
    if (window.ResizeObserver) new ResizeObserver(function () { fn(); }).observe(el); else window.addEventListener('resize', fn);
  }
  if (dark && dark.addEventListener) dark.addEventListener('change', function () { redraw.forEach(function (f) { f(); }); });
  document.addEventListener('sa-lang', function () { redraw.forEach(function (f) { f(); }); });

  /* ---------- III.1 Ett booleskt nätverk ---------- */
  var bn = $('bn');
  if (bn) (function () {
    var START = [0, 1, 0, 0], st = START.slice(), hist = [START.slice()], timer = null;
    var rule = function (s) { return [s[3], (s[0] && !s[2]) ? 1 : 0, s[1], (s[2] || s[1]) ? 1 : 0]; };
    var focused = -1;
    function out() {
      var seen = hist.map(function (s) { return s.join(''); }), last = seen[seen.length - 1], first = seen.indexOf(last);
      $('bnOut').textContent = first < seen.length - 1 ? t().repeat(seen.length - 1 - first) : t().step(hist.length - 1);
    }
    function toggle(i) { st[i] = 1 - st[i]; hist = [st.slice()]; focused = i; draw(); out(); }
    function draw() {
      var W = bn.clientWidth, H = bn.clientHeight, c = css('--c3'), ink = css('--ink'), soft = css('--soft'), bg = css('--bg');
      var sz = Math.min(W * 0.45, H * 0.7), x0 = Math.max(32, Math.min(40, W * 0.06)), y0 = (H - sz) / 2;
      var p = [[x0, y0], [x0 + sz, y0], [x0 + sz, y0 + sz], [x0, y0 + sz]], n = 'ABCD';
      var g = '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="' + c + '"/></marker></defs>';
      [[0, 1], [1, 2], [2, 1], [2, 3], [3, 0], [1, 3]].forEach(function (e, i) {
        var a = p[e[0]], b = p[e[1]], dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), o = (i == 2 || i == 1) ? 14 : 0, nx = -dy / L * o, ny = dx / L * o;
        g += '<line x1="' + (a[0] + dx / L * 24 + nx) + '" y1="' + (a[1] + dy / L * 24 + ny) + '" x2="' + (b[0] - dx / L * 26 + nx) + '" y2="' + (b[1] - dy / L * 26 + ny) + '" stroke="' + c + '" stroke-width="1.2" marker-end="url(#ar)"/>';
      });
      p.forEach(function (q, i) {
        var label = t().lamp + ' ' + n[i] + ', ' + (st[i] ? t().on : t().off);
        g += '<g class="lampa" data-i="' + i + '" tabindex="0" role="button" aria-pressed="' + (st[i] ? 'true' : 'false') + '" aria-label="' + label + '">' +
          '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="28" fill="transparent"/>' +
          '<circle class="ring" cx="' + q[0] + '" cy="' + q[1] + '" r="20" fill="' + (st[i] ? c : 'none') + '" stroke="' + c + '" stroke-width="1.6"/>' +
          '<text x="' + q[0] + '" y="' + (q[1] + 6) + '" text-anchor="middle" font-size="18" fill="' + (st[i] ? bg : ink) + '" font-family="Newsreader, Georgia, serif" aria-hidden="true">' + n[i] + '</text></g>';
      });
      var tx = x0 + sz + Math.max(48, W * 0.08), cell = Math.min(22, (H - 60) / 12);
      if (tx + cell * 5 < W) {
        g += '<text x="' + tx + '" y="22" font-family="IBM Plex Mono, monospace" font-size="11" fill="' + soft + '" aria-hidden="true">' + t().tDown + '</text>';
        hist.slice(-11).forEach(function (h, r) {
          h.forEach(function (v, k) { g += '<circle cx="' + (tx + k * cell * 1.4 + cell / 2) + '" cy="' + (40 + r * cell * 1.1) + '" r="' + (cell * 0.38) + '" fill="' + (v ? c : 'none') + '" stroke="' + c + '"/>'; });
        });
      }
      bn.innerHTML = g;
      bn.querySelectorAll('.lampa').forEach(function (e) {
        var i = +e.getAttribute('data-i');
        e.addEventListener('click', function () { toggle(i); });
        e.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); toggle(i); } });
      });
      if (focused >= 0) { var f = bn.querySelector('.lampa[data-i="' + focused + '"]'); if (f) f.focus(); focused = -1; }
    }
    function step() { st = rule(st); hist.push(st.slice()); if (hist.length > 40) hist.shift(); draw(); out(); }
    function runLabel() { $('bnRun').textContent = timer ? t().pause : t().play; }
    $('bnStep').addEventListener('click', step);
    $('bnRun').addEventListener('click', function () {
      if (timer) { clearInterval(timer); timer = null; } else { timer = setInterval(step, 700); }
      runLabel();
    });
    $('bnReset').addEventListener('click', function () { st = START.slice(); hist = [st.slice()]; draw(); out(); });
    document.addEventListener('visibilitychange', function () { if (document.hidden && timer) { clearInterval(timer); timer = null; runLabel(); } });
    onResize(bn, function () { draw(); out(); runLabel(); });
  })();

  /* ---------- III.2 Kaosets kant (NK-nätverk) ---------- */
  var kk = $('kk');
  if (kk) (function () {
    var seed = 11;
    function rnd(s) { return function () { s = (s * 1664525 + 1013904223) % 4294967296; return s / 4294967296; }; }
    function makeNet(K) {
      var r = rnd(seed), N = 100, ins = [], tab = [], i, s, t2, rows;
      for (i = 0; i < N; i++) {
        var a = [];
        while (a.length < K) { var j = Math.floor(r() * N); if (a.indexOf(j) < 0) a.push(j); }
        ins.push(a);
        var row = []; for (var k = 0; k < (1 << K); k++) row.push(r() < 0.5 ? 1 : 0);
        tab.push(row);
      }
      s = []; for (i = 0; i < N; i++) s.push(r() < 0.5 ? 1 : 0);
      rows = [s];
      for (t2 = 0; t2 < 80; t2++) {
        s = s.map(function (_, i2) { var idx = 0; ins[i2].forEach(function (j2, b) { idx |= s[j2] << b; }); return tab[i2][idx]; });
        rows.push(s);
      }
      return rows;
    }
    function draw() {
      var K = +$('kkK').value, net = makeNet(K), W = kk.clientWidth, H = kk.clientHeight, d = window.devicePixelRatio || 1;
      kk.width = Math.round(W * d); kk.height = Math.round(H * d);
      var x = kk.getContext('2d');
      x.setTransform(d, 0, 0, d, 0, 0);
      x.fillStyle = css('--bg2'); x.fillRect(0, 0, W, H);
      var cw = W / 100, ch = H / net.length;
      x.fillStyle = css('--c3');
      net.forEach(function (r, t2) { r.forEach(function (v, i) { if (v) x.fillRect(i * cw, t2 * ch, cw + 0.3, ch + 0.3); }); });
      var last = net.slice(-20), changes = 0;
      for (var k = 1; k < last.length; k++) for (var i = 0; i < 100; i++) changes += last[k][i] !== last[k - 1][i] ? 1 : 0;
      changes /= 19;
      $('kkOut').textContent = t().kk(K, t().kkS[K == 1 ? 0 : K == 2 ? 1 : 2], changes.toFixed(0));
      $('kkKval').textContent = K;
    }
    $('kkK').addEventListener('input', draw);
    $('kkNew').addEventListener('click', function () { seed = Math.floor(Math.random() * 1e6); draw(); });
    onResize(kk, draw);
  })();

  /* ---------- III.13 Rovdjur och byte (Lotka–Volterra) ---------- */
  var lv = $('lv');
  if (lv) (function () {
    function draw() {
      var a = +$('lvA').value, b = +$('lvB').value, c = 0.6, dd = 0.3, x = 2, y = 1, P = [];
      for (var t2 = 0; t2 < 4000; t2++) { var dx = a * x - b * x * y, dy = dd * x * y - c * y; x += dx * 0.01; y += dy * 0.01; if (t2 % 10 == 0) P.push([x, y]); }
      var W = lv.clientWidth, H = lv.clientHeight, m = 0;
      P.forEach(function (q) { m = Math.max(m, q[0], q[1]); }); m *= 1.1;
      var X = function (i) { return 40 + i / (P.length - 1) * (W - 60); }, Y = function (v) { return H - 30 - v / m * (H - 60); };
      var path = function (k) { return 'M' + P.map(function (q, i) { return X(i).toFixed(1) + ' ' + Y(q[k]).toFixed(1); }).join('L'); };
      var c3 = css('--c3'), c4 = css('--c4'), soft = css('--soft');
      lv.innerHTML = '<line x1="40" y1="' + (H - 30) + '" x2="' + (W - 20) + '" y2="' + (H - 30) + '" stroke="' + css('--hair') + '"/>' +
        '<path d="' + path(0) + '" fill="none" stroke="' + c3 + '" stroke-width="1.6"/><path d="' + path(1) + '" fill="none" stroke="' + c4 + '" stroke-width="1.6"/>' +
        '<text x="44" y="22" font-family="Newsreader, Georgia, serif" font-style="italic" font-size="15" fill="' + c3 + '">' + t().prey + '</text>' +
        '<text x="44" y="42" font-family="Newsreader, Georgia, serif" font-style="italic" font-size="15" fill="' + c4 + '">' + t().pred + '</text>' +
        '<text x="' + (W - 20) + '" y="' + (H - 10) + '" text-anchor="end" font-family="IBM Plex Mono, monospace" font-size="11" fill="' + soft + '">' + t().tRight + '</text>';
      $('lvAval').textContent = a.toFixed(2);
      $('lvBval').textContent = b.toFixed(2);
    }
    ['lvA', 'lvB'].forEach(function (i) { $(i).addEventListener('input', draw); });
    onResize(lv, draw);
  })();

  /* ---------- IV.17 Daisyworld ---------- */
  var dw = $('dw');
  if (dw) (function () {
    function daisy(L, state) {
      var S = 917, sig = 5.67e-8, q = 2.06e9, Ag = 0.5, Aw = 0.75, Ab = 0.25, g = 0.3;
      var aw = Math.max(state.aw, 0.01), ab = Math.max(state.ab, 0.01), Te = 0;
      var beta = function (tt) { return Math.max(0, 1 - 0.003265 * Math.pow(295.5 - tt, 2)); };
      for (var it = 0; it < 3000; it++) {
        var ag = Math.max(0, 1 - aw - ab), A = ag * Ag + aw * Aw + ab * Ab;
        Te = Math.pow(S * L * (1 - A) / sig, 0.25);
        var Tw = Math.pow(Math.max(1, q * (A - Aw) + Math.pow(Te, 4)), 0.25), Tb = Math.pow(Math.max(1, q * (A - Ab) + Math.pow(Te, 4)), 0.25);
        aw += 0.02 * aw * (ag * beta(Tw) - g); ab += 0.02 * ab * (ag * beta(Tb) - g);
        aw = Math.max(aw, 0.01); ab = Math.max(ab, 0.01);
      }
      state.aw = aw; state.ab = ab;
      var dead = Math.pow(S * L * (1 - Ag) / sig, 0.25);
      return { T: Te - 273.15, dead: dead - 273.15 };
    }
    var cache = {};
    function curve(Lmax) {
      var key = Lmax.toFixed(2);
      if (cache[key]) return cache[key];
      var pts = [], stt = { aw: 0.01, ab: 0.01 };
      for (var L = 0.6; L <= Lmax + 1e-9; L += 0.01) pts.push([L, daisy(L, stt)]);
      return (cache[key] = pts);
    }
    function draw() {
      var Lmax = +$('dwL').value, W = dw.clientWidth, H = dw.clientHeight, pts = curve(Lmax);
      var X = function (L) { return 40 + (L - 0.6) / (1.8 - 0.6) * (W - 60); }, Y = function (tt) { return H - 30 - (tt + 20) / (80 + 20) * (H - 60); };
      var c4 = css('--c4'), soft = css('--soft');
      var p1 = 'M' + pts.map(function (e) { return X(e[0]).toFixed(1) + ' ' + Y(e[1].T).toFixed(1); }).join('L');
      var p2 = 'M' + pts.map(function (e) { return X(e[0]).toFixed(1) + ' ' + Y(e[1].dead).toFixed(1); }).join('L');
      dw.innerHTML = '<line x1="40" y1="' + Y(22.5) + '" x2="' + (W - 20) + '" y2="' + Y(22.5) + '" stroke="' + css('--hair') + '" stroke-dasharray="2 4"/>' +
        '<path d="' + p2 + '" fill="none" stroke="' + soft + '" stroke-dasharray="5 5" stroke-width="1.2"/><path d="' + p1 + '" fill="none" stroke="' + c4 + '" stroke-width="1.8"/>' +
        '<text x="44" y="22" font-family="Newsreader, Georgia, serif" font-style="italic" font-size="15" fill="' + c4 + '">' + t().daisy + '</text>' +
        '<text x="' + (W - 20) + '" y="' + (H - 10) + '" text-anchor="end" font-family="IBM Plex Mono, monospace" font-size="11" fill="' + soft + '">' + t().sun + '</text>';
      var d = pts[pts.length - 1][1];
      $('dwOut').textContent = t().dw(Lmax.toFixed(2), d.T.toFixed(0), d.dead.toFixed(0));
    }
    $('dwL').addEventListener('input', draw);
    onResize(dw, draw);
  })();
})();
