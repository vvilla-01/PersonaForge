"""Fictional profiles assembled locally. No lookups or saved user preferences."""

import secrets
import unicodedata
from dataclasses import dataclass
from datetime import date

from .careers import career_for, name_parts
from .naming import name_for
from .postal_abroad import postal_codes
from .zip_codes import zip_codes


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
    prefix: str = ""
    suffix: str = ""
    profession: str = ""
    education: str = ""
    residence_zip: str = ""
    birth_zip: str = ""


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


_ABROAD = (
    ("Toronto", "Ontario", "Canada"),
    ("Vancouver", "British Columbia", "Canada"),
    ("Calgary", "Alberta", "Canada"),
    ("Montréal", "Quebec", "Canada"),
    ("London", "England", "United Kingdom"),
    ("Glasgow", "Scotland", "United Kingdom"),
    ("Sydney", "New South Wales", "Australia"),
    ("Melbourne", "Victoria", "Australia"),
    ("Guadalajara", "Jalisco", "Mexico"),
    ("Puebla", "Puebla", "Mexico"),
    ("Monterrey", "Nuevo León", "Mexico"),
    ("Tijuana", "Baja California", "Mexico"),
    ("Medellín", "Antioquia", "Colombia"),
    ("Cali", "Valle del Cauca", "Colombia"),
    ("Seville", "Andalusia", "Spain"),
    ("São Paulo", "São Paulo", "Brazil"),
    ("Belo Horizonte", "Minas Gerais", "Brazil"),
    ("Lyon", "Auvergne-Rhône-Alpes", "France"),
    ("Nantes", "Pays de la Loire", "France"),
    ("Manila", "Metro Manila", "Philippines"),
    ("Cebu City", "Central Visayas", "Philippines"),
)


def _origin(home: tuple[str, str, int]) -> tuple[str, str, str]:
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
    return city, state, "United States"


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


def _pastimes(related: tuple[str, ...] = ()) -> tuple[tuple[str, ...], tuple[str, ...]]:
    # Sometimes connect one hobby to work. Use different themes for the
    # remaining hobbies so the profession never defines the whole profile.
    tie = secrets.choice(related) if related and secrets.randbelow(3) == 0 else None
    if tie:
        theme = next(group for group in _THEMES if tie in group[0])
        themes = _RNG.sample([group for group in _THEMES if group != theme], 2)
        themes.insert(secrets.randbelow(2), theme)
    else:
        themes = _RNG.sample(_THEMES, 3)
    hobbies = tuple(tie if tie in group[0] else secrets.choice(group[0])
                    for group in themes[:2 + secrets.randbelow(2)])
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


def age_on(birthday: date, today: date) -> int:
    return today.year - birthday.year - ((today.month, today.day) < (birthday.month, birthday.day))


def _postal_pair(city: str, state: str, birth_city: str, birth_state: str,
                 birth_country: str) -> tuple[str, str]:
    """Choose locations once. A shared hometown uses the same code in both rows."""
    home = secrets.choice(zip_codes(city, state))
    if birth_country == "United States":
        if (city, state) == (birth_city, birth_state):
            return home, home
        codes = zip_codes(birth_city, birth_state)
    else:
        codes = postal_codes(birth_city, birth_state, birth_country)
    return home, secrets.choice(codes) if codes else ""


def make_profile(birthday: date, *, today: date | None = None) -> Profile:
    """Create a fictional US resident. Choose names by birthplace and generation."""
    gender = secrets.choice(("Woman", "Man"))
    pronouns = _pronouns(gender)
    home = secrets.choice(_US)
    birth_city, birth_state, birth_country = _origin(home)
    residence_zip, birth_zip = _postal_pair(home[0], home[1], birth_city, birth_state, birth_country)
    first, middle, last = name_for(birth_city, birth_state, birth_country, gender, birthday.year)
    age = age_on(birthday, today or date.today())
    job = career_for(age)
    education = secrets.choice(job.education)
    prefix, suffix = name_parts(gender, age, job.profession, education)
    if birth_country not in ("United States", "Canada", "Philippines"):
        suffix = ""
    hobbies, interests = _pastimes(job.hobbies)
    return Profile(first, middle, last, gender, home[0], home[1], birth_city, birth_state,
                   birth_country, hobbies, interests, pronouns, prefix, suffix,
                   job.profession, education, residence_zip, birth_zip)
