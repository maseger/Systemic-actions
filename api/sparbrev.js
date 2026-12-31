'use strict';

// Nyhetsbrevet för Sverigespåret (sverigesparet.com).
// POST /api/sparbrev { email, lang, website }  -> mejlar en bekräftelselänk. Inget sparas.
// GET  /api/sparbrev?t=<token>                 -> lägger till adressen i Resend, bara för ämnet "Sverigespåret · Nya orter".
// Breven skickas som broadcast till segmentet General med ämnet TOPIC; Resend sköter avanmälan.

const { SEGMENTS, EMAIL_RE, sign, unsign, resend, esc } = require('./_lib/shared');

const FROM = 'Sverigespåret <mattias@systemicactions.com>';
const HOME = 'https://sverigesparet.com';
const SEGMENT = 'ddefefde-4fd4-4d17-8a93-a48224733468'; // General
const TOPIC = '2742171a-fce9-4153-8bcc-e4c185bb66ef';   // Sverigespåret · Nya orter

// [ämne, hälsning, text, knapp, bortse, tack-rubrik, tack-text, till sidan, utgången, fel]
const T = {
  sv: ['Bekräfta att du vill ha brevet från Sverigespåret', 'Hej!', 'Tryck på knappen, så får du ett kort brev när det finns en ny ort att spela.', 'Ja, jag vill ha brevet', 'Har du inte bett om det här kan du bortse från mejlet. Då händer ingenting.', 'Välkommen ombord!', 'Nu får du ett brev när nästa ort öppnar.', 'Till alla spår', 'Länken gäller inte längre. Anmäl dig igen, så får du en ny.', 'Något gick fel. Prova länken igen om en stund.'],
  en: ['Confirm that you want the letter from Sverigespåret', 'Hello!', 'Press the button and you will get a short letter when there is a new place to play.', 'Yes, send me the letter', 'If you did not ask for this, just ignore this email. Nothing will happen.', 'Welcome aboard!', 'You will get a letter when the next place opens.', 'See all trails', 'This link is no longer valid. Sign up again and you will get a new one.', 'Something went wrong. Please try the link again in a while.'],
  es: ['Confirma que quieres recibir la carta de Sverigespåret', '¡Hola!', 'Pulsa el botón y recibirás una carta breve cuando haya un lugar nuevo para jugar.', 'Sí, quiero la carta', 'Si no lo has pedido tú, ignora este correo. No pasará nada.', '¡Bienvenido a bordo!', 'Recibirás una carta cuando se abra el próximo lugar.', 'Ver todas las rutas', 'El enlace ya no es válido. Suscríbete otra vez y recibirás uno nuevo.', 'Algo ha fallado. Prueba el enlace de nuevo dentro de un rato.'],
  fr: ['Confirmez votre inscription à la lettre de Sverigespåret', 'Bonjour !', 'Appuyez sur le bouton et vous recevrez une courte lettre dès qu’il y aura un nouveau lieu à jouer.', 'Oui, je veux la lettre', 'Si vous n’avez rien demandé, ignorez cet e-mail. Il ne se passera rien.', 'Bienvenue à bord !', 'Vous recevrez une lettre à l’ouverture du prochain lieu.', 'Voir tous les parcours', 'Ce lien n’est plus valable. Inscrivez-vous de nouveau pour en recevoir un autre.', 'Une erreur est survenue. Réessayez le lien dans un moment.'],
  de: ['Bestätige, dass du den Brief von Sverigespåret möchtest', 'Hallo!', 'Drück auf den Knopf, dann bekommst du einen kurzen Brief, wenn es einen neuen Ort zu spielen gibt.', 'Ja, ich möchte den Brief', 'Wenn du das nicht angefordert hast, ignorier diese E-Mail einfach. Es passiert nichts.', 'Willkommen an Bord!', 'Du bekommst einen Brief, wenn der nächste Ort öffnet.', 'Alle Touren ansehen', 'Der Link ist nicht mehr gültig. Melde dich noch einmal an, dann bekommst du einen neuen.', 'Etwas ist schiefgegangen. Versuch den Link bitte später noch einmal.'],
  fi: ['Vahvista, että haluat Sverigespåret-kirjeen', 'Hei!', 'Paina painiketta, niin saat lyhyen kirjeen, kun pelattavana on uusi paikka.', 'Kyllä, haluan kirjeen', 'Jos et pyytänyt tätä, voit jättää viestin huomiotta. Mitään ei tapahdu.', 'Tervetuloa kyytiin!', 'Saat kirjeen, kun seuraava paikka avautuu.', 'Katso kaikki reitit', 'Linkki ei ole enää voimassa. Tilaa uudelleen, niin saat uuden.', 'Jokin meni pieleen. Kokeile linkkiä hetken päästä uudelleen.'],
  ar: ['أكّد رغبتك في استلام رسالة Sverigespåret', 'مرحبًا!', 'اضغط الزر لتصلك رسالة قصيرة عندما يتوفر مكان جديد للعب.', 'نعم، أريد الرسالة', 'إذا لم تطلب هذا، فتجاهل الرسالة ولن يحدث شيء.', 'أهلًا بك على متن الرحلة!', 'ستصلك رسالة عندما يُفتح المكان القادم.', 'كل المسارات', 'لم يعد الرابط صالحًا. اشترك مرة أخرى لتحصل على رابط جديد.', 'حدث خطأ. جرّب الرابط مرة أخرى بعد قليل.']
};
const home = (l) => HOME + (l === 'sv' ? '/' : '/' + l);
const dir = (l) => (l === 'ar' ? ' dir="rtl"' : '');

