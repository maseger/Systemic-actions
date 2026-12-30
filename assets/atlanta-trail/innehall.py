# The Atlanta Trail: allt innehåll på ett ställe. Körs med: python3 assets/atlanta-trail/innehall.py [tal.json]
# Skriver innehall.js, koden (ur scripts/trail/mall) och bild/LOGG.md. steg = (poäng, text på skärmen, egen uppläsningstext eller None).
# fragor = (fråga, facit, mönster, eget uppläst facit eller None). Siffror blir ord i uppläsningen av scripts/trail/bygg.py.
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts' / 'trail'))
import bygg

META = dict(slug='atlanta-trail', stad='Atlanta', tagline='Atlanta, from Auburn Avenue to the river',
            franTill='from the gold dome and Auburn Avenue to Midtown, Buckhead and the river',
            blurb='a quiz journey through Atlanta, from the gold dome and Auburn Avenue to Midtown, Buckhead and the river', delningsbild='piedmont')
W = 'Wikipedia (read 2026-12-30): '

DELAR = [
 dict(id='oakland', plats='Oakland Cemetery', ratt=r'oakland|cemetery',
  steg=[
   (10, 'The place we are looking for was founded in 1850, on six acres. It got its present name in 1872, after the trees.', None),
   (8, 'The last plots were sold in 1884. Even so, new residents still arrive, one at a time.', None),
   (6, 'Visitors leave golf balls here, for a man called Bobby Jones.', None),
   (4, 'About 70,000 people rest here, close to downtown. One of them wrote Gone with the Wind.', None),
   (2, 'It is a graveyard. The name begins with the tree that acorns grow on.', None)],
  fragor=[
   ('What is the name of the heroine in Gone with the Wind?', 'Scarlett O\'Hara', r'scarlet|\bo ?hara', None),
   ('Bobby Jones helped start a golf tournament where the winner gets a green jacket. What is it called?', 'The Masters', r'masters', None),
   ('Wordplay with a long jump: from the oak to the acorn. Which prehistoric squirrel chases one through the Ice Age movies?', 'Scrat', r'\bscrat', None)],
  kallor=W + 'Oakland Cemetery (Atlanta), Bobby Jones (golfer)'),

 dict(id='capitol', plats='The Georgia State Capitol', ratt=r'capit[oa]l',
  steg=[
   (10, 'The building we are looking for was finished in March 1889. The city gave away the land, to get the government to move here from Milledgeville.', None),
   (8, 'It was among the first buildings with elevators, central steam heat, and lamps for both gas and electricity.', None),
   (6, 'A statue called Miss Freedom has stood at the very top since the beginning.', None),
   (4, 'In 1958 the roof she stands on was covered in gold leaf, from the hills near Dahlonega.', None),
   (2, 'The governor works here, under a dome. The one in Washington is where Congress meets.', None)],
  fragor=[
   ('A peanut farmer from Plains was governor here, and has a statue on the grounds. He later became president. Who is he?', 'Jimmy Carter', r'carter', None),
   ('Georgia is often called by the name of a fruit. Which one?', 'The peach', r'peach', None),
   ('Wordplay with a long jump: from Georgia the state to Georgia the country. Which leader of the Soviet Union was born there?', 'Joseph Stalin', r'stalin', None)],
  kallor=W + 'Georgia State Capitol'),

 dict(id='ebenezer', plats='Ebenezer Baptist Church', ratt=r'ebene[sz]+er|baptist',
  steg=[
   (10, 'Nine people started it in 1886. When a new leader took over in 1894, there were 13 members.', None),
   (8, 'The building on Auburn Avenue was dedicated in 1922. A larger one, for 1,700 people, came in 1999.', None),
   (6, 'The name comes from the Books of Samuel, and means stone of help.', None),
   (4, 'From 1960 a father and his son were pastors here together. The son was Martin Luther King Jr.', 'From nineteen sixty a father and his son were pastors here together. The son was Martin Luther King Junior.'),
   (2, 'People sing and pray here. The first word is also the first name of Scrooge, and the second is what John was called, the man by the river Jordan.', None)],
  fragor=[
   ('In 1963 King spoke in front of the Lincoln Memorial. Which four words is the speech known by?', 'I have a dream', r'dream', None),
   ('In 1964 he was given a prize in Oslo. Which one?', 'The Nobel Peace Prize', r'nobel|peace', None),
   ('Wordplay with a long jump: from the first name of Scrooge to his ghosts. How many come to see him, if you count his old partner Marley?', 'Four', r'\b(four|4)\b', None)],
  kallor=W + 'Ebenezer Baptist Church (Atlanta), Martin Luther King Jr., A Christmas Carol'),

 dict(id='olympic', plats='Centennial Olympic Park', ratt=r'centen+ial|olympic',
  steg=[
   (10, 'There used to be empty lots and run-down industrial buildings here. The first part of what we are looking for opened in July 1996.', None),
   (8, 'Thousands of people helped to pay for it. For $35 they got a brick in the ground, with a message of their own.', None),
   (6, 'There are about 800,000 bricks here, and light towers that are 65 feet tall.', None),
   (4, 'Children run through a fountain with 251 jets of water, in the shape of five rings.', None),
   (2, 'It is a park, built for the summer when the whole world came here to compete. The first word is what you call something that turns a hundred.', None)],
  fragor=[
   ('A boxer lit the flame at the opening ceremony. Who was he?', 'Muhammad Ali', r'\bali\b|muham+ad|cassius', None),
   ('Which American gymnast landed her last vault on an injured ankle, and was carried to the podium by her coach?', 'Kerri Strug', r'strug', None),
   ('Wordplay with a long jump: from the five rings to The Lord of the Rings. How many rings were given to the dwarves?', 'Seven', r'\b(seven|7)\b', None)],
  kallor=W + 'Centennial Olympic Park, 1996 Summer Olympics, Kerri Strug'),

 dict(id='aquarium', plats='The Georgia Aquarium', ratt=r'aquarium',
  steg=[
   (10, 'The man who paid for most of it first visited 56 others, in 13 countries. Then he gave $250 million.', None),
   (8, 'It opened in November 2005, and was the largest in the world until 2012.', None),
   (6, 'Four of the first residents were called Ralph, Norton, Alice and Trixie, after an old TV comedy. They came all the way from Taiwan.', None),
   (4, 'It holds more than 11 million gallons of water. You can walk through a tunnel, with manta rays above your head.', None),
   (2, 'Fish live here, behind glass. The word begins like the sign of the zodiac that carries water.', None)],
  fragor=[
   ('The man with the money helped found a chain of stores where the staff wear orange aprons. Which one?', 'The Home Depot', r'depot', None),
   ('The largest fish in the world has swum here. It is dark, with pale spots. What is it called?', 'The whale shark', r'whale ?shark', None),
   ('Wordplay with a long jump: from here to the Age of Aquarius. Which musical is that song from?', 'Hair', r'\bhair\b', None)],
  kallor=W + 'Georgia Aquarium, Aquarius/Let the Sunshine In'),

 dict(id='fox', plats='The Fox Theatre', ratt=r'\bfox',
  steg=[
   (10, 'It was planned as a temple for the Shriners, but it became too expensive. It opened on Christmas Day in 1929.', None),
   (8, 'In 1974 a telephone company wanted to tear it down, and build a parking deck. There was an outcry, and it was saved.', None),
   (6, 'The ceiling is a night sky, with clouds that drift by and 96 stars of crystal. One of the stars is a piece of a Coca-Cola bottle.', None),
   (4, 'It stands on Peachtree Street, and looks like something from the Arabian Nights. It was built for movies, and has more than 4,600 seats.', None),
   (2, 'The first word is a red animal with a bushy tail. The second is where you go to see a play.', None)],
  fragor=[
   ('In April 2016 a singer gave his last concert here, a week before he died. His color was purple. Who was he?', 'Prince', r'\bprince\b', None),
   ('Upstairs there is a copy of a throne that belonged to a boy king in Egypt. Who was he?', 'Tutankhamun', r'\btut', None),
   ('Wordplay with a long jump: there is a sentence with every letter of the alphabet, about a quick brown animal. What does it jump over?', 'The lazy dog', r'\bdog\b', None)],
  kallor=W + 'Fox Theatre (Atlanta)'),

 dict(id='ponce', plats='Ponce City Market', ratt=r'\bponce|city market', aven=['Ponce'],
  steg=[
   (10, 'The building we are looking for is from 1926. It is one of the largest in the Southeast, with more than 2 million square feet.', None),
   (8, 'When the first owner had left, the city moved in, and the police and the fire department had their offices here.', None),
   (6, 'For about sixty years it belonged to Sears. People chose from a catalog, and the packages were sent from here.', None),
   (4, 'It opened again in 2014, with restaurants, shops and apartments. The BeltLine runs right past, and there is an amusement park on the roof.', None),
   (2, 'The last word is where you buy food from a stall. The first is part of the name of the Spaniard who came to Florida in 1513, and is said to have looked for the Fountain of Youth.', None)],
  fragor=[
   ('The BeltLine is a path for walking and cycling. What ran there before?', 'Trains', r'train|rail', None),
   ('Sears also built a skyscraper in Chicago that was the tallest in the world. What is it called today?', 'Willis Tower', r'willis', None),
   ('Wordplay with a long jump: from the Fountain of Youth to a man who grows younger every year, played by Brad Pitt. What is his name?', 'Benjamin Button', r'button', None)],
  kallor=W + 'Ponce City Market, BeltLine, Willis Tower, Juan Ponce de León'),

 dict(id='piedmont', plats='Piedmont Park', ratt=r'pi?e+dmont',
  steg=[
   (10, 'It was once a farm. In 1887 it was sold to a club for people who liked to race horses.', None),
   (8, 'In 1895 there was a great exposition here, for 100 days. John Philip Sousa wrote a march for it.', None),
   (6, 'The lake is called Clara Meer. People swam in it until 1973.', None),
   (4, 'The city bought it in 1904. Here you can let your dog run loose, listen to jazz, and see the towers of Midtown across the water.', None),
   (2, 'It is the big park in Midtown. The first word means the foot of the mountain.', None)],
  fragor=[
   ('Booker T. Washington gave a famous speech here in 1895. Which school in Alabama did he lead?', 'Tuskegee', r'tuske', None),
   ('The playground is by Isamu Noguchi. He also made lamps that hang in homes all over the world. What are the shades made of?', 'Paper', r'paper', None),
   ('Wordplay with a long jump: a region in Italy has almost the same name. Which costly lump do dogs sniff out of the ground there?', 'The truffle', r'truf+l', None)],
  kallor=W + 'Piedmont Park, Booker T. Washington, Isamu Noguchi, Piedmont'),

 dict(id='swan', plats='The Swan House', ratt=r'\bswan',
  steg=[
   (10, 'It was finished in March 1928, for a couple who had inherited a fortune made in cotton.', None),
   (8, 'The lady here was so careful with the grand staircase that nobody was allowed to use it. The family had to take the back stairs.', None),
   (6, 'Water runs down the hill in a cascade. The architect, Philip Shutze, got the idea from a palace in Rome.', None),
   (4, 'It is in Buckhead, and belongs to the Atlanta History Center. In The Hunger Games it was the mansion of President Snow.', None),
   (2, 'The first word is a large white bird with a long neck. The second is something you live in.', None)],
  fragor=[
   ('Who played the main character, Katniss Everdeen, in the movies?', 'Jennifer Lawrence', r'lawrence', None),
   ('This was the finish line for a season of a TV show, where teams compete around the world. What is the show called?', 'The Amazing Race', r'amazing', None),
   ('Wordplay with a long jump: from the bird to The Ugly Duckling. In which country was the man who wrote that story born?', 'Denmark', r'denmark', None)],
  kallor=W + 'Swan House (Atlanta), The Ugly Duckling'),

 dict(id='river', plats='The Chattahoochee River', ratt=r'chat+[aeiou]*h?[ou]+ch|\bhooch',
  steg=[
   (10, 'It begins in the Blue Ridge Mountains, near a place called Jacks Knob. The Appalachian Trail crosses it there.', None),
   (8, 'It is about 430 miles long. Farther south it is the border with Alabama.', None),
   (6, 'The name is from the Muskogee language, and is thought to mean marked rocks.', None),
   (4, 'Most of the water in the faucets of Atlanta comes from here. On hot days people float along on inner tubes.', None),
   (2, 'It is a river with a long name, which begins like a friendly talk. Alan Jackson had a hit with it in 1993.', None)],
  fragor=[
   ('The water ends up in a bay in Florida, which is famous for something that you eat out of a shell. What?', 'Oysters', r'oyster', None),
   ('The trail that crosses it begins in Georgia. In which state does it end?', 'Maine', r'\bmaine\b', None),
   ('Wordplay with a long jump: from this river to Chattanooga. Which two words come next in the title of the hit by Glenn Miller?', 'Choo Choo', r'\bchoo', None)],
  kallor=W + 'Chattahoochee River, Appalachian Trail, Chattahoochee (song), Chattanooga Choo Choo'),
]

# Bildernas motiv och förlagor står i bildmanus.json.
B = pathlib.Path(__file__).resolve().parent / 'bildmanus.json'
M = json.loads(B.read_text()) if B.exists() else {}
PUNKT = {"oakland": "33.74869, -84.37216",
         "capitol": "33.74905, -84.38813 (Wikipedia)",
         "ebenezer": "33.75524, -84.37420",
         "olympic": "33.76014, -84.39345",
         "aquarium": "33.76327, -84.39512",
         "fox": "33.77264, -84.38556",
         "ponce": "33.77244, -84.36520",
         "piedmont": "33.78905, -84.37189",
         "swan": "33.84028, -84.38806 (Wikipedia)",
         "river": "33.85970, -84.45370 (own choice, a point on the river)"}
for d in DELAR: d['punkt'] = PUNKT[d['id']]; d['bild'] = tuple(M.get(d['id'] + s, {}).get('motiv', '') for s in ('-a', '-f'))

if __name__ == '__main__':
    bygg.bygg(META, DELAR, sys.argv[1:])
