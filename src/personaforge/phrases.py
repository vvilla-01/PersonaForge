"""Small, offline vocabulary for phrases tied to several profile details."""

import secrets
from typing import TYPE_CHECKING, NamedTuple

from .careers import _CAREERS
from .pastimes import THEMES
from .studies import HANDLE_WORDS as STUDIES

if TYPE_CHECKING:
    from .identity import Identity
    from .profiles import Profile


class Combination(NamedTuple):
    kind: str
    words: tuple[str, ...]
    split: int  # Natural break between groups of words.


class _Activity(NamedTuple):
    verb: str                 # Maya runs
    invitation: str           # run with Maya
    modifier: str = ""        # the running baker
    product: str = ""         # cakes by Maya


# A verb, an invitation and a credit are not interchangeable. Leave a form
# empty if it would suggest something the profile does not say.
_ACTIVITIES = {
    "Hiking": _Activity("hikes", "hike", "hiking"),
    "Camping": _Activity("camps", "camp", "camping"),
    "Backpacking": _Activity("treks", "trek", "trekking"),
    "Trail running": _Activity("runs", "run", "running"),
    "Birding": _Activity("birds", "birding"),
    "Nature walks": _Activity("walks", "walk", "walking"),
    "Foraging": _Activity("forages", "forage", "foraging"),
    "Gardening": _Activity("gardens", "garden", "gardening"),
    "Herb gardening": _Activity("gardens", "garden", "gardening"),
    "Flower arranging": _Activity("", "flowers", "", "flowers"),
    "Growing vegetables": _Activity("gardens", "garden", "gardening"),
    "Kayaking": _Activity("paddles", "paddle", "paddling"),
    "Fishing": _Activity("fishes", "fish", "fishing"),
    "Swimming": _Activity("swims", "swim", "swimming"),
    "Canoeing": _Activity("paddles", "paddle", "paddling"),
    "Sailing": _Activity("sails", "sail", "sailing"),
    "Paddleboarding": _Activity("paddles", "paddle", "paddling"),
    "Cooking": _Activity("cooks", "cook", "cooking", "meals"),
    "Grilling": _Activity("grills", "grill", "grilling"),
    "Making pasta": _Activity("cooks", "pasta", "", "pasta"),
    "Bread making": _Activity("bakes", "bake", "baking", "bread"),
    "Baking": _Activity("bakes", "bake", "baking", "bakes"),
    "Cake decorating": _Activity("", "cakes", "", "cakes"),
    "Pie baking": _Activity("bakes", "bake", "baking", "pies"),
    "Chocolate making": _Activity("", "chocolate", "", "chocolates"),
    "Making pastries": _Activity("bakes", "bake", "baking", "pastries"),
    "Coffee roasting": _Activity("roasts", "coffee", "", "coffee"),
    "Latte art": _Activity("", "coffee", "", "lattes"),
    "Tea tasting": _Activity("", "tea"),
    "Home brewing": _Activity("brews", "brew", "brewing", "brews"),
    "Café hopping": _Activity("", "coffee"),
    "Knitting": _Activity("knits", "knit", "knitting", "knits"),
    "Sewing": _Activity("sews", "sew", "sewing", "stitches"),
    "Weaving": _Activity("weaves", "weave", "weaving"),
    "Quilting": _Activity("quilts", "quilt", "quilting", "quilts"),
    "Crochet": _Activity("crochets", "crochet", "", "crochet"),
    "Embroidery": _Activity("stitches", "stitch", "", "stitches"),
    "Woodworking": _Activity("builds", "build", "", "woodwork"),
    "Upcycling": _Activity("upcycles", "upcycle"),
    "Wood carving": _Activity("carves", "carve", "", "carvings"),
    "Sketching": _Activity("draws", "draw", "drawing", "sketches"),
    "Painting": _Activity("paints", "paint", "painting", "art"),
    "Printmaking": _Activity("", "", "", "prints"),
    "Digital art": _Activity("draws", "art", "", "art"),
    "Drawing comics": _Activity("draws", "draw", "drawing", "comics"),
    "Painting murals": _Activity("paints", "paint", "painting", "murals"),
    "Photography": _Activity("snaps", "photos", "", "photos"),
    "Film photography": _Activity("snaps", "photos", "", "photos"),
    "Photo editing": _Activity("edits", "editing", "", "edits"),
    "Photo walks": _Activity("snaps", "photos", "", "photos"),
    "Taking portraits": _Activity("", "portraits", "", "portraits"),
    "Guitar": _Activity("", "guitar"),
    "Piano": _Activity("", "piano"),
    "Singing": _Activity("sings", "sing", "singing"),
    "Drumming": _Activity("drums", "drum", "drumming"),
    "Songwriting": _Activity("writes", "songs", "", "songs"),
    "Playing violin": _Activity("", "violin"),
    "Music production": _Activity("", "music", "", "music"),
    "DJing": _Activity("mixes", "music", "", "mixes"),
    "Making beats": _Activity("", "beats", "", "beats"),
    "Mixing music": _Activity("mixes", "music", "", "mixes"),
    "Running": _Activity("runs", "run", "running"),
    "Cycling": _Activity("rides", "ride", "cycling"),
    "Climbing": _Activity("climbs", "climb", "climbing"),
    "Weight training": _Activity("lifts", "lift", "lifting"),
    "Yoga": _Activity("", "yoga"),
    "Pilates": _Activity("", "pilates"),
    "Tennis": _Activity("", "tennis"),
    "Playing soccer": _Activity("", "soccer"),
    "Playing volleyball": _Activity("", "volleyball"),
    "Pickup basketball": _Activity("hoops", "hoops"),
    "Pickleball": _Activity("", "pickleball"),
    "Reading": _Activity("reads", "read", "bookish"),
    "Book clubs": _Activity("reads", "books", "bookish"),
    "Library visits": _Activity("", "books", "bookish"),
    "Reading comics": _Activity("reads", "comics", "bookish"),
    "Collecting books": _Activity("", "books", "bookish"),
    "Audiobooks": _Activity("", "books", "bookish"),
    "Journaling": _Activity("writes", "journal", "writing"),
    "Creative writing": _Activity("writes", "write", "writing", "words"),
    "Blogging": _Activity("blogs", "blog", "blogging", "posts"),
    "Writing poetry": _Activity("writes", "poetry", "writing", "poems"),
    "Screenwriting": _Activity("writes", "write", "", "scripts"),
    "Gaming": _Activity("games", "game", "gaming"),
    "Chess": _Activity("", "chess"),
    "Board games": _Activity("", "games"),
    "Trivia nights": _Activity("", "trivia"),
    "Jigsaw puzzles": _Activity("", "puzzles"),
    "Tinkering": _Activity("tinkers", "tinker", "tinkering"),
    "Coding": _Activity("codes", "code", "coding", "code"),
    "Building PCs": _Activity("builds", "build", "", "builds"),
    "3D printing": _Activity("prints", "", "", "prints"),
    "Building robots": _Activity("builds", "robots", "", "robots"),
    "Traveling": _Activity("travels", "travel", "traveling"),
    "Walking tours": _Activity("walks", "walk", "walking"),
    "Video editing": _Activity("edits", "editing", "", "edits"),
    "Animation": _Activity("animates", "animate", "", "animation"),
    "Making short films": _Activity("films", "film", "", "films"),
    "Watching movies": _Activity("", "movies"),
    "Movie marathons": _Activity("", "movies"),
    "Acting": _Activity("acts", "acting"),
    "Dance classes": _Activity("dances", "dance", "dancing"),
    "Salsa dancing": _Activity("dances", "salsa", "dancing"),
    "Pottery": _Activity("", "pottery", "", "pots"),
    "Jewelry making": _Activity("", "jewelry", "", "jewelry"),
    "Candle making": _Activity("", "candles", "", "candles"),
    "Calligraphy": _Activity("", "lettering", "", "lettering"),
    "Origami": _Activity("folds", "origami", "", "origami"),
    "Card making": _Activity("", "cards", "", "cards"),
    "Stargazing": _Activity("", "stars"),
    "Astrophotography": _Activity("", "stars", "", "photos"),
    "Dog walking": _Activity("walks", "walk"),
    "Horse riding": _Activity("rides", "ride", "riding"),
    "Pet photography": _Activity("snaps", "pets", "", "photos"),
    "Motorcycling": _Activity("rides", "ride", "riding"),
    "Thrifting": _Activity("thrifts", "thrift", "thrifting"),
    "Miniature painting": _Activity("paints", "paint", "painting"),
    "Flying drones": _Activity("flies", "drones"),
    "Podcasting": _Activity("podcasts", "podcasts"),
    "Audio editing": _Activity("edits", "", "", "edits"),
    "Golf": _Activity("golfs", "golf", "golfing"),
    "Bowling": _Activity("bowls", "bowl", "bowling"),
    "Skiing": _Activity("skis", "ski", "skiing"),
    "Snowboarding": _Activity("rides", "ride", "snowboarding"),
    "Ice skating": _Activity("skates", "skate", "skating"),
    "Meditation": _Activity("meditates", "meditate"),
    "Fitness walking": _Activity("walks", "walk", "walking"),
    "Investing": _Activity("invests", "invest"),
    "Data visualization": _Activity("", "data", "", "charts"),
    "Fashion blogging": _Activity("blogs", "style", "", "style"),
    "Makeup artistry": _Activity("", "makeup", "", "makeup"),
    "Nail art": _Activity("", "nails", "", "nails"),
}

