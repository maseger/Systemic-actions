#!/usr/bin/env python3
"""Södermanlandsspåret: allt innehåll på ett ställe. Direction, Ideas, text and design by MS, editing and generation by AI."""
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts/trail'))
from bygg_sv import bygg

META = dict(slug='sodermanlandssparet', namn='Södermanlandsspåret', trakt='Södermanland',
            franTill='från sjöarna i väster till den yttersta skärgården i öster',
            blurb='genom Södermanland, från sjöarna i väster till den yttersta skärgården',
            tagline='Södermanland, från sjöarna till skärgården', delningsbild='gripsholm')

DELAR = [
 dict(id='julita', plats='Julita gård', ratt=r'\bjulita', aven=['Julita'],
  steg=[
   (10, 'Munkar bodde på platsen vi söker i ungefär 350 år. När forskare grävde här hittade de mängder av fiskben.', None),
   (8, 'Löjtnanten som ägde allt här gifte sig aldrig. Han dog 1941, och lämnade alltihop till ett museum.', None),
   (6, 'Han började samla gamla hus från trakten 1907. Till slut hade han ett eget litet Skansen, med en egen kyrka.', None),
   (4, 'Det är en herrgård vid sjön Öljaren, nordväst om Katrineholm. Här växer omkring 300 fruktträd av gamla sorter.', None),
   (2, 'Det är en gård. Ta sommarmånaden som kommer efter juni, och lägg till bokstäverna t och a.', None)],
  fragor=[
   ('Löjtnantens pappa hade blivit rik på en fabrik i Stockholm. Vad tillverkade den?', 'Tobak och snus', r'tobak|snus|cigar', None),
   ('Vilket museum fick gården?', 'Nordiska museet', r'nordisk', None),
   ('Ordlek med långt hopp: stryk t:et i namnet, så blir det Julia. Vem tar gift för hennes skull i Shakespeares pjäs?', 'Romeo', r'romeo', None)],
  fragetal=[None, None, 'Ordlek med långt hopp: stryk bokstaven t i namnet, så blir det Julia. Vem tar gift för hennes skull i Shakespeares pjäs?'],
  kallor='https://www.nordiskamuseet.se/wp-content/uploads/2023/09/julitagard-karta-hojdpunkter.pdf ; https://www.dagensps.se/weekend/klassiker/en-makalos-gava/ ; https://freedomtravel.se/en/2021/04/julita-gard'),

 dict(id='malmkoping', plats='Malmköping', ratt=r'\bmalmkop', aven=['Malmköpings museispårväg'],
  steg=[
   (10, 'På platsen vi söker fanns en stubbe där soldaterna brukade träffas. Den grävdes upp 1921, samma år som de flyttade.', None),
   (8, 'En överste ville bygga en stad här, och kalla den Gustafs stad. Han fick nej, men 1785 blev platsen ändå ett centrum för handel.', None),
   (6, 'En känd roman från 2009 börjar här. En man fyller hundra år, och kliver ut genom ett fönster.', None),
   (4, 'Här finns mer än 40 gamla spårvagnar, från tolv svenska städer. Orten ligger i Flens kommun.', None),
   (2, 'Först ett ord för sten som innehåller metall. Sedan samma slut som i Linköping och Norrköping.', None)],
  fragor=[
   ('Vem skrev romanen om hundraåringen?', 'Jonas Jonasson', r'jonas+on', None),
   ('Hotellet här heter Plevnagården. Plevna är en stad i Bulgarien, som ryssarna belägrade 1877. Vilket rike försvarade den?', 'Osmanska riket', r'osman|ottoman|turk', None),
   ('Ordlek med långt hopp: spårvagn heter streetcar på amerikanska. Vilken pjäs av Tennessee Williams har det ordet i sitt engelska namn?', 'Linje Lusta', r'lusta|desire', None)],
  kallor='https://sormlandsmuseum.se/globalassets/historien-i-sormland/pdf-er/HistorieniSormlandMalmkoping.pdf ; https://en.wikipedia.org/wiki/Malmk%C3%B6ping ; https://www.bahndampf.de/erlebnisbahnen/schweden/museispaarvaegen-malmkoeping ; https://visitflen.se/en/5-block-startsida/cultural-history/malmkoping'),

 dict(id='rademacher', plats='Rademachersmedjorna', ratt=r'\brad+e?r?ma[ck]+|\bsmedj', aven=['Rademachers smedjor'],
  steg=[
   (10, 'Det skulle bli 120 hus på platsen vi söker. Det blev bara 20, för kungen dog och pengarna tog slut.', None),
   (8, 'Hantverkarna fick inte äga sina verkstäder, och inte ens sina verktyg. Många av dem kom från Tyskland.', None),
   (6, 'En man från Riga fick ensam rätt att göra knivar, yxor, lås och spik här. Det var på 1650-talet.', None),
   (4, 'I dag är det ett friluftsmuseum med små röda hus, mitt i Eskilstuna. Sex av de gamla verkstäderna är kvar.', None),
   (2, 'Först ett tyskt efternamn, som låter som någon som gör hjul. Sedan hus där man hamrar på glödande järn.', None)],
  fragor=[
   ('Vilken kung bjöd hit mannen från Riga?', 'Karl X Gustav', r'\b[ck]arl (x|10|den (tionde|10))\b|\btionde', None),
   ('År 1771 blev området en fristad för hantverkare. Vad slapp de betala?', 'Skatt', r'skat+|\btull', None),
   ('Ordlek med långt hopp: smed heter smith på engelska. Vilken hjälte slåss mot agent Smith i filmen The Matrix?', 'Neo', r'\bneo\b|keanu|anders+on', None)],
  kallor='https://www.guidebook-sweden.com/en/guidebook/destination/rademachersmedjorna-open-air-museum-eskilstuna ; https://stadsmuseet.eskilstuna.se/eng/visiteskilstuna.se/good-to-know/history ; https://arrangera.eskilstuna.se/eng/visiteskilstuna.se/see--do/culture--history/rademacher-forges'),

 dict(id='strangnas', plats='Strängnäs domkyrka', ratt=r'\bdomkyrk|\bstrangnas|\bkatedral', aven=['Domkyrkan', 'Domkyrkan i Strängnäs'],
  steg=[
   (10, 'År 2018 stals två kungakronor från platsen vi söker. De hittades i en soptunna på ett biltak, med en lapp där det stod Bomb.', None),
   (8, 'Här finns ett mycket gammalt bibliotek. En drottning skickade hit böcker som svenska soldater hade tagit i Prag.', None),
   (6, 'Man började bygga i tegel omkring 1260. Tornet kom på 1400-talet, och är 75 meter högt.', None),
   (4, 'Det är en stor kyrka i en stad vid Mälaren, öster om Eskilstuna. Karl IX ligger begravd här.', None),
   (2, 'Det är en kyrka med egen biskop. Staden börjar med en del av en gitarr, och slutar som en näsa utan sitt a.', None)],
  fragor=[
   ('Vem valdes till kung i staden den 6 juni 1523?', 'Gustav Vasa', r'vasa|gusta[vf] (i|1|eriks+on|den forste)\b', None),
   ('Vad hette drottningen som skickade hit böckerna?', 'Kristina', r'[ck]h?ristina', None),
   ('Ordlek med långt hopp: ett näs är nästan en näsa. Vilken träpojke har en näsa som växer när han ljuger?', 'Pinocchio', r'pin+o[ck]+', None)],
  kallor='https://sv.wikipedia.org/wiki/Str%C3%A4ngn%C3%A4s_domkyrka ; https://www.svenskakyrkan.se/strangnas/kronor-av-guld ; https://blogs.loc.gov/law/2023/06/on-this-day-in-1523-gustav-vasa-elected-king-happy-500-sweden/'),

 dict(id='gripsholm', plats='Gripsholms slott', ratt=r'\bgrip+s?h?ol', aven=['Gripsholm'],
  steg=[
   (10, 'En berömd invånare på platsen vi söker har tänder som en människa, och ögonen för nära varandra. Han står i en låda av glas.', None),
   (8, 'En prins föddes här 1566, medan hans föräldrar satt fångna. Han blev kung i både Polen och Sverige.', None),
   (6, 'År 1809 satt en kung fången här, och skrev under på att han slutade. I ett av de runda tornen finns en teater från 1700-talet.', None),
   (4, 'Det är ett slott i rött tegel vid Mälaren, i Mariefred. Här hänger porträtt av kända svenskar.', None),
   (2, 'Det är ett slott. Namnet börjar med ett sagodjur, hälften örn och hälften lejon. Det slutar med en liten ö.', None)],
  fragor=[
   ('Vad är den berömda invånaren i glaslådan för djur?', 'Ett lejon', r'lejon|\bleo\b', None),
   ('Vilken tysk författare skrev en roman med slottets namn 1931? Han är begravd i närheten.', 'Kurt Tucholsky', r'tu[ck]+h?ol?s?[ck]?[sk]', None),
   ('Ordlek med långt hopp: djuret i namnet heter griffin på engelska. Vad heter pappan i den tecknade tv-familjen Griffin?', 'Peter', r'\bpeter', None)],
  fragetal=[None, None, 'Ordlek med långt hopp: djuret i namnet heter griffin på engelska. Vad heter pappan i den tecknade teve-familjen Griffin?'],
  kallor='https://www.kungligaslotten.se/english/royal-palaces-and-sites/gripsholm-castle/history.html ; https://www.kungligaslotten.se/english/articles-movies-360/gripsholm-castle/2019-02-06-the-legend-of-leo.html ; https://www.wikiwand.com/en/articles/Gripsholm ; https://en.wikipedia.org/wiki/Schloss_Gripsholm'),

 dict(id='nykopingshus', plats='Nyköpingshus', ratt=r'\bnykoping', aven=['Nyköpings slott', 'Nyköpings hus'],
  steg=[
   (10, 'På ett bröllop på platsen vi söker, år 1592, åt gästerna 4 014 ägg, 71 oxar och sex och en halv älg.', None),
   (8, 'År 2020 hittade man ett rum här som ingen kände till. Det var troligen byggt för kanoner.', None),
   (6, 'Allt brann 1665, tillsammans med staden runt omkring. En del av teglet hamnade i Stockholms slott.', None),
   (4, 'Kung Birger bjöd sina två bröder på fest här i december 1317. De kom aldrig därifrån.', None),
   (2, 'Det är en borg vid en å. Först ordet ny, sedan samma slut som i Jönköping, och sist ett ord för byggnad.', None)],
  fragor=[
   ('Vad ska kungen ha kastat i ån, för att ingen skulle kunna rädda bröderna?', 'Nyckeln', r'nyck', None),
   ('Vad hette de två bröderna?', 'Erik och Valdemar', r'\beri[ck].*[vw]aldemar|[vw]aldemar.*\beri[ck]', None),
   ('Ordlek med långt hopp: nycklar heter keys på engelska. Vilken sångerska, med ett piano och nycklar i efternamnet, sjöng Fallin\' 2001?', 'Alicia Keys', r'al[ie][sc]+i?a|\bkeys', None)],
  kallor='https://en.wikipedia.org/wiki/Nyk%C3%B6ping_Castle ; https://freedomtravel.se/en/2021/04/nykopingshus ; https://www.mynewsdesk.com/se/soermlands-museum/pressreleases/nykoepingshus-10-december-700-aar-senare-2319945'),

 dict(id='botvid', plats='Sankt Botvids kyrka', ratt=r'\bbot[vw]id|\boxelosunds? ?kyrk', aven=['S:t Botvid', 'Botvidskyrkan', 'Oxelösunds kyrka'],
  steg=[
   (10, 'På platsen vi söker hänger 24 klockor. De spelar en visa eller en psalm flera gånger om dagen.', None),
   (8, 'Tomten ligger på ett berg ovanför ett torg. Den var en gåva från ett stort gruvbolag.', None),
   (6, 'Mannen i namnet gav en slav hans frihet. Natten efter dödade slaven honom med en yxa.', None),
   (4, 'Det är en kyrka av betong från 1957, i Oxelösund. Den ritades som ett sjömärke, så att den syns från havet.', None),
   (2, 'Det är en kyrka med ett helgon i namnet. Helgonet heter som två korta ord: något som gör en sjuk frisk, och motsatsen till smal.', None)],
  fragor=[
   ('Helgonet brukar visas med en yxa i ena handen. Vad har han i den andra?', 'En fisk', r'\bfisk|\blax', None),
   ('Företaget SSAB är stort i staden. Vad tillverkar det?', 'Stål', r'\bstal', None),
   ('Ordlek med långt hopp: en bot är också kort för robot. Vilken liten robot städar jorden i en film från Pixar 2008?', 'Wall-E', r'\bwal+ ?[ie]', 'Wall-i')],
  kallor='https://www.svenskakyrkan.se/oxelosund/st-botvids-kyrka ; https://www.svenskakyrkan.se/botkyrka/sankt-botvid---hela-botkyrkas-helgon ; https://www.wikipedia.org/wiki/Oxelosund'),

 dict(id='stendorren', plats='Stendörren', ratt=r'\bstendor', aven=['Stendörrens naturreservat'],
  steg=[
   (10, 'I en bok från 1555 får sjömän en varning för platsen vi söker. Den är mycket farlig, skrev Olaus Magnus.', None),
   (8, 'På 1680-talet byggdes en krog för sjöfolk här. Ryssarna brände ner den 1719.', None),
   (6, 'Namnet finns redan i en beskrivning från 1200-talet, av hur man seglar från Blekinge till Tallinn.', None),
   (4, 'Det är ett naturreservat vid havet, i Nyköpings kommun. Fyra hängbroar leder ut till öarna.', None),
   (2, 'Det är ett naturreservat. Först ett ord för en bit berg. Sedan det du öppnar när du går in i ett hus.', None)],
  fragor=[
   ('I reservatet finns ett hus där man kan lära sig om Östersjön. Vad kallas ett sådant hus?', 'Naturum', r'naturum', None),
   ('En fågel i skärgården här kan ha 2,5 meter mellan vingspetsarna. Vilken?', 'Havsörn', r'\b(havs ?)?orn', None),
   ('Ordlek med långt hopp: dörrar heter doors på engelska. Vad hette sångaren i rockbandet The Doors?', 'Jim Morrison', r'mor+is+on', None)],
  kallor='https://www.sormlandsmuseum.se/globalassets/historien-i-sormland/pdf-er/Historienisormland-Stendorren.pdf ; https://www.lansstyrelsen.se/sodermanland/besoksmal/naturreservat/stendorren.html ; https://www.nykopingsguiden.se/en/besoksmal/stendorren--gateway-to-the-sea/'),

 dict(id='trosa', plats='Trosa', ratt=r'\btrosa', aven=['Trosa stad'],
  steg=[
   (10, 'Platsen vi söker har flyttat. Landet höjde sig ur havet, och då följde staden med vattnet ut mot kusten.', None),
   (8, 'Ryssarna brände staden 1719. Kyrkan klarade sig, och den står kvar.', None),
   (6, 'Här står små, sneda trähus längs en å. I en gård där man förr garvade skinn finns ett museum.', None),
   (4, 'Den lilla staden ligger vid kusten, ungefär sju mil sydväst om Stockholm. Den brukar kallas världens ände.', None),
   (2, 'Stadens namn på fem bokstäver är också ett plagg, som man har närmast kroppen.', None)],
  fragor=[
   ('En stor skatt hittades nära staden 1774. Den vägde omkring tolv kilo. Vad var den gjord av?', 'Guld', r'\bguld', None),
   ('Vad gör en garvare av djurens hudar?', 'Läder', r'lader|skin+', None),
   ('Ordlek med långt hopp: vilket amerikanskt rockband sjöng 1987 att världen tar slut, men att de mår bra?', 'R.E.M.', r'\br ?e ?m\b', 'R E M')],
  kallor='https://svenskakyrkan.se/default.aspx?id=2747508 ; https://en.wikipedia.org/wiki/Trosa ; https://www.vibilagare.se/resor/resan-till-varldens-ande ; https://freedomtravel.se/en/2021/05/gora-i-trosa'),

 dict(id='landsort', plats='Landsort', ratt=r'\blandsort|\boja\b', aven=['Landsorts fyr', 'Öja'],
  steg=[
   (10, 'På platsen vi söker finns en gammal labyrint på marken. Mönstret är känt sedan omkring 3 000 år.', None),
   (8, 'Förr brann kol i en korg av järn här, högt över havet. Det var en rik köpmans familj som betalade bygget.', None),
   (6, 'Ryssarna satte eld här 1719. Men det viktigaste tornet klarade sig, för väggarna är en meter tjocka.', None),
   (4, 'Här står Sveriges äldsta bevarade fyr, från 1600-talet. Den ligger längst i söder på en ö utanför Nynäshamn.', None),
   (2, 'Namnet är två ord ihop, med ett s emellan. Först motsatsen till hav. Sedan ett annat ord för en by eller ett samhälle.', None)],
  fragor=[
   ('Många som bodde här hade som jobb att visa fartygen rätt väg. Vad kallas de?', 'Lotsar', r'\blots', None),
   ('Öster om ön finns Östersjöns djupaste ställe. Ungefär hur många meter djupt är det? Ett fel på 30 meter är okej.', 'Ungefär 450 meter', r'\b4[2-8]\d\b|fyrahundra(tjugo|trettio|fyrtio|femtio|sextio|sjuttio|attio)', None),
   ('Ordlek med långt hopp: ett danskt komikerpar var berömt på stumfilmens tid. Den långa kallades Fyrtornet. Vad kallades den korta?', 'Släpvagnen', r'slapvagn|sl[ae]p|bivogn', None)],
  kallor='https://wikiwand.com/sv/articles/Landsorts_fyr ; https://www.wikiwand.com/sv/Landsort ; https://sjofartsverket.se/en/about-us/fyrar-och-kulturfastigheter/visningsfyrar/landsort--the-oldest-swedish-built-lighthouse/ ; https://www.lansstyrelsen.se/stockholm/besoksmal/naturreservat/oja-landsort.html'),
]
for d in DELAR: d.setdefault('bild', ('', ''))

if __name__ == '__main__': bygg(META, DELAR, sys.argv[1:])
