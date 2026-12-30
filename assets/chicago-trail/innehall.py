# The Chicago Trail: allt innehåll på ett ställe. Körs med: python3 assets/chicago-trail/innehall.py [tal.json]
# Skriver innehall.js, koden (ur scripts/trail/mall) och bild/LOGG.md. steg = (poäng, text på skärmen, egen uppläsningstext eller None).
# fragor = (fråga, facit, mönster, eget uppläst facit eller None). Siffror blir ord i uppläsningen av scripts/trail/bygg.py.
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts' / 'trail'))
import bygg

META = dict(slug='chicago-trail', stad='Chicago', tagline='Chicago, from the river to Pullman',
            franTill='from the river and the Loop to the stockyards and Pullman',
            blurb='a quiz journey through Chicago, from the river and the Loop to the stockyards and Pullman', delningsbild='watertower', version=4)
W = 'Wikipedia (read 2026-12-26): '

DELAR = [
 dict(id='river', plats='The Chicago River', ratt=r'river', aven=['Chicago River'],
  steg=[
   (10, 'We are looking for a waterway whose three arms meet in the shape of a Y. That Y has become a civic emblem, found on bridges and buildings all over the city.', None),
   (8, 'By 1900 engineers had done something that sounds impossible: they turned it around, so that it runs away from the lake it once emptied into.', None),
   (6, 'Thirty-eight movable bridges cross it today, and tour boats pass beneath them while guides point out the architecture.', None),
   (4, 'Every March, on the day of an Irish saint, it is dyed bright green.', None),
   (2, 'It carries the name of the city itself. Add the word for a large natural stream.', None)],
  fragor=[
   ('Into which of the Great Lakes did the river originally flow?', 'Lake Michigan', r'michigan', None),
   ('The name Chicago comes from a Native American word for a plant that grew thick along the banks. What kind of plant?', 'A wild onion (wild leek, ramps)', r'onion|leek|ramp|garlic', 'A wild onion, also called wild leek or ramps'),
   ('Wordplay with a long jump: the river was turned around. Turn the word "flow" around and you get an animal. Which one?', 'A wolf', r'wol(f|ves)', None)],
  bild=('the main stem of the Chicago River looking toward the Michigan Avenue bridge, painted from photographs: the white terracotta Wrigley Building with its slender clock tower on the left bank, a dark rectangular slab tower beside it, the corner of a 1920s limestone building on the right, a low dark double-deck bascule bridge closed across the river, white tour boats along the left quay',
        'the main stem of the Chicago River seen from the embankment railing, made from photographs: deep green water, a low rust-red steel bascule bridge entering from the left, a small pale limestone bridge house on the far bank, office towers of dark glass and pale stone'),
  vyer={10: 'the wooded North Branch of the Chicago River in a forest preserve, painted from photographs: a slow narrow river between low muddy banks, flooded silver maples and cottonwoods, duckweed, spring light', 8: 'the Chicago Harbor Lock where the river meets Lake Michigan, painted from photographs: low grey steel gates standing open on both sides at sunset, a small control house on the right, the downtown skyline behind', 6: 'the Kinzie Street bridges on the North Branch, painted from photographs: the black steel railroad bascule bridge standing permanently raised behind the low dark red truss road bridge, wooden pile clusters, a broad pinkish brick warehouse, glass towers', 4: 'the main stem of the Chicago River dyed bright green in March, painted from photographs: vivid green water between low stone embankments, a stone bridge house at the left edge, tall skyscrapers on both banks'},
  referens="North Branch Chicago River Flood Plain 2020-05-21; Chicago Harbor Lock from tourist boat; Kinzie Street bridge 20100731; Green Chicago River on Saint Patricks Day 2009; Chicago River toward Michigan Avenue at blue hour; Chicago River and Wrigley Building - 03; Chicago River dyed green for St. Patrick's Day",
  kallor=W + 'Chicago River', punkt='the confluence at Wolf Point'),

 dict(id='watertower', plats='The Chicago Water Tower', ratt=r'water ?tower', aven=['Water Tower'],
  steg=[
   (10, 'The structure we are looking for was designed in 1869 by William W. Boyington, in yellowing limestone from nearby Lemont.', None),
   (8, 'Its job was to hide a tall standpipe, which evened out the pressure from the pumping station across the street.', None),
   (6, 'Oscar Wilde, visiting in 1882, called it a castellated monstrosity with pepper boxes stuck all over it.', None),
   (4, 'When the Great Fire swept through, it was the only public building in the burned district left standing. Today it holds a small gallery on North Michigan Avenue.', None),
   (2, 'Two words after the city: what comes out of the tap, and what Rapunzel was locked in.', None)],
  fragor=[
   ('In which year did the Great Chicago Fire break out?', '1871', r'1871', None),
   ('According to legend, the fire began when a cow kicked over a lantern. Whose cow was it?', "Mrs. O'Leary's", r'o ?leary', "Missis O'Leary's"),
   ('Wordplay with a long jump: swap the tower for a gate and you get a political scandal. Which president resigned because of it?', 'Richard Nixon', r'nixon', None)],
  bild=('the Chicago Water Tower on Michigan Avenue, painted from photographs: one tall slender octagonal tower of rough yellow Joliet limestone rising from a small castle-like base with corner turrets and battlements, narrowing in stages to a small copper cupola, far taller skyscrapers close behind, trees at its foot',
        'the Chicago Water Tower at night, made from photographs: the slender octagonal limestone tower rising from its small castle-like base, lit from below in warm light, dark skyscrapers close behind, a tree with autumn leaves'),
  referens='Chicago Water Tower by night',
  kallor=W + 'Chicago Water Tower', punkt=''),

 dict(id='stpatricks', plats="Old St. Patrick's Church", platstal="Old Saint Patrick's Church", ratt=r'patrick|st pats', aven=['Old St Pats'],
  steg=[
   (10, 'The parish we are looking for was founded on Easter Sunday 1846 by Irish immigrants.', None),
   (8, 'Its brick building from the 1850s is the oldest standing church building in the city, and it came through the Great Fire unharmed.', None),
   (6, 'Two unlike spires were added in 1885. They are said to stand for the Eastern Church and the Western Church.', None),
   (4, "Between 1912 and 1922 the artist Thomas O'Shaughnessy redecorated the interior in Celtic patterns, partly modeled on the Book of Kells. You find it on West Adams Street, just west of the Loop.", None),
   (2, "It is named for Ireland's patron saint, and Chicagoans put the word Old in front.", None)],
  fragor=[
   ("On which date is Saint Patrick's Day celebrated?", 'March 17', r'17|seventeen', 'March seventeenth'),
   ('The Book of Kells is kept at Trinity College. In which city?', 'Dublin', r'dublin', None),
   ('Wordplay with a long jump: SpongeBob SquarePants has a best friend named Patrick. What kind of sea creature is he?', 'A starfish', r'star', None)],
  bild=("Old St. Patrick's Church on West Adams Street, painted from photographs: yellow-buff brick, a stepped gable front with one tall pointed window between two unlike towers, the left one higher with a sharp green copper spire, the right one lower with an open white belfry and a small rounded green copper dome",
        "the two towers of Old St. Patrick's Church, made from photographs: seen from the pavement, the sharp green copper spire on the left, the open white belfry with its rounded green dome on the right, the stepped brick gable between them"),
  referens="Chicago - St. Patrick's Church - 1 and - 2; St. Patrick's Church, Adams & Desplaines Streets, Chicago",
  kallor=W + "Old St. Patrick's Church (Chicago)", punkt=''),

 dict(id='hullhouse', plats='Hull House', ratt=r'hull',
  steg=[
   (10, 'The house we are looking for was built in 1856 as the home of a real-estate magnate on Halsted Street.', None),
   (8, 'In September 1889 two women, Jane Addams and Ellen Gates Starr, moved in and opened its doors to the immigrant neighborhood around it.', None),
   (6, 'It offered a kindergarten, night classes, a gymnasium, an art gallery and a public kitchen, and became the best-known settlement house in America.', None),
   (4, 'The complex grew to thirteen buildings. Two remain, as a museum on the campus of the University of Illinois Chicago.', None),
   (2, 'The name sounds like the body of a ship, followed by the word for a home.', None)],
  fragor=[
   ('Which prize did Jane Addams receive in 1931, as the first American woman?', 'The Nobel Peace Prize', r'nobel|peace', None),
   ('Jane Addams helped found a profession devoted to helping people in need in their own communities. What is it called?', 'Social work', r'social', None),
   ('Wordplay with a long jump: Bobby Hull, the Golden Jet, was a star for the Chicago Blackhawks. In which sport?', 'Ice hockey', r'hockey', None)],
  bild=('the Jane Addams Hull-House, painted from photographs: the front of a two-storey red-brown brick Italianate house, five bays wide, paired round-arched white windows, a low central gable, a bracketed cream cornice, a square cupola, a one-storey cream veranda with slender columns across the whole front',
        'the corner of the Jane Addams Hull-House, made from photographs: two storeys of red-brown brick, a bracketed cream cornice, small round-arched upper windows, a cream veranda with slender columns wrapping round the corner, black iron fence, summer trees'),
  referens='Jane Addams-Hull House, University of Illinois Chicago; Jane Addams Hull House Museum - Exterior 1 (7541050386)',
  kallor=W + 'Hull House; Jane Addams', punkt=''),

 dict(id='stockyard', plats='The Union Stock Yard Gate', ratt=r'stock ?yard', aven=['Union Stockyards', 'the stock yards'],
  steg=[
   (10, 'We are looking for a limestone arch from 1879, drawn by the young architects Daniel Burnham and John Root.', None),
   (8, 'Above the central opening sits the carved head of a prize bull named Sherman.', None),
   (6, 'What lay behind it opened on Christmas Day 1865 and closed in 1971. In between, it made the city the meatpacking capital of the country.', None),
   (4, 'Because of this place, a poet called the city Hog Butcher for the World. The arch still stands on Exchange Avenue on the South Side.', None),
   (2, 'It was the way in to the Union yards, where the animals were kept. Name the yards, and what you walk in through.', None)],
  fragor=[
   ("Which 1906 novel by Upton Sinclair exposed the conditions in Chicago's meatpacking plants?", 'The Jungle', r'jungle', None),
   ('Which poet, the son of Swedish immigrants, called Chicago Hog Butcher for the World?', 'Carl Sandburg', r'sandburg', None),
   ('Wordplay with a long jump: from stock to Stockholm. On how many islands is the Swedish capital said to be built?', '14', r'14|fourteen', None)],
  bild=("the Union Stock Yard Gate, painted from photographs: a free-standing pale limestone gate, one large round arch under a pointed stone gable with a small carved bull's head, a tall steep dark flat-topped roof behind the gable, a slim round turret on each side, a much lower wing with a small arch and its own steep dark roof on each side",
        'the Union Stock Yard Gate, made from photographs: the same gate seen at a slight angle in clear light, iron gates in the small side arches, brick paving, hedges and trees'),
  referens='Chicago Union Stockyard Gate; Historic Union stock yard gate, Chicago, Illinois',
  kallor=W + 'Union Stock Yard Gate; Union Stock Yards', punkt=''),

 dict(id='pullman', plats='Pullman', ratt=r'pullman',
  steg=[
   (10, 'The neighborhood we are looking for was built in the 1880s as a model town, planned down to the last brick by the architect Solon Beman.', None),
   (8, 'Its founder owned everything: the row houses, the church, the market hall and the hotel. The workers paid him rent, and built railroad sleeping cars in his factory.', None),
   (6, 'In 1894 he cut wages but not rents. The strike that followed stopped trains across the country and was broken by federal troops.', None),
   (4, 'The town was annexed to Chicago in 1899. In 2015 it became a national monument and in 2022 a National Historical Park, far down on the South Side.', None),
   (2, "It bears the founder's surname: first what you do to open a drawer, then a grown male.", None)],
  fragor=[
   ('Which federal holiday did Congress create in the summer of 1894, while the strike was going on?', 'Labor Day', r'labou?r', None),
   ('Who led the American Railway Union during the strike, and later ran for president five times?', 'Eugene V. Debs', r'debs', 'Eugene Debs'),
   ('Wordplay with a long jump: Philip Pullman wrote the trilogy His Dark Materials. In North America the first book is called The Golden … what?', 'Compass', r'compass',  None)],
  fragetal=[None, None, 'Wordplay with a long jump: Philip Pullman wrote the trilogy His Dark Materials. In North America the first book is called The Golden what?'],
  bild=('the row houses of the Pullman district, painted from photographs: two-storey red brick 1880s terraced houses with small gables seen along the pavement, wooden front steps, green and white painted porches, clipped hedges, large street trees',
        'the Pullman Administration Clock Tower building, made from photographs: the symmetrical bright red brick front, a square central clock tower with a steep grey roof, lantern and thin spire, a dark arched gateway at its foot, a wing on each side with steep hipped roofs and tall chimneys'),
  referens='Pullman Chicago Clock Tower; 1 Pullman National Monument, Chicago, Illinois; Pullman rowhouses',
  kallor=W + 'Pullman, Chicago; Pullman Strike', punkt='Pullman National Historical Park visitor center'),

 dict(id='msi', plats='The Museum of Science and Industry', ratt=r'science (and )?industry|\bmsi\b|griffin', aven=['Griffin Museum of Science and Industry', 'MSI'],
  steg=[
   (10, "The building we are looking for was the Palace of Fine Arts at the World's Columbian Exposition of 1893. Almost everything else from that fair is gone.", None),
   (8, 'Julius Rosenwald, the president of Sears, Roebuck, paid to give it a new life, and it reopened in stages from 1933.', None),
   (6, 'Visitors can ride down into a replica coal mine, fitted with equipment from a real mine in southern Illinois.', None),
   (4, 'Inside are a German submarine captured in 1944 and the Pioneer Zephyr, the first streamlined diesel passenger train. The building stands in Jackson Park, by the lake.', None),
   (2, 'It is a museum, and its name pairs the study of nature with the world of factories.', None)],
  fragor=[
   ('The 1893 fair answered the Eiffel Tower with a giant rotating wheel. Which engineer gave it his name?', 'George Ferris (the Ferris wheel)', r'ferris', 'George Ferris, of the Ferris wheel'),
   ('Which nickname did the fairgrounds earn for their gleaming pale buildings?', 'The White City', r'white', None),
   ('Wordplay with a long jump: Industrial Light and Magic was founded to make the effects for a film released in 1977. Which film?', 'Star Wars', r'star ?wars', None)],
  bild=('the Museum of Science and Industry, painted from photographs: the south side across the lagoon, a very long grey-buff limestone building, a temple portico with Ionic columns and a pediment, a long colonnade, a round drum with a shallow pale green dome behind',
        'the Museum of Science and Industry, made from photographs: across the calm lagoon in early spring, the portico with six Ionic columns, the long colonnade, the round drum with a shallow green dome, a stone terrace wall at the water'),
  referens='Museum of Science and Industry (Chicago); South Front, Restored Fine Arts Bldg. Jackson Park, Chicago (4409440962)',
  kallor=W + 'Museum of Science and Industry (Chicago); U-505', punkt=''),

 dict(id='artinstitute', plats='The Art Institute of Chicago', ratt=r'art institute', aven=['Art Institute'],
  steg=[
   (10, 'The institution we are looking for began in 1879 as an academy of fine arts, and took its present name three years later.', None),
   (8, "Its home was built for the world's fair of 1893, and it moved in on the last day of October that year.", None),
   (6, 'Downstairs are sixty-eight miniature rooms, built at a scale of one inch to one foot.', None),
   (4, 'Two bronze lions by Edward Kemeys have guarded the entrance on Michigan Avenue since 1894. A modern wing by Renzo Piano opened in 2009.', None),
   (2, 'Here hang American Gothic and Nighthawks. The name: what painters make, then an institute, then the city.', None)],
  fragor=[
   ('Which French painter made A Sunday on La Grande Jatte, built up from tiny dots of color?', 'Georges Seurat', r'seurat', None),
   ('In which 1986 film do three teenagers skip school and wander through the museum?', "Ferris Bueller's Day Off", r'ferris|bueller', None),
   ('Wordplay with a long jump: Art is also a first name. With whom did Art Garfunkel sing The Sound of Silence?', 'Paul Simon', r'simon', None)],
  bild=("the Art Institute of Chicago's Michigan Avenue entrance, painted from photographs: a long low flat-roofed Beaux-Arts building of grey limestone with no dome, a central pavilion with a triangular pediment over three arched openings and three doorways, wings with blind arches, broad steps flanked by two green bronze lions",
        'the Michigan Avenue front of the Art Institute of Chicago, made from photographs: a long low flat-roofed building of grey-buff limestone, a central pavilion with a wide pediment over three large arched openings and three arched doorways, broad steps, a green bronze lion on each side'),
  referens='Art Institute of Chicago Building, Chicago, Illinois (11004251406); Art Institute of Chicago Fachada 02',
  kallor=W + 'Art Institute of Chicago', punkt=''),

 dict(id='wrigley', plats='Wrigley Field', ratt=r'wrigley',
  steg=[
   (10, 'The place we are looking for opened in April 1914 for a team called the Whales, in a league that lasted only two seasons.', None),
   (8, 'Its present tenants moved in two years later. Their great Ernie Banks made the nickname the Friendly Confines popular.', None),
   (6, 'In 1937 ivy was planted along the brick outfield wall, and a scoreboard went up that is still turned by hand.', None),
   (4, 'It was the last ballpark in the major leagues to get lights, in 1988. Only Fenway Park in Boston is older.', None),
   (2, 'It is named for a chewing-gum magnate, and the second word is Field.', None)],
  fragor=[
   ('In 2016 the Cubs won the World Series. How many years had they waited since the last time?', '108', r'108|hundred (and )?eight', None),
   ('Which animal is blamed for the curse said to have kept the Cubs out of the World Series after 1945?', 'A goat (the Curse of the Billy Goat)', r'goat', 'A goat. It is called the Curse of the Billy Goat'),
   ('Wordplay with a long jump: Wrigley sounds like wriggly. Which wriggling garden animal is said to have five hearts?', 'The earthworm', r'worm', None)],
  bild=('inside Wrigley Field, painted from photographs: the brick outfield wall covered in ivy, the bleachers above it, the large dark green hand-operated centre-field scoreboard crowned by a round clock and a mast with flags, brick apartment buildings with rooftop seating beyond, the park empty',
        'the outfield wall of Wrigley Field, made from photographs: the low brick wall covered in dense ivy, a strip of warning track in front, a wire basket fence along the top, rows of empty dark green bleacher benches above it'),
  referens='Wrigley Field-Right Field Ivy and Bleachers; Wrigley Field outfield bleachers and ivy wall 2012',
  kallor=W + 'Wrigley Field', punkt=''),

 dict(id='willis', plats='Willis Tower', ratt=r'willis|sears', aven=['Sears Tower'],
  steg=[
   (10, 'The building we are looking for consists of nine square tubes bundled together, an idea by the engineer Fazlur Rahman Khan.', None),
   (8, "It opened in 1973 as the headquarters of the world's largest retailer, and was the tallest building on earth for about twenty-five years.", None),
   (6, 'It counts 110 stories and rises 1,451 feet. On the 103rd floor, glass boxes let visitors step out over the street.', None),
   (4, 'In 2009 a London insurance broker obtained the right to rename it. Many Chicagoans still use the old name, that of a mail-order giant.', None),
   (2, 'The new name is also the surname of the actor Bruce. Add what Rapunzel was locked in.', None)],
  fragor=[
   ("Which pair of towers in Kuala Lumpur took over the title of the world's tallest building in 1998?", 'The Petronas Towers', r'petronas', None),
   ('The architect Bruce Graham and the engineer Khan worked at the same firm, known by three letters. Which?', 'SOM (Skidmore, Owings & Merrill)', r'\bsom\b|skidmore', 'S O M. Skidmore, Owings and Merrill'),
   ('Wordplay with a long jump: from Willis to Bruce Willis. In Die Hard he fights his way through a Los Angeles skyscraper. What is it called?', 'Nakatomi Plaza', r'nakatomi', None)],
  bild=('a very tall black steel and glass skyscraper made of stepped rectangular blocks with two white antennas, rising above a city skyline, clouds around the top',
        'looking up from the street at a tall black skyscraper of stepped square tubes with dark glass, blue sky'),
  referens='Chicago Sears Tower',
  kallor=W + 'Willis Tower', punkt=''),
]

if __name__ == '__main__':
    bygg.bygg(META, DELAR, sys.argv[1:])
