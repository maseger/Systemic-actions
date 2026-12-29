# The Boston Trail: allt innehåll på ett ställe. Körs med: python3 assets/boston-trail/innehall.py [tal.json]
# Skriver innehall.js, koden (ur scripts/trail/mall) och bild/LOGG.md. steg = (poäng, text på skärmen, egen uppläsningstext eller None).
# fragor = (fråga, facit, mönster, eget uppläst facit eller None). Siffror blir ord i uppläsningen av scripts/trail/bygg.py.
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts' / 'trail'))
import bygg

META = dict(slug='boston-trail', stad='Boston', tagline='Boston, from the Common to the Arboretum',
            franTill='from the Common and Beacon Hill to Charlestown and the Fens',
            blurb='a quiz journey through Boston, from the Common and Beacon Hill to Charlestown and the Fens', delningsbild='statehouse')
W = 'Wikipedia (read 2026-12-26): '

DELAR = [
 dict(id='common', plats='Boston Common', ratt=r'common',
  steg=[
   (10, 'The place we are looking for was set aside in 1634, and is considered the oldest city park in the United States.', None),
   (8, 'For two centuries it was a cow pasture. Grazing was not banned until 1830.', None),
   (6, 'British soldiers camped here before the Revolution, and marched from here toward Lexington and Concord.', None),
   (4, 'Its fifty acres hold a burying ground and a pond named for frogs, where people skate in winter.', None),
   (2, "The city's name, and then a word for land that belongs to everyone.", None)],
  fragor=[
   ('Right next to the Common lies a garden famous for its swan boats. What is it called?', 'The Public Garden', r'public garden', None),
   ('Park Street station, at the corner of the Common, opened in 1897 as part of the first of its kind in America. The first what?', 'Subway', r'subway|underground|metro', None),
   ('Wordplay with a long jump: the rapper Common won an Oscar for the song Glory. From which film?', 'Selma', r'selma', None)],
  bild=('the Frog Pond on Boston Common, painted from photographs: the shallow oval pond with a low green railing, the one-storey pavilion with a pale green hipped roof, old elms and maples in autumn colours, and the gold dome of the State House above the trees on Beacon Hill',
        'the Frog Pond on Boston Common, made from photographs: the ice rink in winter at dusk with its dark green railing with crossed bars, snow, bare old trees, the brick row houses of Beacon Street behind, the rink empty'),
  kallor=W + 'Boston Common', punkt=''),

 dict(id='statehouse', plats='The Massachusetts State House', ratt=r'state ?house|capitol', aven=['State House'],
  steg=[
   (10, 'The building we are looking for was completed in January 1798, on a pasture that had belonged to John Hancock.', None),
   (8, 'The architect was Charles Bulfinch. His wooden dome leaked, and in 1802 it was sheathed in copper by the company of a famous silversmith.', None),
   (6, 'The dome was gilded in 1874, and painted gray during the Second World War. On top sits a gilded pine cone.', None),
   (4, 'Over the chamber of the House of Representatives hangs a wooden fish, known as the Sacred Cod.', None),
   (2, "It stands on Beacon Hill, and it is where the laws are made. Start with the name of the state.", None)],
  fragor=[
   ('John Hancock is remembered for his large signature. On which document?', 'The Declaration of Independence', r'declaration|independence', None),
   ('Which peninsula in Massachusetts is named for the same fish?', 'Cape Cod', r'\bcod\b', None),
   ('Wordplay with a long jump: from dome to Astrodome. In which Texas city did the Astros play under one?', 'Houston', r'houston', None)],
  bild=('the Massachusetts State House, painted from photographs: the red brick front seen from Beacon Street with an arcade of seven arches, a white colonnade of twelve Corinthian columns, one large gilded dome with a white lantern and a gilded pine cone, white marble wings, iron fence',
        'the Massachusetts State House, made from photographs: the gilded dome, the lantern with its pine cone, the brick pediment and the white colonnade seen from below, clear sky, a branch of an elm'),
  kallor=W + 'Massachusetts State House', punkt=''),

 dict(id='faneuil', plats='Faneuil Hall', ratt=r'faneuil|fanueil|fanuel',
  steg=[
   (10, 'The building we are looking for opened in 1742 as a gift to the town from a wealthy merchant, whose fortune came partly from the slave trade.', None),
   (8, 'On the roof turns a gilded grasshopper, made the same year by Shem Drowne.', None),
   (6, 'It burned in 1761 and was rebuilt, and in 1806 Charles Bulfinch enlarged it.', None),
   (4, 'The ground floor has always been a market. Upstairs, speeches against British rule earned it the name the Cradle of Liberty.', None),
   (2, 'It is a hall, named for the merchant. His first name was Peter, and his French surname begins with F.', None)],
  fragor=[
   ('A statue of a patriot named Samuel stands outside. A beer carries his name too. Which Samuel?', 'Samuel Adams', r'adams', None),
   ('The long market building next door is named for a mayor. What is it called?', 'Quincy Market', r'quincy', None),
   ("Wordplay with a long jump: from the grasshopper on the roof to Aesop's fable. Which insect works all summer while the grasshopper sings?", 'The ant', r'\bants?\b', None)],
  bild=('Faneuil Hall, painted from photographs: the long red brick hall seen at an angle from its east gable, three storeys of white-framed arched windows between brick pilasters, a white octagonal bell cupola with the gilded grasshopper weathervane, cobblestones',
        'Faneuil Hall, made from photographs: the east gable end in early morning after rain, three rows of arched windows, the white cupola with the grasshopper weathervane, wet cobblestones, downtown towers behind'),
  kallor=W + 'Faneuil Hall', punkt=''),

 dict(id='oldnorth', plats='Old North Church', ratt=r'old north|north church',
  steg=[
   (10, 'The building we are looking for was begun in 1723, and is the oldest standing church in its city.', None),
   (8, 'Its eight bells were cast in 1744, and are the oldest of their kind in North America.', None),
   (6, 'The steeple, 191 feet tall, has twice been blown down by hurricanes, in 1804 and in 1954.', None),
   (4, 'On the night of April 18, 1775 two lanterns were hung in that steeple, to warn that the British were coming by water.', None),
   (2, 'It is old, and it stands in the end of town that points to the top of the map. Add the word church.', None)],
  fragor=[
   ('Who rode out that night to spread the alarm, and got all the fame?', 'Paul Revere', r'revere', None),
   ('Which poet turned that ride into a famous poem in 1860?', 'Henry Wadsworth Longfellow', r'longfellow', None),
   ('Wordplay with a long jump: from North to North by Northwest. Who directed that film?', 'Alfred Hitchcock', r'hitchcock', None)],
  bild=("the Old North Church, painted from photographs: the red brick tower and tall white wooden steeple in three tiers seen along narrow Hull Street from Copp's Hill, brick row houses on both sides",
        'the Old North Church, made from photographs: the interior with high white box pews, galleries on square white columns, round-arched clear windows with small panes and brass chandeliers, morning light; an invented portrait in the altarpiece was painted over with plain panel'),
  kallor=W + 'Old North Church', punkt=''),

 dict(id='constitution', plats='USS Constitution', platstal='the U S S Constitution', ratt=r'constitution|ironsides', aven=['Old Ironsides'],
  steg=[
   (10, 'We are looking for a ship, launched into the harbor on October 21, 1797.', None),
   (8, 'She was rated for 44 guns, but often carried more than fifty.', None),
   (6, 'In 1812 she captured the British frigate Guerriere, and cannonballs were said to bounce off her oak sides.', None),
   (4, 'A poem by Oliver Wendell Holmes saved her from the scrapyard in 1830. She is still in commission, and lies at the Charlestown Navy Yard.', None),
   (2, 'She is named for the founding document of the United States, the one that begins We the People.', None)],
  fragor=[
   ('What is the nickname of the ship?', 'Old Ironsides', r'ironside', None),
   ('Who was president of the United States when she was launched?', 'John Adams', r'adams', None),
   ('Wordplay with a long jump: a constitutional is an old word for a healthy daily habit. Which one?', 'A walk', r'walk|stroll', None)],
  bild=('USS Constitution, painted from photographs: the three-masted frigate with black hull and white stripe at the granite pier in the Charlestown Navy Yard, furled sails, the Bunker Hill obelisk on the hill behind',
        'the open upper deck with pale planks, short black carronades along the bulwark, coiled ropes, the white lower mast and black rigging, the harbor beyond'),
  kallor=W + 'USS Constitution', punkt=''),

 dict(id='bunkerhill', plats='The Bunker Hill Monument', ratt=r'bunker',
  steg=[
   (10, 'The structure we are looking for is a granite obelisk, 221 feet tall, built between 1825 and 1843.', None),
   (8, 'The stone came from Quincy, on a horse-drawn railway built for the purpose.', None),
   (6, 'The Marquis de Lafayette laid the cornerstone, and Daniel Webster gave the speech.', None),
   (4, "Inside, 294 steps lead to the top. It marks a battle fought on June 17, 1775, and in fact it stands on Breed's Hill, in Charlestown.", None),
   (2, 'The battle is named for the hill next door, which sounds like a sand trap on a golf course. Add Hill and Monument.', None)],
  fragor=[
   ('The defenders are said to have been told: do not fire until you see the whites of their … what?', 'Eyes', r'eyes?', None),
   ('From which country did Lafayette come?', 'France', r'france|french', None),
   ('Wordplay with a long jump: Archie Bunker was the grumbling father in a sitcom of the 1970s. Which one?', 'All in the Family', r'all in the family', None)],
  fragetal=['The defenders are said to have been told: do not fire until you see the whites of their what?', None, None],
  bild=('the Bunker Hill Monument, painted from photographs: the tall plain granite obelisk on its grassy hill, the small white granite lodge at its foot, an iron fence and the brick row houses of Monument Square',
        'the Bunker Hill Monument, made from photographs: the granite obelisk seen from the lawn at its foot, large pale grey blocks, one tiny window near the top, passing clouds'),
  kallor=W + 'Bunker Hill Monument', punkt=''),

 dict(id='library', plats='The Boston Public Library', ratt=r'library|\bbpl\b',
  steg=[
   (10, 'The institution we are looking for was made possible by a state law in 1848. Its first branch, in 1870, was the first of its kind in the country.', None),
   (8, 'Its main building, by Charles Follen McKim, was completed in 1895 on Copley Square.', None),
   (6, 'Its Latin motto is Omnium Lux Civium: the light of all people.', None),
   (4, 'The great reading room upstairs is called Bates Hall, with a barrel-vaulted ceiling and green lamps on long oak tables.', None),
   (2, 'It lends books, it belongs to the public, and it carries the name of the city.', None)],
  fragor=[
   ('Copley Square is named for John Singleton Copley. What was his profession?', 'Painter', r'paint|artist', None),
   ('The Boston Marathon finishes right beside the library. On which street?', 'Boylston Street', r'boylston', None),
   ('Wordplay with a long jump: from library to Libra. Which object is the symbol of that sign of the zodiac?', 'Scales', r'scale|balance', None)],
  bild=('the McKim Building of the Boston Public Library, painted from photographs: the long low granite front on Copley Square with thirteen tall arched windows, three arched doorways and a red tile roof',
        'Bates Hall in the Boston Public Library, made from photographs: the coffered barrel vault, tall arched windows, long oak tables with green-shaded brass lamps, the room empty'),
  kallor=W + 'Boston Public Library', punkt='the McKim Building on Copley Square'),

 dict(id='fenway', plats='Fenway Park', ratt=r'fenway',
  steg=[
   (10, 'The place we are looking for opened on April 20, 1912, and is the oldest ballpark still used in the major leagues.', None),
   (8, 'Its left-field wall is a little over 37 feet high. It was covered in advertisements until 1947, when it was painted green.', None),
   (6, 'A single red seat in the bleachers marks a home run of 502 feet, hit by Ted Williams in 1946.', None),
   (4, 'The right-field foul pole is named for Johnny Pesky. The park stands near Kenmore Square.', None),
   (2, 'It is named for the marshy fens nearby: Fen, then way, then Park.', None)],
  fragor=[
   ('Which team plays its home games here?', 'The Boston Red Sox', r'sox', None),
   ('What is the tall left-field wall called?', 'The Green Monster', r'monster', None),
   ('Wordplay with a long jump: from Fen to Fenrir, the monstrous wolf. In which mythology does he belong?', 'Norse mythology', r'norse|nordic|scandinav|viking', None)],
  bild=('Fenway Park, painted from photographs: the field seen from the seats behind first base, the very high green left-field wall with its hand-operated scoreboard left blank, floodlight towers, city rooftops behind, evening light',
        'the right-field bleachers with rows of empty green seats and a single red one, the field and the left-field wall out of focus'),
  kallor=W + 'Fenway Park', punkt=''),

 dict(id='gardner', plats='The Isabella Stewart Gardner Museum', ratt=r'gardner', aven=['Gardner Museum'],
  steg=[
   (10, "The museum we are looking for opened on New Year's Day 1903, in a building made to look like a Venetian palace of the 15th century.", None),
   (8, 'Its founder left an endowment of $1 million, and the wish that the collection be shown to the public forever.', None),
   (6, 'In the small hours of March 18, 1990, two men dressed as police officers talked their way in, and left with thirteen works of art.', None),
   (4, 'The works, valued at about $500 million, have never been found, and their empty frames still hang on the walls. A reward of $10 million waits.', None),
   (2, "It bears its founder's three names. The last one sounds like someone who tends a garden.", None)],
  fragor=[
   ('One of the stolen paintings is The Concert. Which Dutch master painted it?', 'Johannes Vermeer', r'vermeer', None),
   ('Another is The Storm on the Sea of Galilee, the only seascape by a different Dutch master. Who?', 'Rembrandt', r'rembrandt', None),
   ('Wordplay with a long jump: from Stewart to James Stewart. Who played opposite him in Rear Window, before she became a princess?', 'Grace Kelly', r'kelly', None)],
  bild=('the Isabella Stewart Gardner Museum, painted from photographs: the inner courtyard with four storeys of pale pink walls, Venetian Gothic windows and balconies under a glass roof, tree ferns, flowers and the square Roman mosaic floor',
        'the Dutch Room with an ornate gilded frame hanging empty on green silk damask, a carved chair and a small table below'),
  kallor=W + 'Isabella Stewart Gardner Museum', punkt=''),

 dict(id='arboretum', plats='The Arnold Arboretum', ratt=r'arboretum|arnold',
  steg=[
   (10, 'The place we are looking for was founded in 1872, and laid out by its first director, Charles Sprague Sargent, together with Frederick Law Olmsted.', None),
   (8, "It belongs to Harvard University, but the public's access is secured by a lease with the city that runs for a thousand years.", None),
   (6, 'Its 281 acres hold thousands of trees and shrubs, each one labelled and recorded.', None),
   (4, 'The second Sunday in May is Lilac Sunday, when people come to picnic among the blossoms. It lies in Jamaica Plain and Roslindale.', None),
   (2, 'The second word comes from the Latin for tree. The first is a first name, shared with the actor Schwarzenegger.', None)],
  fragor=[
   ("The Arboretum is a link in Olmsted's chain of Boston parks. What is the chain called?", 'The Emerald Necklace', r'emerald|necklace', None),
   ('The leaf of which tree is on the flag of Canada?', 'The maple', r'maple', None),
   ('Wordplay with a long jump: Arnold Schwarzenegger first said "I\'ll be back" in a film from 1984. Which one?', 'The Terminator', r'terminator', None)],
  bild=('the Arnold Arboretum, painted from photographs: the path along the lilac collection on the slope of Bussey Hill in May, old lilac bushes in white, violet and purple, tall oaks and beeches behind',
        'the Arnold Arboretum, made from photographs: the Hunnewell Building in dark red brick with a hipped slate roof and an arched entrance, seen across the lawn between old trees in spring'),
  kallor=W + 'Arnold Arboretum', punkt='the Hunnewell Building entrance'),
]

if __name__ == '__main__':
    bygg.bygg(META, DELAR, sys.argv[1:])
