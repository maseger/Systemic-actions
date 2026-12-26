# Gävlespåret: allt innehåll på ett ställe. Skriver assets/gavlesparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='forsbacka', plats='Forsbacka bruk', ratt=r'forsbacka|fors backa',
  steg=[
   (10, 'Bruket vi söker ligger just där Gavleån lämnar Storsjön. Fallet i ån gav bruket dess drivkraft.', None),
   (8, 'På 1670-talet hade det samma ägare som Tolvfors och Axmar, och fram till 1736 delade det hammarstämpel med Tolvfors.',
       'På sextonhundrasjuttiotalet hade det samma ägare som Tolvfors och Axmar, och fram till sjuttonhundratrettiosex delade det hammarstämpel med Tolvfors.'),
   (6, 'År 1777 blev Johan Magnus af Nordin ensam ägare. Han byggde en herrgård som blev förebild för andra.',
       'År sjuttonhundrasjuttiosju blev Johan Magnus af Nordin ensam ägare. Han byggde en herrgård som blev förebild för andra.'),
   (4, 'Från 1870 gav bruket namn åt ett järnverksbolag, som också ägde Mackmyra, Högbo och Oslättfors. I dag sköts bruksmiljön av en stiftelse, och herrgården är bostäder.',
       'Från artonhundrasjuttio gav bruket namn åt ett järnverksbolag, som också ägde Mackmyra, Högbo och Oslättfors. I dag sköts bruksmiljön av en stiftelse, och herrgården är bostäder.'),
   (2, 'Orten ligger vid E16 väster om Gävle. Namnet börjar på Fors och slutar på backa.',
       'Orten ligger vid E sexton väster om Gävle. Namnet börjar på Fors och slutar på backa.')],
  fragor=[
   ('Vilken grannstad vid Storsjön växte upp kring järnverket som Göran Fredrik Göransson grundade 1862?', 'Sandviken', r'sandviken', None),
   ('Christian Lundeberg, som tog över herrgården 1872, blev statsminister 1905. Vilket lands union med Sverige upplöstes det året?', 'Norge', r'norge|norsk|norway', None),
   ('Ordlek med långt hopp: fors uttalas nästan som engelskans force, kraften. I vilken filmserie önskar man varandra att Kraften ska vara med dem?', 'Star Wars', r'star ?wars|stjarnornas krig', None)],
  fragetal=['Vilken grannstad vid Storsjön växte upp kring järnverket som Göran Fredrik Göransson grundade artonhundrasextiotvå?',
            'Christian Lundeberg, som tog över herrgården artonhundrasjuttiotvå, blev statsminister nittonhundrafem. Vilket lands union med Sverige upplöstes det året?', None]),

 dict(id='boulognerskogen', plats='Boulognerskogen', ratt=r'boulogn|bulogn|bolognerskog|boulonger|bolonjerskog',
  steg=[
   (10, 'På 1840-talet anlade staden en liten rokokoträdgård väster om kyrkan. På 1860-talet lades området vi söker till, längre bort längs ån.',
        'På artonhundrafyrtiotalet anlade staden en liten rokokoträdgård väster om kyrkan. På artonhundrasextiotalet lades området vi söker till, längre bort längs ån.'),
   (8, 'Förebilden var romantikens parker, med öppna gräsytor, trädgrupper och vatten.', None),
   (6, 'Gavleån rinner genom området, där det finns minigolf, sommarkafé och plats för konserter.', None),
   (4, 'Parken räknas som en av landets största stadsparker, och ligger fem minuters promenad från centrum.', None),
   (2, 'Den har fått sitt namn efter en berömd park i Paris, med ordet skogen på slutet.', None)],
  fragor=[
   ('Vilken skulptör gjorde gruppen Fem musicerande genier, som står i Stadsträdgården intill?', 'Carl Milles', r'milles', None),
   ('I förebilden i Paris ligger tennisstadion där Franska öppna spelas. Vad heter den?', 'Roland Garros', r'roland|garros', None),
   ('Ordlek med långt hopp: stryk Boulogne och behåll skogen. I vilken skog höll Robin Hood till?', 'Sherwoodskogen', r'sherwood|sherwod', None)]),

 dict(id='trefaldighet', plats='Heliga Trefaldighets kyrka', ratt=r'trefaldighet|tre faldighet|trefaldihet',
  steg=[
   (10, 'Byggnaden vi söker började uppföras 1638, på grunden av en föregångare som brann 1605. En Mäster Anders från Stockholm ledde arbetet.',
        'Byggnaden vi söker började uppföras sextonhundratrettioåtta, på grunden av en föregångare som brann sextonhundrafem. En Mäster Anders från Stockholm ledde arbetet.'),
   (8, 'Marken sluttar mot ån och grunden var dålig från början. År 1693 fick murarna hållas ihop med dragjärn.',
       'Marken sluttar mot ån och grunden var dålig från början. År sextonhundranittiotre fick murarna hållas ihop med dragjärn.'),
   (6, 'Efter sexton års bygge kunde den invigas, men tornet dröjde till 1781, och det lutade direkt.',
       'Efter sexton års bygge kunde den invigas, men tornet dröjde till sjuttonhundraåttioett, och det lutade direkt.'),
   (4, 'Tornet lutar fortfarande, ungefär en meter västerut från fot till topp. Sedan våren 2025 är byggnaden stängd för en stor renovering.',
       'Tornet lutar fortfarande, ungefär en meter västerut från fot till topp. Sedan våren tjugohundratjugofem är byggnaden stängd för en stor renovering.'),
   (2, 'Det är kyrkan mitt i Gävle. Namnet syftar på Fadern, Sonen och den helige Ande, som är tre i en.', None)],
  fragor=[
   ('Altaruppsatsen i snidat trä är tre våningar hög. Hur mycket väger den: ett halvt ton, fem ton eller femtio ton?', 'Fem ton', r'\b5\b|\bfem\b', None),
   ('Kyrkan invigdes 1654. Vilken svensk drottning abdikerade samma år?', 'Kristina', r'[kc]h?ristina', None),
   ('Ordlek med långt hopp: trefaldighet heter Trinity på engelska, och Trinity är också hjältinnan i filmen The Matrix. Vad heter hjälten, som spelas av Keanu Reeves?', 'Neo', r'\bneo\b', None)],
  fragetal=[None, 'Kyrkan invigdes sextonhundrafemtiofyra. Vilken svensk drottning abdikerade samma år?', None]),

 dict(id='bocken', plats='Gävlebocken', ratt=r'bocken|gavlebock|halmbock|julbock',
  steg=[
   (10, 'Den vi söker ritades första gången på en servett, på ett konditori som hette Lido.', None),
   (8, 'Det första bygget kostade tio tusen kronor, och gjordes av upphovsmannens bror tillsammans med kollegorna på brandstationen.', None),
   (6, 'Den första var tretton meter hög, sju meter lång och vägde tre ton. Den restes den 1 december 1966.',
       'Den första var tretton meter hög, sju meter lång och vägde tre ton. Den restes den första december nittonhundrasextiosex.'),
   (4, 'Vintern 2023 åt kajorna av den, och julen 2025 blåste den omkull i stormen Johannes.',
       'Vintern tjugohundratjugotre åt kajorna av den, och julen tjugohundratjugofem blåste den omkull i stormen Johannes.'),
   (2, 'Den är gjord av halm, reses till första advent, och är mest känd för att den brukar brinna.', None)],
  fragor=[
   ('Sedan 2025 står den på Rådhusesplanaden i stället för på Slottstorget. Vad är det som byggs på torget?', 'Ett kulturhus', r'kulturhus|kultur hus|kulturcent', None),
   ('Julbocken har rötter i nordisk mytologi. Vilken gud åkte i en vagn dragen av två bockar?', 'Tor', r'\btor\b|\bthor\b', None),
   ('Ordlek med långt hopp: bock heter buck på engelska, och a buck är också slang för en dollar. Vilken president finns på endollarsedeln?', 'George Washington', r'washington', None)],
  fragetal=['Sedan tjugohundratjugofem står den på Rådhusesplanaden i stället för på Slottstorget. Vad är det som byggs på torget?', None, None]),

 dict(id='slottet', plats='Gävle slott', ratt=r'slott',
  steg=[
   (10, 'Redan på 1400-talet låg en kungsgård på platsen vi söker. Efter en stadsbrand 1569 började kungen planera något större, i sten.',
        'Redan på fjortonhundratalet låg en kungsgård på platsen vi söker. Efter en stadsbrand femtonhundrasextionio började kungen planera något större, i sten.'),
   (8, 'Bygget pågick mellan 1583 och 1593, och en av arkitekterna hette Willem Boy.',
       'Bygget pågick mellan femtonhundraåttiotre och femtonhundranittiotre, och en av arkitekterna hette Willem Boy.'),
   (6, 'År 1727 förstördes allt i en brand. Carl Hårleman ritade det nya, och 1751 kunde landshövdingen flytta in.',
       'År sjuttonhundratjugosju förstördes allt i en brand. Carl Hårleman ritade det nya, och sjuttonhundrafemtioett kunde landshövdingen flytta in.'),
   (4, 'Byggnaden i tre våningar ligger på åns södra strand, och är fortfarande landshövdingens residens.', None),
   (2, 'Det är en kunglig borg från vasatiden. Den heter som staden, följt av ordet för en kungs boning.', None)],
  fragor=[
   ('Vilken kung lät bygga slottet på 1580-talet?', 'Johan III', r'johan ?(iii|3|den tredje|tredje)', 'Johan den tredje'),
   ('Gävleborgs län består till största delen av två landskap. Vilka?', 'Gästrikland och Hälsingland', r'gastrikland.*halsingland|halsingland.*gastrikland', None),
   ('Ordlek med långt hopp: slott heter castle på engelska, och castling är ett drag i schack. Vad kallas draget på svenska, där kungen och ett torn byter plats?', 'Rockad', r'rockad|rokad|rochad', None)],
  fragetal=['Vilken kung lät bygga slottet på femtonhundraåttiotalet?', None, None]),

 dict(id='gamlagefle', plats='Gamla Gefle', ratt=r'gamla ?ge[fv]le|gamla ?gavle',
  steg=[
   (10, 'Stadsdelen vi söker har rötter i 1600-talet. Här bodde hamnarbetare, fiskare och skeppare trångt, i fuktiga och oisolerade hus.',
        'Stadsdelen vi söker har rötter i sextonhundratalet. Här bodde hamnarbetare, fiskare och skeppare trångt, i fuktiga och oisolerade hus.'),
   (8, 'När nästan hela staden norr om ån brann sommaren 1869 klarade sig kvarteren här, på södra sidan.',
       'När nästan hela staden norr om ån brann sommaren artonhundrasextionio klarade sig kvarteren här, på södra sidan.'),
   (6, 'På 1900-talet hotades husen av rivning, men de räddades efter gävlebornas protester. Från slutet av 1960-talet hyrde kommunen ut hus till konstnärer.',
       'På nittonhundratalet hotades husen av rivning, men de räddades efter gävlebornas protester. Från slutet av nittonhundrasextiotalet hyrde kommunen ut hus till konstnärer.'),
   (4, 'Här ligger Övre och Nedre Bergsgatan, med låga trähus, plank och kullersten, strax intill länsmuseet.', None),
   (2, 'Namnet är stadens eget, stavat på gammalt vis med e och f, och med ordet Gamla framför.', None)],
  fragor=[
   ('På Nedre Bergsgatan 28 föddes 1879 Joel Hägglund, som blev facklig agitator och visdiktare i USA. Under vilket namn är han känd?', 'Joe Hill', r'joe ?hill', None),
   ('I vilken amerikansk delstat avrättades han 1915?', 'Utah', r'utah', None),
   ('Ordlek med långt hopp: gammal, och nära havet. Vem skrev romanen Den gamle och havet?', 'Ernest Hemingway', r'hemm?ingway', None)],
  fragetal=['På Nedre Bergsgatan tjugoåtta föddes artonhundrasjuttionio Joel Hägglund, som blev facklig agitator och visdiktare i USA. Under vilket namn är han känd?',
            'I vilken amerikansk delstat avrättades han nittonhundrafemton?', None]),

 dict(id='gevalia', plats='Gevalia', ratt=r'gevalia|kafferosteri|rosteriet',
  steg=[
   (10, 'Företaget vi söker började 1853 som en handelsfirma i hamnstaden, grundad av Victor Theodor Engwall.',
        'Företaget vi söker började artonhundrafemtiotre som en handelsfirma i hamnstaden, grundad av Victor Theodor Engwall.'),
   (8, 'År 1948 fick det ett eget forskningslaboratorium, och fem år senare invigdes en av Europas största anläggningar i sitt slag.',
       'År nittonhundrafyrtioåtta fick det ett eget forskningslaboratorium, och fem år senare invigdes en av Europas största anläggningar i sitt slag.'),
   (6, 'År 1966 var varan härifrån den mest druckna i landet. Fem år senare sålde familjen företaget till amerikanska General Foods.',
       'År nittonhundrasextiosex var varan härifrån den mest druckna i landet. Fem år senare sålde familjen företaget till amerikanska General Foods.'),
   (4, 'Bönorna rostas fortfarande i Gävle, och i reklamen kom det alltid oväntat besök.', None),
   (2, 'Namnet är helt enkelt stadens namn på latin.', None)],
  fragor=[
   ('Från vilken världsdel kommer kaffebusken ursprungligen?', 'Afrika', r'afrika|africa|etiopien', None),
   ('Vilket land odlar mest kaffe i världen?', 'Brasilien', r'brasil|brazil', None),
   ('Ordlek med långt hopp: mitt i namnet gömmer sig en val. Vad hette den vita valen som kapten Ahab jagade?', 'Moby Dick', r'moby', None)]),

 dict(id='jarnvagsmuseet', plats='Sveriges Järnvägsmuseum', ratt=r'jarnvagsmuse|jarnvags muse|tagmuse',
  steg=[
   (10, 'Museet vi söker öppnade 1915 i Stockholm, som ett statligt verks eget museum.',
        'Museet vi söker öppnade nittonhundrafemton i Stockholm, som ett statligt verks eget museum.'),
   (8, 'År 1970 flyttade det till Gävle, där samlingarna för första gången fick plats på ett och samma ställe, i gamla lokstallar.',
       'År nittonhundrasjuttio flyttade det till Gävle, där samlingarna för första gången fick plats på ett och samma ställe, i gamla lokstallar.'),
   (6, 'Efter flera års ombyggnad öppnade det igen 2024. Samlingen rymmer över 300 fordon.',
       'Efter flera års ombyggnad öppnade det igen tjugohundratjugofyra. Samlingen rymmer över tre hundra fordon.'),
   (4, 'Den största stjärnan heter Prins August, är från 1856 och räknas som världens äldsta körbara i sitt slag.',
       'Den största stjärnan heter Prins August, är från artonhundrafemtiosex och räknas som världens äldsta körbara i sitt slag.'),
   (2, 'Här handlar allt om lok, vagnar och räls, och det är hela landets museum för just det.', None)],
  fragor=[
   ('Vilken myndighet äger museet i dag?', 'Trafikverket', r'trafikverket', None),
   ('I museets samlingar finns loket från Sveriges svåraste järnvägsolycka, år 1918. Var inträffade den?', 'Getå', r'\bgeta\b', None),
   ('Ordlek med långt hopp: tåg går på spår. Vem var programledare för På spåret när programmet började 1987?', 'Ingvar Oldsberg', r'oldsberg|olsberg', None)],
  fragetal=[None, 'I museets samlingar finns loket från Sveriges svåraste järnvägsolycka, år nittonhundraarton. Var inträffade den?',
            'Ordlek med långt hopp: tåg går på spår. Vem var programledare för På spåret när programmet började nittonhundraåttiosju?']),

 dict(id='furuvik', plats='Furuviksparken', ratt=r'furuvik|furu vik',
  steg=[
   (10, 'Parken vi söker grundades år 1900 av Oscar Jakobsson, som en nöjespark efter amerikansk modell.',
        'Parken vi söker grundades år nittonhundra av Oscar Jakobsson, som en nöjespark efter amerikansk modell.'),
   (8, 'På 1930-talet köptes den av Gösta Nygren, vars familj drev den i 45 år. Han startade en ungdomscirkus som turnerade.',
       'På nittonhundratrettiotalet köptes den av Gösta Nygren, vars familj drev den i fyrtiofem år. Han startade en ungdomscirkus som turnerade.'),
   (6, 'På stora scenen har Josephine Baker, Louis Armstrong och Jussi Björling uppträtt.', None),
   (4, 'Här finns djurpark, tivoli, badland och konsertscen, vid havet ungefär en mil från Gävle.', None),
   (2, 'Namnet börjar som ett annat ord för tall, och fortsätter med vik.', None)],
  fragor=[
   ('Vad kallades Gösta Nygrens unga cirkusartister och musiker?', 'Furuviksbarnen', r'furuviksbarn|furuviks barn', None),
   ('Sedan 2010 ägs parken av en koncern som också äger ett tivoli på Djurgården i Stockholm. Vilket?', 'Gröna Lund', r'grona ?lund|gronan', None),
   ('Ordlek med långt hopp: stryk furan och behåll vik. Vad kallas den japanska konsten att vika papper?', 'Origami', r'origami', None)],
  fragetal=[None, 'Sedan tjugohundratio ägs parken av en koncern som också äger ett tivoli på Djurgården i Stockholm. Vilket?', None]),

 dict(id='limon', plats='Limön', ratt=r'limon|lim on\b|limo\b',
  steg=[
   (10, 'På ön vi söker bröts kalksten från 1600-talet till slutet av 1800-talet, både på land och i de grunda vattnen runt om.',
        'På ön vi söker bröts kalksten från sextonhundratalet till slutet av artonhundratalet, både på land och i de grunda vattnen runt om.'),
   (8, 'En minnessten står över soldater som omkom när fartyget Fru Margaretha förliste här 1808.',
       'En minnessten står över soldater som omkom när fartyget Fru Margaretha förliste här artonhundraåtta.'),
   (6, 'Kring år 1900 hämtades stora mängder grus härifrån till stadens hamn. Som ersättning till Kronan byggde staden en fyr, som stod klar 1901.',
       'Kring år nittonhundra hämtades stora mängder grus härifrån till stadens hamn. Som ersättning till Kronan byggde staden en fyr, som stod klar nittonhundraett.'),
   (4, 'Under första världskriget låg landstormen här, och skyttegravarna finns kvar. Sedan 2020 är ön naturreservat, med en naturstig på drygt fyra kilometer.',
       'Under första världskriget låg landstormen här, och skyttegravarna finns kvar. Sedan tjugohundratjugo är ön naturreservat, med en naturstig på drygt fyra kilometer.'),
   (2, 'Ön ligger i Gävlebukten, och dit går båt om sommaren. Namnet börjar som klistret i tuben, och slutar på ön.', None)],
  fragor=[
   ('Ön ligger i Bottenhavet. Vad heter havsområdet norr om Bottenhavet, på andra sidan Norra Kvarken?', 'Bottenviken', r'bottenvik|botten vik', None),
   ('Kalksten består mest av kalciumkarbonat. Vilken kemisk beteckning har grundämnet kalcium?', 'Ca', r'^ca$', 'C A'),
   ('Ordlek med långt hopp: börja på lim och res till Irland. Vad kallas den skämtsamma versen på fem rader, som har fått sitt namn efter en irländsk stad?', 'Limerick', r'limeri[ck]', None)]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Gävlespåret. Tio resor längs Gavleån, från Forsbacka vid Storsjön, genom staden, och ut till Limön i Gävlebukten. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Gävlespåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Gävlespåret.'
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

open(sys.argv[1], 'w').write('/* Gävlespåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.GAVLE_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
