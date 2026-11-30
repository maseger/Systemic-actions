/* Dela-raden: Facebook, LinkedIn, WhatsApp, Messenger, SMS, Instagram och telefonens egen delning.
   Instagram och (på dator) Messenger har ingen webblänk för delning: där används telefonens
   delningsruta när den finns, annars kopieras länken. Inga spårare, inga skript från tredje part. */
(function () {
  'use strict';
  function sv() { return document.documentElement.getAttribute('data-lang') !== 'en'; }
  function t(a, b) { return sv() ? a : b; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var mobil = /Android|iPhone|iPad|iPod/i.test(navigator.userAgent);

  function bygg(el) {
    var url = el.getAttribute('data-url') || location.href.split('#')[0].split('?')[0];
    var text = el.getAttribute(sv() ? 'data-text-sv' : 'data-text-en') || el.getAttribute('data-text-sv') || document.title;
    var u = encodeURIComponent(url), tu = encodeURIComponent(text + ' ' + url);
    var lankar = [
      ['Facebook', 'https://www.facebook.com/sharer/sharer.php?u=' + u],
      ['LinkedIn', 'https://www.linkedin.com/sharing/share-offsite/?url=' + u],
      ['WhatsApp', 'https://wa.me/?text=' + tu],
      ['Messenger', mobil ? 'fb-messenger://share/?link=' + u : null],
      ['SMS', 'sms:?&body=' + tu],
      ['Instagram', null]
    ];
    el.innerHTML = '<p class="rubrik">' + t('Dela', 'Share') + '</p><div class="dela-rad">' +
      lankar.map(function (l) {
        return l[1] ? '<a href="' + esc(l[1]) + '"' + (/^https:/.test(l[1]) ? ' target="_blank" rel="noopener noreferrer"' : '') + '>' + l[0] + '</a>'
          : '<button type="button" data-kopiera="' + l[0] + '">' + l[0] + '</button>';
      }).join('') +
      (navigator.share ? '<button type="button" data-dela>' + t('Fler …', 'More …') + '</button>' : '') +
      '<button type="button" data-kopiera="">' + t('Kopiera länk', 'Copy link') + '</button></div><p class="dela-svar" role="status" aria-live="polite"></p>';
    var svar = el.querySelector('.dela-svar');
    function kopiera(app) {
      var klart = function () {
        svar.textContent = app ? t('Länken är kopierad. Klistra in den i ' + app + '.', 'Link copied. Paste it into ' + app + '.') : t('Länken är kopierad.', 'Link copied.');
      };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(klart, function () { svar.textContent = url; });
      else svar.textContent = url;
    }
    el.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var app = b.getAttribute('data-kopiera');
      if (b.hasAttribute('data-dela') || (app && navigator.share)) {
        navigator.share({ title: document.title, text: text, url: url }).catch(function () {});
      } else kopiera(app);
    });
  }
  function alla() { [].forEach.call(document.querySelectorAll('.dela[data-auto]'), bygg); }
  window.saDela = bygg;
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', alla); else alla();
  document.addEventListener('sa-lang', alla);
})();