_ROLES = {
    "Barista": "barista", "Baker": "baker", "Line cook": "cook", "Chef": "chef",
    "Landscaper": "landscaper", "Florist": "florist", "Tailor": "tailor", "Carpenter": "carpenter",
    "Plumber": "plumber", "Welder": "welder", "Automotive technician": "mechanic",
    "Machinist": "machinist", "Bus driver": "busdriver", "Bookkeeper": "bookkeeper",
    "Veterinary technician": "vettech", "Registered nurse": "nurse", "Paramedic": "paramedic",
    "Paralegal": "paralegal", "Web developer": "webdev", "Software developer": "dev",
    "Accountant": "accountant", "Graphic designer": "designer", "Photographer": "photog",
    "Film editor": "filmeditor", "Sound technician": "soundtech", "Journalist": "journalist",
    "Copy editor": "copyeditor", "Elementary school teacher": "teacher",
    "Music teacher": "teacher", "History teacher": "teacher", "Civil engineer": "engineer",
    "Mechanical engineer": "engineer", "Architect": "architect", "Park ranger": "ranger",
    "Wildlife biologist": "biologist", "Forester": "forester", "Librarian": "librarian",
    "Museum curator": "curator", "School counselor": "counselor", "Nurse practitioner": "nurse",
    "Occupational therapist": "therapist", "Attorney": "lawyer", "Family physician": "doctor",
    "Pediatrician": "doctor", "Dentist": "dentist", "University professor": "professor",
    "Research physicist": "physicist", "Licensed practical nurse": "nurse",
    "Pharmacy technician": "pharmtech", "Emergency medical technician": "emt",
    "Dietitian": "dietitian", "Physical therapist": "therapist", "Pharmacist": "pharmacist",
    "General surgeon": "surgeon", "Preschool teacher": "teacher",
    "Special education teacher": "teacher", "Math teacher": "teacher",
    "Science teacher": "teacher", "Art teacher": "teacher",
    "Physical education teacher": "teacher", "English teacher": "teacher",
    "School principal": "principal", "Mental health counselor": "counselor",
    "Marriage and family therapist": "therapist", "Court clerk": "courtclerk",
    "Mediator": "mediator", "Fundraiser": "fundraiser", "Bank teller": "bankteller",
    "Actuary": "actuary", "Economist": "economist", "Recruiter": "recruiter",
    "Bricklayer": "bricklayer", "Tile setter": "tilesetter", "Glazier": "glazier",
    "Aircraft mechanic": "mechanic", "Diesel mechanic": "mechanic",
    "Motorcycle mechanic": "mechanic", "Bicycle mechanic": "mechanic",
    "Elevator mechanic": "mechanic", "Jeweler": "jeweler", "Truck driver": "trucker",
    "Deckhand": "deckhand", "Ship captain": "captain", "Ranch hand": "ranchhand",
    "Commercial fisher": "fisher", "Bartender": "bartender", "Butcher": "butcher",
    "School cafeteria cook": "cook", "Hotel concierge": "concierge", "Tour guide": "tourguide",
    "Pet groomer": "petgroomer", "Nail technician": "nailtech", "Astronomer": "astronomer",
    "Geologist": "geologist", "Cartographer": "mapmaker", "Materials scientist": "scientist",
    "Computer research scientist": "scientist", "User interface designer": "designer",
    "Data scientist": "scientist", "Aerospace engineer": "engineer",
    "Electrical engineer": "engineer", "Computer hardware engineer": "engineer",
    "Environmental engineer": "engineer", "Industrial engineer": "engineer",
    "Mechanical drafter": "drafter", "Archivist": "archivist", "Exhibit designer": "designer",
    "Animator": "animator", "Fashion designer": "designer", "Interior designer": "designer",
    "Actor": "actor", "Composer": "composer", "Radio host": "radiohost",
    "Technical writer": "writer", "Soccer coach": "coach", "Sports referee": "referee",
    "Lifeguard": "lifeguard",
}


