# Solnaspåret: allt innehåll på ett ställe. Skriver assets/solnasparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='karlberg', plats='Karlbergs slott', ratt=r'karlberg|carlberg',
  steg=[
   (10, 'Byggnaden vi söker började uppföras 1634 åt riksamiralen Carl Carlsson Gyllenhielm.',
        'Byggnaden vi söker började uppföras sextonhundratrettiofyra åt riksamiralen Carl Carlsson Gyllenhielm.'),
   (8, 'Magnus Gabriel De la Gardie köpte den 1669, och lät bygga ut den till ett av landets ståtligaste palats.',
        'Magnus Gabriel De la Gardie köpte den sextonhundrasextionio, och lät bygga ut den till ett av landets ståtligaste palats.'),
   (6, 'I parken ligger en hund begravd. Den hette Pompe, och husse var Karl XII.',
        'I parken ligger en hund begravd. Den hette Pompe, och husse var Karl den tolfte.'),
   (4, 'Sedan 1792 utbildas officerare här.',
        'Sedan sjuttonhundranittiotvå utbildas officerare här.'),
   (2, 'Vi är i Solna, vid en kanal mot Kungsholmen. Namnet börjar på mansnamnet Karl, och slutar på berg.',
        None)],
  fragor=[
   ('Magnus Gabriel De la Gardie byggde också ut ett slott vid Vänern. Vilket?', 'Läckö', r'lacko', None),
   ('Vid vilken norsk fästning stupade Karl XII 1718?', 'Fredriksten (Fredrikshald)', r'fredriks|halden', 'Fredriksten, vid Fredrikshald'),
   ('Ordlek med långt hopp: lägg till två bokstäver på hundens namn och få en stad som begravdes i aska år 79. Vilken vulkan låg bakom?', 'Vesuvius', r'vesuv', None)],
  fragetal=[None, 'Vid vilken norsk fästning stupade Karl den tolfte sjuttonhundraarton?', 'Ordlek med långt hopp: lägg till två bokstäver på hundens namn och få en stad som begravdes i aska år sjuttionio. Vilken vulkan låg bakom?']),

 dict(id='solnakyrka', plats='Solna kyrka', ratt=r'solna kyrka|solnakyrka|solna rundkyrka|rundkyrka',
  steg=[
   (10, 'Byggnaden vi söker är från slutet av 1100-talet, och den äldsta delen är alldeles rund.',
        'Byggnaden vi söker är från slutet av elvahundratalet, och den äldsta delen är alldeles rund.'),
   (8, 'De tjocka murarna byggdes för försvar. Hit kunde man ta sin tillflykt i orostider.',
        None),
   (6, 'Väggar och valv fick målningar på 1400-talet, tillskrivna Albertus Pictor.',
        'Väggar och valv fick målningar på fjortonhundratalet, tillskrivna Albertus Pictor.'),
   (4, 'Den ligger vid södra änden av en mycket stor begravningsplats, nära ett av landets största sjukhus.',
        None),
   (2, 'Det vi söker är en kyrka, och den heter som staden den ligger i, strax norr om Stockholm.',
        None)],
  fragor=[
   ('På vilken dansk ö står fyra berömda rundkyrkor?', 'Bornholm', r'bornholm', None),
   ('En målning av Albertus Pictor i Täby kyrka inspirerade en berömd filmscen. Vad spelar riddaren mot Döden?', 'Schack', r'schack|chess|shack', None),
   ('Ordlek med långt hopp: dela stadens namn i sol och Na. Vilket grundämne har det kemiska tecknet Na?', 'Natrium', r'natrium|sodium', None)],
  fragetal=[None, None, 'Ordlek med långt hopp: dela stadens namn i sol och N A. Vilket grundämne har det kemiska tecknet N A?']),

 dict(id='norrabegravningsplatsen', plats='Norra begravningsplatsen', ratt=r'norra begravningsplats|norra kyrkogard|norra begr',
  steg=[
   (10, 'Platsen vi söker invigdes den nionde juni 1827, sedan man slutat begrava de döda inne i stadens kyrkor.',
        'Platsen vi söker invigdes den nionde juni artonhundratjugosju, sedan man slutat begrava de döda inne i stadens kyrkor.'),
   (8, 'Den har vuxit i omgångar, och rymmer i dag omkring trettiotretusen gravar.',
        None),
   (6, 'Här byggdes på 1880-talet landets första krematorium.',
        'Här byggdes på artonhundraåttiotalet landets första krematorium.'),
   (4, 'Här vilar Alfred Nobel, August Strindberg, Ingrid Bergman och ingenjör Andrée.',
        None),
   (2, 'Platsen ligger i Solna men sköts till största delen av Stockholm. Det vi söker är en begravningsplats, och namnet anger ett väderstreck.',
        None)],
  fragor=[
   ('Vart var ingenjör Andrée på väg med sin ballong 1897?', 'Nordpolen', r'nordpol|north pole', None),
   ('I vilken film från 1942 spelar Ingrid Bergman mot Humphrey Bogart?', 'Casablanca', r'casablanca', None),
   ('Ordlek med långt hopp: norr, och lite till. I vilken Hitchcockfilm jagas Cary Grant av ett flygplan över ett majsfält?', 'I sista minuten (North by Northwest)', r'sista minuten|north by', 'I sista minuten, på engelska North by Northwest')],
  fragetal=['Vart var ingenjör Andrée på väg med sin ballong artonhundranittiosju?', 'I vilken film från nittonhundrafyrtiotvå spelar Ingrid Bergman mot Humphrey Bogart?', None]),

 dict(id='hagaslott', plats='Haga slott', ratt=r'haga slott|hagaslott|\bhaga\b',
  steg=[
   (10, 'Byggnaden vi söker uppfördes mellan 1802 och 1805 åt kung Gustav IV Adolf, efter ritningar av Carl Christoffer Gjörwell.',
        'Byggnaden vi söker uppfördes mellan artonhundratvå och artonhundrafem åt kung Gustav den fjärde Adolf, efter ritningar av Carl Christoffer Gjörwell.'),
   (8, 'Den kallades tidigare Drottningens paviljong.',
        None),
   (6, 'På 1930-talet och 1940-talet växte fyra prinsessor och en liten prins upp här.',
        'På nittonhundratrettiotalet och nittonhundrafyrtiotalet växte fyra prinsessor och en liten prins upp här.'),
   (4, 'År 1966 fick regeringen ta över huset för utländska gäster, och sedan 2010 bor kronprinsessan Victoria här med sin familj.',
        'År nittonhundrasextiosex fick regeringen ta över huset för utländska gäster, och sedan tjugohundratio bor kronprinsessan Victoria här med sin familj.'),
   (2, 'Vi är i en kunglig park vid Brunnsviken. Det vi söker är ett slott, och det heter som parken.',
        None)],
  fragor=[
   ('Vad heter kronprinsessparets äldsta barn, född 2012?', 'Estelle', r'estell', None),
   ('Prinsessornas far omkom i en flygolycka 1947. Vad hette han?', 'Prins Gustaf Adolf', r'gustaf adolf|gustav adolf', None),
   ('Ordlek med långt hopp: kasta om två bokstäver i parkens namn och få en stad där en regering sitter, fast den inte är huvudstad. I vilket land?', 'Nederländerna (Haag)', r'nederland|holland', 'Nederländerna. Staden är Haag')],
  fragetal=['Vad heter kronprinsessparets äldsta barn, född tjugohundratolv?', 'Prinsessornas far omkom i en flygolycka nittonhundrafyrtiosju. Vad hette han?', None]),

 dict(id='koppartalten', plats='Koppartälten', ratt=r'koppartalt|koppar talt',
  steg=[
   (10, 'Byggnaderna vi söker ritades av Louis Jean Desprez, som också var teaterdekoratör.',
        None),
   (8, 'De uppfördes mellan 1787 och 1790, som förläggning åt kungens vakt.',
        'De uppfördes mellan sjuttonhundraåttiosju och sjuttonhundranittio, som förläggning åt kungens vakt.'),
   (6, 'Fasaderna är av målad plåt, och ska se ut som ett fältläger.',
        None),
   (4, 'Den mellersta delen brann ned 1953, och byggdes upp igen på 1960-talet. I dag finns här ett parkmuseum och ett kafé, vid en stor gräsmatta.',
        'Den mellersta delen brann ned nittonhundrafemtiotre, och byggdes upp igen på nittonhundrasextiotalet. I dag finns här ett parkmuseum och ett kafé, vid en stor gräsmatta.'),
   (2, 'Vi är i Hagaparken. Namnet börjar på en rödbrun metall, och slutar på det man sover i på campingen, fast flera stycken.',
        None)],
  fragor=[
   ('Vilken kung lät anlägga Hagaparken?', 'Gustav III', r'gustav iii|gustav 3|gustav den tredje|gustaf iii', 'Gustav den tredje'),
   ('Vilken skald diktade om fjärilen som syns på Haga?', 'Carl Michael Bellman', r'bellman', None),
   ('Ordlek med långt hopp: metallen har det kemiska tecknet Cu, efter det latinska namnet på en ö i Medelhavet. Vilken ö?', 'Cypern', r'cypern|cyprus', None)],
  fragetal=[None, None, 'Ordlek med långt hopp: metallen har det kemiska tecknet C U, efter det latinska namnet på en ö i Medelhavet. Vilken ö?']),

 dict(id='ulriksdal', plats='Ulriksdals slott', ratt=r'ulriksdal|ulricsdal',
  steg=[
   (10, 'Slottet vi söker byggdes mellan 1638 och 1645 åt riksmarsken Jakob De la Gardie, och hette då Jakobsdal.',
        'Slottet vi söker byggdes mellan sextonhundratrettioåtta och sextonhundrafyrtiofem åt riksmarsken Jakob De la Gardie, och hette då Jakobsdal.'),
   (8, 'Det fick sitt nuvarande namn 1684, efter en nyfödd prins som bara blev ett år gammal.',
        'Det fick sitt nuvarande namn sextonhundraåttiofyra, efter en nyfödd prins som bara blev ett år gammal.'),
   (6, 'I det gamla ridhuset inreddes 1753 en teater, landets äldsta rokokoteater.',
        'I det gamla ridhuset inreddes sjuttonhundrafemtiotre en teater, landets äldsta rokokoteater.'),
   (4, 'Gustaf VI Adolf och drottning Louise är starkt förknippade med huset, och i orangeriet står skulpturer ur Nationalmuseums samlingar.',
        'Gustaf den sjätte Adolf och drottning Louise är starkt förknippade med huset, och i orangeriet står skulpturer ur Nationalmuseums samlingar.'),
   (2, 'Vi är vid Edsviken i norra Solna. Namnet börjar på mansnamnet Ulrik, och slutar på dal.',
        None)],
  fragor=[
   ('Vad heter rokokoteatern vid slottet?', 'Confidencen', r'confiden|konfiden', None),
   ('Vilken operasångerska väckte teatern till liv igen, och ledde den i årtionden?', 'Kjerstin Dellert', r'dellert', None),
   ('Ordlek med långt hopp: lägg till två bokstäver på mansnamnet och få ett berg med linbana. I vilken norsk stad ligger Ulriken?', 'Bergen', r'bergen', None)],
  fragetal=[None, None, None]),

 dict(id='arenan', plats='Strawberry Arena', ratt=r'strawberry|friends|nationalarena|swedbank arena|jordgubb',
  steg=[
   (10, 'Byggnaden vi söker invigdes i oktober 2012 av kronprinsessan Victoria.',
        'Byggnaden vi söker invigdes i oktober tjugohundratolv av kronprinsessan Victoria.'),
   (8, 'Taket kan skjutas åt sidan, och under det ryms femtiotusen på fotboll och sextiofemtusen på konsert.',
        None),
   (6, 'Den ersatte en äldre arena en kilometer bort, som revs för att ge plats åt bostäder och kontor.',
        None),
   (4, 'Här spelar herrlandslaget i fotboll och AIK sina hemmamatcher. Fram till 2024 bar den namn efter en organisation mot mobbning.',
        'Här spelar herrlandslaget i fotboll och A I K sina hemmamatcher. Fram till tjugohundratjugofyra bar den namn efter en organisation mot mobbning.'),
   (2, 'Vi söker landets största fotbollsarena, i Solna. Sedan 2024 heter den som en hotellkedja, och som ett rött sommarbär på engelska.',
        'Vi söker landets största fotbollsarena, i Solna. Sedan tjugohundratjugofyra heter den som en hotellkedja, och som ett rött sommarbär på engelska.')],
  fragor=[
   ('Vilket land vann VM-finalen på gamla Råsunda 1958?', 'Brasilien', r'brasil|brazil', None),
   ('Vem gjorde alla Sveriges fyra mål i invigningsmatchen mot England 2012?', 'Zlatan Ibrahimović', r'zlatan|ibra', None),
   ('Ordlek med långt hopp: jordgubbar med grädde. Vilken tennisturnering är de starkt förknippade med?', 'Wimbledon', r'wimbledon|wimbeldon', None)],
  fragetal=['Vilket land vann V M-finalen på gamla Råsunda nittonhundrafemtioåtta?', 'Vem gjorde alla Sveriges fyra mål i invigningsmatchen mot England tjugohundratolv?', None]),

 dict(id='filmstaden', plats='Filmstaden', ratt=r'filmstad|film stad',
  steg=[
   (10, 'Det vi söker byggdes 1919 och 1920 efter ritningar av arkitekten Ebbe Crone.',
        'Det vi söker byggdes nittonhundranitton och nittonhundratjugo efter ritningar av arkitekten Ebbe Crone.'),
   (8, 'Den första produktionen här var Körkarlen, i regi av Victor Sjöström.',
        None),
   (6, 'Omkring fyrahundra filmer kom till här, innan bolaget lämnade området 1969.',
        'Omkring fyrahundra filmer kom till här, innan bolaget lämnade området nittonhundrasextionio.'),
   (4, 'Här blev Greta Garbo stjärna, och här spelade Ingmar Bergman in många av sina filmer. Vi är i Råsunda.',
        None),
   (2, 'Det vi söker var en hel liten stad för film. Namnet är just de två orden, i bestämd form.',
        None)],
  fragor=[
   ('Vilket bolag byggde anläggningen?', 'Svensk Filmindustri (SF)', r'svensk filmindustri|\bsf\b|\bs f\b', 'Svensk Filmindustri, S F'),
   ('Vem skrev romanen Körkarlen, som filmen bygger på?', 'Selma Lagerlöf', r'lagerlof', None),
   ('Ordlek med långt hopp: en annan stad av film har en skylt på en kulle. Vad stod det på skylten från början?', 'Hollywoodland', r'hollywoodland|hollywood land', None)],
  fragetal=[None, None, None]),

 dict(id='lotsjon', plats='Lötsjön', ratt=r'lotsjo|lot sjo',
  steg=[
   (10, 'Kring platsen vi söker öppnade 1912 en golfbana, och ängarna intill har fått behålla sitt golfnamn.',
        'Kring platsen vi söker öppnade nittonhundratolv en golfbana, och ängarna intill har fått behålla sitt golfnamn.'),
   (8, 'När banan var borta blev marken stadsdelspark, planerad och byggd på 1950-talet och 1960-talet.',
        'När banan var borta blev marken stadsdelspark, planerad och byggd på nittonhundrafemtiotalet och nittonhundrasextiotalet.'),
   (6, 'Mitt i vattnet står en fontän. Bad är förbjudet, och fåglarna har företräde.',
        None),
   (4, 'Sedan 2017 är området naturreservat, och promenaden runt är knappt en och en halv kilometer.',
        'Sedan tjugohundrasjutton är området naturreservat, och promenaden runt är knappt en och en halv kilometer.'),
   (2, 'Vi söker en liten fågelsjö i Sundbyberg. Namnet börjar på löt, och slutar på sjön.',
        None)],
  fragor=[
   ('Vad heter grannsjön i Solna, bara några hundra meter österut?', 'Råstasjön', r'rasta', None),
   ('Vilken färg har tunnelbanelinjen som stannar i Duvbo och Hallonbergen?', 'Blå', r'\bbla', None),
   ('Ordlek med långt hopp: golf och fågelsjö. Vad kallas det i golf när man klarar ett hål på ett slag under par?', 'Birdie', r'birdie|birdy', None)],
  fragetal=[None, None, None]),

 dict(id='marabouparken', plats='Marabouparken', ratt=r'marabou|marabu',
  steg=[
   (10, 'Platsen vi söker anlades mellan 1937 och 1955, som rekreation åt de anställda vid en fabrik.',
        'Platsen vi söker anlades mellan nittonhundratrettiosju och nittonhundrafemtiofem, som rekreation åt de anställda vid en fabrik.'),
   (8, 'Trädgårdsarkitekten Sven Hermelin ritade den, och direktören Henning Throne-Holst fyllde den med skulpturer.',
        None),
   (6, 'Fabriken hade startat 1916, som dotterbolag till norska Freia, på mark som hört till Sundbybergs gård.',
        'Fabriken hade startat nittonhundrasexton, som dotterbolag till norska Freia, på mark som hört till Sundbybergs gård.'),
   (4, 'Tillverkningen har sedan länge flyttat till Upplands Väsby, och i dag finns här en konsthall.',
        None),
   (2, 'Vi är i Sundbyberg. Parken heter som chokladen, och chokladen heter som en afrikansk stork.',
        None)],
  fragor=[
   ('Från vilket träds frön görs choklad?', 'Kakaoträdet', r'kakao|cacao', None),
   ('I vilken stad ligger Freias chokladfabrik?', 'Oslo', r'oslo', None),
   ('Ordlek med långt hopp: namnet är en stork. Vad sägs storken komma med?', 'Barn', r'barn|bebis|baby', None)],
  fragetal=[None, None, None]),

]
ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Solnaspåret. Tio resor genom Solna och Sundbyberg, från kanalen i söder genom Hagaparken till Edsviken, och västerut till chokladens stad. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Solnaspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Solnaspåret.'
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

open(sys.argv[1], 'w').write('/* Solnaspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.SOLNA_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
