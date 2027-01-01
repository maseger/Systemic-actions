#!/usr/bin/env python3
"""Västmanlandsspåret: allt innehåll på ett ställe. Direction, Ideas, text and design by MS, editing and generation by AI."""
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts/trail'))
from bygg_sv import bygg

META = dict(slug='vastmanlandssparet', namn='Västmanlandsspåret', trakt='Västmanland',
            franTill='från Bergslagens skogar i väster till silvret i öster',
            blurb='genom Västmanland, från Bergslagens skogar till silvret i Sala',
            tagline='Västmanland, från Bergslagen till Sala', delningsbild='stromsholm')

DELAR = [
 dict(id='loka', plats='Loka brunn', ratt=r'\bloka\b|\blokabrun', aven=['Loka', 'Loka Brunn'],
  steg=[
   (10, 'År 1761 kom kungen till platsen vi söker, för att bli av med sin huvudvärk. Han blev illamående och kräktes, men fick inte sluta.', None),
   (8, 'Gästerna delades in i tre klasser. De som inte kunde betala kallades gratister.', None),
   (6, 'Omkring år 1900 kom ungefär 500 gäster varje sommar. De flesta hade ont i leder och muskler, och badade i gyttja.', None),
   (4, 'Hit har man rest för hälsans skull sedan 1720. Platsen ligger mellan två sjöar i Hällefors kommun, och i dag finns här hotell och spa.', None),
   (2, 'Två ord. Det första står på flaskor med bubbelvatten, i nästan varje butik. Det andra är en gammal källa som man dricker ur.', None)],
  fragor=[
   ('Vad hette kungen med huvudvärken?', 'Adolf Fredrik', r'adolf', None),
   ('Hans son Gustav III trivdes här, och gav sig själv en titel. Vilket yrke sa han att han hade?', 'Trädgårdsmästare', r'tradgard', None),
   ('Ordlek med långt hopp: loca betyder galen på spanska. Vem sjöng Livin\' la Vida Loca 1999?', 'Ricky Martin', r'martin', None)],
  kallor='https://sv.wikipedia.org/wiki/Loka_brunn ; https://www.lansstyrelsen.se/orebro/besoksmal/kulturmiljoer/loka-brunn.html'),

 dict(id='nora', plats='Nora', ratt=r'\bnora\b', aven=['Nora stad'],
  steg=[
   (10, 'Staten ville att alla på platsen vi söker skulle flytta till en helt ny stad. De vägrade, och fick egna stadsrättigheter 1643 i stället.', None),
   (8, 'Carl von Linné kom hit 1746. Han skrev om två långa raka gator, ett stort grönt torg och snygga hus av trä.', None),
   (6, 'År 1856 öppnade järnvägen härifrån till Ervalla. Den var landets första för både passagerare och gods med normal spårvidd.', None),
   (4, 'Det är en av Sveriges bäst bevarade trästäder, vid en sjö nordväst om Örebro. Glassen här har ett hemligt recept från 1923.', None),
   (2, 'I en gammal visa är tre små gummor på väg till marknaden här. Det är också ett kvinnonamn på fyra bokstäver.', None)],
  fragor=[
   ('Deckarförfattaren Maria Lang hade staden som förebild för en påhittad stad med många mord. Vad heter den i böckerna?', 'Skoga', r'\bsk[ou]+ga', None),
   ('Tre städer samarbetar om sina gamla trähus, under namnet Tre Trästäder. Vilka är de två andra?', 'Eksjö och Hjo', r'eksjo.*\bhjo|\bhjo.*eksjo', None),
   ('Ordlek med långt hopp: i vilken pjäs av Henrik Ibsen är det Nora som går ut och stänger dörren efter sig?', 'Ett dockhem', r'doc?k+e?hem|dukkehjem|dol+.? ?s? ?house', None)],
  kallor='https://sv.wikipedia.org/wiki/Nora ; https://www.lansstyrelsen.se/orebro/besoksmal/kulturmiljoer/nora-ervalla-jarnvag.html ; https://freedomtravel.se/en/2023/05/gora-i-nora ; https://en.wikipedia.org/wiki/Nora,_Sweden'),

 dict(id='ljusnarsberg', plats='Ljusnarsbergs kyrka', ratt=r'\bljusna|\bkop+arbergs? ?kyrk', aven=['Ljusnarsberg', 'Kopparbergs kyrka'],
  steg=[
   (10, 'Mannen som ledde ett bygge på platsen vi söker ska ha suttit till häst hela tiden. Då kunde han fly om allt rasade.', None),
   (8, 'Huset stod klart på 1630-talet. Ett halvsekel senare sågades det itu, och den ena delen flyttades österut för att få plats med mer.', None),
   (6, 'Väggarna och taket är klädda med träspån. Väggarna är röda, och taket stryks med tjära.', None),
   (4, 'Det är en träkyrka med många smala spiror. Den har kallats Bergslagsbarockens drottning, och ligger i Kopparberg i Örebro län.', None),
   (2, 'Det är en kyrka. Namnet börjar med det som en lampa ger. Det slutar med något högt av sten.', None)],
  fragor=[
   ('Kyrkans stora klocka var en gåva 1637 från en drottning, som då var tio år gammal. Vad hette hon?', 'Kristina', r'[ck]h?ristina', None),
   ('Dopfunten från 1644 är gjord som en människa i arbetskläder. Vilket yrke har personen?', 'Präst', r'\bprast', None),
   ('Ordlek med långt hopp: ljus heter light på engelska. Vilken rymdhjälte i Toy Story har det ordet i efternamnet?', 'Buzz Lightyear', r'light ?y|\bbuz', None)],
  kallor='https://sv.wikipedia.org/wiki/Ljusnarsbergs_kyrka ; https://www.svenskakyrkan.se/linde-ljusnarsbergs-pastorat/ljusnarsbergs-kyrka ; https://www.lansstyrelsen.se/orebro/besoksmal/kulturmiljoer/ljusnarsbergs-kyrka.html'),

 dict(id='stripa', plats='Stripa gruva', ratt=r'\bstrip+a', aven=['Stripa'],
  steg=[
   (10, 'På platsen vi söker försökte forskare från sju länder ta reda på hur man bäst gömmer farligt avfall.', None),
   (8, 'En strejk här 1925 växte till en politisk strid. Året efter avgick hela den svenska regeringen.', None),
   (6, 'Malmen var randig. Man bröt den med avbrott från 1400-talet till 1977, till slut 450 meter ner.', None),
   (4, 'Det är en gruva vid Guldsmedshyttan i Lindesbergs kommun. De stora husen är av betong, med långa band av fönster.', None),
   (2, 'Det är en gruva. Tänk på det engelska ordet för rand, och byt den sista bokstaven mot ett a.', None)],
  fragor=[
   ('Vilken metall gjorde man av malmen?', 'Järn', r'\bjarn', None),
   ('Vad hette statsministern som avgick 1926?', 'Rickard Sandler', r'sandler', None),
   ('Ordlek med långt hopp: gruvan har troligen sitt namn efter den randiga malmen. Vilken amerikansk rockduo, med ränder i namnet, gjorde Seven Nation Army?', 'The White Stripes', r'white? ?strip', None)],
  kallor='https://sv.wikipedia.org/wiki/Stripa_gruva ; https://sv.wikipedia.org/wiki/Stripakonflikten ; https://sv.wikipedia.org/wiki/Regeringen_Sandler ; https://www.lansstyrelsen.se/orebro/besoksmal/kulturmiljoer/stripa-gruva.html'),

 dict(id='rodajorden', plats='Röda jorden', ratt=r'\broda? ?jord', aven=['Röda Jorden', 'Rödjorden'],
  steg=[
   (10, 'På platsen vi söker har man hittat ett enda verktyg, en liten yxa. Ingen har hittat spår av att någon bodde här.', None),
   (8, 'På 1960-talet högg man skog här. Då kom slagg fram ur marken, och senare grävde arkeologer fram gamla ugnar.', None),
   (6, 'Redan på 700-talet f.Kr. gjorde människor järn här. Det är det äldsta som har hittats i Bergslagen.',
       'Redan på sjuhundratalet före Kristus gjorde människor järn här. Det är det äldsta som har hittats i Bergslagen.'),
   (4, 'Marken är full av järn som har rostat. Platsen ligger i skogen nära Riddarhyttan, i Skinnskattebergs kommun.', None),
   (2, 'Två ord. Först färgen på en mogen tomat. Sedan planeten som vi bor på.', None)],
  fragor=[
   ('Ugnarna behövde mycket luft för att bli heta. Vilket redskap pumpade in den?', 'Blåsbälg', r'balg|balj|blasb', None),
   ('Vid gruvorna i Bastnäs, också nära Riddarhyttan, hittade forskare ett nytt grundämne 1803. Det fick namn efter himlakroppen Ceres. Vad heter det?', 'Cerium', r'\b[cs]erium', None),
   ('Ordlek med långt hopp: den röda planeten är en annan än vår. Vilken brittisk sångare undrade 1971 om det finns liv på den?', 'David Bowie', r'bowie|\bbowi', None)],
  kallor='https://sv.wikipedia.org/wiki/R%C3%B6da_Jorden ; https://www.naturkartan.se/sv/vastmanlands-lan/roda-jorden ; https://ekomuseum.se/en/besoksmalen/roda-jorden/ ; https://showcaves.com/english/se/mines/Bastnaes.html'),

 dict(id='arboga', plats='Arboga', ratt=r'\bar+bo+ga', aven=['Arboga stad'],
  steg=[
   (10, 'År 1985 höll kungen tal på platsen vi söker. Han började med att hälsa till folket i en helt annan stad.', None),
   (8, 'På 1570-talet bodde en av Gustav Vasas döttrar här. Hon kallade sig grevinna av staden.', None),
   (6, 'Munkar grundade ett kloster här 1285. Järnet från Bergslagen lastades om i hamnen vid ån.', None),
   (4, 'Ett möte här 1435 brukar kallas Sveriges första riksdag. Staden ligger i västra delen av Västmanlands län.', None),
   (2, 'Det är en stad. Namnet börjar som ordet arbete, och slutar som ordet yoga.', None)],
  fragor=[
   ('Vem valdes till ledare på mötet 1435?', 'Engelbrekt Engelbrektsson', r'eng[ei]lbr', None),
   ('Vilken stads invånare hälsade kungen till 1985, av misstag?', 'Örebro', r'orebro', None),
   ('Ordlek med långt hopp: namnet betyder ungefär en båge på ån. Vilket rockband, med namn efter en båge på himlen, startade gitarristen Ritchie Blackmore 1975?', 'Rainbow', r'rainbo', 'Rainbow')],
  kallor='https://sv.wikipedia.org/wiki/Arboga ; https://www.naturkartan.se/da/vastmanlands-lan/engelbrektstatyn'),

 dict(id='stromsholm', plats='Strömsholms slott', ratt=r'\bstroms?h?ol', aven=['Strömsholm'],
  steg=[
   (10, 'På platsen vi söker hänger fem porträtt i naturlig storlek, som en kung beställde 1673. Ingen av de fem är en människa.', None),
   (8, 'Två kungar, far och son, lärde sig rida här. Fadern kallade platsen hemma.', None),
   (6, 'Huset började byggas 1669 åt en änkedrottning. Arkitekten ritade också Drottningholm.', None),
   (4, 'Det är ett slott på en ö i Kolbäcksån, söder om Hallstahammar. Hit kommer man än i dag för att lära sig om hästar.', None),
   (2, 'Det är ett slott. Först ett annat ord för elektricitet. Sedan en liten ö.', None)],
  fragor=[
   ('Vad hette änkedrottningen som lät bygga slottet?', 'Hedvig Eleonora', r'hedvig|ele+ono', None),
   ('Här finns många gamla ekar. Förr var de skyddade i hela landet. Vad skulle staten bygga av dem?', 'Skepp', r'skep+|\bbat|fartyg|flot+', None),
   ('Ordlek med långt hopp: vilket australiskt rockband har tagit sitt namn från två sorters ström?', 'AC/DC', r'\bac ?d[ck]', 'A C D C')],
  kallor='https://sv.wikipedia.org/wiki/Str%C3%B6msholms_slott ; https://kungligaslotten.se/english/royal-palaces-and-sites/stromsholm-palace/history.html ; https://kungligaslotten.se/english/articles-and-movies/news/2018-04-13-ehrenstrahls-equine-portrait.html ; https://www.lansstyrelsen.se/vastmanland/besoksmal/naturreservat/stromsholm.html'),

 dict(id='anundshog', plats='Anundshög', ratt=r'\banun+[dt]', aven=['Anunds hög', 'Anundshögen'],
  steg=[
   (10, 'År 1788 kom några drängar hit för att plundra platsen vi söker. De gömde jorden de grävde upp bland träden.', None),
   (8, 'Forskare har letat i marken med radar. De hittade en 200 meter lång rad av gropar, där det en gång kan ha stått stora stenar.', None),
   (6, 'Här finns också stenar som står uppställda som två stora skepp. Vart och ett är mer än 50 meter långt.', None),
   (4, 'Det är Sveriges största gravhög, ungefär nio meter hög. Den ligger i Badelunda, strax utanför Västerås.', None),
   (2, 'Ta fågeln and, och stoppa in bokstäverna u och n före d:et. Sedan kommer ett s, och ett ord för kulle.', 'Ta fågeln and, och stoppa in bokstäverna u och n före bokstaven d. Sedan kommer ett s, och ett ord för kulle.')],
  fragor=[
   ('På medeltiden möttes folk här för att döma och bestämma. Vad kallades ett sådant möte?', 'Ting', r'\bting', None),
   ('Vägen förbi platsen kan ha varit en del av den nya kungens resa genom landskapen. Vad hette resan?', 'Eriksgata', r'erik+s? ?gat', None),
   ('Ordlek med långt hopp: en and är släkt med ankorna. Vilken rik anka badar i sin egen hög av pengar?', 'Joakim von Anka', r'joa[ck]h?im|von ?anka|scro+ge', None)],
  kallor='https://sv.wikipedia.org/wiki/Anundsh%C3%B6g ; https://anundshog.se/spraksidor/english/explore/anundshog.4.18a7cdc416d6d4515e255cb3.html ; https://www.lansstyrelsen.se/vastmanland/besoksmal/naturreservat/badelunda.html'),

 dict(id='domkyrkan', plats='Västerås domkyrka', ratt=r'\bdomkyrk|\bvasteras ?(dom|kyrk|kat)|\bkatedral', aven=['Domkyrkan', 'Domkyrkan i Västerås'],
  steg=[
   (10, 'År 2013 stal någon en krona och en spira från platsen vi söker. De hittades i ett dike.', None),
   (8, 'År 1958 öppnade forskare en kista här. I den hittade de spår av gift.', None),
   (6, 'Blixten slog ner i tornet 1691. Den nya spiran ritades av Tessin den yngre, och når nästan 92 meter upp.', None),
   (4, 'Det är en stor kyrka av rött tegel, i en stad vid Mälaren. I början av 1500-talet fick den sin nuvarande form.', None),
   (2, 'Det är en kyrka med egen biskop. Staden börjar med väderstrecket där solen går ner, och slutar med en lång rygg av grus.', None)],
  fragor=[
   ('Vilken kung låg i kistan?', 'Erik XIV', r'\b[ae]ri[ck]', None),
   ('Biskop Rudbeckius grundade en skola i staden 1623, den första av sitt slag i landet. Vilken sorts skola?', 'Gymnasium', r'gym+n', None),
   ('Ordlek med långt hopp: giftet i kistan var arsenik. I en svart komedi med Cary Grant hör giftet ihop med något gammalt och vackert av tyg. Vad?', 'Gamla spetsar', r'spets|\blace', None)],
  kallor='https://sv.wikipedia.org/wiki/V%C3%A4ster%C3%A5s_domkyrka ; https://www.svenskakyrkan.se/vasteras/mycket-har-hant-i--kring-vasteras-domkyrka'),

 dict(id='sala', plats='Sala silvergruva', ratt=r'\bsala\b|\bsalas? ?silv|\bsilvergruv', aven=['Sala', 'Silvergruvan i Sala'],
  steg=[
   (10, 'I augusti 1687 satte sig kungen i en blå tunna. I den hissades han 190 meter ner, på platsen vi söker.', None),
   (8, 'På 1500- och 1600-talen fick krigsfångar och straffångar arbeta här.', 'På femtonhundratalet och sextonhundratalet fick krigsfångar och straffångar arbeta här.'),
   (6, 'Karl IX kallade platsen rikets förnämsta klenod. Metallen härifrån blev mynt.', None),
   (4, 'Det är en gruva, mer än 300 meter djup, i östra Västmanland. I ett rum 155 meter ner har man kunnat sova över.', None),
   (2, 'Det är en gruva. Först ordet sal med ett a på slutet. Sedan metallen som den som kommer tvåa får.', None)],
  fragor=[
   ('Förr eldade man mot berget, så att det sprack. Vad kallas den metoden?', 'Tillmakning', r'til+ ?ma[ck]+', None),
   ('Vad hette kungen som åkte i tunnan?', 'Karl XI', r'\b[ck]arl (xi|11|den (elfte|11))\b|\belfte', None),
   ('Ordlek med långt hopp: silver heter argentum på latin. Vilket land, som vann fotbolls-VM 2022, har sitt namn därifrån?', 'Argentina', r'argentina', None)],
  kallor='https://sv.wikipedia.org/wiki/Sala_silvergruva ; https://www.salasilvergruva.se/en/gora-uppleva/utstallningar/ ; https://showcaves.com/english/se/mines/Sala.html ; https://freedomtravel.se/en/2024/08/besoka-sala-silvergruva'),
]
for d in DELAR: d.setdefault('bild', ('', ''))

if __name__ == '__main__': bygg(META, DELAR, sys.argv[1:])