# Match both sides of a phrase. Playing an instrument alone says nothing
# about the genre, and liking jazz does not imply playing an instrument.
_PAIRS = (
    (("Reading", "Book clubs"), "reads", {
        "Science fiction": "scifi", "Mystery novels": "mysteries", "Fantasy": "fantasy",
        "Poetry": "poetry", "Memoirs": "memoirs", "Graphic novels": "comics",
        "Historical fiction": "histfic", "Short stories": "stories",
    }),
    (("Creative writing",), "writes", {
        "Poetry": "poetry", "Short stories": "stories", "Science fiction": "scifi",
        "Fantasy": "fantasy", "Creative nonfiction": "nonfiction",
    }),
    (("Guitar", "Piano", "Drumming", "Playing violin"), "plays", {
        "Jazz": "jazz", "Folk music": "folk", "Rock music": "rock", "Blues": "blues",
    }),
    (("Singing",), "sings", {"Jazz": "jazz", "Blues": "blues", "Soul music": "soul"}),
    (("Gaming",), "plays", {"Indie games": "indies", "Retro games": "retro"}),
    (("Watching movies", "Film clubs", "Movie marathons"), "watches", {
        "Documentaries": "docs", "Classic films": "classics", "Science fiction": "scifi",
    }),
    (("Baking", "Bread making"), "bakes", {"Sourdough": "sourdough"}),
    (("Baking", "Making pastries"), "bakes", {"Desserts": "sweets"}),
    (("Photography", "Film photography"), "shoots", {
        "Portraits": "portraits", "Landscapes": "landscapes", "Street photography": "street",
    }),
    (("Running",), "runs", {"Marathons": "marathons"}),
)

