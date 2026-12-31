/* Startsidan: affischer och rubriker glider in när de kommer i bild (start.css, klassen .liv). Följer Vreta Collective 3.0, "Interaktivt och rörelse".
   Utan den här filen, eller när man har bett om mindre rörelse, syns allt direkt. Direction, Ideas, text and design by MS, editing and generation by AI. */
(function () {
  'use strict';
  if (!('IntersectionObserver' in window) || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
  var alla = Array.prototype.slice.call(document.querySelectorAll('.affischer li, .del > h2')); if (!alla.length) return;
  var se = new IntersectionObserver(function (poster) {
    poster.forEach(function (p) { if (p.isIntersecting) { p.target.classList.add('syns'); se.unobserve(p.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  alla.forEach(function (x) { var i = 0, s = x; while ((s = s.previousElementSibling)) i++; x.style.setProperty('--i', Math.min(i, 5)); se.observe(x); });
  document.documentElement.classList.add('liv');
  setTimeout(function () { alla.forEach(function (x) { x.classList.add('syns'); }); }, 6000);   // om något ändå inte har visats
})();
