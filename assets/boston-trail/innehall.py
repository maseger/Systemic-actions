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
  bild=('a wide city park with old elms and crossing paths, a small pond, brick townhouses and a gold dome on the hill behind, autumn',
        'a shallow pond in a city park frozen for skating at dusk, bare trees, lamp posts, old brick buildings behind'),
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
  bild=('a red brick Federal-style government building with a white columned portico and a shining gold dome on a hill, iron fence, trees',
        'a gilded dome with a small cupola above a white-columned brick facade against a blue sky, seen from below'),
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
  bild=('a red brick Georgian hall with arched windows and a white cupola topped by a small gilded weathervane, a cobbled square',
        'a red brick 18th century meeting hall with rows of arched windows and a white bell cupola, early morning, wet cobblestones'),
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
  bild=('a red brick colonial church with a tall slender white steeple rising above narrow streets of brick row houses',
        'the white box pews and tall clear windows of an 18th century church interior, brass chandeliers, morning light'),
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
  bild=('a three-masted wooden frigate from the 1790s with black hull and white stripe moored at a stone pier, furled sails, harbor',
        'the deck of an old wooden sailing warship with rows of black cannon, coiled ropes and tall masts, harbor behind'),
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
  bild=('a tall grey granite obelisk on a grassy hill surrounded by brick row houses, an iron fence, summer sky',
        'looking up at a tall plain granite obelisk from the lawn at its foot, clouds passing'),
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
  bild=('a grand Renaissance Revival palace of pale granite with a row of arched windows and a red tile roof facing a city square',
        'a long barrel-vaulted reading room with coffered ceiling, arched windows and rows of oak tables with green-shaded lamps, empty'),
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
  bild=('an old ballpark with a very tall green left-field wall and a hand-operated scoreboard without lettering, empty green seats, evening light',
        'rows of old green wooden ballpark seats with a single red seat among them, the field beyond out of focus'),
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
  bild=('a four-story inner courtyard in Venetian Gothic style under a glass roof, arched stone windows and balconies, palms and flowering plants',
        'an ornate empty gilded picture frame hanging on a wall of green silk damask in an old museum room, carved furniture below'),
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
  bild=('a gently rolling park of labelled specimen trees and blooming lilac bushes along a curving path, a wooded hill behind, May',
        'a path through tall conifers and flowering lilacs in a landscaped tree collection, small metal labels on the trunks'),
  kallor=W + 'Arnold Arboretum', punkt='the Hunnewell Building entrance'),
]

if __name__ == '__main__':
    bygg.bygg(META, DELAR, sys.argv[1:])
