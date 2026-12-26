/* Language before first paint, for readers in Sweden (and wherever the country is unknown):
   ?lang=, then the saved choice, else the browser language. vercel.json serves this file or
   sprak-utl.js as /b1/sprak.js, by the country of the request. Nothing is stored. */
(function () {
  var l = null, q = null;
  try { q = (/[?&]lang=(sv|en)\b/.exec(location.search) || [])[1] || null; } catch (e) {}
  try { l = q || localStorage.getItem('sa-lang'); } catch (e) { l = q; }
  if (l !== 'sv' && l !== 'en') l = /^en/i.test(navigator.language || '') ? 'en' : 'sv';
  document.documentElement.setAttribute('data-lang', l);
  document.documentElement.lang = l;
})();
