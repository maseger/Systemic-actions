# Lidingöspåret: allt innehåll på ett ställe. Skriver assets/lidingosparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='bron', plats='Lidingöbron', ratt=r'bron\b|\bbro\b|lidingobro',
  steg=[
   (10, 'Den första på platsen blev klar 1803. Den flöt på vattnet, var nästan 800 meter lång och betalades med avgifter.',
        'Den första på platsen blev klar artonhundratre. Den flöt på vattnet, var nästan åttahundra meter lång och betalades med avgifter.'),
   (8, 'Före den fick man ta roddfärjan. Initiativet kom från en fabrikör som ägde en av öns stora gårdar.', None),
   (6, '1925 kom en efterföljare i stål, med både bilar och spår. Den revs 2023.',
       'Nittonhundratjugofem kom en efterföljare i stål, med både bilar och spår. Den revs tjugohundratjugotre.'),
   (4, 'Den stora från 1971 är 997 meter lång. 2022 fick den ett mindre syskon för spårvagn, cyklar och gående.',
       'Den stora från nittonhundrasjuttioett är niohundranittiosju meter lång. Tjugohundratjugotvå fick den ett mindre syskon för spårvagn, cyklar och gående.'),
   (2, 'Den leder från Ropsten ut till ön, och heter som ön.', None)],
  fragor=[
   ('Vad heter sundet som bron går över?', 'Lilla Värtan', r'vartan', None),
   ('Vad heter spårvägen som går över till ön?', 'Lidingöbanan', r'lidingobana', None),
   ('Ordlek med långt hopp: bro heter bridge på engelska. Vilken duo sjöng om en bro över mörka vatten?', 'Simon & Garfunkel', r'garfunkel', 'Simon and Garfunkel')]),

 dict(id='millesgarden', plats='Millesgården', ratt=r'milles',
  steg=[
   (10, 'Ett nygift konstnärspar köpte en vildvuxen klippa här strax efter sekelskiftet 1900, med tall, björk och en liten damm.',
        'Ett nygift konstnärspar köpte en vildvuxen klippa här strax efter sekelskiftet nittonhundra, med tall, björk och en liten damm.'),
   (8, 'Huset stod klart 1908. Sedan byggdes platsen ut i ett halvsekel tillsammans med en halvbror som var arkitekt.',
       'Huset stod klart nittonhundraåtta. Sedan byggdes platsen ut i ett halvsekel tillsammans med en halvbror som var arkitekt.'),
   (6, 'Mellan 1931 och 1950 bodde paret i USA, där han var professor vid en konstakademi i Michigan.',
       'Mellan nittonhundratrettioett och nittonhundrafemtio bodde paret i USA, där han var professor vid en konstakademi i Michigan.'),
   (4, '1936 blev platsen en stiftelse och en gåva till svenska folket. Skulpturerna står på terrasser högt över vattnet i Herserud.',
       'Nittonhundratrettiosex blev platsen en stiftelse och en gåva till svenska folket. Skulpturerna står på terrasser högt över vattnet i Herserud.'),
   (2, 'Skulptören hette Carl i förnamn, och platsen heter som han med ordet gården efter.', None)],
  fragor=[
   ('Vad hette Carl Milles hustru, som själv var konstnär?', 'Olga', r'olga', None),
   ('Vilken havsgud står som fontän av Milles på Götaplatsen i Göteborg?', 'Poseidon', r'poseidon', None),
   ('Ordlek med långt hopp: ta bort ett l i Milles och få en jazzlegend. Vilket instrument spelade Miles Davis?', 'Trumpet', r'trumpet', None)]),

 dict(id='kyrkan', plats='Lidingö kyrka', ratt=r'kyrka',
  steg=[
   (10, 'Byggnaden vi söker hade en föregångare från senmedeltiden, ett kapell helgat åt Sankta Anna.', None),
   (8, 'Den byggdes av gråsten mellan 1617 och 1623. Byggherrar var ett riksråd på ett gods på fastlandet och hans maka Ebba Grip.',
       'Den byggdes av gråsten mellan sextonhundrasjutton och sextonhundratjugotre. Byggherrar var ett riksråd på ett gods på fastlandet och hans maka Ebba Grip.'),
   (6, 'Runt den står en krans av tjugofyra lindar, planterade 1810. Smidesstaketet köptes från Ulriksdals slott.',
       'Runt den står en krans av tjugofyra lindar, planterade artonhundratio. Smidesstaketet köptes från Ulriksdals slott.'),
   (4, 'Den ligger på en höjd vid öns gamla sockencentrum, intill Hersby gård, och har gett viken nedanför dess namn.', None),
   (2, 'Det är öns äldsta kyrka, och den heter som ön.', None)],
  fragor=[
   ('Vilken adelssläkt på Djursholm lät bygga kyrkan? Riksrådet hette Svante i förnamn.', 'Banér', r'baner', None),
   ('Vilken kung regerade Sverige 1623, när kyrkan invigdes?', 'Gustav II Adolf', r'gustav (ii|2|den andre) adolf|gustav adolf|gustaf (ii|2) adolf', 'Gustav den andre Adolf'),
   ('Ordlek med långt hopp: runt kyrkan står lindar. Vilken Lind kallades den svenska näktergalen?', 'Jenny Lind', r'jenny', None)],
  fragetal=[None, 'Vilken kung regerade Sverige sextonhundratjugotre, när kyrkan invigdes?', None]),

 dict(id='aga', plats='AGA-fabriken i Skärsätra', ratt=r'\baga\b|dalenum|gasaccumulator',
  steg=[
   (10, 'Företaget vi söker flyttade hit 1912 från Nacka, där det hade startat åtta år tidigare.',
        'Företaget vi söker flyttade hit nittonhundratolv från Nacka, där det hade startat åtta år tidigare.'),
   (8, 'Affärsidén byggde på fyrar som tände och släckte sig själva, drivna med acetylengas.', None),
   (6, 'Chefen förlorade synen i en explosion samma år som flytten, men ledde företaget i tjugofem år till.', None),
   (4, 'Arbetarna kom de första åren med båt till Larsbergs brygga. Bostäderna i Bergsätra byggdes för de anställda.', None),
   (2, 'Tre bokstäver, kända från en spis. Chefen hette Gustaf Dalén.', None)],
  fragor=[
   ('Vilket pris fick Gustaf Dalén 1912?', 'Nobelpriset i fysik', r'nobel', None),
   ('Vad kallas Daléns uppfinning som släckte fyren när solen gick upp?', 'Solventilen', r'solventil', None),
   ('Ordlek med långt hopp: AGA blir AGA även baklänges. Vad kallas ett ord som är likadant åt båda håll?', 'Palindrom', r'palindrom', None)],
  fragetal=['Vilket pris fick Gustaf Dalén nittonhundratolv?', None, 'Ordlek med långt hopp: A G A blir A G A även baklänges. Vad kallas ett ord som är likadant åt båda håll?']),

 dict(id='kappsta', plats='Kappsta', ratt=r'kappsta|kapsta',
  steg=[
   (10, 'Platsen vi söker var ett av öns första sommarställen, på en tomt om sex och en halv hektar.', None),
   (8, 'Huset brann ner 1933. Husgrunden finns kvar, och trädgårdarna från sekelskiftet har vuxit igen.',
       'Huset brann ner nittonhundratrettiotre. Husgrunden finns kvar, och trädgårdarna från sekelskiftet har vuxit igen.'),
   (6, 'I dag är det ett naturreservat på södra delen av ön, med lövlundar, klippor och vasstränder.', None),
   (4, 'På husgrunden står en attachéväska i brons, på gatstenar från ett getto.', None),
   (2, 'Här föddes Raoul Wallenberg 1912. Namnet börjar som ett ytterplagg.', 'Här föddes Raoul Wallenberg nittonhundratolv. Namnet börjar som ett ytterplagg.')],
  fragor=[
   ('I vilken huvudstad räddade Raoul Wallenberg tusentals människor 1944?', 'Budapest', r'budapest', None),
   ('Vilket yrke var Raoul Wallenberg utbildad till?', 'Arkitekt', r'arkitekt', None),
   ('Ordlek med långt hopp: kappa är också en grekisk bokstav. Vilken bokstav kommer närmast efter den i det grekiska alfabetet?', 'Lambda', r'lambda|lamda', None)],
  fragetal=['I vilken huvudstad räddade Raoul Wallenberg tusentals människor nittonhundrafyrtiofyra?', None, None]),

 dict(id='langangen', plats='Långängens gård', ratt=r'langang',
  steg=[
   (10, 'Gården vi söker nämns första gången 1379, då som ett torp.', 'Gården vi söker nämns första gången trettonhundrasjuttionio, då som ett torp.'),
   (8, 'De faluröda gårdsbyggnaderna är från årtiondena kring 1800.', 'De faluröda gårdsbyggnaderna är från årtiondena kring artonhundra.'),
   (6, 'Staden tog över den förfallna gården 1942, rustade husen och höll markerna öppna.',
       'Staden tog över den förfallna gården nittonhundrafyrtiotvå, rustade husen och höll markerna öppna.'),
   (4, 'I dag är huvudbyggnaden kafé, mitt i öns stora naturreservat, mellan Hustegafjärden och Stockbysjön.', None),
   (2, 'Namnet beskriver en äng som inte är kort.', None)],
  fragor=[
   ('Falu rödfärg görs av en restprodukt från en gruva. Vilken metall bröt man där?', 'Koppar', r'koppar', None),
   ('Gården nämns på 1300-talet. Vad kallas pesten som drabbade Sverige vid mitten av det århundradet?', 'Digerdöden', r'digerdod', None),
   ('Ordlek med långt hopp: lång som i Långstrump. Vad heter Pippis häst?', 'Lilla Gubben', r'lilla gubben', None)],
  fragetal=[None, 'Gården nämns på trettonhundratalet. Vad kallas pesten som drabbade Sverige vid mitten av det århundradet?', None]),

 dict(id='elfvik', plats='Elfviks gård', ratt=r'elfvik|alvvik|alvik|elvvik|elvik',
  steg=[
   (10, 'Gården vi söker nämns redan 1381 och friköptes 1774.', 'Gården vi söker nämns redan trettonhundraåttioett och friköptes sjuttonhundrasjuttiofyra.'),
   (8, 'En av ägarna, fabrikören Lars Fresk, låg bakom öns första förbindelse med fastlandet.', None),
   (6, 'Kring 1900 byggdes ett ekotempel ute på udden. Lindallén och landskapet runt gården bär ännu drag av 1700-talet.',
       'Kring nittonhundra byggdes ett ekotempel ute på udden. Lindallén och landskapet runt gården bär ännu drag av sjuttonhundratalet.'),
   (4, 'Staden köpte gården 1946. Det är i dag det enda verksamma jordbruket på ön.', 'Staden köpte gården nittonhundrafyrtiosex. Det är i dag det enda verksamma jordbruket på ön.'),
   (2, 'Namnet börjar som ett sagoväsen på engelska och slutar på vik.', None)],
  fragor=[
   ('Vilket gods på fastlandet ägde länge stora delar av Lidingö?', 'Djursholm', r'djursholm', None),
   ('Gården friköptes 1774. Vilken kung regerade Sverige då?', 'Gustav III', r'gustav (iii|3|den tredje)|gustaf (iii|3)', 'Gustav den tredje'),
   ('Ordlek med långt hopp: elf är engelska för alv. Vad heter alven med pilbågen i Sagan om ringen?', 'Legolas', r'legolas', None)],
  fragetal=[None, 'Gården friköptes sjuttonhundrasjuttiofyra. Vilken kung regerade Sverige då?', None]),

 dict(id='fagelo', plats='Fågelöudde', ratt=r'fagelo',
  steg=[
   (10, 'Platsen vi söker skänktes till staden 1932 av ägaren till en stor gård.', 'Platsen vi söker skänktes till staden nittonhundratrettiotvå av ägaren till en stor gård.'),
   (8, 'Den blev en av öns allmänna badplatser.', None),
   (6, '1967 startade den första damklassen i öns stora lopp härifrån, 15,8 kilometer från målet.',
       'Nittonhundrasextiosju startade den första damklassen i öns stora lopp härifrån, femton komma åtta kilometer från målet.'),
   (4, 'Den ligger längst ut i öster, i skärgårdsterräng. Grannen är en banks kursgård.', None),
   (2, 'Namnet har tre delar: något med vingar, en ö och en udde.', None)],
  fragor=[
   ('Vilken bank äger kursgården Södergarn intill?', 'Handelsbanken', r'handelsbank|\bshb\b', None),
   ('Vilken fågel är Sveriges nationalfågel?', 'Koltrasten', r'koltrast', None),
   ('Ordlek med långt hopp: från fågel till Fågel Fenix. Ur vad föds den på nytt?', 'Askan', r'\bask', None)]),

 dict(id='boson', plats='Bosön', ratt=r'boson',
  steg=[
   (10, 'På platsen vi söker låg länge ett lantbruk med stall, loge och smedja. Kvar finns bara en kvarn.', None),
   (8, '1938 köptes marken av ett förbund, och året därpå grundades verksamheten.',
       'Nittonhundratrettioåtta köptes marken av ett förbund, och året därpå grundades verksamheten.'),
   (6, 'Lokalerna är döpta efter kvinnor och män som har fått bragdmedaljen.', None),
   (4, 'Landslag har träningsläger här, och det finns en idrottshögskola. Stigarna går längs Askrikefjärden.', None),
   (2, 'Namnet låter som att bo vid en sjö, fast utan j.', None)],
  fragor=[
   ('Vilket förbund äger Bosön?', 'Riksidrottsförbundet', r'riksidrott|\brf\b', None),
   ('Vilken tidning delar ut bragdmedaljen?', 'Svenska Dagbladet', r'svenska dagbladet|\bsvd\b|svenskan', None),
   ('Ordlek med långt hopp: ta bort prickarna i Bosön och få en partikel. Vilken boson hittades vid CERN 2012?', 'Higgsbosonen', r'higgs', None)],
  fragetal=[None, None, 'Ordlek med långt hopp: ta bort prickarna i Bosön och få en partikel. Vilken boson hittades vid CERN tjugohundratolv?']),

 dict(id='gronsta', plats='Grönsta gärde', ratt=r'gronsta',
  steg=[
   (10, 'Det som slutar på platsen vi söker hölls första gången den 10 oktober 1965. 644 hade anmält sig, och 512 tog sig hela vägen.',
        'Det som slutar på platsen vi söker hölls första gången den tionde oktober nittonhundrasextiofem. Sexhundrafyrtiofyra hade anmält sig, och femhundratolv tog sig hela vägen.'),
   (8, 'Initiativtagarna drömde om ett Vasalopp utan skidor, ett långlopp där alla kunde vara med.', None),
   (6, 'Sedan 1966 börjar det hela vid Koltorps gärde, tre mil härifrån.', 'Sedan nittonhundrasextiosex börjar det hela vid Koltorps gärde, tre mil härifrån.'),
   (4, 'Den som kommer hit har just klarat Abborrbacken. 1982 utsågs loppet till världens största terränglopp.',
       'Den som kommer hit har just klarat Abborrbacken. Nittonhundraåttiotvå utsågs loppet till världens största terränglopp.'),
   (2, 'Här ligger Lidingöloppets mål. Namnet börjar på en färg och slutar på gärde.', None)],
  fragor=[
   ('Vilket land har flest segrar i herrarnas tre mil i Lidingöloppet?', 'Kenya', r'kenya', None),
   ('Hur många kilometer är ett maratonlopp, avrundat till hela kilometer?', '42', r'\b42\b|fyrtiotva', 'Fyrtiotvå'),
   ('Ordlek med långt hopp: det är inte lätt att vara grön. Vilken groda i Mupparna sjöng det?', 'Kermit', r'kermit', None)]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Lidingöspåret. Tio resor över Lidingö, från bron och Millesgården till Elfvik och Fågelöudde. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Lidingöspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Lidingöspåret.'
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

open(sys.argv[1], 'w').write('/* Lidingöspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.LIDINGO_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
