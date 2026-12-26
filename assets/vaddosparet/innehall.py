# Väddöspåret: allt innehåll på ett ställe. Skriver assets/vaddosparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='kanalen', plats='Väddö kanal', ratt=r'kanal',
  steg=[
   (10, 'Vattenvägen vi söker beordrades första gången 1553, då nio socknar skulle gå samman för att rensa och påla den.',
        'Vattenvägen vi söker beordrades första gången femtonhundrafemtiotre, då nio socknar skulle gå samman för att rensa och påla den.'),
   (8, 'Dagens version började grävas 1820 av soldater från olika regementen, som mest trehundra man.',
       'Dagens version började grävas artonhundratjugo av soldater från olika regementen, som mest trehundra man.'),
   (6, 'Roslagsskutorna tog sig igenom med bara toppseglet hissat, för att fånga vinden ovanför trädtopparna.', None),
   (4, 'Den förbinder Bagghusfjärden i söder med en vik i norr, och trafikeras av omkring 22 000 båtar om året.',
       'Den förbinder Bagghusfjärden i söder med en vik i norr, och trafikeras av omkring tjugotvå tusen båtar om året.'),
   (2, 'Den skiljer Väddö från fastlandet, och är grävd för hand. Vad kallas en sådan vattenväg?', None)],
  fragor=[
   ('Vilken kung, född i Frankrike, invigde kanalen 1840?', 'Karl XIV Johan', r'karl.*johan|bernadotte|karl xiv|karl den fjortonde|karl 14', 'Karl den fjortonde Johan'),
   ('Vid bygget användes Sveriges första ångdrivna mudderverk. Konstruktören var en engelsman som har kallats den svenska verkstadsindustrins fader. Vad hette han?', 'Samuel Owen', r'owen', None),
   ('Ordlek med långt hopp: Väddö låter som ett vad. Vem slog vad om att resa jorden runt på åttio dagar, i Jules Vernes roman?', 'Phileas Fogg', r'fogg|phileas|fileas', None)],
  fragetal=['Vilken kung, född i Frankrike, invigde kanalen artonhundrafyrtio?', None, None]),

 dict(id='almsta', plats='Älmsta', ratt=r'almsta|elmsta',
  steg=[
   (10, 'Orten vi söker nämns första gången 1557, och var redan då en stor by med sju gårdar.',
        'Orten vi söker nämns första gången femtonhundrafemtiosju, och var redan då en stor by med sju gårdar.'),
   (8, 'Den ligger på två sidor om ett vatten: den södra delen på fastlandet, den norra på en ö.', None),
   (6, 'Hit flyttade 1882 den folkhögskola som i dag är länets äldsta.', 'Hit flyttade artonhundraåttiotvå den folkhögskola som i dag är länets äldsta.'),
   (4, 'Om sommaren går en ångslup på rundturer härifrån, med kajplats intill klaffbron. Slupen bär ortens namn i gammal stavning.', None),
   (2, 'Det är Väddös största samhälle, där kanalen mynnar i Väddöviken. Namnet börjar på Ä eller E, beroende på vem man frågar.', None)],
  fragor=[
   ('Folkhögskolan är en nordisk uppfinning. I vilket land grundades den första, år 1844?', 'Danmark', r'danmark|denmark', None),
   ('En klaffbro fälls upp på mitten. Vilken världsberömd klaffbro korsar Themsen i London?', 'Tower Bridge', r'tower', None),
   ('Ordlek med långt hopp: Älmsta börjar nästan som ett träd. År 1971 stod en strid om almar i Stockholm. I vilken park växer de?', 'Kungsträdgården', r'kungstradgard|kungsan', None)],
  fragetal=['Folkhögskolan är en nordisk uppfinning. I vilket land grundades den första, år artonhundrafyrtiofyra?', None,
            'Ordlek med långt hopp: Älmsta börjar nästan som ett träd. År nittonhundrasjuttioett stod en strid om almar i Stockholm. I vilken park växer de?']),

 dict(id='sjofartsmuseet', plats='Roslagens sjöfartsmuseum på Kaplansbacken', ratt=r'sjofart|kaplansback',
  steg=[
   (10, 'Platsen vi söker var förr boställe åt sockens kaplan, en gård från 1700-talet uppe på en backe.',
        'Platsen vi söker var förr boställe åt sockens kaplan, en gård från sjuttonhundratalet uppe på en backe.'),
   (8, 'Föreningen som håller till här bildades 1938, när segelfartygens tid var slut. Sedan 1940 ger den ut en årsbok som heter Rospiggen.',
       'Föreningen som håller till här bildades nittonhundratrettioåtta, när segelfartygens tid var slut. Sedan nittonhundrafyrtio ger den ut en årsbok som heter Rospiggen.'),
   (6, 'Invigningen hölls en augustidag 1948. Hit har också en skeppargård flyttats, en gammal domaregård från Häverö.',
       'Invigningen hölls en augustidag nittonhundrafyrtioåtta. Hit har också en skeppargård flyttats, en gammal domaregård från Häverö.'),
   (4, 'I en tillbyggnad från 2002 står riggade postroddsbåtar, bland skeppsmodeller, knopar och sjömännens souvenirer.',
       'I en tillbyggnad från tjugohundratvå står riggade postroddsbåtar, bland skeppsmodeller, knopar och sjömännens souvenirer.'),
   (2, 'Det är ett museum om skutor, lotsar och fyrar i Roslagen, strax utanför Älmsta.', None)],
  fragor=[
   ('Antikens mest berömda fyr var ett av världens sju underverk. I vilken stad stod den?', 'Alexandria (fyren på Faros)', r'alexandria|faros|pharos', 'Alexandria. Fyren stod på ön Faros'),
   ('Museet har en utställning om rysshärjningarna 1719. Vilken svensk kung hade stupat året innan, vid Fredrikstens fästning?', 'Karl XII', r'karl (xii|12|den tolfte|tolv)', 'Karl den tolfte'),
   ('Ordlek med långt hopp: årsboken heter Rospiggen. Vilket slags djur med piggar är tevespelsfiguren Sonic?', 'Igelkott', r'igelkott|hedgehog', None)],
  fragetal=[None, 'Museet har en utställning om rysshärjningarna sjuttonhundranitton. Vilken svensk kung hade stupat året innan, vid Fredrikstens fästning?', None]),

 dict(id='ortala', plats='Ortala bruk', ratt=r'ortala',
  steg=[
   (10, 'I en sjöhage vid platsen vi söker står den enda hela runsten som är känd från Väddö och Häverö skeppslag.', None),
   (8, 'År 1586 anlades här ett järnbruk, och på 1620-talet infördes vallonsmide.',
       'År femtonhundraåttiosex anlades här ett järnbruk, och på sextonhundratjugotalet infördes vallonsmide.'),
   (6, 'År 1647 fick fältmarskalken Lennart Torstenson bruket i förläning. Det brändes 1719, men byggdes upp igen.',
       'År sextonhundrafyrtiosju fick fältmarskalken Lennart Torstenson bruket i förläning. Det brändes sjuttonhundranitton, men byggdes upp igen.'),
   (4, 'Bruket lades ned 1878. Men ting hölls här ända till 1935.',
       'Bruket lades ned artonhundrasjuttioåtta. Men ting hölls här ända till nittonhundratrettiofem.'),
   (2, 'Platsen ligger på fastlandet vid Väddöviken. Namnet börjar på ort och slutar på ala.', None)],
  fragor=[
   ('Vallonerna gav namn åt vallonsmidet. I vilket nutida land ligger Vallonien?', 'Belgien', r'belgien|belgium', None),
   ('Lennart Torstenson var fältmarskalk i ett krig som slutade 1648. Vad kallas kriget?', 'Trettioåriga kriget', r'trettio|30', None),
   ('Ordlek med långt hopp: dela namnet i ort och tala. Vem höll talet I have a dream i Washington 1963?', 'Martin Luther King', r'luther king|\bking\b|mlk', None)],
  fragetal=[None, 'Lennart Torstenson var fältmarskalk i ett krig som slutade sextonhundrafyrtioåtta. Vad kallas kriget?',
            'Ordlek med långt hopp: dela namnet i ort och tala. Vem höll talet I have a dream, i Washington nittonhundrasextiotre?']),

 dict(id='vaddokyrka', plats='Väddö kyrka', ratt=r'kyrk',
  steg=[
   (10, 'Byggnaden vi söker ersatte en medeltida föregångare, som revs i början av 1840-talet.',
        'Byggnaden vi söker ersatte en medeltida föregångare, som revs i början av artonhundrafyrtiotalet.'),
   (8, 'Ritningarna gjordes 1839 av arkitekten Johan Adolf Hawerman, och byggnaden lades ovanligt nog i nord-sydlig riktning.',
       'Ritningarna gjordes artonhundratrettionio av arkitekten Johan Adolf Hawerman, och byggnaden lades ovanligt nog i nord-sydlig riktning.'),
   (6, 'Ett åsknedslag 1872 förstörde den så att bara murarna stod kvar, och den fick byggas upp på nytt.',
       'Ett åsknedslag artonhundrasjuttiotvå förstörde den så att bara murarna stod kvar, och den fick byggas upp på nytt.'),
   (4, 'Här inne finns ett krucifix från 1300-talets början och fyra medeltida träskulpturer. Byggnaden ligger utmed vägen norrut från Älmsta.',
       'Här inne finns ett krucifix från trettonhundratalets början och fyra medeltida träskulpturer. Byggnaden ligger utmed vägen norrut från Älmsta.'),
   (2, 'Det är socknens gudstjänsthus, och det heter som ön.', None)],
  fragor=[
   ('Vilken amerikan visade på 1700-talet, med hjälp av en drake, att blixten är elektricitet, och uppfann åskledaren?', 'Benjamin Franklin', r'franklin', None),
   ('Dopfuntens fot är av gotländsk kalksten. Vad heter staden på Gotland som är känd för sin ringmur?', 'Visby', r'visby', None),
   ('Ordlek med långt hopp: kyrkan fick en ovanlig orientering. Vad heter orienterarnas stora femdagarstävling, som hålls varje sommar?', 'O-ringen', r'o ?ringen', None)],
  fragetal=['Vilken amerikan visade på sjuttonhundratalet, med hjälp av en drake, att blixten är elektricitet, och uppfann åskledaren?', None, None]),

 dict(id='barnenso', plats='Barnens ö', ratt=r'barnens o|barnenso|lingslat',
  steg=[
   (10, 'På platsen vi söker planerades vid förra sekelskiftet en lyxig hotell- och badanläggning, med egen järnväg och fartyg till Sankt Petersburg.', None),
   (8, 'Men stockholmarna tyckte att det låg för avlägset, och viken var för grund för fartygen. Egendomen köptes i stället 1911 för insamlade pengar.',
       'Men stockholmarna tyckte att det låg för avlägset, och viken var för grund för fartygen. Egendomen köptes i stället nittonhundraelva för insamlade pengar.'),
   (6, 'Invigningen hölls den 15 juni 1912. Sedan dess har generationer av stockholmare tillbringat somrar här.',
       'Invigningen hölls den femtonde juni nittonhundratolv. Sedan dess har generationer av stockholmare tillbringat somrar här.'),
   (4, 'I dag finns ett tjugotal kollogårdar på Lingslätö, Granö och Salnö, längst söderut på Väddö.', None),
   (2, 'Namnet säger vilka ön är till för.', None)],
  fragor=[
   ('Vilken författare skrev romanen Barnens ö, som kom 1976 och blev film 1980?', 'P.C. Jersild', r'jersild', 'P C Jersild'),
   ('Samma sommar som invigningen hölls olympiska spel i Stockholm. Vad heter arenan som byggdes till spelen, och som används än i dag?', 'Stockholms stadion', r'stadion', None),
   ('Ordlek med långt hopp: kollo är kort för koloni. Vilket land var Indien koloni under, fram till 1947?', 'Storbritannien', r'storbritannien|england|brit', None)],
  fragetal=['Vilken författare skrev romanen Barnens ö, som kom nittonhundrasjuttiosex och blev film nittonhundraåttio?', None,
            'Ordlek med långt hopp: kollo är kort för koloni. Vilket land var Indien koloni under, fram till nittonhundrafyrtiosju?']),

 dict(id='hallstavik', plats='Hallstavik', ratt=r'hallsta',
  steg=[
   (10, 'Orten vi söker var fram till början av 1900-talet bara en by bland andra, granne med Tulka, Skärsta och Gottsta.',
        'Orten vi söker var fram till början av nittonhundratalet bara en by bland andra, granne med Tulka, Skärsta och Gottsta.'),
   (8, 'År 1915 startade ett bruk på byns utmarker, och ett helt samhälle växte upp omkring det.',
       'År nittonhundrafemton startade ett bruk på byns utmarker, och ett helt samhälle växte upp omkring det.'),
   (6, 'Förr gick en smalspårig järnväg härifrån till Stockholm. Persontrafiken upphörde 1966, och banvallen är i dag delvis cykelled.',
       'Förr gick en smalspårig järnväg härifrån till Stockholm. Persontrafiken upphörde nittonhundrasextiosex, och banvallen är i dag delvis cykelled.'),
   (4, 'Bruket gör papper till böcker och magasin. Orten ligger där Skeboån mynnar i Edeboviken.', None),
   (2, 'Namnet börjar på hall och slutar på vik.', None)],
  fragor=[
   ('Vad heter ortens speedwaylag, som har vunnit flera SM-guld?', 'Rospiggarna', r'rospigg', None),
   ('Papperet uppfanns för omkring två tusen år sedan. I vilket land?', 'Kina', r'kina|china', None),
   ('Ordlek med långt hopp: Hallstavik börjar på hall. I vilken amerikansk stad ligger Rock and Roll Hall of Fame?', 'Cleveland', r'cleveland|cleavland|cliveland', None)],
  fragetal=['Vad heter ortens speedwaylag, som har vunnit flera S M-guld?', None, None]),

 dict(id='herrang', plats='Herräng', ratt=r'herrang|herang',
  steg=[
   (10, 'Orten vi söker kallades förr Kuggvass, troligen efter koggarna, medeltidens handelsskepp, som lade till här.', None),
   (8, 'Här har järnmalm brutits sedan 1500-talet. Strax efter förra sekelskiftet byggdes ett järnverk med två masugnar.',
       'Här har järnmalm brutits sedan femtonhundratalet. Strax efter förra sekelskiftet byggdes ett järnverk med två masugnar.'),
   (6, 'Gruvbrytningen upphörde 1961, och järnverket stängde en fredag i juli 1969. Kvar finns vattenfyllda gruvhål och en slagghög på flera hektar.',
       'Gruvbrytningen upphörde nittonhundrasextioett, och järnverket stängde en fredag i juli nittonhundrasextionio. Kvar finns vattenfyllda gruvhål och en slagghög på flera hektar.'),
   (4, 'Varje sommar fylls Folkets hus av dansare från hela världen, på det som kallas världens största läger i sitt slag.', None),
   (2, 'Orten ligger norr om Hallstavik. Namnet börjar på herr och slutar på äng.', None)],
  fragor=[
   ('Vilken dans, uppkallad efter en flygare, dansas på lägret?', 'Lindy hop', r'lindy', None),
   ('I vilken stadsdel i New York föddes dansen, på Savoy Ballroom?', 'Harlem', r'harlem', None),
   ('Ordlek med långt hopp: orten börjar på herr. Vem äger apan Herr Nilsson?', 'Pippi Långstrump', r'pippi', None)]),

 dict(id='singo', plats='Singö', ratt=r'singo',
  steg=[
   (10, 'Ön vi söker nämns första gången i ett pantbrev från 1334, och har sex byar som är kända sedan medeltiden.',
        'Ön vi söker nämns första gången i ett pantbrev från trettonhundratrettiofyra, och har sex byar som är kända sedan medeltiden.'),
   (8, 'Kyrkan är från 1753, knuttimrad och en av få bevarade äldre skärgårdskyrkor. Altarskåpet gjordes i Lübeck på 1490-talet.',
       'Kyrkan är från sjuttonhundrafemtiotre, knuttimrad och en av få bevarade äldre skärgårdskyrkor. Altarskåpet gjordes i Lübeck på fjortonhundranittiotalet.'),
   (6, 'Här bröts på 1800-talet en grön marmor, som blev till gravstenar och ett femtiotal dopfuntar runt om i Mellansverige.',
       'Här bröts på artonhundratalet en grön marmor, som blev till gravstenar och ett femtiotal dopfuntar runt om i Mellansverige.'),
   (4, 'Bron hit invigdes 1955. På öns norra del ligger Ellan, den nordligaste busshållplatsen i Stockholms län.',
       'Bron hit invigdes nittonhundrafemtiofem. På öns norra del ligger Ellan, den nordligaste busshållplatsen i Stockholms län.'),
   (2, 'Ön ligger norr om Väddö och Fogdö. Namnet börjar som sjunga heter på engelska.', None)],
  fragor=[
   ('Lübeck ledde ett handelsförbund som dominerade Östersjön under medeltiden. Vad kallas förbundet?', 'Hansan', r'hansa', None),
   ('Från Ellan går båten till en ö där scouter har haft läger i generationer. Vad heter ön?', 'Vässarö', r'vassaro|vasaro', None),
   ('Ordlek med långt hopp: sing betyder sjunga. Vem sjöng och dansade med paraply i filmen Singin\' in the Rain?', 'Gene Kelly', r'kelly', None)]),

 dict(id='grisslehamn', plats='Grisslehamn', ratt=r'grissle|grisleh',
  steg=[
   (10, 'Orten vi söker låg från början ett par mil längre söderut. Efter en brand 1754 bestämde kronan att den skulle flyttas.',
        'Orten vi söker låg från början ett par mil längre söderut. Efter en brand sjuttonhundrafemtiofyra bestämde kronan att den skulle flyttas.'),
   (8, 'Skälet var havet: från den nya platsen blev vägen över till grannen i öster kortare. Två år senare stod ett posthus färdigt, ritat av Carl Fredrik Adelcrantz.', None),
   (6, 'År 1796 kom en optisk telegraf på Utkiksberget. I hamnen står en staty som föreställer en hatt, till minne av en marsdag 1809.',
       'År sjuttonhundranittiosex kom en optisk telegraf på Utkiksberget. I hamnen står en staty som föreställer en hatt, till minne av en marsdag artonhundranio.'),
   (4, 'Ett fiskrökeri här hade som mest 180 anställda. I dag är orten mest känd för färjan över Ålands hav.',
       'Ett fiskrökeri här hade som mest hundraåttio anställda. I dag är orten mest känd för färjan över Ålands hav.'),
   (2, 'Namnet börjar nästan som ett djur med knorr på svansen, och slutar på hamn.', None)],
  fragor=[
   ('Vilken tecknare och författare, skapare av figuren Kolingen, köpte hus här år 1900?', 'Albert Engström', r'engstrom', None),
   ('Färjan går till Eckerö på Åland. Vad heter Ålands enda stad?', 'Mariehamn', r'marieham', None),
   ('Ordlek med långt hopp: orten börjar på gris. I sagan om de tre små grisarna, vad byggde den klokaste grisen sitt hus av?', 'Tegel (eller sten)', r'tegel|sten', 'Tegel')],
  fragetal=['Vilken tecknare och författare, skapare av figuren Kolingen, köpte hus här år nittonhundra?', None, None]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Väddöspåret. Tio resor kring Väddö, från Hallstavik och Herräng till Grisslehamn och Barnens ö. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Väddöspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Väddöspåret.'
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

open(sys.argv[1], 'w').write('/* Väddöspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.VADDO_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
