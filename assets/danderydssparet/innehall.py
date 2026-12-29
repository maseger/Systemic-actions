# Danderydsspåret: allt innehåll på ett ställe. Skriver assets/danderydssparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='stocksundet', plats='Stocksundet', ratt=r'stocksund|stock sund',
  steg=[
   (10, 'Vattnet vi söker är ungefär två kilometer långt, och bara nittio meter brett där det är som smalast.', None),
   (8, 'Redan på 1400-talet korsade landsvägen mellan Roslagen och Stockholm vattnet här.',
       'Redan på fjortonhundratalet korsade landsvägen mellan Roslagen och Stockholm vattnet här.'),
   (6, 'Det förbinder Edsviken med Lilla Värtan. På andra sidan ligger Bergshamra i Solna.', None),
   (4, 'I dag går motorväg, tunnelbana och smalspårig järnväg över det, på var sin bro.', None),
   (2, 'Namnet sägs komma av stockar som lades i vattnet för att stoppa fientliga skepp. Det slutar på sundet.', None)],
  fragor=[
   ('Vilken europaväg går över motorvägsbron?', 'E18', r'e ?18|\b18\b', 'E arton'),
   ('Hur bred är spårvidden på Roslagsbanan: 891, 1 067 eller 1 435 millimeter?', '891 millimeter', r'891', 'Åttahundranittioen millimeter'),
   ('Ordlek med långt hopp: stock betyder aktie på engelska. På vilken gata i New York ligger börsen?', 'Wall Street', r'wall ?st', None)],
  fragetal=[None, 'Hur bred är spårvidden på Roslagsbanan: åttahundranittioen, ettusen sextiosju eller ettusen fyrahundratrettiofem millimeter?', None]),

 dict(id='tornet', plats='Cedergrenska tornet', ratt=r'cedergren|ceder gren',
  steg=[
   (10, 'Bygget vi söker påbörjades 1896 av en jägmästare, som aldrig fick se det färdigt.',
        'Bygget vi söker påbörjades artonhundranittiosex av en jägmästare, som aldrig fick se det färdigt.'),
   (8, 'Runt omkring planterade han barrträd från fjärran länder, i en park som i dag är öppen för alla.', None),
   (6, 'Det ser ut som en riddarborg i rött tegel. Invändigt blev det klart först nära hundra år efter byggstarten.', None),
   (4, 'Det står på en höjd i Stocksund, alldeles vid vattnet, och syns från broarna.', None),
   (2, 'Det är ett torn, och bär byggherrens efternamn. Det börjar som ett barrträd och slutar som en gren.', None)],
  fragor=[
   ('Vad kallas en planterad samling av träd från olika länder, med ett ord från latinets ord för träd?', 'Arboretum', r'arboret', None),
   ('Byggherrens bror var telefonkung i Stockholm. Vem fick patent på telefonen 1876?', 'Alexander Graham Bell', r'\bbell\b', None),
   ('Ordlek med långt hopp: ceder. Vilket land har en ceder mitt i sin flagga?', 'Libanon', r'libanon|lebanon', None)],
  fragetal=[None, 'Byggherrens bror var telefonkung i Stockholm. Vem fick patent på telefonen artonhundrasjuttiosex?', None]),

 dict(id='tranholmen', plats='Tranholmen', ratt=r'tranholm|tran holm',
  steg=[
   (10, 'Platsen vi söker har ungefär fyrahundra invånare, men inte en enda bil.', None),
   (8, 'På sommaren tar man båten hit. Från den första november till mitten av april ligger en flytbro ute.', None),
   (6, 'Sedan år 2000 räknas bebyggelsen här som en egen tätort.', 'Sedan år tvåtusen räknas bebyggelsen här som en egen tätort.'),
   (4, 'Ön ligger i Lilla Värtan, mindre än hundra meter från fastlandet i Stocksund.', None),
   (2, 'Namnet börjar med en långbent fågel, och slutar på holmen.', None)],
  fragor=[
   ('Vid vilken sjö i Västergötland dansar tusentals tranor varje vår?', 'Hornborgasjön', r'hornborga', None),
   ('Båten härifrån går till Ropsten. Vilken färg har tunnelbanelinjen som slutar där?', 'Röd', r'\brod', None),
   ('Ordlek med långt hopp: tran är också en olja. Ur vilka stora havsdjur kokade man förr tran till lampor?', 'Valar (även sälar)', r'\bval|\bsal', 'Valar. Även sälar ger rätt')]),

 dict(id='sjukhuset', plats='Danderyds sjukhus', ratt=r'sjukhus|lasarett',
  steg=[
   (10, 'Verksamheten vi söker invigdes 1922, med 118 platser och 75 anställda.',
        'Verksamheten vi söker invigdes nittonhundratjugotvå, med hundraarton platser och sjuttiofem anställda.'),
   (8, 'Platsen valdes för de goda vägarna och närheten till Roslagsbanan. Varje avdelning hade sin egen blomsterodling.', None),
   (6, 'Inför den stora utbyggnaden på 1960-talet fick arkeologer först gräva ut ett gravfält från vikingatiden.',
       'Inför den stora utbyggnaden på nittonhundrasextiotalet fick arkeologer först gräva ut ett gravfält från vikingatiden.'),
   (4, 'I dag arbetar över fyratusen personer här, och tunnelbanan har en egen station.', None),
   (2, 'Det är ett av landets största akutsjukhus, och det bär kommunens namn.', None)],
  fragor=[
   ('Vilken brittisk sjuksköterska, kallad damen med lampan, lade grunden till den moderna sjukvården?', 'Florence Nightingale', r'nightingale|naktergal', None),
   ('Vid vilken vik ligger sjukhuset?', 'Edsviken', r'edsvik|eds vik', None),
   ('Ordlek med långt hopp: från sjukhus till House. Vilken brittisk skådespelare spelade doktor House i tv-serien?', 'Hugh Laurie', r'laurie|lawrie|lourie', None)]),

 dict(id='kyrkan', plats='Danderyds kyrka', ratt=r'danderyds? ?kyrk',
  steg=[
   (10, 'Byggnaden vi söker restes omkring år 1400 i gråsten. Tvåhundra år senare hade en adelsätt byggt ut den till tre skepp.',
        'Byggnaden vi söker restes omkring år fjortonhundra i gråsten. Tvåhundra år senare hade en adelsätt byggt ut den till tre skepp.'),
   (8, 'Under golvet finns två gravvalv, och ett gravmonument höggs på 1630-talet av en holländsk mästare.',
       'Under golvet finns två gravvalv, och ett gravmonument höggs på sextonhundratrettiotalet av en holländsk mästare.'),
   (6, 'När man restaurerade 1938 hittades en runsten nere i gravvalvet. Den sitter nu på innerväggen.',
       'När man restaurerade nittonhundratrettioåtta hittades en runsten nere i gravvalvet. Den sitter nu på innerväggen.'),
   (4, 'Klockstapeln är från 1728, och alldeles intill dånar motorvägen mot Norrtälje förbi.',
       'Klockstapeln är från sjuttonhundratjugoåtta, och alldeles intill dånar motorvägen mot Norrtälje förbi.'),
   (2, 'Den har samma namn som kommunen. Lägg bara till ordet kyrka.', None)],
  fragor=[
   ('Samma adelsätt bekostade 1623 en kyrka på en ö som då hörde till godset. Vilken ö?', 'Lidingö', r'lidingo', None),
   ('I vilket runalfabet, med sexton tecken, ristades vikingatidens runstenar? Namnet bildas av de första runorna.', 'Futharken (den yngre futharken)', r'futhark|futark|fuþark', 'Futharken'),
   ('Ordlek med långt hopp: stryk slutet på Danderyd och få en dandy. Vilken irländsk författare och dandy skrev Dorian Grays porträtt?', 'Oscar Wilde', r'wilde', None)],
  fragetal=['Samma adelsätt bekostade sextonhundratjugotre en kyrka på en ö som då hörde till godset. Vilken ö?', None, None]),

 dict(id='ekebysjon', plats='Ekebysjön', ratt=r'ekebysjo|ekeby sjo',
  steg=[
   (10, 'Platsen vi söker var en gång en del av en farled, som delade trakten i en nordlig och en sydlig del.', None),
   (8, 'Landhöjningen snörde av vattnet, och i dag är det en grund slättsjö.', None),
   (6, 'Här leker grodor, paddor och vattensalamandrar, och det är förbjudet att fiska.', None),
   (4, 'Sedan 2008 är den naturreservat: fyrtiotvå hektar mitt i villastaden, med stigar och ridväg.',
       'Sedan tjugohundraåtta är den naturreservat: fyrtiotvå hektar mitt i villastaden, med stigar och ridväg.'),
   (2, 'Namnet börjar med ett lövträd som kan bli tusen år, fortsätter med en by, och slutar på sjön.', None)],
  fragor=[
   ('Vad kallas grodornas ungar, innan de får ben?', 'Grodyngel', r'yngel|grodunge', None),
   ('Vad kallas ekens frukt?', 'Ekollon', r'ollon', None),
   ('Ordlek med långt hopp: på ett annat Ekeby, i Värmland, bor kavaljererna i en roman från 1891. Vem skrev den?', 'Selma Lagerlöf', r'lagerlof', None)],
  fragetal=[None, None, 'Ordlek med långt hopp: på ett annat Ekeby, i Värmland, bor kavaljererna i en roman från artonhundranittioett. Vem skrev den?']),

 dict(id='mittagleffler', plats='Institut Mittag-Leffler', ratt=r'mittag|leffler|lefler',
  steg=[
   (10, 'Huset vi söker byggdes i tre etapper, kring 1890, 1900 och 1906, av tre av tidens främsta arkitekter.',
        'Huset vi söker byggdes i tre etapper, kring artonhundranittio, nittonhundra och nittonhundrasex, av tre av tidens främsta arkitekter.'),
   (8, 'Åren 1904 till 1914 hölls här storslagna fester för nobelpristagarna, dagen efter prisutdelningen.',
       'Åren nittonhundrafyra till nittonhundrafjorton hölls här storslagna fester för nobelpristagarna, dagen efter prisutdelningen.'),
   (6, 'Husherren grundade 1882 en tidskrift som fortfarande ges ut härifrån, och samlade ett av världens främsta bibliotek i sitt ämne.',
       'Husherren grundade artonhundraåttiotvå en tidskrift som fortfarande ges ut härifrån, och samlade ett av världens främsta bibliotek i sitt ämne.'),
   (4, 'På sin sjuttioårsdag gjorde han och hustrun Signe villan till en stiftelse för forskning. I dag kommer matematiker från hela världen hit, till Djursholm.', None),
   (2, 'Institutet bär hans dubbelnamn. Första halvan är tyska för middag.', None)],
  fragor=[
   ('Husherren hjälpte en rysk matematiker att bli professor i Stockholm, som en av världens första kvinnor. Vad hette hon?', 'Sofia Kovalevskaja (Sonja Kovalevsky)', r'kovalev|kowalew|kovalew', 'Sofia Kovalevskaja, även kallad Sonja Kovalevsky'),
   ('Det finns inget Nobelpris i matematik. Vilket pris, uppkallat efter en norsk matematiker, delas sedan 2003 ut i Oslo?', 'Abelpriset', r'\babel', None),
   ('Ordlek med långt hopp: Mittag är middag, mitt på dagen. Vad heter westernfilmen från 1952 där Gary Cooper väntar på tolvtåget?', 'Sheriffen (High Noon)', r'sheriffen|sheriff|high ?noon', 'Sheriffen. På engelska High Noon')],
  fragetal=[None, 'Det finns inget Nobelpris i matematik. Vilket pris, uppkallat efter en norsk matematiker, delas sedan tjugohundratre ut i Oslo?',
            'Ordlek med långt hopp: Mittag är middag, mitt på dagen. Vad heter westernfilmen från nittonhundrafemtiotvå där Gary Cooper väntar på tolvtåget?']),

 dict(id='slottet', plats='Djursholms slott', ratt=r'djursholms? ?slott',
  steg=[
   (10, 'Huset vi söker var i trehundra år säte för en och samma adelsätt. Till godset hörde länge hela Lidingö.', None),
   (8, 'På 1600-talet fick det sitt nuvarande utseende, av ett riksråd och hans hustru Ebba Grip.',
       'På sextonhundratalet fick det sitt nuvarande utseende, av ett riksråd och hans hustru Ebba Grip.'),
   (6, 'År 1889 köptes det av ett bolag som styckade ägorna till villatomter. Två år senare startade en samskola i huset.',
       'År artonhundraåttionio köptes det av ett bolag som styckade ägorna till villatomter. Två år senare startade en samskola i huset.'),
   (4, 'På 1960-talet togs de romantiska tillbyggnaderna bort. I dag tillhör det Danderyds kommun.',
       'På nittonhundrasextiotalet togs de romantiska tillbyggnaderna bort. I dag tillhör det Danderyds kommun.'),
   (2, 'Namnet börjar med flera djur, fortsätter med en holme, och slutar på slott.', None)],
  fragor=[
   ('Vilken adelsätt ägde godset från 1508 till 1813?', 'Banér', r'baner', None),
   ('Vad hette bankdirektören som ledde bolaget och grundade villastaden? Efternamnet räcker.', 'Henrik Palme', r'palme', None),
   ('Ordlek med långt hopp: djur på en holme. Vem skrev romanen Djurfarmen?', 'George Orwell', r'orwell', None)],
  fragetal=['Vilken adelsätt ägde godset från femtonhundraåtta till artonhundratretton?', None, None]),

 dict(id='kapellet', plats='Djursholms kapell', ratt=r'kapell',
  steg=[
   (10, 'Byggnaden vi söker stod klar 1898 på en kulle, och har liknats vid ett litet sagoslott.',
        'Byggnaden vi söker stod klar artonhundranittioåtta på en kulle, och har liknats vid ett litet sagoslott.'),
   (8, 'Arkitekten ritade senare Dramaten i Stockholm.', None),
   (6, 'Den drivs av en egen stiftelse, och är omtyckt för dop och vigslar.', None),
   (4, 'Samskolans rektor predikade här varje söndag i årtionden. Hans hustru skrev och ritade några av våra mest älskade barnböcker.', None),
   (2, 'Den ligger i villastaden Djursholm, och är mindre än en kyrka.', None)],
  fragor=[
   ('Vad hette predikantens hustru, som skrev och ritade barnböckerna?', 'Elsa Beskow', r'beskow|beskov', None),
   ('I hennes böcker om Petter och Lotta finns tre tanter med färger som namn. Nämn en av dem.', 'Tant Grön, Tant Brun eller Tant Gredelin', r'gron|brun|gredelin', 'Tant Grön, Tant Brun och Tant Gredelin'),
   ('Ordlek med långt hopp: från ett kapell till ett annat. Vem målade taket i Sixtinska kapellet?', 'Michelangelo', r'michelangelo|mikelangelo|michel angelo', None)]),

 dict(id='enebyberg', plats='Enebyberg', ratt=r'enebyberg|eneby berg',
  steg=[
   (10, 'Orten vi söker grundades 1907 av en entreprenör, som ville att också vanligt folk skulle ha råd med en villa.',
        'Orten vi söker grundades nittonhundrasju av en entreprenör, som ville att också vanligt folk skulle ha råd med en villa.'),
   (8, 'År 1923 skaffade han en buss, och bussbolaget växte sedan över hela nordöstra Storstockholm.',
       'År nittonhundratjugotre skaffade han en buss, och bussbolaget växte sedan över hela nordöstra Storstockholm.'),
   (6, 'Orten blev municipalsamhälle 1914, och har en egen station på Roslagsbanan.',
       'Orten blev municipalsamhälle nittonhundrafjorton, och har en egen station på Roslagsbanan.'),
   (4, 'Det är kommunens nordligaste del, och den sitter ihop med Täby. Författaren Jonas Gardell växte upp här.', None),
   (2, 'Namnet börjar som en buske med blå bär och vassa barr, och slutar på berg.', None)],
  fragor=[
   ('Vilken spritdryck smaksätts med enbär?', 'Gin (även genever)', r'\bgin\b|genever|jenever', 'Gin'),
   ('Vad heter Jonas Gardells romantrilogi om aidsåren i Stockholm, som också blev tv-serie?', 'Torka aldrig tårar utan handskar', r'torka aldrig|tarar utan|utan handskar', None),
   ('Ordlek med långt hopp: en by och ett berg. Vilket berg är högst i världen?', 'Mount Everest', r'everest', None)]),
]

