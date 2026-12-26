# Gotlandsspåret: allt innehåll på ett ställe. Skriver assets/gotlandssparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='ringmuren', plats='Visby ringmur', ratt=r'ringmur|stadsmur|\bmuren\b|visby mur',
  steg=[
   (10, 'Byggnadsverket vi söker är nästan tre och en halv kilometer långt. Den äldsta delen restes redan på 1100-talet, som ett torn vid en hamninfart.',
        'Byggnadsverket vi söker är nästan tre och en halv kilometer långt. Den äldsta delen restes redan på elvahundratalet, som ett torn vid en hamninfart.'),
   (8, 'Sträckan mot land kom till på 1280-talet. År 1288 utbröt inbördeskrig mellan stadens borgare och öns bönder.',
       'Sträckan mot land kom till på tolvhundraåttiotalet. År tolvhundraåttioåtta utbröt inbördeskrig mellan stadens borgare och öns bönder.'),
   (6, 'I ett av tornen ska en guldsmedsdotter ha murats in levande, enligt sägnen som straff för att hon hjälpt en fientlig kung in i staden.', None),
   (4, 'Byggnadsverket omger en medeltida handelsstad, som sedan 1995 står på Unescos världsarvslista.',
       'Byggnadsverket omger en medeltida handelsstad, som sedan nittonhundranittiofem står på Unescos världsarvslista.'),
   (2, 'Vi är i Gotlands enda stad. Det vi söker går som en ring runt den, och är murat av kalksten.', None)],
  fragor=[
   ('Vilken dansk kung intog Visby sommaren 1361?', 'Valdemar Atterdag', r'valdemar|atterdag', None),
   ('Vad kallas det förbund av handelsstäder kring Östersjön och Nordsjön som Visby hörde till under medeltiden?', 'Hansan', r'hansa', None),
   ('Ordlek med långt hopp: mur heter wall på engelska. Vilket band gav 1979 ut albumet The Wall?', 'Pink Floyd', r'floyd', None)],
  fragetal=['Vilken dansk kung intog Visby sommaren trettonhundrasextioett?', None,
            'Ordlek med långt hopp: mur heter wall på engelska. Vilket band gav nittonhundrasjuttionio ut albumet The Wall?']),

 dict(id='almedalen', plats='Almedalen', ratt=r'almedal|alme dal',
  steg=[
   (10, 'Platsen vi söker var under medeltiden hamn i en handelsstad. Landhöjningen gjorde den till sist för grund för skeppen.', None),
   (8, 'På 1870-talet planterades de träd som har gett parken dess namn.', 'På artonhundrasjuttiotalet planterades de träd som har gett parken dess namn.'),
   (6, 'En sommardag 1968 klev en utbildningsminister upp på ett lastbilsflak här och höll tal.',
       'En sommardag nittonhundrasextioåtta klev en utbildningsminister upp på ett lastbilsflak här och höll tal.'),
   (4, 'Sedan dess samlas partiledare, lobbyister och journalister här en vecka varje sommar, intill Kruttornet i Visby.', None),
   (2, 'Namnet börjar på ett lövträd som har drabbats hårt av en sjukdom, och slutar på dalen.', None)],
  fragor=[
   ('Vad hette ministern på lastbilsflaket, som året därpå blev statsminister?', 'Olof Palme', r'palme', None),
   ('Almsjukan sprids av en skalbagge. Men vad för slags organism är det som orsakar själva sjukdomen?', 'En svamp', r'svamp|fungus', None),
   ('Ordlek med långt hopp: sätt en accent på dalen och få en svensk nobelpristagare i fysik. Vilket företag ledde han?', 'AGA (Gustaf Dalén)', r'\baga\b|gasaccumulator|gasackumulator', 'A G A. Nobelpristagaren hette Gustaf Dalén')]),

 dict(id='lummelunda', plats='Lummelundagrottan', ratt=r'lummelund|rovarkula',
  steg=[
   (10, 'Det vi söker har bildats av vatten från en myr, som har letat sig genom kalkberget på väg mot havet.', None),
   (8, 'Vattnet drev förr kvarnar och ett järnbruk vid kusten. Carl von Linné beskrev mynningen på sin resa 1741.',
       'Vattnet drev förr kvarnar och ett järnbruk vid kusten. Carl von Linné beskrev mynningen på sin resa sjuttonhundrafyrtioett.'),
   (6, 'Det mesta förblev okänt tills tre pojkar tog sig in vid mitten av 1900-talet. En stor sal där inne döpte de till Bergakungens sal.',
       'Det mesta förblev okänt tills tre pojkar tog sig in vid mitten av nittonhundratalet. En stor sal där inne döpte de till Bergakungens sal.'),
   (4, 'Med över fyra kilometer kända gångar är den en av landets längsta i sitt slag. Den ligger drygt en mil norr om Visby.', None),
   (2, 'Namnet börjar på lumme, fortsätter på lunda, och slutar med ordet för ett hålrum i berget.', None)],
  fragor=[
   ('Vad kallas de droppstenar som hänger ned från taket i en grotta?', 'Stalaktiter', r'stalaktit|stalactit', None),
   ('Vad heter myren som vattnet i Lummelundagrottan kommer ifrån?', 'Martebo myr', r'martebo', None),
   ('Ordlek med långt hopp: i en berömd liknelse från antiken sitter fångar fjättrade i en grotta och ser bara skuggor. Vilken filosof berättade den?', 'Platon', r'platon|plato\b', None)]),

 dict(id='slite', plats='Slite', ratt=r'\bslite\b',
  steg=[
   (10, 'Orten vi söker har en av öns bästa naturhamnar, skyddad av en liten skärgård.', None),
   (8, 'På en av holmarna utanför började en fästning med fem bastioner att byggas på 1650-talet. Senare blev holmen karantän under koleran.',
       'På en av holmarna utanför började en fästning med fem bastioner att byggas på sextonhundrafemtiotalet. Senare blev holmen karantän under koleran.'),
   (6, 'Sedan 1919 tillverkas här ett grått pulver, som blir till broar, hus och tunnlar i hela landet.',
       'Sedan nittonhundranitton tillverkas här ett grått pulver, som blir till broar, hus och tunnlar i hela landet.'),
   (4, 'Fabriken står för omkring tre fjärdedelar av Sveriges cement, och de stora brotten ligger tätt intill samhället på öns nordöstra kust.', None),
   (2, 'Namnet låter som verbet slita, fast med e på slutet.', None)],
  fragor=[
   ('Vilken bergart bryts i Slite för att bli cement?', 'Kalksten', r'kalk', None),
   ('Cement blandas med sand, sten och vatten. Vad heter det färdiga byggmaterialet?', 'Betong', r'betong|concrete', None),
   ('Ordlek med långt hopp: det som slits blir slitet. Vilket blått tyg, uppkallat efter den franska staden Nîmes, säljs ofta färdigslitet?', 'Denim (jeanstyg)', r'denim|jeans', 'Denim, alltså jeanstyg')]),

 dict(id='bunge', plats='Bungemuseet', ratt=r'bunge',
  steg=[
   (10, 'Det vi söker grundades i början av 1900-talet av en folkskollärare, som ville rädda öns gamla bondgårdar undan rivning.',
        'Det vi söker grundades i början av nittonhundratalet av en folkskollärare, som ville rädda öns gamla bondgårdar undan rivning.'),
   (8, 'Marken kom från kyrkan, och de första husen flyttades hit från en gård i samma socken.', None),
   (6, 'I dag står här ett sjuttiotal byggnader, ordnade som hela gårdar från olika århundraden, bakom ett högt stängsel med en mäktig portal.', None),
   (4, 'Här finns också bildstenar från järnåldern. Vi är på norra Gotland, strax söder om färjeläget i Fårösund.', None),
   (2, 'Namnet börjar som ett hopp i gummiband, fast med e på slutet, och slutar på museet.', None)],
  fragor=[
   ('Friluftsmuseet Skansen i Stockholm öppnade 1891. Vem grundade det?', 'Artur Hazelius', r'hazelius|haselius', None),
   ('Bildstenar finns nästan bara på Gotland. Vad kallas de ristade stenar med skrivtecken som finns i resten av Sverige?', 'Runstenar', r'runsten|runor', None),
   ('Ordlek med långt hopp, bokstavligen: i vilket land öppnade världens första kommersiella bungyjump, år 1988?', 'Nya Zeeland', r'nya zeeland|new zealand|nya zealand|nya seland', None)],
  fragetal=['Friluftsmuseet Skansen i Stockholm öppnade artonhundranittioett. Vem grundade det?', None,
            'Ordlek med långt hopp, bokstavligen: i vilket land öppnade världens första kommersiella bungyjump, år nittonhundraåttioåtta?']),

 dict(id='langhammars', plats='Langhammars', ratt=r'langhammar|lang hammar',
  steg=[
   (10, 'Platsen vi söker blev skyddad natur redan 1931. Berggrunden är revkalksten, bildad i ett tropiskt hav för över fyrahundra miljoner år sedan.',
        'Platsen vi söker blev skyddad natur redan nittonhundratrettioett. Berggrunden är revkalksten, bildad i ett tropiskt hav för över fyrahundra miljoner år sedan.'),
   (8, 'Här spelade Ingmar Bergman in filmen Skammen.', None),
   (6, 'På strandsluttningen står ett femtiotal stenstoder, de högsta över åtta meter.', None),
   (4, 'Motivet finns på baksidan av tvåhundrakronorssedeln. Vi är på nordvästra Fårö.', None),
   (2, 'Namnet börjar som lång på tyska, och slutar på hammars.', None)],
  fragor=[
   ('Vad kallas de fristående kalkstenspelarna på Gotland?', 'Raukar', r'rauk', None),
   ('Gotlands kalksten bildades under en geologisk period som har fått sitt namn efter ett keltiskt folk i Wales. Vilken?', 'Silur', r'silur', None),
   ('Ordlek med långt hopp: en hammare till. Vilken artist hade 1990 en jättehit med U Can\'t Touch This?', 'MC Hammer', r'hammer', 'M C Hammer')],
  fragetal=[None, None, 'Ordlek med långt hopp: en hammare till. Vilken artist hade nittonhundranittio en jättehit med U Can\'t Touch This?']),

 dict(id='roma', plats='Roma kloster', ratt=r'\broma\b|romakloster',
  steg=[
   (10, 'Platsen vi söker ligger mitt på ön, vid gutarnas gamla tingsplats. År 1164 kom munkar hit från Nydala i Småland.',
        'Platsen vi söker ligger mitt på ön, vid gutarnas gamla tingsplats. År elvahundrasextiofyra kom munkar hit från Nydala i Småland.'),
   (8, 'De kallade sitt hus Gutnalia, och med tiden ägde de stora jordar ända borta i Estland.', None),
   (6, 'Efter reformationen blev egendomen kungsgård, och 1733 stod en herrgård färdig intill ruinen.',
       'Efter reformationen blev egendomen kungsgård, och sjuttonhundratrettiotre stod en herrgård färdig intill ruinen.'),
   (4, 'Varje sommar sedan 1989 spelas Shakespeare mellan de gamla kyrkmurarna.', 'Varje sommar sedan nittonhundraåttionio spelas Shakespeare mellan de gamla kyrkmurarna.'),
   (2, 'Namnet börjar som Italiens huvudstad heter på italienska, och slutar på kloster.', None)],
  fragor=[
   ('Vilken munkorden hörde klostret till?', 'Cistercienserna', r'cisterc|cisters|sisters|sisterc', None),
   ('I vilken pjäs av Shakespeare säger huvudpersonen: att vara eller inte vara?', 'Hamlet', r'hamlet', None),
   ('Ordlek med långt hopp: läs Roma baklänges och få romarnas kärleksgud. Vad heter hans motsvarighet hos grekerna?', 'Eros', r'\beros\b', None)]),

 dict(id='torsburgen', plats='Torsburgen', ratt=r'torsburg|tors burg|torsborg',
  steg=[
   (10, 'Platsen vi söker nämns i Gutasagan. Hit drog sig de som hade lottats att lämna ön, när de vägrade att ge sig av.', None),
   (8, 'Det är en av Nordens största anläggningar i sitt slag, på en kalkstensplatå omkring sjuttio meter över havet.', None),
   (6, 'Branta klintkanter skyddar tre sidor. I söder löper en stenmur, omkring två kilometer lång.', None),
   (4, 'Sommaren 1992 härjade en stor skogsbrand här, och spåren syns än. Vi är i Kräklingbo, på östra Gotland.',
       'Sommaren nittonhundranittiotvå härjade en stor skogsbrand här, och spåren syns än. Vi är i Kräklingbo, på östra Gotland.'),
   (2, 'Namnet börjar på åskguden, med ett s, och slutar som en borg stavad med u.', None)],
  fragor=[
   ('Vad heter åskguden Tors hammare?', 'Mjölner', r'mjolner|mjolnir|mjollnir', None),
   ('Vad kallas en sådan förhistorisk försvarsanläggning på en höjd, med murar av sten?', 'Fornborg', r'fornborg|forn borg', None),
   ('Ordlek med långt hopp: Tor blev seriehjälte och filmstjärna. Vad heter hans bror och ständige motståndare, lögnens gud?', 'Loke', r'loke|loki', None)]),

 dict(id='karlso', plats='Stora Karlsö', ratt=r'karlso|karls o\b',
  steg=[
   (10, 'Platsen vi söker köptes från 1880 upp av ett bolag som ville stoppa jakten. Den räknas som ett av världens äldsta skyddade naturområden.',
        'Platsen vi söker köptes från artonhundraåttio upp av ett bolag som ville stoppa jakten. Den räknas som ett av världens äldsta skyddade naturområden.'),
   (8, 'I grottan Stora Förvar har arkeologer hittat spår av människor från stenåldern.', None),
   (6, 'Fåren togs härifrån 1887, samma år som fyren byggdes. Sedan dess har växtligheten fått breda ut sig, med tusentals orkidéer.',
       'Fåren togs härifrån artonhundraåttiosju, samma år som fyren byggdes. Sedan dess har växtligheten fått breda ut sig, med tusentals orkidéer.'),
   (4, 'På klipphyllorna häckar omkring tjugotusen par sillgrisslor, Östersjöns största koloni. Båten hit går från Klintehamn.', None),
   (2, 'Vi söker en ö med ett mindre syskon intill. Namnet börjar på stora, och fortsätter med en Karl.', None)],
  fragor=[
   ('Vilket område i USA, skyddat 1872, brukar räknas som världens första nationalpark?', 'Yellowstone', r'yellowstone|yellow stone', None),
   ('Sillgrissla, tordmule och lunnefågel hör till samma fågelfamilj. Vad heter den?', 'Alkor (alkfåglar)', r'\balk', 'Alkor, eller alkfåglar'),
   ('Ordlek med långt hopp: stor, och en Karl. Karlavagnen är en del av en stor stjärnbild. Vilken?', 'Stora björnen', r'bjorn|ursa', None)],
  fragetal=['Vilket område i U S A, skyddat artonhundrasjuttiotvå, brukar räknas som världens första nationalpark?', None, None]),

 dict(id='hoburgen', plats='Hoburgen', ratt=r'hoburg|ho burg',
  steg=[
   (10, 'Platsen vi söker har gett namn åt en asteroid, och åt en stor grund bank ute i havet, där alfåglar övervintrar.', None),
   (8, 'Fyren här tändes 1846. Den är byggd av kalksten och står på ett berg, mer än en kilometer från havet.',
       'Fyren här tändes artonhundrafyrtiosex. Den är byggd av kalksten och står på ett berg, mer än en kilometer från havet.'),
   (6, 'Klipporna reser sig upp till trettiofem meter, och härifrån rapporteras vind och väder varje dag i radions sjörapport.', None),
   (4, 'Den mest kända klippan har profilen av en gubbe med stor näsa. Vi är i Sundre, på Gotlands sydspets.', None),
   (2, 'Namnet börjar som ett enda av tomtens tre skratt, och slutar på burgen.', None)],
  fragor=[
   ('Vilket land ligger närmast rakt söder om Hoburgen, på andra sidan Östersjön?', 'Polen', r'polen|poland|polska', None),
   ('De flesta asteroider kretsar i ett bälte mellan Mars och en annan planet. Vilken?', 'Jupiter', r'jupiter', None),
   ('Ordlek med långt hopp: Ho är det kemiska tecknet för ett grundämne som har fått sitt namn efter Stockholm. Vad heter det?', 'Holmium', r'holmium', None)]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Gotlandsspåret. Tio resor över Gotland, från Visby i väster till Fårö i norr och sydspetsen längst ned. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Gotlandsspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Gotlandsspåret.'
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

open(sys.argv[1], 'w').write('/* Gotlandsspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.GOTLAND_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
