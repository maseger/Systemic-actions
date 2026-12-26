# Ekeröspåret: allt innehåll på ett ställe. Skriver assets/ekerosparet/innehall.js (skärmen) och tal.json (röstmanus).
# s = text på skärmen, t = samma text som den ska läsas upp (årtal och tal i ord). Saknas t läses s.
import json, sys

DELAR = [
 dict(id='drottningholm', plats='Drottningholms slott', ratt=r'drottningholm',
  steg=[
   (10, 'Det första huset på platsen vi söker byggdes på 1500-talet av en kung åt hans polskfödda gemål. Det brann ned 1661.',
        'Det första huset på platsen vi söker byggdes på femtonhundratalet av en kung åt hans polskfödda gemål. Det brann ned sextonhundrasextioett.'),
   (8, 'Året därpå började en kunglig änka bygga nytt, efter ritningar av en far och sedan hans son, två arkitekter med samma namn.', None),
   (6, 'I parken står en teater från 1766 och ett litet lustslott i kinesisk stil.', 'I parken står en teater från sjuttonhundrasextiosex och ett litet lustslott i kinesisk stil.'),
   (4, 'År 1991 blev anläggningen Sveriges första världsarv. Tio år tidigare hade kungaparet flyttat in i den södra längan.',
       'År nittonhundranittioett blev anläggningen Sveriges första världsarv. Tio år tidigare hade kungaparet flyttat in i den södra längan.'),
   (2, 'Namnet börjar med kungens hustru och slutar på holm.', None)],
  fragor=[
   ('Vilken arkitekt ritade både slottsteatern och Kina slott?', 'Carl Fredrik Adelcrantz', r'adel ?[ck]rant', None),
   ('Slottet ligger på en ö som också har gett namn åt en kyrka och ett vattenverk. Vilken ö?', 'Lovön', r'lovo', None),
   ('Ordlek med långt hopp: drottning heter queen på engelska. Vad hette sångaren i bandet Queen?', 'Freddie Mercury', r'mercury|freddie', None)]),

 dict(id='ekebyhov', plats='Ekebyhovs slott', ratt=r'ekebyhov|ekeby hov',
  steg=[
   (10, 'Huset vi söker började byggas på 1670-talet åt en fältmarskalk, som dog innan det blev klart.',
        'Huset vi söker började byggas på sextonhundrasjuttiotalet åt en fältmarskalk, som dog innan det blev klart.'),
   (8, 'Det är timrat och klätt med panel, och brukar räknas som ett av landets största bevarade träslott.', None),
   (6, 'I parken växer en bokskog som sägs vara den nordligaste som föryngrar sig själv. Sedan 1998 finns här också en genbank för gamla äppelsorter.',
       'I parken växer en bokskog som sägs vara den nordligaste som föryngrar sig själv. Sedan nittonhundranittioåtta finns här också en genbank för gamla äppelsorter.'),
   (4, 'Släkten Ihre ägde gården i nästan tvåhundra år, tills kommunen köpte den 1980. I dag finns här kafé, och ridskola i stallet.',
       'Släkten Ihre ägde gården i nästan tvåhundra år, tills kommunen köpte den nittonhundraåttio. I dag finns här kafé, och ridskola i stallet.'),
   (2, 'Namnet börjar på ett lövträd, fortsätter med by och slutar på hov. Lägg till ordet slott.', None)],
  fragor=[
   ('Fältmarskalken hette Carl Gustaf Wrangel. Vilket stort slott vid Mälaren, mellan Bålsta och Uppsala, lät han också bygga?', 'Skokloster', r'skokloster|sko kloster', None),
   ('Bokens frukter har ett eget namn. Vad kallas de?', 'Bokollon', r'ollon', None),
   ('Ordlek med långt hopp: Ekeby heter också herrgården i en roman av Selma Lagerlöf. Vilken roman?', 'Gösta Berlings saga', r'gosta|berling', None)]),

 dict(id='helgo', plats='Helgö', ratt=r'helgo',
  steg=[
   (10, 'På ön vi söker började arkeologer gräva 1954, och de höll på i två årtionden.',
        'På ön vi söker började arkeologer gräva nittonhundrafemtiofyra, och de höll på i två årtionden.'),
   (8, 'De fann föremål som hade färdats mycket långt, redan före vikingatiden.', None),
   (6, 'Bland fynden fanns en irländsk biskopskräkla och en koptisk skopa från Egypten.', None),
   (4, 'Mest berömd är en liten Buddha i brons, drygt åtta centimeter hög, gjord i norra Indien på 500-talet.',
       'Mest berömd är en liten Buddha i brons, drygt åtta centimeter hög, gjord i norra Indien på femhundratalet.'),
   (2, 'Ön ligger intill Ekerön. Namnet låter som en ö för lördag och söndag.', None)],
  fragor=[
   ('På vilket museum i Stockholm finns Buddhan från Helgö?', 'Historiska museet', r'historiska', None),
   ('Vad hette prinsen som enligt traditionen blev Buddha? Ett av namnen räcker.', 'Siddhartha Gautama', r'sid+h?art|gautama|gotama', None),
   ('Ordlek med långt hopp: helg heter holiday på engelska. Vilken amerikansk sångerska slog igenom med låten Holiday 1983?', 'Madonna', r'madonna', None)],
  fragetal=[None, None, 'Ordlek med långt hopp: helg heter holiday på engelska. Vilken amerikansk sångerska slog igenom med låten Holiday nittonhundraåttiotre?']),

 dict(id='ska', plats='Barnbyn Skå', ratt=r'\bska\b|barnby',
  steg=[
   (10, 'Verksamheten vi söker startade 1947 på initiativ av Stockholms barnavårdsnämnd, som ett alternativ till den tidens barnanstalter.',
        'Verksamheten vi söker startade nittonhundrafyrtiosju på initiativ av Stockholms barnavårdsnämnd, som ett alternativ till den tidens barnanstalter.'),
   (8, 'Den leddes i tjugofem år av en barnpsykiater, som fick sitt smeknamn efter platsen.', None),
   (6, 'Hit kom barn med svåra problem, och behandlingen var uttalat icke-auktoritär.', None),
   (4, 'Från 1970-talet arbetade man med hela familjer. År 2005 beslöt Stockholms stad att avveckla verksamheten. Platsen ligger på Färingsö.',
       'Från nittonhundrasjuttiotalet arbetade man med hela familjer. År tjugohundrafem beslöt Stockholms stad att avveckla verksamheten. Platsen ligger på Färingsö.'),
   (2, 'Ortnamnet har bara tre bokstäver: börja på s och k, och lägg till bokstaven efter z i det svenska alfabetet.',
       'Ortnamnet har bara tre bokstäver: börja på S och K, och lägg till bokstaven efter Z i det svenska alfabetet.')],
  fragor=[
   ('Barnpsykiatern kallades Skå-Gustav. Vad hette han i efternamn?', 'Jonsson', r'jon+s+on|johns+on', None),
   ('Skå-Gustav var med och grundade en organisation för sexualupplysning. Vilken?', 'RFSU', r'rfsu|riksforbundet for sexuell', 'R F S U'),
   ('Ordlek med långt hopp: Skå låter nästan som skål. I vilket land skålar man med ordet kanpai?', 'Japan', r'japan', None)]),

 dict(id='svartsjo', plats='Svartsjö slott', ratt=r'svartsjo|svart sjo',
  steg=[
   (10, 'Slottet vi söker byggdes 1734 till 1739 som jaktslott åt en drottning, på en plats där det förr stod en Vasaborg.',
        'Slottet vi söker byggdes sjuttonhundratrettiofyra till sjuttonhundratrettionio som jaktslott åt en drottning, på en plats där det förr stod en Vasaborg.'),
   (8, 'Arkitekten hette Carl Hårleman, och huset blev mönster för svenska herrgårdar under 1700-talet.',
       'Arkitekten hette Carl Hårleman, och huset blev mönster för svenska herrgårdar under sjuttonhundratalet.'),
   (6, 'Från slutet av 1800-talet till 1966 var slottet tvångsarbetsanstalt, till en början för lösdrivare.',
       'Från slutet av artonhundratalet till nittonhundrasextiosex var slottet tvångsarbetsanstalt, till en början för lösdrivare.'),
   (4, 'Statens fastighetsverk restaurerade huset kring millennieskiftet, och fasaden fick tillbaka sin ljusgula färg. Slottet ligger på Färingsö.', None),
   (2, 'Namnet börjar på en mörk färg, fortsätter med sjö och slutar med slott.', None)],
  fragor=[
   ('Vilken drottning byggdes jaktslottet åt? Hon var syster till Karl den tolfte.', 'Ulrika Eleonora', r'ulrika', None),
   ('Slottet kallas Sveriges första i en lekfull stil som följde på barocken. Vilken stil?', 'Rokoko', r'ro[ck]o[ck]o', None),
   ('Ordlek med långt hopp: byt sjön mot ett hav. Vilket hav gränsar till både Turkiet, Bulgarien och Georgien?', 'Svarta havet', r'svarta havet', None)]),

 dict(id='stenhamra', plats='Stenhamra', ratt=r'stenhamra|sten hamra',
  steg=[
   (10, 'Samhället vi söker växte upp kring ett stenbrott som Stockholms stad öppnade 1884, när brottet i Huvudsta var uttömt.',
        'Samhället vi söker växte upp kring ett stenbrott som Stockholms stad öppnade artonhundraåttiofyra, när brottet i Huvudsta var uttömt.'),
   (8, 'Här höggs sten till huvudstadens gator, ända fram till 1937.', 'Här höggs sten till huvudstadens gator, ända fram till nittonhundratrettiosju.'),
   (6, 'I dag står brottet fyllt med vatten, mellan lodräta bergväggar.', None),
   (4, 'Orten är den största på Färingsö.', None),
   (2, 'Namnet börjar på det som bröts här, och slutar på hamra.', None)],
  fragor=[
   ('Vilken bergart är den vanligaste i svensk gatsten?', 'Granit', r'granit', None),
   ('Vad kallas hantverkaren som lägger gatsten?', 'Stensättare', r'stensattare|sten sattare', None),
   ('Ordlek med långt hopp: sten heter stone på engelska. Vilket band har Mick Jagger som sångare?', 'The Rolling Stones', r'stones', None)]),

 dict(id='eldgarnso', plats='Eldgarnsö', ratt=r'eldgarns|eld garns',
  steg=[
   (10, 'Ön vi söker är naturreservat sedan 1979, med lövskog av ek, ask och alm.',
        'Ön vi söker är naturreservat sedan nittonhundrasjuttionio, med lövskog av ek, ask och alm.'),
   (8, 'En vandringsled på sex kilometer går runt ön, förbi odlingsrösen och gamla husgrunder.', None),
   (6, 'Här kan man få se havsörn, gök och mindre hackspett.', None),
   (4, 'Ön är känd för en fridlyst växt som sitter högt uppe i trädkronorna, och som egentligen vill ha ett varmare klimat.', None),
   (2, 'Ön ligger vid norra Färingsö. Namnet börjar på eld, fortsätter med garn och slutar på sö.', None)],
  fragor=[
   ('Vad heter den fridlysta växten, som många hänger upp vid jul?', 'Mistel', r'mistel', None),
   ('Samma växt är landskapsblomma i ett landskap vid Mälaren. Vilket?', 'Västmanland', r'vastmanland', None),
   ('Ordlek med långt hopp: garn. Vilken prinsessa gav Theseus en tråd, så att han hittade ut ur labyrinten?', 'Ariadne', r'ariadne', None)]),

 dict(id='munso', plats='Munsö kyrka', ratt=r'munso',
  steg=[
   (10, 'Byggnaden vi söker uppfördes under senare hälften av 1100-talet, förmodligen som gårds- och försvarskyrka åt ärkebiskopen i Uppsala.',
        'Byggnaden vi söker uppfördes under senare hälften av elvahundratalet, förmodligen som gårds- och försvarskyrka åt ärkebiskopen i Uppsala.'),
   (8, 'Ärkebiskoparna bodde tidvis på huvudgården Bona, på samma ö.', None),
   (6, 'Formen är ovanlig. I Sverige har det bara funnits tretton kyrkor av den här sorten, och åtta finns kvar.', None),
   (4, 'Kyrkan är rund och kröns av en spånklädd spira. På samma ö ligger en gravhög som har fått namn efter Björn Järnsida.', None),
   (2, 'Namnet börjar på det man äter och pratar med, och slutar på sö. Lägg till ordet kyrka.', None)],
  fragor=[
   ('Björn Järnsida var enligt sagorna son till en berömd viking. Vilken?', 'Ragnar Lodbrok', r'ragnar|lodbro', None),
   ('På vilken dansk ö står fyra berömda rundkyrkor, bland dem Østerlars?', 'Bornholm', r'bornholm', None),
   ('Ordlek med långt hopp: lägg till två bokstäver efter Mun och få en norsk konstnär. Vilken berömd målning gjorde han 1893?', 'Skriet (Edvard Munch)', r'skri', 'Skriet, av Edvard Munch')],
  fragetal=[None, None, 'Ordlek med långt hopp: lägg till två bokstäver efter Mun och få en norsk konstnär. Vilken berömd målning gjorde han artonhundranittiotre?']),

 dict(id='hovgarden', plats='Hovgården på Adelsö', ratt=r'hovgard|hov gard|alsno',
  steg=[
   (10, 'Platsen vi söker var kungsgård redan under järnåldern. Härifrån tros kungen ha styrt över handelsstaden på ön intill.', None),
   (8, 'På 1270-talet lät Magnus Ladulås bygga ett sommarpalats i tegel här. Bara ruinen finns kvar.',
       'På tolvhundrasjuttiotalet lät Magnus Ladulås bygga ett sommarpalats i tegel här. Bara ruinen finns kvar.'),
   (6, 'I palatset utfärdades omkring 1280 en stadga som gav skattefrihet åt dem som ställde upp med rustad häst. Den brukar kallas den svenska adelns födelse.',
       'I palatset utfärdades omkring tolvhundraåttio en stadga som gav skattefrihet åt dem som ställde upp med rustad häst. Den brukar kallas den svenska adelns födelse.'),
   (4, 'Intill den medeltida kyrkan ligger stora gravhögar, varav tre kallas kungshögar, och en runsten från omkring 1070.',
       'Intill den medeltida kyrkan ligger stora gravhögar, varav tre kallas kungshögar, och en runsten från omkring tusensjuttio.'),
   (2, 'Platsen ligger på Adelsö. Namnet börjar som kungens hov och slutar på gården.', None)],
  fragor=[
   ('Vad hette Magnus Ladulås far, som brukar kallas Stockholms grundare?', 'Birger jarl', r'birger', None),
   ('Vilken FN-organisation för listan över världsarv?', 'Unesco', r'unesco', None),
   ('Ordlek med långt hopp: hov heter court på engelska. Vilken sport spelas på en court med nät, racket och gul boll?', 'Tennis', r'tennis', None)],
  fragetal=[None, 'Vilken F N-organisation för listan över världsarv?', None]),

 dict(id='birka', plats='Birka', ratt=r'birka',
  steg=[
   (10, 'Staden vi söker grundades omkring år 750 och övergavs drygt tvåhundra år senare, av skäl som ingen säkert känner.',
        'Staden vi söker grundades omkring år sjuhundrafemtio och övergavs drygt tvåhundra år senare, av skäl som ingen säkert känner.'),
   (8, 'År 829 kom en munk från Frankerriket hit för att predika kristendomen.', 'År åttahundratjugonio kom en munk från Frankerriket hit för att predika kristendomen.'),
   (6, 'På 1870- och 1880-talen grävde en arkeolog här i omkring tio år. På ön finns ungefär tretusen synliga gravar.',
       'På artonhundrasjuttio- och artonhundraåttiotalen grävde en arkeolog här i omkring tio år. På ön finns ungefär tretusen synliga gravar.'),
   (4, 'Som mest bodde här uppåt tusen människor. Sedan 1993 är platsen världsarv.', 'Som mest bodde här uppåt tusen människor. Sedan nittonhundranittiotre är platsen världsarv.'),
   (2, 'Den brukar kallas Sveriges första stad, och ligger på Björkö i Mälaren.', None)],
  fragor=[
   ('Vad hette arkeologen som grävde ut gravarna på 1800-talet? Efternamnet räcker.', 'Hjalmar Stolpe', r'stolpe', None),
   ('Vad hette munken som kom till Birka och som kallas Nordens apostel?', 'Ansgar', r'ansgar', None),
   ('Ordlek med långt hopp: Birka ligger på Björkö. Vilken isländsk sångerska heter som ön, utan sista bokstaven?', 'Björk', r'^bjork$', None)],
  fragetal=['Vad hette arkeologen som grävde ut gravarna på artonhundratalet? Efternamnet räcker.', None, None]),
]

