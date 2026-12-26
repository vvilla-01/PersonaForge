"""Fictional profiles assembled locally. No lookups or saved user preferences."""

import secrets
import unicodedata
from bisect import bisect_left, bisect_right
from dataclasses import dataclass
from datetime import date
from itertools import accumulate

from .careers import career_for, name_parts
from .naming import name_for
from .postal_abroad import postal_codes
from .zip_codes import cities, weight, zip_codes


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


# Keep state groupings independent of place names. Many U.S. towns share a name.
_STATES = (
    ("Connecticut", "Maine", "Massachusetts", "New Hampshire", "Rhode Island", "Vermont",
     "New York", "New Jersey", "Pennsylvania"),
    ("Delaware", "Maryland", "Virginia", "West Virginia", "North Carolina", "South Carolina",
     "Georgia", "Florida", "District of Columbia"),
    ("Tennessee", "Kentucky", "Alabama", "Mississippi", "Louisiana", "Arkansas", "Oklahoma",
     "Texas"),
    ("Ohio", "Michigan", "Indiana", "Illinois", "Wisconsin", "Minnesota"),
    ("North Dakota", "South Dakota", "Nebraska", "Kansas", "Iowa", "Missouri"),
    ("Montana", "Wyoming", "Colorado", "New Mexico", "Arizona", "Utah", "Nevada"),
    ("Alaska", "Washington", "Oregon", "Idaho", "California", "Hawaii"),
)
_REGIONS = tuple({state: cities(state) for state in group} for group in _STATES)
_US = tuple((city, state, region) for region, group in enumerate(_REGIONS)
            for state, towns in group.items() for city in towns)
_TOTALS = {state: tuple(accumulate(weight(city, state) for city in towns))
           for group in _REGIONS for state, towns in group.items()}


def _within(state: str, region: int, exclude: str = "") -> str:
    """One bounded draw, skipping the current city's whole weight if moving."""
    towns = _REGIONS[region][state]
    totals = _TOTALS[state]
    if len(towns) == 1:
        return towns[0]
    skip = weight(exclude, state) if exclude else 0
    draw = secrets.randbelow(totals[-1] - skip)
    if exclude and draw >= totals[bisect_left(towns, exclude)] - skip:
        draw += skip
    return towns[bisect_right(totals, draw)]


def _location(near: int | None = None, exclude: str = "", *, far: bool = False) -> tuple[str, str, int]:
    """Select a weighted state and then a town without scanning every location."""
    choices = [(s, i) for i, group in enumerate(_STATES)
               if near is None or (i == near) != far for s in group if s != exclude]
    totals = tuple(accumulate(_TOTALS[s][-1] for s, _ in choices))
    state, region = choices[bisect_right(totals, secrets.randbelow(totals[-1]))]
    return _within(state, region), state, region


_PLACE_TOKENS = {
    ("Albuquerque", "New Mexico"): "abq",
    ("Atlanta", "Georgia"): "atl",
    ("Austin", "Texas"): "atx",
    ("Baltimore", "Maryland"): "bmore",
    ("Belo Horizonte", "Minas Gerais"): "bh",
    ("Birmingham", "Alabama"): "bham",
    ("Boston", "Massachusetts"): "bos",
    ("Bowling Green", "Kentucky"): "bg",
    ("Charlotte", "North Carolina"): "clt",
    ("Chattanooga", "Tennessee"): "chatt",
    ("Chicago", "Illinois"): "chi",
    ("Cincinnati", "Ohio"): "cincy",
    ("Cleveland", "Ohio"): "cle",
    ("Colorado Springs", "Colorado"): "cos",
    ("Corpus Christi", "Texas"): "corpus",
    ("Dallas", "Texas"): "dal",
    ("Denver", "Colorado"): "den",
    ("Detroit", "Michigan"): "det",
    ("Fort Collins", "Colorado"): "foco",
    ("Fort Lauderdale", "Florida"): "ftl",
    ("Grand Rapids", "Michigan"): "gr",
    ("Guadalajara", "Jalisco"): "gdl",
    ("Houston", "Texas"): "htx",
    ("Indianapolis", "Indiana"): "indy",
    ("Jacksonville", "Florida"): "jax",
    ("Kansas City", "Missouri"): "kc",
    ("Las Vegas", "Nevada"): "vegas",
    ("Los Angeles", "California"): "la",
    ("Minneapolis", "Minnesota"): "mpls",
    ("New Orleans", "Louisiana"): "nola",
    ("New York", "New York"): "nyc",
    ("Oklahoma City", "Oklahoma"): "okc",
    ("Overland Park", "Kansas"): "op",
    ("Philadelphia", "Pennsylvania"): "philly",
    ("Phoenix", "Arizona"): "phx",
    ("Pittsburgh", "Pennsylvania"): "pgh",
    ("Portland", "Oregon"): "pdx",
    ("Sacramento", "California"): "sac",
    ("Salt Lake City", "Utah"): "slc",
    ("San Antonio", "Texas"): "satx",
    ("San Diego", "California"): "sd",
    ("San Francisco", "California"): "sf",
    ("San Jose", "California"): "sj",
    ("Seattle", "Washington"): "sea",
    ("St. Louis", "Missouri"): "stl",
    ("Tallahassee", "Florida"): "tally",
    ("Virginia Beach", "Virginia"): "vb",
    ("Washington", "District of Columbia"): "dc",
}


def _letters(value: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", value.casefold()) if "a" <= c <= "z")


def place_token(city: str, state: str) -> str:
    """Return a short ASCII handle fragment, with no punctuation or whitespace."""
    if (city, state) in _PLACE_TOKENS:
        return _PLACE_TOKENS[city, state]
    token = _letters(city)
    if len(token) > 12:
        initials = "".join(_letters(word)[:1] for word in city.split())
        token = initials if len(initials) >= 2 else token[:10]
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
        city, state, _ = _location(region, far=True)
    elif move < 48:
        city, state, _ = _location(region, exclude=state)
    elif move < 65:
        city = _within(state, region, exclude=city)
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
    home = _location()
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
