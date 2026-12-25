"""Fictional profiles assembled locally. No lookups or saved user preferences."""

import secrets
import unicodedata
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True, slots=True, repr=False)
class Profile:
    first: str
    middle: str
    last: str
    gender: str
    city: str
    state: str
    birth_city: str
    birth_state: str
    birth_country: str
    hobbies: tuple[str, ...]
    interests: tuple[str, ...]
    pronouns: str = ""


# Group nearby states so a move can stay within a region. Each city has a
# single state in this list, even when other towns share its name.
_REGIONS = (
    {
        "Connecticut": ("New Haven", "Hartford", "Stamford"),
        "Maine": ("Bangor", "Augusta"),
        "Massachusetts": ("Boston", "Worcester", "Cambridge", "Lowell"),
        "New Hampshire": ("Manchester", "Concord"),
        "Rhode Island": ("Providence", "Warwick"),
        "Vermont": ("Burlington", "Rutland"),
        "New York": ("New York", "Buffalo", "Albany", "Rochester", "Syracuse", "Yonkers"),
        "New Jersey": ("Newark", "Jersey City", "Trenton", "Paterson"),
        "Pennsylvania": ("Philadelphia", "Pittsburgh", "Allentown", "Erie", "Harrisburg"),
    },
    {
        "Delaware": ("Wilmington", "Dover"),
        "Maryland": ("Baltimore", "Frederick", "Annapolis"),
        "Virginia": ("Richmond", "Norfolk", "Virginia Beach", "Alexandria"),
        "West Virginia": ("Huntington", "Morgantown"),
        "North Carolina": ("Charlotte", "Raleigh", "Durham", "Greensboro", "Asheville"),
        "South Carolina": ("Charleston", "Columbia", "Greenville"),
        "Georgia": ("Atlanta", "Savannah", "Athens", "Macon", "Marietta"),
        "Florida": ("Miami", "Tampa", "Orlando", "Jacksonville", "Fort Lauderdale", "Tallahassee"),
    },
    {
        "Tennessee": ("Memphis", "Nashville", "Knoxville", "Chattanooga"),
        "Kentucky": ("Louisville", "Lexington", "Bowling Green"),
        "Alabama": ("Birmingham", "Montgomery", "Mobile", "Huntsville"),
        "Mississippi": ("Jackson", "Gulfport", "Biloxi"),
        "Louisiana": ("New Orleans", "Baton Rouge", "Lafayette", "Shreveport"),
        "Arkansas": ("Little Rock", "Fayetteville"),
        "Oklahoma": ("Tulsa", "Oklahoma City", "Norman"),
        "Texas": ("Houston", "Austin", "Dallas", "San Antonio", "Fort Worth", "El Paso",
                  "Plano", "Lubbock", "Arlington", "Corpus Christi"),
    },
    {
        "Ohio": ("Cleveland", "Cincinnati", "Columbus", "Dayton", "Akron", "Toledo"),
        "Michigan": ("Detroit", "Grand Rapids", "Ann Arbor", "Lansing", "Flint"),
        "Indiana": ("Indianapolis", "Fort Wayne", "South Bend", "Bloomington"),
        "Illinois": ("Chicago", "Springfield", "Peoria", "Rockford", "Evanston"),
        "Wisconsin": ("Milwaukee", "Madison", "Green Bay", "Kenosha"),
        "Minnesota": ("Minneapolis", "Saint Paul", "Duluth"),
    },
    {
        "North Dakota": ("Fargo", "Bismarck"),
        "South Dakota": ("Sioux Falls", "Rapid City"),
        "Nebraska": ("Omaha", "Lincoln"),
        "Kansas": ("Wichita", "Topeka", "Overland Park"),
        "Iowa": ("Des Moines", "Cedar Rapids", "Iowa City"),
        "Missouri": ("Kansas City", "St. Louis", "St. Joseph"),
    },
    {
        "Montana": ("Billings", "Missoula"),
        "Wyoming": ("Casper", "Cheyenne"),
        "Colorado": ("Denver", "Boulder", "Colorado Springs", "Fort Collins"),
        "New Mexico": ("Albuquerque", "Santa Fe", "Las Cruces"),
        "Arizona": ("Phoenix", "Tucson", "Mesa", "Tempe", "Flagstaff"),
        "Utah": ("Salt Lake City", "Provo", "Ogden"),
        "Nevada": ("Las Vegas", "Reno", "Henderson"),
    },
    {
        "Alaska": ("Anchorage", "Fairbanks"),
        "Washington": ("Seattle", "Tacoma", "Spokane", "Bellevue", "Olympia"),
        "Oregon": ("Portland", "Eugene", "Salem", "Bend"),
        "Idaho": ("Boise", "Idaho Falls"),
        "California": ("Los Angeles", "San Diego", "San Francisco", "San Jose", "Sacramento",
                       "Fresno", "Oakland", "Long Beach", "Irvine", "Pasadena", "Santa Cruz",
                       "Anaheim", "Riverside", "Bakersfield", "Santa Rosa"),
        "Hawaii": ("Honolulu", "Hilo"),
    },
)
_US = tuple(
    (city, state, region)
    for region, states in enumerate(_REGIONS)
    for state, cities in states.items()
    for city in cities
)
_PLACE_TOKENS = {
    "Albuquerque": "abq", "Atlanta": "atl", "Austin": "atx", "Baltimore": "bmore",
    "Belo Horizonte": "bh", "Birmingham": "bham", "Boston": "bos", "Bowling Green": "bg",
    "Charlotte": "clt", "Chattanooga": "chatt", "Chicago": "chi", "Cincinnati": "cincy",
    "Cleveland": "cle", "Colorado Springs": "cos", "Corpus Christi": "corpus",
    "Dallas": "dal", "Denver": "den", "Detroit": "det", "Fort Collins": "foco",
    "Fort Lauderdale": "ftl", "Grand Rapids": "gr", "Guadalajara": "gdl",
    "Houston": "htx", "Indianapolis": "indy", "Jacksonville": "jax", "Kansas City": "kc",
    "Las Vegas": "vegas", "Los Angeles": "la", "Minneapolis": "mpls", "New Orleans": "nola",
    "New York": "nyc", "Oklahoma City": "okc", "Overland Park": "op",
    "Philadelphia": "philly", "Phoenix": "phx",
    "Pittsburgh": "pgh", "Portland": "pdx", "Sacramento": "sac", "Salt Lake City": "slc",
    "San Antonio": "satx", "San Diego": "sd", "San Francisco": "sf", "San Jose": "sj",
    "Seattle": "sea", "St. Louis": "stl", "Tallahassee": "tally", "Virginia Beach": "vb",
}


