# Nackaspåret: allt innehåll på ett ställe. Skriver assets/nackasparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='hellasgarden', plats='Hellasgården', ratt=r'hellas',
  steg=[
   (10, 'Platsen vi söker har fått sitt namn av en idrottsklubb, som i sin tur lånade det från antikens Grekland.', None),
   (8, 'Klubben grundades 1899 av en präst på Södermalm, och medlemmarna kallades Pastorns gossar.',
       'Klubben grundades artonhundranittionio av en präst på Södermalm, och medlemmarna kallades Pastorns gossar.'),
   (6, 'Här finns motionsspår, skidspår när vintern vill, och en bastu vid en sjö med branta klippor.', None),
   (4, 'Vinterbadarna hugger vak i Källtorpssjön. Vi är i Nackareservatet, en kort bussresa från Slussen.', None),
   (2, 'Namnet börjar som Grekland heter på grekiska, och slutar på gården.', None)],
  fragor=[
   ('Vilken gud härskade över havet i den grekiska mytologin?', 'Poseidon', r'poseidon', None),
   ('Vad heter bastu på finska? Ordet har spridit sig över hela världen.', 'Sauna', r'sauna', None),
   ('Ordlek med långt hopp: dela Hellas på mitten och läs det på engelska. Vilket band sjöng om en motorväg dit?', 'AC/DC (Highway to Hell)', r'ac ?dc', 'AC/DC. Låten heter Highway to Hell')]),

 dict(id='nackagard', plats='Nacka gård', ratt=r'nacka ?gard|nacka strom|nacka bruk',
  steg=[
   (10, 'Gården vi söker nämns första gången 1505. Femtio år senare lät kungen bygga en hammarsmedja här, där det smiddes lås, hästskor och rustningar.',
        'Gården vi söker nämns första gången femtonhundrafem. Femtio år senare lät kungen bygga en hammarsmedja här, där det smiddes lås, hästskor och rustningar.'),
   (8, 'Snart malde krutkvarnar i dalgången, och på 1620-talet kom två holländare och startade ett mässingsbruk.',
       'Snart malde krutkvarnar i dalgången, och på sextonhundratjugotalet kom två holländare och startade ett mässingsbruk.'),
   (6, 'Mjölet från kvarnarna fraktades över sjöarna till bagarna i Stockholm. Kvarnhjulen lever kvar i kommunens vapen.', None),
   (4, 'Dagens huvudbyggnad är från 1874, och ladugården intill har en vällingklocka på gaveln. Bruket vid strömmen gav en hel kommun dess namn.',
       'Dagens huvudbyggnad är från artonhundrasjuttiofyra, och ladugården intill har en vällingklocka på gaveln. Bruket vid strömmen gav en hel kommun dess namn.'),
   (2, 'Kommunen heter som gården. Lägg bara till ordet gård.', None)],
  fragor=[
   ('Vilken kung lät bygga hammarsmedjan på 1550-talet?', 'Gustav Vasa', r'vasa', None),
   ('Mässing är en legering av två metaller. Den ena är koppar. Vilken är den andra?', 'Zink', r'zink|zinc', None),
   ('Ordlek med långt hopp: Nacka var smeknamnet på en av Sveriges mest älskade idrottsmän, Lennart Skoglund. Vilken sport spelade han?', 'Fotboll', r'fotboll', None)],
  fragetal=['Vilken kung lät bygga hammarsmedjan på femtonhundrafemtiotalet?', None, None]),

 dict(id='jaktslottet', plats='Kristinas jaktslott vid Stora Sickla gård', ratt=r'jaktslott|sickla',
  steg=[
   (10, 'Huset vi söker finns inte längre. Gården det hörde till blev kronans vid mitten av 1500-talet och lydde länge under ett hospital.',
        'Huset vi söker finns inte längre. Gården det hörde till blev kronans vid mitten av femtonhundratalet och lydde länge under ett hospital.'),
   (8, 'På 1700-talet trycktes här mönster på bomullstyg. Huvudbyggnaden från samma århundrade stod kvar ända in på 1980-talet.',
       'På sjuttonhundratalet trycktes här mönster på bomullstyg. Huvudbyggnaden från samma århundrade stod kvar ända in på nittonhundraåttiotalet.'),
   (6, 'Ägorna blev industriområde, där det byggdes dieselmotorer och tryckluftsborrar.', None),
   (4, 'I dag handlar man där fabrikerna stod. Det vita huset låg ungefär där ett byggvaruhus ligger nu, i Sickla.', None),
   (2, 'I folkmun var det en drottnings jaktslott. Hon var dotter till Gustav den andre Adolf.', None)],
  fragor=[
   ('Ett tjugotal hus i Sverige kallas drottning Kristinas jaktslott. I vilken stad dog Kristina, år 1689?', 'Rom', r'\brom\b|\broma\b', None),
   ('Vilket företag, i dag världskänt för kompressorer, hade sina verkstäder i Sickla?', 'Atlas Copco', r'atlas|copco', None),
   ('Ordlek med långt hopp: Sickla rimmar på cykla. I vilken stad startar och slutar Vätternrundan?', 'Motala', r'motala', None)],
  fragetal=['Ett tjugotal hus i Sverige kallas drottning Kristinas jaktslott. I vilken stad dog Kristina, år sextonhundraåttionio?', None, None]),

 dict(id='svindersvik', plats='Svindersvik', ratt=r'svindersvik|svinders vik',
  steg=[
   (10, 'Sommarnöjet vi söker byggdes på 1740-talet åt en av Stockholms rikaste köpmän, som ägde tre järnbruk.',
        'Sommarnöjet vi söker byggdes på sjuttonhundrafyrtiotalet åt en av Stockholms rikaste köpmän, som ägde tre järnbruk.'),
   (8, 'Han var direktör i Ostindiska kompaniet, och huset räknas som ett av landets bäst bevarade från sin tid.', None),
   (6, 'I viken utanför har marinarkeologer undersökt ett skepp från 1600-talet.', 'I viken utanför har marinarkeologer undersökt ett skepp från sextonhundratalet.'),
   (4, 'Gården ägs av Nordiska museet och ligger vid en vik mellan Finnboda och Sickla.', None),
   (2, 'Namnet låter som om det svindlar, och slutar på vik.', None)],
  fragor=[
   ('Vad hette köpmannen som lät bygga Svindersvik?', 'Claes Grill', r'grill', None),
   ('Från vilken svensk stad seglade Ostindiska kompaniets skepp?', 'Göteborg', r'goteborg', None),
   ('Ordlek med långt hopp: det svindlar. Vem skrev romanen Svindlande höjder?', 'Emily Brontë', r'bront', None)]),

 dict(id='danvikshem', plats='Danvikshem', ratt=r'danvik',
  steg=[
   (10, 'Verksamheten vi söker flyttades hit på 1500-talet från en holme mitt i Stockholm, för att ta hand om stadens sjuka och fattiga.',
        'Verksamheten vi söker flyttades hit på femtonhundratalet från en holme mitt i Stockholm, för att ta hand om stadens sjuka och fattiga.'),
   (8, 'Av den gamla anläggningen står ett gulputsat hus från 1720-talet kvar.', 'Av den gamla anläggningen står ett gulputsat hus från sjuttonhundratjugotalet kvar.'),
   (6, 'På institutionens mark fick kvarnar och beckbruk slå sig ned, och där växte Nackas storindustrier fram.', None),
   (4, 'Den nya, borglika byggnaden med torn stod färdig 1915 och syns från varje Finlandsbåt på väg in mot Stockholm.',
       'Den nya, borglika byggnaden med torn stod färdig nittonhundrafemton och syns från varje Finlandsbåt på väg in mot Stockholm.'),
   (2, 'Det är ett hem för äldre, på berget ovanför Danviken.', None)],
  fragor=[
   ('Arkitekten bakom huset, Aron Johansson, ritade också en känd byggnad på Helgeandsholmen. Vilken?', 'Riksdagshuset', r'riksdag', None),
   ('Holmen som verksamheten flyttade från hette då Gråmunkeholmen. Vad heter den i dag?', 'Riddarholmen', r'riddarholm', None),
   ('Ordlek med långt hopp: nedanför ligger Danvikstull. Vilket brittiskt rockband med tvärflöjt har Tull som efternamn?', 'Jethro Tull', r'jethro', None)]),

 dict(id='nackastrand', plats='Nacka strand', ratt=r'nacka ?strand|augustendal',
  steg=[
   (10, 'Platsen vi söker hette förr Augustendal. På 1870-talet låg här ett femtontal sommarvillor vid vattnet.',
        'Platsen vi söker hette förr Augustendal. På artonhundrasjuttiotalet låg här ett femtontal sommarvillor vid vattnet.'),
   (8, 'Sedan kom industrin. Från sekelskiftet 1900 byggdes här motorer, i fabriker vid vattnet.',
       'Sedan kom industrin. Från sekelskiftet nittonhundra byggdes här motorer, i fabriker vid vattnet.'),
   (6, 'På 1990-talet tog kontor och bostäder över, med mässhall och båtbrygga.', 'På nittonhundranittiotalet tog kontor och bostäder över, med mässhall och båtbrygga.'),
   (4, 'Ute i vattnet står sedan 1995 en skulptur på en hög båge, där en gestalt sätter upp stjärnor på himlen.',
       'Ute i vattnet står sedan nittonhundranittiofem en skulptur på en hög båge, där en gestalt sätter upp stjärnor på himlen.'),
   (2, 'Namnet består av kommunens namn och ordet strand.', None)],
  fragor=[
   ('Vilken skulptör skapade verket på bågen, Gud Fader på himmelsbågen?', 'Carl Milles', r'milles', None),
   ('Skulpturen var tänkt som ett fredsmonument framför en världsorganisations högkvarter i New York. Vilken organisation?', 'FN', r'\bfn\b|forenta nationerna|\bun\b', 'F N, Förenta nationerna'),
   ('Ordlek med långt hopp: platsen hette Augustendal. Vilken August skrev Röda rummet?', 'August Strindberg', r'strindberg', None)]),

 dict(id='nyckelviken', plats='Nyckelviken', ratt=r'nyckelvik|nyckel vik',
  steg=[
   (10, 'Herrgården vi söker byggdes på 1740-talet som sommarnöje åt en direktör i Ostindiska kompaniet.',
        'Herrgården vi söker byggdes på sjuttonhundrafyrtiotalet som sommarnöje åt en direktör i Ostindiska kompaniet.'),
   (8, 'Hans släkt äger än i dag ett stort gods på andra sidan kommunen.', None),
   (6, 'Kommunen köpte egendomen för att göra den till friluftsområde, och i dag är den naturreservat.', None),
   (4, 'Här finns örtagård, kafé och en gård med får, getter och höns som barnen får hälsa på.', None),
   (2, 'Namnet börjar med något man låser upp dörren med, och slutar på viken.', None)],
  fragor=[
   ('Vad hette direktören som lät bygga herrgården? Efternamnet räcker.', 'Herman Petersen', r'peters', None),
   ('Från vilket land hämtade Ostindiska kompaniet sitt te och porslin?', 'Kina', r'kina|china', None),
   ('Ordlek med långt hopp: nyckel heter klav i notskrift. Vilken bokstav har den vanligaste klaven fått sitt namn av?', 'G (g-klav)', r'\bg\b|g ?klav|diskant', 'G. Den heter g-klav')]),

 dict(id='baggensstaket', plats='Baggensstäket', ratt=r'staket|skogso',
  steg=[
   (10, 'Platsen vi söker är ett smalt sund, där en avgörande strid stod en augustidag 1719.',
        'Platsen vi söker är ett smalt sund, där en avgörande strid stod en augustidag sjuttonhundranitton.'),
   (8, 'Ryska galärer hade bränt städer och gårdar längs kusten, och försökte nu ta sig in mot Stockholm bakvägen.', None),
   (6, 'Södermanlands regemente kom till undsättning i sista stund, under överste Rutger Fuchs.', None),
   (4, 'Sundet förbinder Baggensfjärden med Lännerstasundet. På Skogsö finns skansar och en minnessten.', None),
   (2, 'Namnet börjar på en bagge, och slutar som något man har runt tomten.', None)],
  fragor=[
   ('Vilken tsar styrde Ryssland när galärflottan härjade den svenska kusten?', 'Peter den store', r'peter', None),
   ('Vad kallas det långa krig, 1700 till 1721, som striden hörde till?', 'Stora nordiska kriget', r'nordiska', None),
   ('Ordlek med långt hopp: byt slutet på Baggen och få efternamnet på en hobbit. Vad heter han som hittade ringen i förnamn?', 'Bilbo (Baggins, på svenska Bagger)', r'bilbo', 'Bilbo. Bilbo Baggins')],
  fragetal=[None, 'Vad kallas det långa krig, sjuttonhundra till sjuttonhundratjugoett, som striden hörde till?', None]),

 dict(id='erstavik', plats='Erstavik', ratt=r'erstavik|ersta vik',
  steg=[
   (10, 'Godset vi söker har varit i samma släkts ägo sedan 1700-talet, och är det största privata markinnehavet i kommunen.',
        'Godset vi söker har varit i samma släkts ägo sedan sjuttonhundratalet, och är det största privata markinnehavet i kommunen.'),
   (8, 'Slottet stod färdigt 1765, efter ritningar av arkitekten Jean Eric Rehn.', 'Slottet stod färdigt sjuttonhundrasextiofem, efter ritningar av arkitekten Jean Eric Rehn.'),
   (6, 'Det är ett av landets sista fideikommiss, där egendomen ärvs odelad.', None),
   (4, 'Sörmlandsleden går genom skogarna här, och vid viken ligger ett omtyckt bad.', None),
   (2, 'Viken utanför har samma namn som godset. Det börjar på Ersta.', None)],
  fragor=[
   ('Vad kallas den som innehar ett fideikommiss?', 'Fideikommissarie', r'kommissarie', None),
   ('Sörmlandsleden börjar vid en tunnelbanestation i södra Stockholm. Vilken?', 'Björkhagen', r'bjorkhagen', None),
   ('Ordlek med långt hopp: erste betyder den förste på tyska. Vem var den förste människan på månen?', 'Neil Armstrong', r'armstrong', None)]),

 dict(id='saltsjobaden', plats='Saltsjöbaden', ratt=r'saltsjobad',
  steg=[
   (10, 'Orten vi söker grundades på 1890-talet av en bankir, som ville ge Stockholm en badort efter utländsk förebild.',
        'Orten vi söker grundades på artonhundranittiotalet av en bankir, som ville ge Stockholm en badort efter utländsk förebild.'),
   (8, 'Han lät bygga en egen järnväg dit. Den öppnade 1893, samma år som det stora hotellet vid vattnet.',
       'Han lät bygga en egen järnväg dit. Den öppnade artonhundranittiotre, samma år som det stora hotellet vid vattnet.'),
   (6, 'På hotellet skrev arbetsgivare och fackföreningar 1938 under ett avtal som präglade svensk arbetsmarknad i årtionden.',
       'På hotellet skrev arbetsgivare och fackföreningar nittonhundratrettioåtta under ett avtal som präglade svensk arbetsmarknad i årtionden.'),
   (4, 'På en höjd står ett observatorium från 1931, och vid vattnet ligger ett klassiskt friluftsbad.',
       'På en höjd står ett observatorium från nittonhundratrettioett, och vid vattnet ligger ett klassiskt friluftsbad.'),
   (2, 'Namnet lovar både salt sjö och bad.', None)],
  fragor=[
   ('Vilken bankirfamilj grundade orten?', 'Wallenberg', r'wallenberg|vallenberg', None),
   ('Avtalet från 1938 slöts mellan arbetsgivarnas SAF och en facklig organisation. Vilken?', 'LO', r'\blo\b|landsorganisationen', 'L O, Landsorganisationen'),
   ('Ordlek med långt hopp: salt i sjön. Vilken kemisk formel har vanligt koksalt?', 'NaCl (natriumklorid)', r'nacl|na cl|natriumklorid', 'N A C L, natriumklorid')],
  fragetal=[None, 'Avtalet från nittonhundratrettioåtta slöts mellan arbetsgivarnas S A F och en facklig organisation. Vilken?', None]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Nackaspåret. Tio resor genom Nacka, från Sickla och Hellasgården till Saltsjöbaden. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Nackaspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Nackaspåret.'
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

open(sys.argv[1], 'w').write('/* Nackaspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.NACKA_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