function mail(l, link) {
  const c = T[l];
  return '<!doctype html><html lang="' + l + '"' + dir(l) + '><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0;padding:0;background:#F1EDE4">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"' + dir(l) + ' style="background:#F1EDE4"><tr><td align="center" style="padding:28px 14px">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:560px;background:#183229;border-radius:14px"><tr><td style="padding:34px 32px;font-family:Georgia,\'Times New Roman\',serif;font-size:19px;line-height:1.55;color:#ECE7DC">' +
    '<p style="margin:0 0 20px;font-size:34px;line-height:1.1">Sverige<em style="color:#E0A57A">spåret</em></p><p style="margin:0 0 12px">' + c[1] + '</p><p style="margin:0 0 26px">' + c[2] + '</p>' +
    '<p style="margin:0 0 28px"><a href="' + esc(link) + '" style="display:inline-block;background:#A65A2E;color:#F1EDE4;text-decoration:none;padding:14px 24px;border-radius:999px">' + c[3] + '</a></p>' +
    '<p style="margin:0;font-size:16px;color:#AFBBB3">' + c[4] + '</p></td></tr></table></td></tr></table></body></html>';
}

function page(res, status, l, h, p) {
  const c = T[l];
  res.setHeader('Content-Type', 'text/html; charset=utf-8'); res.setHeader('Cache-Control', 'no-store'); res.setHeader('Referrer-Policy', 'no-referrer');
  res.status(status).send('<!doctype html><html lang="' + l + '"' + dir(l) + '><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="theme-color" content="#183229"><title>Sverigespåret</title>' +
    '<link rel="stylesheet" href="/assets/julklapp/julklapp.css?v=1"><link rel="stylesheet" href="/assets/startsidor/start.css?v=4"></head><body><main class="start"><p class="mono kicker">Sverigespåret</p>' +
    (h ? '<h1 style="font-size:clamp(38px,8vw,72px)">' + h + '</h1>' : '') + '<p class="ingress">' + p + '</p><p class="genvag" style="margin:0"><a href="' + home(l) + '">' + c[7] + '</a></p></main></body></html>');
}

