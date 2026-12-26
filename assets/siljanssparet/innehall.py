# Siljansspåret: allt innehåll på ett ställe. Skriver assets/siljanssparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='insjon', plats='Insjön', ratt=r'insjon',
  steg=[
   (10, 'På orten vi söker startade en postorderfirma 1899. Den blev med tiden en varuhuskedja.',
        'På orten vi söker startade en postorderfirma artonhundranittionio. Den blev med tiden en varuhuskedja.'),
   (8, 'Nitton år senare tog en ung man med cykelverkstad upp samma idé. Först sålde han handböcker och ritningar.', None),
   (6, 'Hans första kontor låg i en källare. Den första butiken utanför orten öppnade inte förrän 1989.',
       'Hans första kontor låg i en källare. Den första butiken utanför orten öppnade inte förrän nittonhundraåttionio.'),
   (4, 'Huvudkontoret och centrallagret ligger kvar här, en bit söder om Siljan.', None),
   (2, 'Här grundades Clas Ohlson. Ortens namn är ordet för en sjö som inte ligger vid havet.', None)],
  fragor=[
   ('Vilken varuhuskedja började som postorderfirma på samma ort?', 'Åhléns', r'ahlen', None),
   ('Clas Ohlson har butiker i tre länder. Sverige och Norge är två. Vilket är det tredje?', 'Finland', r'finland', None),
   ('Ordlek med långt hopp: insjö heter loch på skotska. I vilken loch sägs ett odjur bo?', 'Loch Ness', r'\bness', None)]),

 dict(id='kyrkan', plats='Leksands kyrka', ratt=r'kyrka',
  steg=[
   (10, 'Byggnaden vi söker står på en plats där kristna begravdes redan på 1000-talet.',
        'Byggnaden vi söker står på en plats där kristna begravdes redan på tiohundratalet.'),
   (8, 'Åskan slog ner 1709. Vid ombyggnaden som följde fick den sin nästan kvadratiska form.',
       'Åskan slog ner sjuttonhundranio. Vid ombyggnaden som följde fick den sin nästan kvadratiska form.'),
   (6, 'Enligt traditionen byggdes taket efter rysk förebild av hemvända krigsfångar. I själva verket är det svensk barock.', None),
   (4, 'Här ryms omkring 2 300 personer. Klockorna hänger i en egen stapel från 1630.',
       'Här ryms omkring tvåtusentrehundra personer. Klockorna hänger i en egen stapel från sextonhundratrettio.'),
   (2, 'Det är kyrkan med lökkupolen, på udden där älven lämnar Siljan. Den heter som sin ort.', None)],
  fragor=[
   ('Vilken tonsättare, känd för Midsommarvaka, ligger begravd på kyrkogården?', 'Hugo Alfvén', r'alfv?en|hugo', None),
   ('Vilket stift hör kyrkan till?', 'Västerås stift', r'vasteras', None),
   ('Ordlek med långt hopp: från lökkupol till lök. Vilket grönt träsktroll säger att troll är som lökar, de har lager?', 'Shrek', r'shre[ck]', None)]),

 dict(id='hildasholm', plats='Hildasholm', ratt=r'hildasholm|munthe',
  steg=[
   (10, 'Huset vi söker kallades från början Stengården.', None),
   (8, 'Det byggdes 1910 som gåva till en engelska, nitton år yngre än sin make.',
       'Det byggdes nittonhundratio som gåva till en engelska, nitton år yngre än sin make.'),
   (6, 'Maken var läkare åt en drottning och höll mest till på Capri. Hustrun och sönerna kom hit om somrarna.', None),
   (4, 'På trettiotalet satte hon upp stora amatörspel här. Huset är byggnadsminne sedan 1988, med trädgårdar ner mot Siljan.',
       'På trettiotalet satte hon upp stora amatörspel här. Huset är byggnadsminne sedan nittonhundraåttioåtta, med trädgårdar ner mot Siljan.'),
   (2, 'Läkaren hette Axel Munthe. Platsen bär hans hustrus förnamn, följt av holm.', None)],
  fragor=[
   ('Vad heter Axel Munthes berömda bok från 1929?', 'Boken om San Michele', r'san mi[ck]h?ele', None),
   ('Vilken svensk drottning var Axel Munthe livläkare åt?', 'Victoria', r'vi[ck]toria', None),
   ('Ordlek med långt hopp: lägg till es efter holm. Vad heter doktorn som är Sherlock Holmes vän och medhjälpare?', 'Doktor Watson', r'watson', None)],
  fragetal=['Vad heter Axel Munthes berömda bok från nittonhundratjugonio?', None, None]),

 dict(id='sammilsdalen', plats='Sammilsdalen', ratt=r'sammilsdal|samilsdal|gropen',
  steg=[
   (10, 'Platsen vi söker är en grop som inlandsisen lämnade efter sig.', None),
   (8, 'På vintern åker barnen pulka i slänterna. På sommaren hålls konserter på botten.', None),
   (6, 'Sedan 1939 samlas folk här en fredag i juni. Kransarna kommer med kyrkbåt.',
       'Sedan nittonhundratrettionio samlas folk här en fredag i juni. Kransarna kommer med kyrkbåt.'),
   (4, 'Omkring trettiotusen brukar komma för att se stången resas, mitt i Leksand.', None),
   (2, 'Här firas Sveriges största midsommar. I folkmun heter platsen Gropen. Det riktiga namnet slutar på dalen.', None)],
  fragor=[
   ('Vilket djur härmar man i den mest kända dansleken kring midsommarstången?', 'Grodor', r'grod', None),
   ('Hur många sorters blommor ska man enligt traditionen lägga under kudden på midsommarnatten?', 'Sju', r'\b7\b|sju', None),
   ('Ordlek med långt hopp: dalen blir Dahl. Vad tillverkas i fabriken som Kalle får besöka i Roald Dahls bok?', 'Choklad', r'choklad', None)]),

 dict(id='holen', plats='Holens gammelgård', ratt=r'\bholen',
  steg=[
   (10, 'Gården vi söker stod inte här från början. Husen flyttades hit från hela bygden, de äldsta från 1600-talet.',
        'Gården vi söker stod inte här från början. Husen flyttades hit från hela bygden, de äldsta från sextonhundratalet.'),
   (8, 'En konstnär köpte marken 1908 och byggde upp sitt hem och sin ateljé under de följande åren.',
       'En konstnär köpte marken nittonhundraåtta och byggde upp sitt hem och sin ateljé under de följande åren.'),
   (6, 'Den ligger som en timmerborg på en granitkulle, på byns högsta punkt.', None),
   (4, 'Intill finns en kaffestuga från 1935. Byn är känd för sina hotell och sin utsikt över Siljan.',
       'Intill finns en kaffestuga från nittonhundratrettiofem. Byn är känd för sina hotell och sin utsikt över Siljan.'),
   (2, 'Konstnären hette Gustaf Ankarcrona och byn heter Tällberg. Gårdens namn börjar som engelskans ord för hål.', None)],
  fragor=[
   ('Vad hette Skansens grundare, som också flyttade gamla hus för att bevara dem?', 'Artur Hazelius', r'hazelius|hasselius|haselius', None),
   ('Vilken matematiker, med ett institut i Djursholm, hade sommarhus i Tällberg?', 'Gösta Mittag-Leffler', r'mittag|leffler', None),
   ('Ordlek med långt hopp: hole in one. I vilken sport kan man göra det?', 'Golf', r'golf', None)]),

 dict(id='vidablick', plats='Vidablick', ratt=r'vida ?blick',
  steg=[
   (10, 'Byggnaden vi söker invigdes den 12 juni 1898.', 'Byggnaden vi söker invigdes den tolfte juni artonhundranittioåtta.'),
   (8, 'Den är 28 meter hög och byggdes av en företagare på orten.', 'Den är tjugoåtta meter hög och byggdes av en företagare på orten.'),
   (6, 'Det är 143 trappsteg till toppen. Vid foten finns ett kafé.', 'Det är etthundrafyrtiotre trappsteg till toppen. Vid foten finns ett kafé.'),
   (4, 'Den står på berget ovanför Rättvik, och härifrån ser man ut över hela Siljan.', None),
   (2, 'Det är ett utsiktstorn. Namnet lovar en blick som är vid.', None)],
  fragor=[
   ('Vilken är Sveriges största sjö?', 'Vänern', r'vanern', None),
   ('Vilket torn i Paris invigdes nio år tidigare, 1889?', 'Eiffeltornet', r'eiffel|eifel', None),
   ('Ordlek med långt hopp: vida betyder liv på spanska. Vilken artist sjöng Livin\' la Vida Loca?', 'Ricky Martin', r'ricky|martin', None)],
  fragetal=[None, 'Vilket torn i Paris invigdes nio år tidigare, artonhundraåttionio?', None]),

 dict(id='langbryggan', plats='Långbryggan', ratt=r'langbrygg|lang brygg|angbatsbrygg',
  steg=[
   (10, 'Det vi söker byggdes 1895 för att ett fartyg skulle kunna lägga till.',
        'Det vi söker byggdes artonhundranittiofem för att ett fartyg skulle kunna lägga till.'),
   (8, 'Vattnet var för grunt närmare land. Därför blev den 628 meter.',
       'Vattnet var för grunt närmare land. Därför blev den sexhundratjugoåtta meter.'),
   (6, 'Ångaren som lade till här i nästan sextio år hette som orten.', None),
   (4, 'Den renoverades helt 1992. Den börjar strax bakom järnvägsstationen i Rättvik.',
       'Den renoverades helt nittonhundranittiotvå. Den börjar strax bakom järnvägsstationen i Rättvik.'),
   (2, 'Den är av trä och går rakt ut i Siljan. Namnet säger att den inte är kort.', None)],
  fragor=[
   ('Vilken sport med klubba och boll på is är Rättvik känt för?', 'Bandy', r'bandy', None),
   ('Varje sommar fylls Rättvik av veteranbilar. Vad heter veckan?', 'Classic Car Week', r'classic car', None),
   ('Ordlek med långt hopp: brygga är också något man gör. Vilken dryck brygger man på malt och humle?', 'Öl', r'\bol(et)?\b', None)]),

 dict(id='nittsjo', plats='Nittsjö', ratt=r'nittsjo|nitsjo',
  steg=[
   (10, 'Företaget vi söker grundades 1843 och gjorde först bara tegel.',
        'Företaget vi söker grundades artonhundrafyrtiotre och gjorde först bara tegel.'),
   (8, 'Fyra år senare började man också med kakelugnar och terrakotta.', None),
   (6, '1933 kom en konstnär född i Rättvik hit. Han ledde formgivningen i över trettio år.',
       'Nittonhundratrettiotre kom en konstnär född i Rättvik hit. Han ledde formgivningen i över trettio år.'),
   (4, 'Från 1958 gjorde en annan formgivare små djur som blev omtyckta. Trakten är känd för sin röda lera.',
       'Från nittonhundrafemtioåtta gjorde en annan formgivare små djur som blev omtyckta. Trakten är känd för sin röda lera.'),
   (2, 'Här görs keramik än i dag. Namnet börjar på Nitt och slutar på sjö.', None)],
  fragor=[
   ('Vad hette konstnären som kom 1933? Efternamnet låter som en verkmästare.', 'Jerk Werkmäster', r'werkmaster|verkmaster\b|\bjerk\b', None),
   ('Vid ungefär vilken temperatur bränns lergods: 100, 1 000 eller 10 000 grader?', '1 000 grader', r'\b1 ?000\b|tusen', 'Tusen grader'),
   ('Ordlek med långt hopp: byt en bokstav i lera och få Leia. I vilken filmserie är hon prinsessa?', 'Star Wars', r'star ?wars|stjarnornas krig', None)],
  fragetal=['Vad hette konstnären som kom nittonhundratrettiotre? Efternamnet låter som en verkmästare.',
            'Vid ungefär vilken temperatur bränns lergods: hundra, tusen eller tiotusen grader?', None]),

 dict(id='dalhalla', plats='Dalhalla', ratt=r'dalhalla|dalhala',
  steg=[
   (10, 'Platsen vi söker hette förr Draggängarna.', None),
   (8, 'Här bröts kalksten fram till 1990. Kvar blev ett hål, sextio meter djupt och fyrahundra meter långt.',
       'Här bröts kalksten fram till nittonhundranittio. Kvar blev ett hål, sextio meter djupt och fyrahundra meter långt.'),
   (6, 'Pingsten 1991 kom en före detta operasångerska hit och hörde hur det lät mellan bergväggarna.',
       'Pingsten nittonhundranittioett kom en före detta operasångerska hit och hörde hur det lät mellan bergväggarna.'),
   (4, 'Den högtidliga invigningen hölls den 21 juni 1995, med en stor operakonsert.',
       'Den högtidliga invigningen hölls den tjugoförsta juni nittonhundranittiofem, med en stor operakonsert.'),
   (2, 'I dag är det en konsertarena norr om Rättvik. Namnet blandar landskapet med gudarnas Valhall.', None)],
  fragor=[
   ('Vilken världsberömd svensk sopran sköt startskottet för den första konserten?', 'Birgit Nilsson', r'nilsson', None),
   ('Vilken tysk tonsättare skrev operan Valkyrian?', 'Richard Wagner', r'wagner|vagner', None),
   ('Ordlek med långt hopp: från kalkbrott till brott. Vilket ord saknas i Dostojevskijs titel Brott och …?', 'Straff', r'straff', None)],
  fragetal=[None, None, 'Ordlek med långt hopp: från kalkbrott till brott. Vilket ord saknas i Dostojevskijs titel, Brott och?']),

 dict(id='styggforsen', plats='Styggforsen', ratt=r'styggfors|stygforsen|stygg forsen',
  steg=[
   (10, 'Berggrunden på platsen vi söker restes på högkant för 377 miljoner år sedan.',
        'Berggrunden på platsen vi söker restes på högkant för trehundrasjuttiosju miljoner år sedan.'),
   (8, 'Sedan skar en isälv ut en djup ravin. Här har funnits skvaltkvarnar, tegelbruk och ett litet kraftverk.', None),
   (6, 'Det blev naturreservat 1979. Här växer tibast och sällsynta orkidéer, och sägnerna talar om troll och om tjuvar i en grotta.',
       'Det blev naturreservat nittonhundrasjuttionio. Här växer tibast och sällsynta orkidéer, och sägnerna talar om troll och om tjuvar i en grotta.'),
   (4, 'Vattnet faller 36 meter, en kilometer väster om Boda kyrka.', 'Vattnet faller trettiosex meter, en kilometer väster om Boda kyrka.'),
   (2, 'Namnet lär komma av ett gammalt ord för djävulen. Det är en fors som är allt annat än snäll.', None)],
  fragor=[
   ('Vad var det som slog ner och skapade Siljansringen?', 'En meteorit', r'meteor|asteroid|komet', None),
   ('Vad heter Sveriges högsta vattenfall, som också ligger i Dalarna?', 'Njupeskär', r'njupesk', None),
   ('Ordlek med långt hopp: fors låter som engelskans force, kraft. Vilken fysiker har gett namn åt enheten för kraft?', 'Isaac Newton', r'newton', None)]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Siljansspåret. Tio resor längs Siljan, genom Leksand och Rättvik, från Insjön i söder till Styggforsen i norr. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Siljansspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Siljansspåret.'
for i, d in enumerate(DELAR):
    n = i + 1
    steg = {}
    for p, s, t in d['steg']:
        steg[p] = s
        pre = ('Del %s. Vart är vi på väg? ' % ORD[i]) if p == 10 else ''
        tal['d%d_%d' % (n, p)] = pre + POANG[p] + ' poäng. ' + (t or s)
    tal['d%d_plats' % n] = 'Rätt svar är %s.' % d['plats']
    ft = d.get('fragetal', [None, None, None])
    tal['d%d_fragor' % n] = 'Tre frågor om %s. ' % d['plats'] + ' '.join('Fråga %s. %s' % (b, ft[k] or f[0]) for k, (b, f) in enumerate(zip('ABC', d['fragor']))) + ' Ni har sextio sekunder.'
    tal['d%d_facit' % n] = 'Rätt svar. ' + ' '.join('%s: %s.' % (b, f[3] or f[1]) for b, f in zip('ABC', d['fragor']))
    js.append(dict(id=d['id'], plats=d['plats'], ratt=d['ratt'], steg=steg,
                   fragor=[dict(q=f[0], facit=f[1], ratt=f[2]) for f in d['fragor']]))

open(sys.argv[1], 'w').write('/* Siljansspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.SILJAN_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
