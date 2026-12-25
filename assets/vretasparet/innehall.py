# Vretaspåret: allt innehåll på ett ställe. Skriver assets/vretasparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='hammarskog', plats='Hammarskogs herrgård', ratt=r'hammarskog',
  steg=[
   (10, 'Gården vi söker fick sitt namn på 1500-talet, när namnen på två ägor skrevs ihop. Över porten sitter än i dag ett adelspars vapen.',
        'Gården vi söker fick sitt namn på femtonhundratalet, när namnen på två ägor skrevs ihop. Över porten sitter än i dag ett adelspars vapen.'),
   (8, 'Huvudbyggnaden restes 1655 efter en brand. När det brann igen i slutet av 1700-talet rev ägaren ladugården för att få tegel till taket.',
       'Huvudbyggnaden restes sextonhundrafemtiofem efter en brand. När det brann igen i slutet av sjuttonhundratalet rev ägaren ladugården för att få tegel till taket.'),
   (6, '1963 köpte Uppsala stad egendomen, för att Uppsalaborna skulle få nära ut i naturen. Sedan 2018 är området naturreservat.',
       'Nittonhundrasextiotre köpte Uppsala stad egendomen, för att Uppsalaborna skulle få nära ut i naturen. Sedan tjugohundraarton är området naturreservat.'),
   (4, 'Här finns kafé, snickeri och naturskola. Platsen ligger vid Dalbyviken, ungefär en mil sydväst om Uppsala.', None),
   (2, 'Namnet börjar med ett verktyg som man slår i spik med, och slutar bland träden. Vi söker herrgården.', None)],
  fragor=[
   ('Vad hette gården innan den fick sitt nuvarande namn?', 'Hammarby', r'hammarby', None),
   ('Vilket år köpte Uppsala stad Hammarskog?', '1963', r'1963|sextiotre|\b63\b', 'nittonhundrasextiotre'),
   ('Ordlek: byt slutet på Hammarskog och få efternamnet på en svensk generalsekreterare i FN, som växte upp på Uppsala slott. Vad hette han i förnamn?', 'Dag (Hammarskjöld)', r'\bdag\b', 'Dag. Dag Hammarskjöld')]),

 dict(id='lurbo', plats='Lurbo bro', ratt=r'lurbo',
  steg=[
   (10, 'Det vi söker finns utritat redan på en karta från 1635. Namnet kommer från ett torp på Övernäs ägor.',
        'Det vi söker finns utritat redan på en karta från sextonhundratrettiofem. Namnet kommer från ett torp på Övernäs ägor.'),
   (8, 'Här har byggts nytt mer än en gång: 1922 till 1923, och det som står här i dag är från 1979.',
       'Här har byggts nytt mer än en gång: nittonhundratjugotvå till tjugotre, och det som står här i dag är från nittonhundrasjuttionio.'),
   (6, 'Under oss rinner Hågaån. Strax intill har det legat både kvarn och tegelbruk.', None),
   (4, 'Hit leder en tre kilometer lång strandpromenad från Skarholmen, längs Vårdsätraviken och ån. Busshållplatsen heter som platsen.', None),
   (2, 'Namnet börjar som en kort tupplur, och det vi söker tar oss torrskodda över ån.', None)],
  fragor=[
   ('Vilken å rinner under Lurbo bro?', 'Hågaån', r'haga', None),
   ('Från vilket år är bron som står här i dag?', '1979', r'1979|sjuttionio|sjuttinio|\b79\b', 'nittonhundrasjuttionio'),
   ('Ordlek: en lur är också ett blåsinstrument. Vilket träds bark görs en näverlur av?', 'Björk', r'bjork', None)]),

 dict(id='dalbykyrka', plats='Dalby kyrka', ratt=r'dalby.*kyrk|kyrk.*dalby',
  steg=[
   (10, 'Vi söker en byggnad där en baron år 1659 lät bygga ett stjärnvälvt rum, som också blev gravplats åt hans släkt.',
        'Vi söker en byggnad där en baron år sextonhundrafemtionio lät bygga ett stjärnvälvt rum, som också blev gravplats åt hans släkt.'),
   (8, 'Här inne hänger ett krucifix från tidigt 1300-tal, och i en av väggarna sitter en runsten inmurad.',
       'Här inne hänger ett krucifix från tidigt trettonhundratal, och i en av väggarna sitter en runsten inmurad.'),
   (6, 'Under putsen finns målningar från slutet av 1400-talet. De tillskrivs Albertus Pictor och hans verkstad.',
       'Under putsen finns målningar från slutet av fjortonhundratalet. De tillskrivs Albertus Pictor och hans verkstad.'),
   (4, 'Byggnaden ligger på en udde i Ekoln och delar namn med både socknen och viken nedanför.', None),
   (2, 'Namnet är en dal och en by. Och huset är ett Guds hus.', None)],
  fragor=[
   ('Vilken adelsätt från Hammarskog har sitt gravkor i Dalby kyrka?', 'Posse', r'posse', None),
   ('Vilken medeltida målare och hans verkstad tillskrivs kalkmålningarna?', 'Albertus Pictor', r'albert|pictor', None),
   ('Ordlek: en by är inte bara en samling gårdar. Vad betyder ordet by ute till sjöss?', 'En vindstöt', r'vind|blas|storm', None)]),

 dict(id='bodarna', plats='Bodarna', ratt=r'bodarna|bodar',
  steg=[
   (10, 'Vi söker en plats som en gång var en del av den gamla gården Näs, som delades i fyra.', None),
   (8, 'Vägen hit från kyrkan anlades först 1917.', 'Vägen hit från kyrkan anlades först nittonhundrasjutton.'),
   (6, 'I viken nedanför har militären övat rodd, och hästar har fått simma.', None),
   (4, 'Det som länge var ett sommarstugeområde har i dag omkring 170 bofasta, med utsikt över Näsviken.',
       'Det som länge var ett sommarstugeområde har i dag omkring hundrasjuttio bofasta, med utsikt över Näsviken.'),
   (2, 'Namnet är flera små förrådshus, i bestämd form.', None)],
  fragor=[
   ('Vilket år anlades vägen till Bodarna?', '1917', r'1917|nittonhundrasjutton|\b17\b', 'nittonhundrasjutton'),
   ('Från vilken kyrka drogs vägen till Bodarna?', 'Uppsala-Näs kyrka', r'\bnas\b|naskyrk', None),
   ('Ordlek: vad kallas platsen dit korna förr vallades på sommarbete? Ordet slutar på bod.', 'Fäbod', r'fabod|fa bod', None)]),

 dict(id='vretaudd', plats='Vreta udd', ratt=r'vreta.*udd|udd.*vreta',
  steg=[
   (10, 'Platsen vi söker upptäcktes av kanotister från Uppsala omkring 1916 och blev deras utflyktsmål.',
        'Platsen vi söker upptäcktes av kanotister från Uppsala omkring nittonhundrasexton och blev deras utflyktsmål.'),
   (8, 'På 1930-talet köpte en Nobelpristagare i kemi en tomt här. Han skänkte sedan området till universitetet.',
       'På nittonhundratrettiotalet köpte en Nobelpristagare i kemi en tomt här. Han skänkte sedan området till universitetet.'),
   (6, 'En sägen berättar om ett brudfölje på väg från Dalby kyrka som överraskades av storm utanför. Fjorton ska ha drunknat.', None),
   (4, 'Här växer ek och hassel, på våren doftar det av ramslök, och från de släta hällarna badar man i Dalbyviken.', None),
   (2, 'Naturreservatet har samma namn som villaområdet intill, med ett tillägg: här sticker landet ut i vattnet.', None)],
  fragor=[
   ('Vilken Nobelpristagare köpte tomt på Vreta udd?', 'The Svedberg', r'svedberg', None),
   ('Vilken vårväxt med smak av vitlök är udden känd för?', 'Ramslök', r'ramsl', None),
   ('Ordlek: vad betyder det gamla ordet vret?', 'En liten inhägnad åker', r'aker|akrar|gard|ang\b|angar|inhagn|falt|hage|odling', None)]),

 dict(id='stabby', plats='Stabby', ratt=r'stabby',
  steg=[
   (10, 'Byn vi söker nämns första gången 1292, då en man av ätten Ängel skänkte en gård här till kyrkan.',
        'Byn vi söker nämns första gången tolvhundranittiotvå, då en man av ätten Ängel skänkte en gård här till kyrkan.'),
   (8, 'Från vägskälet syns en storhög, en av traktens väldiga ättehögar.', None),
   (6, 'Hit till vägskälet kördes mjölken från Vreta med häst och vagn, när den inte längre gick med ångbåt.', None),
   (4, 'Byn ligger omkring åtta kilometer söder om Uppsala, i Uppsala-Näs socken, och har en namne inne i staden.', None),
   (2, 'Namnet börjar som en stab och slutar på by.', None)],
  fragor=[
   ('Vilken ätt tillhörde mannen som skänkte en gård i Stabby till kyrkan?', 'Ängel', r'angel', None),
   ('Ungefär hur många kilometer söder om Uppsala ligger byn?', 'Åtta', r'atta|\b8\b', None),
   ('Ordlek: kasta om bokstäverna i ordet stab och få det material av lindens innerbark som man förr gjorde rep och mattor av.', 'Bast', r'\bbast', None)]),

 dict(id='dalkarlskarret', plats='Dalkarlskärret', ratt=r'dalkarl|dal karl',
  steg=[
   (10, 'På platsen vi söker brukar isen vara den första naturis som plogas i hela kommunen.', None),
   (8, 'Här står två torn, men ingen bor i dem. De som kliver upp har kikare med sig.', None),
   (6, 'En koloni skrattmåsar håller låda här om våren, och sothönsen simmar i vasskanten.', None),
   (4, 'Från busshållplatsen Vreta västra är det en kilometers promenad hit, och till Hammarskogs herrgård är det en och en halv.', None),
   (2, 'Namnet är karlar från Dalarna och en våtmark.', None)],
  fragor=[
   ('Vilken måsfågel har en koloni i Dalkarlskärret?', 'Skrattmås', r'skrattmas|skratt mas', None),
   ('Hur många fågeltorn står vid kärret?', 'Två', r'tva|\b2\b', None),
   ('Ordlek: dalkarlarna hjälpte Gustav Vasa. I vilken stad går Vasaloppet i mål?', 'Mora', r'\bmora', None)]),

 dict(id='ytternas', plats='Ytternäs', ratt=r'ytternas|ytter nas',
  steg=[
   (10, 'I byn vi söker hade Uppsala domkyrka en landbo kring år 1500. Sedan tog Gustav Vasa över.',
        'I byn vi söker hade Uppsala domkyrka en landbo kring år femtonhundra. Sedan tog Gustav Vasa över.'),
   (8, 'Från 1850-talet brukades jorden tillsammans med Hammarskog, under en kammarherre.',
       'Från artonhundrafemtiotalet brukades jorden tillsammans med Hammarskog, under en kammarherre.'),
   (6, 'Här finns Ormkällan, och torpet Grönviken som byggdes 1929.', 'Här finns Ormkällan, och torpet Grönviken som byggdes nittonhundratjugonio.'),
   (4, 'Tillsammans med grannen Vreta bildar byn en tätort med knappt 800 invånare.', 'Tillsammans med grannen Vreta bildar byn en tätort med knappt åttahundra invånare.'),
   (2, 'Namnet säger att vi är längst ut på näset.', None)],
  fragor=[
   ('Vad heter torpet i Ytternäs som byggdes 1929?', 'Grönviken', r'gronvik|gron vik', None),
   ('Den gamla gården Näs delades i Bodarna, Prästgården, Ytternäs och en fjärde del. Vilken?', 'Övernäs', r'overnas|over nas', None),
   ('Ordlek: var på planen spelar en ytter i fotboll eller handboll?', 'Längs kanten', r'kant|ving|sida|flank|ytterst', None)],
  fragetal=['Vad heter torpet i Ytternäs som byggdes nittonhundratjugonio?', None, None]),

 dict(id='dalbyviken', plats='Dalbyviken', ratt=r'dalbyvik|dalby vik',
  steg=[
   (10, 'Vi söker ett vatten där en å med nästan samma namn mynnar.', None),
   (8, 'Från fågeltornet här kan man få se svanar, knipa och brun kärrhök, och höra rördrommen.', None),
   (6, 'Om vintern plogas en skridskobana här. Vissa år går den att följa ända till Skarholmen.', None),
   (4, 'Vattnet är en del av Ekoln. På stranden ligger Hammarskogs herrgård, och ett bad.', None),
   (2, 'Namnet är socknens namn och ett kort ord för bukt.', None)],
  fragor=[
   ('Vilken fjärd i Mälaren är Dalbyviken en del av?', 'Ekoln', r'ekoln', None),
   ('Vilken rovfågel kan man få se från fågeltornet?', 'Brun kärrhök', r'karrhok|karr hok', None),
   ('Ordlek: byt första bokstaven i ordet vik och få en fisk.', 'Sik', r'\bsik', None)]),

 dict(id='vreta', plats='Vreta', ratt=r'^(?!.*udd).*vreta',
  steg=[
   (10, 'På gården i byn vi söker satt på 1300-talet en häradshövding med tillnamnet Mulle.',
        'På gården i byn vi söker satt på trettonhundratalet en häradshövding med tillnamnet Mulle.'),
   (8, 'Byns torp var en gång soldattorp. Där firas midsommar med flera hundra besökare.', None),
   (6, 'Härifrån fraktades mjölken med ångbåt. Bryggan låg vid Vasstigen.', None),
   (4, 'Villaägareföreningen antog sina stadgar i april 1945, och tomterna ska vara minst 3 000 kvadratmeter.',
       'Villaägareföreningen antog sina stadgar i april nittonhundrafyrtiofem, och tomterna ska vara minst tretusen kvadratmeter.'),
   (2, 'Namnet betyder små inhägnade åkrar, och vi har redan besökt udden med samma namn. Här slutar resan.', None)],
  fragor=[
   ('Vad hette den siste soldaten på Vreta torp? Namnet låter som ett ord för ilska.', 'Wred', r'\bwred|\bvred', None),
   ('Vilket år antog villaägareföreningen sina stadgar?', '1945', r'1945|fyrtiofem|\b45\b', 'nittonhundrafyrtiofem'),
   ('Ordlek: kasta om bokstäverna i Vreta och få en prydlig stapel, till exempel av ved.', 'Trave', r'trave', None)]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Vretaspåret. Tio resor i trakten kring Vreta, Ytternäs, Stabby, Bodarna, Hammarskog, Lurbo och Dalby. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Vretaspåret.'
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

open(sys.argv[1], 'w').write('/* Vretaspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.VRETA_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