ORD = ['ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio']
POANG = {10: 'Tio', 8: 'Åtta', 6: 'Sex', 4: 'Fyra', 2: 'Två'}

tal, js = {}, []
tal['intro'] = ('Välkomna till Ekeröspåret. Tio resor genom Ekerö kommun, från Drottningholm och Ekebyhov till Birka. '
                'Varje del börjar med frågan: vart är vi på väg? Svara tidigt för höga poäng: tio, åtta, sex, fyra eller två. Att byta svar kostar en poäng. '
                'Sedan följer tre frågor om platsen. Då har ni sextio sekunder på er, och varje rätt svar ger en poäng.')
tal['valkommen'] = 'Välkomna till Ekeröspåret. Visa den här skärmen på en teve eller en stor skärm, till exempel genom att dela skärmen från datorn eller telefonen. Varje spelare går med på sin egen mobil: skanna koden på skärmen, eller skriv in adressen och spelkoden. När alla är med trycker ni på starta.'
tal['slut'] = 'Det var den sista resan. Här är slutställningen. Tack för att ni följde med på Ekeröspåret.'
for i, d in enumerate(DELAR):
    n = i + 1
    steg = {}
    for p, s, t in d['steg']:
        steg[p] = s
        pre = ('Del %s. Vart är vi på väg? ' % ORD[i]) if p == 10 else ''
        tal['d%d_%d' % (n, p)] = pre + POANG[p] + ' poäng. ' + (t or s)
    tal['d%d_plats' % n] = 'Rätt svar är %s.' % d['plats']
    ft = d.get('fragetal', [None, None, None])
    tal['d%d_fragor' % n] = 'Tre frågor om %s. ' % d['plats'] + ' '.join('Fråga %s. %s' % (b, ft[k] or f[0]) for k, (b, f) in enumerate(zip('ABC', d['fragor']))) + ' Ni har sextio sekunder.'
    tal['d%d_facit' % n] = 'Rätt svar. ' + ' '.join('%s: %s.' % (b, f[3] or f[1]) for b, f in zip('ABC', d['fragor']))
    js.append(dict(id=d['id'], plats=d['plats'], ratt=d['ratt'], steg=steg,
                   fragor=[dict(q=f[0], facit=f[1], ratt=f[2]) for f in d['fragor']]))

open(sys.argv[1], 'w').write('/* Ekeröspåret: frågor och facit. Laddas bara av skärmen, aldrig av mobilerna. Skapad av innehall.py. */\nwindow.EKERO_DELAR = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
json.dump(tal, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(tal), 'klipp,', sum(len(v) for v in tal.values()), 'tecken')
