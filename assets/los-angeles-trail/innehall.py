# The Los Angeles Trail: allt innehåll på ett ställe. Körs med: python3 assets/los-angeles-trail/innehall.py [tal.json]
# Skriver innehall.js, koden (ur scripts/trail/mall) och bild/LOGG.md. steg = (poäng, text på skärmen, egen uppläsningstext eller None).
# fragor = (fråga, facit, mönster, eget uppläst facit eller None). Siffror blir ord i uppläsningen av scripts/trail/bygg.py.
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts' / 'trail'))
import bygg

META = dict(slug='los-angeles-trail', stad='Los Angeles', tagline='Los Angeles, from Union Station to Point Fermin',
            franTill='from the old plaza and Broadway to the Hollywood Hills and the sea',
            blurb='a quiz journey through Los Angeles, from the old plaza and Broadway to the Hollywood Hills and the sea', delningsbild='griffith')
W = 'Wikipedia (read 2026-12-29): '

DELAR = [
 dict(id='union', plats='Union Station', ratt=r'union',
  steg=[
   (10, 'The building we are looking for opened in May 1939, and has been called the last of its great kind to be built in America.', None),
   (8, 'John and Donald Parkinson, father and son, helped design it, and City Hall too. The old Chinatown was torn down to make room.', None),
   (6, 'It has played many parts on film. In Blade Runner it was a police headquarters.', None),
   (4, 'In the great waiting room the ceiling looks like wood, but it is steel. The Coast Starlight and the Southwest Chief leave from here.', None),
   (2, 'The first word is what workers join to get better pay. The second is where a train stops.', None)],
  fragor=[
   ('The Coast Starlight runs north along the Pacific coast. In which city in the state of Washington does it end?', 'Seattle', r'seattle', None),
   ('Who directed Blade Runner?', 'Ridley Scott', r'scott', None),
   ('Wordplay with a long jump: from Union to the Union Jack, and on to Jack in the fairy tale. What did he climb?', 'A beanstalk', r'bean', None)],
  bild=('Union Station, painted from photographs: seen from the front lawn: a long, low, white-stucco Mission Revival building with red-tiled roofs, a tall arched main entrance, and to one side a square white clock tower with a clock face near the top; very tall, thin palm trees in front, blue sky',
        'Union Station, made from photographs: the main waiting room, a long, high hall with a dark, painted beamed ceiling that looks like wood, large round iron chandeliers, tall narrow windows on both sides, a wide round arch at the far end, a polished red-brown tiled floor with a patterned marble strip down the middle, and rows of heavy wood and leather armchairs'), kallor=W + 'Union Station (Los Angeles)', punkt=''),

 dict(id='olvera', plats='Olvera Street', ratt=r'olvera',
  steg=[
   (10, 'The place we are looking for opened as a marketplace on Easter Sunday in 1930. Cars had been shut out the year before.', None),
   (8, 'It was once called Wine Street. In 1877 it was renamed for the first superior court judge of the county.', None),
   (6, 'Christine Sterling led the campaign to restore it. In 1932 a mural by David Siqueiros was unveiled above it, and soon covered up.', None),
   (4, 'Here stands the Avila Adobe from 1818, the oldest house in the city, among restaurants and stalls with Mexican crafts.', None),
   (2, "The judge's surname begins like the word olive and ends like the first name Vera. Then add a word for a road in town.", None)],
  fragor=[
   ('Every December the procession Las Posadas is held here, in memory of a journey to Bethlehem. What does the word posada mean?', 'An inn', r'\binns?\b|lodging|shelter|hostel|hotel', None),
   ('Adobe bricks are made of straw and what else?', 'Mud, or clay', r'\bmud|clay|earth|soil|dirt', None),
   ('Wordplay with a long jump: from adobe to the software company Adobe. Which of its programs has become a verb for altering pictures?', 'Photoshop', r'photoshop', None)],
  bild=('Olvera Street, painted from photographs: a narrow, brick-paved pedestrian lane shaded by big old trees, with a row of small wooden market stalls with awnings down the middle, full of colorful textiles, leather goods and pottery, and old red-brick buildings on both sides',
        'Olvera Street, made from photographs, at dusk: a narrow brick-paved lane with a row of small wooden market stalls under awnings, lit by bare light bulbs, hung with colorful embroidered dresses, blankets and bags; old brick buildings and large trees behind; blank signs'), kallor=W + 'Olvera Street', punkt=''),

 dict(id='bradbury', plats='The Bradbury Building', ratt=r'bradbury',
  steg=[
   (10, 'The building we are looking for was completed in 1894 for a mining millionaire. It cost $500,000. That was almost three times the budget.', None),
   (8, 'A draftsman named George Wyman took over the job. He earned $5 a week, and had no training as an architect.', None),
   (6, 'From the street it is plain brown brick. Inside, daylight falls through a glass roof, down five floors of iron railings, glazed brick and Mexican tile.', None),
   (4, 'Its open bird-cage elevators can be seen in Blade Runner. It stands on Broadway, at the corner of Third Street.', None),
   (2, 'It bears the name of the man who paid for it. The author of the novel Fahrenheit 451 had the same surname.', 'It bears the name of the man who paid for it. The author of the novel Fahrenheit four fifty-one had the same surname.')],
  fragor=[
   ("The ironwork was shown at a World's Fair before it was put in place. In which city, in 1893?", 'Chicago', r'chicago', None),
   ('Blade Runner is based on a novel by Philip K. Dick: Do Androids Dream of Electric … what?', 'Sheep', r'sheep', None),
   ('Wordplay with a long jump: from Bradbury to Cadbury. What is that company best known for making?', 'Chocolate', r'choc|candy', None)],
  fragetal=[None, 'Blade Runner is based on a novel by Philip K. Dick: Do Androids Dream of Electric what?', None],
  bild=('the Bradbury Building, painted from photographs: the interior court seen from the ground floor: five floors of galleries with ornate black wrought-iron railings around a tall, narrow court of pale yellow and pink glazed brick, open iron staircases at the ends, open cage elevators in iron frames, and a glass roof that lets in daylight',
        'the Bradbury Building, made from photographs: the interior court, looking up from the ground floor: tiers of galleries with dark ornate cast-iron railings and warm polished wood, open iron staircases, free-standing iron elevator shafts with open cages, tan glazed brick walls, small globe lamps, and a large glass skylight above'), kallor=W + 'Bradbury Building', punkt=''),

 dict(id='angels', plats='Angels Flight', ratt=r'flight',
  steg=[
   (10, 'We are looking for something that opened in 1901, and was paid for by a man named J. W. Eddy.', None),
   (8, 'Its track is only 298 feet long, and climbs 96 feet.', None),
   (6, 'Two cars share the same cable, so that one goes up when the other goes down. They are named Olivet and Sinai.', None),
   (4, 'It was closed in 1969, when Bunker Hill was rebuilt, and came back in 1996, half a block to the south. You can see it in La La Land.', None),
   (2, 'It is a funicular railway. The first word is what the city itself is named for, and the second is what you book with an airline.', None)],
  fragor=[
   ('Who played Mia in La La Land, and won an Oscar for it?', 'Emma Stone', r'stone|emma', None),
   ('In which city in Pennsylvania do two other old funiculars, the Duquesne and the Monongahela, climb Mount Washington?', 'Pittsburgh', r'pittsburg', None),
   ('Wordplay with a long jump: from angels to the baseball team the Angels. In which city, next door to Disneyland, do they play?', 'Anaheim', r'anaheim', None)],
  bild=('Angels Flight, painted from photographs: a small, old wooden funicular car painted bright orange with black trim, with stepped slanting windows, climbing a short, steep elevated track on a trestle, with trees and modern downtown towers behind',
        'Angels Flight, made from photographs: the lower entrance on Hill Street, a small ornate arched gateway painted orange and black, with a steep, short funicular track rising behind it and one small orange and black wooden car on the slope, trees and concrete apartment towers around; the arch without lettering'), kallor=W + 'Angels Flight', punkt=''),

 dict(id='coliseum', plats='The Los Angeles Memorial Coliseum', ratt=r'coliseum|colosseum|colliseum|coloseum', aven=['LA Coliseum'],
  steg=[
   (10, 'The place we are looking for opened on May 1, 1923, and cost a little less than a million dollars.', None),
   (8, "It was built in memory of the city's veterans of the First World War.", None),
   (6, 'In 1963 more than 134,000 people came here on a single day, to hear the preacher Billy Graham.', None),
   (4, 'The first Super Bowl was played here, and the Summer Olympics came in 1932 and in 1984. They are coming back in 2028.', None),
   (2, 'The USC Trojans play football here. The name, spelled a little differently, belongs to the arena of the gladiators in Rome.', 'The U S C Trojans play football here. The name, spelled a little differently, belongs to the arena of the gladiators in Rome.')],
  fragor=[
   ('Which team won that first Super Bowl, in January 1967?', 'The Green Bay Packers', r'packers|green bay', None),
   ('In 1984 one American won four gold medals here: in two sprints, the long jump and the relay. Who?', 'Carl Lewis', r'lewis', None),
   ('Wordplay with a long jump: from the Trojans to the Trojan horse. Which Greek hero is said to have thought it up?', 'Odysseus', r'odysseus|odyseus|ulysses|ulises', None)],
  bild=('the Los Angeles Memorial Coliseum, painted from photographs: seen from outside at its east end: a pale concrete peristyle with a tall central arch flanked by lower arches, a stepped tower above it carrying a slender column with a bronze torch bowl at the top, plain tall rectangular concrete blocks at the sides, green trees and a wide plaza in front; plain walls without emblems',
        'Inside the Los Angeles Memorial Coliseum, empty: the vast oval bowl of seats around a green field, looking towards the east end with its long row of concrete arches, the tall central arch and the torch tower above it, clear blue sky; no emblems'), kallor=W + 'Los Angeles Memorial Coliseum', punkt=''),

 dict(id='labrea', plats='The La Brea Tar Pits', ratt=r'tar ?pit|brea',
  steg=[
   (10, 'The place we are looking for was given to the county in 1924 by George Allan Hancock, on the condition that whatever was found there would be put on show.', None),
   (8, 'In just two years, from 1913, a museum lifted 750,000 specimens out of the ground here.', None),
   (6, 'A nearly complete Columbian mammoth, now called Zed, turned up next door in 2006, when a parking garage was being dug.', None),
   (4, 'Saber-toothed cats and dire wolves got stuck here in the Ice Age. The sticky black stuff still bubbles up beside Wilshire Boulevard.', None),
   (2, 'The name says the same thing twice, first in Spanish and then in English: the black stuff. Last comes a word for holes in the ground.', None)],
  fragor=[
   ('Strictly speaking, something else seeps up here, the same material that covers our roads. What is it?', 'Asphalt', r'asphalt|bitumen', None),
   ('The saber-toothed cat is the state fossil of California. Which kind of bear is on the state flag?', 'The grizzly', r'grizzl', None),
   ('Wordplay with a long jump: from tar to the Tar Heels. Which state university has teams with that name?', 'North Carolina', r'carolina|\bunc\b', None)],
  bild=('the La Brea Tar Pits, painted from photographs: the Lake Pit, a dark, still pond with an oily, asphalt-black surface and slow gas bubbles, reeds and grassy banks, a low fence, trees and palms, and white office buildings on Wilshire Boulevard behind; no statues',
        'Close view of the Lake Pit at the La Brea Tar Pits in Los Angeles: black, glossy asphalt and a large gas bubble rising in dark water with an oily sheen, dry leaves and reeds along the edge, trees and mid-rise buildings reflected in the surface; no statues'), kallor=W + 'La Brea Tar Pits', punkt=''),

 dict(id='bowl', plats='The Hollywood Bowl', ratt=r'\bbowl',
  steg=[
   (10, 'The place we are looking for opened on July 11, 1922, in a canyon where people used to picnic. It was called Daisy Dell.', None),
   (8, 'The architect Lloyd Wright drew two of its early stage roofs. One was a pyramid, the next a set of rings.', None),
   (6, 'The record is from 1936, when 26,410 people came to hear the soprano Lily Pons.', None),
   (4, 'The Beatles played here in 1964 and 1965, and a live album came out of it. White arches curve over the stage, and hills rise behind.', None),
   (2, 'The first word is another name for the American film industry. The second is what you eat your cereal from.', None)],
  fragor=[
   ("Lloyd Wright's father was an even more famous architect. Who?", 'Frank Lloyd Wright', r'frank', None),
   ('Gustavo Dudamel became music director of the Los Angeles Philharmonic in 2009. From which country does he come?', 'Venezuela', r'venezuela', None),
   ('Wordplay with a long jump: from a bowl to a bowling alley. What do bowlers call three strikes in a row?', 'A turkey', r'turkey', None)],
  bild=('the Hollywood Bowl, painted from photographs: seen from high up in the empty seating: a white stage shell of concentric half-circle arches, small in the distance at the bottom of the slope, long curved rows of wooden benches in front, and dry green-brown chaparral hills rising close behind under a blue sky',
        'the Hollywood Bowl, made from photographs: in daylight, empty: the white shell of concentric semicircular arches over the stage with three short white towers on top, curved rows of benches and boxes in the foreground, scrubby hills right behind; no signs'), kallor=W + 'Hollywood Bowl', punkt=''),

 dict(id='griffith', plats='Griffith Observatory', ratt=r'griffith|observatory|observatorium',
  steg=[
   (10, 'The building we are looking for opened on May 14, 1935. It stands 1,135 feet above the sea.', None),
   (8, 'The man behind it had given the city 3,015 acres of land, and his will said that admission must be free. It still is.', None),
   (6, 'In the 1960s the Apollo astronauts trained here for the first missions to the Moon.', None),
   (4, 'More than nine million people have looked through its Zeiss telescope. James Dean came here in Rebel Without a Cause.', None),
   (2, 'It is a house for looking at the stars, the kind in the sky. The donor had the same first name and last name, and so has the big park around it.', None)],
  fragor=[
   ('A pendulum in the hall shows that the Earth turns. Which French physicist is it named for?', 'Léon Foucault', r'foucault|foucalt|foucoult', None),
   ('Six astronomers stand on the monument on the lawn. Which of them was put on trial by the Inquisition in 1633?', 'Galileo Galilei', r'galile', None),
   ('Wordplay with a long jump: Melanie Griffith is the daughter of Tippi Hedren, who starred in a Hitchcock film full of feathers. Which film?', 'The Birds', r'birds?', None)],
  bild=('Griffith Observatory, painted from photographs: seen from the hillside at golden hour: a long white Art Deco building with a large copper-dark central dome and a smaller dome at each end, standing on the edge of a dry, brown chaparral hill',
        'Griffith Observatory, made from photographs: seen from the front lawn, a symmetrical white concrete Art Deco building with a large dark copper dome in the middle and a smaller dome at each end, bronze entrance doors, wide steps, an open green lawn, the hazy city behind (the monument on the lawn is left out)'), kallor=W + 'Griffith Observatory', punkt=''),

 dict(id='venice', plats='The Venice Canals', ratt=r'venice|canal',
  steg=[
   (10, 'The place we are looking for was built in 1905, as part of a new seaside resort.', None),
   (8, 'There was once much more of it. In 1929 large parts were filled in, to make room for paved roads.', None),
   (6, 'What was left fell into disrepair, was restored for about $12 million, and opened again in 1993.', None),
   (4, 'Sea gates let the tide in and out. Small footbridges arch from bank to bank, and ducks swim past the gardens.', None),
   (2, 'It is named for a city in Italy, where people travel by gondola, and for the waterways that serve as streets there.', None)],
  fragor=[
   ('Which developer built the resort, and gave his name to a boulevard nearby?', 'Abbot Kinney', r'kinney|kinnie', None),
   ('In the Italian original, which square has the basilica and the tall bell tower?', "St. Mark's Square", r'\bmarks?\b|marco', "Saint Mark's Square"),
   ('Wordplay with a long jump: Shylock is the moneylender in The Merchant of Venice. He demands a pound of … what?', 'Flesh', r'flesh', None)],
  fragetal=[None, None, 'Wordplay with a long jump: Shylock is the moneylender in The Merchant of Venice. He demands a pound of what?'],
  bild=('the Venice Canals, painted from photographs: a narrow, calm canal with a small arched white footbridge, low banks with gardens and bougainvillea, small rowing boats moored at private docks, houses of different styles close together, and tall palms behind',
        'the Venice Canals, made from photographs: still water between two rows of closely built houses of different styles, narrow concrete walkways along the banks, small rowing boats and canoes at little docks, a white arched footbridge farther off, palms and flowering shrubs, a few ducks'), kallor=W + 'Venice Canal Historic District', punkt='Linnie Canal'),

 dict(id='fermin', plats='The Point Fermin Lighthouse', ratt=r'fermin', aven=['Point Fermin Light'],
  steg=[
   (10, 'The building we are looking for was put up in 1874, of California redwood.', None),
   (8, 'The architect, Paul Pelz, used the same style for several sisters. One of them stands on East Brother Island in San Francisco Bay.', None),
   (6, 'It went dark in 1941, after the attack on Pearl Harbor, for fear that it would guide enemy ships and planes.', None),
   (4, 'It was nearly torn down in 1972, but local people saved it and built it a new lantern room. The wooden house stands on the cliffs of San Pedro.', None),
   (2, 'It showed ships the way. The headland it stands on shares its name with the saint of Pamplona, where they run with the bulls.', None)],
  fragor=[
   ('Lamps like this one use a stepped lens, invented by a French physicist. What is the lens called?', 'A Fresnel lens', r'fresnel|frenel|fresnell', None),
   ('A big gray battleship is a museum in the harbor of San Pedro. Which state is she named for?', 'Iowa', r'iowa', None),
   ('Wordplay with a long jump: from a lighthouse to a novel from 1927, To the Lighthouse. Who wrote it?', 'Virginia Woolf', r'woolf|wolf|wolfe', None)],
  bild=('the Point Fermin Lighthouse, painted from photographs: a two-story white Victorian wooden house with grey trim, steep gables with decorated bargeboards, red brick chimneys, and a square white tower rising from the middle of the roof with a gallery and a black lantern room; a white picket fence, flower beds and a big windswept tree',
        'the Point Fermin Lighthouse, made from photographs: a white wooden Stick-style Victorian house with grey trim, gabled roofs, red brick chimneys and a square tower with an overhanging gallery and small black lantern room on top; white picket fence and rose garden in front, a glimpse of the Pacific behind'), kallor=W + 'Point Fermin Light', punkt=''),
]

if __name__ == '__main__':
    bygg.bygg(META, DELAR, sys.argv[1:])
