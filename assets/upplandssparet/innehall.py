#!/usr/bin/env python3
"""Upplandsspåret: allt innehåll på ett ställe. Direction, Ideas, text and design by MS, editing and generation by AI."""
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts/trail'))
from bygg_sv import bygg

META = dict(slug='upplandssparet', namn='Upplandsspåret', trakt='Uppland',
            franTill='från Mälaren i söder till Dalälven i norr',
            blurb='genom Uppland, från Mälaren till Dalälven',
            tagline='Uppland, från Mälaren till Dalälven', delningsbild='skokloster')

DELAR = [
 dict(id='harkeberga', plats='Härkeberga kyrka', ratt=r'harkeberga',
  steg=[
   (10, 'Huset vi söker byggdes i början av 1300-talet och fick aldrig något torn av sten. Klockorna hänger för sig själva, i en stapel av trä från 1600-talet.', None),
   (8, 'Strax väster om huset ligger en gammal komministergård, som i dag ägs av Nordiska museet.', None),
   (6, 'Omkring 1480 kläddes valven med målningar: änglar, djävlar och fabeldjur om vartannat. De kalkades aldrig över, och därför lyser de än.', None),
   (4, 'Målningarna tillskrivs Albertus Pictor och hör till Sveriges kulturkanon. Dit åker man en mil nordost från Enköping.', None),
   (2, 'Det är en kyrka. Namnet börjar nästan som en harka, fast med ä, och slutar på berga.', None)],
  fragor=[
   ('Ett av motiven är ett hjul: den som sitter överst i dag kan ligga underst i morgon. Vad brukar hjulet kallas?', 'Lyckohjulet (livshjulet)', r'lycko|livshjul|livets hjul|fortuna', 'Lyckohjulet, eller livshjulet'),
   ('Samma målare gjorde bilden i Täby kyrka av en man som spelar schack. Vem är motspelaren?', 'Döden', r'\bdoden\b|liemannen', None),
   ('Ordlek med långt hopp: pictor är latin för målare. Vad heter sällskapsspelet där man ritar ett ord, så att de andra i laget ska gissa det?', 'Pictionary', r'pictionar|piktionar|picktionar', None)],
  kallor='https://www.svenskakyrkan.se/enkoping/harkeberga-kyrka ; https://en.wikipedia.org/wiki/H%C3%A4rkeberga_Church ; https://en.wikipedia.org/wiki/Albertus_Pictor'),

 dict(id='skokloster', plats='Skoklosters slott', ratt=r'skokl',
  steg=[
   (10, 'Mannen som lät bygga huset vi söker dog sommaren 1676, på en ö i södra Östersjön. Bygget blev aldrig helt färdigt.', None),
   (8, 'Den stora festsalen ser fortfarande ut ungefär som hantverkarna lämnade den den sommaren. Flera hundra av deras verktyg finns också kvar.', None),
   (6, 'I rustkammaren trängs musköter, pistoler och svärd, till och med japanska samurajsvärd. Hela samlingen rymmer omkring 20 000 föremål.', None),
   (4, 'Det är ett vitt barockhus med ett torn i varje hörn, på en halvö i Mälaren.', None),
   (2, 'Namnet börjar med det man har på foten. Sedan kommer munkarnas och nunnornas hus.', None)],
  fragor=[
   ('Vad hette greven och fältherren som lät bygga slottet?', 'Carl Gustaf Wrangel', r'wrangel|vrangel', None),
   ('Slottets mest kända målning visar en kejsare med ansikte av frukt och grönsaker. Vilken italienare målade den?', 'Giuseppe Arcimboldo', r'arc[a-z]*bold', None),
   ('Ordlek med långt hopp: i ett kloster i norra Italien löser munken William av Baskerville en rad mord. Vad heter romanen av Umberto Eco?', 'Rosens namn', r'rosens namn|name of the rose', None)],
  kallor='https://skoklostersslott.se/en/the-history-of-skokloster-castle/ (även undersidorna om Wrangel och Vertumnus) ; https://en.wikipedia.org/wiki/Skokloster_Castle'),

 dict(id='orbyhus', plats='Örbyhus slott', ratt=r'orbyhus|orby hus',
  steg=[
   (10, 'Huset vi söker började på 1450-talet som ett ensamt försvarstorn, på sank mark vid en sjö. Den som byggde det var farfar till en kung.', None),
   (8, 'År 1548 tog kungen själv över stället, och lade en tjock mur och en vallgrav runt tornet.', None),
   (6, 'Det blev statsfängelse. En av fångarna ritade i marginalen på en bok, och när man tog hans penna fortsatte han med en vässad pinne och sot.', None),
   (4, 'På 1600-talet byggdes tornet in i ett barockslott med utsikt mot Vendelsjön, i norra Uppland.', None),
   (2, 'Ta ett öre utan e, en by och ett hus, och skriv ihop dem.', None)],
  fragor=[
   ('Vilken avsatt kung satt fängslad här till sin död 1577?', 'Erik XIV', r'\berik\b|\beric\b', 'Erik den fjortonde'),
   ('Vilken maträtt ska enligt traditionen ha varit förgiftad?', 'Ärtsoppan', r'\barts?o|\bart(er|or)?\b|artsopp|art sopp', None),
   ('Ordlek med långt hopp: undersökningar tyder på att giftet var arsenik. I en svart komedi med Cary Grant tar två rara tanter livet av ensamma herrar. Vad kommer efter ”Arsenik och” i den svenska titeln?', 'Gamla spetsar', r'spets|old lace', None)],
  kallor='https://www.lansstyrelsen.se/uppsala/besoksmal/kulturmiljoer/orbyhus-slott.html ; https://orbyhusslott.se/the-history ; https://en.wikipedia.org/wiki/Erik_XIV'),

 dict(id='alvkarleby', plats='Älvkarleby', ratt=r'(alv|elv|alf|elf)\s?karleb',
  steg=[
   (10, 'Orten vi söker nämns redan på 1100-talet. Klostren i Julita och Viby hade rätt till fisket här, tills Gustav Vasa lade beslag på en del åt kronan.', None),
   (8, 'År 1880 slog ingenjörtrupperna läger på en ö mitt i strömmen. Ön är uppkallad efter en fisk, och militären blev kvar till 1997.', None),
   (6, 'År 1915 togs Vattenfalls tredje kraftverk i drift här, en stor tegelborg ritad av Erik Josephson.', None),
   (4, 'Dalälven faller 23 meter på det här stället, inte långt från havet. Kommunens centralort är Skutskär.', None),
   (2, 'Namnet är ett stort vattendrag, sedan en karl, och det slutar på eby.', None)],
  fragor=[
   ('Bron över forsen från 1816 är uppkallad efter en kung. Vilken?', 'Karl XIII', r'(karl|carl|kalle)( den)? (xiii|13|trettonde)|^(xiii|13)$', 'Karl den trettonde'),
   ('Dalälven bildas av två älvar som möts. Den ena är Österdalälven. Vad heter den andra?', 'Västerdalälven', r'vasterdal|vaster dal', None),
   ('Ordlek med långt hopp: byt v mot f, så blir en älv en alv. Vad heter alven med pilbågen i Sagan om ringen?', 'Legolas', r'leg[aeo]las', None)],
  kallor='https://biveros.com/alvkarleby/ ; https://history.vattenfall.com/from-hydro-power-to-solar-cells/the-pioneer-power-stations-0'),

 dict(id='lovstabruk', plats='Lövstabruk', ratt=r'lovsta|leufsta|lofsta',
  steg=[
   (10, 'Samma familj ägde orten vi söker i tretton generationer, från 1640-talet till 1986.', None),
   (8, 'Ryssarna brände alltihop 1719. När orten byggdes upp igen fick den arbetarbostäder längs en lång gata och en gul herrgård med två flyglar.', None),
   (6, 'En av ägarna ärvde stället när han var tio år. Han växte upp och blev en ansedd insektsforskare.', None),
   (4, 'Smederna var valloner, och här gjordes järn i nästan exakt 300 år, till hösten 1926. Det ligger i norra Uppland.', None),
   (2, 'Namnet börjar med det som träden fäller på hösten, och slutar med ett annat ord för järnverk.', None)],
  fragor=[
   ('Vad hette familjen som ägde bruket?', 'De Geer', r'de ?geer|\bgeer\b|de ?jer|de ?ger\b', None),
   ('Orgeln i brukskyrkan från 1720-talet är vida känd, och kallas efter sin byggare. Vad hette han?', 'Cahman', r'[ck]ah?man', None),
   ('Ordlek med långt hopp: på engelska heter löv leaf. Vilken nordbo med nästan samma förnamn seglade till Vinland omkring år 1000?', 'Leif Eriksson', r'\bleif\b|\blejf\b', None)],
  fragetal=[None, None, 'Ordlek med långt hopp: på engelska heter löv leaf. Vilken nordbo med nästan samma förnamn seglade till Vinland omkring år ettusen?'],
  kallor='https://www.lansstyrelsen.se/uppsala/besoksmal/kulturmiljoer/lovstabruk.html ; https://en.wikipedia.org/wiki/L%C3%B6vstabruk (köpeåret anges olika, 1641 och 1643)'),

 dict(id='dannemora', plats='Dannemora gruva', ratt=r'dan+emora',
  steg=[
   (10, 'Det äldsta säkra belägget för platsen vi söker är ett gåvobrev från Sten Sture den äldre, skrivet 1481.', None),
   (8, 'År 1728 provkördes Sveriges första ångmaskin här. Den skulle ersätta hästarna och pumpa bort vatten, men gick aldrig riktigt bra.', None),
   (6, 'På 1700-talet var platsen störst i landet i sitt slag, och ett trettiotal bruk fick sin malm härifrån.', None),
   (4, 'Ett 72 meter högt betongtorn från 1950-talet syns vida omkring. Driften lades ner 1992, och nystarten slutade i konkurs 2015.', None),
   (2, 'Det är en gruva. Namnet börjar som smeknamnet Danne, och slutar som staden där Vasaloppet går i mål.', None)],
  fragor=[
   ('Vad hette uppfinnaren som byggde ångmaskinen?', 'Mårten Triewald', r'tri+e?[vw]ald', None),
   ('Det berömda järnet gick till England och blev stål. I vilken stad, känd för sina knivar och bestick?', 'Sheffield', r'sh?ef+i?e?ld', None),
   ('Ordlek med långt hopp: utvandrare gav en by i delstaten New York samma namn. Vilken sorts stor inrättning är den byn känd för?', 'Ett fängelse', r'fangel|anstalt|prison|finka|kaka', None)],
  kallor='https://www.lansstyrelsen.se/uppsala/besoksmal/kulturmiljoer/gruvlaven-vid-dannemora-gruvor.html ; https://www.lansstyrelsen.se/uppsala/besoksmal/kulturmiljoer/triewalds-maskinhus-vid-dannemora-gruvor.html ; https://en.wikipedia.org/wiki/Dannemora_mine ; https://en.wikipedia.org/wiki/Dannemora_(village),_New_York'),

 dict(id='oregrund', plats='Öregrund', ratt=r'oregrun',
  steg=[
   (10, 'Staden vi söker fick sina privilegier 1491, för att landhöjningen hade gjort grannstadens hamn obrukbar.', None),
   (8, 'Danskarna brände den på 1520-talet, och ryssarna gjorde om det 1719.', None),
   (6, 'På 1600-talet skeppades stångjärn härifrån till England. På 1870-talet blev den badort, med badhus och sommargäster.', None),
   (4, 'Härifrån går färjan till Gräsö, som är omkring tre mil lång.', None),
   (2, 'Namnet är först hundradelen av en krona, sedan motsatsen till djup.', None)],
  fragor=[
   ('Vilken grannstad kom de första borgarna från?', 'Östhammar', r'osthammar|osthamar', None),
   ('Vad kallas huset från 1893 där badgästerna träffades och roade sig?', 'Societetshuset', r'societe|sosiete|sociteten', None),
   ('Ordlek med långt hopp: femtioöringen var vårt sista öre. Vilket år slutade den att gälla?', '2010', r'\b2010\b|tjugohundratio|tjugotio', None)],
  kallor='https://en.wikipedia.org/wiki/%C3%96regrund ; https://biveros.com/oregrund ; https://www.riksbank.se/sv/om-riksbanken/historia/historisk-tidslinje/2000-2018/ore-avskaffas-som-myntenhet/ (branden anges till 1520 eller 1521)'),

 dict(id='arholma', plats='Arholma', ratt=r'arn?holm',
  steg=[
   (10, 'Platsen vi söker nämns redan på 1200-talet, i kung Valdemars segelled. Namnet kommer av en stor rovfågel.', None),
   (8, 'Ryssarna brände alla husen 1719. Fem år senare fick platsen en lotsstation, och sex av bönderna blev lotsar.', None),
   (6, 'I klipporna i norr finns ett kustbatteri från kalla kriget, insprängt i berget. Numera är det museum.', None),
   (4, 'På höjden står en båk från 1768. Passagerarbåten hit går från Simpnäs, och utanför tar Ålands hav vid.', None),
   (2, 'Det är en ö. Namnet är först ytmåttet hundra kvadratmeter, sedan en liten holme, och sist ett a.', None)],
  fragor=[
   ('Vilken rovfågel har gett platsen dess namn?', 'Örnen', r'\b(havs)?orn(en|ar)?\b', None),
   ('Öns kyrka är ett missionshus som flyttades hit från Stockholm 1928. På vilken av Stockholms öar stod det förut?', 'Kungsholmen', r'kungsholm', None),
   ('Ordlek med långt hopp: på engelska heter båk beacon. Stryk ett e. Vad har du då på frukosttallriken?', 'Bacon', r'bacon|bejkon|flask', None)],
  kallor='https://www.norrtalje.se/globalassets/kultur-och-fritid/riksintressen/arholma.pdf ; https://sv.wikipedia.org/wiki/Arholma ; https://roslagen.se/en/eagle/arholma/'),

 dict(id='pythagoras', plats='Pythagoras i Norrtälje', ratt=r'pythagoras|pytagoras|norrtalje', aven=['Motorfabriken Pythagoras', 'Pythagoras industrimuseum', 'Norrtälje'],
  steg=[
   (10, 'Företaget bakom platsen vi söker startades 1898 av unga uppfinnare, som var förtjusta i ockultism och talmystik.', None),
   (8, 'Först gjorde de lås och beslag. Sedan blev det motorer, med namn som Fram och Drott.', None),
   (6, 'Motorerna hamnade i jordbruksmaskiner och fiskebåtar, och många gick på export. Som mest arbetade ett 80-tal personer här.', None),
   (4, 'Fabriken lades ner 1979 och var nära att rivas. Några eldsjälar räddade den, och nu är den museum, i Roslagens största stad.', None),
   (2, 'Fabriken heter som den grekiske filosofen med satsen om rätvinkliga trianglar.', None)],
  fragor=[
   ('Vad kallas motortypen som blev fabrikens stora produkt?', 'Tändkulemotor', r'tandkul', None),
   ('I den berömda satsen: vad heter triangelns längsta sida?', 'Hypotenusan', r'h[yi]p+ot', None),
   ('Ordlek med långt hopp: Fram var också ett polarfartyg. Vilken norrman seglade söderut med det och kom först till Sydpolen?', 'Roald Amundsen', r'amundsen|amundson', None)],
  kallor='https://sv.wikipedia.org/wiki/Pythagoras_industrimuseum'),

 dict(id='vaxholm', plats='Vaxholms kastell', ratt=r'(v|w)axh?olm', aven=['Vaxholms fästning'],
  steg=[
   (10, 'År 1548 byggdes ett blockhus av trä på platsen vi söker. Gustav Vasa hade pekat ut stället själv.', None),
   (8, 'År 1719 var farleden spärrad här, och den ryska flottan vände utan att anfalla.', None),
   (6, 'Den stora ombyggnaden blev klar 1863, men då var den redan omodern. 1872 sköt en pansarbåt på prov rakt igenom en av murarna.', 'Den stora ombyggnaden blev klar artonhundrasextiotre, men då var den redan omodern. Artonhundrasjuttiotvå sköt en pansarbåt på prov rakt igenom en av murarna.'),
   (4, 'Här fanns ett fängelse ända in på 1940-talet. I dag är det museum, på en holme utanför Stockholm där skärgårdsbåtarna lägger till.', None),
   (2, 'Det är fästningen i sundet. Namnet börjar med det som bina bygger av, och slutar som en liten ö.', None)],
  fragor=[
   ('Fästningen ligger mellan två öar. Den ena är Vaxön med staden. Vad heter den andra?', 'Rindö', r'\brindo', None),
   ('Omkring år 1800 skickades meddelanden härifrån till Stockholms slott utan el och utan budbärare. Vad kallas den sortens telegraf?', 'Optisk telegraf', r'optisk', None),
   ('Ordlek med långt hopp: vax är känsligt för värme. Vem i den grekiska sagan flög för nära solen, så att vingarna föll sönder?', 'Ikaros', r'i[kc]+ar[ou]', None)],
  kallor='https://sv.wikipedia.org/wiki/Vaxholms_kastell'),
]
for d in DELAR: d.setdefault('bild', ('', ''))

if __name__ == '__main__': bygg(META, DELAR, sys.argv[1:])
