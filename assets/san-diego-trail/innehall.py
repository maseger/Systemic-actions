# The San Diego Trail: allt innehåll på ett ställe. Körs med: python3 assets/san-diego-trail/innehall.py [tal.json]
# Skriver innehall.js, koden (ur scripts/trail/mall) och bild/LOGG.md. steg = (poäng, text på skärmen, egen uppläsningstext eller None).
# fragor = (fråga, facit, mönster, eget uppläst facit eller None). Siffror blir ord i uppläsningen av scripts/trail/bygg.py.
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts' / 'trail'))
import bygg

META = dict(slug='san-diego-trail', stad='San Diego', tagline='San Diego, from Point Loma to Torrey Pines',
            franTill='from the harbor and Balboa Park to the cliffs in the north',
            blurb='a quiz journey through San Diego, from the harbor and Balboa Park to the cliffs in the north', delningsbild='coronado')
W = 'Wikipedia (read 2026-12-29): '

DELAR = [
 dict(id='cabrillo', plats='Cabrillo National Monument', ratt=r'cabrillo',
  steg=[
   (10, 'The place we are looking for was set aside by President Woodrow Wilson on October 14, 1913. It was half an acre then.', None),
   (8, 'In 1950 a lookout opened here that was the first in the world made for the public to watch whales.', None),
   (6, 'An old lighthouse stands here, 422 feet above the sea. It was lit in 1855, but low clouds and fog often hid the light.', None),
   (4, 'It lies at the tip of Point Loma, and recalls the first European expedition to land on what is now the West Coast, in 1542.', None),
   (2, 'It is named for the leader of that expedition. His first names were Juan Rodríguez, and his last name begins like a taxi.', None)],
  fragor=[
   ('Which whales pass by here every winter, on their way to the lagoons of Mexico?', 'Gray whales', r'gr[ae]y', None),
   ('The statue of the explorer was a gift from a country in Europe that counts him as its own. Which country?', 'Portugal', r'portug', None),
   ('Wordplay with a long jump: from a cab to a Checker cab, and on to checkers. What is that game called in Britain?', 'Draughts', r'dra(ughts?|fts?)', None)],
  bild=('the Old Point Loma Lighthouse at Cabrillo National Monument, painted from photographs: a small, plain, whitewashed two-story house with a low gabled brown roof, a chimney at each end and a short round white tower rising through the middle of the roof with a black railing and a lantern room with a green metal dome; white picket fence, low coastal scrub with yellow wildflowers, wide sky',
        'the Old Point Loma Lighthouse at Cabrillo National Monument, made from photographs: the same whitewashed house and short round tower with black gallery and green-domed lantern, seen slightly from below across sage scrub, the Pacific far below on one side'), kallor=W + 'Cabrillo National Monument', punkt=''),

 dict(id='mission', plats='Mission San Diego de Alcalá', ratt=r'mission|alcal', aven=['Mission San Diego', 'Mission Basilica San Diego de Alcalá'],
  steg=[
   (10, 'The place we are looking for was founded on July 16, 1769.', None),
   (8, 'Six years later it was burned to the ground in an uprising, and Father Luis Jayme was killed. He is buried beneath the chancel.', None),
   (6, 'The church that stands here now is the fifth. The pope gave it the rank of minor basilica in 1976.', None),
   (4, 'Father Junípero Serra founded it, and it was the first of 21 along the coast of California. Its white front has a wall with bells beside it.', None),
   (2, 'It bears the full name of the saint that the city is called after. The first word is also what Tom Cruise finds impossible.', None)],
  fragor=[
   ('The road that joined the 21 is called El Camino Real. What does that mean in English?', 'The royal road', r'royal|king', None),
   ('The saint ended his days in Alcalá de Henares, near Madrid. Which author of Don Quixote was born in that town?', 'Miguel de Cervantes', r'cervantes', None),
   ("Wordplay with a long jump: from Serra to serrated, like the edge of a saw. Which horror film from 1974 has a saw in its title?", 'The Texas Chain Saw Massacre', r'texas|chain ?saw', None)],
  bild=('Mission San Diego de Alcala, painted from photographs: a tall, free-standing white wall with bells hanging in five arched openings in three tiers and a small cross on top, beside a plain white adobe church wall, seen from a garden with bougainvillea and olive trees',
        'Mission San Diego de Alcala, made from photographs: a garden courtyard with low white adobe arcades, red clay roof tiles, a brick path, bougainvillea and cactus, and the white bell wall with its arched openings behind; no statues'), kallor=W + 'Mission San Diego de Alcalá, Spanish missions in California', punkt=''),

 dict(id='star', plats='The Star of India', ratt=r'star of india|\bindia\b',
  steg=[
   (10, 'We are looking for something that was launched on the Isle of Man in 1863, and was first named after the Greek muse of music.', None),
   (8, 'On her first voyage she collided with another vessel, and the crew mutinied. Seventeen men went to jail.', None),
   (6, 'She went 21 times around the world, and took emigrants to New Zealand. Later she carried canned salmon from Alaska.', None),
   (4, 'She is the oldest ship that still sails regularly, with a hull of iron. You find her on the Embarcadero, at the Maritime Museum.', None),
   (2, 'Her name is a thing that twinkles in the night, followed by the country where the Taj Mahal stands.', None)],
  fragor=[
   ('The Isle of Man has a cat named after it. What does the Manx cat lack?', 'A tail', r'\btail', None),
   ('In the same museum is a copy of a British frigate that played HMS Surprise in a film from 2003, with Russell Crowe. Which film?', 'Master and Commander', r'master|commander', None),
   ('Wordplay with a long jump: from the ship to India ink, and on to squid. How many hearts does a squid have?', 'Three', r'\bthree\b|\b3\b', None)],
  bild=('the Star of India, painted from photographs: a three-masted iron sailing ship with a black hull, a red waterline and white deckhouses, most of her cream-white square sails set, moored at the Embarcadero in San Diego with modern towers behind',
        'the Star of India, made from photographs: the three-masted sailing ship seen from the side on calm water in San Diego Bay, black hull with red waterline, furled sails, dense rigging, waterfront and downtown towers behind; no lettering on the hull'), kallor=W + 'Star of India (ship), HMS Surprise (replica ship), Squid', punkt=''),

 dict(id='midway', plats='The USS Midway', ratt=r'midway',
  steg=[
   (10, 'We are looking for something that was commissioned on September 10, 1945, eight days after Japan had surrendered.', None),
   (8, 'In 1947 a captured German V-2 rocket was fired from her deck. No large rocket had been launched from a moving platform before.', 'In nineteen forty-seven a captured German V two rocket was fired from her deck. No large rocket had been launched from a moving platform before.'),
   (6, 'In April 1975 helicopters were pushed into the sea, so that a South Vietnamese major could land here with his wife and five children in a tiny plane.', None),
   (4, 'She was the largest aircraft carrier in the world until 1955. Since 2004 she has been a museum at Navy Pier.', None),
   (2, 'She is named for a battle in the Pacific in 1942. The word also means halfway.', None)],
  fragor=[
   ('Which city was being evacuated when the major made his landing?', 'Saigon', r'saigon|ho chi', None),
   ('In Top Gun, set in San Diego, what is the call sign of the pilot played by Tom Cruise?', 'Maverick', r'maverick', None),
   ('Wordplay with a long jump: a midway is also the street of rides and stalls at a fair. Which ride is named for the man who built the first one, for the fair in Chicago in 1893?', 'The Ferris wheel', r'ferris', None)],
  bild=('the USS Midway in San Diego, painted from photographs: a very long, grey aircraft carrier with an island tower full of masts and radar, an angled flight deck and a row of parked aircraft, moored at a pier, seen across blue-green water',
        'the bow of the USS Midway in San Diego (this angle not compared with a photograph): the bow and overhanging flight deck of the grey aircraft carrier seen from low down beside the water, the island with its masts behind, clear sky; no lettering, no numbers'), kallor=W + 'USS Midway (CV-41)', punkt=''),

 dict(id='coronado', plats='The Hotel del Coronado', ratt=r'hotel|\bdel\b', aven=['The Del'],
  steg=[
   (10, 'The building we are looking for opened on February 19, 1888, with 399 rooms. It was the largest of its kind in the world.', None),
   (8, 'It had electric light from the start. The wires ran inside the gas pipes, so that gas could be used if the new invention failed.', None),
   (6, 'L. Frank Baum wrote here. In 1892 a guest named Kate Morgan was found dead, and some say that she never checked out.', None),
   (4, 'Marilyn Monroe, Tony Curtis and Jack Lemmon made Some Like It Hot on the beach in front of it.', None),
   (2, 'It is a white wooden palace with red roofs and turrets, across the bay. Travelers sleep there. The last word of the name begins like a Mexican beer.', None)],
  fragor=[
   ("What is the name of the city that L. Frank Baum's Dorothy walks to along the yellow brick road?", 'The Emerald City', r'emerald', None),
   ('Some Like It Hot ends with a famous last line, when Jack Lemmon pulls off his wig and says that he is a man. What is the answer?', "Nobody's perfect", r"nobod(y|ys|y'?s|ies)|perfect", None),
   ('Wordplay with a long jump: coronado means crowned. Which part of the body has a crown that a dentist can replace?', 'A tooth', r'tooth|teeth|molar', None)],
  bild=('the Hotel del Coronado, painted from photographs: a sprawling white Victorian wooden seaside hotel with rows of windows and balconies, bright red shingled roofs and one large, round, cone-shaped red turret with small dormers and a lookout on top, seen from the wide sandy beach, a few palms',
        'the Hotel del Coronado, made from photographs: the big cone-shaped red turret and the long white wooden facade with red roofs seen across the sand in clear morning light, palms, empty beach'), kallor=W + 'Hotel del Coronado', punkt=''),

 dict(id='bridge', plats='The Coronado Bridge', ratt=r'bridge', aven=['San Diego–Coronado Bridge'],
  steg=[
   (10, 'We are looking for something that opened on August 3, 1969, and took the place of a ferry.', None),
   (8, 'It is a little more than two miles long, and you had to pay a toll until 2002.', None),
   (6, 'It turns 80 degrees on the way across. That made it long enough to climb gently.', None),
   (4, 'The Navy wanted 200 feet of clear height for its ships. Under the eastern end is Chicano Park, with murals on the pillars.', None),
   (2, 'It is blue, and carries cars over the bay to the town with the famous old hotel. The town is part of the name.', None)],
  fragor=[
   ('The neighborhood took over the land for Chicano Park in 1970. What is the neighborhood called?', 'Barrio Logan, or Logan Heights', r'logan', None),
   ('Which chain of coffee shops takes its name from the first mate in Moby-Dick, a book about ships and whales?', 'Starbucks', r'starb', None),
   ('Wordplay with a long jump: from the bridge to the card game bridge. How many cards does each player get?', 'Thirteen', r'thirteen|\b13\b', None)],
  bild=('the San Diego-Coronado Bridge, painted from photographs: a very long, slender blue bridge that sweeps in a high curve across the bay on tall, pale, arched concrete towers, small sailing boats at anchor, the city skyline behind',
        'the San Diego-Coronado Bridge, made from photographs: seen from the water near one end, the narrow blue steel deck curving away high above on tall, pale concrete piers with arched openings, dark blue water, clear sky'), kallor=W + 'San Diego–Coronado Bridge, Chicano Park', punkt=''),

 dict(id='tower', plats='The California Tower', ratt=r'california', aven=['The California Building'],
  steg=[
   (10, 'The building we are looking for was made for an exposition in 1915. The architect was Bertram Goodhue.', None),
   (8, 'It is 198 feet tall. On January 1, 2015, it was opened for public tours.', None),
   (6, 'It chimes every quarter of an hour. The style is Spanish, and richly decorated.', None),
   (4, 'Beside it is a dome in blue and gold, and in the building is the Museum of Us. You see it above the trees of Balboa Park.', None),
   (2, 'It is a tall, slim building, and has the same name as the whole state.', None)],
  fragor=[
   ('The exposition celebrated a new shortcut for ships between two oceans. What had just been opened?', 'The Panama Canal', r'panama|canal', None),
   ('The motto of the state is written on the dome. It is Greek, and Archimedes is said to have shouted it. What is it?', 'Eureka', r'eureka|heureka', None),
   ('Wordplay with a long jump: Balboa Park shares its name with a boxer in the movies. What is his first name?', 'Rocky', r'rocky|robert', None)],
  bild=('the California Tower in Balboa Park, painted from photographs: a tall, slender, richly ornamented cream-colored Spanish-style bell tower in three narrowing stages, topped with a small tiled dome, beside a large tiled dome in blue and gold, seen above eucalyptus trees and palms',
        'the California Tower in Balboa Park, made from photographs: the upper stages of the ornate cream stone tower with colored tile and a weathervane on top, and the large blue and yellow tiled dome beside it, late afternoon light, a tall palm'), kallor=W + 'California Tower, Panama–California Exposition', punkt=''),

 dict(id='organ', plats='The Spreckels Organ Pavilion', ratt=r'organ|spreckels',
  steg=[
   (10, 'The place we are looking for was dedicated on New Year\'s Eve in 1914. It was a gift from two brothers.', None),
   (8, 'The brothers were John and Adolph, sons of a man who had grown rich on sugar.', None),
   (6, 'There are more than 5,000 of them, all in one instrument. The longest is 32 feet, and the shortest is the size of a pencil.', None),
   (4, 'Every Sunday at two o\'clock there is a free concert in the open air, in Balboa Park.', None),
   (2, 'It is the home of the largest outdoor instrument of its kind, with pipes, keys and pedals, the kind you otherwise hear in church.', None)],
  fragor=[
   ('Which composer wrote the Toccata and Fugue in D minor, the piece that everyone knows from horror films?', 'Johann Sebastian Bach', r'\bbach\b', None),
   ('Mozart called it the king of instruments. How old was Mozart when he died: 25, 35 or 45?', '35', r'thirty.?five|\b35\b', None),
   ('Wordplay with a long jump: from the organ to the organs of the body. Which is the largest of them all?', 'The skin', r'\bskin', None)],
  bild=('the Spreckels Organ Pavilion in Balboa Park, painted from photographs: an ornate cream-white building with a high arched, vaulted stage opening, and long, low, curved colonnades reaching out on each side, rows of empty benches, trees behind',
        'the Spreckels Organ Pavilion in Balboa Park, made from photographs: the ornate cream-white arch with the tall golden organ pipes visible inside, curved colonnades on both sides, rows of long empty pale benches in front, blue sky'), kallor=W + 'Spreckels Organ Pavilion, Claus Spreckels', punkt=''),

 dict(id='zoo', plats='The San Diego Zoo', ratt=r'\bzoo',
  steg=[
   (10, 'The place we are looking for began in 1916, when a doctor heard a roar, and said that he would build one.', None),
   (8, 'It was among the first to do away with bars. In 1922 it opened an area for lions with no wire between them and the public.', None),
   (6, 'An orangutan named Ken Allen kept getting out of here in the 1980s. He was called the hairy Houdini.', None),
   (4, 'The first video ever put on YouTube was filmed here, in front of the elephants. In 2024 two giant pandas moved in.', None),
   (2, 'It is home to thousands of animals, in Balboa Park. Three letters, and the last two are the same.', None)],
  fragor=[
   ('The pandas are called Yun Chuan and Xin Bao. What do pandas eat almost all the time?', 'Bamboo', r'bamboo', None),
   ('What does the word orangutan mean in Malay: person of the forest, red hand or old man?', 'Person of the forest', r'forest|person', None),
   ('Wordplay with a long jump: from Houdini to his real first name, Erik. Which Viking named Erik gave Greenland its name?', 'Erik the Red', r'\bred\b', None)],
  bild=('the San Diego Zoo, painted from photographs: a giant panda sitting among green bamboo and big weathered logs in a leafy, sunlit enclosure',
        'the San Diego Zoo, made from photographs: small green and blue gondola cabins of the overhead cable ride passing above a deep canyon of eucalyptus, palms and thatched roofs, the ornate cream bell tower of Balboa Park far off'), kallor=W + 'San Diego Zoo, Ken Allen, Me at the zoo', punkt=''),

 dict(id='torrey', plats='Torrey Pines', ratt=r'torr?e?y',  aven=['Torrey Pines State Natural Reserve'],
  steg=[
   (10, 'The place we are looking for was first protected in 1899, when the city council set aside 364 acres.', None),
   (8, 'The newspaperwoman Ellen Browning Scripps bought more land here and gave it away. A lodge from 1923 is still standing.', None),
   (6, 'Something grows here that is the rarest of its kind in North America. Apart from this stretch of coast, it grows wild only on Santa Rosa Island.', None),
   (4, 'Trails run along sandstone cliffs, high above the beach. Next door is a golf course where Tiger Woods won the U.S. Open in 2008.', 'Trails run along sandstone cliffs, high above the beach. Next door is a golf course where Tiger Woods won the U S Open in two thousand eight.'),
   (2, 'It is named for its trees. The first word is the last name of a botanist called John, and the second is what drops cones and needles.', None)],
  fragor=[
   ('How many needles does this pine have in each bundle: one, two or five?', 'Five', r'\bfive\b|\b5\b', None),
   ('The biologist who found the polio vaccine built a famous institute next door. What was his name?', 'Jonas Salk', r'salk', None),
   ('Wordplay with a long jump: from pines to the pineapple, which has nothing to do with pines. On which hot dish do people argue about whether it belongs?', 'Pizza', r'pizza', None)],
  bild=('Torrey Pines, painted from photographs: a wind-shaped pine with an open, spreading crown on the edge of eroded orange and cream sandstone cliffs, coastal scrub, and the long beach and the Pacific far below',
        'Torrey Pines, made from photographs: layered golden sandstone bluffs with deep gullies falling steeply to a long, empty beach, a few dark pines on the rim, surf and haze'), kallor=W + 'Torrey Pines State Natural Reserve, Pinus torreyana, Salk Institute for Biological Studies', punkt=''),
]

if __name__ == '__main__':
    bygg.bygg(META, DELAR, sys.argv[1:])