# Bonusdelen spelas på begäran efter slutställningen: västra Danderyd, det gamla Danderyd kring sockenkyrkan.
# Källor: Danderyds kommuns kulturmiljöhandbok (B5 Nora gård) och Wikipedia (Nora, Danderyds kommun; Danderyds socken).
BONUS = [
 dict(id='noragard', plats='Nora gård', ratt=r'\bnora\b',
  steg=[
   (10, 'Gården vi söker nämns i skrift första gången år 1310, men platsen var bebodd långt tidigare.',
        'Gården vi söker nämns i skrift första gången år trettonhundratio, men platsen var bebodd långt tidigare.'),
   (8, 'I en berghäll intill finns en runristning från 1000-talet, och i parken nedanför står en kvarn från 1700-talet.',
       'I en berghäll intill finns en runristning från tiohundratalet, och i parken nedanför står en kvarn från sjuttonhundratalet.'),
   (6, 'Sommaren 1827 var den unge August Blanche informator här. Gårdens äldsta bostadshus bär i dag hans namn.',
       'Sommaren artonhundratjugosju var den unge August Blanche informator här. Gårdens äldsta bostadshus bär i dag hans namn.'),
   (4, 'Gården ligger en knapp kilometer väster om sockenkyrkan. På dess ägor växte en trädgårdsstad upp under 1900-talet, och i huvudbyggnaden går barn i förskola.',
       'Gården ligger en knapp kilometer väster om sockenkyrkan. På dess ägor växte en trädgårdsstad upp under nittonhundratalet, och i huvudbyggnaden går barn i förskola.'),
   (2, 'Namnet kommer av nor, ett smalt sund. Gården har gett namn åt villaområdet, torget och träsket intill, och heter som en stad i Bergslagen. Det slutar på gård.', None)],
  fragor=[
   ('Runristningen i berget har fått namn efter gården. Vad kallas den?', 'Norahällen', r'norahall|nora hall', None),
   ('August Blanche skrev berättelser efter en yrkesman i Danderyd. Vilken: klockaren, mjölnaren eller smeden?', 'Klockaren', r'klockar', None),
   ('Ordlek med långt hopp: Nora heter också huvudpersonen i en pjäs av Henrik Ibsen från 1879, där hon till slut lämnar man och barn. Vad heter pjäsen?', 'Ett dockhem', r'dockhem|dock hem|dukkehjem', None)],
  fragetal=[None, None, 'Ordlek med långt hopp: Nora heter också huvudpersonen i en pjäs av Henrik Ibsen från artonhundrasjuttionio, där hon till slut lämnar man och barn. Vad heter pjäsen?']),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js, bonusjs = {}, [], []
tal['intro'] = ('Välkomna till Danderydsspåret. Tio resor genom Danderyd, från Stocksundet till Enebyberg. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Danderydsspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Danderydsspåret.'
for i, d in enumerate(DELAR + BONUS):
    n = i + 1; arbonus = i >= len(DELAR)
    steg = {}
    for p, s, t in d['steg']:
        steg[p] = s
        pre = (('Bonusdel. Vart är vi på väg? ' if arbonus else 'Del %s. Vart är vi på väg? ' % ORD[i])) if p == 10 else ''
        tal['d%d_%d' % (n, p)] = pre + POANG[p] + ' poäng. ' + (t or s)
    tal['d%d_plats' % n] = 'Rätt svar är %s.' % d['plats']
    ft = d.get('fragetal', [None, None, None])
    tal['d%d_fragor' % n] = 'Tre frågor om %s. ' % d['plats'] + ' '.join('Fråga %s. %s' % (b, ft[k] or f[0]) for k, (b, f) in enumerate(zip('ABC', d['fragor']))) + ' Ni har sextio sekunder.'
    tal['d%d_facit' % n] = 'Rätt svar. ' + ' '.join('%s: %s.' % (b, f[3] or f[1]) for b, f in zip('ABC', d['fragor']))
    (bonusjs if arbonus else js).append(dict(id=d['id'], plats=d['plats'], ratt=d['ratt'], steg=steg,
                   fragor=[dict(q=f[0], facit=f[1], ratt=f[2]) for f in d['fragor']]))

open(sys.argv[1], 'w').write('/* Danderydsspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.DANDERYD_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n/* Bonusdelen, spelas på begäran efter slutställningen. */\nwindow.DANDERYD_BONUS = ' + json.dumps(bonusjs, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
