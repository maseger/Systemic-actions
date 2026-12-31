'use strict';

// Nyhetsbrevet när ett nytt spår har kommit ut (sverigesparet.com).
// POST /api/sparutskick                 -> jämför spåren på sajten med breven i Resend och gör ett brev om det som är nytt.
// GET  /api/sparutskick?visa=<slug>&sprak=sv|en -> brevet i webbläsaren, på det språk man väljer. Rör inte Resend.
//
// Brevet blir bara ett UTKAST i Resend tills miljövariabeln SPARBREV_SKICKA är "ja" i Vercel. Sätt den inte utan Mattias ja.
// Adressen är öppen, men det går inte att styra innehållet: allt läses ur de spår som redan ligger på sajten, varje spår kommer med i ett
// enda brev (spårens namn står i brevets namn i Resend, så minnet finns där) och det blir högst ett brev om dagen.
// Mottagare: segmentet General, bara de som har sagt ja till ämnet "Sverigespåret · Nya orter". Resend sköter avanmälan.
// Direction, Ideas, text and design by MS, editing and generation by AI.

const { resend, esc } = require('./_lib/shared');

const FROM = 'Sverigespåret <mattias@systemicactions.com>';
const SITE = 'https://systemicactions.com';
const HOME = 'https://sverigesparet.com';
const SEGMENT = 'ddefefde-4fd4-4d17-8a93-a48224733468'; // General
const TOPIC = '2742171a-fce9-4153-8bcc-e4c185bb66ef';   // Sverigespåret · Nya orter
const PREFIX = 'Sverigespåret · nya orter · ';
const PER_BREV = 6, DYGN = 20 * 3600e3;
// Fanns redan när utskicket byggdes: de ska inte komma i något brev.
const FORE = ['danderydssparet', 'ekerosparet', 'fagerstasparet', 'gotlandssparet', 'gavlesparet', 'lidingosparet', 'nackasparet', 'norrmalmssparet', 'nyarssparet', 'sigtunasparet', 'siljanssparet', 'solnasparet',
  'saterhedemorasparet', 'sodersparet', 'tyresosparet', 'upplandssparet', 'uppsalasparet', 'vallentunasparet', 'vretasparet', 'vaddosparet', 'varmdosparet', 'adalssparet', 'ostermalmssparet', 'skanesparet'];

async function json(path) {
  const r = await fetch(SITE + path, { cache: 'no-store' });
  if (!r.ok) throw new Error(path + ' ' + r.status);
  return r.json();
}
const stor = (s) => s.charAt(0).toUpperCase() + s.slice(1);
async function spar(slug, ort) {   // namn och beskrivning på båda språken, ur spårets eget paket
  const p = await json('/assets/' + slug + '/paket.json'), a = p.andra && p.andra.sprak === 'en' ? p.andra : null;
  return { slug, ort, sv: { namn: p.namn, text: stor(String(p.resa || '').replace(/^frågeresa /, '')) }, en: a && { namn: a.namn, text: stor(String(a.resa || '').replace(/^quiz journey /, '')) } };
}
function rada(l, och) { return l.length < 2 ? l.join('') : l.slice(0, -1).join(', ') + ' ' + och + ' ' + l[l.length - 1]; }

