#!/usr/bin/env python3
"""Skånespåret: allt innehåll på ett ställe. Direction, Ideas, text and design by MS, editing and generation by AI."""
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts/trail'))
from bygg_sv import bygg

META = dict(slug='skanesparet', namn='Skånespåret', trakt='Skåne',
            franTill='från Öresund i väster till Hanöbukten i öster',
            blurb='genom Skåne, från Öresund till Hanöbukten',
            tagline='Skåne, från Öresund till Hanöbukten', delningsbild='kullen')

DELAR = [
 dict(id='kullen', plats='Kullens fyr', ratt=r'\bkullens?\b|kullaberg', aven=['Kullen', 'Kullaberg'],
  steg=[
   (10, 'På platsen vi söker tändes det första gången 1561, i en järnkorg full av ved som hissades upp med en kätting.', None),
   (8, 'Två år senare kom ett murat torn med tolv talgljus. En berömd astronom hade länge ansvaret för ljuset, men själv var han sällan där.', None),
   (6, 'Carl von Linné kom hit sommaren 1749. Huset som står här nu är det sjätte i ordningen, och det togs i bruk omkring år 1900.', None),
   (4, 'Ljuset sitter 78,5 meter över havet, högst av alla i landet, längst ut på en bergig udde i nordvästra Skåne.', None),
   (2, 'Det är en fyr. Den heter som ett litet berg i bestämd form, eller som alla kattungarna i samma korg.', None)],
  fragor=[
   ('Vad heter badorten och hamnen strax intill, tre kilometer från fyren?', 'Mölle', r'\bmolle\b', None),
   ('Fyrens stora linser är av en typ som är uppkallad efter en fransk fysiker. Vad heter linstypen?', 'Fresnellins', r'fresnel|frenel|fresnell', 'Fresnel-lins'),
   ('Ordlek med långt hopp: på engelska heter fyr lighthouse. Vilken författare skrev romanen ”To the Lighthouse”, på svenska ”Mot fyren”?', 'Virginia Woolf', r'wo+l+f|virginia', None)],
  kallor='https://sv.wikipedia.org/wiki/Kullens_fyr ; https://en.wikipedia.org/wiki/Kullen_Lighthouse'),

 dict(id='sofiero', plats='Sofiero slott', ratt=r'sof+i+e?ro|sophiero', aven=['Sofiero'],
  steg=[
   (10, 'Platsen vi söker var ett prästhemman som hette Skrabelycke, när ett prinspar köpte det 1864.', None),
   (8, 'Först byggdes en sommarvilla med sex torn. På 1870-talet fick den en våning till, och då blev det 35 rum.', None),
   (6, 'År 1905 blev stället bröllopsgåva till ett annat prinspar. Hon skapade trädgården, och skrev två böcker om den.', None),
   (4, 'I parken växer omkring 10 000 rhododendronbuskar. Den ligger vid Öresund, strax norr om Helsingborg.', None),
   (2, 'Det är ett slott. Ta kvinnonamnet Sofi, sätt dit ett e, och sist det man har när det är alldeles lugnt.', None)],
  fragor=[
   ('Vilken kung testamenterade slottet till Helsingborgs stad?', 'Gustaf VI Adolf', r'gusta[fv] (den )?(vi|6|sjatte)|gusta[fv] adolf|^(vi|6) adolf', 'Gustaf den sjätte Adolf'),
   ('År 1979 hölls den första konserten i parken. Vilken berömd skånsk sopran sjöng?', 'Birgit Nilsson', r'nils+on|birgit', None),
   ('Ordlek med långt hopp: rhododendron börjar nästan som en grekisk ö. Vad kallas jättestatyn som stod där under antiken?', 'Kolossen på Rhodos', r'[kc]olos+', None)],
  kallor='https://sv.wikipedia.org/wiki/Sofiero'),

 dict(id='ven', plats='Ön Ven', ratt=r'\bh?ven\b|uran+i?enborg|uraniborg|stjarneborg', aven=['Ven', 'Hven'],
  steg=[
   (10, 'En dansk kung lät en ung adelsman få platsen vi söker på 1570-talet. Där byggdes ett slott med laboratorium i källaren.', None),
   (8, 'Slottet stod inte tillräckligt stadigt. Därför grävdes nya rum ner i marken strax bredvid, så att instrumenten kunde stå stilla.', None),
   (6, 'Här mättes stjärnornas lägen noggrannare än någonsin förut, och det utan en enda kikare. Den var inte uppfunnen än.', None),
   (4, 'Det är en ö i Öresund. Färjan från Landskrona tar en halvtimme, och sedan tar man gärna cykeln.', None),
   (2, 'Börja med det ord man frågar med när man undrar över en person. Byt sedan m mot n.', None)],
  fragor=[
   ('Vad hette astronomen som bodde här?', 'Tycho Brahe', r'brahe|tycho|tyko', 'Tyko Brahe'),
   ('Vad blev han av med en bit av, i en duell när han var ung?', 'Näsan', r'\bnas(a|an|ben|benet|tipp|tippen)?\b', None),
   ('Ordlek med långt hopp: lägg till u och s efter öns namn, så får du en planet, och en tennisstjärna i förnamn. Vad heter hennes syster, som också har vunnit Wimbledon?', 'Serena Williams', r'ser+ena', None)],
  kallor='https://lex.dk/Uranienborg ; https://lex.dk/Tycho_Brahe ; https://www.uni-rostock.de/en/university/history/anniversary-of-the-university-2019/information/tycho-brahe-exhibition/the-island-hven/ ; https://en.wikivoyage.org/wiki/Ven'),

 dict(id='soderasen', plats='Söderåsens nationalpark', ratt=r'soderas|soder as|skaralid', aven=['Söderåsen', 'Skäralid'],
  steg=[
   (10, 'För omkring 110 miljoner år sedan fanns det en vulkan på platsen vi söker. En liten kulle av basalt är allt som är kvar.', None),
   (8, 'I soliga branter här lever tapetserarspindeln, Sveriges enda fågelspindel.', None),
   (6, 'Berget har spruckit upp i djupa dalar. I en av dem ligger en cirkelrund sjö, och många har undrat om den har någon botten.', None),
   (4, 'Från utsikten Kopparhatten ser man ner i en 90 meter djup dal med bokskog. Parken invigdes 2001 och ligger mitt i nordvästra Skåne.', None),
   (2, 'Det är en nationalpark. Namnet är ett väderstreck, och sedan ett ord för en långsträckt höjd.', None)],
  fragor=[
   ('Vad heter den runda sjön?', 'Odensjön', r'odens?j|oden sj', None),
   ('Enligt sägnen har Kopparhatten fått sitt namn av något som tillhörde en svensk soldat, och som fastnade på en gren. Vad var det?', 'Hans hjälm', r'hjalm', None),
   ('Ordlek med långt hopp: ta bort ringen över å, så blir en ås en as. Vilken as har en hammare som heter Mjölner?', 'Tor', r'\bth?or\b', None)],
  kallor='https://www.sverigesnationalparker.se/globalassets/soderasen/filer/soderasens-nationalpark-folder-sv--2024.pdf ; https://www.sverigesnationalparker.se/globalassets/soderasen/filer/soderasens-nationalpark-fordjupningsblad-kultur.pdf ; https://www.lansstyrelsen.se/skane/besoksmal/nationalparker/soderasens-nationalpark.html'),

 dict(id='lund', plats='Lunds domkyrka', ratt=r'\blund', aven=['Domkyrkan i Lund'],
  steg=[
   (10, 'När huset vi söker brann 1234 förstördes trätaket och allt av trä där inne. Men rummet under golvet klarade sig.', None),
   (8, 'Sandstenen hämtades i Höör, omkring fyra mil bort. Hela huset invigdes den 1 september 1145.', None),
   (6, 'Två gånger om dagen öppnas en liten dörr i ett gammalt ur, och de tre vise männen går förbi och bugar.', None),
   (4, 'I kryptan står en stenfigur och kramar en pelare. Enligt sagan är det jätten som byggde alltihop.', None),
   (2, 'Det är en domkyrka med två höga torn, i en universitetsstad. Staden heter som en liten skogsdunge.', None)],
  fragor=[
   ('Vad heter jätten i sagan?', 'Finn', r'\bfin+\b', None),
   ('Vilken medeltida julsång spelar uret?', 'In dulci jubilo', r'dul[cks]+i|jubilo', 'In dulci jubilo'),
   ('Ordlek med långt hopp: ordet krypta kommer av ett ord för dold. Vilket påhittat ämne, ofta grönt, gör Stålmannen svag?', 'Kryptonit', r'[kc]r[yi]pton', None)],
  kallor='https://www.svenskakyrkan.se/lund/lundsdomkyrka/historisk-oversikt ; https://www.svenskakyrkan.se/lund/lundsdomkyrka/3-det-astronomiska-uret ; https://www.svenskakyrkan.se/lund/lundsdomkyrka/7-kryptan-och-jatten-finn'),

 dict(id='malmohus', plats='Malmöhus slott', ratt=r'malmo', aven=['Malmöhus', 'Malmö slott'],
  steg=[
   (10, 'Platsen vi söker började som ett kastell 1434. Kungen som lät bygga det kom från Pommern.', None),
   (8, 'Omkring hundra år senare kom ett nytt hus på samma plats. Det är i dag Nordens äldsta bevarade renässansslott.', None),
   (6, 'På 1560-talet spärrades en skotsk earl in här. Han hade varit gift med drottning Maria Stuart.', None),
   (4, 'Från 1828 till 1909 var slottet fängelse. Sedan 1937 är det museum, omgivet av en vallgrav i en stor stad vid Öresund.', None),
   (2, 'Namnet är en sten som man får järn ur, sedan en ö, och sist ett hus.', None)],
  fragor=[
   ('Vilken titel är den skotske fången känd under, earl av vad?', 'Bothwell', r'bot+h?wel|hepburn', 'Bothwell'),
   ('Vilket år blev Skåne svenskt?', '1658', r'\b1658\b|femtioatta', None),
   ('Ordlek med långt hopp: Pommern börjar nästan som pommes. Vad betyder det franska ”pommes de terre” på svenska?', 'Potatis', r'potatis|jordapp|potat', None)],
  kallor='https://malmo.se/Uppleva-och-gora/Arkitektur-och-kulturarv/Malmos-historia/Platser-och-byggnader/Byggnader-A-O/Malmohus-slott.html ; https://en.wikipedia.org/wiki/Malm%C3%B6_Castle'),

 dict(id='smygehuk', plats='Smygehuk', ratt=r'smyg+e',
  steg=[
   (10, 'Hamnen på platsen vi söker var från början ett kalkbrott. Kalken blev murbruk och vit färg, och användes när man gjorde socker.', None),
   (8, 'Ett gammalt köpmansmagasin sägs ha varit ett näste för smugglare under Napoleonkrigen.', None),
   (6, 'Fyren från 1883 är ett vitt torn av nitade järnplåtar. Den släcktes 1975, när en fyr ute till havs tog över.', None),
   (4, 'Latituden är 55 grader och 20 minuter nord. Längre söderut än så kommer man inte i Sverige.', None),
   (2, 'Först går man tyst på tå. Sedan böjer man på knäna och sätter sig på … ja, just det.', None)],
  fragor=[
   ('Vid hamnen står en staty av en kvinna som sträcker sig mot havet, gjord av Axel Ebbe. Vad heter den?', 'Famntaget', r'famntag|famtag', None),
   ('Kvinnan som stod modell för statyn blev mormor till en amerikansk filmstjärna, känd från ”Kill Bill”. Vem?', 'Uma Thurman', r'\buma\b|t+h?urman', None),
   ('Ordlek med långt hopp: huk låter som Huck. Vem skrev boken om Huckleberry Finn?', 'Mark Twain', r'twain|tvain|clemens', None)],
  kallor='https://fyr.org/assets/pdf/broschyr/ny-smygehuk-fyrbroschyr-2022.pdf ; https://visittrelleborg.se/?p=255538 ; https://sv.wikipedia.org/wiki/Smygehamn ; https://en.wikipedia.org/wiki/Smygehuk'),

 dict(id='ales', plats='Ales stenar', ratt=r'\bales? ?s?ten|\bales\b|kaseberga', aven=['Ale stenar', 'Kåseberga'],
  steg=[
   (10, 'Alldeles intill platsen vi söker har arkeologer hittat spår av en grav som är omkring 5 500 år gammal.', None),
   (8, 'År 1916 reste man 40 stycken som hade fallit omkull. På 1950-talet jämnade en schaktmaskin ut sanden runt omkring.', None),
   (6, 'Var och en väger omkring fem ton. Tillsammans bildar de ett skepp som är 67 meter långt.', None),
   (4, 'De är 59 till antalet, och står 32 meter över havet på en ås öster om Ystad.', None),
   (2, 'Namnet börjar med ett engelskt ord för öl, och ett s. Sedan kommer det som en bonde plockar bort från sin åker.', None)],
  fragor=[
   ('Vilken dansk ö kan man se härifrån när det är klart väder?', 'Bornholm', r'bornhol', None),
   ('Vilken komiker och filmregissör kom på 1970-talet med idén att platsen pekar ut solstånden?', 'Hasse Alfredson', r'alfred?s+on|\bhasse\b|hans alfred', None),
   ('Ordlek med långt hopp: stenar heter stones på engelska. Vad heter sångaren i rockgruppen som rullar?', 'Mick Jagger', r'jag+er|\bmick\b', None)],
  kallor='https://sv.wikipedia.org/wiki/Ales_stenar'),

 dict(id='glimmingehus', plats='Glimmingehus', ratt=r'glim+ing',
  steg=[
   (10, 'En dansk riddare och amiral började bygga huset vi söker 1499. Familjen hade råd med glas från Venedig.', None),
   (8, 'Murarna är 2,4 meter tjocka längst ner. Inne i väggarna går kanaler som ledde upp varm luft från bottenvåningen.', None),
   (6, 'År 1676 gav Karl XI order om att huset skulle rivas, så att danskarna inte fick det. Det gick inte.', None),
   (4, 'Det är en medeltida borg på Österlen, bäst bevarad i Norden, med falska dörrar och hål att hälla kokande tjära genom.', None),
   (2, 'Namnet börjar som ett annat ord för att glittra, och slutar på hus.', None)],
  fragor=[
   ('Vad hette den tyske byggmästaren, som också arbetade med Lunds domkyrka?', 'Adam van Düren', r'du+ren|dyren', 'Adam van Dyren'),
   ('I ”Nils Holgerssons underbara resa” pågår ett krig om borgen. Vilka djur slåss om den?', 'Råttor (svartråttor och gråråttor)', r'ratt', 'Råttor, svarta mot grå'),
   ('Ordlek med långt hopp: allt är inte guld som glimmar. Vilket kemiskt tecken har guld?', 'Au', r'^(det ar )?a ?u$|\bau\b|\baurum\b', 'A, U')],
  kallor='https://sv.wikipedia.org/wiki/Glimmingehus ; https://en.wikipedia.org/wiki/Glimmingehus ; https://standardebooks.org/ebooks/selma-lagerlof/the-wonderful-adventures-of-nils/velma-swanston-howard/text/glimminge-castle'),

 dict(id='trefaldighet', plats='Heliga Trefaldighetskyrkan', ratt=r'trefaldig|[kc]h?ristiansta', aven=['Trefaldighetskyrkan', 'Trefaldighetskyrkan i Kristianstad'],
  steg=[
   (10, 'Huset vi söker invigdes 1628, men pengarna räckte inte till tornet. Det blev färdigt först 1865.', None),
   (8, 'Det finns 26 höga fönster. Räknar man varje liten ruta för sig blir det omkring 11 200.', None),
   (6, 'Valven bärs upp av smala pelare av granit. Taket är av bly, och väger flera hundra ton.', None),
   (4, 'En dansk kung lät bygga det i sin nya stad i nordöstra Skåne, grundad 1614. Staden fick hans eget namn.', None),
   (2, 'Det är en kyrka. Namnet står för Fadern, Sonen och den helige Ande, alla tre på en gång.', None)],
  fragor=[
   ('Vilken dansk kung lät bygga kyrkan? Ange även hans nummer.', 'Kristian IV', r'[kc]h?ristian (den )?(iv|4|fjarde)', 'Kristian den fjärde'),
   ('Orgelfasaden från 1631 är berömd. Vad hette orgelbyggaren?', 'Johan Lorentz', r'loren[tzs]+', 'Johan Lorents'),
   ('Ordlek med långt hopp: på engelska heter treenigheten Trinity. I vilken film från 1999 är Trinity en hackare i svart läder?', 'The Matrix', r'matrix', None)],
  kallor='https://www.svenskakyrkan.se/kristianstad/historik ; https://www.svenskakyrkan.se/kristianstad/lorentzorgeln ; https://en.wikipedia.org/wiki/Trinity_Church,_Kristianstad'),
]
for d in DELAR: d.setdefault('bild', ('', ''))

if __name__ == '__main__': bygg(META, DELAR, sys.argv[1:])
