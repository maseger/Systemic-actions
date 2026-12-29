# The Seattle Trail: allt innehåll på ett ställe. Körs med: python3 assets/seattle-trail/innehall.py [tal.json]
# Skriver innehall.js, koden (ur scripts/trail/mall) och bild/LOGG.md. steg = (poäng, text på skärmen, egen uppläsningstext eller None).
# fragor = (fråga, facit, mönster, eget uppläst facit eller None). Siffror blir ord i uppläsningen av scripts/trail/bygg.py.
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts' / 'trail'))
import bygg

META = dict(slug='seattle-trail', stad='Seattle', tagline='Seattle, from Pioneer Square to Ballard',
            franTill='from the railroad station and the oldest streets to the lakes and the ship canal',
            blurb='a quiz journey through Seattle, from the railroad station and the oldest streets to the lakes and the ship canal', delningsbild='needle')
W = 'Wikipedia (read 2026-12-29): '

DELAR = [
 dict(id='station', plats='King Street Station', ratt=r'\bking\b',
  steg=[
   (10, 'The building we are looking for opened on May 10, 1906. In 2008 the city bought it for ten dollars.', None),
   (8, 'For more than forty years a false ceiling hid the carved plaster above the waiting room. It was all restored by 2013.', None),
   (6, 'Its tower is 242 feet tall, and was the highest point in the city when it was new. The model was a bell tower in Venice.', None),
   (4, 'The tower has four clocks. People come here with suitcases, and Amtrak runs from here to Portland, Chicago and Vancouver.', None),
   (2, 'Trains stop here. The first word of the name is a man with a crown, and the second is what cars drive on.', None)],
  fragor=[
   ('The architects also worked on the most famous railroad terminal in New York. What is it called?', 'Grand Central', r'grand central', None),
   ('The railroad man James J. Hill had this built. The train to Chicago carries his nickname. What is the train called?', 'The Empire Builder', r'empire', None),
   ('Wordplay with a long jump: from the street to the piece in chess. In which move does that piece go two squares, while a rook jumps over it?', 'Castling', r'castl', None)],
  bild=('King Street Station in Seattle, painted from photographs: a three-story station building of red brick with pale trim and a low green tiled roof, and a very tall, slender, square dark red-brick clock tower with a round white clock face on each side, a paler decorated stage above it and a steep, dark pyramid spire, soft overcast light',
        'the main waiting room of King Street Station in Seattle, made from photographs: a bright, high white hall with an ornate white plaster ceiling in deep square coffers with large round rosettes, white pillars with a balcony between them, tall windows, a pale terrazzo floor with dark borders and a few long varnished oak benches, empty'), kallor=W + 'King Street Station', punkt=''),

 dict(id='pioneer', plats='Pioneer Square', ratt=r'pioneer',
  steg=[
   (10, 'In 1899 a group of respected citizens stole a totem pole from a Tlingit village in Alaska, and put it up here.', None),
   (8, 'A pergola of iron and glass was built here in 1909. In January 2001 a truck knocked it to pieces, and it was put back together.', None),
   (6, 'Everything here burned on June 6, 1889. When the streets were rebuilt they were raised, and old shop fronts ended up below ground.', None),
   (4, 'Today you can take a tour of that underground. This is the oldest part of downtown, with brick buildings from the 1890s.', None),
   (2, 'The first word is someone who settles before all others. The second is a shape with four equal sides.', None)],
  fragor=[
   ('The fire began in a woodworking shop, when something sticky boiled over. What was it?', 'Glue', r'\bglue', None),
   ('A small national park museum here is about a gold rush that began in 1897. Where were the prospectors going?', 'The Klondike', r'klondike|yukon', None),
   ('Wordplay with a long jump: a space probe with the same first name was launched in 1972. Which planet, the largest of all, was it the first to fly past?', 'Jupiter', r'jupiter', None)],
  bild=('Pioneer Square in Seattle, painted from photographs: a long, ornate Victorian pergola of dark cast iron with a glass roof and slender decorated columns with round lamps, on a small triangular cobbled plaza under big plane trees, behind it a six-story red-brick Romanesque building with arched windows and grey, round metal bay columns up the front',
        'Pioneer Square in Seattle, made from photographs: the Pioneer Building, a six-story orange-red brick Romanesque building with large arched windows, a grey stone base and tall, rounded grey-green metal bay windows at the corner and the middle, bare plane trees in front, clear morning light; no lettering'), kallor=W + 'Pioneer Square, Seattle; Great Seattle Fire; Pioneer 10', punkt=''),

 dict(id='smith', plats='Smith Tower', ratt=r'smith',
  steg=[
   (10, 'The building we are looking for opened on July 4, 1914. More than 4,000 people rode up to the 35th floor on the first day.', None),
   (8, 'The man behind it came from Syracuse, New York. He died in 1910, before the work began, and his son saw it through.', None),
   (6, 'High up there was a carved chair. An unmarried person who sat in it would be married within a year, people said. It worked for the daughter of the family.', None),
   (4, 'It is white, with a pyramid on top. Nothing on the West Coast was taller until something was built for the World\'s Fair in 1962.', None),
   (2, 'The first word is the most common last name in the country. The second is what Rapunzel was locked up in.', None)],
  fragor=[
   ('The family made its fortune on a machine for the office, and the name later sat beside Corona. What kind of machine?', 'The typewriter', r'typ(e|ing)', None),
   ('In 1976 the building was bought by Ivar Haglund, who ran seafood restaurants. Which thick soup are they known for?', 'Clam chowder', r'chowder', None),
   ('Wordplay with a long jump: from a smith to horseshoes, and on to horseshoe crabs. What color is their blood?', 'Blue', r'\bblue\b', None)],
  bild=('Smith Tower in Seattle, painted from photographs: a white terra-cotta skyscraper from 1914 with a broad block at the bottom, a slender square tower rising from it, and a steep white pyramid roof with small windows and a glass ball on top, seen above lower brick buildings under a pale grey sky',
        'Smith Tower in Seattle, made from photographs: the slender white upper tower and steep pyramid top seen from below across the rooftops of old brick buildings, blue sky with thin clouds'), kallor=W + 'Smith Tower, Ivar Haglund, Horseshoe crab', punkt=''),

 dict(id='market', plats='Pike Place Market', ratt=r'\bpike\b|market', aven=['Pike Place', 'Pike Market'],
  steg=[
   (10, 'The place we are looking for opened on August 17, 1907, so that people could buy straight from the farmers.', None),
   (8, 'It was about to be torn down, but on November 2, 1971, the voters decided to save it.', None),
   (6, 'A pig named Rachel has stood here since 1986. She weighs 550 pounds, is made of bronze, and collects coins.', None),
   (4, 'Here the salmon fly: the people behind the counter throw them to each other. A well-known coffee chain has had a shop across the street since 1977.', None),
   (2, 'The first word is a long fish with sharp teeth. The last is where you go to buy vegetables from a stall.', None)],
  fragor=[
   ('In an alley below there is a brick wall that visitors have covered with something they had in their mouths. What?', 'Chewing gum', r'\bgum\b', None),
   ('The logo of the coffee chain shows a creature from the sea with two tails. What is she?', 'A siren, or mermaid', r'siren|mermaid', None),
   ('Wordplay with a long jump: from the fish to the dive with straight legs that has the same name. What is the dive called when you pull your knees up to your chest?', 'A tuck', r'\btuck', None)],
  bild=('Pike Place Market in Seattle, painted from photographs: the long, low market arcade with green-painted posts and a sloping roof along a brick-paved street, stalls overflowing with flowers, fruit and vegetables under rows of hanging lamps, a glimpse of blue Elliott Bay at the end; no signs, no lettering, no statue',
        'Pike Place Market in Seattle, made from photographs: inside the covered arcade, a long stall heaped with cut flowers and another with vegetables, warm light bulbs in rows under a low ceiling with green beams, tiled floor; no signs, no lettering'), kallor=W + 'Pike Place Market, Gum Wall', punkt=''),

 dict(id='needle', plats='The Space Needle', ratt=r'needle',
  steg=[
   (10, 'It began as a sketch of a balloon tied to the ground. The man with the pen was Edward Carlson, who ran hotels.', None),
   (8, 'It took 467 truckloads of concrete to fill the hole for the foundation, and it was done in a single day.', None),
   (6, 'The first colors were called Orbital Olive, Astronaut White, Re-entry Red and Galaxy Gold.', None),
   (4, 'It is 605 feet tall, and was built in about a year for the World\'s Fair in 1962. At the top is a glass floor that turns.', None),
   (2, 'It looks like a flying saucer on legs. The first word is where the planets are, and the second is what you thread to sew.', None)],
  fragor=[
   ('Which singer came to the fair in 1962 to make a movie about it?', 'Elvis Presley', r'elvis|presley', None),
   ('Which radio psychiatrist on TV, played by Kelsey Grammer, had a view of it from his apartment?', 'Frasier Crane', r'fra[sz]ier|crane', None),
   ('Wordplay with a long jump: it is hard to find in a haystack. Which French painter made a famous series of haystacks?', 'Claude Monet', r'\bmonet\b', None)],
  bild=('the Space Needle in Seattle, painted from photographs: the tall white tower with three slender legs that curve inward to a narrow waist and out again, carrying a flat, saucer-shaped top with a pointed spire, rising above green trees, the downtown skyline and faint snowy Mount Rainier behind',
        'the Space Needle in Seattle, made from photographs: seen from the ground looking up along the white curved steel legs to the round saucer top and spire, blue sky with a few clouds, treetops at the lower edge'), kallor=W + 'Space Needle, It Happened at the World\'s Fair, Haystacks (Monet series)', punkt=''),

 dict(id='conservatory', plats='Volunteer Park Conservatory', ratt=r'volunteer|conservatory',
  steg=[
   (10, 'The building we are looking for was finished in 1912. The design and the frame were bought from a company in New York.', None),
   (8, 'It has 3,426 panes of glass, in a frame of wood and iron.', None),
   (6, 'In July 2008 crowds came here to see and smell Waldo, a flower that stinks like a dead animal.', None),
   (4, 'It has five rooms, for palms, ferns, cacti and more, and stands in a park on Capitol Hill. The Crystal Palace in London was the model.', None),
   (2, 'It is a greenhouse. The park has the same name as a person who works for free, because they want to.', None)],
  fragor=[
   ('Next to the park is a cemetery with the grave of a movie star who was a master of martial arts. Who is he?', 'Bruce Lee', r'\blee\b', None),
   ('The park was laid out by the Olmsted Brothers. Which huge park in Manhattan did their father help create?', 'Central Park', r'central', None),
   ('Wordplay with a long jump: this kind of room is also on the board in the game of Clue. Which colonel is one of the suspects?', 'Colonel Mustard', r'mustard', None)],
  bild=('Volunteer Park Conservatory in Seattle, painted from photographs: a white Victorian greenhouse of wood, iron and glass with a tall, rounded, barrel-shaped central palm house, an arched fan window above the entrance and lower glass wings on both sides, lawn and flower beds in front',
        'inside Volunteer Park Conservatory in Seattle, made from photographs: the palm house with tall palms and large tropical leaves under a white arched frame of glass panes, a narrow path, soft daylight'), kallor=W + 'Volunteer Park Conservatory, Lake View Cemetery', punkt=''),

 dict(id='fremont', plats='The Fremont Bridge', ratt=r'fremont|\bbridge',
  steg=[
   (10, 'We are looking for something that opened on June 15, 1917. The first to use it were the last streetcars of the night.', None),
   (8, 'It opens about 35 times a day. Nothing else of its kind in the country opens so often.', None),
   (6, 'That is because it is so low. There is only 30 feet of clear height underneath, so every tall mast stops the traffic.', None),
   (4, 'It is blue and orange, after a vote at a street fair in 1985. It crosses the ship canal.', None),
   (2, 'It takes you over the water, to a neighborhood that calls itself the Center of the Universe. The name of the neighborhood begins almost like freedom.', None)],
  fragor=[
   ('Nearby, a giant troll of concrete sits under a road with a real car in its hand. What kind of car?', 'A Volkswagen Beetle', r'beetle|volkswagen|\bvw\b|\bbug\b', None),
   ('A window in one of the towers has a neon Rapunzel. Which German brothers wrote down the fairy tale?', 'The Brothers Grimm', r'grimm?\b', None),
   ('Wordplay with a long jump: from free to free solo. Which rock wall in Yosemite did Alex Honnold climb without a rope in 2017?', 'El Capitan', r'capitan', None)],
  bild=('the Fremont Bridge in Seattle, painted from photographs: a low steel double-leaf drawbridge painted bright blue, with small, square, blue control towers with orange eaves at the corners, its two halves raised for a sailing boat on the narrow, tree-lined canal; empty windows, no lettering',
        'the Fremont Bridge in Seattle, made from photographs: seen from above along the straight ship canal, the bright blue steel bridge low over dark water with small blue and orange towers, a white motorboat passing, trees on the banks and houses on the hill; no lettering'), kallor=W + 'Fremont Bridge (Seattle), Fremont Troll', punkt=''),

 dict(id='gasworks', plats='Gas Works Park', ratt=r'\bgas',
  steg=[
   (10, 'Something was made here from 1906 to 1956. Six years later the city bought the land for $1.34 million.', None),
   (8, 'The ground was poisoned. To help it recover, sewage sludge and sawdust were worked into the soil.', None),
   (6, 'On top of a hill made of rubble there is a sundial. You stand on it yourself, and your own shadow shows the time.', None),
   (4, 'The landscape architect Richard Haag let the rusty towers stand. It opened in 1975, on the north shore of Lake Union.', None),
   (2, 'People fly kites here, and have picnics. The first word of the name is what most cars run on.', None)],
  fragor=[
   ('10 Things I Hate About You was partly filmed here. Which play by Shakespeare is the story taken from?', 'The Taming of the Shrew', r'shrew', None),
   ('On the same lake lies the houseboat from Sleepless in Seattle. Who played the father who lived there?', 'Tom Hanks', r'hanks', None),
   ('Wordplay with a long jump: from this substance to the noble ones. Which of them has the same name as the planet where Superman was born?', 'Krypton', r'krypton', None)],
  bild=('Gas Works Park in Seattle, painted from photographs: a cluster of rust-brown cylindrical industrial towers with pipes, ladders and round catwalks, partly overgrown with ivy, standing on a green lawn beside Lake Union, small sailing boats and the city skyline across the water',
        'Gas Works Park in Seattle, made from photographs: a round grassy hill with a path winding to the top, the rusty towers of the old plant to one side, Lake Union and the downtown skyline behind, late sun'), kallor=W + 'Gas Works Park, 10 Things I Hate About You, Sleepless in Seattle', punkt=''),

 dict(id='suzzallo', plats='Suzzallo Library', ratt=r'su[sz]+all?o|library',
  steg=[
   (10, 'The first part of the building we are looking for was finished in 1926. The same year, the man behind it stepped down.', None),
   (8, 'Moses, Plato, Shakespeare, Newton and Darwin look out from the front, in terra cotta.', None),
   (6, 'Inside is a room that is 250 feet long and 65 feet high, with tall windows and a painted ceiling of timber. Here you whisper.', None),
   (4, 'It belongs to the University of Washington, and looks like a Gothic cathedral. Many visitors think of Hogwarts.', None),
   (2, 'It is a house full of books. The man it is named for was called Henry, and his last name has two z\'s and two l\'s.', 'It is a house full of books. The man it is named for was called Henry, and his last name has a double z and a double l.')],
  fragor=[
   ('The big plaza outside is paved with brick, and is called Red Square. In which city is the world\'s most famous Red Square?', 'Moscow', r'moscow', None),
   ('The teams of the university are named for a dog that pulls sleds. Which dog?', 'The husky', r'husk(y|ies)', None),
   ('Wordplay with a long jump: from library to Libra. What does that sign of the zodiac look like?', 'A pair of scales', r'scale|balance', None)],
  bild=('Suzzallo Library at the University of Washington in Seattle, painted from photographs: a long, grand Collegiate Gothic facade of pinkish brick and cream stone with a row of very tall, narrow windows between buttresses with small pinnacles, a green slate roof and three deep pointed-arch entrances, seen across a wide red-brick plaza with dark conifers at the sides; no statues',
        'the Graduate Reading Room of Suzzallo Library in Seattle, made from photographs: a very long, high Gothic hall of pale stone with tall, pointed leaded windows on both sides and at the far end, a ribbed dark timber vault, rows of hanging brass lanterns, and long rows of honey-colored oak tables and chairs between low oak bookcases, empty'), kallor=W + 'Suzzallo Library, Red Square (University of Washington)', punkt=''),

 dict(id='locks', plats='The Ballard Locks', ratt=r'ballard|\blocks?\b|chittenden', aven=['Hiram M. Chittenden Locks'],
  steg=[
   (10, 'The first ship passed through the place we are looking for on August 3, 1916.', None),
   (8, 'When it was built, the water in Lake Washington sank by almost nine feet.', None),
   (6, 'There is a ladder here with 21 steps, for salmon on their way home. You can watch them through a window.', None),
   (4, 'Boats are raised or lowered up to 26 feet, between Puget Sound and the lakes. A botanical garden lies beside it.', None),
   (2, 'The second word is what you open with a key, but more than one. The first is the old Scandinavian neighborhood, and begins like something you throw.', None)],
  fragor=[
   ('Every year on May 17 there is a parade through the neighborhood. Which country is it celebrating?', 'Norway', r'norw', None),
   ('One of the fish that climb the ladder is the sockeye. What color does its body turn before it spawns?', 'Red', r'\bred\b', None),
   ('Wordplay with a long jump: from the name of the place to Goldilocks. What did she eat in the house of the three bears?', 'Porridge', r'porridge|oatmeal', None)],
  bild=('the Ballard Locks in Seattle, painted from a few photographs: a long concrete lock chamber with massive closed steel gates, a few small fishing and pleasure boats waiting inside, narrow walkways with railings, a small pale concrete control building, green lawns and trees beside the water',
        'the Ballard Locks in Seattle, made from a few photographs: the small lock seen along its length, steel gates half open, a white motorboat between the concrete walls, spillway dam and a railroad drawbridge farther off, overcast light; no lettering'), kallor=W + 'Ballard Locks, Sockeye salmon', punkt=''),
]

if __name__ == '__main__':
    bygg.bygg(META, DELAR, sys.argv[1:])
