#!/usr/bin/env python3
"""Ålandsspåret: allt innehåll på ett ställe. Direction, Ideas, text and design by MS, editing and generation by AI."""
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts/trail'))
from bygg_sv import bygg

META = dict(slug='alandssparet', namn='Ålandsspåret', trakt='Åland',
            franTill='från Ålands hav i väster till Skärgårdshavet i öster',
            blurb='genom Åland, från Ålands hav till Skärgårdshavet',
            tagline='Åland, från Ålands hav till Skärgårdshavet', delningsbild='pommern', omrade='genom Åland')

DELAR = [
 dict(id='market', plats='Märket', ratt=r'\bmarket|marketi', aven=['Märkets fyr'],
  steg=[
   (10, 'Platsen vi söker delades mellan två länder år 1809. Den är ungefär 350 meter lång, och ingen bor här.', None),
   (8, 'År 1873 gick 23 fartyg på grund på den svenska sidan av havet, när de försökte hålla sig undan platsen. Åtta av dem förliste.', None),
   (6, 'Tolv år senare stod en fyr klar här. Den byggdes på den högsta punkten, men på fel sida om gränsen.', None),
   (4, 'År 1985 ritades gränsen om, så att den nu går som ett bakvänt S. Vi är på ett skär mitt i Ålands hav.', None),
   (2, 'Namnet är det som ofta sitter i nacken på en skjorta, i bestämd form. Eller det man sätter i kanten när något är viktigt.', None)],
  fragor=[
   ('I vilken stad slöts freden 1809, när gränsen drogs?', 'Fredrikshamn', r'fredri[kc]+s? ?hamn|hamina', None),
   ('När klockan är tolv på den svenska halvan, hur mycket är den då på den finska?', 'Ett (13)', r'\b(13|ett|1|tretton)\b', 'Ett'),
   ('Ordlek med långt hopp: läs namnet på engelska, så blir det en marknad. Vilken skotsk ekonom skrev om en osynlig hand?', 'Adam Smith', r'\badam\b|smith', None)],
  bild=('a tiny low bare rock skerry in the open sea with a small stone lighthouse, white and reddish, attached to a keeper house', 'the same skerry and lighthouse'),
  kallor='https://en.wikipedia.org/wiki/M%C3%A4rket ; https://www.dagensps.se/weekend/sveriges-krangligaste-grans'),

 dict(id='posthuset', plats='Eckerö post- och tullhus', ratt=r'\bpost|tullhus|\btullen', aven=['Posthuset i Eckerö', 'Tullhuset'],
  steg=[
   (10, 'Huset vi söker stod färdigt 1828. Det är fyra gånger så stort som sin motsvarighet på andra sidan havet.', None),
   (8, 'Det skulle visa resande att här började ett kejsardöme. Arkitekten ritade också Domkyrkan och Senatstorget i Helsingfors.', None),
   (6, 'Hösten 1834 blev huset karantänssjukhus, när koleran kom. Längre fram fanns här en telegrafstation.', None),
   (4, 'Det är ett ståtligt gult hus i empirestil, i Storby längst i väster, nära färjorna från Grisslehamn.', None),
   (2, 'Två myndigheter delade på taket: den som skötte breven, och den som skötte varorna över gränsen. Kommunen låter som ett träd med ekollon.', None)],
  fragor=[
   ('Vad hette arkitekten, som var född i Berlin?', 'Carl Ludvig Engel', r'engel', None),
   ('Bönderna här var skyldiga att ro breven över havet. Vilken svensk drottnings förmyndare inrättade den vägen 1636?', 'Kristina', r'[kc]h?ristina', None),
   ('Ordlek med långt hopp: byt o mot e i post, så får du en farsot. Vilken fransk författare skrev en roman om den?', 'Albert Camus', r'[ck]amus?\b', 'Albert Kamy')],
  bild=('a large ochre yellow Empire style official building from 1828, long low wings around a courtyard', 'the same building'),
  kallor='https://www.eckerolinjen.se/en/see-and-do/eckero-post-och-tullhus ; https://en.wikipedia.org/wiki/Ecker%C3%B6_Mail_and_Customs_House'),

 dict(id='pommern', plats='Pommern', ratt=r'pom+ern', aven=['Museifartyget Pommern'],
  steg=[
   (10, 'Det vi söker byggdes i Glasgow 1903 och hette först Mneme, som en av musorna i Grekland.', None),
   (8, 'Fast det finns 28 segel räckte det med 26 personer ombord.', None),
   (6, 'Lasten var vete från Australien. Två gånger, 1930 och 1937, vann hon kapplöpningen hem till Europa.', None),
   (4, 'En åländsk redare köpte henne 1923. Sedan 1953 är hon museum, i västra hamnen i Mariehamn.', None),
   (2, 'Det är ett segelfartyg med fyra master. Namnet börjar som friterad potatis, och är ett landskap vid Östersjöns sydkust.', None)],
  fragor=[
   ('Vad hette redaren som köpte henne?', 'Gustaf Erikson', r'eri[ck]+s+on', None),
   ('Mariehamn grundades 1861. Vilken tsar gav staden dess namn, efter sin hustru Maria?', 'Alexander II', r'ale[xk]+s?ander', 'Alexander den andre'),
   ('Ordlek med långt hopp: landskapet har också gett namn åt en liten lurvig hund. Vilken drottning gjorde rasen populär i Storbritannien?', 'Victoria', r'vi[ck]toria', None)],
  bild=('the four-masted steel barque with black, white and red hull moored in a calm western harbour', 'the same ship'),
  kallor='https://pommern.ax/en/?p=8043 ; https://en.wikipedia.org/wiki/Pommern_(ship) ; https://www.usni.org/magazines/naval-history/2014/july/museum-report-lucky-windjammer'),

 dict(id='jomala', plats='Jomala kyrka', ratt=r'jomala|(sankt|s t|st) olo[fv]', aven=['Sankt Olofs kyrka'],
  steg=[
   (10, 'Huset vi söker byggdes omkring 1280 av röd granit från trakten. Det kan vara Finlands äldsta i sitt slag.', None),
   (8, 'På en vägg finns målningar från 1200-talet. De berättar om en son som slösade bort sitt arv, och sedan kom hem igen.', None),
   (6, 'Helgonet som huset är vigt åt var kung i Norge. Han räknas som hela Ålands skyddshelgon.', None),
   (4, 'Vid en utgrävning hittades mycket målat glas, bland det äldsta i landet. Vi är några kilometer norr om Mariehamn.', None),
   (2, 'Det är en kyrka. Sockennamnet är först ett svar som säger emot ett nej, och sedan det man gör med kaffebönor.', None)],
  fragor=[
   ('Vad brukar man kalla liknelsen som målningarna visar?', 'Den förlorade sonen', r'forlorade', None),
   ('Den norske kungen stupade i ett slag år 1030. Var stod slaget?', 'Stiklestad', r'sti[ck]+e?le?sta', None),
   ('Ordlek med långt hopp: sockennamnet liknar jumala, finska för gud. Vad heter åskguden i den finska mytologin?', 'Ukko', r'\bu[kc]+o', None)],
  bild=('a medieval stone church of reddish granite with a tall massive west tower and steep roof, stone wall and trees', 'the same church'),
  kallor='https://en.wikipedia.org/wiki/St._Olaf%27s_Church,_Jomala ; https://www.ancient-history-sites.com/?p=108492'),

 dict(id='onningeby', plats='Önningeby', ratt=r'on+ing+eby', aven=['Önningebymuseet'],
  steg=[
   (10, 'I byn vi söker köpte en ung landskapsmålare ett litet hus på 1880-talet. Sommaren 1886 bjöd han hit sina vänner.', None),
   (8, 'De ställde sina stafflier utomhus, i hagarna. De flesta i gruppen var kvinnor.', None),
   (6, 'Flera av dem kom tillbaka sommar efter sommar. När första världskriget bröt ut var det slut.', None),
   (4, 'I dag hänger deras tavlor på museum i byn, i en gammal ladugård. Vi är vid Lemströms kanal, öster om Mariehamn.', None),
   (2, 'Namnet börjar nästan som ordet önska, men med två n. Det slutar med by.', None)],
  fragor=[
   ('Vad hette målaren som grundade konstnärskolonin?', 'Victor Westerholm', r'[wv]+esterhol+m', None),
   ('Den svenske medlemmen J.A.G. Acke gifte sig med Eva. Hennes far skrev Fältskärns berättelser. Vad hette han?', 'Zacharias Topelius', r'topeli', None),
   ('Ordlek med långt hopp: målarens hus i byn hette Tomtebo. Vem skrev och ritade Tomtebobarnen?', 'Elsa Beskow', r'bes[ck]o[wv]|elsa', None)],
  bild=('a rural Åland village with an old stone and timber barn now a small museum, red farmhouses, wooden fences and meadows', 'the same village museum'),
  kallor='https://en.wikipedia.org/wiki/%C3%96nningeby_artists%27_colony ; https://www.euroart.eu/colonies/onningeby/ ; https://www.eckerolinjen.se/en/see-and-do/onningebymuseet'),

 dict(id='getabergen', plats='Getabergen', ratt=r'\bgeta', aven=['Geta'],
  steg=[
   (10, 'När inlandsisen hade smält var platsen vi söker bland det första som stack upp ur havet här.', None),
   (8, 'De första människorna kom hit för omkring 6 000 år sedan. Sedan dess har landet höjt sig ungefär 60 meter.', 'De första människorna kom hit för omkring sextusen år sedan. Sedan dess har landet höjt sig ungefär sextio meter.'),
   (6, 'I början av 1700-talet gömde sig folk från trakten i en grotta nedanför, undan ryska soldater.', None),
   (4, 'I dag går en stig till grottan från restaurangen på toppen. Vi är 107 meter över havet, längst norrut på fasta Åland.', None),
   (2, 'Det är en höjd med ett utsiktstorn. Den heter som ett djur med horn och skägg, och sedan ett a.', None)],
  fragor=[
   ('Vad kallas den ryska ockupationen i början av 1700-talet, då många ålänningar flydde till Sverige?', 'Stora ofreden', r'ofred', None),
   ('Ålands allra högsta punkt ligger längre österut och är 129 meter. Vad heter den?', 'Orrdalsklint', r'or+dal', None),
   ('Ordlek med långt hopp: en grekisk gud hade bockfötter och horn, och kunde skrämma vem som helst. Ordet panik kommer av hans namn. Vad hette han?', 'Pan', r'\bpan\b', None)],
  bild=('red granite hilltop with low pines, a wooden observation tower and a wide view over the northern sea', 'the same hilltop'),
  kallor='https://www.geta.ax/sites/default/files/attachments/page/Geta%20Broschyr%202020%20FINAL.pdf'),

 dict(id='kastelholm', plats='Kastelholms slott', ratt=r'[kc]astel+ ?hol+m', aven=['Kastelholm'],
  steg=[
   (10, 'Stället vi söker nämns första gången 1388, i ett brev där drottning Margareta tar över en mycket rik mans borgar.', None),
   (8, 'På 1660-talet hölls trolldomsrättegångar här. Flera kvinnor dömdes till döden.', None),
   (6, 'Hösten 1571 satt en avsatt kung fången här med sin hustru. Det var hans egen bror som hade låst in honom.', None),
   (4, 'Det mesta brann 1745, men borgen har restaurerats. Den står vid en vik i Sund, öster om Mariehamn.', None),
   (2, 'Det är Ålands enda slott från medeltiden. Namnet är nästan ett kastell, följt av ett ord för en liten ö.', None)],
  fragor=[
   ('Vad hette kungen som satt fången?', 'Erik XIV', r'\beri[kc]h?\b', 'Erik den fjortonde'),
   ('Hans hustru var dotter till en soldat, och blev drottning. Vad hette hon?', 'Karin Månsdotter', r'karin|mansdot', None),
   ('Ordlek med långt hopp: kungen dog, sägs det, av förgiftad ärtsoppa. Vad dricker man gärna varmt till ärtsoppan i Sverige?', 'Punsch', r'punsch|punch', None)],
  bild=('a grey and reddish medieval stone castle with a square keep and stepped walls on a low hill beside a narrow inlet', 'the same castle'),
  kallor='https://en.wikipedia.org/wiki/Kastelholm_Castle ; https://www.eckerolinjen.se/en/see-and-do/kastelholm-castle ; https://aland.com/en/artikel/discover-the-many-sights-of-kastelholm ; https://aland.travel/kastelholm-en'),

 dict(id='bomarsund', plats='Bomarsunds fästning', ratt=r'bom+ar?s? ?sund', aven=['Bomarsund'],
  steg=[
   (10, 'Där vi är nu började ett kejsardöme bygga 1832. Det var inte klart när allt sprängdes i luften 22 år senare.', None),
   (8, 'Planen var tolv fristående torn, och en kasern för omkring 2 000 personer. Bara några få av tornen blev av.', 'Planen var tolv fristående torn, och en kasern för omkring tvåtusen personer. Bara några få av tornen blev av.'),
   (6, 'På ön mitt emot låg ett militärsjukhus, och begravningsplatser för flera olika religioner.', None),
   (4, 'I augusti 1854 landsteg 12 500 franska och brittiska soldater och sjömän här. Ruinerna ligger på östra Åland.', None),
   (2, 'Det är en fästning. Namnet börjar med det som fälls ner vid en järnvägsövergång, och slutar med ett smalt vatten.', None)],
  fragor=[
   ('Under vilket krig föll fästningen?', 'Krimkriget', r'\bkrim', None),
   ('Vid ett anfall här kastade Charles Lucas en brinnande granat överbord. Vilken brittisk medalj fick han, som den allra förste?', 'Victoriakorset', r'vi[ck]toria', None),
   ('Ordlek med långt hopp: ett annat slag i samma krig har gett namn åt en mössa som täcker nästan hela ansiktet. Vad heter mössan?', 'Balaklava', r'bala[ck]lava', None)],
  bild=('ruins of a 19th century fortress wall with polygonal granite blocks and gun openings in a grassy landscape near the sea', 'the same ruins'),
  kallor='https://museum.ax/sites/default/files/attachments/page/Bomarsundsbroschyren%20kort%20svenska.pdf ; https://worddisk.com/wiki/Bomarsund_Fortress'),

 dict(id='lumparn', plats='Lumparn', ratt=r'lum+par', aven=['Fjärden Lumparn'],
  steg=[
   (10, 'Platsen vi söker kom till på ett ögonblick, för omkring en miljard år sedan.', None),
   (8, 'Länge trodde man att den var en spricka i berggrunden. Den rätta förklaringen kom 1979 och bekräftades 1993.', None),
   (6, 'På botten ligger kalksten med fossil, och det är mycket ovanligt i Finland.', None),
   (4, 'Runt omkring finns tusentals öar, men inte här. Fyra kommuner delar på stränderna, mitt på fasta Åland.', None),
   (2, 'Det är en stor, rund fjärd. Namnet börjar som gamla trasor som man gjorde papper av, och slutar på arn.', None)],
  fragor=[
   ('Vad var det som skapade fjärden?', 'En meteorit', r'meteo|asteroid|rymd|komet|himlakropp', None),
   ('Vad heter den röda graniten som mycket av Åland består av? Namnet är finskt.', 'Rapakivi', r'rapa', None),
   ('Ordlek med långt hopp: en lumpare gör sin värnplikt. Vad heter Lasse Åbergs film från 1979 om några som blir inkallade igen?', 'Repmånad', r'rep ?manad', None)],
  bild=('a very wide open round bay without islands, low forested shores on the horizon, reddish rocks and reeds in front', 'the same bay'),
  kallor='https://en.wikipedia.org/wiki/Lumparn'),

 dict(id='kokar', plats='Kökars kloster', ratt=r'ko[ck]+ar|hamno', aven=['Hamnö på Kökar'],
  steg=[
   (10, 'På ön vi söker bodde säljägare för mer än 3 000 år sedan. Långt senare kom bröder som hade lovat att leva i fattigdom.', 'På ön vi söker bodde säljägare för mer än tretusen år sedan. Långt senare kom bröder som hade lovat att leva i fattigdom.'),
   (8, 'Deras hus grundades troligen i mitten av 1400-talet. På 1530-talet stängdes det, under reformationen.', None),
   (6, 'En ny kyrka stod färdig 1784 på de gamla grundmurarna. En del av pengarna kom från fiskuppköpare i Stockholm.', None),
   (4, 'Kyrkan har fått sitt namn efter Sankta Anna. Vi är ute i havsbandet, i Ålands sydöstra hörn.', None),
   (2, 'Här bodde munkar. Ön börjar som rummet där man lagar mat, och slutar på a och r.', None)],
  fragor=[
   ('Vilken orden tillhörde bröderna?', 'Franciskanerna', r'fran[cs]is[ck]|grabrod', None),
   ('Sankta Anna sägs vara mormor till en mycket känd person. Vem?', 'Jesus', r'jesus|kristus', None),
   ('Ordlek med långt hopp: ta bort äg ur säljägare, så blir det en säljare. Vem skrev pjäsen En handelsresandes död?', 'Arthur Miller', r'mil+er', None)],
  bild=('a small whitewashed stone church on bare rocks above a sheltered harbour, low ruins and a small stone chapel beside it, open sea behind', 'the same church'),
  kallor='https://kyrkor.ax/churches/kokar-church ; https://en.wikipedia.org/wiki/K%C3%B6kar'),
]
if __name__ == '__main__': bygg(META, DELAR, sys.argv[1:])