const T = {   // ett språk i taget; länken överst öppnar samma brev i webbläsaren på det andra språket
  sv: { nya: 'Nya orter: ', ny: 'Ny ort: ', och: 'och', flera: (n, o) => 'Nu går det att resa till ' + n + ' nya orter: ' + o + '.', en: (o) => 'Nu går det att resa till en ny ort: ' + o + '.', om: ' Tio platser, fem ledtrådar till varje och tre frågor när ni är framme.', spela: 'Spela', byt: 'In English', varfor: 'Du får brevet för att du har anmält dig på ', sluta: 'Avsluta brevet', hem: HOME },
  en: { nya: 'New places: ', ny: 'New place: ', och: 'and', flera: (n, o) => 'There are ' + n + ' new places to visit: ' + o + '.', en: (o) => 'There is a new place to visit: ' + o + '.', om: ' Ten places, five clues to each and three questions when you arrive.', spela: 'Play', byt: 'På svenska', varfor: 'You get this letter because you signed up at ', sluta: 'Unsubscribe', hem: HOME + '/en' }
};
function brev(nya, l, webb) {
  l = l === 'en' && nya.some((x) => x.en) ? 'en' : 'sv'; if (l === 'en') nya = nya.filter((x) => x.en);
  const t = T[l], orter = nya.map((x) => x.ort), F = "font-family:Georgia,'Times New Roman',serif;", annat = l === 'sv' ? 'en' : 'sv', byta = l === 'en' || nya.some((x) => x.en);
  const amne = (nya.length > 1 ? t.nya : t.ny) + rada(orter, t.och), hej = (nya.length > 1 ? t.flera(nya.length, rada(orter, t.och)) : t.en(orter[0])) + t.om, lank = SITE + '/api/sparutskick?visa=' + nya.map((x) => x.slug).join(',') + '&sprak=' + annat;
  const kort = (x) => '<tr><td style="padding:0 0 26px;' + F + 'font-size:19px;line-height:1.5;color:#ECE7DC">' +
    '<a href="' + SITE + '/' + x.slug + '?sprak=' + l + '"><img src="' + SITE + '/assets/startsidor/' + x.slug + '.jpg" width="496" height="279" border="0" alt="" style="display:block;width:100%;max-width:496px;height:auto;border-radius:10px"></a>' +
    '<p style="margin:14px 0 4px;font-size:26px;line-height:1.2;color:#E0A57A">' + esc(x[l].namn) + '</p><p style="margin:0 0 16px">' + esc(x[l].text) + '.</p>' +
    '<p style="margin:0"><a href="' + SITE + '/' + x.slug + '?sprak=' + l + '" style="display:inline-block;background:#A65A2E;color:#F1EDE4;text-decoration:none;padding:12px 24px;border-radius:999px">' + t.spela + '</a></p></td></tr>';
  const html = '<!doctype html><html lang="' + l + '"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + esc(amne) + '</title></head><body style="margin:0;padding:0;background:#F1EDE4">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#F1EDE4"><tr><td align="center" style="padding:28px 14px">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:560px;background:#183229;border-radius:14px"><tr><td style="padding:34px 32px">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' +
    (byta ? '<tr><td align="right" style="padding:0 0 14px;' + F + 'font-size:17px"><a href="' + esc(lank) + '" lang="' + annat + '" style="display:inline-block;color:#ECE7DC;text-decoration:none;border:1px solid #AFBBB3;padding:9px 18px;border-radius:999px">' + t.byt + '</a></td></tr>' : '') +
    '<tr><td style="padding:0 0 22px;' + F + 'font-size:19px;line-height:1.5;color:#ECE7DC"><p style="margin:0 0 18px;font-size:34px;line-height:1.1">Sverige<em style="color:#E0A57A">spåret</em></p><p style="margin:0">' + esc(hej) + '</p></td></tr>' +
    nya.map(kort).join('') +
    '<tr><td style="padding:20px 0 0;border-top:1px solid #2E5548;' + F + 'font-size:15px;line-height:1.5;color:#AFBBB3">' + (webb ? '<a href="' + t.hem + '" style="color:#E0A57A">sverigesparet.com</a>' : t.varfor + '<a href="' + t.hem + '" style="color:#E0A57A">sverigesparet.com</a>. <a href="{{{RESEND_UNSUBSCRIBE_URL}}}" style="color:#E0A57A">' + t.sluta + '</a>') + '</td></tr>' +
    '</table></td></tr></table></td></tr></table></body></html>';
  const text = ['Sverigespåret', ''].concat(byta ? [t.byt + ': ' + lank, ''] : [], [hej, ''], ...nya.map((x) => [x[l].namn, x[l].text + '.', SITE + '/' + x.slug + '?sprak=' + l, '']), [t.sluta + ': {{{RESEND_UNSUBSCRIBE_URL}}}']).join('\n');
  return { amne, html, text };
}