// Enkel spärr per varm instans: 5 anmälningar per adress och timme.
const HITS = new Map();
function limited(ip) {
  const now = Date.now(), l = (HITS.get(ip) || []).filter((t) => now - t < 3600e3); l.push(now); HITS.set(ip, l);
  if (HITS.size > 5000) HITS.clear();
  return l.length > 5;
}

async function signup(req, res) {
  let b = req.body || {}; if (typeof b === 'string') { try { b = JSON.parse(b); } catch (e) { b = {}; } }
  const email = String(b.email || '').trim().toLowerCase(), l = Object.prototype.hasOwnProperty.call(T, b.lang) ? b.lang : 'sv';
  if (b.website) return res.status(200).json({ ok: true }); // fälla för robotar
  if (!EMAIL_RE.test(email) || email.length > 254) return res.status(400).json({ ok: false });
  if (limited(String(req.headers['x-forwarded-for'] || '').split(',')[0])) return res.status(429).json({ ok: false });
  const link = HOME + '/api/sparbrev?t=' + encodeURIComponent(sign('sparbrev', { e: email, l })), c = T[l];
  const r = await resend('POST', '/emails', { from: FROM, to: [email], reply_to: 'mattias@systemicactions.com', subject: c[0], html: mail(l, link), text: [c[1], '', c[2], '', link, '', c[4]].join('\n') });
  if (!r.ok) { console.error('sparbrev: mejlet gick inte iväg', r.status, r.data); return res.status(502).json({ ok: false }); }
  return res.status(200).json({ ok: true });
}

async function confirm(req, res) {
  const d = unsign('sparbrev', req.query && req.query.t);
  if (!d || !T[d.l] || !EMAIL_RE.test(d.e || '')) return page(res, 400, 'sv', '', T.sv[8] + '<br><span lang="en">' + T.en[8] + '</span>');
  if (d.expired) return page(res, 410, d.l, '', T[d.l][8]);
  const id = '/contacts/' + encodeURIComponent(d.e), topics = [{ id: TOPIC, subscription: 'opt_in' }], properties = { spar_sprak: d.l };
  const must = (r, vad) => { if (!r.ok) throw new Error(vad + ' ' + r.status + ' ' + JSON.stringify(r.data)); };
  const found = await resend('GET', id);
  if (found.ok && found.data && found.data.id) {
    if (found.data.unsubscribed) {
      // Hen har avslutat allt från systemicactions.com. Ja till det här brevet är inte ja till de andra listorna.
      for (const s of Object.values(SEGMENTS)) await resend('DELETE', id + '/segments/' + s);
      must(await resend('PATCH', id, { unsubscribed: false }), 'unsubscribed');
    }
    must(await resend('PATCH', id + '/topics', topics), 'topics');
    const s = await resend('POST', id + '/segments/' + SEGMENT); if (!s.ok && s.status !== 409) must(s, 'segment');
    const p = await resend('PATCH', id, { properties }); if (!p.ok) console.error('sparbrev: språket sparades inte', p.status, p.data);
  } else if (found.status === 404) {
    must(await resend('POST', '/contacts', { email: d.e, unsubscribed: false, segments: [{ id: SEGMENT }], topics, properties }), 'create');
  } else must(found, 'get');
  return page(res, 200, d.l, T[d.l][5], T[d.l][6]);
}

module.exports = async (req, res) => {
  try {
    if (req.method === 'POST') return await signup(req, res);
    if (req.method === 'GET') return await confirm(req, res);
    res.setHeader('Allow', 'GET, POST'); return res.status(405).json({ ok: false });
  } catch (e) {
    console.error(e);
    if (req.method !== 'GET') return res.status(500).json({ ok: false });
    const d = unsign('sparbrev', req.query && req.query.t); return page(res, 500, d && T[d.l] ? d.l : 'sv', '', T[d && T[d.l] ? d.l : 'sv'][9]);
  }
};
