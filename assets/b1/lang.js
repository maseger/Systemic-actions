/* Choose the interface language before first paint: ?lang=, then the saved choice (same key as
   the home page), else the browser language. These pages belong to the Swedish edition of
   Volume I, so a reader with no choice and a non-English browser gets Swedish. */
(function () {
  var l = null, q = null;
  try { q = (/[?&]lang=(sv|en)\b/.exec(location.search) || [])[1] || null; } catch (e) {}
  try { l = q || localStorage.getItem('sa-lang'); } catch (e) { l = q; }
  if (l !== 'sv' && l !== 'en') l = /^en/i.test(navigator.language || '') ? 'en' : 'sv';
  document.documentElement.setAttribute('data-lang', l);
  document.documentElement.lang = l;
})();