async function tidigare() {   // alla våra brev i Resend, nyast först
  const ut = []; let after = '';
  for (let i = 0; i < 20; i++) {
    const r = await resend('GET', '/broadcasts?limit=100' + (after ? '&after=' + after : ''));
    if (!r.ok || !r.data || !Array.isArray(r.data.data)) throw new Error('broadcasts ' + r.status);
    ut.push(...r.data.data); if (!r.data.has_more || !r.data.data.length) return ut.filter((b) => String(b.name || '').startsWith(PREFIX)).map((b) => ({ id: b.id, status: b.status, tid: Date.parse(b.created_at) || 0, spar: b.name.slice(PREFIX.length).split(' ') }));
    after = r.data.data[r.data.data.length - 1].id;
  }
  throw new Error('broadcasts: för många sidor');   // hellre inget brev än samma brev två gånger
}

async function utskick() {
  const orter = await json('/assets/startsidor/orter.json');
  const forra = await tidigare(), med = new Set(FORE.concat(...forra.map((b) => b.spar)));
  const kvar = Object.keys(orter).filter((s) => /^[a-z0-9-]+sparet$/.test(s) && orter[s].landskap && !med.has(s));
  if (!kvar.length) return { status: 'inget nytt' };
  if (forra.some((b) => Date.now() - b.tid < DYGN)) return { status: 'väntar till i morgon', nya: kvar };
  const nya = await Promise.all(kvar.slice(0, PER_BREV).map((s) => spar(s, orter[s].ort))), b = brev(nya), skarpt = process.env.SPARBREV_SKICKA === 'ja';
  const r = await resend('POST', '/broadcasts', { segment_id: SEGMENT, topic_id: TOPIC, name: PREFIX + nya.map((x) => x.slug).join(' '), from: FROM, reply_to: 'mattias@systemicactions.com', subject: b.amne, html: b.html, text: b.text });
  if (!r.ok || !r.data || !r.data.id) throw new Error('skapa ' + r.status + ' ' + JSON.stringify(r.data));
  // Två anrop samtidigt: det äldsta brevet gäller, det andra tas bort innan något har skickats.
  const id = r.data.id, alla = await tidigare(), mitt = alla.find((x) => x.id === id);
  if (!mitt) throw new Error('brevet syns inte i Resend, skickar inte: ' + id);
  if (alla.some((x) => x.id !== id && x.spar.some((s) => mitt.spar.includes(s)) && (x.tid < mitt.tid || (x.tid === mitt.tid && x.id < id)))) { await resend('DELETE', '/broadcasts/' + id); return { status: 'redan på väg' }; }
  if (!skarpt) return { status: 'utkast', id, amne: b.amne };
  const s = await resend('POST', '/broadcasts/' + id + '/send', {});
  if (!s.ok) throw new Error('skicka ' + s.status + ' ' + JSON.stringify(s.data));
  return { status: 'skickat', id, amne: b.amne };
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  try {
    if (req.method === 'GET') {
      const orter = await json('/assets/startsidor/orter.json'), v = String((req.query && req.query.visa) || '').split(',').filter((s) => Object.prototype.hasOwnProperty.call(orter, s)).slice(0, PER_BREV);
      if (!v.length) return res.status(400).json({ ok: false, fel: 'visa=<slug>' });
      const b = brev(await Promise.all(v.map((s) => spar(s, orter[s].ort))), String((req.query && req.query.sprak) || 'sv'), true);
      res.setHeader('Content-Type', 'text/html; charset=utf-8'); res.setHeader('X-Robots-Tag', 'noindex');
      return res.status(200).send(b.html);
    }
    if (req.method === 'POST') return res.status(200).json(Object.assign({ ok: true }, await utskick()));
    res.setHeader('Allow', 'GET, POST'); return res.status(405).json({ ok: false });
  } catch (e) { console.error('sparutskick:', e); return res.status(500).json({ ok: false }); }
};
module.exports.brev = brev;
