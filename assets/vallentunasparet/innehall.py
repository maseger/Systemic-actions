# Vallentunaspåret: allt innehåll på ett ställe. Skriver assets/vallentunasparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='arkil', plats='Arkils tingstad', ratt=r'arkil|arkel|tingstad|tingsplats',
  steg=[
   (10, 'Platsen vi söker anlades på 1000-talet av tre bröder till minne av deras far. Något större minnesmärke skulle aldrig finnas, lät de hugga i sten.',
        'Platsen vi söker anlades på tiohundratalet av tre bröder till minne av deras far. Något större minnesmärke skulle aldrig finnas, lät de hugga i sten.'),
   (8, 'Fadern hette Ulf och hörde hemma i Skålhamra. Ristaren Gunnar har signerat den ena av platsens två runstenar.', None),
   (6, 'Här finns en fyrkantig stensättning med tio meters sida. Hit kom bygdens fria män för att döma och besluta.', None),
   (4, 'Den ligger i Bällsta vid Vallentunasjöns strand och är en av Runrikets nio platser. Senare lät Jarlabanke göra en egen.', None),
   (2, 'Namnet har två ord: ett mansnamn som börjar som ett pappersark, och ett gammalt ord för stället där tinget hölls.', None)],
  fragor=[
   ('Vad kallas vikingatidens runrad med sexton tecken, efter sina första runor?', 'Futharken', r'fu ?(th|t|d)?ark', None),
   ('Vad heter Islands parlament, som räknar sina anor från ett ting på 900-talet?', 'Alltinget', r'allting|alting|althing', None),
   ('Ordlek med långt hopp: från pappersark till Noaks ark. På vilket berg ska arken ha strandat?', 'Ararat', r'ararat', None)],
  fragetal=[None, 'Vad heter Islands parlament, som räknar sina anor från ett ting på niohundratalet?', None]),

 dict(id='kyrkan', plats='Vallentuna kyrka', ratt=r'vallentuna ?kyrk|^kyrkan?$',
  steg=[
   (10, 'Byggnaden vi söker invigdes en första oktober i slutet av 1100-talet. Dagen står i en handskrift på pergament, men året skrevs aldrig ner.',
        'Byggnaden vi söker invigdes en första oktober i slutet av elvahundratalet. Dagen står i en handskrift på pergament, men året skrevs aldrig ner.'),
   (8, 'Den var den största i sitt härad och den enda med torn. En ingång högt upp antyder att tornet också var byggt för försvar.', None),
   (6, '1856 slog blixten ner i tornspiran. Tak, valv och inredning förstördes, och allt byggdes upp igen på ett par år.',
       'Artonhundrafemtiosex slog blixten ner i tornspiran. Tak, valv och inredning förstördes, och allt byggdes upp igen på ett par år.'),
   (4, 'På 1930-talet hittades här en runsten med den äldsta kända slutrimmade versen. Utanför står en sten där Jarlabanke berättar att han ägde hela Täby.',
       'På nittonhundratrettiotalet hittades här en runsten med den äldsta kända slutrimmade versen. Utanför står en sten där Jarlabanke berättar att han ägde hela Täby.'),
   (2, 'Det är en kyrka vid sjöns norra ände, och den heter som kommunen.', None)],
  fragor=[
   ('Kyrkans kalendarium från 1198 brukar kallas Sveriges äldsta bok. På vilket museum i Stockholm finns det?', 'Historiska museet', r'historiska', None),
   ('Kyrkan restaurerades på 1930-talet av arkitekten Evert Milles. Vad hette hans halvbror, skulptören, i förnamn?', 'Carl', r'carl|karl', None),
   ('Ordlek med långt hopp: Vallentuna börjar som en val. Vad heter den vita valen i Herman Melvilles roman?', 'Moby Dick', r'moby', None)],
  fragetal=['Kyrkans kalendarium från elvahundranittioåtta brukar kallas Sveriges äldsta bok. På vilket museum i Stockholm finns det?',
            'Kyrkan restaurerades på nittonhundratrettiotalet av arkitekten Evert Milles. Vad hette hans halvbror, skulptören, i förnamn?', None]),

 dict(id='kvarnbadet', plats='Kvarnbadet', ratt=r'kvarnbad',
  steg=[
   (10, 'Platsen vi söker ägs av kommunen och är bara öppen från juni till augusti.', None),
   (8, 'Här finns en lift som hjälper den som sitter i rullstol ner i vattnet, och ramper fram till kiosken.', None),
   (6, 'Den största bassängen är femtio meter lång och uppvärmd. Den näst största mäter sjutton och en halv meter och används för simskola.', None),
   (4, 'Den ligger vid Kyrkvägen, vid Vallentunasjöns norra ände. De allra minsta har en egen plaskdamm.', None),
   (2, 'Namnet börjar med en byggnad där man mal säd och slutar med det man gör i vattnet.', None)],
  fragor=[
   ('Vilket av de fyra simsätten är det enda där man startar nere i vattnet?', 'Ryggsim', r'rygg', None),
   ('Vilken svensk simmare tog OS-guld på hundra meter fjärilsim i Rio 2016?', 'Sarah Sjöström', r'sjostrom|sarah', None),
   ('Ordlek med långt hopp: bad betyder dålig på engelska. Vilken artist gav ut albumet Bad 1987?', 'Michael Jackson', r'jackson', None)],
  fragetal=[None, 'Vilken svensk simmare tog OS-guld på hundra meter fjärilsim i Rio tjugohundrasexton?',
            'Ordlek med långt hopp: bad betyder dålig på engelska. Vilken artist gav ut albumet Bad nittonhundraåttiosju?']),

 dict(id='lindholmen', plats='Lindholmens gård', ratt=r'lindholm',
  steg=[
   (10, 'Gården vi söker nämns första gången 1365, som sätesgård för en häradshövding.',
        'Gården vi söker nämns första gången trettonhundrasextiofem, som sätesgård för en häradshövding.'),
   (8, 'Omkring 1450 byggdes ett stenhus på en kulle mellan två sjöar. Dagens huvudbyggnad är från 1884, ritad i nyrenässans.',
       'Omkring fjortonhundrafemtio byggdes ett stenhus på en kulle mellan två sjöar. Dagens huvudbyggnad är från artonhundraåttiofyra, ritad i nyrenässans.'),
   (6, 'Ätterna Natt och Dag, Banér och Brahe har ägt den. 1967 köptes den av Stockholms stad.',
       'Ätterna Natt och Dag, Banér och Brahe har ägt den. Nittonhundrasextiosju köptes den av Stockholms stad.'),
   (4, 'På kullen restes en minnessten den 12 maj 1866. Enligt traditionen föddes en blivande kung här 1496, men Rydboholm gör anspråk på samma ära.',
       'På kullen restes en minnessten den tolfte maj artonhundrasextiosex. Enligt traditionen föddes en blivande kung här fjortonhundranittiosex, men Rydboholm gör anspråk på samma ära.'),
   (2, 'Namnet börjar med ett lövträd, fortsätter med en liten ö och slutar på gård. Roslagsbanan stannar strax intill.', None)],
  fragor=[
   ('Gustav Vasa ska ha fötts på Lindholmen. I vilken domkyrka ligger han begravd?', 'Uppsala domkyrka', r'uppsala|upsala', None),
   ('Vilket datum valdes Gustav Vasa till kung 1523, en dag som nu är Sveriges nationaldag?', '6 juni', r'\b6 juni|sjatte juni|\b6 6\b|sjatte i sjatte', 'Sjätte juni'),
   ('Ordlek med långt hopp: mitt i Lindholmen gömmer sig Holme, nästan Holmes. På vilken gata bodde Sherlock Holmes?', 'Baker Street', r'baker', None)],
  fragetal=[None, 'Vilket datum valdes Gustav Vasa till kung femtonhundratjugotre, en dag som nu är Sveriges nationaldag?', None]),

 dict(id='granby', plats='Granbyhällen', ratt=r'granby',
  steg=[
   (10, 'Det vi söker beställdes av tre bröder, Häming, Själve och Johan, till minne av far, mor och en lång rad släktingar.', None),
   (8, 'Intill finns grunden efter en storgård. Det största huset var omkring fyrtio gånger fjorton meter.', None),
   (6, 'Mästaren hette Visäte, och han behövde 185 tecken för att få med alla namnen.',
       'Mästaren hette Visäte, och han behövde hundraåttiofem tecken för att få med alla namnen.'),
   (4, 'Den finns i Orkesta socken och är till ytan Upplands största runristning, huggen direkt i berget.', None),
   (2, 'Namnet börjar som ett barrträd, fortsätter med by och slutar på hällen.', None)],
  fragor=[
   ('Vid Orkesta kyrka står en runsten över Ulf, som tre gånger tog betalt i England för att inte plundra. Vad kallas den skatten?', 'Danagäld', r'danagald|danegald|danegeld|danagaeld', None),
   ('Vilken gud hängde enligt myten nio nätter i världsträdet för att lära sig runorna?', 'Oden', r'\boden|\bodin', None),
   ('Ordlek med långt hopp: gran som i Gran Canaria. Vad betyder gran på spanska?', 'Stor', r'\bstor', None)]),

 dict(id='karsta', plats='Kårsta station', ratt=r'karsta',
  steg=[
   (10, 'Platsen vi söker öppnade 1885, mitt på en linje som då fortsatte ytterligare fjorton kilometer norrut.',
        'Platsen vi söker öppnade artonhundraåttiofem, mitt på en linje som då fortsatte ytterligare fjorton kilometer norrut.'),
   (8, '1981 lades sträckan norrut ner, och året därpå revs rälsen. Banvallen ligger kvar.',
       'Nittonhundraåttioett lades sträckan norrut ner, och året därpå revs rälsen. Banvallen ligger kvar.'),
   (6, 'Även sista biten hit var dödsdömd, men räddades av att vägarna var för dåliga för ersättningsbussar.', None),
   (4, 'Spårvidden är 891 millimeter. Hit är det drygt 41 kilometer från Stockholms östra, och längre kommer man inte med linje 27.',
       'Spårvidden är åttahundranittioen millimeter. Hit är det drygt fyrtioen kilometer från Stockholms östra, och längre kommer man inte med linje tjugosju.'),
   (2, 'Det är Roslagsbanans nordligaste ändstation. Ortens namn börjar som en kår och slutar på sta.', None)],
  fragor=[
   ('Till vilken ort gick tågen vidare från Kårsta fram till 1981?', 'Rimbo', r'rimbo', None),
   ('Roslagsbanan har tre grenar. En slutar i Kårsta och en i Näsbypark. Var slutar den tredje?', 'Österskär', r'osterskar', None),
   ('Ordlek med långt hopp: kår som i scoutkår. Vad är scouternas valspråk?', 'Var redo', r'redo', None)],
  fragetal=['Till vilken ort gick tågen vidare från Kårsta fram till nittonhundraåttioett?', None, None]),

 dict(id='vada', plats='Vada sjökullar', ratt=r'sjokull|^vada',
  steg=[
   (10, 'På platsen vi söker finns drygt 110 gravar från yngre järnåldern.',
        'På platsen vi söker finns drygt hundratio gravar från yngre järnåldern.'),
   (8, 'Tre av dem är så stora att de syntes långt ut från båtarna på Långhundraleden, vattenvägen mellan Östersjön och Uppsala.', None),
   (6, 'I betesmarken växer backsippa, kattfot och fältgentiana, och området är utpekat som Natura 2000.',
       'I betesmarken växer backsippa, kattfot och fältgentiana, och området är utpekat som Natura tvåtusen.'),
   (4, 'De ligger på en höjdrygg vid Husaån, strax nordost om en liten medeltidskyrka som har samma förnamn.', None),
   (2, 'Namnet har två ord. Det första är det man gör till fots över ett grunt vattendrag, det andra är kullar vid en sjö.', None)],
  fragor=[
   ('Vad kallas de tre stora gravhögarna i Gamla Uppsala?', 'Kungshögarna', r'kungshog|uppsala hog|kungahog', None),
   ('Vilken blomma är Upplands landskapsblomma?', 'Kungsängslilja', r'kungsangslilj', None),
   ('Ordlek med långt hopp: Vada låter nästan som Darth Vader. Vad heter hans son?', 'Luke Skywalker', r'luke|skywalker', None)]),

 dict(id='brottby', plats='Brottby kvarn', ratt=r'brottby|skenkvarn',
  steg=[
   (10, 'Byggnaden vi söker är från 1870-talet och gick i pension redan i slutet av 1910-talet.',
        'Byggnaden vi söker är från artonhundrasjuttiotalet och gick i pension redan i slutet av nittonhundratiotalet.'),
   (8, 'Den är av en ovanlig typ, där hela huset vilar på en ring av rullar och vrids runt mot vinden.', None),
   (6, 'Vid en renovering kring 1990 fick den sex vingar. Mellan 2010 och 2015 lagades maskineriet, och den fick tillbaka alla åtta.',
       'Vid en renovering kring nittonhundranittio fick den sex vingar. Mellan tjugohundratio och tjugohundrafemton lagades maskineriet, och den fick tillbaka alla åtta.'),
   (4, 'Intill ligger hembygdsföreningens kvarnstuga, med kafé vissa söndagar. Orten ligger norr om Garnsviken.', None),
   (2, 'Det är en väderkvarn, och ortens namn börjar som det polisen utreder.', None)],
  fragor=[
   ('Vad kallas den vanligare typ av väderkvarn där bara toppen, hättan, vrids mot vinden?', 'Holländare', r'holland|hattkvarn', None),
   ('Vilket sädesslag mals till grahamsmjöl?', 'Vete', r'vete', None),
   ('Ordlek med långt hopp: Brottby börjar på brott. Vem skrev romanen Brott och straff?', 'Fjodor Dostojevskij', r'dosto', None)]),

 dict(id='osseby', plats='Össeby kyrkoruin', ratt=r'osseby|ossby|kyrkoruin|^ruin',
  steg=[
   (10, 'Byggnaden vi söker uppfördes på 1300-talet på en höjd vid en viks västra strand.',
        'Byggnaden vi söker uppfördes på trettonhundratalet på en höjd vid en viks västra strand.'),
   (8, '1838 slogs två socknar ihop, och grannen en knapp kilometer bort fick ta över. Dopfunten flyttades dit.',
       'Artonhundratrettioåtta slogs två socknar ihop, och grannen en knapp kilometer bort fick ta över. Dopfunten flyttades dit.'),
   (6, '1856 slog blixten ner, och den stängda byggnaden brann. Kvar blev bara murarna.',
       'Artonhundrafemtiosex slog blixten ner, och den stängda byggnaden brann. Kvar blev bara murarna.'),
   (4, 'Frivilliga och hembygdsföreningen har restaurerat murarna. Om sommaren hålls gudstjänster, dop och vigslar här under bar himmel.', None),
   (2, 'Det är en kyrka utan tak vid Garnsviken. Namnet börjar på Ö och slutar på ruin.', None)],
  fragor=[
   ('Garnsviken har förbindelse med havet genom en kanal i Åkersberga. Vad heter kanalen?', 'Åkers kanal', r'\bakers', None),
   ('Vad kallas en fristående ställning av trä där kyrkklockorna hänger?', 'Klockstapel', r'klockstap', None),
   ('Ordlek med långt hopp: från ruin till att bli ruinerad. I vilket brädspel kan man bli ruinerad av ett hotell på Norrmalmstorg?', 'Monopol', r'monopol', None)]),

 dict(id='angarn', plats='Angarnssjöängen', ratt=r'angarn',
  steg=[
   (10, 'På platsen vi söker finns en ristning med två hästar och två skepp, gjord när här ännu var en havsvik.', None),
   (8, 'Området skyddades 1982 och är 565 hektar stort, men bara 1,8 av dem är öppet vatten.',
       'Området skyddades nittonhundraåttiotvå och är femhundrasextiofem hektar stort, men bara en komma åtta av dem är öppet vatten.'),
   (6, 'En lucka vid utloppet härmar årstidernas vattenstånd, och kor betar strandängarna hela vägen runt.', None),
   (4, 'Från Midsommarberget spanar skådarna efter svarthakedopping, brushane och trana. Slingan runt är knappt sju kilometer.', None),
   (2, 'Det är en fågelsjö som är mer äng än sjö. Namnet har tre delar: en socken som låter som garn med an framför, sedan sjö och sist äng.', None)],
  fragor=[
   ('Vilken fågel är Upplands landskapsfågel?', 'Havsörn', r'havsorn', None),
   ('Vad kallas tranornas uppvaktning om våren, som lockar tusentals besökare till Hornborgasjön?', 'Trandans', r'dans', None),
   ('Ordlek med långt hopp: ta bort an i Angarn och få garn. Vilken sagoprinsessa stack sig på en slända och somnade i hundra år?', 'Törnrosa', r'tornros', None)]),
]
ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}
tal, js = {}, []
tal['intro'] = ('Välkomna till Vallentunaspåret. Tio resor genom Vallentuna, från Arkils tingstad och kyrkan vid sjön till Kårsta och Angarnssjöängen. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Vallentunaspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Vallentunaspåret.'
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
open(sys.argv[1], 'w').write('/* Vallentunaspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.VALLENTUNA_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
