/* Startsidan: dagens lucka, nedräkning, levande slinga, självtest och rörelse vid varje interaktion.
   Byggstenarna för rörelse ligger i assets/motion.js (laddas före den här filen). Inga kakor, ingen analys. Öppnad lucka sparas i webbläsaren under samma nyckel som adventskalendern.
   Med minskad rörelse (prefers-reduced-motion) visas allt direkt och inget rör sig.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var root = document.documentElement;
  /* Rörelsen kommer ur assets/motion.js. Saknas den fungerar sidan ändå, utan rörelse. */
  var M = window.saMotion || { reduce: true, fine: false, canAnim: false,
    $: function (q, el) { return (el || document).querySelector(q); },
    $$: function (q, el) { return [].slice.call((el || document).querySelectorAll(q)); },
    watch: function (el, cls) { if (el) { if (cls) el.classList.add(cls); el.classList.add('in'); el.classList.add('done'); } },
    split: function () {}, go: function () {}, puff: function () {}, spot: function () {}, sparks: function () { return null; },
    centre: function (el) { var r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; } };
  var reduce = M.reduce, fine = M.fine, canAnim = M.canAnim, $ = M.$, $$ = M.$$;
  var watch = M.watch, split = M.split, go = M.go, puff = M.puff, centre = M.centre, spot = M.spot, sparks = M.sparks;

  var sv = function () { return root.getAttribute('data-lang') === 'sv'; };
  var t = function (s, e) { return sv() ? s : e; };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var langListeners = [];
  new MutationObserver(function () { langListeners.forEach(function (f) { f(); }); }).observe(root, { attributes: true, attributeFilter: ['data-lang'] });

  /* Svenskt datum i dag, oavsett besökarens tidszon */
  function today() {
    try { return new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Stockholm', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date()); }
    catch (e) { return new Date().toISOString().slice(0, 10); }
  }
  var idag = today();

  /* ---------- Navigering: skrollförlopp, krympning, aktiv länk ---------- */
  (function () {
    var nav = $('.nav'); if (!nav) return;
    var bar = document.createElement('span'); bar.className = 'sp'; bar.setAttribute('aria-hidden', 'true'); nav.appendChild(bar);
    var links = $$('.nav-links a[href^="#"]'), secs = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
    var tick = false;
    function upd() {
      tick = false;
      var y = window.scrollY || 0, max = document.documentElement.scrollHeight - window.innerHeight;
      nav.style.setProperty('--p', max > 0 ? Math.min(1, y / max).toFixed(4) : 0);
      nav.classList.toggle('scrolled', y > 24);
      var cur = -1, line = window.innerHeight * .4;
      secs.forEach(function (s, i) { if (s && s.getBoundingClientRect().top <= line) cur = i; });
      if (cur >= 0 && secs[cur].getBoundingClientRect().bottom < 0) cur = -1;
      links.forEach(function (a, i) { a.classList.toggle('cur', i === cur); });
    }
    window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(upd); } }, { passive: true });
    window.addEventListener('resize', upd); upd();
  })();

  /* ---------- Hero: ord för ord, djup i bilden, gnistor, nedräkning ---------- */
  (function () {
    var hero = $('.hero'), img = $('#hero-img'), plate = $('.plate'), h1 = $('.plate h1');
    if (h1) { split(h1); go(h1); }
    sparks(hero, 1);
    if (reduce || !hero || !img) return;
    var wide = window.matchMedia('(min-width: 681px)'), px = 0, py = 0, tx = 0, ty = 0, sy = 0, raf = 0;
    function apply() {
      raf = 0; px += (tx - px) * .08; py += (ty - py) * .08;
      img.style.translate = px.toFixed(2) + 'px ' + (py + sy).toFixed(2) + 'px';
      if (plate) plate.style.translate = (-px * .45).toFixed(2) + 'px ' + (-py * .45).toFixed(2) + 'px';
      if (Math.abs(tx - px) > .1 || Math.abs(ty - py) > .1) raf = requestAnimationFrame(apply);
    }
    function kick() { if (!raf) raf = requestAnimationFrame(apply); }
    window.addEventListener('scroll', function () { sy = wide.matches ? Math.min(window.scrollY || 0, 700) * .07 : 0; kick(); }, { passive: true });
    if (fine) {
      hero.addEventListener('pointermove', function (e) { var r = hero.getBoundingClientRect(); tx = (e.clientX - r.left - r.width / 2) / r.width * -22; ty = (e.clientY - r.top - r.height / 2) / r.height * -14; kick(); }, { passive: true });
      hero.addEventListener('pointerleave', function () { tx = ty = 0; kick(); });
    }
  })();

  (function () {
    var el = $('#count'); if (!el) return;
    var days = Math.round((Date.parse('2027-01-19') - Date.parse(idag)) / 864e5), first = true;
    function label() { return esc(t(days === 1 ? 'dag kvar till Band I' : 'dagar kvar till Band I', days === 1 ? 'day to Volume I' : 'days to Volume I')); }
    function draw() {
      if (days <= 0) { el.textContent = ''; return; }
      el.innerHTML = '<b>' + days + '</b> ' + label();
      if (first && canAnim) {
        first = false; var b = $('b', el), t0 = 0, dur = 1500;
        b.textContent = '0';
        setTimeout(function () {
          requestAnimationFrame(function step(now) { if (!t0) t0 = now; var k = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - k, 3); if (b.isConnected) b.textContent = Math.round(days * e); if (k < 1 && b.isConnected) requestAnimationFrame(step); });
        }, 1300);
      }
    }
    draw(); langListeners.push(draw);
  })();

  /* ---------- Dagens lucka ---------- */
  (function () {
    var sec = $('#today'); if (!sec || !window.fetch) return;
    var KEY = 'sa-jul-oppnade', audio = null, data = null, fx = null;
    function opened() { try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { return []; } }
    function remember(n) { try { var o = opened(); if (o.indexOf(n) < 0) { o.push(n); localStorage.setItem(KEY, JSON.stringify(o)); } } catch (e) {} }
    fetch('/data/adventskalender.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (d) {
      data = d; draw(); langListeners.push(draw);
    }).catch(function () {});
    function dag(iso) {
      try { return new Intl.DateTimeFormat(sv() ? 'sv-SE' : 'en-GB', { day: 'numeric', month: 'long', timeZone: 'UTC' }).format(new Date(iso + 'T12:00:00Z')); } catch (e) { return iso; }
    }
    function draw() {
      var L = data.luckor, x = L.filter(function (y) { return y.datum === idag; })[0];
      if (!x) { sec.hidden = true; return; }
      var s = (!sv() && x.en) ? x.en : x, isOpen = reduce || opened().indexOf(x.lucka) >= 0;
      var src = s.ljud || x.ljud, v = data.ljudversion ? '?v=' + encodeURIComponent(data.ljudversion) : '';
      var doors = L.map(function (y, i) {
        var n = y.lucka, st = ' style="--i:' + i + '"';
        if (y.datum < idag) return '<a class="op" href="/jul#lucka-' + n + '"' + st + ' aria-label="' + esc(t('Lucka ', 'Door ') + n) + '">' + n + '</a>';
        if (y.datum === idag) return '<a class="now" href="/jul#lucka-' + n + '"' + st + ' aria-label="' + esc(t('Dagens lucka, ', 'Today’s door, ') + n) + '">' + n + '</a>';
        return '<span class="cl"' + st + ' title="' + esc(t('Öppnas ', 'Opens ') + dag(y.datum)) + '">' + n + '</span>';
      }).join('');
      $('.inner', sec).innerHTML =
        '<div><div class="door-wrap ' + (isOpen ? 'open' : 'closed') + '"><div class="door-glow" aria-hidden="true"></div>' +
        '<div class="door-back"' + (isOpen ? '' : ' inert aria-hidden="true"') + '>' +
          '<p class="kicker">' + esc(t('Adventskalendern · lucka ' + x.lucka + ' av 27', 'Advent calendar · door ' + x.lucka + ' of 27')) + '</p>' +
          '<blockquote lang="' + (s === x ? 'sv' : 'en') + '">' + esc(s.visdomsord) + '</blockquote>' +
          '<p class="meta">' + esc(s.kapitel) + ' · ' + esc(s.plats) + '</p>' +
          '<div class="acts">' +
            (src ? '<button type="button" class="btn btn-primary play" aria-pressed="false"><svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 1l11 6-11 6z"/></svg><span class="eq" aria-hidden="true"><i></i><i></i><i></i></span>' + esc(t('Lyssna', 'Listen')) + '</button>' : '') +
            '<a class="btn btn-ghost" href="/jul#lucka-' + x.lucka + '">' + esc(t('Läs hela luckan', 'Read the whole door')) + '</a>' +
          '</div><div class="prog" aria-hidden="true"><i></i></div></div>' +
        (isOpen ? '' : '<button type="button" class="door-front"><span class="lab">' + esc(dag(x.datum) + ' · ' + t('lucka ' + x.lucka + ' av 27', 'door ' + x.lucka + ' of 27')) + '</span>' +
          '<span class="num">' + x.lucka + '</span><span class="go">' + esc(t('Öppna dagens lucka', 'Open today’s door')) + '<i aria-hidden="true">→</i></span><span class="knob" aria-hidden="true"></span></button>') +
        '</div></div>' +
        '<div><div class="doors" role="group" aria-label="' + esc(t('Adventskalenderns 27 luckor', 'The 27 doors of the Advent calendar')) + '">' + doors + '</div>' +
        '<p class="doors-note">' + esc(t('En ny lucka varje morgon till den 27 december.', 'A new door every morning until 27 December.')) + '</p></div>';
      sec.hidden = false;
      if (!fx) fx = sparks(sec, .8);

      var wrap = $('.door-wrap', sec), back = $('.door-back', sec), front = $('.door-front', sec), bq = $('blockquote', sec), grid = $('.doors', sec);
      split(bq);
      if (isOpen) go(bq);
      if (front) front.addEventListener('click', function () {
        if (!wrap.classList.contains('closed')) return;
        /* dörren svänger upp på sitt gångjärn, från det läge den står i just nu */
        var swing = canAnim ? front.animate([{ opacity: 1 }, { transform: 'rotateY(-58deg)', opacity: 1, offset: .55 }, { transform: 'rotateY(-106deg)', opacity: 0 }],
          { duration: 1150, easing: 'cubic-bezier(.45,.05,.2,1)', fill: 'forwards' }) : null;
        wrap.classList.remove('closed'); wrap.classList.add('opening');
        back.removeAttribute('inert'); back.removeAttribute('aria-hidden');
        remember(x.lucka);
        var c = centre(front); if (fx) fx.burst(c[0] - front.offsetWidth * .3, c[1], 46); puff(c[0], c[1], 10, 120);
        setTimeout(function () { bq.classList.add('go'); }, 450);
        var done = function () {
          wrap.classList.remove('opening'); wrap.classList.add('open'); front.remove();
          var p = $('.play', sec); if (p) { try { p.focus({ preventScroll: true }); } catch (e) {} }
        };
        if (swing) swing.onfinish = done; else done();
      });

      /* de små luckorna fälls upp i tur och ordning; stängda luckor skakar på huvudet */
      watch(grid);
      grid.addEventListener('pointerdown', function (e) {
        var cl = e.target.closest('.cl'); if (!cl || !canAnim) return;
        cl.animate([{ transform: 'translateX(0)' }, { transform: 'translateX(-4px)' }, { transform: 'translateX(4px)' }, { transform: 'translateX(-3px)' }, { transform: 'translateX(0)' }], { duration: 380, easing: 'ease-out' });
      });

      /* uppläsningen */
      var b = $('.play', sec), prog = $('.prog', sec);
      if (audio) { audio.pause(); audio = null; }
      if (b) b.addEventListener('click', function () {
        if (!audio) {
          audio = new Audio('/assets/b1/ljud/' + src + v);
          audio.addEventListener('timeupdate', function () { if (audio && audio.duration) prog.style.setProperty('--t', (audio.currentTime / audio.duration).toFixed(4)); });
          audio.addEventListener('ended', function () { b.setAttribute('aria-pressed', 'false'); prog.classList.remove('on'); prog.style.setProperty('--t', 0); });
        }
        if (audio.paused) { audio.play().catch(function () { b.setAttribute('aria-pressed', 'false'); }); b.setAttribute('aria-pressed', 'true'); prog.classList.add('on'); }
        else { audio.pause(); b.setAttribute('aria-pressed', 'false'); }
      });
    }
  })();

  /* ---------- Slingan ---------- */
  (function () {
    var fig = $('.fig'); if (!fig) return;
    var svg = $('svg', fig), info = $('#fig-info'), lever = $('#fig-lever'), loop = $('#loop-path'), lpath = $('#lever-path'), flow = $('#loop-flow');
    var NS = 'http://www.w3.org/2000/svg';
    var TXT = {
      system: ['Systemet: mål, styrning, incitament, mötesstruktur och den tid människor har. Det formar beteendet mer än någon workshop kan.',
               'The system: goals, governance, incentives, meeting structure and the time people have. It shapes behaviour far more than any workshop can.'],
      behaviour: ['Beteendet: det människor faktiskt gör varje dag. Det bekräftar systemet, och slingan går ett varv till.',
                  'The behaviour: what people actually do every day. It confirms the system, and the loop goes round once more.'],
      leaders: ['Ledarna står inne i slingan. Sätt samma människor i ett annat system, så gör de annorlunda.',
                'The leaders sit inside the loop. Put the same people in a different system and they do different things.']
    };
    var POS = { system: [110, 175], behaviour: [310, 175], leaders: [210, 175] };
    var labels = $$('text.lb', fig), LBL = { leaders: labels[0], system: labels[1], behaviour: labels[2] };
    var cur = null, shown = null;
    function text() {
      if (fig.classList.contains('lev') && !cur) return esc(t('Hävstången: ledarna och den som äger systemet ändrar strukturerna redan första året. Då ändras det systemet fortsätter att skapa.',
        'The leverage: the leaders and whoever owns the system change the structures in the first year. Then what the system keeps producing changes.'));
      if (cur) return esc(t(TXT[cur][0], TXT[cur][1]));
      return '<span class="hint">' + esc(t('Tryck på systemet, beteendet eller ledarna.', 'Tap the system, the behaviour or the leaders.')) + '</span>';
    }
    function show(now) {
      var html = text();
      $$('.ring', fig).forEach(function (r) { r.classList.toggle('on', r.dataset.k === cur); });
      for (var k in LBL) if (LBL[k]) LBL[k].classList.toggle('on', k === cur);
      if (html === shown) return; shown = html;
      if (now || !canAnim) { info.innerHTML = html; return; }
      info.animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translateY(-6px)' }], { duration: 140, easing: 'ease-in' }).onfinish = function () {
        info.innerHTML = html; info.animate([{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: 380, easing: 'cubic-bezier(.2,.7,.2,1)' });
      };
    }
    function pulse(x, y, big) {
      if (!canAnim) return;
      var c = document.createElementNS(NS, 'circle'); c.setAttribute('cx', x); c.setAttribute('cy', y); c.setAttribute('r', 10); c.setAttribute('class', 'pulse'); svg.appendChild(c);
      c.animate([{ transform: 'scale(.5)', opacity: .9 }, { transform: 'scale(' + (big ? 4.6 : 3) + ')', opacity: 0 }], { duration: big ? 900 : 700, easing: 'ease-out' }).onfinish = function () { c.remove(); };
    }
    function client(x, y) { var p = svg.createSVGPoint(); p.x = x; p.y = y; var q = p.matrixTransform(svg.getScreenCTM()); return [q.x, q.y]; }
    $$('.hit', fig).forEach(function (h) {
      var go = function () { cur = cur === h.dataset.k ? null : h.dataset.k; var p = POS[h.dataset.k]; pulse(p[0], p[1], h.dataset.k === 'leaders'); show(); };
      h.addEventListener('click', go);
      h.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } });
    });
    lever.addEventListener('click', function () {
      var on = !fig.classList.contains('lev'); fig.classList.toggle('lev', on);
      lever.setAttribute('aria-pressed', String(on)); cur = null; show();
      if (on) setTimeout(function () { if (!fig.classList.contains('lev')) return; var c = client(118, 160); puff(c[0], c[1], 9, 46); pulse(110, 175, true); }, 900);
    });
    show(true); langListeners.push(function () { shown = null; show(true); });

    /* punkterna som går runt i slingan; noderna slår till när en punkt passerar */
    if (reduce || !loop.getTotalLength) {
      [0, .5].forEach(function (f) { var p = loop.getPointAtLength ? loop.getPointAtLength(loop.getTotalLength() * (f + .12)) : null; if (!p) return; var c = document.createElementNS(NS, 'circle'); c.setAttribute('class', 'flow'); c.setAttribute('r', 3.5); c.setAttribute('cx', p.x); c.setAttribute('cy', p.y); flow.appendChild(c); });
      return;
    }
    var Lp = loop.getTotalLength(), Ll = lpath.getTotalLength(); lpath.style.setProperty('--len', Math.ceil(Ll) + 2);
    var heads = [0, .5], pos = 0, lp = 0, speed = 0, target = 1, vis = false, raf = 0, last = 0, started = false;
    var TAIL = [[4, 0, 1], [3, 9, .6], [2.2, 17, .35]];
    var dots = heads.map(function () { return TAIL.map(function (d) { var c = document.createElementNS(NS, 'circle'); c.setAttribute('class', 'flow'); c.setAttribute('r', d[0]); c.setAttribute('opacity', 0); flow.appendChild(c); return c; }); });
    var ldot = document.createElementNS(NS, 'circle'); ldot.setAttribute('class', 'flow'); ldot.setAttribute('r', 3.2); ldot.setAttribute('opacity', 0); flow.appendChild(ldot);
    var nodes = { n1: $('.n1', fig), n2: $('.n2', fig) }, fade = 0;
    function bump(n) { if (n && n.animate) n.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.9)' }, { transform: 'scale(1)' }], { duration: 520, easing: 'ease-out' }); }
    function frame(now) {
      raf = 0; if (!vis || document.hidden) return;
      var dt = Math.min(.05, (now - last) / 1000 || .016); last = now;
      target = cur ? .35 : fig.classList.contains('lev') ? 1.7 : 1;
      speed += (target - speed) * Math.min(1, dt * 3); fade = Math.min(1, fade + dt * 1.2);
      var before = pos; pos = (pos + speed * dt / 7) % 1;
      heads.forEach(function (h, i) {
        var a = (before + h) % 1, b = (pos + h) % 1;
        if (a < .5 && b >= .5) bump(nodes.n2); if (b < a) bump(nodes.n1);
        TAIL.forEach(function (d, j) { var q = loop.getPointAtLength((((b * Lp - d[1]) % Lp) + Lp) % Lp); dots[i][j].setAttribute('cx', q.x); dots[i][j].setAttribute('cy', q.y); dots[i][j].setAttribute('opacity', (d[2] * fade).toFixed(2)); });
      });
      if (fig.classList.contains('lev')) { lp = (lp + dt / 1.6) % 1.4; var k = Math.min(1, lp), q = lpath.getPointAtLength(k * Ll); ldot.setAttribute('cx', q.x); ldot.setAttribute('cy', q.y); ldot.setAttribute('opacity', (Math.sin(Math.PI * k)).toFixed(2)); }
      else { lp = 0; ldot.setAttribute('opacity', 0); }
      raf = requestAnimationFrame(frame);
    }
    function run() { if (started && !raf && vis && !document.hidden) { last = performance.now(); raf = requestAnimationFrame(frame); } }
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { vis = es[0].isIntersecting; run(); }).observe(fig); else vis = true;
    document.addEventListener('visibilitychange', run);
    /* vänta tills slingan är uppritad */
    var wait = setInterval(function () { if (fig.classList.contains('in')) { clearInterval(wait); setTimeout(function () { started = true; run(); }, 1900); } }, 200);
  })();

  /* ---------- Självtestet: komplicerat eller komplext? ---------- */
  (function () {
    var box = $('#check-qs'); if (!box) return;
    var Q = [
      ['Går orsak och verkan att se?', 'Can you see cause and effect?', 'I förväg', 'In advance', 'Först i efterhand', 'Only afterwards'],
      ['Fungerar samma åtgärd överallt?', 'Does the same fix work everywhere?', 'Ja, överallt', 'Yes, everywhere', 'Olika i olika team', 'Differently in different teams'],
      ['Ändrar människors reaktioner problemet?', 'Do people’s reactions change the problem?', 'Nej', 'No', 'Ja, de blir en del av det', 'Yes, they become part of it'],
      ['Är experterna överens?', 'Do the experts agree?', 'Ja', 'Yes', 'Nej, och alla har en poäng', 'No, and they all have a point']
    ];
    var CK = '<svg class="ck" viewBox="0 0 18 18" aria-hidden="true"><path d="M3.5 9.5l3.5 3.5 7.5-8"/></svg>';
    var ans = [null, null, null, null];
    var pin = $('#check-pin'), res = $('#check-res'), cnt = $('#check-n'), meter = $('.meter');
    function opt(i, v, s, e) { return '<button type="button" data-i="' + i + '" data-v="' + v + '" aria-pressed="' + (ans[i] === v) + '"><span>' + esc(t(s, e)) + '</span>' + CK + '</button>'; }
    function mark() {
      var next = ans.indexOf(null);
      $$('.q', box).forEach(function (q, i) { q.classList.toggle('next', i === next); q.classList.toggle('done', ans[i] !== null); });
    }
    function draw() {
      box.innerHTML = Q.map(function (q, i) {
        return '<li class="q"><p id="q' + i + '">' + esc(t(q[0], q[1])) + '</p><div class="opts" role="group" aria-labelledby="q' + i + '">' + opt(i, 0, q[2], q[3]) + opt(i, 1, q[4], q[5]) + '</div></li>';
      }).join('');
      $$('.q', box).forEach(function (q) { spot(q); watch(q, 'st'); });
      mark(); result(false);
    }
    function result(animate) {
      var n = ans.filter(function (a) { return a !== null; }).length, s = ans.reduce(function (a, b) { return a + (b || 0); }, 0);
      pin.style.left = (n ? (s / 4) * 100 : 50) + '%';
      cnt.textContent = n + ' / 4';
      if (animate) { pin.classList.remove('bump'); void pin.offsetWidth; pin.classList.add('bump'); }
      if (n < 4) { res.hidden = true; return; }
      var R = s <= 1 ? ['Det låter komplicerat', 'It sounds complicated',
        'Svårt, men det går att veta. Ta in expertis, analysera och gör en bra plan.',
        'Hard, but knowable. Bring in expertise, analyse it and make a good plan.']
        : s === 2 ? ['Både och', 'A bit of both',
        'Dela upp det. Lös de delar som går att lösa, och led resten med små experiment.',
        'Split it up. Solve the parts that can be solved, and lead the rest with small experiments.']
        : ['Det låter komplext', 'It sounds complex',
        'En större plan och stramare uppföljning hjälper sällan här. Pröva små experiment, se vad som händer och lär längs vägen.',
        'A bigger plan and tighter follow-up rarely help here. Try small experiments, watch what happens and learn as you go.'];
      var was = res.hidden;
      res.innerHTML = '<h3>' + esc(t(R[0], R[1])) + '</h3><p>' + esc(t(R[2], R[3])) + '</p><div class="acts">' +
        '<a class="btn btn-primary" href="#free" id="check-get">' + esc(t('Hämta hela självtestet gratis', 'Get the full self-check free')) + '</a>' +
        '<button type="button" class="reset">' + esc(t('Börja om', 'Start again')) + '</button></div>';
      res.hidden = false; spot(res);
      if (animate && was && canAnim) {
        res.animate([{ opacity: 0, transform: 'translateY(18px)', clipPath: 'inset(0 0 100% 0)' }, { opacity: 1, transform: 'none', clipPath: 'inset(0 0 0 0)' }], { duration: 700, easing: 'cubic-bezier(.2,.7,.2,1)' });
        var h = $('h3', res); split(h); go(h);
        setTimeout(function () { var c = centre(pin); puff(c[0], c[1], 16, 90); }, 500);
        setTimeout(function () { try { res.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); } catch (e) {} }, 250);
      }
    }
    box.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var i = +b.dataset.i, changed = ans[i] !== +b.dataset.v; ans[i] = +b.dataset.v;
      $$('[data-i="' + i + '"]', box).forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      if (changed) { var ck = $('.ck', b), c = centre(ck); puff(c[0], c[1], 4, 26); }
      mark(); result(true);
    });
    res.addEventListener('click', function (e) {
      if (e.target.closest('.reset')) {
        var again = function () { ans = [null, null, null, null]; draw(); try { $('#check').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' }); } catch (e2) {} };
        if (canAnim) res.animate([{ opacity: 1 }, { opacity: 0, transform: 'translateY(10px)' }], { duration: 220, easing: 'ease-in' }).onfinish = again; else again();
        return;
      }
      if (e.target.closest('#check-get')) {
        setTimeout(function () {
          var card = null;
          $$('.freebie').forEach(function (c) { if (/Komplicerat|Complicated/.test(c.textContent)) card = c; });
          if (card) { card.classList.remove('flash'); void card.offsetWidth; card.classList.add('flash'); var inp = $('input[type=email]', card); if (inp) inp.focus({ preventScroll: true }); }
        }, 700);
      }
    });
    watch(meter, 'st');
    draw(); langListeners.push(draw);
  })();

  /* ---------- In i bild ---------- */
  (function () {
    $$('.sec .head, .idea .kicker, .idea .grid > div, .fig, .author .grid > div, .priv .wrap').forEach(function (e) { watch(e, 'rv'); });
    watch($('.author .grid'));
    $$('.vol').forEach(function (e) { watch(e); });
    $$('.sec .head h2, .idea blockquote, .author h2').forEach(split);
    $$('.links li').forEach(function (e) { watch(e, 'st'); });
    spot($('.vol.on .body'));
    sparks($('.series'), .5);

    /* korten med gratismaterial ritas om av sidans eget skript när språket byts */
    var grid = $('#free-grid');
    function cards() { $$('.freebie, .more', grid).forEach(function (c) { if (c.classList.contains('freebie')) spot(c, 2.2); watch(c, 'st'); }); }
    if (grid) {
      cards();
      new MutationObserver(function (ms) {
        ms.forEach(function (m) {
          [].forEach.call(m.removedNodes, function (n) {
            if (n.nodeName === 'FORM' && m.target.classList && m.target.classList.contains('freebie') && m.target.isConnected) {
              var c = centre(m.target); puff(c[0], c[1], 18, 130); m.target.classList.add('sent');
            }
          });
        });
        cards();
      }).observe(grid, { childList: true, subtree: true });
    }

    /* språkbytet tonar över i stället för att hoppa */
    var main = $('main');
    langListeners.push(function () { if (canAnim && main) main.animate([{ opacity: .2 }, { opacity: 1 }], { duration: 450, easing: 'ease-out' }); });
  })();
})();
