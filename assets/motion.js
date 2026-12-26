/* Gemensamma byggstenar för rörelse på systemicactions.com (startsidan och adventskalendern).
   Sätter klassen .mo på <html> när besökaren inte har bett om minskad rörelse, och lägger
   verktygen i window.saMotion. Inga kakor, ingen analys, inga externa anrop.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  var fine = !!(window.matchMedia && matchMedia('(hover: hover) and (pointer: fine)').matches);
  var canAnim = !reduce && !!Element.prototype.animate;
  if (!reduce) root.classList.add('mo');

  var $ = function (q, el) { return (el || document).querySelector(q); };
  var $$ = function (q, el) { return [].slice.call((el || document).querySelectorAll(q)); };
  var hasIO = 'IntersectionObserver' in window;

  /* In i bild: .in sätts en gång. Led (.st) som kommer samtidigt får var sin fördröjning. */
  var io = hasIO ? new IntersectionObserver(function (es) {
    var k = 0;
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      var el = e.target; io.unobserve(el);
      if (el.classList.contains('st')) {
        var d = (k++) * 85; el.style.setProperty('--sd', d + 'ms');
        setTimeout(function () { el.style.setProperty('--sd', '0ms'); }, d + 1000);
      }
      el.classList.add('in');
      setTimeout(function () { el.classList.add('done'); }, 1700);
    });
  }, { rootMargin: '0px 0px -10% 0px', threshold: 0.06 }) : null;
  function watch(el, cls) {
    if (!el || el.classList.contains('in') || el.dataset.w) return;
    el.dataset.w = '1'; if (cls) el.classList.add(cls);
    if (reduce || !io) { el.classList.add('in'); el.classList.add('done'); } else io.observe(el);
  }

  /* Rubriker ord för ord. Element med språkbarn (lang) delas per språk. */
  function split(el) {
    if (reduce || !el || el.classList.contains('sw')) return;
    var groups = [].filter.call(el.children, function (c) { return c.hasAttribute('lang'); });
    if (!groups.length) groups = [el];
    groups.forEach(function (g) {
      var i = 0, w = document.createTreeWalker(g, NodeFilter.SHOW_TEXT, null), nodes = [], n;
      while ((n = w.nextNode())) nodes.push(n);
      nodes.forEach(function (tn) {
        var frag = document.createDocumentFragment();
        tn.nodeValue.split(/(\s+)/).forEach(function (p) {
          if (!p) return;
          if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(p)); return; }
          var s = document.createElement('span'); s.className = 'w'; s.style.setProperty('--i', i++); s.textContent = p; frag.appendChild(s);
        });
        tn.parentNode.replaceChild(frag, tn);
      });
    });
    el.classList.add('sw');
  }
  /* sätt .go två bildrutor senare, så att övergången hinner få sitt utgångsläge */
  function go(el) { if (el) requestAnimationFrame(function () { requestAnimationFrame(function () { el.classList.add('go'); }); }); }

  /* En ring som breder ut sig där man trycker. Målen ska ha position och overflow: hidden i sin css. */
  var RIPPLE = '.btn, .chip, .q button, .lang button, .door-front, .jul-knapp, .jul-dlg .rad a, .jul-dlg .rad button, .jul-dlg .stang';
  document.addEventListener('pointerdown', function (e) {
    if (reduce) return;
    var b = e.target.closest && e.target.closest(RIPPLE);
    if (!b || b.disabled) return;
    var r = b.getBoundingClientRect(), d = Math.max(r.width, r.height) * 2.3, s = document.createElement('span');
    s.className = 'rip'; s.style.width = s.style.height = d + 'px';
    s.style.left = (e.clientX - r.left - d / 2) + 'px'; s.style.top = (e.clientY - r.top - d / 2) + 'px';
    b.appendChild(s); s.addEventListener('animationend', function () { s.remove(); });
  }, { passive: true });

  /* Några koppargnistor från en punkt på skärmen. host: där gnistorna läggs (t.ex. en öppen dialog). */
  function puff(x, y, n, spread, host) {
    if (!canAnim) return;
    for (var i = 0; i < n; i++) {
      var p = document.createElement('i'), a = Math.random() * 6.283, d = (spread || 60) * (.4 + Math.random() * .6), s = .6 + Math.random() * .9;
      p.className = 'puff'; p.style.left = x + 'px'; p.style.top = y + 'px'; (host || document.body).appendChild(p);
      p.animate([{ transform: 'translate(0,0) scale(' + s + ')', opacity: 1 },
                 { transform: 'translate(' + Math.cos(a) * d + 'px,' + (Math.sin(a) * d - 14) + 'px) scale(0)', opacity: 0 }],
                { duration: 650 + Math.random() * 500, easing: 'cubic-bezier(.2,.7,.2,1)' }).onfinish = (function (el) { return function () { el.remove(); }; })(p);
    }
  }
  function centre(el) { var r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }

  /* Ljus som följer pekaren, och en lätt lutning på korten */
  function spot(el, tilt) {
    if (!el || el.dataset.spot) return;
    el.dataset.spot = '1'; el.classList.add('spot');
    if (!fine || reduce) return;
    el.addEventListener('pointermove', function (e) {
      var r = el.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
      el.style.setProperty('--mx', x + 'px'); el.style.setProperty('--my', y + 'px');
      if (tilt) { el.style.setProperty('--ry', ((x / r.width - .5) * 2 * tilt).toFixed(2) + 'deg'); el.style.setProperty('--rx', ((.5 - y / r.height) * 2 * tilt).toFixed(2) + 'deg'); }
    });
    el.addEventListener('pointerleave', function () { el.style.setProperty('--rx', '0deg'); el.style.setProperty('--ry', '0deg'); });
  }

  /* Gnistor som stiger i ett mörkt fält. De viker undan för pekaren och slår ut där man trycker.
     Ritytan läggs före fältets .wrap, som ska ha position: relative för att ligga ovanpå. */
  function sparks(host, density) {
    if (reduce || !host || !hasIO) return null;
    var c = document.createElement('canvas'), ctx = c.getContext && c.getContext('2d'); if (!ctx) return null;
    c.className = 'sparks'; c.setAttribute('aria-hidden', 'true');
    host.insertBefore(c, $('.wrap', host));
    var dpr = Math.min(window.devicePixelRatio || 1, 2), W = 0, H = 0, P = [], N = 0, vis = false, raf = 0, last = 0, mx = -1e4, my = -1e4;
    var R = Math.random, glow = document.createElement('canvas'); glow.width = glow.height = 64;
    (function () { var g = glow.getContext('2d'), rg = g.createRadialGradient(32, 32, 0, 32, 32, 32);
      rg.addColorStop(0, 'rgba(255,226,196,1)'); rg.addColorStop(.18, 'rgba(242,188,146,.75)'); rg.addColorStop(.5, 'rgba(224,165,122,.16)'); rg.addColorStop(1, 'rgba(224,165,122,0)');
      g.fillStyle = rg; g.fillRect(0, 0, 64, 64); })();
    function mk(first) { return { x: R() * W, y: first ? R() * H : H + 8, r: .6 + R() * 1.7, vx: (R() - .5) * 6, vy: -(5 + R() * 15), ph: R() * 6.283, tw: .6 + R() * 1.6, a: .25 + R() * .55, life: Infinity }; }
    function size() {
      var r = host.getBoundingClientRect(); if (!r.width) return;
      W = r.width; H = r.height; c.width = Math.round(W * dpr); c.height = Math.round(H * dpr); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      N = Math.round(Math.min(64, (W * H) / 15000 * (density || 1)));
      var base = P.filter(function (p) { return p.life === Infinity; }).length;
      while (base++ < N) P.push(mk(true));
    }
    function frame(now) {
      raf = 0; if (!vis || document.hidden) return;
      var dt = Math.min(.05, (now - last) / 1000 || .016); last = now;
      ctx.clearRect(0, 0, W, H); ctx.globalCompositeOperation = 'lighter';
      for (var i = P.length - 1; i >= 0; i--) {
        var p = P[i]; p.ph += p.tw * dt;
        if (p.life !== Infinity) { p.life -= dt; p.vx *= (1 - 2.2 * dt); p.vy = p.vy * (1 - 2.2 * dt) - 14 * dt; if (p.life <= 0) { P.splice(i, 1); continue; } }
        p.x += (p.vx + Math.sin(p.ph) * 7) * dt; p.y += p.vy * dt;
        var dx = p.x - mx, dy = p.y - my, d2 = dx * dx + dy * dy;
        if (d2 < 16900 && d2 > 1) { var d = Math.sqrt(d2), f = (1 - d / 130) * 70 * dt; p.x += dx / d * f; p.y += dy / d * f; }
        if (p.life === Infinity && (p.y < -10 || p.x < -20 || p.x > W + 20)) { P[i] = mk(false); continue; }
        var al = p.a * (.6 + .4 * Math.sin(p.ph * 2)) * (p.life === Infinity ? 1 : Math.min(1, p.life * 1.6));
        var sz = p.r * 9; ctx.globalAlpha = al; ctx.drawImage(glow, p.x - sz / 2, p.y - sz / 2, sz, sz);
      }
      raf = requestAnimationFrame(frame);
    }
    function start() { if (!raf && vis && !document.hidden) { last = performance.now(); raf = requestAnimationFrame(frame); } }
    function burst(x, y, n) {
      for (var i = 0; i < n; i++) { var a = R() * 6.283, v = 40 + R() * 150; P.push({ x: x, y: y, r: .8 + R() * 1.8, vx: Math.cos(a) * v, vy: Math.sin(a) * v, ph: R() * 6.283, tw: 2 + R() * 3, a: .7 + R() * .3, life: .7 + R() * .9 }); }
      start();
    }
    new IntersectionObserver(function (es) { vis = es[0].isIntersecting; start(); }).observe(host);
    document.addEventListener('visibilitychange', start);
    if ('ResizeObserver' in window) new ResizeObserver(size).observe(host); else window.addEventListener('resize', size);
    size();
    host.addEventListener('pointermove', function (e) { var r = c.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; }, { passive: true });
    host.addEventListener('pointerleave', function () { mx = my = -1e4; });
    host.addEventListener('pointerdown', function (e) {
      if (e.target.closest('a, button, input, [role="button"]')) return;
      var r = c.getBoundingClientRect(); burst(e.clientX - r.left, e.clientY - r.top, 12);
    }, { passive: true });
    return { burst: function (cx, cy, n) { var r = c.getBoundingClientRect(); burst(cx - r.left, cy - r.top, n); } };
  }

  window.saMotion = { reduce: reduce, fine: fine, canAnim: canAnim, $: $, $$: $$, watch: watch, split: split, go: go, puff: puff, centre: centre, spot: spot, sparks: sparks };
})();
