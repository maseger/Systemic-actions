# Sigtunaspåret: allt innehåll på ett ställe. Skriver assets/sigtunasparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='storagatan', plats='Stora gatan', ratt=r'stora? ?gata',
  steg=[
   (10, 'Det vi söker har haft samma sträckning i över tusen år. Från början var det bara drygt två meter brett och belagt med trästockar.', None),
   (8, 'Originalet ligger kvar under oss, på sina ställen tre meter ner i kulturlagren.', None),
   (6, 'Tomterna ligger som revben på båda sidor, i en stadsplan som är densamma som på vikingatiden.', None),
   (4, 'Här ligger Tant Bruns kaffestuga och Lundströmska gården, bland trähus från 1700- och 1800-talen. Vi är i Sigtuna.',
       'Här ligger Tant Bruns kaffestuga och Lundströmska gården, bland trähus från sjuttonhundra- och artonhundratalen. Vi är i Sigtuna.'),
   (2, 'Den kallas Sveriges äldsta gata. Namnet säger bara att den är stor.', None)],
  fragor=[
   ('Vilken kung räknas som Sigtunas grundare, omkring år 980?', 'Erik Segersäll', r'segersall|seger sall', None),
   ('Kaffestugan har sitt namn från Elsa Beskows böcker om tre tanter. Tant Brun är en. Vad heter de två andra?', 'Tant Grön och Tant Gredelin', r'gron.*gredelin|gredelin.*gron', None),
   ('Ordlek med långt hopp: Stora gatan blir Main Street på engelska. Vilket band gav 1972 ut albumet Exile on Main St.?', 'The Rolling Stones', r'stones', None)],
  fragetal=['Vilken kung räknas som Sigtunas grundare, omkring år niohundraåttio?', None,
            'Ordlek med långt hopp: Stora gatan blir Main Street på engelska. Vilket band gav nittonhundrasjuttiotvå ut albumet Exile on Main Street?']),

 dict(id='mariakyrkan', plats='Mariakyrkan', ratt=r'maria',
  steg=[
   (10, 'Byggnaden vi söker restes av tiggarbröder, som slog sig ner i staden på 1230-talet.',
        'Byggnaden vi söker restes av tiggarbröder, som slog sig ner i staden på tolvhundratrettiotalet.'),
   (8, 'Den invigdes 1247. För första gången i Mälardalen byggde man i tegel, som brändes i ugnar strax norr om bygget.',
       'Den invigdes tolvhundrafyrtiosju. För första gången i Mälardalen byggde man i tegel, som brändes i ugnar strax norr om bygget.'),
   (6, 'Här begravdes ärkebiskop Jarler 1255. Vid reformationen revs klostret, men kyrkan fick stå kvar.',
       'Här begravdes ärkebiskop Jarler tolvhundrafemtiofem. Vid reformationen revs klostret, men kyrkan fick stå kvar.'),
   (4, 'Den är Sigtunas äldsta byggnad som fortfarande används, och har tre kyrkoruiner till grannar.', None),
   (2, 'Kyrkan bär namn efter Jesu mor.', None)],
  fragor=[
   ('Vilken orden tillhörde bröderna som byggde kyrkan? De kallades också svartbröder.', 'Dominikanorden', r'dominikan', None),
   ('Tegel bränns av ett råmaterial som grävs ur marken. Vilket?', 'Lera', r'\bler', None),
   ('Ordlek med långt hopp: i vilken musikal sjunger Tony om en flicka han just har mött, som heter Maria?', 'West Side Story', r'west ?side', None)]),

 dict(id='olof', plats='S:t Olofs kyrkoruin', platstal='Sankt Olofs kyrkoruin', ratt=r'ol[ao][fv]',
  steg=[
   (10, 'Vi söker en byggnad utan tak. Den restes i gråsten under första hälften av 1100-talet.',
        'Vi söker en byggnad utan tak. Den restes i gråsten under första hälften av elvahundratalet.'),
   (8, 'I början av 2000-talet hittade arkeologer murar efter en ännu äldre stenkyrka under den.',
       'I början av tjugohundratalet hittade arkeologer murar efter en ännu äldre stenkyrka under den.'),
   (6, 'En liten utbyggnad på södra sidan var ett brunnshus, kanske med en helig källa.', None),
   (4, 'Ruinen står i Sigtuna, ett stenkast från stadens tegelkyrka.', None),
   (2, 'Den bär namn efter Norges helgonkung.', None)],
  fragor=[
   ('I vilket slag stupade Olav den helige, år 1030?', 'Stiklestad', r'stiklestad|stikklestad', None),
   ('Vad kallas den rundbågiga byggnadsstil som rådde i Europa på 1100-talet, före gotiken?', 'Romansk stil', r'roman', None),
   ('Ordlek med långt hopp: en Olof utan tak, mitt i vintern. I vilken Disneyfilm längtar snögubben Olaf efter sommaren?', 'Frost (Frozen)', r'frost|frozen', 'Frost')],
  fragetal=['I vilket slag stupade Olav den helige, år ettusentrettio?',
            'Vad kallas den rundbågiga byggnadsstil som rådde i Europa på elvahundratalet, före gotiken?', None]),

 dict(id='radhuset', plats='Sigtuna rådhus', ratt=r'radhus',
  steg=[
   (10, 'Huset vi söker ritades av borgmästaren själv. Stadens invånare bidrog med timmer och pengar.', None),
   (8, 'Bygget började 1740, på samma plats som föregångaren. Tornet flyttades över från det gamla huset.',
       'Bygget började sjuttonhundrafyrtio, på samma plats som föregångaren. Tornet flyttades över från det gamla huset.'),
   (6, 'Invigningen hölls på pingstafton 1744. Under samma tak rymdes både rådssal och häkte.',
       'Invigningen hölls på pingstafton sjuttonhundrafyrtiofyra. Under samma tak rymdes både rådssal och häkte.'),
   (4, 'I dag hör huset till Sigtuna museum och är en omtyckt vigsellokal. Det står vid Stora torget.', None),
   (2, 'Det sägs vara Sveriges minsta i sitt slag. Namnet börjar på råd och slutar på hus.', None)],
  fragor=[
   ('Stockholms stadshus är betydligt större. Vilken arkitekt ritade det?', 'Ragnar Östberg', r'ostberg', None),
   ('Pingst firas en viss dag efter påsk. Vilken dag i ordningen, räknat från påskdagen?', 'Den femtionde', r'\b(50|49)\b|femtio|fyrtionio', None),
   ('Ordlek med långt hopp: i rådhuset gavs goda råd. Vilken liten grön Jedimästare ger sina råd med bakvänd ordföljd?', 'Yoda', r'yoda', None)]),

 dict(id='stiftelsen', plats='Sigtunastiftelsen', ratt=r'stiftelse',
  steg=[
   (10, 'Platsen vi söker tänktes som en blandning av italienskt kloster och svensk borg. Grundaren och arkitekten såg kullen första gången en snörik vinterdag 1915.',
        'Platsen vi söker tänktes som en blandning av italienskt kloster och svensk borg. Grundaren och arkitekten såg kullen första gången en snörik vinterdag nittonhundrafemton.'),
   (8, 'Verksamheten började 1917 med en folkhögskola. Lika gammalt är husets arkiv med tidningsklipp.',
       'Verksamheten började nittonhundrasjutton med en folkhögskola. Lika gammalt är husets arkiv med tidningsklipp.'),
   (6, 'Grundaren var lekman, men vigdes 1942 till Stockholms första biskop. Han blev 101 år gammal.',
       'Grundaren var lekman, men vigdes nittonhundrafyrtiotvå till Stockholms första biskop. Han blev hundraett år gammal.'),
   (4, 'Här finns gästhem och bibliotek, och hit kommer man för samtal mellan kultur, vetenskap och tro. Platsen ligger på en höjd i Sigtuna stad.', None),
   (2, 'Namnet består av stadens namn och ordet stiftelsen.', None)],
  fragor=[
   ('Stockholms stift bildades 1942. Vilken kyrka är stiftets domkyrka?', 'Storkyrkan', r'storkyrka|nikolai', None),
   ('Folkhögskolan är en nordisk uppfinning. I vilket land öppnade den första, år 1844?', 'Danmark', r'danmark', None),
   ('Ordlek med långt hopp: Stiftelsen är också ett svenskt rockband. Vad heter sångaren Robert Petterssons andra, äldre band?', 'Takida', r'takida', None)],
  fragetal=['Stockholms stift bildades nittonhundrafyrtiotvå. Vilken kyrka är stiftets domkyrka?',
            'Folkhögskolan är en nordisk uppfinning. I vilket land öppnade den första, år artonhundrafyrtiofyra?', None]),

 dict(id='wenngarn', plats='Wenngarns slott', ratt=r'[vw]en+garn',
  steg=[
   (10, 'Godset vi söker nämns i ett av Sveriges äldsta bevarade brev, från 1160-talet. Brevet handlar om en arvstvist.',
        'Godset vi söker nämns i ett av Sveriges äldsta bevarade brev, från elvahundrasextiotalet. Brevet handlar om en arvstvist.'),
   (8, 'På 1500-talet blev det kronogods. År 1653 köptes det av en greve, en av stormaktstidens mäktigaste män.',
       'På femtonhundratalet blev det kronogods. År sextonhundrafemtiotre köptes det av en greve, en av stormaktstidens mäktigaste män.'),
   (6, 'Han lät bygga om huset till barockslott och anlägga en park. Här dog han 1686.',
       'Han lät bygga om huset till barockslott och anlägga en park. Här dog han sextonhundraåttiosex.'),
   (4, 'Från 1916 till 1997 var slottet anstalt för alkoholister. I dag har ett helt bysamhälle vuxit upp runt det, norr om Sigtuna stad.',
       'Från nittonhundrasexton till nittonhundranittiosju var slottet anstalt för alkoholister. I dag har ett helt bysamhälle vuxit upp runt det, norr om Sigtuna stad.'),
   (2, 'Namnet låter som en vän med dubbel-v, och slutar på garn.', None)],
  fragor=[
   ('Vad hette greven som köpte godset 1653? Han satte också sin prägel på Läckö slott.', 'Magnus Gabriel De la Gardie', r'gardie', None),
   ('Vilket år avskaffades motboken i Sverige?', '1955', r'1955|femtiofem|\b55\b', 'nittonhundrafemtiofem'),
   ('Ordlek med långt hopp: garn är tråd. Vem gav Theseus en tråd, så att han hittade ut ur labyrinten?', 'Ariadne', r'ariadne', None)],
  fragetal=['Vad hette greven som köpte godset sextonhundrafemtiotre? Han satte också sin prägel på Läckö slott.', None, None]),

 dict(id='steninge', plats='Steninge slott', ratt=r'steninge',
  steg=[
   (10, 'Slottet vi söker stod färdigt 1705 och räknas som ett av sin arkitekts främsta verk. Han ritade också Stockholms slott.',
        'Slottet vi söker stod färdigt sjuttonhundrafem och räknas som ett av sin arkitekts främsta verk. Han ritade också Stockholms slott.'),
   (8, 'Förebilden var ett slott utanför Paris. Byggherren, en greve, gav bort alltihop i bröllopsgåva till sin brud 1706.',
       'Förebilden var ett slott utanför Paris. Byggherren, en greve, gav bort alltihop i bröllopsgåva till sin brud sjuttonhundrasex.'),
   (6, 'Senare ägdes det av en släkt vars mest kände medlem slogs ihjäl av en folkmassa i Stockholm 1810. Hans minnesmärke står i parken.',
       'Senare ägdes det av en släkt vars mest kände medlem slogs ihjäl av en folkmassa i Stockholm artonhundratio. Hans minnesmärke står i parken.'),
   (4, 'Väster om slottet står en stor ladugård av sten från 1873. Vi är vid en vik av Mälaren, utanför Märsta.',
       'Väster om slottet står en stor ladugård av sten från artonhundrasjuttiotre. Vi är vid en vik av Mälaren, utanför Märsta.'),
   (2, 'Namnet börjar på sten och slutar på inge.', None)],
  fragor=[
   ('Vilken arkitekt ritade både det här slottet och Stockholms slott?', 'Nicodemus Tessin den yngre', r'tessin', None),
   ('Mannen som dödades 1810 hette Axel von Fersen. Vilken fransk drottning stod han nära?', 'Marie-Antoinette', r'antoinet|antoanet', None),
   ('Ordlek med långt hopp: en sten till. Vilken sten gjorde det möjligt att tyda de egyptiska hieroglyferna?', 'Rosettastenen', r'rosett', None)],
  fragetal=[None, 'Mannen som dödades artonhundratio hette Axel von Fersen. Vilken fransk drottning stod han nära?', None]),

 dict(id='rosersberg', plats='Rosersbergs slott', ratt=r'rosers ?berg',
  steg=[
   (10, 'Slottet vi söker byggdes på 1630-talet åt en riksskattmästare, som gav det namn efter sin mors släkt.',
        'Slottet vi söker byggdes på sextonhundratrettiotalet åt en riksskattmästare, som gav det namn efter sin mors släkt.'),
   (8, 'År 1762 blev det kungligt, när staten gav det till en ung hertig som senare blev kung Karl XIII.',
       'År sjuttonhundrasextiotvå blev det kungligt, när staten gav det till en ung hertig som senare blev kung Karl den trettonde.'),
   (6, 'Den förste Bernadotte och hans drottning Desideria tillbringade somrarna här. Rummen står kvar nästan som de lämnade dem.', None),
   (4, 'Efter drottningens död 1860 tog armén över, och en skjutskola flyttade in. Slottet ligger vid Mälaren, söder om Märsta.',
       'Efter drottningens död artonhundrasextio tog armén över, och en skjutskola flyttade in. Slottet ligger vid Mälaren, söder om Märsta.'),
   (2, 'Mors släkt hette Tre Rosor. Namnet börjar på Rosers och slutar på berg.', None)],
  fragor=[
   ('Vad arbetade Jean Baptiste Bernadotte som, innan han valdes till svensk tronföljare?', 'Militär: han var marskalk av Frankrike', r'marskalk|general|militar|soldat|officer', 'Militär. Han var marskalk av Frankrike'),
   ('Desideria hade som ung varit förlovad med en man som blev kejsare. Vem?', 'Napoleon', r'napoleon', None),
   ('Ordlek med långt hopp: rosor och krut. I vilket band spelar gitarristen Slash och sångaren Axl Rose?', "Guns N' Roses", r'guns', 'Guns and Roses')]),

 dict(id='skanelaholm', plats='Skånelaholms slott', ratt=r'skanela ?holm',
  steg=[
   (10, 'Gården vi söker nämns första gången 1276, när kung Magnus Ladulås sålde den till ett nunnekloster.',
        'Gården vi söker nämns första gången tolvhundrasjuttiosex, när kung Magnus Ladulås sålde den till ett nunnekloster.'),
   (8, 'Slottet byggdes 1639 till 1643 åt en hovrättspresident, i tysk-holländsk renässansstil.',
       'Slottet byggdes sextonhundratrettionio till sextonhundrafyrtiotre åt en hovrättspresident, i tysk-holländsk renässansstil.'),
   (6, 'År 1742 köptes det av en invandrad irländare, och hans släkt blev kvar till 1918.',
       'År sjuttonhundrafyrtiotvå köptes det av en invandrad irländare, och hans släkt blev kvar till nittonhundraarton.'),
   (4, 'De sista privata ägarna skänkte det 1962 till Vitterhetsakademien, med möbler, konst och en stor samling allmogekonst. Slottet ligger vid sjön Fysingen.',
       'De sista privata ägarna skänkte det nittonhundrasextiotvå till Vitterhetsakademien, med möbler, konst och en stor samling allmogekonst. Slottet ligger vid sjön Fysingen.'),
   (2, 'Namnet börjar som landskapet längst i söder, följt av ett la, och slutar på holms slott.', None)],
  fragor=[
   ('Vad heter Irlands huvudstad?', 'Dublin', r'dublin', None),
   ('Vitterhetsakademien grundades 1753 av en drottning, mor till Gustav III. Vad hette hon?', 'Lovisa Ulrika', r'lovisa|ulrika', None),
   ('Ordlek med långt hopp: mitt i namnet står ett la. I vilken film från 2016 dansar Emma Stone och Ryan Gosling genom Los Angeles?', 'La La Land', r'la ?la', None)],
  fragetal=[None, 'Vitterhetsakademien grundades sjuttonhundrafemtiotre av en drottning, mor till Gustav den tredje. Vad hette hon?',
            'Ordlek med långt hopp: mitt i namnet står ett la. I vilken film från tjugohundrasexton dansar Emma Stone och Ryan Gosling genom Los Angeles?']),

 dict(id='arlanda', plats='Arlanda', ratt=r'arlanda',
  steg=[
   (10, 'Platsen vi söker beslutades av riksdagen 1946. Bygget började 1952 vid en sjö, men den första betongbanan blev så ojämn att den knappt användes.',
        'Platsen vi söker beslutades av riksdagen nittonhundrafyrtiosex. Bygget började nittonhundrafemtiotvå vid en sjö, men den första betongbanan blev så ojämn att den knappt användes.'),
   (8, 'Namnet bygger på ett urgammalt namn på häradet, och passar bra ihop med det man gör här.', None),
   (6, 'År 1960 lyfte det första jetplanet härifrån mot New York. Kungen invigde anläggningen den 1 april 1962.',
       'År nittonhundrasextio lyfte det första jetplanet härifrån mot New York. Kungen invigde anläggningen den första april nittonhundrasextiotvå.'),
   (4, 'Sjön intill heter Halmsjön. Snabbtåget härifrån når Stockholms central på omkring tjugo minuter.', None),
   (2, 'Det är Sveriges största flygplats.', None)],
  fragor=[
   ('Vilken flygplats, invigd 1936, var Stockholms huvudflygplats dessförinnan?', 'Bromma', r'bromma', None),
   ('Vilken kod med tre bokstäver står på bagagelappen när man flyger hit?', 'ARN', r'\barn\b|\ba r n\b', 'A R N'),
   ('Ordlek med långt hopp: ar är också ett ytmått. Hur många kvadratmeter är ett ar?', '100 kvadratmeter', r'\b100\b|hundra', 'hundra kvadratmeter')],
  fragetal=['Vilken flygplats, invigd nittonhundratrettiosex, var Stockholms huvudflygplats dessförinnan?', None, None]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Sigtunaspåret. Tio resor genom Sigtuna, från Stora gatan och slotten vid Mälaren till Arlanda. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Sigtunaspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Sigtunaspåret.'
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

open(sys.argv[1], 'w').write('/* Sigtunaspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.SIGTUNA_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
