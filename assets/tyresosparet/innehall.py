# Tyresöspåret: allt innehåll på ett ställe. Skriver assets/tyresosparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='kumla', plats='Kumla herrgård', ratt=r'kumla',
  steg=[
   (10, 'Gården vi söker ligger där det redan under järnåldern fanns minst två gårdar. På 1500-talet nämner jordeböckerna två självägande bönder här.',
        'Gården vi söker ligger där det redan under järnåldern fanns minst två gårdar. På femtonhundratalet nämner jordeböckerna två självägande bönder här.'),
   (8, 'År 1680 köptes marken av en köpman från Stockholm. Ägorna omfattade då hela den västra delen av dagens kommun.',
       'År sextonhundraåttio köptes marken av en köpman från Stockholm. Ägorna omfattade då hela den västra delen av dagens kommun.'),
   (6, 'I början av 1900-talet styckades godset till tomter, och ett stort villaområde växte upp på ägorna.',
       'I början av nittonhundratalet styckades godset till tomter, och ett stort villaområde växte upp på ägorna.'),
   (4, 'Kommunen köpte huset 1969 och rustade upp det efter en tids förfall. I salongerna ligger i dag en restaurang, med trädgård ned mot en sjö.',
       'Kommunen köpte huset nittonhundrasextionio och rustade upp det efter en tids förfall. I salongerna ligger i dag en restaurang, med trädgård ned mot en sjö.'),
   (2, 'Herrgården delar namn med en stad strax söder om Örebro.', None)],
  fragor=[
   ('I vilket landskap ligger staden som herrgården delar namn med?', 'Närke', r'narke', None),
   ('Sjön nedanför herrgården heter Drevviken och delas av fyra kommuner: Tyresö, Stockholm, Haninge och en till. Vilken?', 'Huddinge', r'huddinge', None),
   ('Ordlek med långt hopp: villaområdet på ägorna heter Trollbäcken. Vilken norsk tonsättare skrev musiken till trollens dans i Bergakungens sal?', 'Edvard Grieg', r'grieg', None)]),

 dict(id='centrum', plats='Tyresö centrum', ratt=r'centrum|bollmora',
  steg=[
   (10, 'Platsen vi söker ligger i en kommundel som har fått sitt namn av en gård. Gården låg vid det som i dag är en korsning mellan två gator, den ena uppkallad efter industrin.', None),
   (8, 'Platsen invigdes 1965, med gågator som i en vanlig småstad. Runt omkring växte flerfamiljshusen upp under miljonprogrammets år.',
       'Platsen invigdes nittonhundrasextiofem, med gågator som i en vanlig småstad. Runt omkring växte flerfamiljshusen upp under miljonprogrammets år.'),
   (6, 'I början av 1990-talet byggdes gågatorna in under tak. Nyinvigningen hölls 1992, och då bytte platsen också namn.',
       'I början av nittonhundranittiotalet byggdes gågatorna in under tak. Nyinvigningen hölls nittonhundranittiotvå, och då bytte platsen också namn.'),
   (4, 'Förr hette den efter kommundelen Bollmora. Hit går direktbussarna från Gullmarsplan.', None),
   (2, 'Det är kommunens köpcentrum och mittpunkt, och heter precis så: kommunens namn och ordet för mitten.', None)],
  fragor=[
   ('Vilken statsminister ledde Sverige när miljonprogrammet beslutades och sattes i gång?', 'Tage Erlander', r'erlander', None),
   ('Vad kallas ett inbyggt köpcentrum, med ett ord lånat från italienskan?', 'Galleria', r'galleria', None),
   ('Ordlek med långt hopp: kommundelen heter Bollmora. Vilket skidlopp har sitt mål i Mora?', 'Vasaloppet', r'vasalopp', None)]),

 dict(id='alby', plats='Alby friluftsgård', ratt=r'alby',
  steg=[
   (10, 'Gården vi söker nämns redan 1409. År 1635 upplät godsherren den åt den nybildade socknens präst.',
        'Gården vi söker nämns redan fjortonhundranio. År sextonhundratrettiofem upplät godsherren den åt den nybildade socknens präst.'),
   (8, 'Sedan bodde prästerna här i nästan trehundra år. Det gamla bostadshuset är restaurerat och gårdsmiljön bevarad.', None),
   (6, 'Sedan 1975 ligger gården mitt i ett naturreservat, där en bäck från centrum renas i dammar innan den når sjön.',
       'Sedan nittonhundrasjuttiofem ligger gården mitt i ett naturreservat, där en bäck från centrum renas i dammar innan den når sjön.'),
   (4, 'Här finns servering, bastu, elljusspår, frisbeegolf och ett friluftsbad, och sjön har samma förled som gården.', None),
   (2, 'Namnet börjar med ett lövträd som trivs vid vatten, fortsätter med by och slutar på friluftsgård.', None)],
  fragor=[
   ('Vad kallas målet som man kastar mot i frisbeegolf?', 'Korg', r'korg', None),
   ('Sörmlandsleden går förbi här. Ungefär hur lång är hela leden: tio, hundra eller tusen kilometer?', 'Tusen kilometer', r'1 ?000|tusen|100 mil|hundra mil', None),
   ('Ordlek med långt hopp: Al är också ett kemiskt tecken. För vilken metall?', 'Aluminium', r'alumin', None)]),

 dict(id='nyfors', plats='Nyfors', ratt=r'nyfors|ny fors',
  steg=[
   (10, 'Platsen vi söker hette först Wättingeströmmen. Redan på 1500-talet anlades en hammarsmedja här.',
        'Platsen vi söker hette först Wättingeströmmen. Redan på femtonhundratalet anlades en hammarsmedja här.'),
   (8, 'Med tiden följde såg, krutkvarn, kopparhammare, väveri, valsverk och kvarn, alla drivna av samma vatten.', None),
   (6, 'Dagens namn kom på 1850-talet, med ett pappersbruk som hette så. Av bruken syns bara grunder, men disponentvillan står kvar.',
       'Dagens namn kom på artonhundrafemtiotalet, med ett pappersbruk som hette så. Av bruken syns bara grunder, men disponentvillan står kvar.'),
   (4, 'Vissa år häckar strömstaren vid vattnet, och bävern har byggt en stor hydda i viken. Bussen från Gullmarsplan har sin ändhållplats här.', None),
   (2, 'Namnet lovar en fors, och den är inte gammal.', None)],
  fragor=[
   ('Strömstaren är nationalfågel i ett av våra grannländer. Vilket?', 'Norge', r'norge|norway', None),
   ('Vad heter det största pappersformatet i A-serien, som är en kvadratmeter stort?', 'A0', r'\ba ?0\b|a noll', 'A noll'),
   ('Ordlek med långt hopp: fors låter som engelskans force. I vilken filmserie önskar man att kraften ska vara med en?', 'Star Wars (Stjärnornas krig)', r'star ?wars|stjarnornas krig', 'Star Wars, Stjärnornas krig')]),

 dict(id='uddby', plats='Uddby kraftstation', ratt=r'uddby',
  steg=[
   (10, 'På platsen vi söker fanns en mjölkvarn redan 1409, och senare en såg.',
        'På platsen vi söker fanns en mjölkvarn redan fjortonhundranio, och senare en såg.'),
   (8, 'Dagen före midsommarafton 1895 brann den fem våningar höga kvarnen ned till grunden. Brinnande sädeskorn yrde i luften och tände skogen bort mot slottet.',
       'Dagen före midsommarafton artonhundranittiofem brann den fem våningar höga kvarnen ned till grunden. Brinnande sädeskorn yrde i luften och tände skogen bort mot slottet.'),
   (6, 'Kvarnen byggdes aldrig upp igen. I stället stod en ny sorts anläggning klar 1898, den första i sitt slag i Stockholmstrakten.',
       'Kvarnen byggdes aldrig upp igen. I stället stod en ny sorts anläggning klar artonhundranittioåtta, den första i sitt slag i Stockholmstrakten.'),
   (4, 'En två mil lång ledning förde strömmen till en verkstad på Södermalm. Vattnet leds än i dag i en trätub ned till turbinen.', None),
   (2, 'Namnet börjar med en udde och slutar på by, och här har fallet gett el i över hundra år.', None)],
  fragor=[
   ('Vilken enhet för effekt är uppkallad efter den skotske ångmaskinsbyggaren James?', 'Watt', r'watt', None),
   ('Vilken romanhjälte hos Cervantes gick till anfall mot väderkvarnar?', 'Don Quijote', r'quijote|quixote|kijote|kichote', None),
   ('Ordlek med långt hopp: Uddby börjar nästan som udda. Vilket är det minsta udda primtalet?', 'Tre', r'\b3\b|\btre\b', None)]),

 dict(id='slottet', plats='Tyresö slott', ratt=r'slott',
  steg=[
   (10, 'Byggnaden vi söker uppfördes på 1630-talet åt rikets drots, en av landets mäktigaste män.',
        'Byggnaden vi söker uppfördes på sextonhundratrettiotalet åt rikets drots, en av landets mäktigaste män.'),
   (8, 'Under senare delen av 1600-talet styrde en grevinna härifrån sina gods runt Östersjön. På 1770-talet anlades här Sveriges första engelska park.',
       'Under senare delen av sextonhundratalet styrde en grevinna härifrån sina gods runt Östersjön. På sjuttonhundrasjuttiotalet anlades här Sveriges första engelska park.'),
   (6, 'År 1892 köptes egendomen av en påvlig markis, som lät bygga om huset i nationalromantisk anda.',
       'År artonhundranittiotvå köptes egendomen av en påvlig markis, som lät bygga om huset i nationalromantisk anda.'),
   (4, 'Markisen dog 1930 och testamenterade allt till ett museum. Huset ligger vid Kalvfjärden, och i parken firas midsommar varje år.',
       'Markisen dog nittonhundratrettio och testamenterade allt till ett museum. Huset ligger vid Kalvfjärden, och i parken firas midsommar varje år.'),
   (2, 'Det är ett slott, och det heter som kommunen.', None)],
  fragor=[
   ('Arkitekten som byggde om huset, Isak Gustaf Clason, ritade också ett stort museum på Djurgården i Stockholm. Vilket?', 'Nordiska museet', r'nordiska', None),
   ('Byggherrens bror Axel Oxenstierna var rikskansler. Vilken ung drottning styrde han riket åt?', 'Kristina', r'kristina|christina', None),
   ('Ordlek med långt hopp: Tyresö börjar som asaguden Tyr. Vilken veckodag har fått sitt namn av honom?', 'Tisdag', r'tisdag', None)]),

 dict(id='kyrkan', plats='Tyresö kyrka', ratt=r'kyrka',
  steg=[
   (10, 'Byggnaden vi söker uppfördes 1638 till 1640 av rött tegel, delvis slaget på orten. Murarmästaren hette Hans Ferster.',
        'Byggnaden vi söker uppfördes sextonhundratrettioåtta till sextonhundrafyrtio av rött tegel, delvis slaget på orten. Murarmästaren hette Hans Ferster.'),
   (8, 'Den invigdes den 9 mars 1641, och den första förrättningen var byggherrens egen begravning.',
       'Den invigdes den nionde mars sextonhundrafyrtioett, och den första förrättningen var byggherrens egen begravning.'),
   (6, 'Två tusen sörjande, bland dem den unga drottningen, tågade hit från Stockholm. En snöstorm tvingade många att övernatta i torpen runt omkring.', None),
   (4, 'Under koret vilar byggherren och hans släkt i ett gravvalv. I dag är detta en av landets mest omtyckta platser att gifta sig på.', None),
   (2, 'Det är en kyrka, den ligger intill slottet, och den heter som kommunen.', None)],
  fragor=[
   ('Begravningståget utgick från Storkyrkan i Stockholm. Vilket helgon strider där inne mot en drake, i en berömd träskulptur?', 'Sankt Göran', r'goran|george|georg', None),
   ('Kyrkan blandar sengotik och renässans. Vad betyder ordet renässans?', 'Pånyttfödelse (återfödelse)', r'fodelse|fodd', 'Pånyttfödelse'),
   ('Ordlek med långt hopp: kyrka heter church på engelska. Vilken brittisk premiärminister under andra världskriget hade ett efternamn som börjar så?', 'Winston Churchill', r'churchill', None)]),

 dict(id='prinsvillan', plats='Prinsvillan', ratt=r'prinsvilla|prins villa|lilla tyreso',
  steg=[
   (10, 'Platsen vi söker är den äldsta delen av godset. Här låg den medeltida gården, innan det stora huset byggdes på andra sidan strömmen.', None),
   (8, 'De tre husen har varit bostad åt lakejer och handelsbod för traktens folk.', None),
   (6, 'Från 1894 till 1909 tillbringade en kunglig landskapsmålare somrarna i det vita huset. Här hittade han motiv till några av sina mest kända dukar.',
       'Från artonhundranittiofyra till nittonhundranio tillbringade en kunglig landskapsmålare somrarna i det vita huset. Här hittade han motiv till några av sina mest kända dukar.'),
   (4, 'Länge var här vandrarhem. Sedan 2020 hyr församlingen husen av museet som äger godset.',
       'Länge var här vandrarhem. Sedan tjugohundratjugo hyr församlingen husen av museet som äger godset.'),
   (2, 'Villan har fått sitt namn av sommargästens titel. Han hette Eugen.', None)],
  fragor=[
   ('Vad heter målarens hem på Djurgården i Stockholm, som i dag är konstmuseum?', 'Waldemarsudde', r'waldemars|valdemars', None),
   ('Vilken kung var far till Eugen?', 'Oscar II', r'oscar|oskar', 'Oscar den andre'),
   ('Ordlek med långt hopp: prins heter prince på engelska. Vilken färg har regnet i artisten Princes mest kända låt?', 'Lila (Purple Rain)', r'lila|purple|purpur', 'Lila. Låten heter Purple Rain')]),

 dict(id='telegrafberget', plats='Telegrafberget', ratt=r'telegraf',
  steg=[
   (10, 'På platsen vi söker har man funnit ben och kvartsflisor efter säljägare. För tiotusen år sedan var den ett ensligt skär i havet.', None),
   (8, 'Under finska kriget 1808 till 1809 fick en ny teknik sitt genombrott. Stationen här ingick i en linje från Landsort i söder till Gävle i norr.',
       'Under finska kriget artonhundraåtta till artonhundranio fick en ny teknik sitt genombrott. Stationen här ingick i en linje från Landsort i söder till Gävle i norr.'),
   (6, 'Stationen togs i bruk igen 1836, och ersattes 1858 av en elektrisk ledning mellan Stockholm och Dalarö.',
       'Stationen togs i bruk igen artonhundratrettiosex, och ersattes artonhundrafemtioåtta av en elektrisk ledning mellan Stockholm och Dalarö.'),
   (4, 'Det är kommunens högsta punkt, 85 meter över havet, på Brevikshalvön. Från utsiktstornet, byggt 1987, ser man klara dagar ända in till Stockholm.',
       'Det är kommunens högsta punkt, åttiofem meter över havet, på Brevikshalvön. Från utsiktstornet, byggt nittonhundraåttiosju, ser man klara dagar ända in till Stockholm.'),
   (2, 'Berget heter efter apparaten som skickade meddelanden över långa avstånd, långt före telefonen.', None)],
  fragor=[
   ('Vem konstruerade den svenska optiska telegrafen? Efternamnet räcker.', 'Abraham Niclas Edelcrantz', r'edelcrant|edelkrant', None),
   ('Telegrafen hade tio luckor, som var och en kunde vara öppen eller stängd. Hur många olika kombinationer ger det?', '1 024', r'1 ?024|tusen ?tjugofyra', 'Ettusen tjugofyra'),
   ('Ordlek med långt hopp: stryk tele, och graf blir början på ett ämne av rent kol som finns i blyertspennor. Vilket?', 'Grafit', r'grafit|graphite', None)]),

 dict(id='tyresta', plats='Tyresta nationalpark', ratt=r'tyresta',
  steg=[
   (10, 'Området vi söker räddades 1936, när Stockholms stad köpte skogen för att stoppa avverkningarna.',
        'Området vi söker räddades nittonhundratrettiosex, när Stockholms stad köpte skogen för att stoppa avverkningarna.'),
   (8, 'Här står tallar som är över fyrahundra år gamla. Efter en stor händelse 1999 hittade forskare en fluga här som var ny för vetenskapen.',
       'Här står tallar som är över fyrahundra år gamla. Efter en stor händelse nittonhundranittionio hittade forskare en fluga här som var ny för vetenskapen.'),
   (6, 'Den 1 augusti 1999 började det brinna. Tolv helikoptrar och över femhundra personer kämpade i en vecka, och 450 hektar skog brann.',
       'Den första augusti nittonhundranittionio började det brinna. Tolv helikoptrar och över femhundra personer kämpade i en vecka, och fyrahundrafemtio hektar skog brann.'),
   (4, 'Området fick sitt starkaste skydd 1993. Det delas med grannkommunen Haninge och har fem och en halv mil vandringsleder genom urskog.',
       'Området fick sitt starkaste skydd nittonhundranittiotre. Det delas med grannkommunen Haninge och har fem och en halv mil vandringsleder genom urskog.'),
   (2, 'Det är en nationalpark. Namnet börjar som kommunens, men slutar på sta.', None)],
  fragor=[
   ('Sverige fick sina första nationalparker 1909. En av dem ligger vid Torneträsk och delar namn med en turiststation. Vilken?', 'Abisko', r'abisko', None),
   ('Vilken fågel, vår största hönsfågel, spelar i gammelskogen om våren?', 'Tjäder', r'tjader', None),
   ('Ordlek med långt hopp: tyre betyder däck på brittisk engelska. Vilken fransk däcktillverkare delar ut stjärnor till restauranger?', 'Michelin', r'michelin', None)],
  fragetal=['Sverige fick sina första nationalparker nittonhundranio. En av dem ligger vid Torneträsk och delar namn med en turiststation. Vilken?', None, None]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Tyresöspåret. Tio resor genom Tyresö, från Kumla herrgård och slottet vid Kalvfjärden till Telegrafberget. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Tyresöspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Tyresöspåret.'
for i, d in enumerate(DELAR):
    n = i + 1
    steg = {}
    for p, s, t in d['steg']:
        steg[p] = s
        pre = ('Del %s. Vart är vi på väg? ' % ORD[i]) if p == 10 else ''
        tal['d%d_%d' % (n, p)] = pre + POANG[p] + ' poäng. ' + (t or s)
    pt = d.get('platstal', d['plats'])
    tal['d%d_plats' % n] = 'Rätt svar är %s.' % pt
    ft = d.get('fragetal', [None, None, None])
    tal['d%d_fragor' % n] = 'Tre frågor om %s. ' % pt + ' '.join('Fråga %s. %s' % (b, ft[k] or f[0]) for k, (b, f) in enumerate(zip('ABC', d['fragor']))) + ' Ni har sextio sekunder.'
    tal['d%d_facit' % n] = 'Rätt svar. ' + ' '.join('%s: %s.' % (b, f[3] or f[1]) for b, f in zip('ABC', d['fragor']))
    js.append(dict(id=d['id'], plats=d['plats'], ratt=d['ratt'], steg=steg,
                   fragor=[dict(q=f[0], facit=f[1], ratt=f[2]) for f in d['fragor']]))

open(sys.argv[1], 'w').write('/* Tyresöspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.TYRESO_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
