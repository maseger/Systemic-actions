#!/usr/bin/env python3
"""Nyårsspåret: året 2026 i tio svenska orter. Allt innehåll på ett ställe. Direction, Ideas, text and design by MS, editing and generation by AI."""
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts/trail'))
from bygg_sv import bygg

META = dict(slug='nyarssparet', namn='Nyårsspåret', trakt='året som gick', kort='året 2026',
            franTill='från rymden i norr till havet i söder',
            blurb='genom Sverige 2026, från rymden i norr till havet i söder',
            tagline='Sverige 2026, från norr till söder', delningsbild='slottet', slut=' Gott nytt år!', kicker='NYÅRSSPÅRET · TIO ORTER, ETT ÅR', tema='nyar', omrade='genom året som gick')

DELAR = [
 dict(id='esrange', plats='Esrange utanför Kiruna', ratt=r'esrange|kiruna',
  steg=[
   (10, 'Platsen vi söker fyllde 60 år den 24 september 2026. Över 600 gånger har något lämnat den i hög fart.', None),
   (8, 'Strax före sommaren fick tolv experiment från nio länder följa med på en kort resa. De fick uppleva mer än sex minuter av tyngdlöshet.', None),
   (6, 'Med på samma färd fanns några röda hårstrån från en känd influencer. De kom 260 kilometer upp.', None),
   (4, 'Här skjuter man upp sondraketer, och 2028 är tanken att satelliter ska följa efter. Platsen ligger omkring fyra mil öster om Sveriges nordligaste stad.', None),
   (2, 'Det är en rymdbas. Namnet börjar på Es och slutar som ”räckvidd” på engelska.', None)],
  fragor=[
   ('Vad kallas influencern som skickade sina röda hårstrån till rymden?', 'Mustiga Mauri', r'mauri|mustig', None),
   ('Under 2026 flög människor runt månen för första gången sedan 1972. Vad hette uppdraget?', 'Artemis II', r'artemis', 'Artemis två'),
   ('Ordlek med långt hopp: rött hår kallas ”ginger” på engelska. Vilken julkaka har samma ord i sitt engelska namn?', 'Pepparkakan (gingerbread)', r'peppar ?kak|ginger ?bread|ginger ?snap', 'Pepparkakan. På engelska heter den gingerbread')],
  bild=('painted from photographs: the Esrange rocket range outside Kiruna in blue winter dusk, pyramid-shaped launch buildings and launch tower, a slim white sounding rocket climbing',
        'made from photographs: the Esrange launch area with its pyramid-shaped launch buildings and red lattice tower in a snowy forest at blue dusk'), kallor='https://overkalixdirekt.se/samhalle/esrange-firar-60-ar-vaxande-roll-i-europas-rymdsatsningar-135739 ; https://kirunanytt.se/samhalle/roda-harstran-och-tolv-experiment-skickades-till-rymden-fran-esrange-62634 ; https://www.svt.se/nyheter/lokalt/norrbotten/se-mauris-roda-harstran-skickas-till-rymden-fran-kiruna ; https://en.wikipedia.org/wiki/Esrange'),

 dict(id='kullberg', plats='Kullberg vid Junsele', ratt=r'kullberg|junsele',
  steg=[
   (10, 'I 19 dagar i våras direktsändes platsen vi söker i tv. Ingen kommentator sa ett ord.', None),
   (8, 'Sändningen började fem dagar för tidigt, eftersom våren hade så bråttom. Den slutade också i förtid, den 5 maj.', None),
   (6, 'Huvudpersonerna har gått samma väg i tusentals år. I år var det 41 av dem som simmade förbi kamerorna.', None),
   (4, 'Simmarna har långa ben och stor mule. De ska över Ångermanälven till sitt sommarbete.', None),
   (2, 'Det är älgarnas vadställe i Ångermanland. Byn heter som en kulle utan e, och ett berg.', None)],
  fragor=[
   ('Vad heter tv-programmet?', 'Den stora älgvandringen', r'algvandring|alg vandring', None),
   ('Rekordet är från 2024. Hur många älgar simmade över då? Tre för mycket eller för lite räknas som rätt.', '87', r'\b(8[4-9]|90)\b|attio ?(fyra|fem|sex|sju|atta|nio)|nittio\b', 'Åttiosju'),
   ('Ordlek med långt hopp: älg heter ”moose” i USA. Vilken luftig efterrätt låter likadant?', 'Mousse, till exempel chokladmousse', r'mous+e|mos+e|mus+e?\b', 'Mousse, till exempel chokladmousse')],
  bild=('two moose swimming across the wide calm Ångermanälven in early spring, forested ridge and patches of snow',
        'two moose at the edge of the wide calm river in early spring, forested ridge, last snow'), kallor='https://sv.wikipedia.org/wiki/Den_stora_%C3%A4lgvandringen ; https://www.svt.se/nyheter/lokalt/vasterbotten/nu-slutar-den-stora-algvandringen-sandas-tidigare-an-planerat ; https://www.svt.se/nyheter/lokalt/vasterbotten/nu-drar-algvandringen-igang-tidigare-an-utlovat'),

 dict(id='mora', plats='Mora', ratt=r'\bmora\b',
  steg=[
   (10, 'Den första söndagen i mars var 14 500 personer anmälda för att ta sig hit. Det snöade kraftigt och var en grad kallt.', None),
   (8, 'Segraren kom ensam in på upploppet, men precis bakom kom fyra lagkamrater. Samma lag tog alltså de fem första platserna.', None),
   (6, 'Under samma vecka vigdes femton par i ortens kyrka. Brudparen kunde komma dit på skidor.', None),
   (4, 'Loppet är nio mil långt och börjar i Sälen. Det påminner om en blivande kung, som åkte åt andra hållet.', None),
   (2, 'Här går Vasaloppet i mål. En berömd kniv har samma namn som orten.', None)],
  fragor=[
   ('Vem vann herrarnas Vasalopp 2026?', 'Oskar Kardin', r'kardin', None),
   ('Emilie Fleten vann damklassen för tredje gången. Vilket land kommer hon från?', 'Norge', r'norge|norway|norsk', None),
   ('Ordlek med långt hopp: från orten kommer en berömd golvklocka. Vad heter rocklåten från 1950-talet där man dansar klockan runt?', 'Rock Around the Clock', r'around the clock|rock around|rock a?round', None)],
  bild=('painted from photographs: Mora church with its tall slender spire on a red brick upper tower, ski tracks in falling snow',
        'made from photographs: Mora church and its separate red bell tower in snow, ski tracks in front'), kallor='https://vasaloppet.se/en/news/oskar-kardin-and-emilie-fleten-won-vasaloppet-2026/ ; https://www.mynewsdesk.com/se/vasaloppet/pressreleases/fantastic-achievements-from-vasaloppets-winter-week-2026-3436588 ; https://www.worldloppet.com/?p=34248'),

 dict(id='gavle', plats='Gävle', ratt=r'\bgavle|gefle',
  steg=[
   (10, 'I staden vi söker firade en berömdhet 60 år den 29 november 2026. Till kalaset hade jubilaren fått en helt ny stomme.', None),
   (8, 'Jubilaren visas direkt på nätet och skyddas av vakter. Det brukar behövas.', None),
   (6, 'Förra julen slutade det illa, när stormen Johannes drog in. Andra år har det varit kajor som ställt till det, eller något betydligt hetare.', None),
   (4, 'Staden ligger vid Bottenhavet. Härifrån kommer också ett kaffe som brukar bjudas vid oväntat besök.', None),
   (2, 'Den som fyllde år är en jättelik julbock av halm. Staden kallas porten till Norrland.', None)],
  fragor=[
   ('Halmen var också ny för året. Vilket sädesslag kommer den från?', 'Vete', r'\bvete', None),
   ('Ungefär hur många gånger har bocken brunnit sedan 1966: tio, tjugo eller trettio?', 'Trettio', r'trettio|\b30\b', None),
   ('Ordlek med långt hopp: bock heter ”goat” på engelska, och det ordet används också om den bäste genom tiderna. Vilken argentinsk fotbollsspelare, världsmästare 2022, brukar kallas så?', 'Lionel Messi', r'mes+i', None)],
  bild=('painted from photographs: the giant straw goat with red ribbons and large curved horns on Slottstorget in Gävle, snow, blue dusk',
        'made from photographs: the same straw goat on Slottstorget at blue hour'), kallor='https://yle.fi/a/7-10109637 ; https://www.visitgavle.se/sv/gavlebocken ; https://sv.wikipedia.org/wiki/G%C3%A4vlebocken ; https://gavlegoat.se/'),

 dict(id='uppsala', plats='Uppsala', ratt=r'up+sala',
  steg=[
   (10, 'Den 30 november trängdes omkring 20 000 personer på en idrottsplats i staden vi söker. De firade något som aldrig hade hänt förut.', None),
   (8, 'Kvällen före hade allt avgjorts i en annan stad, med ett mål i den 87:e minuten.', 'Kvällen före hade allt avgjorts i en annan stad, med ett mål i den åttiosjunde minuten.'),
   (6, 'Klubben från staden hade funnits i 119 år. Nu tog fotbollsherrarna sitt första SM-guld.', 'Klubben från staden hade funnits i hundranitton år. Nu tog fotbollsherrarna sitt första S M-guld.'),
   (4, 'Klubben har samma namn som natthimlens ljusaste stjärna. Staden har Sveriges äldsta universitet.', None),
   (2, 'Stadens namn börjar med motsatsen till ner. Sedan kommer en sal, och ett a.', None)],
  fragor=[
   ('Vad heter tränaren som ledde Sirius till guldet?', 'Andreas Engelmark', r'engelmark|engel mark', None),
   ('Vilket stockholmslag kunde ha tagit guldet, men förlorade i Västerås?', 'Hammarby', r'hammarby|bajen', None),
   ('Ordlek med långt hopp: Sirius kallas också Hundstjärnan. I vilken bokserie finns en Sirius som kan förvandla sig till en hund?', 'Harry Potter', r'pot+er|hogwarts', None)],
  bild=('painted from photographs: Uppsala cathedral with its twin spires over the river Fyrisån on a deep blue winter evening, one star brighter than the rest',
        'made from photographs: Uppsala cathedral above the river Fyrisån at blue hour in winter'), kallor='https://allsvenskan.se/nyheter/ik-sirius-svenska-mastare-2026/ ; https://www.fotbollskanalen.se/artiklar/allsvenskan/sirius-firade-guldet-pa-studenternas-inget-sm-guld-for-hammarby ; https://hurbra.se/sirius-sm-guld-2026-vagen-till-guldet/'),

 dict(id='slottet', plats='Stockholms slott', ratt=r'slott',
  steg=[
   (10, 'Den 13 juni bjöds det på supé här för familj och vänner. Dagen till ära var allt guldkantat, fast sex dagar för tidigt.', None),
   (8, 'Den rätta årsdagen var midsommarafton, så festen fick flyttas. Firandet sändes i tv.', None),
   (6, 'Nedanför huset steg ett par ombord på en slup, och roddes över vattnet till Djurgården.', None),
   (4, 'Femtio år tidigare, den 19 juni 1976, gifte sig paret i kyrkan alldeles intill.', None),
   (2, 'Huset ligger vid Gamla stan i Stockholm. Det har över 600 rum och en egen högvakt.', None)],
  fragor=[
   ('Vad heter den kungliga slupen?', 'Vasaorden', r'vasaord|vasa ord', None),
   ('Vilken låt framförde Abba på Operan kvällen före bröllopet 1976?', 'Dancing Queen', r'dancing ?que+n|dansing que+n', None),
   ('Ordlek med långt hopp: efter guldbröllopet väntar ett bröllop uppkallat efter en ädelsten. Vilken amerikansk sport spelas på en plan med samma namn?', 'Baseboll, på en diamant', r'base ?bol+|base ?bal+|softbol+|softbal+', 'Baseboll. Planen kallas diamant')],
  bild=('painted from photographs: Stockholm Palace seen from the water by Skeppsbron, with a long royal rowing barge in dark blue, white and gold',
        'made from photographs: Stockholm Palace seen across the water from Skeppsholmen in blue June evening light'), kallor='https://www.svt.se/nyheter/inrikes/kungaparets-guldbrollop-2026-har-ar-halltiderna ; https://www.svt.se/nyheter/inrikes/kungaparet-firar-guldbrollop-folj-firandet ; https://alxmedia.se/kungligt/kungaparets-guldbrollop-2026/'),

 dict(id='morko', plats='Mörkö', ratt=r'morko|hornings',
  steg=[
   (10, 'I maj 2026 fick två personer veta att staten betalar fyra miljoner kronor för något som de hade grävt upp på den här platsen.', None),
   (8, 'De letade egentligen efter metmask inför en fisketur.', None),
   (6, 'I stället tog spaden i en kopparkittel. I den låg över 24 000 silvermynt, den största myntskatt som hittats i Sverige.', None),
   (4, 'Platsen är en ö i skärgården söder om Södertälje.', None),
   (2, 'Tänk på motsatsen till ljus, och lägg till en ö.', None)],
  fragor=[
   ('Ungefär hur länge hade skatten legat gömd: 200, 800 eller 2 000 år?', '800 år', r'\b800\b|atta ?hundra', 'Omkring åttahundra år'),
   ('Vilken myndighet bestämde hur stor belöningen skulle bli?', 'Riksantikvarieämbetet', r'antikvar|\braa\b', None),
   ('Ordlek med långt hopp: vad kallas det när bedragare fiskar efter lösenord på nätet?', 'Nätfiske (phishing)', r'natfisk|nat fisk|phish|\bfishing|\bfisching', 'Nätfiske')],
  bild=('a small copper cauldron full of old silver coins half dug out of dark soil beside a spade, archipelago water between pines',
        'a wooded archipelago shore south of Södertälje in soft blue light, pines and calm water'), kallor='https://www.vk.se/2026-05-21/hittade-silverskatt-far-miljoner-a7075 ; https://www.svt.se/nyheter/lokalt/sodertalje/ ; https://en.wikipedia.org/wiki/H%C3%B6rningsholm_Hoard ; https://nu.se/skulle-grava-metmask-hittade-silverskatt-for-4-miljoner/'),

 dict(id='goteborg', plats='Göteborgs centralstation', ratt=r'goteborg|\bgbg\b',
  steg=[
   (10, 'Den 12 december invigdes en ny del av platsen vi söker. För att se den måste man ta sig ner under marken.', None),
   (8, 'Där nere finns fyra spår, med nummer 21 till 24. Perrongerna är 250 meter långa.', None),
   (6, 'Dagen därpå rullade de första vanliga tågen, mot Alingsås och Älvängen.', None),
   (4, 'Det var första delen av Västlänken som blev klar. Resten av tunneln väntas öppna 2030.', None),
   (2, 'Det är tågstationen i staden med Liseberg, Feskekôrka och Avenyn.', None)],
  fragor=[
   ('Två stationer till ska öppna i tunneln. Den ena är Korsvägen. Vad heter den andra?', 'Haga', r'\bhaga', None),
   ('En av de nya stationsbyggnaderna har lånat namn av en berömd station i New York. Vilken?', 'Grand Central', r'grand ?central', None),
   ('Ordlek med långt hopp: i stadens ordvitsar möter man ofta samma par. Den ena heter Kal. Vad heter den andra?', 'Ada', r'\bada\b', None)],
  bild=('painted from photographs: the new underground platforms of Gothenburg Central Station in Västlänken, bright platform hall and a waiting commuter train',
        'made from photographs: Gothenburg Central Station seen obliquely from Drottningtorget at blue dusk, steep metal roofs, tram rails'), kallor='https://via.tt.se/pressmeddelande/4675885/nu-rullar-tagen-genom-forsta-delen-av-vastlanken ; https://www.lokalpressen.se/forsta-taget-rullade-in--har-borjar-ett-nytt-goteborg-6.2.10332.239ec1d72b ; https://en.wikipedia.org/wiki/West_Link'),

 dict(id='vimmerby', plats='Astrid Lindgrens Värld i Vimmerby', ratt=r'vimmerby|lindgren|astrid',
  steg=[
   (10, 'Under 2026 kom 552 678 besökare hit. Så många har det aldrig varit tidigare.', None),
   (8, 'Det förra rekordet höll bara i ett år. I juli kom rekorden tätt.', None),
   (6, 'Här kan man möta en rövardotter, en man med propeller på ryggen och en pojke som ofta hamnar i snickerboden.', None),
   (4, 'Det är en teaterpark i Småland, där många av husen är byggda i liten skala.', None),
   (2, 'Parken är uppkallad efter författaren som hittade på Emil, Ronja och Karlsson på taket.', None)],
  fragor=[
   ('I september 2026 släpptes nya sånger om världens starkaste flicka. Vad heter hon?', 'Pippi Långstrump', r'pip+i|langstrump', None),
   ('Vad heter gården där Emil bor?', 'Katthult', r'kat+hult', None),
   ('Ordlek med långt hopp: läs Emil baklänges. Vilken frukt får du?', 'Lime', r'\blime', None)],
  bild=('a small red Småland farm with white corners, a carpenter shed, flag pole and wooden fence, early blue summer morning',
        'small red wooden houses with white corners along a cobbled lane in blue morning light'), kallor='https://www.dagensvimmerby.se/nyheter/e/329100/rekord-pa-rekord-2026-ett-galet-ar-for-astrid-lindgrens-varld/ ; https://www.vimmerbytidning.se/tagg/plats/astrid-lindgrens-varld ; https://www.mynewsdesk.com/se/astrid-lindgren-aktiebolag/tag/pippi-laangstrump'),

 dict(id='hallevik', plats='Strandvallen i Hällevik', ratt=r'hal+evik|strandval+en|mjal+by',
  steg=[
   (10, 'I juli 2026 spelades en europeisk cupmatch i fotboll på platsen vi söker, för första gången någonsin. Gästerna kom från Gibraltar.', None),
   (8, 'Hemmalaget vann med 3–0. Två av målen gjordes av en spelare från Färöarna.', 'Hemmalaget vann med tre noll. Två av målen gjordes av en spelare från Färöarna.'),
   (6, 'I höstas dög inte arenan enligt Uefas krav. Hemmamatchen mot ett lag från Andorra fick spelas i Helsingborg.', None),
   (4, 'Det är ett fiskeläge på Listerlandet i Blekinge. Året innan blev laget härifrån svenska mästare.', None),
   (2, 'Arenan ligger nära havet, och det hörs: först en strand och sedan en vall.', None)],
  fragor=[
   ('Vad heter klubben som spelar här?', 'Mjällby AIF', r'mjal+by|\bmaif\b', 'Mjällby'),
   ('Drömmen om Europa League tog slut mot ett österrikiskt lag. Vilken stad kommer det ifrån, känd för Mozart?', 'Salzburg', r'sal[tz]+s?burg', None),
   ('Ordlek med långt hopp: laget från Gibraltar heter Lincoln Red Imps. Vad hette den amerikanska presidenten Lincoln i förnamn?', 'Abraham', r'abraham|\babe\b', None)],
  bild=('painted from photographs: the football ground Strandvallen in Hällevik on flat sandy land, low stands, lattice floodlight masts, pine belt, beach and the Baltic behind',
        'the fishing harbour of Hällevik with small boats, red boathouses and a small white lighthouse in blue evening light'), kallor='https://www.fotbollskanalen.se/artiklar/champions-league-kval/mjallby-mot-lincoln-red-imps-champions-league-kval ; https://hurbra.se/mjallby-slovan-bratislava-cl-kval-2026-2/ ; https://uppdragsport.se/nyheter/2026-10-15-mjallby-inter-escaldes-2-0-forsta-europasegern ; https://www.svt.se/sport/fotboll/konates-dubbel-sankte-mjallby-i-europa-league-kvalet'),
]
bygg(META, DELAR, sys.argv[1:])
