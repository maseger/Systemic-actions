/* Band I pages: language switch and the poem recording.
   The audio block stays hidden until its file has loaded; with no file the page is complete without it. */
(function () {
  'use strict';
  var root = document.documentElement;

  function setLang(lang, save) {
    root.setAttribute('data-lang', lang);
    root.lang = lang;
    document.querySelectorAll('[data-set-lang]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.getAttribute('data-set-lang') === lang));
    });
    document.querySelectorAll('[data-label-sv]').forEach(function (n) {
      n.setAttribute('aria-label', n.getAttribute('data-label-' + lang) || '');
    });
    if (save) {
      try { localStorage.setItem('sa-lang', lang); } catch (e) {}
      try { history.replaceState(null, '', location.pathname + '?lang=' + lang + location.hash); } catch (e) {}
    }
    document.dispatchEvent(new CustomEvent('sa-lang', { detail: lang }));
  }
  document.querySelectorAll('[data-set-lang]').forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.getAttribute('data-set-lang'), true); });
  });
  setLang(root.getAttribute('data-lang') === 'en' ? 'en' : 'sv', false);

  /* Recording: /b1/ljud.json lists the files in /assets/b1/ljud/ that exist. The page asks for a
     recording only when it is listed, so a missing file never costs a failed request. If a listed
     file still cannot be played, the player is taken away again. */
  /* Allowed names: the five poems (p0-p4) and the twenty-seven words of wisdom (v + chapter). */
  var box = document.querySelector('.ljud[data-fil]');
  if (box && window.fetch) {
    var lista = null;
    /* The recording follows the language: data-fil is the Swedish file, data-fil-en the English one.
       Where the English one is not listed, the Swedish recording is offered instead. */
    var rita = function () {
      var d = lista, files = (d && Array.isArray(d.filer)) ? d.filer : [];
      var ok = function (f) { return !!f && files.indexOf(f) >= 0 && /^(p[0-4]|v(0|1|2|3|4|5|6|7|8|9|10|11|12|13|14|15|16|17|18|19|20|21|22|23|24|25|26))-(sv|en)\.mp3$/.test(f); };
      var en = root.getAttribute('data-lang') === 'en';
      var file = en && ok(box.getAttribute('data-fil-en')) ? box.getAttribute('data-fil-en') : box.getAttribute('data-fil');
      var old = box.querySelector('audio');
      if (!ok(file)) { if (old) old.remove(); box.hidden = true; return; }
      /* /assets/ is cached for a week, so a replaced recording gets the version from ljud.json in its address. */
      var v = (d && /^[0-9a-z.-]{1,12}$/.test(String(d.version || ''))) ? '?v=' + d.version : '';
      var src = '/assets/b1/ljud/' + file + v;
      if (old && old.getAttribute('src') === src) return;
      if (old) old.remove();
      var audio = document.createElement('audio');
      audio.controls = true;
      audio.preload = 'metadata';
      audio.src = src;
      audio.setAttribute('aria-labelledby', 'ljud-rubrik');
      audio.addEventListener('error', function () { box.hidden = true; audio.remove(); });
      box.appendChild(audio);
      box.hidden = false;
    };
    fetch('/b1/ljud.json', { cache: 'no-cache', credentials: 'omit' }).then(function (r) {
      return r.ok ? r.json() : { filer: [] };
    }).then(function (d) {
      lista = d; rita();
      document.addEventListener('sa-lang', rita);
    }).catch(function () { /* offline or blocked: the page stays complete without the player */ });
  }
})();
