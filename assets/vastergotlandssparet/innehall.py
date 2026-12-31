#!/usr/bin/env python3
"""Västergötlandsspåret: allt innehåll på ett ställe. Direction, Ideas, text and design by MS, editing and generation by AI."""
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts/trail'))
from bygg_sv import bygg

META = dict(slug='vastergotlandssparet', namn='Västergötlandsspåret', trakt='Västergötland',
            franTill='från Göta älv i väster till Vättern i öster',
            blurb='genom Västergötland, från Göta älv till Vättern',
            tagline='Västergötland, från Göta älv till Vättern', delningsbild='lacko')

DELAR = [
 dict(id='trollhattan', plats='Trollhättefallen', ratt=r'trol+h?at+', aven=['Trollhättan', 'Trollhättans fall', 'Trollhättans slussar'],
  steg=[
   (10, 'Platsen vi söker var länge ett stopp för alla båtar. Vid mitten av 1700-talet behövdes upp till 900 hästar för att dra godset förbi på land.', None),
   (8, 'I en jättegryta intill har kungligheter skrivit sina namn i berget, från Adolf Fredrik 1754 till vår egen tid.', None),
   (6, 'Christopher Polhem försökte bygga slussar här på 1700-talet, men det misslyckades. År 1800 var leden äntligen klar.', None),
   (4, 'Höjdskillnaden är 32 meter. Vattnet går oftast genom kraftverken, men några dagar i juli släpps det fritt, 300 000 liter i sekunden.', None),
   (2, 'Först ett sagoväsen ur skogen. Sedan nästan en hätta. Och sist det som vatten gör när marken tar slut.', None)],
  fragor=[
   ('Vilken älv är det?', 'Göta älv', r'\bgota\b', None),
   ('Vilket bilmärke byggdes länge i staden?', 'Saab', r'\bsa+b\b', None),
   ('Ordlek med långt hopp: på engelska heter fall också fall. Vilken Bondfilm från 2012 slutar på fall?', 'Skyfall', r'sky ?fal', None)],
  kallor='https://sv.wikipedia.org/wiki/Trollh%C3%A4tte_kanal ; https://www.vastsverige.com/visittrollhattanvanersborg/produkter/kungsgrottan/ ; https://bransch.trafikverket.se/contentassets/d67d6580c3484b2d894e506481c139dd/slussarnas-historia.pdf ; https://www.innovatum.se/wp-content/uploads/2014/05/vattenkraften.pdf ; https://www.vastsverige.com/en/trollhattan-vanersborg/produkter/trollhattan-waterfalls/'),

 dict(id='naas', plats='Nääs slott', ratt=r'\bna+s\b|\bnaass?lot', aven=['Nääs', 'Näs slott'],
  steg=[
   (10, 'Platsen vi söker köptes 1868 av en grosshandlare från Göteborg. Hans hustru hade varit sångerska, men hon dog redan året därpå.', None),
   (8, 'Några år senare öppnade han en skola här, först bara för pojkar. En yngre släkting kom med idén, och grosshandlaren betalade.', None),
   (6, 'Skolan blev en utbildning för lärare. Man arbetade med händerna, och platsen kallades Sveriges fönster mot världen.', None),
   (4, 'Huset ligger på en udde i sjön Sävelången, nära Floda, öster om Göteborg.', None),
   (2, 'Det är ett slott. Ta det som sitter mitt i ansiktet, lägg till ett ä, och hoppa över den sista bokstaven.', None)],
  fragor=[
   ('Vad hette grosshandlaren?', 'August Abrahamson', r'abraham', None),
   ('Skolämnet som platsen blev känd för fick ett eget ord på engelska, lånat från svenskan. Vilket?', 'Sloyd', r'sloyd|sloid|slojd', None),
   ('Ordlek med långt hopp: vilken snidad trädocka hade en näsa som växte när han ljög?', 'Pinocchio', r'pin+oc+h?i?o|pin+o[ck]+[ij]?o', None)],
  kallor='https://sok.riksarkivet.se/Sbl/pdf/5497 ; https://en.wikipedia.org/wiki/N%C3%A4%C3%A4s_Castle ; https://runeberg.org/sonaas/0012.html'),

 dict(id='torpa', plats='Torpa stenhus', ratt=r'\btorpa', aven=['Torpa', 'Torpa slott'],
  steg=[
   (10, 'Huset vi söker byggdes omkring 1470 av ett riksråd, som skydd mot danskarna. Sedan dess har det aldrig sålts, bara gått i arv.', None),
   (8, 'I många år användes det som sädesmagasin. Då måste taket hålla tätt, och därför är så mycket bevarat.', None),
   (6, 'Här sägs det spöka på fem olika sätt. En av sägnerna handlar om en flicka som murades in.', None),
   (4, 'Det är en medeltidsborg vid sjön Åsunden, öster om Borås, och den hörde till släkten Stenbock.', None),
   (2, 'Först en liten stuga på någon annans mark, med ett a på slutet. Sedan ett hus av det som bonden plockar bort från åkern.', None)],
  fragor=[
   ('Vilken kung hämtade sin tredje hustru här?', 'Gustav Vasa', r'\bvasa\b|gusta[fv] (den )?(i|1|forste)\b', None),
   ('Vad hette hon i förnamn?', 'Katarina', r'[kc]ath?arina|[kc]atrin|[kc]arin', None),
   ('Ordlek med långt hopp: Stenbocken är också ett stjärntecken. Vilket stjärntecken kommer närmast efter?', 'Vattumannen', r'vat+[ue]n?m', None)],
  kallor='https://sv.wikipedia.org/wiki/Torpa_stenhus ; https://en.wikipedia.org/wiki/Torpa_Castle'),

 dict(id='habo', plats='Habo kyrka', ratt=r'\bhabo\b', aven=['Habo'],
  steg=[
   (10, 'Två målare fick arbetet i huset vi söker. Lönen var tusen riksdaler, men färgerna fick de tillverka själva.', None),
   (8, 'De höll på från 1741 till 1743. Då var väggar, läktare och tak täckta av bilder ur Luthers katekes.', None),
   (6, 'Huset är byggt nästan som en katedral, med ett högt mittskepp och ett lägre på var sida. Men väggarna är av timmer.', None),
   (4, 'Tornet är bara till prydnad. Klockorna hänger i en stapel från 1760, och en bit österut ligger Vättern.', None),
   (2, 'Det är en kyrka. Ta ett annat ord för att äga, och sedan det som fågeln bygger i trädet.', None)],
  fragor=[
   ('Till vilket län hör kyrkan, fast den ligger i landskapet Västergötland?', 'Jönköpings län', r'jonkoping|jkpg', None),
   ('Vättern är Sveriges näst största sjö. Vilken är den tredje största?', 'Mälaren', r'\bmalar', None),
   ('Ordlek med långt hopp: byt a mot o, så blir Habo ett amerikanskt ord för luffare. Vem spelade luffaren med käpp och plommonstop i stumfilmerna?', 'Charlie Chaplin', r'chap+lin|charl[iey]+', None)],
  kallor='https://www.svenskakyrkan.se/habo/habo-kyrka ; https://sv.wikipedia.org/wiki/Habo_kyrka'),

 dict(id='karlsborg', plats='Karlsborgs fästning', ratt=r'[kc]arls? ?borg|\bvanas\b', aven=['Karlsborg', 'Vanäs fästning'],
  steg=[
   (10, 'Platsen vi söker skulle bli klar på 10 år. Det tog 90.', None),
   (8, 'Arbetet började 1819. Soldater, lantarbetare och fångar slet här, och omkring en miljon ton sand skyfflades till vallar.', None),
   (6, 'En enda byggnad är 678 meter lång, och hör till de längsta i Europa.', None),
   (4, 'Vid krig skulle kungen, regeringen och landets guld flyttas hit, till en udde i Vättern.', None),
   (2, 'Det är en fästning. Först namnet på många svenska kungar, sedan ett s, och sist ett annat ord för slott.', None)],
  fragor=[
   ('Sverige hade förlorat ett stort område 1809, och ville därför kunna försvara sig mitt i landet. Vilket område?', 'Finland', r'finland|finsk', None),
   ('Vem föreslog platsen? Han är mest känd för att ha lett bygget av Göta kanal.', 'Baltzar von Platen', r'platen|balt[sz]+ar', None),
   ('Ordlek med långt hopp: Borg är också ett efternamn. Vem förlorade mot Björn Borg i Wimbledonfinalen 1980?', 'John McEnroe', r'm[a]?c ?[ie]n+r', None)],
  kallor='https://sv.wikipedia.org/wiki/Karlsborgs_f%C3%A4stning ; https://www.vastsverige.com/karlsborg/karlsborgsfastning/artiklar/fastningshistoria/'),

 dict(id='ekornavallen', plats='Ekornavallen', ratt=r'e[ck]+[oa]r+na?',
  steg=[
   (10, 'På platsen vi söker begravde människor sina döda under omkring 4000 år.', None),
   (8, 'De äldsta gravarna är från omkring 3300 före Kristus, och de yngsta från vikingatiden.', None),
   (6, 'Den mest kända graven har en kammare av granit som är 13 meter lång. Folk i trakten kallade den för jätteugnen.', None),
   (4, 'Här finns gånggrift, hällkista, domarring och resta stenar på samma ställe, en och en halv mil norr om Falköping.', None),
   (2, 'Namnet börjar nästan som det röda djuret som samlar nötter, och slutar på en jordhög runt en gammal fästning, i bestämd form.', None)],
  fragor=[
   ('I några av stenarna finns små runda gropar som är inhuggna. Vad kallas de?', 'Skålgropar', r'skalgrop|alvkvarn', None),
   ('I den stora graven hittades bitar av pärlor. De var av stelnad kåda. Vad heter materialet?', 'Bärnsten', r'barnsten|\brav\b', None),
   ('Ordlek med långt hopp: i nordisk mytologi springer en ekorre upp och ner i världsträdet. Vad heter den?', 'Ratatosk', r'rat+[ao]?[td]?[ao]?t?[ao]sk', None)],
  kallor='https://www.lansstyrelsen.se/vastra-gotaland/besoksmal/kulturmiljoer/ekornavallen.html ; https://www.vastsverige.com/falkoping/produkter/ekornavallen/'),

 dict(id='hornborga', plats='Hornborgasjön', ratt=r'hornborg|trandans', aven=['Hornborga', 'Trandansen'],
  steg=[
   (10, 'Vid platsen vi söker har arkeologer hittat en hund som begravdes för omkring 9300 år sedan.', None),
   (8, 'På 1890-talet gick en ångbåt här i fyra år. Det fanns inga bryggor, så passagerarna fick ro ut eller låta sig bäras.', None),
   (6, 'Man sänkte vattnet flera gånger för att få mer jordbruksmark. Det blev mest vass, och på 1990-talet höjdes det igen.', None),
   (4, 'I mars och april samlas tusentals stora grå fåglar här, och dansar. Det är mellan Skara och Falköping.', None),
   (2, 'Det är en sjö. Först det som tjuren har två av på huvudet, sedan ett befäst slott, och ett a.', None)],
  fragor=[
   ('Vilken fågel är det som dansar?', 'Tranan', r'\btran', None),
   ('Hur många räknades en rekorddag i april 2019: omkring 7 000, 17 000 eller 27 000?', '27 000', r'\b27|tjugosju', None),
   ('Ordlek med långt hopp: på engelska heter fågeln crane. Vad heter psykiatern Crane i tv-serien från Seattle, i förnamn?', 'Frasier', r'fra[sz]+i?e?r|niles', None)],
  kallor='https://www.lansstyrelsen.se/vastra-gotaland/besoksmal/naturreservat/hornborgasjon.html ; https://sv.wikipedia.org/wiki/Hornborgasj%C3%B6n ; https://www.naturvardsverket.se/om-oss/aktuellt/nyheter-och-pressmeddelanden/2026/augusti/fran-utdikad-sjo-till-naturikon-naturum-hornborgasjon-firar-40-ar/'),

 dict(id='varnhem', plats='Varnhems klosterkyrka', ratt=r'\bvar+n+h?em', aven=['Varnhem', 'Varnhems kloster'],
  steg=[
   (10, 'Långt före munkarna låg en rik gård på platsen vi söker, med egen kyrka och en gravplats med upp till 3000 gravar.', None),
   (8, 'Kvinnan som ägde gården för omkring tusen år sedan hette Kata. Hennes grav syns i dag genom ett glasgolv.', None),
   (6, 'Munkarna kom från Alvastra 1150. Flera kungar ur Erikska ätten fick sina gravar här.', None),
   (4, 'I kyrkan ligger Birger jarl begravd. Den står nedanför berget Billingen, öster om Skara.', None),
   (2, 'Det är en klosterkyrka. Börja säga varning, men stanna efter fyra bokstäver. Gå sedan dit där du bor.', None)],
  fragor=[
   ('Vilken stad brukar Birger jarl räknas som grundare av?', 'Stockholm', r'stoc?k+?holm|sthlm', None),
   ('Vilken orden hörde munkarna till?', 'Cistercienserna', r'c?s?ist[ei]r', None),
   ('Ordlek med långt hopp: jarl heter earl på engelska. Vilken citrusfrukt ger smak åt teet Earl Grey?', 'Bergamott', r'bergamot', None)],
  kallor='https://www.vastsverige.com/kulturupplevelser/historiska-platser/varnhem/ ; https://sv.wikipedia.org/wiki/Varnhems_klosterkyrka'),

 dict(id='kinnekulle', plats='Kinnekulle', ratt=r'[kc]h?in+[ae]? ?[kc]ul+',
  steg=[
   (10, 'För omkring 300 miljoner år sedan trängde magma upp på platsen vi söker. Den stelnade till ett hårt lock, och locket har skyddat allt som ligger under.', None),
   (8, 'Under locket ligger gamla havsbottnar i lager, som i en tårta: sandsten, alunskiffer, kalksten och lerskiffer.', None),
   (6, 'Carl von Linné var här 1746, och skrev att det var en av de märkvärdigaste platserna i riket.', None),
   (4, 'Toppen ligger 306 meter över havet, med ett utsiktstorn och Vänern nedanför. På våren växer ramslöken tät.', None),
   (2, 'Det är ett berg. Namnet börjar nästan som den del av ansiktet som blir röd när man skäms, och slutar på ett litet berg.', None)],
  fragor=[
   ('Vilken svensk kung sägs ha blivit döpt i Husaby, vid bergets fot, omkring år 1000?', 'Olof Skötkonung', r'olo[fv]|skotkon', None),
   ('I kalkstenen finns fossil av ett utdött havsdjur med skalet i tre delar. Vad heter det?', 'Trilobit', r'tril+obit', None),
   ('Ordlek med långt hopp: ramslök luktar vitlök. Vilken greve från Transsylvanien skulle ha hållit sig borta?', 'Dracula', r'dra[ck]+ula', None)],
  kallor='https://www.lansstyrelsen.se/vastra-gotaland/besoksmal/naturreservat/kinnekulle.html ; https://www.vastsverige.com/lackokinnekulle/artiklar/geologiska-smultronstallen-pa-kinnekulle/'),

 dict(id='lacko', plats='Läckö slott', ratt=r'\bl[ae]c?k+o', aven=['Läckö'],
  steg=[
   (10, 'Huset vi söker började troligen som två eller tre enkla hus innanför en mur. En biskop lade grunden 1298.', None),
   (8, 'En senare ägare avrättades i Stockholm 1605. Han fick sitta på en stol, eftersom han hade så svår gikt.', None),
   (6, 'Magnus Gabriel De la Gardie byggde på en fjärde våning och en egen kyrka. I dag räknar man till omkring 248 rum.', None),
   (4, 'På somrarna spelas opera på borggården. Det ligger på Kållandsö i Vänern, norr om Lidköping.', None),
   (2, 'Det är ett slott. Namnet börjar med ett hål i båten, och slutar med land som har vatten runt om.', None)],
  fragor=[
   ('I taket i Kungssalen svävar tretton figurer. Vad föreställer de?', 'Änglar', r'\bangl|\bangel|kerub', None),
   ('Magnus Gabriel De la Gardies hustru hade en bror som blev kung av Sverige 1654. Vilken?', 'Karl X Gustav', r'[kc]arl (den )?(x|10|tionde)\b|[kc]arl gusta[fv]', 'Karl den tionde Gustav'),
   ('Ordlek med långt hopp: en läcka till tidningarna fick en amerikansk president på fall 1974. Vad heter skandalen, som börjar med vatten på engelska?', 'Watergate', r'water ?gate', None)],
  kallor='https://www.lackoslott.se/en/the-castle/history/ ; https://www.lackoslott.se/en/the-castle/interior/ ; https://en.wikipedia.org/wiki/L%C3%A4ck%C3%B6_Castle'),
]
for d in DELAR: d.setdefault('bild', ('', ''))

if __name__ == '__main__': bygg(META, DELAR, sys.argv[1:])
