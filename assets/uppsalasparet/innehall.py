# Uppsalaspåret: allt innehåll på ett ställe. Skriver assets/uppsalasparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='gamlauppsala', plats='Gamla Uppsala', ratt=r'gamla uppsala|uppsala hogar|hogarna|kungshog',
  steg=[
   (10, 'Enligt en tysk krönikör på 1070-talet samlades svearna på platsen vi söker vart nionde år, för att offra vid ett tempel med tre gudabilder.',
        'Enligt en tysk krönikör på tiohundrasjuttiotalet samlades svearna på platsen vi söker vart nionde år, för att offra vid ett tempel med tre gudabilder.'),
   (8, 'År 1164 fick Sverige sin första ärkebiskop, och han höll till här. Drygt hundra år senare flyttade ärkesätet en halv mil söderut.',
       'År elvahundrasextiofyra fick Sverige sin första ärkebiskop, och han höll till här. Drygt hundra år senare flyttade ärkesätet en halv mil söderut.'),
   (6, 'Kyrkan står kvar, mycket mindre än den en gång var. Bredvid ligger en hög med platt topp, där det ska ha hållits ting.', None),
   (4, 'Tre väldiga gravhögar från 500- och 600-talen reser sig på åsen. På värdshuset intill har man serverat mjöd sedan 1890-talet.',
       'Tre väldiga gravhögar från femhundra- och sexhundratalen reser sig på åsen. På värdshuset intill har man serverat mjöd sedan artonhundranittiotalet.'),
   (2, 'Namnet är stadens eget, med ordet gamla framför.', None)],
  fragor=[
   ('Vad hette den tyske krönikören som beskrev templet?', 'Adam av Bremen', r'adam|bremen', None),
   ('Vilken helgonkungs reliker förvarades här fram till 1273?', 'Erik den helige', r'erik', None),
   ('Ordlek med långt hopp: på engelska blir gamla old. I vilken stad ligger fotbollsarenan Old Trafford?', 'Manchester', r'manchester', None)],
  fragetal=[None, 'Vilken helgonkungs reliker förvarades här fram till tolvhundrasjuttiotre?', None]),

 dict(id='domkyrkan', plats='Uppsala domkyrka', ratt=r'domkyrk|katedral',
  steg=[
   (10, 'Bygget vi söker påbörjades omkring 1270 och tog över hundrafemtio år, försenat av pengabrist, kyla och pest.',
        'Bygget vi söker påbörjades omkring tolvhundrasjuttio och tog över hundrafemtio år, försenat av pengabrist, kyla och pest.'),
   (8, 'Väggarna är av tegel som slogs nära byggplatsen, men pelarna längst fram är av kalksten från Gotland.', None),
   (6, 'Den brann svårt 1702, och fick sina höga, spetsiga spiror först vid en ombyggnad på 1880-talet.',
       'Den brann svårt sjuttonhundratvå, och fick sina höga, spetsiga spiror först vid en ombyggnad på artonhundraåttiotalet.'),
   (4, 'Här kröntes kungar, och här vilar Gustav Vasa. Byggnaden är exakt lika hög som den är lång: 118,7 meter.',
       'Här kröntes kungar, och här vilar Gustav Vasa. Byggnaden är exakt lika hög som den är lång: hundraarton komma sju meter.'),
   (2, 'Det är ärkebiskopens kyrka, mitt i staden. Sådana kyrkor börjar på dom.', None)],
  fragor=[
   ('Sveriges största kyrkklocka hänger i norra tornet och väger över sju ton. Vad kallas den?', 'Storan', r'storan', None),
   ('Vilken arkitekt ledde ombyggnaden på 1880-talet? Han satte också sin prägel på domkyrkan i Lund.', 'Helgo Zettervall', r'zetterval|setterval', None),
   ('Ordlek med långt hopp: på tyska heter en sådan kyrka Dom, och den mest kända står i Köln. Vilken flod rinner förbi den?', 'Rhen', r'rhen|rhein|rhine', None)],
  fragetal=[None, 'Vilken arkitekt ledde ombyggnaden på artonhundraåttiotalet? Han satte också sin prägel på domkyrkan i Lund.', None]),

 dict(id='gustavianum', plats='Gustavianum', ratt=r'gustavian',
  steg=[
   (10, 'Huset vi söker byggdes på 1620-talet och är sitt universitets äldsta bevarade byggnad.',
        'Huset vi söker byggdes på sextonhundratjugotalet och är sitt universitets äldsta bevarade byggnad.'),
   (8, 'I fem år var det stängt för renovering. I juni 2024 öppnade det igen, med ny kopparkupol.',
       'I fem år var det stängt för renovering. I juni tjugohundratjugofyra öppnade det igen, med ny kopparkupol.'),
   (6, 'Högst upp på taket sitter en glob som också är ett solur, målad med äkta bladguld.', None),
   (4, 'Under kupolen finns en anatomisk teater från 1660-talet, där tvåhundra åskådare kunde stå och se på när kroppar dissekerades.',
       'Under kupolen finns en anatomisk teater från sextonhundrasextiotalet, där tvåhundra åskådare kunde stå och se på när kroppar dissekerades.'),
   (2, 'I dag är det universitetets museum. Namnet är latin och hedrar kung Gustav den andre Adolf.', None)],
  fragor=[
   ('Vilken professor lät bygga den anatomiska teatern?', 'Olof Rudbeck (den äldre)', r'rudbeck', 'Olof Rudbeck den äldre'),
   ('Museets mest kända föremål är ett konstskåp fullt av lönnfack och kuriosa. Efter vilken tysk stad är det uppkallat?', 'Augsburg', r'augsburg', None),
   ('Ordlek med långt hopp: kupolen. Världens mest berömda tegelkupol ritades av Brunelleschi. I vilken italiensk stad står den?', 'Florens', r'florens|firenze|florence', None)]),

 dict(id='carolina', plats='Carolina Rediviva', ratt=r'carolina|karolina|rediviva',
  steg=[
   (10, 'Huset vi söker togs i bruk 1841 och var till en början också universitetets huvudbyggnad, med högtidssal och paradtrappa.',
        'Huset vi söker togs i bruk artonhundrafyrtioett och var till en början också universitetets huvudbyggnad, med högtidssal och paradtrappa.'),
   (8, 'Arkitekten hette Carl Fredrik Sundvall. Platsen valdes av Karl den fjortonde Johan, redan när han var kronprins.', None),
   (6, 'Varje sista april samlas tusentals studenter i backen nedanför, för att ta på sig sina vita mössor.', None),
   (4, 'Här förvaras en handskrift från 500-talet, skriven med silverbläck på purpurfärgat pergament.',
       'Här förvaras en handskrift från femhundratalet, skriven med silverbläck på purpurfärgat pergament.'),
   (2, 'Det är universitetsbiblioteket. Namnet är latin: ett kvinnonamn, följt av ordet för återuppstånden.', None)],
  fragor=[
   ('På vilket utdött språk är Silverbibeln skriven?', 'Gotiska', r'gotisk|gothic', None),
   ('Vilken rikskansler skänkte Silverbibeln till universitetet 1669?', 'Magnus Gabriel De la Gardie', r'gardie', None),
   ('Ordlek med långt hopp: Carolina finns också i USA, i en nordlig och en sydlig upplaga. I den nordliga gjorde två bröder världens första motorflygning 1903. Vad hette de i efternamn?', 'Wright', r'wright', None)],
  fragetal=[None, 'Vilken rikskansler skänkte Silverbibeln till universitetet sextonhundrasextionio?',
            'Ordlek med långt hopp: Carolina finns också i USA, i en nordlig och en sydlig upplaga. I den nordliga gjorde två bröder världens första motorflygning nittonhundratre. Vad hette de i efternamn?']),

 dict(id='slottet', plats='Uppsala slott', ratt=r'slott|vasaborg',
  steg=[
   (10, 'Bygget vi söker beordrades 1549 som en fästning efter italiensk förebild, och till byggmaterial togs ärkebiskopens gamla borg.',
        'Bygget vi söker beordrades femtonhundrafyrtionio som en fästning efter italiensk förebild, och till byggmaterial togs ärkebiskopens gamla borg.'),
   (8, 'År 1567 mördades här en adelsman och två av hans söner, på order av en kung som höll på att förlora förståndet.',
       'År femtonhundrasextiosju mördades här en adelsman och två av hans söner, på order av en kung som höll på att förlora förståndet.'),
   (6, 'I Rikssalen lade en drottning ned sin krona 1654.', 'I Rikssalen lade en drottning ned sin krona sextonhundrafemtiofyra.'),
   (4, 'Det brann 1702, och sten från ruinen togs till kungens nya bygge i Stockholm. I dag finns här landshövdingens bostad och stadens konstmuseum.',
       'Det brann sjuttonhundratvå, och sten från ruinen togs till kungens nya bygge i Stockholm. I dag finns här landshövdingens bostad och stadens konstmuseum.'),
   (2, 'Det ligger högt på åsen, stort och rosa, med runda torn. Kungar bor i sådana.', None)],
  fragor=[
   ('Vilken kung lät påbörja bygget 1549?', 'Gustav Vasa', r'vasa', None),
   ('Vad kallas morden 1567, efter släkten som drabbades?', 'Sturemorden', r'sture', None),
   ('Ordlek med långt hopp: i schack finns ett drag där kungen och ett torn byter plats, på engelska castling. Vad heter draget på svenska?', 'Rockad', r'rockad|rokad', None)],
  fragetal=['Vilken kung lät påbörja bygget femtonhundrafyrtionio?', 'Vad kallas morden femtonhundrasextiosju, efter släkten som drabbades?', None]),

 dict(id='fyrisan', plats='Fyrisån', ratt=r'fyris',
  steg=[
   (10, 'Det vi söker hette länge något annat. Sitt nuvarande namn fick det på 1600-talet, efter ett slagfält i de isländska sagorna.',
        'Det vi söker hette länge något annat. Sitt nuvarande namn fick det på sextonhundratalet, efter ett slagfält i de isländska sagorna.'),
   (8, 'År 1841 byggdes ett fall som stängde vägen för vandrande fisk. Först i vår tid fick den hotade aspen en väg förbi.',
       'År artonhundrafyrtioett byggdes ett fall som stängde vägen för vandrande fisk. Först i vår tid fick den hotade aspen en väg förbi.'),
   (6, 'På valborg 1975 gav sig två studenter ut här i en gummibåt, efter ett vad om en smörgås och en kopp varm choklad.',
       'På valborg nittonhundrasjuttiofem gav sig två studenter ut här i en gummibåt, efter ett vad om en smörgås och en kopp varm choklad.'),
   (4, 'Sedan dess åker hemmabyggda flottar utför fallen varje sista april, inför en jublande stad.', None),
   (2, 'Det är ån som rinner genom staden. Namnet börjar nästan som siffran fyra.', None)],
  fragor=[
   ('I vilken vik av Mälaren mynnar ån?', 'Ekoln', r'ekoln', None),
   ('Vad kallades ån innan den bytte namn? Det är också namnet på en stad med silvergruva i Västmanland.', 'Sala (Salaån)', r'\bsala', 'Sala. Den hette Salaån'),
   ('Ordlek med långt hopp: stryk slutet på Fyris och få en fyr. Antikens mest berömda fyr stod på ön Faros. Utanför vilken stad?', 'Alexandria', r'alexandria', None)]),

 dict(id='ekebybruk', plats='Ekeby bruk', ratt=r'ekeby',
  steg=[
   (10, 'Företaget vi söker bildades i januari 1886. Råvaran låg i marken på den egna tomten: lera.',
        'Företaget vi söker bildades i januari artonhundraåttiosex. Råvaran låg i marken på den egna tomten: lera.'),
   (8, 'Först blev det tegel och kakel. Mellan 1910 och 1945 tillverkades här kakelugnar.',
       'Först blev det tegel och kakel. Mellan nittonhundratio och nittonhundrafyrtiofem tillverkades här kakelugnar.'),
   (6, 'Sedan kom konstnärer som Vicke Lindstrand, Ingrid Atterberg och Mari Simmulson. I dag jagar samlare deras vaser och fat.', None),
   (4, 'Inget av den gamla tillverkningen finns kvar, men i de gamla fabrikskvarteren säljs fortfarande kakel.', None),
   (2, 'Namnet börjar med ett träd som bär ollon, följt av by, och slutar på bruk.', None)],
  fragor=[
   ('Vicke Lindstrand är mest känd för ett annat material än keramik, hos Orrefors och Kosta. Vilket?', 'Glas', r'glas', None),
   ('Koncernen kom till slut att äga Sveriges äldsta porslinsfabrik, grundad 1726. Vad heter den?', 'Rörstrand', r'rorstrand', None),
   ('Ordlek med långt hopp: Ekeby heter också herrgården där kavaljererna håller hov i en roman från 1891. Vem skrev den?', 'Selma Lagerlöf (Gösta Berlings saga)', r'lagerlof', 'Selma Lagerlöf. Romanen är Gösta Berlings saga')],
  fragetal=[None, 'Koncernen kom till slut att äga Sveriges äldsta porslinsfabrik, grundad sjuttonhundratjugosex. Vad heter den?',
            'Ordlek med långt hopp: Ekeby heter också herrgården där kavaljererna håller hov i en roman från artonhundranittioett. Vem skrev den?']),

 dict(id='flogsta', plats='Flogsta', ratt=r'flogsta',
  steg=[
   (10, 'En varm sommardag 1975 föddes här en tradition, som sedan dess har spritt sig till studentområden i Lund, Linköping och Stockholm.',
        'En varm sommardag nittonhundrasjuttiofem föddes här en tradition, som sedan dess har spritt sig till studentområden i Lund, Linköping och Stockholm.'),
   (8, 'En av dem som var med från början säger att förebilden var en sång av Harry Belafonte.', None),
   (6, 'Området är en rad höghus fulla av studentkorridorer längs Sernanders väg. De syns på långt håll från väg 55.',
       'Området är en rad höghus fulla av studentkorridorer längs Sernanders väg. De syns på långt håll från väg femtiofem.'),
   (4, 'Varje kväll klockan tio öppnas fönstren, och studenterna vrålar rakt ut i natten.', None),
   (2, 'Vrålet har fått namn efter stadsdelen. Den börjar på flog, som i flög, och slutar på sta.', None)],
  fragor=[
   ('Rutger Sernander, som gatan heter efter, var professor vid universitetet. Vad forskade han om?', 'Växter (botanik, växtbiologi)', r'vaxt|botan', 'Växter. Han var botaniker'),
   ('Vrålet sägs vara ett sätt att skrika ut sin tentaångest. Vad heter Edvard Munchs berömda målning på samma tema?', 'Skriet', r'skri|scream', None),
   ('Ordlek med långt hopp: klockan tio på kvällen skrivs tjugotvå noll noll. Vilken roman av Joseph Heller har talet tjugotvå i titeln?', 'Moment 22', r'moment|catch', 'Moment tjugotvå')]),

 dict(id='kungsangen', plats='Kungsängen', ratt=r'kungsang',
  steg=[
   (10, 'Platsen vi söker har sedan medeltiden varit traktens stora ängsmark. Den översvämmas vår och höst, och torkar upp om sommaren.', None),
   (8, 'År 1742 hittades här för första gången en blomma, som hade smitit från en professors trädgård inne i staden.',
       'År sjuttonhundrafyrtiotvå hittades här för första gången en blomma, som hade smitit från en professors trädgård inne i staden.'),
   (6, 'Blomman kommer egentligen från flodstränder i södra Ryssland. Snart blev ängen ett utflyktsmål för stadens botanister.', None),
   (4, 'En majdag är ängen ett hav i lila och vitt. Ingen annanstans i Norden växer så många av Upplands landskapsblomma.', None),
   (2, 'Blomman har fått sitt namn av platsen: en äng som tillhörde kungen.', None)],
  fragor=[
   ('Kungsängsliljans kronblad har ett mönster som gör den lätt att känna igen. Vilket?', 'Rutigt (schackrutigt)', r'rut|schack', 'Rutigt, som ett schackbräde'),
   ('Reservatet sköts av ett universitet som har sitt säte i Ultuna, strax söderut. Vilket?', 'SLU, Sveriges lantbruksuniversitet', r'\bslu\b|lantbruksuniversitet', 'S L U, Sveriges lantbruksuniversitet'),
   ('Ordlek med långt hopp: en lilja och en kung. Vilket lands kungar hade gyllene liljor i sitt vapen?', 'Frankrike', r'frankrike|france', None)]),

 dict(id='hammarby', plats='Linnés Hammarby', ratt=r'hammarby',
  steg=[
   (10, 'Byn vi söker nämns första gången på 1300-talet. År 1758 köptes gården av en professor på femtioett år, som ville trygga sin familjs framtid.',
        'Byn vi söker nämns första gången på trettonhundratalet. År sjuttonhundrafemtioåtta köptes gården av en professor på femtioett år, som ville trygga sin familjs framtid.'),
   (8, 'De första somrarna bodde familjen i västra flygeln. Det röda huvudhuset, med tio rum och kök, stod klart 1762.',
       'De första somrarna bodde familjen i västra flygeln. Det röda huvudhuset, med tio rum och kök, stod klart sjuttonhundrasextiotvå.'),
   (6, 'På en höjd i parken byggde han 1769 ett litet stenhus utan eldstad åt sina samlingar. Mitt palats i himlen, kallade han det.',
       'På en höjd i parken byggde han sjuttonhundrasextionio ett litet stenhus utan eldstad åt sina samlingar. Mitt palats i himlen, kallade han det.'),
   (4, 'Arbetsrummets väggar tapetserade han med blomsterplanscher. Staten köpte gården 1879, och i dag är den kulturreservat.',
       'Arbetsrummets väggar tapetserade han med blomsterplanscher. Staten köpte gården artonhundrasjuttionio, och i dag är den kulturreservat.'),
   (2, 'Det är Carl von Linnés sommargård. Gårdens namn delar den med en fotbollsklubb från Stockholm.', None)],
  fragor=[
   ('Linné gav människan hennes vetenskapliga namn. Vilket?', 'Homo sapiens', r'homo|sapiens', None),
   ('En kejsarinna skänkte Linné en stor samling sibiriska växter, som planterades här. Vad hette hon?', 'Katarina den stora (Katarina II)', r'katarina|catherine|katharina', 'Katarina den stora av Ryssland'),
   ("Ordlek med långt hopp: börja med hammaren. Vilken rappare i säckiga byxor hade en världshit 1990 med U Can't Touch This?", 'MC Hammer', r'hammer', 'M C Hammer')],
  fragetal=[None, None, "Ordlek med långt hopp: börja med hammaren. Vilken rappare i säckiga byxor hade en världshit nittonhundranittio med U Can't Touch This?"]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Uppsalaspåret. Tio resor genom Uppsala, från högarna i Gamla Uppsala till Linnés Hammarby. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Uppsalaspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Uppsalaspåret.'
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

open(sys.argv[1], 'w').write('/* Uppsalaspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.UPPSALA_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
