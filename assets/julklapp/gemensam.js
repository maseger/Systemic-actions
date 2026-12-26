/* Julspåret: gemensamt för skärm och mobil (inga svar här). */
(function () {
  var URL0 = 'https://sipqfhztzndojvejxlik.supabase.co/rest/v1/';
  var KEY = 'sb_publishable_aferBQD0asIV9TPcG4KKeA_W9J2wM3C';
  function rest(path, opt) {
    opt = opt || {};
    opt.headers = Object.assign({ apikey: KEY, Authorization: 'Bearer ' + KEY, 'Content-Type': 'application/json' }, opt.headers || {});
    opt.cache = 'no-store';
    return fetch(URL0 + path, opt).then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.status === 204 ? null : r.text().then(function (t) { return t ? JSON.parse(t) : null; });
    });
  }
  function sno(antal) {
    var box = document.createElement('div'); box.className = 'sno'; box.setAttribute('aria-hidden', 'true');
    for (var i = 0; i < antal; i++) {
      var f = document.createElement('i'), s = 2 + Math.random() * 4;
      f.style.cssText = 'left:' + (Math.random() * 100) + 'vw;width:' + s + 'px;height:' + s + 'px;opacity:' + (0.2 + Math.random() * 0.45) +
        ';animation-duration:' + (14 + Math.random() * 18) + 's;animation-delay:-' + (Math.random() * 30) + 's;--dx:' + (Math.random() * 8 - 4) + 'vw';
      box.appendChild(f);
    }
    document.body.appendChild(box);
  }
  window.Jul = { rest: rest, sno: sno };
})();