def _letters(value: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", value.casefold()) if "a" <= c <= "z")


def place_token(city: str) -> str:
    """Return a short ASCII handle fragment, with no punctuation or whitespace."""
    if city in _PLACE_TOKENS:
        return _PLACE_TOKENS[city]
    token = _letters(city)
    if len(token) > 12:
        # If an imported record has an unfamiliar long place name, try initials.
        token = "".join(_letters(word)[:1] for word in city.split())
    return token if 2 <= len(token) <= 12 else "town"


# Each row contains first-name choices and compatible middle-name choices.
# These are writing styles for fictional names, independent of the person's
# current city, activities, or interests.
@dataclass(frozen=True, slots=True)
class _Names:
    woman: tuple[str, str]
    man: tuple[str, str]
    neutral: tuple[str, str]
    family: str


_ENGLISH = _Names(
    ("Abigail Adriana Alicia Amanda Amelia Amy Angela Anna Audrey Bethany Caroline Cecilia "
     "Charlotte Christine Claire Clara Danielle Diana Eleanor Elena Elizabeth Emily Erica Eva "
     "Evelyn Fiona Gabrielle Grace Hannah Heather Holly Irene Isabel Jacqueline Jasmine Joanna "
     "Julia Katherine Kelly Laura Leah Lisa Lydia Margaret Maria Maya Michelle Nadia Natalie "
     "Nicole Nina Olivia Rachel Rebecca Rosemary Ruth Samantha Sara Serena Sophia Victoria Zoe",
     "Anne Beth Brooke Camille Catherine Claire Dawn Elise Evelyn Faith Grace Helen Hope Ivy "
     "Jane Jean Joy June Louise Lynn Mae Marie Noelle Paige Patricia Pearl Renee Rose Simone"),
    ("Aaron Adam Adrian Alexander Andrew Anthony Benjamin Caleb Cameron Charles Christian Christopher "
     "Daniel David Dominic Edward Elijah Eric Ethan Evan Francis Gabriel George Henry Ian Isaac "
     "Jack Jacob James Jason John Jonathan Joseph Joshua Justin Kevin Lawrence Lucas Marcus Martin "
     "Matthew Michael Nathan Nicholas Noah Patrick Paul Peter Philip Richard Robert Samuel Scott "
     "Sean Simon Stephen Thomas Victor Vincent Walter Wesley William Zachary",
     "Alan Alexander Andrew Anthony Blake Charles Christopher David Dean Edward Elliott Francis "
     "George Grant Henry James Joseph Jude Lee Louis Mark Michael Paul Peter Ray Scott Thomas Wayne"),
    ("Avery Alex Bailey Cameron Casey Charlie Dakota Drew Eden Ellis Emerson Jamie Jesse Jordan "
     "Jules Kai Kendall Logan Morgan Parker Peyton Quinn Reese Riley Robin Rowan Sam Taylor Terry",
     "Ash Avery Blake Cameron Dale Elliott Finley Gray Harper Jordan Jude Lee Logan Morgan Quinn "
     "Reese Riley Robin River Sage Taylor Whitney"),
    "Adams Allen Anderson Armstrong Bailey Baker Banks Barnes Bell Bennett Brooks Brown Bryant "
    "Campbell Carter Chan Chen Clark Cole Collins Cook Cooper Crawford Cruz Davis Diaz Edwards "
    "Ellis Evans Fisher Flores Ford Foster Fox Freeman Garcia Gilbert Gonzalez Gordon Graham "
    "Grant Green Hall Harris Hayes Henderson Hill Hoffman Howard Hughes Hunt Jackson James Jenkins "
    "Johnson Jones Kelly Kim King Lee Lewis Lin Lopez Martin Martinez Mason Miller Mitchell Moore "
    "Morales Morris Murphy Nelson Nguyen Ortiz Owens Park Parker Patel Perry Phillips Powell Price "
    "Ramirez Reed Reyes Rivera Roberts Robinson Rodriguez Rogers Ross Russell Scott Shah Simmons "
    "Singh Smith Stewart Stone Taylor Thomas Thompson Torres Tran Turner Walker Ward Washington "
    "Watson White Williams Wilson Wong Wood Wright Young",
)
# Broad, overlapping cohorts supplement the all-ages pool above.
_BY_DECADE = {
    1960: ("Barbara Brenda Carol Cheryl Cynthia Deborah Donna Janet Karen Kathleen Kimberly "
           "Linda Lisa Lori Mary Nancy Pamela Sandra Sharon Susan Teresa",
           "Brian Bruce Carl Craig David Dennis Donald Douglas Gary Gregory Jeffrey Kenneth "
           "Keith Kevin Mark Michael Paul Robert Ronald Steven Timothy"),
    1970: ("Amy Angela Carrie Christine Cynthia Dawn Heather Jennifer Jessica Julie Kimberly "
           "Lisa Melissa Michelle Nicole Patricia Rebecca Shannon Stephanie Tracy",
           "Brian Christopher Daniel Eric Jason Jeffrey Jeremy John Joseph Kevin Mark Matthew "
           "Michael Richard Robert Scott Shawn Steven Timothy William"),
    1980: ("Amanda Amber Ashley Brittany Christina Crystal Danielle Elizabeth Emily Heather "
           "Jennifer Jessica Katherine Lauren Megan Melissa Nicole Rachel Sarah Stephanie",
           "Adam Andrew Brandon Brian Christopher Daniel David James Jason Joshua Justin Kyle "
           "Matthew Michael Nicholas Ryan Samuel Thomas Tyler Zachary"),
    1990: ("Alexandra Allison Amanda Amber Ashley Brianna Brittany Courtney Danielle Emily "
           "Hannah Jasmine Jessica Kayla Lauren Madison Megan Nicole Samantha Taylor",
           "Alexander Austin Brandon Cameron Cody Daniel Dylan Jacob Jordan Joshua Justin "
           "Matthew Michael Nathan Nicholas Ryan Tyler Zachary"),
    2000: ("Abigail Alyssa Ava Chloe Elizabeth Ella Emily Emma Grace Hailey Hannah Isabella "
           "Kayla Lily Madison Natalie Olivia Samantha Sarah Sophia Sydney",
           "Aiden Andrew Benjamin Caleb Dylan Elijah Ethan Gabriel Isaac Jacob Jayden Joshua "
           "Logan Lucas Mason Matthew Michael Nathan Noah Ryan Samuel"),
}
_SPANISH = _Names(
    ("Adriana Alejandra Ana Beatriz Camila Carolina Cecilia Claudia Daniela Diana Elena Fernanda "
     "Gabriela Isabel Laura Lucía María Natalia Paula Rosa Sofía Valeria Verónica",
     "Alejandra Andrea Beatriz Carolina Cristina Elena Isabel Lucía María Patricia Sofía Victoria"),
    ("Alejandro Andrés Antonio Carlos Daniel David Diego Eduardo Fernando Francisco Gabriel Javier "
     "Jesús Jorge José Juan Luis Manuel Marco Miguel Pablo Pedro Rafael Ricardo Santiago Víctor",
     "Alberto Alejandro Andrés Antonio Daniel Eduardo Enrique Javier José Luis Manuel Miguel Rafael"),
    ("Alex Andrea Ángel Ariel Cruz Dani Gael Noa Pau René Sol", "Ariel Cruz José María Paz René Sol"),
    "Aguilar Álvarez Arias Cabrera Castro Contreras Cortés Cruz Delgado Díaz Estrada Fernández "
    "Flores Fuentes García Gómez González Gutiérrez Hernández Herrera León López Luna Martínez "
    "Mendoza Morales Moreno Navarro Ortega Ortiz Pérez Ramírez Ramos Reyes Rivera Rodríguez "
    "Romero Ruiz Santos Serrano Soto Torres Vargas Vega",
)
_FRENCH = _Names(
    ("Alice Amélie Anne Audrey Camille Caroline Catherine Cécile Charlotte Claire Élodie Émilie "
     "Florence Isabelle Julie Léa Louise Manon Marie Nathalie Sophie Valérie",
     "Anne Camille Catherine Claire Élise Hélène Jeanne Louise Marie Rose Simone Sophie"),
    ("Adrien Alexandre Antoine Christophe Daniel David Éric Étienne François Gabriel Hugo Jean "
     "Julien Laurent Louis Luc Marc Mathieu Michel Nicolas Olivier Pascal Philippe Thomas",
     "André Antoine Charles François Henri Jacques Jean Louis Michel Paul Pierre René"),
    ("Alex Alix Camille Charlie Claude Dominique Morgan Noa Sacha", "Alix Camille Claude Dominique"),
    "Bernard Bouchard Caron Clément Dubois Dumont Dupont Fortin Gagnon Girard Lambert Laurent "
    "Lefebvre Leroy Martin Mercier Moreau Morin Pelletier Petit Richard Robert Roy Simon Tremblay",
)
_PORTUGUESE = _Names(
    ("Adriana Aline Ana Beatriz Bianca Camila Carolina Fernanda Gabriela Helena Isabel Júlia "
     "Laura Letícia Luana Mariana Paula Renata Roberta Vanessa",
     "Alice Beatriz Carolina Cristina Helena Isabel Luísa Maria Regina Vitória"),
    ("André Antônio Bruno Carlos Daniel Diego Eduardo Felipe Fernando Gabriel Guilherme João "
     "José Lucas Luiz Marcos Mateus Paulo Rafael Ricardo Rodrigo Thiago",
     "Augusto Antônio Carlos César Eduardo Henrique José Luiz Miguel Paulo Roberto"),
    ("Alex Ariel Dominique Gabriel Isa Luca Mika Rafa", "Ariel Cruz Gabriel José Luz Maria"),
    "Almeida Alves Barbosa Carvalho Costa Dias Ferreira Gomes Lima Lopes Machado Martins Mendes "
    "Monteiro Oliveira Pereira Ribeiro Rocha Rodrigues Santos Silva Soares Souza Teixeira",
)
_FILIPINO = _Names(
    ("Angela Anna Camille Christine Claire Diana Grace Janine Joanna Joy Karen Katrina Liza "
     "Maria Mariel Mary Nicole Patricia Rachel Rose Theresa",
     "Anne Claire Grace Jane Joy Louise Mae Marie Pearl Rose"),
    ("Adrian Angelo Anthony Carlo Christian Daniel Francis Gabriel James Jason John Jose Joshua "
     "Mark Michael Miguel Noel Patrick Paul Rafael Ramon Ryan Stephen Vincent",
     "Anthony Carlo Daniel David Francis James Joseph Luis Manuel Miguel Paul Vincent"),
    ("Alex Angel Ariel Chris Dani Francis Jamie Jessie Kai Sam", "Alex Angel Ariel Lee Rae Sam"),
    "Aguilar Aquino Bautista Castillo Cruz Domingo Enriquez Flores Garcia Gonzales Gutierrez "
    "Hernandez Lim Mendoza Mercado Navarro Perez Ramos Reyes Rivera Rosario Santos Tan Torres",
)
_ABROAD = (
    ("Toronto", "Ontario", "Canada", _ENGLISH),
    ("Vancouver", "British Columbia", "Canada", _ENGLISH),
    ("Calgary", "Alberta", "Canada", _ENGLISH),
    ("Montréal", "Quebec", "Canada", _FRENCH),
    ("London", "England", "United Kingdom", _ENGLISH),
    ("Glasgow", "Scotland", "United Kingdom", _ENGLISH),
    ("Sydney", "New South Wales", "Australia", _ENGLISH),
    ("Melbourne", "Victoria", "Australia", _ENGLISH),
    ("Guadalajara", "Jalisco", "Mexico", _SPANISH),
    ("Puebla", "Puebla", "Mexico", _SPANISH),
    ("Monterrey", "Nuevo León", "Mexico", _SPANISH),
    ("Tijuana", "Baja California", "Mexico", _SPANISH),
    ("Medellín", "Antioquia", "Colombia", _SPANISH),
    ("Cali", "Valle del Cauca", "Colombia", _SPANISH),
    ("Seville", "Andalusia", "Spain", _SPANISH),
    ("São Paulo", "São Paulo", "Brazil", _PORTUGUESE),
    ("Belo Horizonte", "Minas Gerais", "Brazil", _PORTUGUESE),
    ("Lyon", "Auvergne-Rhône-Alpes", "France", _FRENCH),
    ("Nantes", "Pays de la Loire", "France", _FRENCH),
    ("Manila", "Metro Manila", "Philippines", _FILIPINO),
    ("Cebu City", "Central Visayas", "Philippines", _FILIPINO),
)


def _origin(home: tuple[str, str, int]) -> tuple[str, str, str, _Names]:
    city, state, region = home
    move = secrets.randbelow(100)
    if move < 15:
        return secrets.choice(_ABROAD)
    if move < 30:
        city, state, _ = secrets.choice([p for p in _US if p[2] != region])
    elif move < 48:
        city, state, _ = secrets.choice([p for p in _US if p[2] == region and p[1] != state])
    elif move < 65:
        city = secrets.choice([c for c in _REGIONS[region][state] if c != city])
    # Otherwise, use the same hometown. Domestic name styles are independent of location.
    style = secrets.choice((_ENGLISH,) * 14 + (_SPANISH,) * 3 + (_FRENCH, _PORTUGUESE, _FILIPINO))
    return city, state, "United States", style


def _names(style: _Names, gender: str, year: int) -> tuple[str, str, str]:
    # Occasionally use a unisex name for either gender.
    if secrets.randbelow(12) == 11:
        firsts, middles = style.neutral
    else:
        firsts, middles = style.woman if gender == "Woman" else style.man
        if style is _ENGLISH and secrets.randbelow(3):
            decade = max(1960, min(2000, year // 10 * 10))
            firsts = _BY_DECADE[decade][0 if gender == "Woman" else 1]

    first = secrets.choice(firsts.split())
    stem = _letters(first)
    # Avoid repeated names, including accented variants and near-echoes
    # such as William Williams. Often pair a long first name with a short middle.
    choices = [name for name in middles.split() if _letters(name)[:4] != stem[:4]]
    if len(stem) >= 7 and secrets.randbelow(3):
        choices = [name for name in choices if len(name) <= 5] or choices
    middle = secrets.choice(choices)
    used = {stem[:4], _letters(middle)[:4]}
    surname = secrets.choice([name for name in style.family.split() if _letters(name)[:4] not in used])
    return first, middle, surname


# Sample different themes for variety. Each profile gets at least two interests
# related to its hobbies, with room for an unrelated interest or activity.
_THEMES = (
    (("Hiking", "Camping", "Backpacking", "Trail running"),
     ("National parks", "Mountains", "Trail maps", "Geology")),
    (("Birding", "Gardening", "Nature walks", "Beekeeping"),
     ("Wildlife", "Trees", "Botany", "Pollinators")),
    (("Kayaking", "Fishing", "Swimming", "Canoeing"),
     ("Marine life", "Rivers", "Lakes", "Boats")),
    (("Cooking", "Baking", "Grilling", "Bread making", "Pickling"),
     ("Food history", "Local markets", "Coffee", "World cuisines")),
    (("Knitting", "Sewing", "Weaving", "Quilting", "Crochet"),
     ("Textiles", "Fashion", "Folk art", "Vintage clothing")),
    (("Woodworking", "Pottery", "Furniture repair", "Model building"),
     ("Architecture", "Furniture design", "Ceramics", "Craftsmanship")),
    (("Sketching", "Photography", "Painting", "Printmaking"),
     ("Street art", "Illustration", "Art history", "Graphic design")),
    (("Guitar", "Piano", "Singing", "Drumming", "Songwriting"),
     ("Jazz", "Vinyl records", "Live music", "Folk music", "Rock music")),
    (("Running", "Cycling", "Climbing", "Tennis", "Playing soccer"),
     ("Baseball", "Basketball", "Track and field", "Sports history")),
    (("Reading", "Journaling", "Creative writing", "Book clubs"),
     ("Poetry", "Fantasy", "Mystery novels", "Science fiction")),
    (("Gaming", "Chess", "Board games", "Crosswords", "Sudoku"),
     ("Indie games", "Game design", "Strategy games", "Puzzles")),
    (("Stargazing", "Tinkering", "Coding", "Building PCs"),
     ("Astronomy", "Spaceflight", "Robotics", "Electronics")),
    (("Traveling", "Museum visits", "Walking tours", "Language study"),
     ("Ancient history", "Geography", "Archaeology", "Local history")),
    (("Film clubs", "Video editing", "Animation", "Acting"),
     ("Documentaries", "Classic films", "Movie scores", "Theater")),
)
_RNG = secrets.SystemRandom()


def _pastimes() -> tuple[tuple[str, ...], tuple[str, ...]]:
    themes = _RNG.sample(_THEMES, 3)
    hobbies = tuple(secrets.choice(group[0]) for group in themes[:2 + secrets.randbelow(2)])
    interests = tuple(secrets.choice(group[1]) for group in themes[:2 + secrets.randbelow(2)])
    return hobbies, interests


# Fictional sampling weights. Any set can be selected on any draft.
_NEOPRONOUNS = ("xe/xem", "ze/zir", "ze/hir", "ey/em")
PRONOUNS = ("she/her", "he/him", "they/them", "she/they", "he/they",
            "they/she", "they/he", *_NEOPRONOUNS, "it/its")


def _pronouns(gender: str) -> str:
    draw = secrets.randbelow(100)
    if draw < 86:
        return "she/her" if gender == "Woman" else "he/him"
    if draw < 92:
        return secrets.choice(("she/they", "they/she") if gender == "Woman"
                              else ("he/they", "they/he"))
    if draw < 98:
        return "they/them"
    return secrets.choice(_NEOPRONOUNS)


def make_profile(birthday: date) -> Profile:
    """Create a fictional US resident. Only the birth year informs name choice."""
    gender = secrets.choice(("Woman", "Man"))
    pronouns = _pronouns(gender)
    home = secrets.choice(_US)
    birth_city, birth_state, birth_country, style = _origin(home)
    first, middle, last = _names(style, gender, birthday.year)
    hobbies, interests = _pastimes()
    return Profile(first, middle, last, gender, home[0], home[1], birth_city, birth_state,
                   birth_country, hobbies, interests, pronouns)
