/* Säter–Hedemoraspåret: dela resultatet eller själva quizen. Ritar en resultatbild (1080 × 1350, passar Instagram) och visar delningsknappar.
   Instagram har ingen delningslänk på webben: där går det via telefonens delningsmeny eller genom att spara bilden. */
(function () {
  var ADRESS = 'https://systemicactions.com/saterhedemorasparet', MAX = 130;
  function laddaBild(src) { return new Promise(function (ok) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = function () { ok(null); }; i.src = src; }); }
  function rader(c, text, x, y, bredd, radhojd) {
    var ord = String(text).split(' '), rad = '';
    ord.forEach(function (o) { var prov = rad ? rad + ' ' + o : o; if (c.measureText(prov).width > bredd && rad) { c.fillText(rad, x, y); y += radhojd; rad = o; } else rad = prov; });
    if (rad) { c.fillText(rad, x, y); y += radhojd; } return y;
  }
  function bild(o) {
    var fonter = document.fonts && document.fonts.load ? Promise.all([document.fonts.load('500 96px Newsreader'), document.fonts.load('400 30px "Plex Mono"')]).catch(function () {}) : Promise.resolve();
    return Promise.all([laddaBild('/assets/saterhedemorasparet/bild/saterdalen-a.jpg?v=1'), fonter]).then(function (r) {
      var W = 1080, H = 1350, cv = document.createElement('canvas'); cv.width = W; cv.height = H; var c = cv.getContext('2d'), img = r[0];
      var g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#22433A'); g.addColorStop(.6, '#183229'); g.addColorStop(1, '#0F211B'); c.fillStyle = g; c.fillRect(0, 0, W, H);
      if (img) { var h = 520, s = Math.max(W / img.width, h / img.height), w2 = img.width * s, h2 = img.height * s; c.save(); c.beginPath(); c.rect(0, 0, W, h); c.clip(); c.drawImage(img, (W - w2) / 2, (h - h2) / 2, w2, h2); c.restore();
        var t = c.createLinearGradient(0, h - 160, 0, h); t.addColorStop(0, 'rgba(24,50,41,0)'); t.addColorStop(1, '#1d3a31'); c.fillStyle = t; c.fillRect(0, h - 160, W, 160); }
      c.textBaseline = 'alphabetic'; c.fillStyle = '#E0A57A'; c.font = '400 28px "Plex Mono", monospace';
      c.fillText('SÄTER–HEDEMORASPÅRET · TIO PLATSER I TRAKTEN', 80, 620);
      c.fillStyle = '#ECE7DC'; c.font = '500 92px Newsreader, Georgia, serif'; var y = rader(c, o.rubrik, 80, 730, W - 160, 100);
      c.fillStyle = '#E0A57A'; c.font = '400 44px Newsreader, Georgia, serif'; y = rader(c, o.under || '', 80, y + 10, W - 160, 56) + 20;
      (o.lista || []).slice(0, 6).forEach(function (x, i) {
        c.fillStyle = '#2E5548'; c.fillRect(80, y - 44, W - 160, 2);
        c.fillStyle = '#ECE7DC'; c.font = '400 46px Newsreader, Georgia, serif'; c.textAlign = 'left'; c.fillText((i + 1) + '.  ' + x[0], 80, y + 12);
        c.fillStyle = '#E0A57A'; c.font = '500 50px Newsreader, Georgia, serif'; c.textAlign = 'right'; c.fillText(String(x[1]), W - 80, y + 12); c.textAlign = 'left'; y += 74;
      });
      c.fillStyle = '#AFBBB3'; c.font = '400 26px "Plex Mono", monospace'; c.fillText('systemicactions.com/saterhedemorasparet', 80, H - 70);
      return new Promise(function (ok) { cv.toBlob(function (b) { ok(b); }, 'image/png'); });
    });
  }
  function knapp(text, klass) { var b = document.createElement('button'); b.type = 'button'; b.textContent = text; b.className = klass; return b; }
  /* o: { rubrik, under, lista?, text } */
  function visa(hallare, o) {
    hallare.textContent = ''; hallare.hidden = false;
    var h = document.createElement('p'); h.className = 'delarubrik mono'; h.textContent = 'Dela resultatet'; hallare.appendChild(h);
    var rad = document.createElement('p'); rad.className = 'delarad'; hallare.appendChild(rad);
    var not = document.createElement('p'); not.className = 'delanot'; hallare.appendChild(not);
    var text = o.text + ' ' + ADRESS, fil = null, lank = document.createElement('a');
    var fb = knapp('Facebook', 'knapp delaknapp'), spara = knapp('Spara bilden', 'knapp delaknapp'), dela = knapp('Dela …', 'knapp delaknapp');
    fb.onclick = function () { window.open('https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(ADRESS), '_blank', 'noopener'); };
    spara.disabled = true; spara.onclick = function () { if (fil) { lank.href = URL.createObjectURL(fil); lank.download = 'saterhedemorasparet-resultat.png'; lank.click(); } };
    dela.hidden = !navigator.share;
    dela.onclick = function () {
      var data = { title: 'Säter–Hedemoraspåret', text: text };
      if (fil && navigator.canShare && navigator.canShare({ files: [fil] })) data.files = [fil]; else data.url = ADRESS;
      navigator.share(data).catch(function () {});
    };
    rad.appendChild(dela); rad.appendChild(fb); rad.appendChild(spara);
    not.textContent = navigator.share ? 'Instagram: tryck Dela och välj Instagram, eller spara bilden och lägg upp den. Facebook delar länken till spelet; lägg till bilden själv om du vill visa poängen.'
      : 'Instagram har ingen delning från webbläsaren på datorn: spara bilden och lägg upp den. Facebook delar länken till spelet.';
    return bild(o).then(function (b) {
      if (!b) return; try { fil = new File([b], 'saterhedemorasparet-resultat.png', { type: 'image/png' }); } catch (e) { fil = b; }
      spara.disabled = false;
      var img = new Image(); img.alt = 'Resultatbild: ' + o.rubrik; img.className = 'delabild'; img.src = URL.createObjectURL(b); hallare.insertBefore(img, rad);
    });
  }
  /* Dela själva quizen (inte ett resultat): telefonens delningsmeny, Facebook eller kopierad länk. */
  function quiz(hallare) {
    hallare.textContent = ''; hallare.hidden = false;
    var TEXT = 'Säter–Hedemoraspåret: en frågeresa i tio delar genom Säter och Hedemora, från Östra Silvberg och Säterdalen till Garpenberg och Stjärnsund. Hur väl kan du södra Dalarna?';
    var h = document.createElement('p'); h.className = 'delarubrik mono'; h.textContent = 'Dela quizen'; hallare.appendChild(h);
    var rad = document.createElement('p'); rad.className = 'delarad'; hallare.appendChild(rad);
    var not = document.createElement('p'); not.className = 'delanot'; hallare.appendChild(not);
    var dela = knapp('Dela …', 'knapp delaknapp'), fb = knapp('Facebook', 'knapp delaknapp'), kop = knapp('Kopiera länken', 'knapp delaknapp');
    dela.hidden = !navigator.share;
    dela.onclick = function () { navigator.share({ title: 'Säter–Hedemoraspåret', text: TEXT, url: ADRESS }).catch(function () {}); };
    fb.onclick = function () { window.open('https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(ADRESS), '_blank', 'noopener'); };
    kop.onclick = function () {
      var klart = function () { kop.textContent = 'Länken är kopierad'; setTimeout(function () { kop.textContent = 'Kopiera länken'; }, 2500); };
      var reserv = function () { var t = document.createElement('textarea'); t.value = ADRESS; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0'; document.body.appendChild(t); t.select(); try { document.execCommand('copy'); klart(); } catch (e) { not.textContent = ADRESS; } t.remove(); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(ADRESS).then(klart, reserv); else reserv();
    };
    rad.appendChild(dela); rad.appendChild(fb); rad.appendChild(kop);
    not.textContent = navigator.share ? 'Instagram: tryck Dela och välj Instagram, eller kopiera länken och klistra in den i en händelse eller ett meddelande.'
      : 'Instagram har ingen delning från webbläsaren på datorn: kopiera länken och klistra in den i en händelse eller ett meddelande.';
  }
  window.SaterHedemoraDela = { visa: visa, bild: bild, quiz: quiz, MAX: MAX };
})();
