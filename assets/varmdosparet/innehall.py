# Värmdöspåret: allt innehåll på ett ställe. Skriver assets/varmdosparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='gustavsberg', plats='Gustavsbergs porslinsfabrik', ratt=r'gustavs ?berg',
  steg=[
   (10, 'Platsen vi söker var på 1600-talet ett tegelbruk vid en vik. År 1825 fick ägaren tillstånd att göra något finare av leran.',
        'Platsen vi söker var på sextonhundratalet ett tegelbruk vid en vik. År artonhundratjugofem fick ägaren tillstånd att göra något finare av leran.'),
   (8, 'De första bränningarna misslyckades, och grundaren sålde alltihop på auktion. Sedan 1839 stämplas varorna med ett ankare.',
       'De första bränningarna misslyckades, och grundaren sålde alltihop på auktion. Sedan artonhundratrettionio stämplas varorna med ett ankare.'),
   (6, 'År 1937 köptes fabriken av konsumentkooperationen, som också började göra badkar och toalettstolar här.',
       'År nittonhundratrettiosju köptes fabriken av konsumentkooperationen, som också började göra badkar och toalettstolar här.'),
   (4, 'Här formgav Wilhelm Kåge och Stig Lindberg. I ett av de gamla fabrikshusen vid hamnen finns ett museum med samlingar som hör till Nationalmuseum.', None),
   (2, 'Namnet börjar som sex svenska kungar, fortsätter med ett berg och slutar på porslinsfabrik.', None)],
  fragor=[
   ('Stig Lindberg ritade 1960 en servis med gröna blad i rader. Vad heter den?', 'Berså', r'bersa', None),
   ('Vad heter den vita lera som är den viktigaste råvaran i porslin?', 'Kaolin', r'kaolin', None),
   ('Ordlek med långt hopp: en Gustaf till. Vad heter serietidningskatten Gustaf på engelska?', 'Garfield', r'garfield|garfild', None)],
  fragetal=['Stig Lindberg ritade nittonhundrasextio en servis med gröna blad i rader. Vad heter den?', None, None]),

 dict(id='skevik', plats='Skeviks grotta', ratt=r'skevik',
  steg=[
   (10, 'Platsen vi söker är ingen grotta i geologisk mening. Det är ett rum mellan stenblock och en bergvägg, med trädkronor till tak.', None),
   (8, 'Bergväggen intill reser sig trettio meter och är omtyckt bland klättrare. I reservatet bredvid står trehundraåriga tallar.', None),
   (6, 'År 1746 kom en liten förföljd grupp fromma hit, efter elva år i landsflykt. De kallades Främlingarna och samlades här för att be.',
       'År sjuttonhundrafyrtiosex kom en liten förföljd grupp fromma hit, efter elva år i landsflykt. De kallades Främlingarna och samlades här för att be.'),
   (4, 'En scen i filmen Det sjunde inseglet spelades in här. Platsen ligger i skogen norr om kommunens centralort.', None),
   (2, 'Namnet börjar på skev och slutar på iks grotta.', None)],
  fragor=[
   ('Vem regisserade Det sjunde inseglet, som hade premiär 1957?', 'Ingmar Bergman', r'bergman', None),
   ('I filmen spelar riddaren ett spel mot Döden. Vilket spel?', 'Schack', r's?chack|shack', None),
   ('Ordlek med långt hopp: från en grotta till en annan. Vilken grekisk filosof skrev grottliknelsen?', 'Platon', r'platon?\b', None)],
  fragetal=['Vem regisserade Det sjunde inseglet, som hade premiär nittonhundrafemtiosju?', None, None]),

 dict(id='artipelag', plats='Artipelag', ratt=r'artipelag|artepelag',
  steg=[
   (10, 'Platsen vi söker föddes som idé år 2000. Detaljplanen ändrades 2005 och bygglovet kom 2008.',
        'Platsen vi söker föddes som idé år tvåtusen. Detaljplanen ändrades tjugohundrafem och bygglovet kom tjugohundraåtta.'),
   (8, 'Huset är ett av arkitekten Johan Nyréns sista verk. Inne i restaurangen har man sparat en bit av berget.', None),
   (6, 'Grundaren hade blivit förmögen på bärselar för spädbarn. Han ville visa konst mitt i naturen.', None),
   (4, 'Här öppnade en konsthall den 3 juni 2012, på Hålludden vid Baggensfjärden. Längs stranden går en kilometerlång promenad på spänger av lärkträ.',
       'Här öppnade en konsthall den tredje juni tjugohundratolv, på Hålludden vid Baggensfjärden. Längs stranden går en kilometerlång promenad på spänger av lärkträ.'),
   (2, 'Namnet låter som arkipelag, men börjar på det engelska ordet för konst.', None)],
  fragor=[
   ('Vad heter företaget som grundaren Björn Jakobson startade 1961?', 'BabyBjörn', r'baby ?bjorn', 'Baby Björn'),
   ('Lärken skiljer sig från nästan alla andra barrträd på ett sätt. Vad gör den på hösten?', 'Den fäller barren', r'fall|tappa|slapp|barr', None),
   ('Ordlek med långt hopp: Hålludden. Hur många hål har en fullstor golfbana?', '18', r'\b18\b|arton', 'arton')],
  fragetal=['Vad heter företaget som grundaren Björn Jakobson startade nittonhundrasextioett?', None, None]),

 dict(id='bjorno', plats='Björnö naturreservat', ratt=r'bjorn ?o',
  steg=[
   (10, 'Området vi söker har varit skyddat sedan 1983. Det är 948 hektar stort, men bara en tredjedel är land.',
        'Området vi söker har varit skyddat sedan nittonhundraåttiotre. Det är niohundrafyrtioåtta hektar stort, men bara en tredjedel är land.'),
   (8, 'Mitt i området ligger Småängsgården, ett levande skärgårdshemman. Gårdens djur betar hagarna och håller markerna öppna.', None),
   (6, 'Skärgårdsstiftelsen äger och sköter marken. Här finns ett utkikstorn, och vid Näset betade hagar med rik flora.', None),
   (4, 'Vi är längst ut på Ingarö. Från sandstranden Torpesand ser man ut över Nämdöfjärden.', None),
   (2, 'Namnet börjar på ett stort brunt rovdjur och slutar på ö.', None)],
  fragor=[
   ('Vad kallas den sedvana som ger alla rätt att vistas i naturen, även på annans mark?', 'Allemansrätten', r'allemans', None),
   ('Vad kallas björnens vinterbo?', 'Ide', r'\bide', None),
   ('Ordlek med långt hopp: en björn till. Vilken björn bor i Sjumilaskogen och älskar honung?', 'Nalle Puh', r'puh|pooh', None)]),

 dict(id='stromma', plats='Strömma kanal', ratt=r'stromma',
  steg=[
   (10, 'Vi söker en smal vattenväg som skiljer Värmdölandet från Fågelbrolandet.', None),
   (8, 'Redan på 1800-talet gick ångbåtarna här varje dag, på väg mot havsbandet.',
       'Redan på artonhundratalet gick ångbåtarna här varje dag, på väg mot havsbandet.'),
   (6, 'En öppningsbar bro bär landsvägen mot Stavsnäs. När båtarna ska fram får bilarna vänta.', None),
   (4, 'På sommaren sitter folk i solstolar vid kajen och ser fritidsbåtarna glida förbi på armlängds avstånd. En passagerarbåt som går från Stockholm bär platsens namn.', None),
   (2, 'Namnet börjar nästan som ordet ström, får ett ma på slutet, och slutar på kanal.', None)],
  fragor=[
   ('Vilken svensk kanal invigdes 1832 och går mellan Mem vid Östersjön och Sjötorp vid Vänern?', 'Göta kanal', r'gota', None),
   ('Vad heter kanalen som förbinder Medelhavet med Röda havet?', 'Suezkanalen', r'sue[sz]', None),
   ('Ordlek med långt hopp: ström. I vilken enhet mäts elektrisk ström?', 'Ampere', r'amp', None)],
  fragetal=['Vilken svensk kanal invigdes artonhundratrettiotvå och går mellan Mem vid Östersjön och Sjötorp vid Vänern?', None, None]),

 dict(id='kyrkan', plats='Värmdö kyrka', ratt=r'varmdo ?kyrk',
  steg=[
   (10, 'Byggnaden vi söker är av gråsten och restes troligen på 1300-talet. Socknen nämns första gången 1314, i en taxeringslängd.',
        'Byggnaden vi söker är av gråsten och restes troligen på trettonhundratalet. Socknen nämns första gången trettonhundrafjorton, i en taxeringslängd.'),
   (8, 'På 1480-talet byggdes två gravkor, ett i norr och ett i söder. Sedan dess har huset formen av ett kors.',
       'På fjortonhundraåttiotalet byggdes två gravkor, ett i norr och ett i söder. Sedan dess har huset formen av ett kors.'),
   (6, 'Predikstolen skänktes 1667 till minne av en adelsman. Ett helgonskåp från 1514 gjordes av en man som kallades Lars Snickare.',
       'Predikstolen skänktes sextonhundrasextiosju till minne av en adelsman. Ett helgonskåp från femtonhundrafjorton gjordes av en man som kallades Lars Snickare.'),
   (4, 'Den är den enda medeltida kyrkan i Stockholms skärgård och kallas skärgårdens katedral. Förr gick viken ända fram, så att båtar från öarna kunde lägga till.', None),
   (2, 'Kyrkan bär samma namn som hela kommunen.', None)],
  fragor=[
   ('Klockstapeln är från 1809. Vilken landsdel förlorade Sverige samma år, i freden i Fredrikshamn?', 'Finland', r'finland', None),
   ('Kyrkan var helgad åt Sankt Erik och Sankt Olof. Vilket land har Sankt Olof som skyddshelgon?', 'Norge', r'norge', None),
   ('Ordlek med långt hopp: värme. Vilken temperaturskala börjar vid den absoluta nollpunkten?', 'Kelvin', r'kelvin', None)],
  fragetal=['Klockstapeln är från artonhundranio. Vilken landsdel förlorade Sverige samma år, i freden i Fredrikshamn?', None, None]),

 dict(id='siggesta', plats='Siggesta gård', ratt=r'sig+esta',
  steg=[
   (10, 'Gården vi söker är ett av två gamla säterier i ett herrgårdslandskap av riksintresse. Det andra heter Sund.', None),
   (8, 'Landsvägen går rakt genom ägorna. Öster om vägen ligger herrgården, och intill finns en sjö som bär gårdens namn följt av ordet träsk.', None),
   (6, 'I ladugården serveras mat, och i herrgårdens två flyglar kan man bo. Den som vill kan också sova i tält vid skogsbrynet, med riktig säng.', None),
   (4, 'Här finns gårdsdjur, vandringsleder och en äventyrsgolfbana som går skärgården runt i miniatyr. Vi är på norra Värmdölandet.', None),
   (2, 'Namnet börjar som smeknamnet på en Sigvard och slutar på esta gård.', None)],
  fragor=[
   ('Ett säteri var en gård där ägaren slapp skatt. Vilket av de fyra stånden måste ägaren tillhöra?', 'Adeln', r'ad[ae]l', None),
   ('Att tälta bekvämt kallas glamping. Vilka två ord är det hopslaget av?', 'Glamour och camping', r'glam.*camp|camp.*glam', None),
   ('Ordlek med långt hopp: namnet slutar på esta. Till vilket land behöver en svensk turist ett resetillstånd som kallas Esta?', 'USA', r'\busa\b|u s a|amerika|forenta', 'U S A')]),

 dict(id='fredriksborg', plats='Fredriksborgs fästning', ratt=r'fredriks ?borg',
  steg=[
   (10, 'Anläggningen vi söker byggdes mellan 1724 och 1735, sedan en fiende hade bränt längs kusten sommaren 1719.',
        'Anläggningen vi söker byggdes mellan sjuttonhundratjugofyra och sjuttonhundratrettiofem, sedan en fiende hade bränt längs kusten sommaren sjuttonhundranitton.'),
   (8, 'Den består av ett kraftigt torn, en befästning nere vid stranden och gårdar. På sin tid räknades den som en av de starkaste i sitt slag.', None),
   (6, 'Den vaktar ett smalt sund i en av farlederna in mot Stockholm. Mitt emot ligger ett fort från 1870-talet med nästan samma namn.',
       'Den vaktar ett smalt sund i en av farlederna in mot Stockholm. Mitt emot ligger ett fort från artonhundrasjuttiotalet med nästan samma namn.'),
   (4, 'Huset intill, från 1751, ritades av Carl Hårleman och är i dag hotell. Sundet heter Oxdjupet.',
       'Huset intill, från sjuttonhundrafemtioett, ritades av Carl Hårleman och är i dag hotell. Sundet heter Oxdjupet.'),
   (2, 'Namnet börjar på kungen som regerade då, Fredrik, och slutar på borgs fästning.', None)],
  fragor=[
   ('Vilket land brände längs den svenska ostkusten sommaren 1719?', 'Ryssland', r'rysk|rysslan|ryssar', None),
   ('Vad heter ön på andra sidan Oxdjupet, där det yngre fortet ligger?', 'Rindö', r'rind ?o', None),
   ('Ordlek med långt hopp: Oxdjupet. Vilken engelsk universitetsstad har ett namn som betyder vadställe för oxar?', 'Oxford', r'oxford', None)],
  fragetal=['Vilket land brände längs den svenska ostkusten sommaren sjuttonhundranitton?', None, None]),

 dict(id='sandhamn', plats='Sandhamn', ratt=r'sandhamn|sand ?on\b',
  steg=[
   (10, 'Ön vi söker skänktes på 1280-talet av kungen till ett nunnekloster i Stockholm.',
        'Ön vi söker skänktes på tolvhundraåttiotalet av kungen till ett nunnekloster i Stockholm.'),
   (8, 'Här har det funnits lotsar och tull sedan Gustav Vasas dagar. Tullhuset från 1752 ritades av en slottsarkitekt.',
       'Här har det funnits lotsar och tull sedan Gustav Vasas dagar. Tullhuset från sjuttonhundrafemtiotvå ritades av en slottsarkitekt.'),
   (6, 'Skalden Elias Sehlstedt kom hit som tullinspektör 1852 och blev kvar i sjutton år.',
       'Skalden Elias Sehlstedt kom hit som tullinspektör artonhundrafemtiotvå och blev kvar i sjutton år.'),
   (4, 'År 1897 invigde Oscar II seglarnas röda klubbhus vid hamnen. I Viveca Stens deckare sker morden här.',
       'År artonhundranittiosju invigde Oscar den andre seglarnas röda klubbhus vid hamnen. I Viveca Stens deckare sker morden här.'),
   (2, 'Namnet börjar på det en strand består av och slutar på hamn.', None)],
  fragor=[
   ('Vilken stor ö rundar den havskappsegling som varje sommar har sitt mål här?', 'Gotland', r'gotland', None),
   ('Seglarnas sällskap förkortas KSSS. Vad står bokstäverna för?', 'Kungliga Svenska Segelsällskapet', r'kungl.*segel', None),
   ('Ordlek med långt hopp: sand. Vilket band gav 1991 ut låten Enter Sandman?', 'Metallica', r'metal+ica', None)],
  fragetal=[None, 'Seglarnas sällskap förkortas K S S S. Vad står bokstäverna för?',
            'Ordlek med långt hopp: sand. Vilket band gav nittonhundranittioett ut låten Enter Sandman?']),

 dict(id='bulleron', plats='Bullerön', ratt=r'buller ?o',
  steg=[
   (10, 'Ön vi söker såldes 1908 av den sista bofasta familjen. En konstnär köpte den, tillsammans med tvåhundra småöar, för tjugotusen kronor.',
        'Ön vi söker såldes nittonhundraåtta av den sista bofasta familjen. En konstnär köpte den, tillsammans med tvåhundra småöar, för tjugotusen kronor.'),
   (8, 'År 1909 byggde han en jaktstuga vid viken Rävängen. Ateljén på klipporna har vädret tagit.',
       'År nittonhundranio byggde han en jaktstuga vid viken Rävängen. Ateljén på klipporna har vädret tagit.'),
   (6, 'Anders Zorn och Albert Engström kom ofta på besök. År 1923 såldes ön till en finansman, bror till tändstickskungen.',
       'Anders Zorn och Albert Engström kom ofta på besök. År nittonhundratjugotre såldes ön till en finansman, bror till tändstickskungen.'),
   (4, 'Jaktstugan är i dag museum. Vi är längst ut i havsbandet utanför Nämdö, i en arkipelag med niohundra öar, kobbar och skär.', None),
   (2, 'Namnet börjar på oväsen och slutar på ön.', None)],
  fragor=[
   ('Konstnären hette Bruno Liljefors. Vad är han mest känd för att ha målat?', 'Djur och natur', r'djur|fag[el]|natur|vilt', None),
   ('Vad hette tändstickskungen, som dog i Paris 1932?', 'Ivar Kreuger', r'ivar|kreuger|kruger|kryger', None),
   ('Ordlek med långt hopp: buller mäts i decibel. Vilken uppfinnare har gett namn åt enheten?', 'Alexander Graham Bell', r'\bbell\b', None)],
  fragetal=[None, 'Vad hette tändstickskungen, som dog i Paris nittonhundratrettiotvå?', None]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Värmdöspåret. Tio resor genom Värmdö, från porslinsfabriken i Gustavsberg till Sandhamn och Bullerön. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Värmdöspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Värmdöspåret.'
for i, d in enumerate(DELAR):
    n = i + 1
    steg = {}
    for p, s, t in d['steg']:
        steg[p] = s
        pre = ('Del %s. Vart är vi på väg? ' % ORD[i]) if p == 10 else ''
        tal['d%d_%d' % (n, p)] = pre + POANG[p] + ' poäng. ' + (t or s)
    pt = d.get('platstal', d['plats'])
    tal['d%d_plats' % n] = 'Rätt svar är %s.' % pt
    ft = d.get('fragetal', [None, None, None])
    tal['d%d_fragor' % n] = 'Tre frågor om %s. ' % pt + ' '.join('Fråga %s. %s' % (b, ft[k] or f[0]) for k, (b, f) in enumerate(zip('ABC', d['fragor']))) + ' Ni har sextio sekunder.'
    tal['d%d_facit' % n] = 'Rätt svar. ' + ' '.join('%s: %s.' % (b, f[3] or f[1]) for b, f in zip('ABC', d['fragor']))
    js.append(dict(id=d['id'], plats=d['plats'], ratt=d['ratt'], steg=steg,
                   fragor=[dict(q=f[0], facit=f[1], ratt=f[2]) for f in d['fragor']]))

open(sys.argv[1], 'w').write('/* Värmdöspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.VARMDO_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
