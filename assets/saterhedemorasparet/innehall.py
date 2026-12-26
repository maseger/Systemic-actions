# Säter–Hedemoraspåret: allt innehåll på ett ställe. Skriver assets/saterhedemorasparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='ostrasilvberg', plats='Östra Silvberg', ratt=r'silvberg|silfberg|silverberg|silvbarg',
  steg=[
   (10, 'Gruvan vi söker hör till landets äldsta och hade sin storhetstid redan på 1400-talet.',
        'Gruvan vi söker hör till landets äldsta och hade sin storhetstid redan på fjortonhundratalet.'),
   (8, 'De rika bergsmännen byggde ett eget kapell här, helgat åt Sankt Nikolaus. Det användes in på 1800-talet, och i dag finns bara ödekyrkogården kvar.',
       'De rika bergsmännen byggde ett eget kapell här, helgat åt Sankt Nikolaus. Det användes in på artonhundratalet, och i dag finns bara ödekyrkogården kvar.'),
   (6, 'Malmen smältes i en hytta en bit bort. I dag är platsen ett av sju stopp på en kulturled som följer metallens väg från gruva till hammare.', None),
   (4, 'Gruvhålet är fyllt med turkost vatten mellan branta klippväggar, och ligger i skogen väster om Säter.', None),
   (2, 'Namnet börjar med väderstrecket där solen går upp, och fortsätter nästan som ett berg av silver.', None)],
  fragor=[
   ('Vilken kemisk beteckning har silver?', 'Ag', r'\bag\b|argentum', 'A G, av latinets argentum'),
   ('Sankt Nikolaus är förebild för en figur som kommer med klappar. Vad kallas han i USA?', 'Santa Claus', r'santa', None),
   ('Ordlek med långt hopp: Silvberg utan berg blir Silv, nästan Silvia. I vilket land föddes drottning Silvia?', 'Tyskland', r'tyskland|germany|deutschland', None)]),

 dict(id='bispbergsklack', plats='Bispbergs klack', ratt=r'bispberg|bisberg|biskopsberg|klack',
  steg=[
   (10, 'Berget vi söker består av tre höjder. Den högsta når 315 meter över havet.',
        'Berget vi söker består av tre höjder. Den högsta når trehundrafemton meter över havet.'),
   (8, 'På en av höjderna häckar en sällsynt rovfågel. Där råder tillträdesförbud från mars till juli.', None),
   (6, 'Vid klart väder ser man härifrån ända till hoppbackarna i Falun och Kupolen i Borlänge.', None),
   (4, 'I byn nedanför bröts en mycket ren järnmalm fram till 1967. Den stora Vasalaven från 1889 står kvar.',
       'I byn nedanför bröts en mycket ren järnmalm fram till nittonhundrasextiosju. Den stora Vasalaven från artonhundraåttionio står kvar.'),
   (2, 'Namnet börjar nästan som en biskops berg, och slutar med det som sitter under hälen på en sko.', None)],
  fragor=[
   ('Järnmalmen härifrån blev till stål. Vilket grundämne är järnet legerat med i stål?', 'Kol', r'\bkol\b|carbon', None),
   ('Vasalaven bär en kungaätts namn. Vilket år valdes Gustav Vasa till kung?', '1523', r'1523', 'Femtonhundratjugotre'),
   ('Ordlek med långt hopp: klack sitter på skor. Vilken sagofigur tappade en glassko på balen?', 'Askungen', r'askungen|cinderella', None)]),

 dict(id='saterdalen', plats='Säterdalen', ratt=r'saterdal|sater dal|satersdal',
  steg=[
   (10, 'Landskapet vi söker började formas efter istiden, när två vattendrag skar sig ned i finkorniga sediment.', None),
   (8, 'Där ån grävt djupast ligger botten femtio meter under marken omkring, och det finns ett trettiotal sidoraviner.', None),
   (6, 'Här låg landets första kopparmyntverk, och vattenhjul drev kvarnar och smedjor. En kvarnruin står kvar.', None),
   (4, 'Sedan 2001 är det naturreservat. Stora entrén ligger vid folkparken, och på botten slingrar Ljusterån.',
       'Sedan tjugohundraett är det naturreservat. Stora entrén ligger vid folkparken, och på botten slingrar Ljusterån.'),
   (2, 'Namnet börjar med stadens namn, ett ord som också betyder fäbod, och slutar på dalen.', None)],
  fragor=[
   ('Säter fick stadsrättigheter år 1642. Vilken drottning satt då på Sveriges tron?', 'Kristina', r'kristina|christina', None),
   ('Vad kallas det, med ett ord, när rinnande vatten nöter bort mark och gräver ut raviner?', 'Erosion', r'erosion|erodera', None),
   ('Ordlek med långt hopp: från Säterdalen till Dödens dal. I vilken amerikansk delstat ligger Death Valley?', 'Kalifornien', r'kaliforni|californi', None)],
  fragetal=['Säter fick stadsrättigheter år sextonhundrafyrtiotvå. Vilken drottning satt då på Sveriges tron?', None, None]),

 dict(id='asgardarna', plats='Åsgårdarna', ratt=r'asgard|as gard',
  steg=[
   (10, 'Platsen vi söker är byggd som en by, med tjugotre hus.', None),
   (8, 'De äldsta husen är från 1600-talet.', 'De äldsta husen är från sextonhundratalet.'),
   (6, 'Bland de fasta utställningarna finns en krukmakarverkstad och en smedja.', None),
   (4, 'Det är ett hembygdsmuseum, och ligger på Museigatan i Säter.', None),
   (2, 'Namnet börjar på en ås och slutar på gårdarna. Det låter nästan som asagudarnas hem.', None)],
  fragor=[
   ('Krukmakaren formar leran på en snurrande skiva. Vad kallas den?', 'Drejskiva', r'drej', None),
   ('Den röda färgen på svenska timmerhus kommer från en gruva i Dalarna. I vilken stad ligger den?', 'Falun', r'falun|falu', None),
   ('Ordlek med långt hopp: Åsgårdarna låter som Asgård. Vad heter guden Tors hammare?', 'Mjölner', r'mjoln|mjolln', None)]),

 dict(id='saterssjukhus', plats='Säters sjukhus på Skönvik', ratt=r'sjukhus|skonvik|hospital|mentalvard',
  steg=[
   (10, 'Anläggningen vi söker invigdes 1912, med tjugoen avdelningar och plats för 830 patienter.',
        'Anläggningen vi söker invigdes nittonhundratolv, med tjugoen avdelningar och plats för åttahundratrettio patienter.'),
   (8, 'När den byggdes rymde den nästan lika många människor som hela staden intill.', None),
   (6, 'Konstnären Ester Henning var inskriven här mellan 1919 och 1927. Hennes verk finns i dag på Nationalmuseum och Moderna museet.',
       'Konstnären Ester Henning var inskriven här mellan nittonhundranitton och nittonhundratjugosju. Hennes verk finns i dag på Nationalmuseum och Moderna museet.'),
   (4, 'Sedan 1987 finns ett museum i den gamla avdelning 21 A, med patienternas teckningar, broderier och träarbeten. Det berättar om 1900-talets psykiatri.',
       'Sedan nittonhundraåttiosju finns ett museum i den gamla avdelning tjugoett A, med patienternas teckningar, broderier och träarbeten. Det berättar om nittonhundratalets psykiatri.'),
   (2, 'Namnet är stadens namn med ett s på slutet, följt av ordet för ett hus där sjuka vårdas.', None)],
  fragor=[
   ('Vilken läkare i Wien grundade psykoanalysen?', 'Sigmund Freud', r'freud', None),
   ('Samma år som sjukhuset invigdes hölls olympiska sommarspel i Sverige. I vilken stad?', 'Stockholm', r'stockholm', None),
   ('Ordlek med långt hopp: Skönvik börjar med skön. Vem blir Skönheten kär i, i sagan?', 'Odjuret', r'odjur|beast|besten', None)]),

 dict(id='hovran', plats='Hovran', ratt=r'hovran|hofran|hovrasjon',
  steg=[
   (10, 'Platsen vi söker ser ut som en sjö, men är egentligen en utvidgning av en av landets största älvar.', None),
   (8, 'Stränder och öar byter form hela tiden, när älven flyttar sitt slam.', None),
   (6, 'Det är länets främsta fågelsjö, internationellt utpekad för rastande och häckande våtmarksfåglar. Här häckar skedand och årta.', None),
   (4, 'Mitt i vattnet ligger ön Stackharen, som bara nås med båt. Till fågeltornen svänger man av från riksväg 70, strax söder om Hedemora.',
       'Mitt i vattnet ligger ön Stackharen, som bara nås med båt. Till fågeltornen svänger man av från riksväg sjuttio, strax söder om Hedemora.'),
   (2, 'Namnet börjar som kungens hov, och slutar på ran.', None)],
  fragor=[
   ('Dalälven bildas där två älvar möts vid Djurås. Vad heter de?', 'Västerdalälven och Österdalälven', r'vasterdal|osterdal', None),
   ('Våtmarker av internationell betydelse skyddas av en konvention med namn efter en stad i Iran. Vilken?', 'Ramsar', r'ramsar', None),
   ('Ordlek med långt hopp: lägg mästare till hov. Vad heter hovmästaren som serverar Miss Sophie i Grevinnan och betjänten?', 'James', r'james', None)]),

 dict(id='teaterladan', plats='Teaterladan', ratt=r'teaterlada|theaterlada|teater lada|gamla theat|gamla teat',
  steg=[
   (10, 'Huset vi söker byggdes på 1820-talet av en grosshandlare. De två nedre våningarna var magasin för spannmål.',
        'Huset vi söker byggdes på artonhundratjugotalet av en grosshandlare. De två nedre våningarna var magasin för spannmål.'),
   (8, 'Staden var en livlig marknadsplats, och besökarna ville roas. Därför inreddes vinden till något helt annat.', None),
   (6, 'Första föreställningen gavs i februari 1829. Från 1888 höll Frälsningsarmén till i lokalen.',
       'Första föreställningen gavs i februari artonhundratjugonio. Från artonhundraåttioåtta höll Frälsningsarmén till i lokalen.'),
   (4, 'Huset rustades till stadens femhundraårsjubileum 1946, och har sedan dess gästats av landets stora scener. Det röda timmerhuset står vid Gussarvsgatan i Hedemora.',
       'Huset rustades till stadens femhundraårsjubileum nittonhundrafyrtiosex, och har sedan dess gästats av landets stora scener. Det röda timmerhuset står vid Gussarvsgatan i Hedemora.'),
   (2, 'Namnet börjar med en scenkonst, och slutar på en byggnad för hö.', None)],
  fragor=[
   ('Vad kallas Sveriges nationalscen, som ligger vid Nybroplan i Stockholm?', 'Dramaten', r'dramat', None),
   ('Frälsningsarmén grundades 1865 i en europeisk huvudstad. Vilken?', 'London', r'london', None),
   ('Ordlek med långt hopp: lada heter barn på engelska. Vilket tyskt ord för barnens trädgård har engelskan lånat rakt av?', 'Kindergarten', r'kindergar', None)],
  fragetal=[None, 'Frälsningsarmén grundades artonhundrasextiofem i en europeisk huvudstad. Vilken?', None]),

 dict(id='gruvkapellet', plats='Garpenbergs gruvkapell', ratt=r'gruvkapell|gruv kapell|garpenberg',
  steg=[
   (10, 'Byggnaden vi söker är av trä, kvadratisk med tio meters sida, och har en indragen övervåning krönt av en lanternin med kors.', None),
   (8, 'Den är minst fyrahundra år gammal. Här samlades arbetarna till bön och upprop innan dagens skift.', None),
   (6, 'Inne finns skrädda bänkar, en predikstol som står direkt på golvet, och en tavla med namnen på dem som omkommit i arbetet.', None),
   (4, 'Sådana hus fanns förr vid många svenska gruvor, men det här är det enda som är kvar. Gruvan intill är landets äldsta som fortfarande är i drift.', None),
   (2, 'Orten har namn efter tyska bergsmän, garpar, och slutar på berg. Lägg till ordet för en liten kyrka vid en gruva.', None)],
  fragor=[
   ('Vilket bolag driver gruvan i Garpenberg i dag?', 'Boliden', r'boliden', None),
   ('I Garpenberg bryts bland annat zink. Vilken kemisk beteckning har zink?', 'Zn', r'\bzn\b', 'Z N'),
   ('Ordlek med långt hopp: från kapellet till kören. Vilket italienskt uttryck, som betyder som i kapellet, används om sång helt utan instrument?', 'A cappella', r'a ?capp?ell?a', None)]),

 dict(id='kloster', plats='Kloster, med Gudsberga klosterruin', ratt=r'kloster|gudsberga',
  steg=[
   (10, 'Platsen vi söker hette först Riddarhyttan, efter hyttorna vid ån.', None),
   (8, 'År 1477 skänkte en riddare och hans hustru sina ägor här åt munkar av cisterciensorden. Deras anläggning blev landets nordligaste, och ordens sista i Sverige.',
       'År fjortonhundrasjuttiosju skänkte en riddare och hans hustru sina ägor här åt munkar av cisterciensorden. Deras anläggning blev landets nordligaste, och ordens sista i Sverige.'),
   (6, 'Vid reformationen drogs allt in till kronan. Senare maldes här krut, i det som på 1700-talet blev landets största krutbruk.',
       'Vid reformationen drogs allt in till kronan. Senare maldes här krut, i det som på sjuttonhundratalet blev landets största krutbruk.'),
   (4, 'Åren 1876 och 1877 arbetade en ung ingenjör i brukets smedja. Här konstruerade han en maskin som skiljer grädden från mjölken.',
       'Åren artonhundrasjuttiosex och artonhundrasjuttiosju arbetade en ung ingenjör i brukets smedja. Här konstruerade han en maskin som skiljer grädden från mjölken.'),
   (2, 'Byn heter kort och gott som ett hus för munkar eller nunnor.', None)],
  fragor=[
   ('Vad hette ingenjören som konstruerade separatorn?', 'Gustaf de Laval', r'laval', None),
   ('Cisterciensorden har namn efter moderklostret Cîteaux. I vilket land ligger det?', 'Frankrike', r'frankrike|france', None),
   ('Ordlek med långt hopp: från munkar till bubblor. Vilken munk har gett namn åt en av världens mest kända champagner?', 'Dom Pérignon', r'perignon', None)]),

 dict(id='stjarnsund', plats='Stjärnsund', ratt=r'stjarnsund|stjernsund|stiernsund|stjarn sund',
  steg=[
   (10, 'Bruket vi söker anlades år 1700 vid ett vattenfall mellan två sjöar, av en uppfinnare och en jurist.',
        'Bruket vi söker anlades år sjuttonhundra vid ett vattenfall mellan två sjöar, av en uppfinnare och en jurist.'),
   (8, 'Det räknas som landets första verkstadsindustri, ett manufakturverk för allmännyttiga ting.', None),
   (6, 'Mest kända blev uren härifrån, och än i dag tillverkas ur efter de gamla ritningarna.', None),
   (4, 'Byn hette Sund, men döptes om efter juristen. Herrgården från 1779 ligger vid sjön Grycken, i Dalarnas sydöstra hörn.',
       'Byn hette Sund, men döptes om efter juristen. Herrgården från sjuttonhundrasjuttionio ligger vid sjön Grycken, i Dalarnas sydöstra hörn.'),
   (2, 'Namnet börjar med något som lyser på natthimlen, och slutar på sund.', None)],
  fragor=[
   ('Vad hette uppfinnaren som grundade bruket? Han har kallats den svenska mekanikens fader.', 'Christopher Polhem', r'polhem|polhammar', None),
   ('Uppfinnaren fick stora uppdrag av en kung som stupade i Norge 1718. Vilken kung?', 'Karl XII', r'karl (xii|12|den tolfte)|karl xii|carolus', 'Karl den tolfte'),
   ('Ordlek med långt hopp: stjärna och sund. Vad heter stjärnan som ligger närmast jorden?', 'Solen', r'\bsol', None)],
  fragetal=[None, 'Uppfinnaren fick stora uppdrag av en kung som stupade i Norge sjuttonhundraarton. Vilken kung?', None]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Säter-Hedemoraspåret. Tio resor genom södra Dalarna, från Östra Silvberg och Säterdalen till Garpenberg och Stjärnsund. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Säter-Hedemoraspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Säter-Hedemoraspåret.'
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

open(sys.argv[1], 'w').write('/* Säter–Hedemoraspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.SATERHEDEMORA_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
