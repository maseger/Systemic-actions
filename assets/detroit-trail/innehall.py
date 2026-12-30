# The Detroit Trail: allt innehåll på ett ställe. Körs med: python3 assets/detroit-trail/innehall.py [tal.json]
# Skriver innehall.js, koden (ur scripts/trail/mall) och bild/LOGG.md. steg = (poäng, text på skärmen, egen uppläsningstext eller None).
# fragor = (fråga, facit, mönster, eget uppläst facit eller None). Siffror blir ord i uppläsningen av scripts/trail/bygg.py.
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts' / 'trail'))
import bygg

META = dict(slug='detroit-trail', stad='Detroit', tagline='Detroit, from Belle Isle to the Ambassador Bridge',
            franTill='from Belle Isle and Eastern Market to Corktown and the bridge to Canada',
            blurb='a quiz journey through Detroit, from Belle Isle and Eastern Market to Corktown and the bridge to Canada', delningsbild='guardian', version=4)
W = 'Wikipedia (read 2026-12-26): '

DELAR = [
 dict(id='belleisle', plats='Belle Isle', ratt=r'belle ?isle',
  steg=[
   (10, 'The place we are looking for covers 982 acres. Its landscape was sketched in the 1880s by Frederick Law Olmsted, though only parts of his plan were carried out.', None),
   (8, 'Two buildings by the architect Albert Kahn opened here in 1904: a glass conservatory and an aquarium.', None),
   (6, 'A white marble fountain by Cass Gilbert was completed here in 1925.', None),
   (4, 'You reach it over the MacArthur Bridge. Since 2014 it has been run as a Michigan state park, in the middle of the river between two countries.', None),
   (2, 'It is an island, and its French name means beautiful island.', None)],
  fragor=[
   ('Frederick Law Olmsted is best known for a park in Manhattan. Which one?', 'Central Park', r'central park', None),
   ('The Detroit River runs from Lake St. Clair to one of the Great Lakes. Which?', 'Lake Erie', r'erie', None),
   ("Wordplay with a long jump: Belle is also the heroine of Beauty and the Beast. In Disney's film, what kind of object is the servant Lumière?", 'A candlestick', r'candle', None)],
  fragetal=[None, 'The Detroit River runs from Lake Saint Clair to one of the Great Lakes. Which?', None],
  bild=("the Anna Scripps Whitcomb Conservatory on Belle Isle, painted from photographs: a large ribbed glass dome crowned by a small glazed lantern with a spire, long low glasshouse wings on both sides, a clipped hedge and tall pink and purple lupins in front, flat parkland, evening light",
        'a large white marble fountain with tiers of basins on a park lawn at the tip of an island, a city skyline across the water'),
  kallor=W + 'Belle Isle Park', punkt=''),

 dict(id='easternmarket', plats='Eastern Market', ratt=r'eastern market',
  steg=[
   (10, "The place we are looking for has been at its present site since 1891, when the city moved its farmers' trade away from Cadillac Square.", None),
   (8, 'It is counted as the largest historic public market district in the United States, and covers 43 acres.', None),
   (6, 'Its halls are called sheds, and they are numbered. Shed 2 is from 1898.', None),
   (4, 'On a summer Saturday thirty to forty thousand people come here for produce, meat and flowers, and one day each May belongs entirely to the flowers.', None),
   (2, 'Two words: the direction where the sun rises, ending in e-r-n, and a place to buy and sell.', None)],
  fragor=[
   ('Cadillac Square is named for the Frenchman who founded Detroit. In which year?', '1701', r'1701', None),
   ('Detroit-style pizza is baked in pans once used in car factories. What shape is it?', 'Rectangular', r'rectang|square|oblong', None),
   ("Wordplay with a long jump: from Eastern to the Orient Express. Who is Agatha Christie's detective on that train?", 'Hercule Poirot', r'poirot', None)],
  bild=('long brick and steel market halls with open arched doorways, stalls of vegetables and flowers under the eaves, early morning',
        'the inside of an old open market shed with steel roof trusses, wooden crates of vegetables and buckets of cut flowers'),
  kallor=W + 'Eastern Market, Detroit', punkt=''),

 dict(id='guardian', plats='The Guardian Building', ratt=r'guardian',
  steg=[
   (10, 'The skyscraper we are looking for was completed in 1929 for a trust company, and was designed by Wirt Rowland.', None),
   (8, 'The architect had a brick in a colour of its own made for it, and used tile from Pewabic and Rookwood on the outside and in the lobby.', None),
   (6, 'With its vaulted, brightly tiled banking hall it earned the nickname the Cathedral of Finance.', None),
   (4, 'It has 43 stories counting the spire, in an Art Deco with Mayan touches, in the Financial District downtown.', None),
   (2, 'It shares its name with a British newspaper, and with someone who watches over you.', None)],
  fragor=[
   ('Pewabic Pottery is named for a copper mine. In which of the two peninsulas of Michigan?', 'The Upper Peninsula', r'upper|\bup\b', None),
   ('The newspaper The Guardian was founded in 1821 in which English city?', 'Manchester', r'manchester', None),
   ('Wordplay with a long jump: from Guardian to Guardians of the Galaxy. Which member of that gang is a talking raccoon?', 'Rocket', r'rocket', None)],
  bild=('a tall orange-brick Art Deco skyscraper with bands of coloured tile and a stepped top among downtown towers',
        'a vaulted Art Deco bank lobby with a ceiling of bright geometric tile in orange, blue and gold, marble walls'),
  kallor=W + 'Guardian Building', punkt=''),

 dict(id='dia', plats='The Detroit Institute of Arts', ratt=r'institute of arts?|\bdia\b|art institute|art museum', aven=['DIA'],
  steg=[
   (10, 'The museum we are looking for bought a self-portrait by Vincent van Gogh in 1922, the first Van Gogh to enter an American museum.', None),
   (8, 'Its building by the architect Paul Cret opened in October 1927 on Woodward Avenue.', None),
   (6, 'In 1932 Edsel Ford commissioned a Mexican painter to cover the walls of its garden court with frescoes of workers and machines.', None),
   (4, 'When the city went bankrupt in 2013, a deal known as the grand bargain kept the collection from being sold.', None),
   (2, 'It is known by three letters: D, I, A. The middle one stands for Institute.', None)],
  fragor=[
   ('Who painted the Detroit Industry murals?', 'Diego Rivera', r'rivera', None),
   ('The muralist came to Detroit with his wife, herself a painter. Who was she?', 'Frida Kahlo', r'kahlo|frida', None),
   ('Wordplay with a long jump: read the letters D, I, A as a Spanish word. What does it mean?', 'Day', r'\bday\b', None)],
  bild=("the Detroit Institute of Arts on Woodward Avenue, painted from photographs: a flat-roofed Beaux-Arts building entirely of white marble, a tall central block with three large arched bronze-and-glass doors and a plain attic, lower marble wings, very wide shallow steps, a flagpole on each side",
        'a skylit museum courtyard with pale stone walls, arched doorways and a tiled floor, seen from the entrance, soft light'),
  kallor=W + 'Detroit Institute of Arts', punkt=''),

 dict(id='piquette', plats='The Ford Piquette Avenue Plant', ratt=r'piquette', aven=['Piquette Plant'],
  steg=[
   (10, 'The brick building we are looking for went up in 1904: three stories with wooden floors, built like a New England textile mill.', None),
   (8, 'A young company assembled its models B, C, F, K, N, R and S here.', None),
   (6, 'On September 27, 1908 the first production example of a new model was completed here, the car that would put the world on wheels.', None),
   (4, 'The company left for Highland Park in 1910, and Studebaker took over. Today it is a museum: the oldest purpose-built car factory open to the public.', None),
   (2, 'The company was Henry Ford\'s. The plant is named for its avenue, which begins with P and sounds like a French card game.', None)],
  fragor=[
   ('Which car model was first built in this plant in 1908?', 'The Model T', r'model t|\bt\b|tin lizzie', None),
   ('Henry Ford is said to have offered that car in any colour, so long as it was … which?', 'Black', r'black', None),
   ('Wordplay with a long jump: from Ford to Harrison Ford. Which archaeologist with a whip did he play?', 'Indiana Jones', r'indiana|jones', None)],
  fragetal=[None, 'Henry Ford is said to have offered that car in any colour, so long as it was which?', None],
  bild=('a long three-story red brick factory from 1904 with rows of tall windows and a wooden water tank on the roof, an empty street',
        'the interior of an early 1900s car factory floor with worn wooden boards, brick walls and tall windows, wooden workbenches'),
  kallor=W + 'Ford Piquette Avenue Plant', punkt=''),

 dict(id='fisher', plats='The Fisher Building', ratt=r'fisher',
  steg=[
   (10, 'The building we are looking for was completed in 1928, paid for by brothers who had sold their car-body company to General Motors.', None),
   (8, "The architect was Albert Kahn, and the thirty-story tower has been called the city's largest art object.", None),
   (6, 'Its hipped roof was once covered in gold leaf. During the Second World War the gold was hidden under asphalt, for fear of bombers.', None),
   (4, 'Today the roof tiles are green, and lit to look golden at night. Inside is a theater. The address is West Grand Boulevard, in New Center.', None),
   (2, 'The brothers shared a surname: an old word for someone who catches fish.', None)],
  fragor=[
   ('The emblem Body by Fisher, fixed to millions of General Motors cars, showed an old-fashioned vehicle. What kind?', 'A coach (a Napoleonic carriage)', r'coach|carriage', 'A coach. A Napoleonic carriage'),
   ('In which country was the architect Albert Kahn born?', 'Germany', r'german|prussia', None),
   ('Wordplay with a long jump: from Fisher to Bobby Fischer. In which capital did he become world chess champion in 1972?', 'Reykjavik', r'reykjav', None)],
  bild=('a 1920s limestone Art Deco skyscraper with a steep green hipped roof glowing gold at dusk, on a wide boulevard',
        'a grand 1920s arcade lobby with a barrel-vaulted painted ceiling, marble walls and brass lamps'),
  kallor=W + 'Fisher Building', punkt=''),

 dict(id='motown', plats='Hitsville U.S.A.', platstal='Hitsville U S A', ratt=r'hitsville|motown', aven=['Motown Museum'],
  steg=[
   (10, "The house we are looking for was a photographer's studio until a young songwriter bought it in 1959.", None),
   (8, 'He lived upstairs. The room at the back became a recording studio, known as Studio A.', None),
   (6, 'The Supremes, the Temptations, Marvin Gaye and a boy called Little Stevie Wonder all recorded here.', None),
   (4, 'The record company left for Los Angeles in 1972. Since 1985 the house on West Grand Boulevard has been a museum.', None),
   (2, 'A sign across the front promises hits. The record label took its name from Motor Town.', None)],
  fragor=[
   ('Who founded the Motown record company?', 'Berry Gordy', r'gordy', None),
   ('Which Motown group began as five brothers from Gary, Indiana?', 'The Jackson 5', r'jackson', 'The Jackson Five'),
   ('Wordplay with a long jump: from hits to baseball. What do you call a hit that lets the batter run around all the bases?', 'A home run', r'home ?run|homer', None)],
  bild=('a modest white two-story house with blue trim and a porch on a boulevard, a blank sign across the front, a neighbouring house',
        'a small 1960s recording studio room with a grand piano, a drum kit, microphone stands and worn wooden floor'),
  kallor=W + 'Hitsville U.S.A.', punkt=''),

 dict(id='station', plats='Michigan Central Station', ratt=r'michigan central|central station|central depot',
  steg=[
   (10, 'The building we are looking for was dedicated in January 1914, and was designed by the architects of Grand Central Terminal in New York.', None),
   (8, 'Behind its vaulted waiting room rises a tall office tower.', None),
   (6, 'The last train left on January 6, 1988. For thirty years the empty shell was the best-known ruin in the city.', None),
   (4, 'In 2018 the Ford Motor Company bought it for $90 million, and in June 2024 it reopened, in Corktown.', None),
   (2, 'Three words: the state, then the middle, then the place where trains stop.', None)],
  fragor=[
   ('Corktown is named for a county in which country?', 'Ireland', r'ireland|irish|eire', None),
   ('Which national passenger railroad ran the last trains from the station?', 'Amtrak', r'amtrak', None),
   ('Wordplay with a long jump: from Central to Central Perk. In which television series is that the café?', 'Friends', r'friends', None)],
  bild=("Michigan Central Station from Roosevelt Park, painted from photographs: a low wide Beaux-Arts entrance hall of pale stone with three very large arched windows, and towering behind it a massive eighteen-storey office block of buff brick with regular rows of windows and a columned top, lawns and young trees in front",
        'a vast restored station waiting room with a vaulted tile ceiling, marble columns and tall arched windows, empty'),
  kallor=W + 'Michigan Central Station', punkt=''),

 dict(id='steanne', plats='Ste. Anne de Detroit', platstal='Sainte Anne de Detroit', ratt=r'anne', aven=['Sainte Anne', 'St. Anne'],
  steg=[
   (10, 'The parish we are looking for was founded on July 26, 1701, by the French colonists who had just come ashore.', None),
   (8, 'It is the second-oldest continuously operating Roman Catholic parish in the United States, and has occupied eight different buildings.', None),
   (6, 'The present one, a brick Gothic Revival church, was built in 1886 and 1887.', None),
   (4, 'In a side chapel rests the priest Gabriel Richard, who helped start the University of Michigan. In 2020 the pope made the church a minor basilica. It stands close to the bridge to Canada.', None),
   (2, 'It is named, in French, for the mother of the Virgin Mary, followed by de Detroit.', None)],
  fragor=[
   ('Who led the French colonists that founded Detroit?', 'Antoine de la Mothe Cadillac', r'cadillac', None),
   ('What does the French word détroit mean?', 'Strait', r'strait|narrow', None),
   ('Wordplay with a long jump: from Anne to Anne of Green Gables. On which Canadian island does that story take place?', 'Prince Edward Island', r'prince edward|\bpei\b', None)],
  bild=('a red brick Gothic Revival church with two tall spires and a rose window, flying buttresses, a quiet street with trees',
        'the nave of a 19th century Gothic Revival church with ribbed vaults, tall stained glass windows casting coloured light, wooden pews'),
  kallor=W + 'Basilica of Sainte Anne de Détroit', punkt=''),

 dict(id='ambassador', plats='The Ambassador Bridge', ratt=r'ambassador',
  steg=[
   (10, 'When the structure we are looking for opened on November 15, 1929, its central span of 1,850 feet was the longest of its kind in the world.', None),
   (8, 'It kept the record for only two years, until the George Washington Bridge opened in New York.', None),
   (6, 'Unusually for a border crossing it is privately owned, for decades by the trucking magnate Matty Moroun and now by his son.', None),
   (4, 'About a quarter of the goods traded between the United States and Canada cross it. In 2026 it got a publicly owned rival downriver, named for a hockey player.', None),
   (2, "It carries the title of a country's highest diplomat abroad. Add what you cross a river on.", None)],
  fragor=[
   ('Which Canadian city lies at the other end?', 'Windsor', r'windsor', None),
   ('Which hockey player, known as Mr. Hockey, gave his name to the new crossing?', 'Gordie Howe', r'howe', None),
   ('Wordplay with a long jump: The Ambassadors is a painting from 1533 with a stretched skull across the floor. Who painted it?', 'Hans Holbein', r'holbein', None)],
  fragetal=[None, 'Which hockey player, known as Mister Hockey, gave his name to the new crossing?', None],
  bild=('a long steel suspension bridge with two tall towers over a wide river, trucks crossing, evening sky',
        'a steel suspension bridge seen from the riverbank below, cables and towers against clouds, a wide grey river'),
  kallor=W + 'Ambassador Bridge', punkt=''),
]

if __name__ == '__main__':
    bygg.bygg(META, DELAR, sys.argv[1:])
