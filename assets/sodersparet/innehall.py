# Söderspåret: allt innehåll på ett ställe. Skriver assets/sodersparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='slottet', plats='Kungliga slottet', ratt=r'slottet|kungliga slott|stockholms slott|\bslott\b',
  steg=[
   (10, 'Byggnaden vi söker står på platsen för en medeltida borg, som brann ned en majdag 1697.',
        'Byggnaden vi söker står på platsen för en medeltida borg, som brann ned en majdag sextonhundranittiosju.'),
   (8, 'Arkitekten hette Nicodemus Tessin den yngre. Bygget drog ut på tiden, och först 1754 kunde de första flytta in.',
        'Arkitekten hette Nicodemus Tessin den yngre. Bygget drog ut på tiden, och först sjuttonhundrafemtiofyra kunde de första flytta in.'),
   (6, 'Här finns över sexhundra rum med fönster, en skattkammare med riksregalierna och ett museum över den gamla borgen.',
        None),
   (4, 'Varje dag marscherar högvakten upp på yttre borggården, och härifrån arbetar statschefen.',
        None),
   (2, 'Vi är på Stadsholmen i Gamla stan, i kungens officiella residens.',
        None)],
  fragor=[
   ('Vad hette den medeltida borgen som brann 1697?', 'Tre Kronor', r'tre kronor|3 kronor', None),
   ('På vilket slott bor kungaparet sedan början av 1980-talet?', 'Drottningholm', r'drottningholm', None),
   ('Ordlek med långt hopp: kung och slott finns också på ett bräde. Vad kallas schackdraget där kungen och ett torn flyttas samtidigt?', 'Rockad', r'rockad|rokad|castl', None)],
  fragetal=['Vad hette den medeltida borgen som brann sextonhundranittiosju?', 'På vilket slott bor kungaparet sedan början av nittonhundraåttiotalet?', None]),

 dict(id='storkyrkan', plats='Storkyrkan', ratt=r'storkyrka|stor kyrka|nikolai',
  steg=[
   (10, 'Byggnaden vi söker nämns första gången 1279, och är helgad åt sjöfararnas helgon, Sankt Nikolaus.',
        'Byggnaden vi söker nämns första gången tolvhundrasjuttionio, och är helgad åt sjöfararnas helgon, Sankt Nikolaus.'),
   (8, 'Här inne hänger en målning av staden under en himmel full av ljusringar, ett fenomen som sågs en aprildag 1535.',
        'Här inne hänger en målning av staden under en himmel full av ljusringar, ett fenomen som sågs en aprildag femtonhundratrettiofem.'),
   (6, 'Här predikade reformatorn Olaus Petri, och här kröntes kungar ända fram till 1873.',
        'Här predikade reformatorn Olaus Petri, och här kröntes kungar ända fram till artonhundrasjuttiotre.'),
   (4, 'En riddare till häst dödar en drake här inne, i en väldig skulptur som invigdes 1489.',
        'En riddare till häst dödar en drake här inne, i en väldig skulptur som invigdes fjortonhundraåttionio.'),
   (2, 'Vi är högst upp på Stadsholmen i Gamla stan, i stadens domkyrka. Namnet säger att den är större än de andra.',
        None)],
  fragor=[
   ('Vilket helgon är det som dödar draken i skulpturen?', 'Sankt Göran', r'goran|george|georg', None),
   ('Vilket kungligt par gifte sig här i juni 2010?', 'Kronprinsessan Victoria och prins Daniel', r'victoria|daniel', None),
   ('Ordlek med långt hopp: stor heter på grekiska något som har blivit ett prefix för en miljon. Vilket prefix?', 'Mega', r'mega', None)],
  fragetal=[None, 'Vilket kungligt par gifte sig här i juni tjugohundratio?', None]),

 dict(id='stortorget', plats='Stortorget', ratt=r'stortorg|stor torget|stora torget',
  steg=[
   (10, 'Platsen vi söker är stadens äldsta i sitt slag. Här låg rådstugan under flera hundra år, och här stod skampålen.',
        None),
   (8, 'Mitt på platsen står en brunn, ritad på 1770-talet av arkitekten Erik Palmstedt.',
        'Mitt på platsen står en brunn, ritad på sjuttonhundrasjuttiotalet av arkitekten Erik Palmstedt.'),
   (6, 'Samme arkitekt ritade det stora huset intill, byggt för stadens börs. I dag sammanträder Svenska Akademien där.',
        None),
   (4, 'I november 1520 lät den danske kungen Kristian den andre avrätta över åttio människor här.',
        'I november femtonhundratjugo lät den danske kungen Kristian den andre avrätta över åttio människor här.'),
   (2, 'Vi är mitt i Gamla stan, på ett torg. Namnet säger helt enkelt att det är stort.',
        None)],
  fragor=[
   ('Vilken adelsman, som miste sin far i blodbadet, blev Sveriges kung 1523?', 'Gustav Vasa', r'vasa|gustav eriksson', None),
   ('Vilket museum om ett världsberömt pris ligger i Börshuset?', 'Nobelprismuseet', r'nobel', None),
   ('Ordlek med långt hopp: torg heter piazza på italienska. Stryk en bokstav och få en maträtt. Vilken?', 'Pizza', r'pizza|pitza', None)],
  fragetal=['Vilken adelsman, som miste sin far i blodbadet, blev Sveriges kung femtonhundratjugotre?', None, None]),

 dict(id='trotzig', plats='Mårten Trotzigs gränd', ratt=r'trotzig|trotsig|trottsig|trotzik|trotzi',
  steg=[
   (10, 'Platsen vi söker har namn efter en köpman från Wittenberg, som kom till staden 1581 och blev rik på järn och koppar.',
        'Platsen vi söker har namn efter en köpman från Wittenberg, som kom till staden femtonhundraåttioett och blev rik på järn och koppar.'),
   (8, 'Han köpte fastigheter här 1597 och 1599, och öppnade en bod.',
        'Han köpte fastigheter här femtonhundranittiosju och femtonhundranittionio, och öppnade en bod.'),
   (6, 'Platsen var länge avstängd, och öppnades för allmänheten igen först 1945.',
        'Platsen var länge avstängd, och öppnades för allmänheten igen först nittonhundrafyrtiofem.'),
   (4, 'Trettiosex trappsteg leder upp från Västerlånggatan mot Prästgatan, och på det smalaste stället är det bara nittio centimeter mellan väggarna.',
        None),
   (2, 'Vi söker Stockholms smalaste gränd. Köpmannen hette Mårten i förnamn, och efternamnet låter som ett annat ord för uppstudsig.',
        None)],
  fragor=[
   ('Vem ska enligt traditionen ha spikat upp sina teser på en kyrkport i Wittenberg 1517?', 'Martin Luther', r'luther', None),
   ('Vilken stad i Dalarna växte upp kring Stora Kopparberget?', 'Falun', r'falun', None),
   ('Ordlek med långt hopp: byt slutet på köpmannens efternamn och få en rysk revolutionär, som mördades i Mexiko 1940. Vem?', 'Trotskij', r'trotsk|trotzk', None)],
  fragetal=['Vem ska enligt traditionen ha spikat upp sina teser på en kyrkport i Wittenberg femtonhundrasjutton?', None, 'Ordlek med långt hopp: byt slutet på köpmannens efternamn och få en rysk revolutionär, som mördades i Mexiko nittonhundrafyrtio. Vem?']),

 dict(id='riddarholmskyrkan', plats='Riddarholmskyrkan', ratt=r'riddarholm',
  steg=[
   (10, 'Byggnaden vi söker började som klosterkyrka åt gråbröderna, grundad omkring 1270.',
        'Byggnaden vi söker började som klosterkyrka åt gråbröderna, grundad omkring tolvhundrasjuttio.'),
   (8, 'Kung Magnus Ladulås ville bli begravd här. Men när graven i koret öppnades 2011 låg andra i den.',
        'Kung Magnus Ladulås ville bli begravd här. Men när graven i koret öppnades tjugohundraelva låg andra i den.'),
   (6, 'En julidag 1835 slog blixten ned i tornet. Den nya spiran göts i järn.',
        'En julidag artonhundratrettiofem slog blixten ned i tornet. Den nya spiran göts i järn.'),
   (4, 'På väggarna hänger vapensköldar för döda riddare av Serafimerorden, och här vilar regenterna från Gustav II Adolf till Gustaf V, alla utom en.',
        'På väggarna hänger vapensköldar för döda riddare av Serafimerorden, och här vilar regenterna från Gustav den andre Adolf till Gustaf den femte, alla utom en.'),
   (2, 'Vi är på holmen strax väster om Gamla stan. Det vi söker är en kyrka, och holmen heter som den som bär rustning och rider.',
        None)],
  fragor=[
   ('Vilken regent från den tiden är inte begravd här, utan i Peterskyrkan i Rom?', 'Drottning Kristina', r'kristina|christina', None),
   ('Vilken orden, grundad av ett helgon från Assisi, hörde gråbröderna till?', 'Franciskanerna', r'francis|fransis', None),
   ('Ordlek med långt hopp: riddare heter knight på engelska. Vad hette den talande bilen i teveserien Knight Rider?', 'KITT', r'\bkitt?\b', 'Kitt')],
  fragetal=[None, None, None]),

 dict(id='slussen', plats='Slussen', ratt=r'sluss',
  steg=[
   (10, 'På platsen vi söker invigdes 1642 en anläggning som fick namn efter landets unga drottning.',
        'På platsen vi söker invigdes sextonhundrafyrtiotvå en anläggning som fick namn efter landets unga drottning.'),
   (8, 'Den har byggts om gång på gång. Christopher Polhems version stod klar 1755, och Nils Ericsons invigdes 1852.',
        'Den har byggts om gång på gång. Christopher Polhems version stod klar sjuttonhundrafemtiofem, och Nils Ericsons invigdes artonhundrafemtiotvå.'),
   (6, 'I oktober 1935 invigdes här en trafikplats formad som ett fyrklöver, byggd för bilismen.',
        'I oktober nittonhundratrettiofem invigdes här en trafikplats formad som ett fyrklöver, byggd för bilismen.'),
   (4, 'Den är nu ersatt, och i oktober 2020 öppnades en guldfärgad bro här, som kom med fartyg från Kina.',
        'Den är nu ersatt, och i oktober tjugohundratjugo öppnades en guldfärgad bro här, som kom med fartyg från Kina.'),
   (2, 'Vi är mellan Gamla stan och Södermalm, där Mälaren möter Saltsjön. Platsen heter som den anordning som lyfter och sänker båtar.',
        None)],
  fragor=[
   ('Vad heter hissen som sedan 1880-talet har lyft folk härifrån upp mot Söders höjder?', 'Katarinahissen', r'katarinahiss|katarina hiss', None),
   ('Vilket museum om stadens historia ligger vid Slussen?', 'Stadsmuseet', r'stadsmuse', None),
   ('Ordlek med långt hopp: sluss heter lock på engelska. Byt en bokstav och hamna vid en skotsk sjö. Vad kallas odjuret där?', 'Nessie (Loch Ness-odjuret)', r'ness', 'Nessie, Loch Ness-odjuret')],
  fragetal=['Vad heter hissen som sedan artonhundraåttiotalet har lyft folk härifrån upp mot Söders höjder?', None, None]),

 dict(id='mosebacke', plats='Mosebacke', ratt=r'mosebacke|mose backe|moses backe',
  steg=[
   (10, 'Platsen vi söker har namn efter en mjölnare, som på 1600-talet hade kvarnar här uppe.',
        'Platsen vi söker har namn efter en mjölnare, som på sextonhundratalet hade kvarnar här uppe.'),
   (8, 'Här ligger en teater som invigdes 1859, ritad av Johan Fredrik Åbom.',
        'Här ligger en teater som invigdes artonhundrafemtionio, ritad av Johan Fredrik Åbom.'),
   (6, 'Ett åttkantigt vattentorn i tegel från 1890-talet reser sig över torget.',
        'Ett åttkantigt vattentorn i tegel från artonhundranittiotalet reser sig över torget.'),
   (4, 'August Strindbergs roman Röda rummet börjar här, en afton i början av maj, med utsikt över hela staden.',
        None),
   (2, 'Vi är högt uppe på norra Södermalm. Namnet börjar på mannen med stentavlorna i Bibeln, och slutar på backe.',
        None)],
  fragor=[
   ('Vad heter huvudpersonen i Röda rummet?', 'Arvid Falk', r'falk', None),
   ('Vilken duo skapade radioprogrammet Mosebacke Monarki 1958?', 'Hasse och Tage', r'hasse|tage|alfredson|danielsson', None),
   ('Ordlek med långt hopp: mannen i namnet ledde enligt Bibeln sitt folk torrskodda genom ett hav. Vilket?', 'Röda havet', r'roda havet|red sea', None)],
  fragetal=[None, 'Vilken duo skapade radioprogrammet Mosebacke Monarki nittonhundrafemtioåtta?', None]),

 dict(id='katarina', plats='Katarina kyrka', ratt=r'katarina kyrk|katarinakyrk',
  steg=[
   (10, 'Byggnaden vi söker ritades av Jean de la Vallée, och fick namn efter en kungamor.',
        None),
   (8, 'På platsen ska offren för Stockholms blodbad ha bränts på bål, enligt traditionen.',
        None),
   (6, 'Den brann 1723, och igen en majnatt 1990. Båda gångerna byggdes den upp på nytt.',
        'Den brann sjuttonhundratjugotre, och igen en majnatt nittonhundranittio. Båda gångerna byggdes den upp på nytt.'),
   (4, 'På kyrkogården vilar Anna Lindh och Cornelis Vreeswijk.',
        None),
   (2, 'Vi söker kyrkan med den stora kupolen högt på Södermalm. Den delar namn med en rysk kejsarinna, kallad den stora.',
        None)],
  fragor=[
   ('Kyrkan har namn efter Karl X Gustavs mor. Vilken fred slöt han med Danmark 1658?', 'Freden i Roskilde', r'roskilde', None),
   ('I vilket land föddes Cornelis Vreeswijk?', 'Nederländerna', r'nederland|holland', None),
   ('Ordlek med långt hopp: flytta två bokstäver i namnet och få en orkan. Vilken amerikansk stad dränktes av den 2005?', 'New Orleans', r'orleans', None)],
  fragetal=['Kyrkan har namn efter Karl den tionde Gustavs mor. Vilken fred slöt han med Danmark sextonhundrafemtioåtta?', None, 'Ordlek med långt hopp: flytta två bokstäver i namnet och få en orkan. Vilken amerikansk stad dränktes av den tjugohundrafem?']),

 dict(id='munchenbryggeriet', plats='Münchenbryggeriet', ratt=r'munchenbrygg|munchen brygg|munchner|mynchen',
  steg=[
   (10, 'Det vi söker började vid mitten av 1800-talet tillverka en dryck på bayerskt vis.',
        'Det vi söker började vid mitten av artonhundratalet tillverka en dryck på bayerskt vis.'),
   (8, 'Anläggningen brann 1893, och byggdes upp igen i rött tegel.',
        'Anläggningen brann artonhundranittiotre, och byggdes upp igen i rött tegel.'),
   (6, 'Tillverkningen upphörde 1971. I dag hålls konferenser, mässor och konserter i de gamla salarna.',
        'Tillverkningen upphörde nittonhundrasjuttioett. I dag hålls konferenser, mässor och konserter i de gamla salarna.'),
   (4, 'Den väldiga tegelbyggnaden ligger vid Söder Mälarstrand, med utsikt över Riddarfjärden.',
        None),
   (2, 'Namnet börjar på Bayerns huvudstad, och slutar på det ställe där man gör öl.',
        None)],
  fragor=[
   ('Vad heter den stora ölfest som hålls varje höst i München?', 'Oktoberfest', r'oktoberfest|october', None),
   ('Öl bryggs på vatten, malt och jäst, och en växt som ger beska. Vilken?', 'Humle', r'humle', None),
   ('Ordlek med långt hopp: på italienska heter München Monaco. Vilken furstefamilj regerar i det andra Monaco?', 'Grimaldi', r'grimaldi', None)],
  fragetal=[None, None, None]),

 dict(id='langholmen', plats='Långholmen', ratt=r'langholm|lang holm',
  steg=[
   (10, 'Ön vi söker var kal och bergig, tills fångar på 1800-talet täckte den med slam som muddrats upp ur vattnet.',
        'Ön vi söker var kal och bergig, tills fångar på artonhundratalet täckte den med slam som muddrats upp ur vattnet.'),
   (8, 'En malmgård här blev statens egendom 1724, och användes som spinnhus för kvinnor.',
        'En malmgård här blev statens egendom sjuttonhundratjugofyra, och användes som spinnhus för kvinnor.'),
   (6, 'Här låg länge landets största fängelse. De sista fångarna lämnade ön 1975.',
        'Här låg länge landets största fängelse. De sista fångarna lämnade ön nittonhundrasjuttiofem.'),
   (4, 'I dag är cellerna hotell och vandrarhem, och Västerbron går tvärs över ön.',
        None),
   (2, 'Vi söker en ö i Mälaren, intill Södermalm. Namnet säger att holmen inte är kort.',
        None)],
  fragor=[
   ('Vilket redskap användes vid Sveriges sista avrättning, som ägde rum här 1910?', 'Giljotin', r'giljotin|guillotin', None),
   ('På grannön Reimersholme låg länge en fabrik. Vilken dryck gjordes där?', 'Brännvin', r'brannvin|sprit|akvavit|vodka|snaps', None),
   ('Ordlek med långt hopp: översätt namnet till engelska och hamna på en ö vid Atlantkusten. I vilken amerikansk delstat ligger den?', 'New York', r'new york|newyork', None)],
  fragetal=['Vilket redskap användes vid Sveriges sista avrättning, som ägde rum här nittonhundratio?', None, None]),

]
ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Söderspåret. Tio resor genom Gamla stan och Södermalm, från Stadsholmens gränder till Söders höjder och Mälarens stränder. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Söderspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Söderspåret.'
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

open(sys.argv[1], 'w').write('/* Söderspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.SODER_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
