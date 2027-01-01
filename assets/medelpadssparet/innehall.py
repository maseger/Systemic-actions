#!/usr/bin/env python3
"""Medelpadsspåret: allt innehåll på ett ställe. Direction, Ideas, text and design by MS, editing and generation by AI."""
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts/trail'))
from bygg_sv import bygg

META = dict(slug='medelpadssparet', namn='Medelpadsspåret', trakt='Medelpad',
            franTill='från skogarna i väster till Bottenhavet i öster',
            blurb='genom Medelpad, från skogarna i väster till Bottenhavet',
            tagline='Medelpad, från skogarna till Bottenhavet', delningsbild='borgsjo')

DELAR = [
 dict(id='havero', plats='Haverö strömmar', ratt=r'haver+o|hav+r?eo', aven=['Haverö', 'Haveröströmmarna'],
  steg=[
   (10, 'På platsen vi söker fanns det gott om kräftor. År 2000 dog de, och ingen har kunnat förklara varför.', None),
   (8, 'I skogen intill finns gropar som jägarna grävde. Där fångade man ren och älg ända till slutet av 1800-talet.', None),
   (6, 'Kvarnen vid vattnet byggdes 1854, och malde till mitten av 1940-talet. Strömstaren stannar här hela vintern.', None),
   (4, 'Älven Ljungan delar sig i tre grenar och rinner fritt, och det är ovanligt i dag. Platsen ligger längst i väster, i Ånge kommun.', None),
   (2, 'Namnet börjar nästan som sädesslaget i gröten, med ett ö på slutet. Sedan kommer vatten som har bråttom.', None)],
  fragor=[
   ('I vattnet lever en mussla som ibland har något dyrbart i skalet. Vad heter den?', 'Flodpärlmussla', r'parlm', None),
   ('Förr flöt timret här, på väg till sågverken vid kusten. Vad kallas det arbetet?', 'Flottning', r'flot+', None),
   ('Ordlek med långt hopp: havre heter oats på engelska. Vilken popduo, med nästan samma ord i namnet, sjöng Maneater 1982?', 'Hall & Oates', r'\boate?s\b|\bhall\b', None)],
  kallor='https://www.lansstyrelsen.se/vasternorrland/besoksmal/naturreservat/havero-strommar ; https://sv.wikipedia.org/wiki/Haver%C3%B6_str%C3%B6mmar'),

 dict(id='borgsjo', plats='Borgsjö kyrka', ratt=r'bor[gj]+ ?s?jo', aven=['Borgsjö'],
  steg=[
   (10, 'Nära platsen vi söker finns skyttegravar från 1600-talet. Då var det här en gränsbygd mot Norge.', None),
   (8, 'Huset byggdes 1766 till 1771, i den lekfulla stil som heter rokoko. En del av materialet kom från det äldre huset som revs.', None),
   (6, 'I närheten finns en källa. Där sägs pilgrimerna ha släckt törsten, på väg till Nidaros.', None),
   (4, 'Intill står en klockstapel från 1782, med åtta sidor och lökkupol. Den har kallats kungen bland Nordens trätorn. Platsen ligger i Ånge kommun.', None),
   (2, 'Det är en kyrka. Ta ett annat ord för slott, och lägg till ett stort vatten med land runt om.', None)],
  fragor=[
   ('Pilgrimsleden förbi kyrkan har sitt namn efter en norsk helgonkung. Vad hette han i förnamn?', 'Olof', r'\bola?[fv]|\bolo[fv]|\bola\b', None),
   ('Vad heter staden Nidaros i dag?', 'Trondheim', r'trondh?[eij]+m|tronhe[ij]+m', None),
   ('Ordlek med långt hopp: klockstapeln har en lökkupol. Vilken grön filmfigur säger att han har lager, precis som en lök?', 'Shrek', r'\bs[hc]?h?rec?k', None)],
  kallor='https://sv.wikipedia.org/wiki/Borgsj%C3%B6_kyrka ; https://www.ange.se/en/start/move-here/live-well/residential-areas/borgsjo-parish/history-of-borgsjo-parish'),

 dict(id='flataklocken', plats='Flataklocken', ratt=r'flat+[ae]? ?[ck]loc?[ck]', aven=['Flata klocken'],
  steg=[
   (10, 'Platsen vi söker räknades fram med en bit kartong och en nål.', None),
   (8, 'År 1947 gick en liten expedition hit. Med var en chefredaktör, en upptäcktsresande och en orienterare.', None),
   (6, 'Det är ett berg, 465 meter över havet, med milsvid utsikt över skogarna.', None),
   (4, 'Forskare hade räknat ut var Sverige skulle väga jämnt. Punkten hamnade här, nära Torpshammar och Munkbysjön.', None),
   (2, 'Först ett annat ord för platt, med ett a på slutet. Sedan nästan det som ringer i kyrktornet.', None)],
  fragor=[
   ('På kartongkartan flyttades två stora öar intill fastlandet. Vilka?', 'Öland och Gotland', r'\boland.*gotland|gotland.*\boland', None),
   ('I vilket län ligger berget?', 'Västernorrlands län', r'vasternor', None),
   ('Ordlek med långt hopp: klocka heter clock på engelska. Vilken film av Stanley Kubrick från 1971 har både ett urverk och en frukt i titeln?', 'A Clockwork Orange', r'clock ?work|apelsin', 'A Clockwork Orange')],
  kallor='https://sv.wikipedia.org/wiki/Flataklocken ; https://en.wikipedia.org/wiki/Geographical_center_of_Sweden ; https://www.naturkartan.se/en/vasternorrlands-lan/flataklocken-465-moh-sveriges-geografiska-mittpunkt'),

 dict(id='liden', plats='Lidens gamla kyrka', ratt=r'\blide?ns?\b', aven=['Liden', 'Lidens kyrka'],
  steg=[
   (10, 'Huset vi söker förstördes med flit 1856. Man ville ha teglet, men bruket var så hårt att bara ett hundratal stenar gick att få loss hela.', None),
   (8, 'Sedan stod det tomt i mer än 50 år, utan fönster och dörrar. Från 1911 räddades det, och de gamla målningarna knackades fram.', None),
   (6, 'Enligt gamla anteckningar var det en munk från Finland som började bygga 1483. Han drunknade i älven samma år som huset blev klart.', None),
   (4, 'Här begravdes mannen som råkade tömma en hel sjö 1796. Det är en medeltidskyrka i en älvdal, 45 kilometer nordväst om Sundsvall.', None),
   (2, 'Det är en gammal kyrka. Ta ordet liten, och byt bokstaven i mitten mot ett d.', None)],
  fragor=[
   ('Klockstapeln förstördes 1721, när ett annat lands soldater härjade längs kusten och älven. Vilket land?', 'Ryssland', r'\brys+', None),
   ('I socknen ligger två små gårdsgrupper med namn efter storstäder, omkring 500 meter från varandra. Den ena heter Stockholm. Vad heter den andra?', 'Göteborg', r'gote?bor|\bgbg\b', None),
   ('Ordlek med långt hopp: kasta om bokstäverna i Liden, så får du linde, som nästan är ett träd. Vilken svensk botaniker har sitt efternamn efter en lind?', 'Carl von Linné', r'\blin+(e|ae)', None)],
  kallor='https://sv.wikipedia.org/wiki/Lidens_gamla_kyrka ; https://sv.wikipedia.org/wiki/Lidens_socken,_Medelpad'),

 dict(id='hogom', plats='Högoms gravfält', ratt=r'\bhogo?m', aven=['Högom'],
  steg=[
   (10, 'På platsen vi söker tog det kanske 80 personer två månader att bygga en enda av dem.', None),
   (8, 'År 1949 började arkeologer gräva här. Det de hittade göts in i gips, ett paket på nio ton, och fraktades till Stockholm.', None),
   (6, 'Mannen i paketet hade lagts på ett björnskinn omkring år 500, med vapen och hästutrustning. Av mycket fanns det två: två kammar, två saxar, två glas.', None),
   (4, 'Det är ett gravfält i västra Sundsvall. Fyra av kullarna är nästan 40 meter breda och upp till 5 meter höga.', None),
   (2, 'Namnet börjar med motsatsen till låg. Sedan kommer ett litet ord på två bokstäver, som man säger när något inte är säkert.', None)],
  fragor=[
   ('Omkring år 536 blev somrarna i Norden mycket kalla. Vad kallas den långa vintern i nordisk mytologi, före världens undergång?', 'Fimbulvintern', r'fimbul', None),
   ('Vid gravfältet står en sten med inristad text från vikingatiden. Vad kallas en sådan sten?', 'Runsten', r'\brun', None),
   ('Ordlek med långt hopp: hög heter high på engelska. Vilken västernfilm med Gary Cooper, där klockan går mot tolv, börjar på det ordet?', 'High Noon', r'high ?no+n|sherif+en', 'High Noon')],
  kallor='https://sv.wikipedia.org/wiki/H%C3%B6goms_gravf%C3%A4lt ; https://www.ancient-history-sites.com/?p=262360 ; https://www.spottinghistory.com/view/2322/hogom-grave-field'),

 dict(id='stenstan', plats='Stenstan', ratt=r'\bstens?ta|\bsundsval+', aven=['Stenstaden', 'Sundsvall', 'Sundsvalls centrum'],
  steg=[
   (10, 'En gnista från en ångbåt räckte, tror man. Nio timmar senare låg platsen vi söker i ruiner, och 9 000 människor var utan hem.', None),
   (8, 'Kungen kom redan klockan tre natten efter. Med sig hade han sängkläder, vin och ungefär 70 tält.', None),
   (6, 'När allt byggdes upp igen blev trähus förbjudna i centrum. Mitt genom staden drogs en bred gata, för att stoppa elden.', None),
   (4, 'På ett torn vid Stora torget sitter en eldsprutande drake, som skydd mot brand. Staden ligger vid kusten i Medelpad.', None),
   (2, 'Det är ett smeknamn på en hel stadskärna. Först det som husen byggdes av i stället för trä. Sedan en stad, som man säger det till vardags.', None)],
  fragor=[
   ('Vad hette kungen som kom med tälten?', 'Oscar II', r'\bos[ck]+ar', None),
   ('Samma dag, den 25 juni 1888, brann en annan stad i Norrland. Vilken?', 'Umeå', r'\bumea', None),
   ('Ordlek med långt hopp: sten heter stone på engelska. Vilket engelskt rockband har låtit sina rulla sedan 1962?', 'Rolling Stones', r'rol+ing|\bstones', None)],
  kallor='https://sv.wikipedia.org/wiki/Sundsvallsbranden ; https://sv.wikipedia.org/wiki/Stenstan ; https://visitsweden.com/where-to-go/northern-sweden/medelpad/magnificent-stone-city-sundsvall-architecture/'),

 dict(id='alnon', plats='Alnön', ratt=r'\baln?o', aven=['Alnö'],
  steg=[
   (10, 'Platsen vi söker har gett namn åt en ovanlig bergart, som har kommit upp snabbt från stora djup.', None),
   (8, 'För omkring 580 miljoner år sedan fanns det troligen en vulkan här. Magman samlades i en kammare tre till fyra kilometer ner.', None),
   (6, 'På slutet av 1800-talet låg sågverken tätt längs stränderna. Då kallades platsen de sexton sågarnas ö.', None),
   (4, 'När bron hit invigdes 1964 var den Sveriges längsta, 1 042 meter. I norr står en vit kyrka från 1100-talet.', None),
   (2, 'Det är en ö. Namnet börjar med ett lövträd på två bokstäver, som gärna växer vid vatten och har små kottar.', None)],
  fragor=[
   ('Vilken bro tog över rekordet som Sveriges längsta 1972?', 'Ölandsbron', r'\boland', None),
   ('Härifrån kommer en berömd dopfunt från 1100-talet, med både kristna och fornnordiska bilder. Vilket material är den gjord av?', 'Trä', r'\btra', None),
   ('Ordlek med långt hopp: Al är också ett förnamn. Vilken gangster i Chicago hette så, och åkte till sist fast för skattebrott?', 'Al Capone', r'[ck]apone', None)],
  kallor='https://sv.wikipedia.org/wiki/Aln%C3%B6n ; https://www.uu.se/nyheter/2013/2013-04-22-processerna-bakom-alnons-ovanliga-bergarter-undersokta ; https://sv.wikipedia.org/wiki/Aln%C3%B6_gamla_kyrka'),

 dict(id='merlo', plats='Merlo slott', ratt=r'\bmerlo', aven=['Merlo', 'Villa Merlo'],
  steg=[
   (10, 'I omkring 70 år bodde ingen i huset vi söker. I stället stod där hyllor med gamla papper, till slut omkring 5 000 meter.', None),
   (8, 'Teglet är gult och kom från Flensburg. Arkitekten som började rita for utomlands, och en annan fick ta över.', None),
   (6, 'Det byggdes 1883 till 1885 som sommarbostad åt en träpatron. En sal är sju och en halv meter hög, för att likna en riddarsal.', None),
   (4, 'Huset ligger i en park i Timrå. I parken fanns en konstgjord ö, smyckad med snäckor från tropiska hav.', None),
   (2, 'Det är ett slott. Tänk på en druva i röda viner från Bordeaux, och ta bort den sista bokstaven.', None)],
  fragor=[
   ('Vad hette träpatronen i efternamn?', 'Bünsow', r'\bb[uy]e?n[sz]+o', None),
   ('Vilket skogsbolag hade sitt arkiv i huset?', 'SCA', r'\bs ?c ?a\b|cel+ulosa', 'S C A'),
   ('Ordlek med långt hopp: merlo betyder koltrast på italienska. Vilken låt med Beatles från 1968 handlar om en koltrast?', 'Blackbird', r'black ?bird', 'Blackbird')],
  kallor='https://sv.wikipedia.org/wiki/Merlo_slott ; https://naringslivshistoria.se/en/news/a-new-film-about-villa-merlo-scas-previous-corporate-archive/'),

 dict(id='delta', plats='Indalsälvens delta', ratt=r'\bindals?|\bdelta', aven=['Indalsdeltat', 'Deltat', 'Indalsälven'],
  steg=[
   (10, 'Platsen vi söker vilar på mer än 60 meter sand, och den ändrar form hela tiden.', None),
   (8, 'En natt i juni 1796 växte platsen kraftigt. Långt uppströms hade en hel sjö runnit ut.', None),
   (6, 'De yttersta öarna är unga. Smackgrundet och Laxgrundet kom först, i slutet av 1800-talet.', None),
   (4, 'På en av öarna ligger en flygplats, och bilarna på E4 kör över på broar. Det är i Timrå, norr om Sundsvall.', 'På en av öarna ligger en flygplats, och bilarna på E fyra kör över på broar. Det är i Timrå, norr om Sundsvall.'),
   (2, 'Först namnet på en älv, med ordet dal i mitten. Sedan den fjärde bokstaven i det grekiska alfabetet.', None)],
  fragor=[
   ('Vad kallades mannen som råkade tömma sjön?', 'Vildhussen', r'hus+', None),
   ('En fors tystnade för alltid när sjön försvann. Vad heter den platsen i dag?', 'Döda fallet', r'doda? ?fal+', None),
   ('Ordlek med långt hopp: Delta är också ett flygbolag. I vilken amerikansk stad, som hade sommar-OS 1996, har det sitt huvudkontor?', 'Atlanta', r'atlanta', None)],
  kallor='https://www.lansstyrelsen.se/vasternorrland/besoksmal/naturreservat/indalsalvens-delta.html ; https://sv.wikipedia.org/wiki/Indals%C3%A4lven ; https://en.wikipedia.org/wiki/D%C3%B6da_fallet'),

 dict(id='galtstrom', plats='Galtströms bruk', ratt=r'\bgal+t? ?s?trom', aven=['Galtström'],
  steg=[
   (10, 'År 1721 förstörde fientliga soldater mycket på platsen vi söker. Men kyrkan, sågen och kvarnen fick stå kvar.', None),
   (8, 'På 1860-talet fick platsen en egen smalspårig järnväg. I dag kör en förening ett gammalt tåg här.', None),
   (6, 'Det var landskapets första järnbruk. Det grundades 1673, och lades ner 1916.', None),
   (4, 'Masugnen, herrgården och träkyrkan från 1680 finns kvar. Platsen ligger vid havet i Njurunda, söder om Sundsvall.', None),
   (2, 'Det är ett bruk. Namnet börjar med en gris av hankön, och slutar med vatten som rör sig.', None)],
  fragor=[
   ('Masugnen eldades med ett svart bränsle, gjort av ved i milor. Vad heter det?', 'Träkol', r'\btrakol|\bkol\b', None),
   ('Ångloket som kör här har samma namn som en listig gud i nordisk mytologi. Vilket?', 'Loke', r'\blo[kc]+[ei]', None),
   ('Ordlek med långt hopp: i Valhall äter man samma galt varje kväll, och nästa dag lever den igen. Vad heter galten?', 'Särimner', r'\bsa?e?h?rimn', None)],
  kallor='https://www.lansstyrelsen.se/vasternorrland/besoksmal/kulturmiljoer/galtstroms-bruk.html ; https://sca.com/en/forest/scas-forests/welcome-to-our-forest/galtstrom-ironworks ; https://sv.wikipedia.org/wiki/Galtstr%C3%B6ms_bruk'),
]
for d in DELAR: d.setdefault('bild', ('', ''))

if __name__ == '__main__': bygg(META, DELAR, sys.argv[1:])
