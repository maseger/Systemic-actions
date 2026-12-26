# Ådalsspåret: allt innehåll på ett ställe. Skriver assets/adalssparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='sandobron', plats='Sandöbron', ratt=r'sando ?bro',
  steg=[
   (10, 'Bygget vi söker krävde två försök. Vid det första, sista dagen i augusti 1939, rasade valvställningen och arton arbetare omkom.',
        'Bygget vi söker krävde två försök. Vid det första, sista dagen i augusti nittonhundratrettionio, rasade valvställningen och arton arbetare omkom.'),
   (8, 'Olyckan hamnade i skuggan av en större nyhet. Dagen därpå bröt andra världskriget ut.', None),
   (6, 'Det färdiga verket invigdes 1943 av kung Gustaf V. Då var det störst i världen i sitt slag: en enda båge av betong, drygt 260 meter lång.',
       'Det färdiga verket invigdes nittonhundrafyrtiotre av kung Gustaf den femte. Då var det störst i världen i sitt slag: en enda båge av betong, drygt tvåhundrasextio meter lång.'),
   (4, 'Här gick E4 över Ångermanälven, tills en hängbro närmare havet tog över 1997. Sedan 2003 är bygget skyddat som byggnadsminne.',
       'Här gick E fyra över Ångermanälven, tills en hängbro närmare havet tog över nittonhundranittiosju. Sedan tjugohundratre är bygget skyddat som byggnadsminne.'),
   (2, 'Den har lånat sitt namn av en ö mitt i älven, en ö som låter som en badstrand. Lägg till ordet bron.', None)],
  fragor=[
   ('Rekordet som världens längsta betongbåge stod sig till 1964. I vilken stad på södra halvklotet byggdes bron som tog över?', 'Sydney (Gladesvillebron)', r'sydney|gladesville', 'Sydney. Bron heter Gladesville Bridge'),
   ('Vad heter hängbron vid älvens mynning, som tog över trafiken 1997?', 'Höga Kustenbron', r'hoga ?kusten', None),
   ('Ordlek med långt hopp: ön i älven låter nästan som Sandy. I vilken film från 1978 sjunger Sandy och Danny om sina sommarnätter?', 'Grease', r'grease|gris', None)],
  fragetal=['Rekordet som världens längsta betongbåge stod sig till nittonhundrasextiofyra. I vilken stad på södra halvklotet byggdes bron som tog över?',
            'Vad heter hängbron vid älvens mynning, som tog över trafiken nittonhundranittiosju?',
            'Ordlek med långt hopp: ön i älven låter nästan som Sandy. I vilken film från nittonhundrasjuttioåtta sjunger Sandy och Danny om sina sommarnätter?']),

 dict(id='lunde', plats='Lunde', ratt=r'\blunde\b',
  steg=[
   (10, 'Orten vi söker växte fram som lastageplats vid älven, och fick tullstation när sågverken kom på 1850-talet.',
        'Orten vi söker växte fram som lastageplats vid älven, och fick tullstation när sågverken kom på artonhundrafemtiotalet.'),
   (8, 'Hit kom ett sextiotal strejkbrytare i maj 1931, mitt under en lång arbetskonflikt.',
       'Hit kom ett sextiotal strejkbrytare i maj nittonhundratrettioett, mitt under en lång arbetskonflikt.'),
   (6, 'Två dagar senare tågade flera tusen människor hit från Folkets hus i Frånö, fem kilometer bort.', None),
   (4, 'Militären öppnade eld och fem människor dog. Skotten tystnade först när en trumpetare i tåget blåste signalen eld upphör.', None),
   (2, 'Namnet är som universitetsstaden i Skåne, med ett e på slutet.', None)],
  fragor=[
   ('Vem regisserade filmen Ådalen 31, som kom 1969?', 'Bo Widerberg', r'widerberg|viderberg', None),
   ('Vad hette statsministern som ledde den frisinnade regeringen våren 1931?', 'Carl Gustaf Ekman', r'ekman', None),
   ('Ordlek med långt hopp: lunde är det norska namnet på en sjöfågel med färggrann näbb. Vad heter den på engelska, precis som ett känt barnboksförlag?', 'Puffin (lunnefågel)', r'puffin', 'Puffin. På svenska lunnefågel')],
  fragetal=['Vem regisserade filmen Ådalen trettioett, som kom nittonhundrasextionio?',
            'Vad hette statsministern som ledde den frisinnade regeringen våren nittonhundratrettioett?', None]),

 dict(id='kramfors', plats='Kramfors', ratt=r'kramfors|kram fors',
  steg=[
   (10, 'Staden vi söker fick sina stadsrättigheter först 1947, som en av de sista i landet.',
        'Staden vi söker fick sina stadsrättigheter först nittonhundrafyrtiosju, som en av de sista i landet.'),
   (8, 'Allt började 1744, med ett vattendrivet sågverk vid en å.', 'Allt började sjuttonhundrafyrtiofyra, med ett vattendrivet sågverk vid en å.'),
   (6, 'Sågverket växte till ett bolag, som 1929 gick upp i det nybildade SCA.', 'Sågverket växte till ett bolag, som nittonhundratjugonio gick upp i det nybildade S C A.'),
   (4, 'Härifrån kommer OS-mästaren Sandra Näslund och hockeybröderna Adrian och Mario Kempe. Ett hotell i centrum bär sågverksgrundarens namn.',
       'Härifrån kommer O S-mästaren Sandra Näslund och hockeybröderna Adrian och Mario Kempe. Ett hotell i centrum bär sågverksgrundarens namn.'),
   (2, 'Mannen med sågverket hette Christopher Kramm. Ta hans efternamn, och lägg till ett ord för strömmande vatten.', None)],
  fragor=[
   ('I vilken gren tog Sandra Näslund OS-guld i Peking 2022?', 'Skicross', r'ski ?cross|skidcross|skier ?cross', None),
   ('Stadens flygplats delas med en grannstad längre upp längs älven. Vilken?', 'Sollefteå', r'solleftea', None),
   ('Ordlek med långt hopp: stryk forsen och ett m, så blir det en kram. Den heter hug på engelska. Vad hette författaren Hugo, han som skrev Samhällets olycksbarn, i förnamn?', 'Victor', r'victor|viktor', 'Victor. Victor Hugo')],
  fragetal=['I vilken gren tog Sandra Näslund O S-guld i Peking tjugohundratjugotvå?', None, None]),

 dict(id='icktjarn', plats='Icktjärnsberget', ratt=r'ick ?tjarn',
  steg=[
   (10, 'Området vi söker blev 2003 kommunens första naturreservat i egen regi.', 'Området vi söker blev tjugohundratre kommunens första naturreservat i egen regi.'),
   (8, 'Här växer långskägg, en hotad lav som hänger i slingor från ett åttiotal gamla granar.', None),
   (6, 'En brant stig leder upp till Jättestabodarna, en fäbodvall där driften upphörde i mitten av 1930-talet.',
       'En brant stig leder upp till Jättestabodarna, en fäbodvall där driften upphörde i mitten av nittonhundratrettiotalet.'),
   (4, 'Vid parkeringen ligger en tjärn där det sätts ut fisk varje år, och på vintern dras skidspår. Allt detta bara fyra kilometer väster om centralorten.', None),
   (2, 'Namnet börjar som ett litet läte, ick, fortsätter med en liten skogssjö och slutar på berget.', None)],
  fragor=[
   ('En lav är två organismer som lever tillsammans. Den ena är en alg. Vad är den andra?', 'En svamp', r'svamp', None),
   ('Vad kallas den gamla sångteknik, med höga lockrop, som användes för att kalla hem korna på fäboden?', 'Kulning', r'kul(n)?ing|kula|kauk', None),
   ('Ordlek med långt hopp: i Berlin säger man ick i stället för ich. Vilken amerikansk president sa Ich bin ein Berliner?', 'John F. Kennedy', r'kennedy|jfk', 'John F Kennedy')]),

 dict(id='box', plats='Box kraftverk', ratt=r'\bbox|high ?coast|destilleri',
  steg=[
   (10, 'Byggnaden vi söker är av rött tegel och stod färdig 1912. Den var i drift i bara tolv år.',
        'Byggnaden vi söker är av rött tegel och stod färdig nittonhundratolv. Den var i drift i bara tolv år.'),
   (8, 'Här eldades ved för att göra ånga, och ångan blev elström åt sågverket och timmerskiljet i älven. Sedan tog vattenkraften över.', None),
   (6, 'Efter årtionden av förfall blev huset konsthall på 1990-talet, sedan en konstnär fastnat för det.',
       'Efter årtionden av förfall blev huset konsthall på nittonhundranittiotalet, sedan en konstnär fastnat för det.'),
   (4, 'Sedan 2010 tillverkas här något som måste vila länge på ekfat. Den 63:e breddgraden går rakt genom ett av lagerhusen.',
       'Sedan tjugohundratio tillverkas här något som måste vila länge på ekfat. Den sextiotredje breddgraden går rakt genom ett av lagerhusen.'),
   (2, 'Namnet ärvdes från ett sågverk som gjorde lådämnen åt England. Det är det engelska ordet för låda.', None)],
  fragor=[
   ('Hur många år måste spriten minst lagras på ekfat för att få kallas whisky?', 'Tre år', r'\b3\b|\btre\b', None),
   ('I två länder stavas drycken oftast med e, whiskey. Nämn ett av dem.', 'Irland eller USA', r'irland|ireland|usa|amerika|forenta staterna', 'Irland eller U S A'),
   ('Ordlek med långt hopp: från låda till boxning. Vilken boxare sa att han flög som en fjäril och stack som ett bi?', 'Muhammad Ali', r'\bali\b|cassius|clay', None)]),

 dict(id='kungsgarden', plats='Kungsgården i Bjärtrå', ratt=r'kungsgard|kungs gard',
  steg=[
   (10, 'Gården vi söker var Ångermanlands maktcentrum under medeltiden. Här bodde fogden, kronans man i landskapet.', None),
   (8, 'I dalgången intill ligger resterna av ett fäste från tidigt 1400-tal.', 'I dalgången intill ligger resterna av ett fäste från tidigt fjortonhundratal.'),
   (6, 'Makten flyttade på 1580-talet, när en ny stad grundades ute vid kusten.', 'Makten flyttade på femtonhundraåttiotalet, när en ny stad grundades ute vid kusten.'),
   (4, 'På gården står en korsbyggnad från 1750-talet, den äldsta kända i länet: ett hus där rummen ligger runt en murstock i mitten. Den är byggnadsminne sedan 2004.',
       'På gården står en korsbyggnad från sjuttonhundrafemtiotalet, den äldsta kända i länet: ett hus där rummen ligger runt en murstock i mitten. Den är byggnadsminne sedan tjugohundrafyra.'),
   (2, 'Vi är i Bjärtrå socken. Namnet säger vem gården tillhörde: landets regent.', None)],
  fragor=[
   ('Vilken stad grundades på 1580-talet och tog över som landskapets centrum?', 'Härnösand', r'harnosand', None),
   ('Fogdarna var inte alltid omtyckta. Vem ledde upproret mot kung Eriks fogdar, som började i Bergslagen 1434?', 'Engelbrekt', r'engelbre', None),
   ('Ordlek med långt hopp: kungens gård. Vad heter gården i Memphis där The King, Elvis Presley, bodde?', 'Graceland', r'graceland|grace land', None)],
  fragetal=['Vilken stad grundades på femtonhundraåttiotalet och tog över som landskapets centrum?',
            'Fogdarna var inte alltid omtyckta. Vem ledde upproret mot kung Eriks fogdar, som började i Bergslagen fjortonhundratrettiofyra?', None]),

 dict(id='sandslan', plats='Sandslån', ratt=r'sandslan|sands lan|sand slan',
  steg=[
   (10, 'På platsen vi söker fanns en gång närmare tjugo öar. I dag finns en enda kvar.', None),
   (8, 'Anläggningen här byggdes i början av 1870-talet under ledning av teknikern Anders Erik Dandanell, och var förmodligen störst i världen i sitt slag.',
       'Anläggningen här byggdes i början av artonhundrasjuttiotalet under ledning av teknikern Anders Erik Dandanell, och var förmodligen störst i världen i sitt slag.'),
   (6, 'Om somrarna arbetade nära 700 man här. Rekordåret 1953 passerade närmare 23 miljoner stockar.',
       'Om somrarna arbetade nära sjuhundra man här. Rekordåret nittonhundrafemtiotre passerade närmare tjugotre miljoner stockar.'),
   (4, 'Här skildes timret åt efter ägare, innan det gick vidare till sågverk och massafabriker. 1982 var det slut. Ortens bandylag kallades Timmerkusarna.',
       'Här skildes timret åt efter ägare, innan det gick vidare till sågverk och massafabriker. Nittonhundraåttiotvå var det slut. Ortens bandylag kallades Timmerkusarna.'),
   (2, 'Namnet börjar på det man bygger slott av på stranden, och slutar som pengar från banken, med ett s emellan.', None)],
  fragor=[
   ('Vad kallas arbetet att låta älven bära timret från skogen ner till kusten?', 'Flottning', r'flott', None),
   ('Hur många spelare har ett bandylag på isen, målvakten inräknad?', 'Elva', r'\b11\b|elva', None),
   ('Ordlek med långt hopp: låna lite sand och strö den i ögonen. Vilket band spelade in låten Enter Sandman?', 'Metallica', r'metallica|metalica', None)]),

 dict(id='ytterlannas', plats='Ytterlännäs gamla kyrka', ratt=r'ytterlannas|ytter lannas',
  steg=[
   (10, 'Byggnaden vi söker är från 1200-talet och helgad åt Sankt Georg.', 'Byggnaden vi söker är från tolvhundratalet och helgad åt Sankt Georg.'),
   (8, 'I valven har en okänd målare från 1400-talet skrivit början av alfabetet. Därför kallas han Alfabetsmästaren.',
       'I valven har en okänd målare från fjortonhundratalet skrivit början av alfabetet. Därför kallas han Alfabetsmästaren.'),
   (6, 'År 1507 kom ärkebiskopen på besök. Hans vapen, med en örnklo, sitter på ett altarskåp från Haaken Gullesons verkstad.',
       'År femtonhundrasju kom ärkebiskopen på besök. Hans vapen, med en örnklo, sitter på ett altarskåp från Haaken Gullesons verkstad.'),
   (4, 'När socknen byggde nytt 1854 var det tänkt att stenen skulle återanvändas, men det blev stopp. Träinredningen är orörd sedan 1700-talet.',
       'När socknen byggde nytt artonhundrafemtiofyra var det tänkt att stenen skulle återanvändas, men det blev stopp. Träinredningen är orörd sedan sjuttonhundratalet.'),
   (2, 'Den ligger vid väg 333 mellan Bollstabruk och Nyland. Socknens namn börjar på ytter. Lägg till gamla kyrka.',
       'Den ligger vid väg trehundratrettiotre mellan Bollstabruk och Nyland. Socknens namn börjar på ytter. Lägg till gamla kyrka.')],
  fragor=[
   ('Sankt Georg, eller Sankt Göran, är känd för sin strid mot ett odjur. Vilket?', 'Draken', r'drak', None),
   ('I kyrkans nattvardsskulptur från 1700-talet sitter en person för mycket vid bordet. Hur många lärjungar brukar det vara?', 'Tolv', r'\b12\b|tolv', None),
   ('Ordlek med långt hopp: ytter är en plats på fotbollsplanen. Vilken brasiliansk ytter, med ett namn som betyder gärdsmyg, blev världsmästare 1958 och 1962?', 'Garrincha', r'gar+inch?a', None)],
  fragetal=[None, 'I kyrkans nattvardsskulptur från sjuttonhundratalet sitter en person för mycket vid bordet. Hur många lärjungar brukar det vara?',
            'Ordlek med långt hopp: ytter är en plats på fotbollsplanen. Vilken brasiliansk ytter, med ett namn som betyder gärdsmyg, blev världsmästare nittonhundrafemtioåtta och nittonhundrasextiotvå?']),

 dict(id='haxberget', plats='Häxberget', ratt=r'haxberg|hax berg|balberg',
  steg=[
   (10, 'Platsen vi söker är ett berg, där tre socknar en gång möttes.', None),
   (8, 'Det började hösten 1674, när prästen i Torsåker bad sin kollega i grannsocknen att utreda vad barnen berättade.',
       'Det började hösten sextonhundrasjuttiofyra, när prästen i Torsåker bad sin kollega i grannsocknen att utreda vad barnen berättade.'),
   (6, 'Två pojkar ställdes vid kyrkdörren för att peka ut de skyldiga. De sades kunna se ett osynligt märke i pannan.', None),
   (4, 'Den 1 juni 1675 fördes 71 människor hit, de flesta kvinnor. Det är den största avrättningen i sitt slag i Sverige. En minnessten restes 1975.',
       'Den första juni sextonhundrasjuttiofem fördes sjuttioen människor hit, de flesta kvinnor. Det är den största avrättningen i sitt slag i Sverige. En minnessten restes nittonhundrasjuttiofem.'),
   (2, 'De dömdes för trolldom. Namnet börjar på det de kallades, och slutar på berget.', None)],
  fragor=[
   ('Vart påstods häxorna flyga med barnen om nätterna?', 'Blåkulla', r'blakulla|bla kulla', None),
   ('Vad kallas hela den period av häxprocesser som skakade Sverige mellan 1668 och 1676?', 'Det stora oväsendet', r'ovasende', None),
   ('Ordlek med långt hopp: häx låter som hex, som betyder sex på grekiska. Vem sägs ha diktat Iliaden och Odysséen på versmåttet hexameter?', 'Homeros', r'homer', None)],
  fragetal=[None, 'Vad kallas hela den period av häxprocesser som skakade Sverige mellan sextonhundrasextioåtta och sextonhundrasjuttiosex?', None]),

 dict(id='styresholm', plats='Styresholm', ratt=r'styresholm|styres holm|styrsholm',
  steg=[
   (10, 'Borgen vi söker låg på en ö i älven. Då stod vattnet fem meter högre än i dag.', None),
   (8, 'Här satt fogden på 1300- och 1400-talen och drev in skatt. Arkeologer har hittat pilspetsar till armborst, bitar av ringbrynjor och hästutrustning.',
       'Här satt fogden på tretton- och fjortonhundratalen och drev in skatt. Arkeologer har hittat pilspetsar till armborst, bitar av ringbrynjor och hästutrustning.'),
   (6, 'Grannborgen hette Pukeborg och låg på andra sidan ett grunt sund. Där har man funnit delar av en blida, en medeltida kastmaskin.', None),
   (4, 'En visa från 1400-talet berättar hur mor Märta lurade in danskarna i en bastu och tände på. Platsen ligger vid Hola folkhögskola i Prästmon.',
       'En visa från fjortonhundratalet berättar hur mor Märta lurade in danskarna i en bastu och tände på. Platsen ligger vid Hola folkhögskola i Prästmon.'),
   (2, 'Namnet börjar på det man gör med ett roder, med ett e och ett s efter, och slutar på en liten ö.', None)],
  fragor=[
   ('Borgen sägs ha anlagts av ett sjörövarsällskap som härjade Östersjön på 1390-talet. Vad kallades de?', 'Vitaliebröderna (fetaljebröderna)', r'vitali|fetalj|vitalian', 'Vitaliebröderna, även kallade fetaljebröderna'),
   ('År 1398 övergick borgen till en nordisk drottning, hon som skapade Kalmarunionen. Vad hette hon?', 'Margareta', r'margaret|margret|margrete', None),
   ('Ordlek med långt hopp: från holm till Holmes. På vilken gata i London bor Sherlock Holmes?', 'Baker Street', r'baker', None)],
  fragetal=['Borgen sägs ha anlagts av ett sjörövarsällskap som härjade Östersjön på trettonhundranittiotalet. Vad kallades de?',
            'År trettonhundranittioåtta övergick borgen till en nordisk drottning, hon som skapade Kalmarunionen. Vad hette hon?', None]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Ådalsspåret. Tio resor längs Ångermanälven, från Sandöbron och Kramfors till Häxberget och Styresholm. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Ådalsspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Ådalsspåret.'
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

open(sys.argv[1], 'w').write('/* Ådalsspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.ADALEN_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
