# Fagerstaspåret: allt innehåll på ett ställe. Skriver assets/fagerstasparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='vad', plats='Vad', ratt=r'\bvad\b',
  steg=[
   (10, 'Orten vi söker ligger i Smedjebackens kommun, strax norr om gränsen mellan Västmanland och Dalarna.', None),
   (8, 'Den som paddlar Strömsholms kanal går gärna i land här, för att bada eller tälta ute på udden.', None),
   (6, 'Byn ligger vid Södra Barkens strand och har haft egen järnvägsstation på banan mot Ludvika.', None),
   (4, 'Namnet är ett gammalt ord för ett ställe där man kan ta sig över ett vattendrag till fots.', None),
   (2, 'Det stavas precis som svenskans vanligaste frågeord: tre bokstäver, och det börjar på V.', None)],
  fragor=[
   ('Sjön Barken delas i Norra och Södra Barken. Vilken ort ligger vid sundet mellan dem?', 'Söderbärke', r'soderbarke', None),
   ('Enligt Bibeln vadade ett helt folk torrskodda genom ett hav. Vilket hav?', 'Röda havet', r'roda', None),
   ('Ordlek med långt hopp: man kan också slå vad. I Jules Vernes roman slår Phileas Fogg vad om att resa jorden runt. På hur många dagar?', '80 dagar', r'80|attio', 'Åttio dagar')]),

 dict(id='semla', plats='Semla', ratt=r'semla|sembla',
  steg=[
   (10, 'Platsen vi söker hade traktens största järnbruk när Strömsholms kanal byggdes. Gruvorna här är kända sedan 1300-talet.',
        'Platsen vi söker hade traktens största järnbruk när Strömsholms kanal byggdes. Gruvorna här är kända sedan trettonhundratalet.'),
   (8, 'Här ligger kanalens översta sluss. När kungen for längs kanalen 1787 och gav slussarna namn, döpte han just den här efter sig själv.',
       'Här ligger kanalens översta sluss. När kungen for längs kanalen sjuttonhundraåttiosju och gav slussarna namn, döpte han just den här efter sig själv.'),
   (6, 'Bruket var ett av tre som så småningom gick upp i Fagersta bruk.', None),
   (4, 'Platsen ligger i norra delen av Fagersta, där båtklubben har sin hamn strax ovanför slussen.', None),
   (2, 'Den heter som bakverket med mandelmassa och grädde, som vi äter på fettisdagen.', None)],
  fragor=[
   ('Vilken kung gav slussen i Semla sitt eget namn?', 'Gustav III', r'gusta[vf] ?(iii|3|den tredje|tredje)', 'Gustav den tredje'),
   ('Enligt traditionen dog en svensk kung 1771 efter en måltid som slutade med semlor i varm mjölk. Vilken kung?', 'Adolf Fredrik', r'adolf fredri[kc]', None),
   ('Ordlek med långt hopp: en semla i varm mjölk kallas hetvägg. Vilket brittiskt band gav 1979 ut albumet The Wall, Väggen?', 'Pink Floyd', r'pink ?floyd|floyd', None)],
  fragetal=[None, 'Enligt traditionen dog en svensk kung sjuttonhundrasjuttioett efter en måltid som slutade med semlor i varm mjölk. Vilken kung?',
            'Ordlek med långt hopp: en semla i varm mjölk kallas hetvägg. Vilket brittiskt band gav nittonhundrasjuttionio ut albumet The Wall, Väggen?']),

 dict(id='fagersta', plats='Fagersta', ratt=r'fagersta|fadhersta',
  steg=[
   (10, 'Redan på 1400-talet nämns en hytta på platsen vi söker. Det äldsta bevarade dokumentet om bruket är ett tillstånd från 1611.',
        'Redan på fjortonhundratalet nämns en hytta på platsen vi söker. Det äldsta bevarade dokumentet om bruket är ett tillstånd från sextonhundraelva.'),
   (8, 'Från 1882 arbetade här en överingenjör som uppfann ett sätt att mäta hur hårt ett material är. Metoden visades på världsutställningen i Paris år 1900.',
       'Från artonhundraåttiotvå arbetade här en överingenjör som uppfann ett sätt att mäta hur hårt ett material är. Metoden visades på världsutställningen i Paris år nittonhundra.'),
   (6, 'Bruket blev aktiebolag 1873. I dag tillverkas här rostfritt stål och verktyg av hårdmetall.',
       'Bruket blev aktiebolag artonhundrasjuttiotre. I dag tillverkas här rostfritt stål och verktyg av hårdmetall.'),
   (4, 'Orten blev stad 1944, när brukssamhället slogs ihop med grannen vid järnvägsstationen.',
       'Orten blev stad nittonhundrafyrtiofyra, när brukssamhället slogs ihop med grannen vid järnvägsstationen.'),
   (2, 'Stadens namn börjar som ett gammalt ord för vacker, och slutar på sta.', None)],
  fragor=[
   ('Vad hette ingenjören, vars hårdhetsmått fortfarande bär hans namn?', 'Johan August Brinell', r'brinell|brinel', None),
   ('Vilket rockband från Fagersta, i svartvita kostymer, slog igenom med Hate to Say I Told You So?', 'The Hives', r'hives', None),
   ('Ordlek med långt hopp: fager betyder skön. Vem är den andra huvudpersonen i sagan om Skönheten?', 'Odjuret', r'odjur', None)]),

 dict(id='vastanfors', plats='Västanfors', ratt=r'vastanfors|vestanfors|vastan fors',
  steg=[
   (10, 'På 1300-talet hette byn vi söker bara Fors, och ägdes av en riddare av ätten Natt och Dag.',
        'På trettonhundratalet hette byn vi söker bara Fors, och ägdes av en riddare av ätten Natt och Dag.'),
   (8, 'År 1611 anlades ett bruk med herrgård på åns västra strand. Hyttan revs i slutet av 1920-talet.',
       'År sextonhundraelva anlades ett bruk med herrgård på åns västra strand. Hyttan revs i slutet av nittonhundratjugotalet.'),
   (6, 'Herrgårdens flyglar är i dag hembygdsgård, alldeles vid Kronprinsessan Victorias sluss.', None),
   (4, 'Kyrkan från 1830 är byggd i nord-sydlig riktning, och stationen här heter Fagersta central.',
       'Kyrkan från artonhundratrettio är byggd i nord-sydlig riktning, och stationen här heter Fagersta central.'),
   (2, 'Namnet säger var bruket låg: västan om forsen.', None)],
  fragor=[
   ('Författaren till Krakel Spektakel föddes här 1919. Vad hette han?', 'Lennart Hellsing', r'hellsing|helsing', None),
   ('Rune Lindström, född här 1916, skrev ett skådespel som Alf Sjöberg gjorde film av 1942. Vad heter det?', 'Himlaspelet', r'himlaspel', None),
   ('Ordlek med långt hopp: västan är vinden från väster. Vilken västernhjälte red genom Den gode, den onde, den fule, fast han heter öst i efternamn?', 'Clint Eastwood', r'eastwood|clint', None)],
  fragetal=['Författaren till Krakel Spektakel föddes här nittonhundranitton. Vad hette han?',
            'Rune Lindström, född här nittonhundrasexton, skrev ett skådespel som Alf Sjöberg gjorde film av nittonhundrafyrtiotvå. Vad heter det?', None]),

 dict(id='amanningen', plats='Åmänningen', ratt=r'amanning',
  steg=[
   (10, 'Sjön vi söker är Västmanlands största, om man räknar bort Mälaren och Hjälmaren. Till skillnad från dem ligger den helt inom landskapet.', None),
   (8, 'På bottnen ligger malm, som människor förr hämtade upp från flotte om sommaren och genom vakar om vintern.', None),
   (6, 'Vintertid kördes malm på släde över isen här, och sommartid seglade malmjakter över till kajen i Västansjö.', None),
   (4, 'Strömsholms kanals farled går genom sjön, förbi Ängelsberg och ner mot Virsbo.', None),
   (2, 'Namnet låter som en suck över att karlarna är borta: Å, män, ingen.', 'Namnet låter som en suck över att karlarna är borta. Å. Män. Ingen.')],
  fragor=[
   ('Vilken å, som Strömsholms kanal följer, rinner genom sjön på väg mot Mälaren?', 'Kolbäcksån', r'kolback', None),
   ('Ur sjömalm får man järn. Vilken kemisk beteckning har järn i periodiska systemet?', 'Fe', r'^fe$|\bfe\b', 'F E, av latinets ferrum'),
   ('Ordlek med långt hopp: inte en man i sikte. Vilken grupp sjöng Gimme! Gimme! Gimme! A Man After Midnight?', 'ABBA', r'abba', None)]),

 dict(id='vastervala', plats='Västervåla', ratt=r'vastervala|vaster vala|vestervala',
  steg=[
   (10, 'Kyrkbyn vi söker har haft egen kyrka och präst sedan 1400-talet, men socknen var från början annex under Norberg.',
        'Kyrkbyn vi söker har haft egen kyrka och präst sedan fjortonhundratalet, men socknen var från början annex under Norberg.'),
   (8, 'Enligt sägnen bestämdes kyrkplatsen av ett kors, som fastnade i en rishög.', None),
   (6, 'Kyrkans stentorn från slutet av 1700-talet är äldre än långhuset. Dagens kyrka invigdes 1893.',
       'Kyrkans stentorn från slutet av sjuttonhundratalet är äldre än långhuset. Dagens kyrka invigdes artonhundranittiotre.'),
   (4, 'Socknen ligger i Fagersta kommun, vid Åmänningens östra sida, och rymmer både ett världsarv och ugnar från järnåldern.', None),
   (2, 'Namnet börjar på Väster och slutar på våla. Byter man väderstreck hamnar man i en ort i norra Uppland.', None)],
  fragor=[
   ('Kyrkan hör till ett stift med domkyrka i en stad vid Mälaren. Vilken stad?', 'Västerås', r'vasteras', None),
   ('Dagens kyrka invigdes 1893. Vilken kung regerade Sverige då?', 'Oscar II', r'os[ck]ar ?(ii|2|den andre|andre)', 'Oscar den andre'),
   ('Ordlek med långt hopp: våla låter nästan som volare, känt från en italiensk schlager. Vad betyder volare?', 'Att flyga', r'flyg', None)],
  fragetal=[None, 'Dagens kyrka invigdes artonhundranittiotre. Vilken kung regerade Sverige då?', None]),

 dict(id='engelsberg', plats='Engelsbergs bruk', ratt=r'engelsberg|angelsberg|englesberg',
  steg=[
   (10, 'Enligt traditionen byggde en tysk bergsman en hytta här på 1300-talet, mellan två sjöar. Platsen fick sitt namn efter honom.',
        'Enligt traditionen byggde en tysk bergsman en hytta här på trettonhundratalet, mellan två sjöar. Platsen fick sitt namn efter honom.'),
   (8, 'År 1681 tog en häradshövding över och byggde ut bruket, som under 1700-talet räknades till världens modernaste.',
       'År sextonhundraåttioett tog en häradshövding över och byggde ut bruket, som under sjuttonhundratalet räknades till världens modernaste.'),
   (6, 'Herrgården är från 1746, och två runda torn av slaggsten byggdes som lusthus och avträde.',
       'Herrgården är från sjuttonhundrafyrtiosex, och två runda torn av slaggsten byggdes som lusthus och avträde.'),
   (4, 'Driften lades ned 1919, men vattenhjul, bläster och hammare går fortfarande att köra.',
       'Driften lades ned nittonhundranitton, men vattenhjul, bläster och hammare går fortfarande att köra.'),
   (2, 'Sedan 1993 är bruket världsarv. Namnet börjar som en ängel, fast med E, och slutar på bergs bruk.',
       'Sedan nittonhundranittiotre är bruket världsarv. Namnet börjar som en ängel, fast med E, och slutar på bergs bruk.')],
  fragor=[
   ('Bergsmannen som gav platsen dess namn ska ha varit farfar till en upprorsledare på 1430-talet. Vilken?', 'Engelbrekt Engelbrektsson', r'engelbre[kc]', None),
   ('Vilken FN-organisation beslutar om världsarvslistan?', 'Unesco', r'unesco', None),
   ('Ordlek med långt hopp: änglarnas stad heter Los Angeles. Vilket basketlag därifrån har fått sitt namn efter sjöar?', 'Los Angeles Lakers', r'lakers', None)],
  fragetal=['Bergsmannen som gav platsen dess namn ska ha varit farfar till en upprorsledare på fjortonhundratrettiotalet. Vilken?', 'Vilken F N-organisation beslutar om världsarvslistan?', None]),

 dict(id='oljeon', plats='Oljeön', ratt=r'oljeo|olje o|barro|oljefabrik|oljeraff',
  steg=[
   (10, 'Fabrikören bakom platsen vi söker började på fastlandet. Den fabriken brann ned efter ett blixtnedslag, och han räddade sig genom att hoppa i sjön.', None),
   (8, 'Därför byggde han nytt ute på Barrön. Tillverkningen kom i gång 1875.', 'Därför byggde han nytt ute på Barrön. Tillverkningen kom i gång artonhundrasjuttiofem.'),
   (6, 'Här gjordes lysolja som lyste upp stugor och fabriker, och smörjolja åt industrin. Raffineringen upphörde 1902.',
       'Här gjordes lysolja som lyste upp stugor och fabriker, och smörjolja åt industrin. Raffineringen upphörde nittonhundratvå.'),
   (4, 'Båten Petrolia går hit från bryggan vid Ängelsbergs station. Anläggningen räknas som världens äldsta bevarade i sitt slag.', None),
   (2, 'Ön har fått sitt namn efter det som raffinerades här: olja.', None)],
  fragor=[
   ('Lysoljan hette fotogen. Vad kallas fotogen i USA?', 'Kerosene', r'k[ea]rosen|kerosin', None),
   ('I vilken amerikansk delstat borrades den första kommersiella oljekällan, år 1859?', 'Pennsylvania', r'penn?s[yi]lvania', None),
   ('Ordlek med långt hopp: olja heter oil på engelska. Vad heter Karl-Alfreds flickvän, hon som på engelska heter Olive Oyl?', 'Olivia', r'olivia', None)],
  fragetal=[None, 'I vilken amerikansk delstat borrades den första kommersiella oljekällan, år artonhundrafemtionio?', None]),

 dict(id='dunshammar', plats='Dunshammar', ratt=r'dunshammar|duns hammar|dunshamar',
  steg=[
   (10, 'Platsen vi söker undersöktes av arkeologer 1969 och 1970, och igen 1985. De hittade ugnar och en kolningsgrop.',
        'Platsen vi söker undersöktes av arkeologer nittonhundrasextionio och nittonhundrasjuttio, och igen nittonhundraåttiofem. De hittade ugnar och en kolningsgrop.'),
   (8, 'Dateringarna visar att här framställdes järn mellan 200-talet och 700-talet, ur malm från sjöbottnen.',
       'Dateringarna visar att här framställdes järn mellan tvåhundratalet och sjuhundratalet, ur malm från sjöbottnen.'),
   (6, 'Malmen var rik på fosfor och fick rostas först. Under århundradena blev det sammanlagt sex till sju ton järn.', None),
   (4, 'Blästerugnarna ligger kvar på sin ursprungliga plats vid Åmänningens östra strand, 300 meter in på en skogsstig. Hembygdsföreningen har ett litet museum.',
       'Blästerugnarna ligger kvar på sin ursprungliga plats vid Åmänningens östra strand, tre hundra meter in på en skogsstig. Hembygdsföreningen har ett litet museum.'),
   (2, 'Namnet börjar som fjädrarna i ett täcke, och slutar på hammar.', None)],
  fragor=[
   ('Vilken förhistorisk period kom närmast före järnåldern?', 'Bronsåldern', r'brons', None),
   ('Vad kallas restprodukten, ofta glasig och svart eller blågrön, som blir över när man framställer järn?', 'Slagg', r'slagg|slag\b', None),
   ('Ordlek med långt hopp: stryk dunet och behåll hammaren. Vilken rappare i mycket vida byxor bad oss att inte röra, i U Can’t Touch This?', 'MC Hammer', r'hammer', None)]),

 dict(id='trummelsberg', plats='Trummelsberg', ratt=r'trumm?elsberg|trumm?els berg|trumm?elsbo',
  steg=[
   (10, 'Bruket vi söker grundades 1622 av en bergsman, som gav det sitt eget efternamn.',
        'Bruket vi söker grundades sextonhundratjugotvå av en bergsman, som gav det sitt eget efternamn.'),
   (8, 'Det låg i skogarna väster om Åmänningen, mellan sjöarna Dammen och Stora Kedjen.', None),
   (6, 'År 1865 började bruket byggas upp på nytt, med rostugn, ångmaskinshus, kolhus och klensmedja.',
       'År artonhundrasextiofem började bruket byggas upp på nytt, med rostugn, ångmaskinshus, kolhus och klensmedja.'),
   (4, 'I dag återstår höga pelare av slaggsten efter kolhuset, och vandringsleden Bruksleden går förbi.', None),
   (2, 'Namnet börjar nästan som en trumma, trummels, och slutar på berg.', None)],
  fragor=[
   ('Vad kallas den höga ugn där järnmalm smälts till tackjärn?', 'Masugn', r'masugn|mas ugn', None),
   ('Träkol gjordes i en mila. Vad kallas den som byggde och vaktade milan?', 'Kolare', r'kolare|kolaren', None),
   ('Ordlek med långt hopp: trummel låter som trummor. Vad hette trummisen i The Beatles?', 'Ringo Starr', r'ringo|starr|starkey', None)]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Fagerstaspåret. Tio resor längs Strömsholms kanal, från Vad vid Barken, genom Fagersta och Västanfors, till Västervåla. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Fagerstaspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Fagerstaspåret.'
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

open(sys.argv[1], 'w').write('/* Fagerstaspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.FAGERSTA_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