# Compact nouns for two different themes, e.g. coffee and code.
_TOPICS = {
    "Hiking": "hikes", "Camping": "campfires", "Trail maps": "trails", "Mountains": "peaks",
    "Birding": "birds", "Beekeeping": "bees", "Gardening": "plants", "Botany": "plants",
    "Wildflowers": "flowers", "Sailing": "sails", "Kayaking": "kayaks", "Fishing": "fish",
    "Making pasta": "pasta", "Cooking": "food", "Herbs and spices": "spice",
    "Bread making": "bread", "Pie baking": "pie", "Chocolate making": "chocolate",
    "Desserts": "sweets", "Baking": "bakes", "Coffee": "coffee", "Tea culture": "tea",
    "Tea tasting": "tea", "Espresso": "espresso", "Home brewing": "brews", "Latte art": "lattes",
    "Knitting": "yarn", "Sewing": "thread", "Quilting": "quilts", "Woodworking": "wood",
    "Painting": "paint", "Sketching": "sketches", "Digital art": "art", "Illustration": "art",
    "Photography": "photos", "Film photography": "film", "Vintage cameras": "cameras",
    "Guitar": "guitars", "Piano": "keys", "Jazz": "jazz", "Blues": "blues", "Live music": "music",
    "Vinyl records": "vinyl", "Making beats": "beats", "Running": "runs", "Cycling": "bikes",
    "Yoga": "yoga", "Baseball": "baseball", "Tennis": "tennis", "Reading": "books",
    "Book clubs": "books", "Reading comics": "comics", "Science fiction": "scifi", "Poetry": "poetry",
    "Creative writing": "words", "Journaling": "journals", "Gaming": "games", "Chess": "chess",
    "Retro games": "pixels", "Puzzles": "puzzles", "Trivia nights": "trivia", "Sudoku": "sudoku",
    "Coding": "code", "Open source": "code", "Building robots": "robots", "Electronics": "circuits",
    "Museum visits": "museums", "Road trips": "roads", "Geography": "maps", "Traveling": "travel",
    "Watching movies": "movies", "Classic films": "films", "Animation": "toons", "Comedy": "comedy",
    "Pottery": "clay", "Candle making": "candles", "Calligraphy": "ink", "Stationery": "paper",
    "Origami": "origami", "Stargazing": "stars", "Astronomy": "space", "Dog walking": "dogs",
    "Classic cars": "cars", "Motorcycles": "bikes", "Antiques": "antiques", "Model trains": "trains",
    "Aviation": "planes", "Podcasts": "podcasts", "Golf": "golf", "Skiing": "skis", "Darts": "darts",
    "Statistics": "stats", "Fashion": "fashion", "Makeup artistry": "makeup", "Nail art": "nails",
}
_THEME = {label: n for n, (hobbies, interests) in enumerate(THEMES)
          for label in (*hobbies, *interests)}
