/* Spelmotorn: rörelse. Se rorelse.css och Vreta Collective 3.0, "Interaktivt och rörelse". Spelet går lika bra utan den här filen.
   Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  var d = document, stilla = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function alla(s, i) { return Array.prototype.slice.call((i || d).querySelectorAll(s)); }

  /* Inglidning när en vy visas: syskonen numreras så att de kommer i tur och ordning */
  function numrera(vy) {
    [vy].concat(alla('.mitten, .lobby-v, .tre-h, .kartsida, table, tbody, .trefragor, .kartlista', vy)).forEach(function (h) {
      var i = 0; Array.prototype.forEach.call(h.children, function (b) { if (!b.hidden) b.style.setProperty('--i', Math.min(i++, 10)); });
    });
  }
  function visad(vy) {
    fron(vy.id); if (stilla) return;
    numrera(vy); vy.classList.add('nyss'); clearTimeout(vy._t); vy._t = setTimeout(function () { vy.classList.remove('nyss'); }, 1900);
  }
  var synlig = {};
  function titta(vy) {
    if (synlig[vy.id] !== undefined) return; synlig[vy.id] = !vy.hidden; if (!vy.hidden) visad(vy);
    new MutationObserver(function () { var nu = !vy.hidden; if (nu !== synlig[vy.id]) { synlig[vy.id] = nu; if (nu) visad(vy); } }).observe(vy, { attributes: true, attributeFilter: ['hidden'] });
  }

  /* Frön kring rubrikerna: startsidan och varje dels öppning. Vilar när de inte syns. */
  var MEDFRON = { 'v-val': 1, 'v-text': 1, 'v-tack': 1 }, duk = null, x, W, H, dpr, p = [], pa = false, raf = 0;
  function fron(id) { if (!duk) return; pa = !!MEDFRON[id]; duk.classList.toggle('pa', pa); if (pa) { storlek(); starta(); } }
  function storlek() { dpr = Math.min(window.devicePixelRatio || 1, 2); W = duk.width = duk.clientWidth * dpr; H = duk.height = duk.clientHeight * dpr; }
  function nytt(var_) { return { x: Math.random() * W, y: var_ ? Math.random() * H : -10 * dpr, r: (1 + Math.random() * 2.2) * dpr, vx: (Math.random() - .5) * .25 * dpr, vy: (.12 + Math.random() * .35) * dpr, fas: Math.random() * 6.28, k: Math.random() < .5 }; }
  var farg = function (n, r) { return getComputedStyle(d.documentElement).getPropertyValue(n).trim() || r; }, GLIMT = farg('--glimt', '') || farg('--copper-light', '#E0A57A'), LJUS = farg('--cream', '#ECE7DC');   // följer spårets tema
  function starta() { if (!raf && pa && !d.hidden) raf = requestAnimationFrame(rita); }
  function rita() {
    raf = 0; if (!pa || d.hidden) return; x.clearRect(0, 0, W, H);
    for (var i = 0; i < p.length; i++) {
      var q = p[i]; q.fas += .008; q.x += q.vx + Math.sin(q.fas) * .2 * dpr; q.y += q.vy; if (q.y > H + 12 || q.x < -20 || q.x > W + 20) q = p[i] = nytt(false);
      x.globalAlpha = .42 + .25 * Math.sin(q.fas * 2); x.fillStyle = q.k ? GLIMT : LJUS; x.beginPath(); x.ellipse(q.x, q.y, q.r * 1.8, q.r * .8, q.fas, 0, 6.28); x.fill();
    }
    raf = requestAnimationFrame(rita);
  }
  var scen = d.getElementById('scen');
  if (scen && !stilla) {
    duk = d.createElement('canvas'); duk.className = 'fron'; duk.setAttribute('aria-hidden', 'true'); scen.insertBefore(duk, scen.firstChild); x = duk.getContext('2d'); storlek();
    for (var n = 0; n < (innerWidth < 700 ? 18 : 36); n++) p.push(nytt(true));
    addEventListener('resize', storlek); d.addEventListener('visibilitychange', starta);
  }

  alla(scen ? '#scen > .vy' : 'main > section').forEach(titta);
  if (scen) new MutationObserver(function () { alla('#scen > .vy').forEach(titta); }).observe(scen, { childList: true });   // slutstationen läggs till efteråt
  var niva = scen ? null : d.getElementById('niva');   // mobilen: ny poängnivå
  if (niva) { var sist = ''; new MutationObserver(function () { if (niva.textContent === sist) return; sist = niva.textContent; niva.classList.remove('ny'); void niva.offsetWidth; niva.classList.add('ny'); }).observe(niva, { childList: true }); }
  if (stilla) return;

  /* En ring där man trycker */
  d.addEventListener('pointerdown', function (e) {
    var k = e.target.closest && e.target.closest('.knapp, .valkort, .stodkort'); if (!k || k.disabled) return;
    var r = k.getBoundingClientRect(), s = Math.max(r.width, r.height), o = d.createElement('span'); o.className = 'ring'; o.setAttribute('aria-hidden', 'true');
    o.style.cssText = 'width:' + s + 'px;height:' + s + 'px;left:' + (e.clientX - r.left - s / 2) + 'px;top:' + (e.clientY - r.top - s / 2) + 'px'; k.appendChild(o); setTimeout(function () { o.remove(); }, 750);
  }, { passive: true });

  /* Korten lutar högst 4 grader mot pekaren, bara med mus */
  if (!matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  d.addEventListener('pointermove', function (e) {
    var k = e.target.closest && e.target.closest('.valkort, .stodkort'); if (!k) return; var r = k.getBoundingClientRect();
    k.style.willChange = 'transform'; k.style.transform = 'perspective(900px) rotateX(' + (-8 * ((e.clientY - r.top) / r.height - .5)).toFixed(2) + 'deg) rotateY(' + (8 * ((e.clientX - r.left) / r.width - .5)).toFixed(2) + 'deg) translateY(-3px)';
  }, { passive: true });
  d.addEventListener('pointerout', function (e) { var k = e.target.closest && e.target.closest('.valkort, .stodkort'); if (k && !k.contains(e.relatedTarget)) k.style.transform = k.style.willChange = ''; }, { passive: true });
})();
