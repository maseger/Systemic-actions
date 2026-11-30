/* Dela-raden: Facebook, LinkedIn, WhatsApp, Messenger, SMS, Instagram och telefonens egen delning.
   Instagram och (på dator) Messenger har ingen webblänk för delning: där används telefonens
   delningsruta när den finns, annars kopieras länken. Inga spårare, inga skript från tredje part. */
(function () {
  'use strict';
  function sv() { return document.documentElement.getAttribute('data-lang') !== 'en'; }
  function t(a, b) { return sv() ? a : b; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var S = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">';
  /* Egna, neutrala symboler. Inga varumärkeslogotyper. Namnet finns som aria-label och title. */
  var IKON = {
    Facebook: S + '<path d="M7 11v9H4v-9h3z"/><path d="M7 11l4-7c1.4 0 2.5 1.1 2.5 2.5V10h4.6a2 2 0 0 1 2 2.3l-.9 6a2 2 0 0 1-2 1.7H7"/></svg>',
    LinkedIn: S + '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5.5A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5V7M3 13h18"/></svg>',
    WhatsApp: S + '<path d="M12 4a8 8 0 0 0-6.9 12L4 20l4.2-1.1A8 8 0 1 0 12 4z"/></svg>',
    Messenger: S + '<path d="M3 4h11v8H8l-3 3v-3H3z"/><path d="M17 9h4v8h-2v3l-3-3h-5v-2"/></svg>',
    SMS: S + '<path d="M4 5h16v11H9l-5 4z"/><path d="M8.5 10.5h.01M12 10.5h.01M15.5 10.5h.01"/></svg>',
    Instagram: S + '<path d="M4 8h3l1.5-2h7L17 8h3v11H4z"/><circle cx="12" cy="13.3" r="3.4"/></svg>',
    dela: S + '<circle cx="6" cy="12" r="2.3"/><circle cx="17.5" cy="6" r="2.3"/><circle cx="17.5" cy="18" r="2.3"/><path d="M8 11l7.4-4M8 13l7.4 4"/></svg>',
    lank: S + '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>'
  };
  /* Egna symbolfiler: finns /assets/b1/ikoner/<namn>.svg (facebook, linkedin, whatsapp, messenger, sms,
     instagram) visas den i stället för den neutrala symbolen, färgad som texten. Saknas filen händer inget. */
  var FIL = {};
  function egen(el) {
    [].forEach.call(el.querySelectorAll('[data-ikon]'), function (k) {
      var n = k.getAttribute('data-ikon'), src = '/assets/b1/ikoner/' + n + '.svg';
      function byt() { k.innerHTML = '<span class="dela-ikon" style="-webkit-mask-image:url(' + src + ');mask-image:url(' + src + ')"></span>'; }
      if (FIL[n] === true) return byt();
      if (FIL[n] === false) return;
      var i = new Image();
      i.onload = function () { FIL[n] = true; byt(); };
      i.onerror = function () { FIL[n] = false; };
      i.src = src;
    });
  }
  function namn(n) { return ' aria-label="' + n + '" title="' + n + '"'; }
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
        return l[1] ? '<a href="' + esc(l[1]) + '"' + (/^https:/.test(l[1]) ? ' target="_blank" rel="noopener noreferrer"' : '') + namn(t('Dela på ', 'Share on ') + l[0]) + ' data-ikon="' + l[0].toLowerCase() + '">' + IKON[l[0]] + '</a>'
          : '<button type="button" data-kopiera="' + l[0] + '"' + namn(t('Dela på ', 'Share on ') + l[0]) + ' data-ikon="' + l[0].toLowerCase() + '">' + IKON[l[0]] + '</button>';
      }).join('') +
      (navigator.share ? '<button type="button" data-dela' + namn(t('Fler sätt att dela', 'More ways to share')) + '>' + IKON.dela + '</button>' : '') +
      '<button type="button" data-kopiera=""' + namn(t('Kopiera länk', 'Copy link')) + '>' + IKON.lank + '</button></div><p class="dela-svar" role="status" aria-live="polite"></p>';
    egen(el);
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
