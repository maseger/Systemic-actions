# Östermalmsspåret: allt innehåll på ett ställe. Skriver assets/ostermalmssparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='dramaten', plats='Dramaten', ratt=r'dramat',
  steg=[
   (10, 'Institutionen vi söker grundades 1788 av Gustav III, och spelade de första åren i Bollhuset.',
        'Institutionen vi söker grundades sjuttonhundraåttioåtta av Gustav den tredje, och spelade de första åren i Bollhuset.'),
   (8, 'Det nuvarande huset invigdes 1908, i jugendstil med fasader av vit marmor.',
        'Det nuvarande huset invigdes nittonhundraåtta, i jugendstil med fasader av vit marmor.'),
   (6, 'Premiärpjäsen var Mäster Olof, och på elevskolan här har både Greta Garbo och Ingrid Bergman gått.',
        None),
   (4, 'Ingmar Bergman var chef här på 1960-talet. Huset ligger vid Nybroplan.',
        'Ingmar Bergman var chef här på nittonhundrasextiotalet. Huset ligger vid Nybroplan.'),
   (2, 'Vi söker landets nationalscen för talteater. Smeknamnet börjar på drama.',
        None)],
  fragor=[
   ('Vem skrev pjäsen Mäster Olof?', 'August Strindberg', r'strindberg', None),
   ('Utanför huset står en staty som hålls varm året om. Vilken skådespelerska föreställer den?', 'Margaretha Krook', r'krook|krok', None),
   ('Ordlek med långt hopp: den som gör stort drama av allt kallas drama queen. Vem var sångare i bandet Queen?', 'Freddie Mercury', r'mercury|freddie', None)],
  fragetal=[None, None, None]),

 dict(id='saluhallen', plats='Östermalms saluhall', ratt=r'saluhall|salu hall',
  steg=[
   (10, 'Byggnaden vi söker uppfördes på bara ett halvår, och invigdes i november 1888 av kung Oscar II.',
        'Byggnaden vi söker uppfördes på bara ett halvår, och invigdes i november artonhundraåttioåtta av kung Oscar den andre.'),
   (8, 'Arkitekterna Isak Gustaf Clason och Kasper Salin hade studerat liknande hus på kontinenten: tegel utanpå, och gjutjärn som bär taket.',
        None),
   (6, 'Mellan 2016 och 2020 renoverades huset, och verksamheten flyttade under tiden ut i en tillfällig byggnad på torget utanför.',
        'Mellan tjugohundrasexton och tjugohundratjugo renoverades huset, och verksamheten flyttade under tiden ut i en tillfällig byggnad på torget utanför.'),
   (4, 'Under taket säljs fisk, vilt, ost och delikatesser över disk, av familjer som har stått här i generationer.',
        None),
   (2, 'Vi är vid Östermalmstorg. Det vi söker är en hall där mat är till salu.',
        None)],
  fragor=[
   ('Kasper Salin har gett namn åt ett pris. Vad belönar det?', 'Arkitektur (en byggnad)', r'arkitekt|byggnad|hus', 'Arkitektur, alltså en byggnad'),
   ('Vad kallades Östermalm fram till 1880-talet?', 'Ladugårdslandet', r'ladugard', None),
   ('Ordlek med långt hopp: Halle heter en tysk stad. Vilken kompositör, som nästan heter som det man ägnar sig åt här, föddes där 1685?', 'Händel', r'handel|haendel', None)],
  fragetal=[None, 'Vad kallades Östermalm fram till artonhundraåttiotalet?', 'Ordlek med långt hopp: Halle heter en tysk stad. Vilken kompositör, som nästan heter som det man ägnar sig åt här, föddes där sextonhundraåttiofem?']),

 dict(id='hedvigeleonora', plats='Hedvig Eleonora kyrka', ratt=r'hedvig el',
  steg=[
   (10, 'Byggnaden vi söker började byggas 1669 som kyrka åt flottans folk, men pengarna tog slut och murarna stod halvfärdiga i årtionden.',
        'Byggnaden vi söker började byggas sextonhundrasextionio som kyrka åt flottans folk, men pengarna tog slut och murarna stod halvfärdiga i årtionden.'),
   (8, 'Först 1737 kunde den invigas. Grundplanen är åttkantig.',
        'Först sjuttonhundratrettiosju kunde den invigas. Grundplanen är åttkantig.'),
   (6, 'Den stora kupolen kom på plats först på 1860-talet.',
        'Den stora kupolen kom på plats först på artonhundrasextiotalet.'),
   (4, 'Klockspelet hörs flera gånger om dagen över Östermalmstorg.',
        None),
   (2, 'Kyrkan har namn efter en drottning med dubbelnamn: först Hedvig, sedan samma namn som Franklin Roosevelts hustru bar.',
        None)],
  fragor=[
   ('Drottningen som gett kyrkan dess namn var mor till en svensk kung. Vilken?', 'Karl XI', r'karl xi\b|karl 11|karl den elfte|karl elva', 'Karl den elfte'),
   ('Vilket slott på Lovön lät hon bygga?', 'Drottningholm', r'drottningholm', None),
   ('Ordlek med långt hopp: en annan Eleanor heter Rigby i efternamn. Vilket band sjöng om henne 1966?', 'The Beatles', r'beatles|beetles', None)],
  fragetal=[None, None, 'Ordlek med långt hopp: en annan Eleanor heter Rigby i efternamn. Vilket band sjöng om henne nittonhundrasextiosex?']),

 dict(id='humlegarden', plats='Humlegården', ratt=r'humlegard|humle gard',
  steg=[
   (10, 'Platsen vi söker anlades som kunglig trädgård, där man odlade en växt som behövdes till ölet.',
        None),
   (8, 'På 1700-talet blev den nöjespark för stadens invånare, och sedan 1869 är den öppen för alla.',
        'På sjuttonhundratalet blev den nöjespark för stadens invånare, och sedan artonhundrasextionio är den öppen för alla.'),
   (6, 'Mitt i parken står sedan 1885 en staty av Carl von Linné.',
        'Mitt i parken står sedan artonhundraåttiofem en staty av Carl von Linné.'),
   (4, 'I södra delen ligger Kungliga biblioteket.',
        None),
   (2, 'Vi söker en park på Östermalm. Namnet börjar på växten som ger ölet beska, och slutar på gården.',
        None)],
  fragor=[
   ('Ett exemplar av allt som trycks i Sverige ska lämnas till Kungliga biblioteket. Vad kallas den skyldigheten?', 'Pliktleverans', r'plikt', None),
   ('Vilken liten skogsblomma var Linnés favorit, och bär hans namn?', 'Linnea', r'linnea|linnaea', None),
   ('Ordlek med långt hopp: byt sista bokstaven i växten och få en insekt. Vilken rysk tonsättare skrev Humlans flykt?', 'Rimskij-Korsakov', r'rimsk|korsak', None)],
  fragetal=[None, None, None]),

 dict(id='stadion', plats='Stockholms stadion', ratt=r'stadion|stadium',
  steg=[
   (10, 'Byggnaden vi söker ritades av Torben Grut, och murades av tegel så att den liknar en medeltida borg.',
        None),
   (8, 'Den invigdes den första juni 1912, lagom till sommarens stora tävlingar.',
        'Den invigdes den första juni nittonhundratolv, lagom till sommarens stora tävlingar.'),
   (6, 'På ingen annan arena i världen har det satts så många världsrekord i friidrott.',
        None),
   (4, 'Varje sommar tävlar världseliten i friidrott här, och 1956 avgjordes olympiska tävlingar här, fast spelen hölls i Melbourne.',
        'Varje sommar tävlar världseliten i friidrott här, och nittonhundrafemtiosex avgjordes olympiska tävlingar här, fast spelen hölls i Melbourne.'),
   (2, 'Vi är vid Valhallavägen. Det vi söker heter som det grekiska ordet för en idrottsarena, med stadens namn framför.',
        None)],
  fragor=[
   ('Vilken sport var det som avgjordes här under de olympiska spelen 1956?', 'Ridsport', r'\brid|hast|equest', None),
   ('Vilken amerikan vann både femkamp och tiokamp här 1912, men fråntogs medaljerna året därpå?', 'Jim Thorpe', r'thorpe', None),
   ('Ordlek med långt hopp: namnet var från början ett grekiskt längdmått. Vilken löpsträcka, uppkallad efter en grekisk ort, är drygt fyra mil?', 'Maraton', r'marat', None)],
  fragetal=['Vilken sport var det som avgjordes här under de olympiska spelen nittonhundrafemtiosex?', 'Vilken amerikan vann både femkamp och tiokamp här nittonhundratolv, men fråntogs medaljerna året därpå?', None]),

 dict(id='kaknastornet', plats='Kaknästornet', ratt=r'kaknas',
  steg=[
   (10, 'Byggnaden vi söker bär ett urgammalt namn på trakten där den står.',
        None),
   (8, 'Arkitekterna Hans Borgström och Bengt Lindroos ritade den i rå betong, och den invigdes i maj 1967.',
        'Arkitekterna Hans Borgström och Bengt Lindroos ritade den i rå betong, och den invigdes i maj nittonhundrasextiosju.'),
   (6, 'Härifrån har radio och teve sänts ut över landet. Den är 155 meter hög, och 170 med antennen.',
        'Härifrån har radio och teve sänts ut över landet. Den är hundrafemtiofem meter hög, och hundrasjuttio med antennen.'),
   (4, 'Länge var den Nordens högsta byggnad. Utsikten och restaurangen stängde för allmänheten 2018.',
        'Länge var den Nordens högsta byggnad. Utsikten och restaurangen stängde för allmänheten tjugohundraarton.'),
   (2, 'Vi är på Ladugårdsgärdet. Det vi söker är ett torn, och namnet börjar som ett bakverk utan sitt sista a, följt av näs.',
        None)],
  fragor=[
   ('Vilket år började färgteve sändas reguljärt i Sverige?', '1970', r'1970|\b70\b|sjuttio', 'Nittonhundrasjuttio'),
   ('Vad heter Nordens högsta byggnad i dag, som står i Göteborg?', 'Karlatornet', r'karlatorn|karla torn', None),
   ('Ordlek med långt hopp: den som nästan säger kaka tänker på Kakmonstret. I vilket barnprogram bor han?', 'Sesam (Sesame Street)', r'sesam', 'Sesam, eller Sesame Street')],
  fragetal=[None, None, None]),

 dict(id='rosendal', plats='Rosendals slott', ratt=r'rosendal',
  steg=[
   (10, 'Byggnaden vi söker ritades av Fredrik Blom, och delarna tillverkades i förväg och sattes ihop på plats.',
        None),
   (8, 'Den stod klar 1827, som lustslott åt Karl XIV Johan. Ett äldre hus på platsen hade brunnit 1819.',
        'Den stod klar artonhundratjugosju, som lustslott åt Karl den fjortonde Johan. Ett äldre hus på platsen hade brunnit artonhundranitton.'),
   (6, 'Framför huset står en väldig skål av porfyr från Älvdalen.',
        None),
   (4, 'Intill ligger en trädgård med växthus, kafé och äppelodlingar, dit stockholmare vallfärdar om sommaren.',
        None),
   (2, 'Vi är på Djurgården. Namnet börjar på kärlekens blomma, och slutar på dal.',
        None)],
  fragor=[
   ('Vad hette Karl XIV Johan innan han blev svensk tronföljare?', 'Jean Baptiste Bernadotte', r'bernadot', None),
   ('I vilket landskap ligger Älvdalen?', 'Dalarna', r'dalarna', None),
   ('Ordlek med långt hopp: översätt blomman och låt den stå i knopp. I vilken film från 1941 är Rosebud en tidningskungs sista ord?', 'Citizen Kane', r'kane|en sensation', None)],
  fragetal=['Vad hette Karl den fjortonde Johan innan han blev svensk tronföljare?', None, 'Ordlek med långt hopp: översätt blomman och låt den stå i knopp. I vilken film från nittonhundrafyrtioett är Rosebud en tidningskungs sista ord?']),

 dict(id='skansen', plats='Skansen', ratt=r'skansen',
  steg=[
   (10, 'Det vi söker öppnade den elfte oktober 1891, på en bergshöjd med namn efter en liten befästning.',
        'Det vi söker öppnade den elfte oktober artonhundranittioett, på en bergshöjd med namn efter en liten befästning.'),
   (8, 'Grundaren hade redan skapat ett museum för folkkultur, och ville nu visa husen också.',
        None),
   (6, 'Omkring hundrafemtio hus och gårdar köptes in från hela landet, och till och med en byggnad från Telemark i Norge.',
        None),
   (4, 'Här finns björnar, vargar och älgar, och härifrån sänds allsång i teve varje sommar.',
        None),
   (2, 'Vi söker ett friluftsmuseum på Djurgården. Namnet är ordet för en liten försvarsvall, en skans, i bestämd form.',
        None)],
  fragor=[
   ('Vem grundade Skansen?', 'Artur Hazelius', r'hazelius|haselius', None),
   ('Vilken programledare ledde Allsång på Skansen från 1974 till 1993?', 'Bosse Larsson', r'larsson', None),
   ('Ordlek med långt hopp: Skansen Kronan och Skansen Lejonet ligger i en annan stad. Vilken?', 'Göteborg', r'goteborg|gothenburg', None)],
  fragetal=[None, 'Vilken programledare ledde Allsång på Skansen från nittonhundrasjuttiofyra till nittonhundranittiotre?', None]),

 dict(id='gronalund', plats='Gröna Lund', ratt=r'grona lund|gronalund|gronan',
  steg=[
   (10, 'Det vi söker grundades 1883 av tysken Jacob Schultheis, som hyrde mark för sina karuseller.',
        'Det vi söker grundades artonhundraåttiotre av tysken Jacob Schultheis, som hyrde mark för sina karuseller.'),
   (8, 'Området är så trångt att banorna har fått byggas ovanpå och genom varandra.',
        None),
   (6, 'På stora scenen har världsartister spelat i årtionden, bland dem Bob Marley sommaren 1980.',
        'På stora scenen har världsartister spelat i årtionden, bland dem Bob Marley sommaren nittonhundraåttio.'),
   (4, 'Här finns Twister, Fritt fall och Lustiga huset, alldeles vid vattnet.',
        None),
   (2, 'Vi söker ett tivoli på Djurgården. Namnet består av en färg och en liten skog.',
        None)],
  fragor=[
   ('Från vilket land kom Bob Marley?', 'Jamaica', r'jamaica|jamaika', None),
   ('Vad heter den stora nöjesparken i Göteborg?', 'Liseberg', r'liseberg', None),
   ('Ordlek med långt hopp: vilken groda i Mupparna sjöng om att det inte är lätt att vara grön?', 'Kermit', r'kermit', None)],
  fragetal=[None, None, None]),

 dict(id='vasamuseet', plats='Vasamuseet', ratt=r'vasamuse|vasa muse|wasamuse|\bvasa\b|\bwasa\b|regalskepp',
  steg=[
   (10, 'Det vi söker är byggt kring en gammal torrdocka på flottans varv.',
        None),
   (8, 'Huset invigdes 1990, ritat av Göran Månsson och Marianne Dahlbäck. Dessförinnan visades föremålet i en provisorisk hall.',
        'Huset invigdes nittonhundranittio, ritat av Göran Månsson och Marianne Dahlbäck. Dessförinnan visades föremålet i en provisorisk hall.'),
   (6, 'Föremålet hittades 1956 av Anders Franzén, och bröt vattenytan en aprildag 1961.',
        'Föremålet hittades nittonhundrafemtiosex av Anders Franzén, och bröt vattenytan en aprildag nittonhundrasextioett.'),
   (4, 'Då hade det legat på botten sedan jungfruresan 1628, som slutade efter drygt en kilometer.',
        'Då hade det legat på botten sedan jungfruresan sextonhundratjugoåtta, som slutade efter drygt en kilometer.'),
   (2, 'Vi är på Djurgården, i ett museum som heter som skeppet där inne. Skeppet heter som en svensk kungaätt.',
        None)],
  fragor=[
   ('Vilken kung lät bygga skeppet?', 'Gustav II Adolf', r'gustav ii|gustav 2|gustav den andre|gustav adolf|gustaf ii', 'Gustav den andre Adolf'),
   ('Vilket djur, som annars äter upp trävrak, saknas i Östersjöns bräckta vatten?', 'Skeppsmask', r'mask', None),
   ('Ordlek med långt hopp: i mål i ett annat Vasa. I vilken ort går Vasaloppet i mål?', 'Mora', r'\bmora\b', None)],
  fragetal=[None, None, None]),

]
ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Östermalmsspåret. Tio resor genom Östermalm, över Gärdet och ut på Djurgården, från stenstadens paradgator till ekbackarna vid vattnet. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Östermalmsspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Östermalmsspåret.'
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

open(sys.argv[1], 'w').write('/* Östermalmsspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.OSTERMALM_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
