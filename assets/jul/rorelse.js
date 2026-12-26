/* Adventskalendern i rörelse: luckorna läggs ut, trådarna dras, en ljuspunkt följer tråden fram
   till dagens lucka, gnistor när en lucka öppnas och läsrutan som växer ut ur luckan och går
   tillbaka in i den. Kalenderns egen logik ligger kvar i jul.html. Byggstenarna kommer ur
   assets/motion.js; utan dem, eller med minskad rörelse, gör den här filen ingenting.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var M = window.saMotion; if (!M || M.reduce) return;
  var $ = M.$, $$ = M.$$;
  var hero = $('.jul-hero'), karta = $('#karta'), dlg = $('#dlg'), hint = $('#hint');
  if (!karta || !dlg) return;
  var fx = M.sparks(hero, .9);

  var h1 = $('.jul-hero h1');
  if (h1) { M.split(h1); var em = $('em', h1); if (em) M.split(em); M.go(h1); }
  M.watch($('.om-jul'), 'rv');
  $$('.vidare li').forEach(function (li) { M.watch(li, 'st'); });

  /* ---------- Luckorna och trådarna ---------- */
  var first = true, segs = [], idx = 0, lastN = null;
  function threads() {
    var svg = $('svg.tradar', karta); if (!svg || svg.dataset.delad) return;
    svg.dataset.delad = '1';
    var p = $('path', svg); if (!p) return;
    var parts = (p.getAttribute('d') || '').split('M').filter(function (x) { return x.trim(); });
    var doors = $$('.lucka', karta), cx = doors.map(function (b) { var r = b.getBoundingClientRect(); return r.left + r.width / 2; }), k = 0;
    segs = [];
    for (var i = 1; i < doors.length; i++) {
      if (cx[i] < cx[i - 1]) { segs[i] = null; continue; }
      var d = parts[k++]; if (!d) break;
      var q = document.createElementNS(svg.namespaceURI, 'path'); q.setAttribute('d', 'M' + d.trim()); svg.appendChild(q);
      var len = q.getTotalLength();
      q.style.setProperty('--len', len.toFixed(1)); q.style.setProperty('--i', i);
      if (i <= idx) q.setAttribute('class', 'framme');
      segs[i] = { el: q, len: len };
    }
    p.remove();
  }
  function dress(fresh) {
    var doors = $$('.lucka', karta); if (!doors.length) return;
    doors.forEach(function (b, i) { b.style.setProperty('--i', i); if (!b.classList.contains('stangd')) idx = i; });
    threads();
    if (first) { first = false; setTimeout(function () { karta.classList.add('klar'); comet(); }, 2700); }
    else if (fresh && M.canAnim) karta.animate([{ opacity: .25 }, { opacity: 1 }], { duration: 400, easing: 'ease-out' });
  }
  function opened(b) {
    b.dataset.o = '1'; b.classList.add('oppnar'); setTimeout(function () { b.classList.remove('oppnar'); }, 1300);
    var c = M.centre(b); if (fx) fx.burst(c[0], c[1], 34); M.puff(c[0], c[1], 10, 70);
  }
  new MutationObserver(function (ms) {
    var fresh = false, kids = false;
    ms.forEach(function (m) {
      if (m.type === 'childList') { kids = true; [].forEach.call(m.addedNodes, function (n) { if (n.classList && n.classList.contains('lucka')) fresh = true; }); }
      else if (m.target.classList.contains('lucka') && m.target.classList.contains('oppnad') && !m.target.dataset.o) opened(m.target);
    });
    if (kids) dress(fresh);
  }).observe(karta, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
  dress(true);

  /* stängda luckor skakar på huvudet; beskedet under kalendern blinkar till */
  karta.addEventListener('click', function (e) {
    var b = e.target.closest('.lucka'); if (!b) return;
    lastN = +b.dataset.n;
    if (b.classList.contains('stangd') && M.canAnim) {
      $('.dorr', b).animate([{ translate: '0' }, { translate: '-5px' }, { translate: '5px' }, { translate: '-3px' }, { translate: '0' }], { duration: 400, easing: 'ease-out' });
    }
  });
  if (hint && M.canAnim) new MutationObserver(function () {
    hint.animate([{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: 450, easing: 'cubic-bezier(.2,.7,.2,1)' });
  }).observe(hint, { childList: true, characterData: true, subtree: true });

  /* Hitta dagens lucka: luckan vinkar och gnistrar när sidan har rullat dit */
  var find = $('#hittaidag');
  if (find) find.addEventListener('click', function () {
    var b = $('.lucka.idag', karta) || $$('.lucka:not(.stangd)', karta).pop(); if (!b || !M.canAnim) return;
    setTimeout(function () {
      b.animate([{ transform: 'none' }, { transform: 'rotate(-6deg) scale(1.14)' }, { transform: 'rotate(5deg) scale(1.14)' }, { transform: 'rotate(-2deg) scale(1.06)' }, { transform: 'none' }], { duration: 900, easing: 'ease-out' });
      var c = M.centre(b); if (fx) fx.burst(c[0], c[1], 24);
    }, 420);
  });

  /* ---------- Ljuspunkten som följer tråden från lucka 1 till dagens lucka ---------- */
  function comet() {
    if (!M.canAnim) return;
    var st = { i: 1, s: 0, wait: 1 }, dots = [], last = 0, vis = true;
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { vis = es[0].isIntersecting; }).observe(karta);
    function ensure(svg) {
      if (dots.length && dots[0].ownerSVGElement === svg) return;
      dots = [[3.2, 0, 1], [2.4, 9, .55], [1.7, 17, .3]].map(function (d) { var c = document.createElementNS(svg.namespaceURI, 'circle'); c.setAttribute('class', 'komet'); c.setAttribute('r', d[0]); c.setAttribute('opacity', 0); svg.appendChild(c); c._d = d; return c; });
    }
    function hide() { dots.forEach(function (c) { c.setAttribute('opacity', 0); }); }
    requestAnimationFrame(function frame(now) {
      requestAnimationFrame(frame);
      var dt = Math.min(.05, (now - last) / 1000 || .016); last = now;
      var svg = $('svg.tradar', karta);
      if (!svg || !vis || document.hidden || dlg.open || !svg.getBoundingClientRect().width) return;
      ensure(svg);
      if (st.wait > 0) { st.wait -= dt; hide(); return; }
      if (st.i > idx) {
        var b = $$('.lucka', karta)[idx]; if (b && !b.matches(':hover')) b.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.09)' }, { transform: 'scale(1)' }], { duration: 600, easing: 'ease-out' });
        st.i = 1; st.s = 0; st.wait = 5; hide(); return;
      }
      var seg = segs[st.i]; if (!seg || !seg.el.isConnected) { st.i++; st.s = 0; hide(); return; }
      st.s += 300 * dt;
      dots.forEach(function (c) { var s = st.s - c._d[1]; if (s < 0) { c.setAttribute('opacity', 0); return; } var q = seg.el.getPointAtLength(Math.min(s, seg.len)); c.setAttribute('cx', q.x); c.setAttribute('cy', q.y); c.setAttribute('opacity', c._d[2]); });
      if (st.s >= seg.len) { st.i++; st.s = 0; }
    });
  }

  /* ---------- Läsrutan växer ut ur luckan och går tillbaka in i den ---------- */
  var src = null, wasOpen = false, closing = false;
  function door() { var m = /^#lucka-(\d+)$/.exec(location.hash), n = m ? +m[1] : lastN; return n ? $('.lucka[data-n="' + n + '"]', karta) : null; }
  function from(b) {
    var a = b.getBoundingClientRect(), d = dlg.getBoundingClientRect();
    return 'translate(' + (a.left + a.width / 2 - d.left - d.width / 2).toFixed(1) + 'px,' + (a.top + a.height / 2 - d.top - d.height / 2).toFixed(1) + 'px) scale(' + Math.max(.05, a.width / d.width).toFixed(3) + ',' + Math.max(.05, a.height / d.height).toFixed(3) + ')';
  }
  new MutationObserver(function () {
    if (dlg.open && !wasOpen) {
      wasOpen = true; src = door();
      if (M.canAnim) dlg.animate([{ transform: src ? from(src) : 'scale(.9)', opacity: .25 }, { transform: 'none', opacity: 1 }], { duration: 620, easing: 'cubic-bezier(.2,.8,.2,1)' });
    } else if (!dlg.open) wasOpen = false;
  }).observe(dlg, { attributes: true, attributeFilter: ['open'] });
  if (M.canAnim) {
    var realClose = dlg.close.bind(dlg);
    dlg.close = function (v) {
      if (closing || !dlg.open) return;
      var b = src && src.isConnected ? src : door();
      closing = true; dlg.classList.add('stanger');
      var a = dlg.animate([{ transform: 'none', opacity: 1 }, { transform: b ? from(b) : 'scale(.92)', opacity: 0 }], { duration: 380, easing: 'cubic-bezier(.5,0,.75,.4)' });
      a.onfinish = a.oncancel = function () {
        dlg.classList.remove('stanger'); closing = false; realClose(v);
        if (b) b.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.1)' }, { transform: 'scale(1)' }], { duration: 480, easing: 'ease-out' });
      };
    };
    dlg.addEventListener('cancel', function (e) { e.preventDefault(); dlg.close(); });
  }
})();
