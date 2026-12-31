# Norrmalmsspåret: allt innehåll på ett ställe. Skriver assets/norrmalmssparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='afchapman', plats='af Chapman', ratt=r'chapman|chapmann|chapmen',
  steg=[
   (10, 'Fartyget vi söker byggdes 1888 i Whitehaven i England, och hette först Dunboyne.',
        'Fartyget vi söker byggdes artonhundraåttioåtta i Whitehaven i England, och hette först Dunboyne.'),
   (8, 'Hon köptes till Sverige 1915, och fick då namnet G.D. Kennedy.',
        'Hon köptes till Sverige nittonhundrafemton, och fick då namnet G D Kennedy.'),
   (6, 'År 1923 tog flottan över henne som skolskepp, och gav henne namn efter en skeppsbyggare från 1700-talet.',
        'År nittonhundratjugotre tog flottan över henne som skolskepp, och gav henne namn efter en skeppsbyggare från sjuttonhundratalet.'),
   (4, 'Sedan 1949 är hon vandrarhem, och ligger förtöjd vid Skeppsholmen mitt i staden.',
        'Sedan nittonhundrafyrtionio är hon vandrarhem, och ligger förtöjd vid Skeppsholmen mitt i staden.'),
   (2, 'Vi söker en vit fullriggare. Namnet börjar på adelsordet af, och fortsätter som sångerskan Tracy heter i efternamn.',
        None)],
  fragor=[
   ('Hur många master har en fullriggare som minst?', 'Tre', r'\btre\b|\b3\b', None),
   ('Vilket museum för nutida konst ligger på Skeppsholmen?', 'Moderna museet', r'moderna', None),
   ('Ordlek med långt hopp: sångerskan Tracy slog igenom 1988 med en låt om ett fordon. Vilket slags fordon?', 'En bil (Fast Car)', r'\bbil|\bcar\b', 'En bil. Låten heter Fast Car')],
  fragetal=[None, None, 'Ordlek med långt hopp: sångerskan Tracy slog igenom nittonhundraåttioåtta med en låt om ett fordon. Vilket slags fordon?']),

 dict(id='nationalmuseum', plats='Nationalmuseum', ratt=r'nationalmuse|national muse',
  steg=[
   (10, 'Huset vi söker ritades av en tysk arkitekt, Friedrich August Stüler, med norditaliensk renässans som förebild.',
        None),
   (8, 'Det invigdes 1866. Samlingarna hade dessförinnan förvarats i en flygel på slottet.',
        'Det invigdes artonhundrasextiosex. Samlingarna hade dessförinnan förvarats i en flygel på slottet.'),
   (6, 'Strax före jul år 2000 stal beväpnade rånare tre målningar här, och flydde med båt.',
        'Strax före jul år tjugohundra stal beväpnade rånare tre målningar här, och flydde med båt.'),
   (4, 'Efter fem års renovering öppnade huset igen i oktober 2018. Här hänger Rembrandt, Renoir och Zorn.',
        'Efter fem års renovering öppnade huset igen i oktober tjugohundraarton. Här hänger Rembrandt, Renoir och Zorn.'),
   (2, 'Vi är på Blasieholmens udde. Det vi söker är hela nationens museum för konst och formgivning.',
        None)],
  fragor=[
   ('Vilken konstnär målade Midvinterblot, som hänger i trapphallen?', 'Carl Larsson', r'larsson', None),
   ('I vilket land föddes Rembrandt?', 'Nederländerna', r'nederland|holland', None),
   ('Ordlek med långt hopp: nation heter nation också på engelska. Vilket band gjorde låten Seven Nation Army?', 'The White Stripes', r'stripes', None)],
  fragetal=[None, None, None]),

 dict(id='kungstradgarden', plats='Kungsträdgården', ratt=r'kungstradgard|kungsan|kungs tradgard',
  steg=[
   (10, 'Platsen vi söker nämns 1430 som kålgård åt slottet, och blev på 1600-talet en inhägnad lustpark för hovet.',
        'Platsen vi söker nämns fjortonhundratrettio som kålgård åt slottet, och blev på sextonhundratalet en inhägnad lustpark för hovet.'),
   (8, 'Här låg palatset Makalös, som brann 1825.',
        'Här låg palatset Makalös, som brann artonhundratjugofem.'),
   (6, 'En staty av Karl XIII restes här 1821, och sedan 1868 pekar Karl XII österut.',
        'En staty av Karl den trettonde restes här artonhundratjugoett, och sedan artonhundrasextioåtta pekar Karl den tolfte österut.'),
   (4, 'I maj 1971 klättrade demonstranter upp i träden här, för att hindra att de fälldes för tunnelbanan.',
        'I maj nittonhundrasjuttioett klättrade demonstranter upp i träden här, för att hindra att de fälldes för tunnelbanan.'),
   (2, 'Vi är i city, mellan Operan och varuhuset NK. Namnet säger att trädgården är kungens.',
        'Vi är i city, mellan Operan och varuhuset N K. Namnet säger att trädgården är kungens.')],
  fragor=[
   ('Vilket slags träd var det som räddades 1971?', 'Almar', r'\balm', None),
   ('Varje vår blommar ett sextiotal körsbärsträd här. Från vilket land kommer seden att fira blomningen?', 'Japan', r'japan', None),
   ('Ordlek med långt hopp: kung och trädgård. Vilken kung sägs ha låtit bygga Babylons hängande trädgårdar?', 'Nebukadnessar', r'nebu', None)],
  fragetal=['Vilket slags träd var det som räddades nittonhundrasjuttioett?', None, None]),

 dict(id='sergelstorg', plats='Sergels torg', ratt=r'sergel|plattan',
  steg=[
   (10, 'Platsen vi söker kom till när hela kvarter revs, och stod färdig 1967.',
        'Platsen vi söker kom till när hela kvarter revs, och stod färdig nittonhundrasextiosju.'),
   (8, 'Fontänen har formen av en superellips, en kurva som dansken Piet Hein tog fram.',
        None),
   (6, 'Ur fontänen reser sig sedan 1974 en trettiosju meter hög pelare av glas och stål.',
        'Ur fontänen reser sig sedan nittonhundrasjuttiofyra en trettiosju meter hög pelare av glas och stål.'),
   (4, 'Det nedsänkta golvet har ett mönster av trianglar, och intill ligger Kulturhuset.',
        None),
   (2, 'Vi är mitt i Stockholms city. Torget har namn efter en skulptör från 1700-talet, samma namn som gågatan med de fem höghusen.',
        'Vi är mitt i Stockholms city. Torget har namn efter en skulptör från sjuttonhundratalet, samma namn som gågatan med de fem höghusen.')],
  fragor=[
   ('Vilken arkitekt ritade Kulturhuset?', 'Peter Celsing', r'celsing', None),
   ('Skulptören som gett torget dess namn gjorde statyn av en kung vid Skeppsbron. Vilken kung?', 'Gustav III', r'gustav iii|gustav 3|gustav den tredje|gustaf iii', 'Gustav den tredje'),
   ('Ordlek med långt hopp: från superellips till Superman. Vilken planet kom han ifrån?', 'Krypton', r'krypton', None)],
  fragetal=[None, None, None]),

 dict(id='adolffredrik', plats='Adolf Fredriks kyrka', ratt=r'adolf fredri|adolffredri',
  steg=[
   (10, 'På platsen vi söker stod från 1674 ett litet träkapell, helgat åt Sankt Olof.',
        'På platsen vi söker stod från sextonhundrasjuttiofyra ett litet träkapell, helgat åt Sankt Olof.'),
   (8, 'Den nuvarande byggnaden invigdes i november 1774.',
        'Den nuvarande byggnaden invigdes i november sjuttonhundrasjuttiofyra.'),
   (6, 'Filosofen René Descartes, som dog i Stockholm 1650, begravdes först här. Kvarlevorna fördes senare till Frankrike, men ett minnesmärke finns kvar.',
        'Filosofen René Descartes, som dog i Stockholm sextonhundrafemtio, begravdes först här. Kvarlevorna fördes senare till Frankrike, men ett minnesmärke finns kvar.'),
   (4, 'På kyrkogården vilar Olof Palme, ett kvarter från platsen där han sköts 1986.',
        'På kyrkogården vilar Olof Palme, ett kvarter från platsen där han sköts nittonhundraåttiosex.'),
   (2, 'Vi är vid Sveavägen. Kyrkan har namn efter en svensk kung på 1700-talet med dubbelnamn: först Adolf, sedan ett namn som börjar på fred.',
        'Vi är vid Sveavägen. Kyrkan har namn efter en svensk kung på sjuttonhundratalet med dubbelnamn: först Adolf, sedan ett namn som börjar på fred.')],
  fragor=[
   ('Vilken drottning hade bjudit Descartes till Stockholm?', 'Kristina', r'kristina|christina', None),
   ('Hur lyder Descartes mest kända sats, på svenska eller latin?', 'Jag tänker, alltså finns jag (Cogito, ergo sum)', r'tanker|cogito|finns', 'Jag tänker, alltså finns jag. På latin: cogito, ergo sum'),
   ('Ordlek med långt hopp, eller snarare en lång måltid: kungen bakom namnet sägs ha ätit ihjäl sig 1771. Vilket bakverk avslutade måltiden?', 'Semlor (hetvägg)', r'seml|hetvagg|fastlagsbull|fettisdagsbull', 'Semlor, serverade som hetvägg')],
  fragetal=[None, None, 'Ordlek med långt hopp, eller snarare en lång måltid: kungen bakom namnet sägs ha ätit ihjäl sig sjuttonhundrasjuttioett. Vilket bakverk avslutade måltiden?']),

 dict(id='observatoriet', plats='Observatorielunden', ratt=r'observatori',
  steg=[
   (10, 'På kullen vi söker står ett hus som byggdes mellan 1748 och 1753 åt Vetenskapsakademien, ritat av Carl Hårleman.',
        'På kullen vi söker står ett hus som byggdes mellan sjuttonhundrafyrtioåtta och sjuttonhundrafemtiotre åt Vetenskapsakademien, ritat av Carl Hårleman.'),
   (8, 'Här har vädret antecknats varje dag sedan 1750-talet.',
        'Här har vädret antecknats varje dag sedan sjuttonhundrafemtiotalet.'),
   (6, 'Verksamheten i huset flyttade 1931 till en ny anläggning i Saltsjöbaden.',
        'Verksamheten i huset flyttade nittonhundratrettioett till en ny anläggning i Saltsjöbaden.'),
   (4, 'Nedanför kullen ligger Handelshögskolan, och på sluttningen mot Sveavägen en spegeldamm.',
        None),
   (2, 'Vi är i Vasastan. Parken heter som huset på toppen, där man studerade stjärnhimlen, och slutar på lunden.',
        None)],
  fragor=[
   ('Vilken svensk astronom har gett namn åt temperaturskalan med hundra grader?', 'Anders Celsius', r'celsius', None),
   ('Vilken planet upptäcktes 1781 av William Herschel?', 'Uranus', r'uranus', None),
   ('Ordlek med långt hopp: från stjärnskådning till Stjärnornas krig. Vad heter Luke Skywalkers far?', 'Darth Vader (Anakin Skywalker)', r'vader|anakin', 'Darth Vader, eller Anakin Skywalker')],
  fragetal=[None, 'Vilken planet upptäcktes sjuttonhundraåttioett av William Herschel?', None]),

 dict(id='stadsbiblioteket', plats='Stadsbiblioteket', ratt=r'stadsbibliotek|stads bibliotek|asplundhus',
  steg=[
   (10, 'Byggnaden vi söker invigdes den trettioförsta mars 1928. Arkitekten hade rest till USA för att se hur sådana hus sköttes där.',
        'Byggnaden vi söker invigdes den trettioförsta mars nittonhundratjugoåtta. Arkitekten hade rest till U S A för att se hur sådana hus sköttes där.'),
   (8, 'Arkitekten hette Gunnar Asplund, och formen är en hög cylinder som reser sig ur en nästan kvadratisk bas.',
        None),
   (6, 'Det var det första i landet där besökarna själva fick gå fram till hyllorna.',
        None),
   (4, 'I rotundan står tiotusentals band i tre våningar runt väggarna. Huset ligger intill Odenplan.',
        None),
   (2, 'Det vi söker är stadens eget hus för boklån. Namnet börjar på stads.',
        None)],
  fragor=[
   ('Asplund ritade tillsammans med Sigurd Lewerentz en begravningsplats som är världsarv. Vilken?', 'Skogskyrkogården', r'skogskyrkogard', None),
   ('Vad heter det decimalsystem för bibliotek som en amerikan skapade på 1870-talet?', 'Dewey', r'dewey', None),
   ('Ordlek med långt hopp: ordet bibliotek kommer av grekiskans ord för bok. Vilken bok, med nästan samma namn, är världens mest spridda?', 'Bibeln', r'bibel|bible', None)],
  fragetal=[None, 'Vad heter det decimalsystem för bibliotek som en amerikan skapade på artonhundrasjuttiotalet?', None]),

 dict(id='rorstrand', plats='Rörstrand', ratt=r'rorstrand|ror strand',
  steg=[
   (10, 'På platsen vi söker låg ett slott, och 1726 skrevs kontraktet om en fabrik här, landets första i sitt slag.',
        'På platsen vi söker låg ett slott, och sjuttonhundratjugosex skrevs kontraktet om en fabrik här, landets första i sitt slag.'),
   (8, 'På 1870-talet grundade företaget en dotterfabrik i Helsingfors, som fick namnet Arabia.',
        'På artonhundrasjuttiotalet grundade företaget en dotterfabrik i Helsingfors, som fick namnet Arabia.'),
   (6, 'Fabriken här lades ned och revs 1926, och tillverkningen flyttade från staden.',
        'Fabriken här lades ned och revs nittonhundratjugosex, och tillverkningen flyttade från staden.'),
   (4, 'På tomten byggdes hyreshus, kvarter som i dag kallas Birkastan.',
        None),
   (2, 'Vi är vid Sankt Eriksplan. En restauranggata här bär namnet, som också står under många tallrikar. Det börjar på rör, och slutar på strand.',
        None)],
  fragor=[
   ('Vilken tysk stad fick Europas första porslinsfabrik, år 1710?', 'Meissen', r'meis', None),
   ('Till vilken stad vid Vänern flyttade tillverkningen på 1930-talet?', 'Lidköping', r'lidkoping', None),
   ('Ordlek med långt hopp: den som arbetar med rör är rörmokare. Vilken rörmokare med röd keps hoppar sedan 1980-talet runt i tevespel?', 'Mario', r'mario', None)],
  fragetal=['Vilken tysk stad fick Europas första porslinsfabrik, år sjuttonhundratio?', 'Till vilken stad vid Vänern flyttade tillverkningen på nittonhundratrettiotalet?', 'Ordlek med långt hopp: den som arbetar med rör är rörmokare. Vilken rörmokare med röd keps hoppar sedan nittonhundraåttiotalet runt i tevespel?']),

 dict(id='ralambshov', plats='Rålambshovsparken', ratt=r'ralambshov|ralis|ralambs',
  steg=[
   (10, 'Platsen vi söker har namn efter en friherre, som hyrde en gård här från 1706. Efter tio år blev han vräkt.',
        'Platsen vi söker har namn efter en friherre, som hyrde en gård här från sjuttonhundrasex. Efter tio år blev han vräkt.'),
   (8, 'Parken anlades 1936, ritad av Erik Glemme, och var en av stadens första i funktionalistisk stil.',
        'Parken anlades nittonhundratrettiosex, ritad av Erik Glemme, och var en av stadens första i funktionalistisk stil.'),
   (6, 'Till stadens sjuhundraårsjubileum 1953 byggdes här en amfiteater för femtusen åskådare.',
        'Till stadens sjuhundraårsjubileum nittonhundrafemtiotre byggdes här en amfiteater för femtusen åskådare.'),
   (4, 'Västerbron tar avstamp här, under den ligger en skatepark, och om sommaren är gräset fullt av filtar och kubbspel.',
        None),
   (2, 'Vi är på Kungsholmen vid Riddarfjärden. Namnet börjar på motsatsen till kokt, fortsätter med ett ungt får, och slutar på hovsparken.',
        None)],
  fragor=[
   ('Över vilken ö går Västerbron på sin väg mot Södermalm?', 'Långholmen', r'langholm', None),
   ('Vilken morgontidning har sitt höghus alldeles intill parken?', 'Dagens Nyheter', r'dagens nyheter|\bdn\b', None),
   ('Ordlek med långt hopp: rå, och lamm. Vad kallas rätten av rått, finhackat nötkött med äggula?', 'Råbiff (biff tartar)', r'rabiff|tartar', 'Råbiff, eller biff tartar')],
  fragetal=[None, None, None]),

 dict(id='stadshuset', plats='Stadshuset', ratt=r'\bstadshus|stads hus',
  steg=[
   (10, 'På tomten vi söker låg en ångkvarn som hette Eldkvarn, och som gjorde skäl för namnet när den brann 1878.',
        'På tomten vi söker låg en ångkvarn som hette Eldkvarn, och som gjorde skäl för namnet när den brann artonhundrasjuttioåtta.'),
   (8, 'Ragnar Östberg ritade huset, som murades av nästan åtta miljoner tegelstenar och invigdes på midsommarafton 1923.',
        'Ragnar Östberg ritade huset, som murades av nästan åtta miljoner tegelstenar och invigdes på midsommarafton nittonhundratjugotre.'),
   (6, 'Den största salen skulle enligt ritningarna bli blå. Det blev den aldrig, men namnet blev kvar.',
        None),
   (4, 'I en annan sal glittrar arton miljoner mosaikbitar, och varje december äter nobelpristagarna middag i huset.',
        None),
   (2, 'Vi är på Kungsholmens östra spets, under ett torn med tre kronor. Det vi söker är huset där staden styrs.',
        None)],
  fragor=[
   ('Vilket av nobelprisen delas inte ut i Stockholm?', 'Fredspriset', r'fred', None),
   ('Hur högt är tornet, på tio meter när?', '106 meter', r'\b(9[6-9]|10\d|11[0-6])\b|hundrasex', 'Hundrasex meter'),
   ('Ordlek med långt hopp: blått som aldrig blev av. Vilken målare hade en blå period i början av 1900-talet?', 'Pablo Picasso', r'picasso', None)],
  fragetal=[None, None, 'Ordlek med långt hopp: blått som aldrig blev av. Vilken målare hade en blå period i början av nittonhundratalet?']),

]
ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Norrmalmsspåret. Tio resor genom Stockholms norra innerstad, från holmarna i Saltsjön genom city, upp i Vasastan och Birkastan och ut på Kungsholmen. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Norrmalmsspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Norrmalmsspåret.'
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

open(sys.argv[1], 'w').write('/* Norrmalmsspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.NORRMALM_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