_QUALIFICATIONS = {(job.profession, level) for job in _CAREERS for level in job.education}
_WORK_HOBBIES = {(job.profession, hobby) for job in _CAREERS for hobby, _ in job.pairings}


def choose(profile: "Profile | Identity", name: str, last: str, initials: str,
           prefix: str, suffix: str, home: str, birth: str) -> Combination | None:
    """Give each available pattern one draw, regardless of vocabulary size."""
    options: dict[str, list[Combination]] = {}

    def add(kind: str, split: int, *words: str) -> None:
        if (all(words) and len(set(words)) == len(words)
                and 7 <= sum(map(len, words)) <= 19):
            options.setdefault(kind, []).append(Combination(kind, words, split))

    role = _ROLES.get(profile.profession)
    for hobby in profile.hobbies:
        act = _ACTIVITIES.get(hobby)
        if not act:
            continue
        if act.verb:
            add("local", 2, name, act.verb, home)
            for tag in (last, name):
                add("title", 2, prefix, tag, act.verb)
            add("suffix", 2, last, suffix, act.verb)
        for signature in ((name, last[0]), (initials,)):
            add("by", 1, act.product, "by", *signature)
            add("with", 1, act.invitation, "with", *signature)
        if role and (profile.profession, hobby) not in _WORK_HOBBIES:
            add("role", 2, "the", act.modifier, role)

    for hobbies, verb, objects in _PAIRS:
        if any(h in profile.hobbies for h in hobbies):
            for interest in profile.interests:
                if interest in objects:
                    add("pair", 1, name, verb, objects[interest])

    study = STUDIES.get(profile.education)
    degrees = ("Associate degree in ", "Bachelor", "Master’s degree in ", "Ph.D. in ")
    if (study and (profile.profession, profile.education) in _QUALIFICATIONS
            and profile.education.startswith(degrees)):
        degree = "phd" if profile.education.startswith("Ph.D.") else "grad"
        for field in study.field:
            add("study", 1, name, field, degree)

    for tag in (name, initials):
        add("route", 3, birth, "to", home, tag)

    topics = [label for label in (*profile.hobbies, *profile.interests) if label in _TOPICS]
    for a in topics:
        for b in topics:
            if _THEME[a] != _THEME[b]:
                add("interests", 3, _TOPICS[a], "and", _TOPICS[b], initials)

    if not options:
        return None
    return secrets.choice([secrets.choice(group) for group in options.values()])
