"""Short, fictional handles. Never consult a website or derive a password here."""

import secrets
import unicodedata
from typing import TYPE_CHECKING
from datetime import date

from .profiles import Profile, place_token

if TYPE_CHECKING:
    from .identity import Identity


# Familiar short forms are optional. Never guess a nickname by cutting off
# arbitrary characters, especially for multipart or transliterated names.
_SHORT = {
    "abigail": "abby", "alexander": "alex", "alexandra": "alex", "allison": "alli",
    "andrew": "andy drew", "anthony": "tony", "benjamin": "ben benji",
    "catherine": "cath kate", "charles": "charlie", "christopher": "chris",
    "christina": "chris tina", "daniel": "dan danny", "david": "dave",
    "deborah": "deb", "douglas": "doug", "edward": "ed eddie",
    "elizabeth": "liz beth lizzy", "emily": "em", "gabriel": "gabe",
    "gabriela": "gabi", "isabella": "izzy bella", "jacob": "jake",
    "james": "jim jimmy", "jennifer": "jen jenny", "jessica": "jess",
    "jonathan": "jon", "joseph": "joe joey", "joshua": "josh",
    "katherine": "kate katie", "kimberly": "kim", "kristin": "kris",
    "margaret": "maggie meg", "matthew": "matt", "melissa": "mel",
    "michael": "mike", "michelle": "shelly", "nathan": "nate",
    "nicholas": "nick", "nicolas": "nico", "olivia": "liv",
    "patricia": "pat", "patrick": "pat", "rebecca": "becca",
    "richard": "rich rick", "robert": "rob bobby", "samantha": "sam",
    "samuel": "sam", "stephanie": "steph", "steven": "steve",
    "susan": "sue", "thomas": "tom", "timothy": "tim",
    "victoria": "vic tori", "william": "will bill", "zachary": "zach",
}
# Each word can follow a name or initials, e.g. "maya.draws", "ajvinyl".
_THEMES = {
    "hiking": "hikes trails", "camping": "camps outdoors", "backpacking": "treks",
    "trail running": "trails runs", "national parks": "parks", "mountains": "peaks",
    "trail maps": "trails maps", "geology": "rocks",
    "birding": "birds birding", "gardening": "grows gardens", "nature walks": "walks",
    "beekeeping": "bees honey", "wildlife": "wildlife", "trees": "trees",
    "botany": "plants", "pollinators": "bees",
    "kayaking": "paddles", "fishing": "fishing", "swimming": "swims", "canoeing": "canoe",
    "marine life": "ocean", "rivers": "river", "lakes": "lakes", "boats": "boats",
    "cooking": "cooks eats", "baking": "bakes", "grilling": "grills bbq",
    "bread making": "bread bakes", "pickling": "pickles", "food history": "foodie",
    "local markets": "markets", "coffee": "coffee brews", "world cuisines": "eats foodie",
    "knitting": "knits", "sewing": "sews", "weaving": "weaves", "quilting": "quilts",
    "crochet": "crochet yarn", "textiles": "threads", "fashion": "style",
    "folk art": "folkart", "vintage clothing": "vintage",
    "woodworking": "woodworks", "pottery": "clay pottery", "furniture repair": "fixes",
    "model building": "builds models", "architecture": "arch", "furniture design": "design",
    "ceramics": "clay ceramics", "craftsmanship": "crafts",
    "sketching": "sketches draws", "photography": "frames photos", "painting": "paints",
    "printmaking": "prints", "street art": "murals", "illustration": "draws",
    "art history": "gallery", "graphic design": "designs studio",
    "guitar": "guitar riffs", "piano": "keys piano", "singing": "sings vocals",
    "drumming": "drums beats", "songwriting": "songs lyrics", "jazz": "jazz",
    "vinyl records": "vinyl", "live music": "gigs music", "folk music": "folk",
    "rock music": "rocks",
    "running": "runs miles", "cycling": "rides bikes", "climbing": "climbs",
    "tennis": "tennis", "playing soccer": "soccer", "baseball": "baseball",
    "basketball": "hoops", "track and field": "track", "sports history": "sports",
    "reading": "reads books", "journaling": "notes journal", "creative writing": "writes",
    "book clubs": "books reads", "poetry": "writes poems", "fantasy": "fantasy",
    "mystery novels": "mysteries", "science fiction": "scifi",
    "gaming": "plays games", "chess": "chess", "board games": "dice games",
    "crosswords": "crosswords", "sudoku": "sudoku", "indie games": "indie games",
    "game design": "gamedev", "strategy games": "strategy", "puzzles": "puzzles",
    "stargazing": "stars", "tinkering": "makes tinkers", "coding": "codes dev",
    "building pcs": "builds tech", "astronomy": "astro stars", "spaceflight": "space orbit",
    "robotics": "robots", "electronics": "tech circuits",
    "traveling": "travels roams", "museum visits": "museums", "walking tours": "walks",
    "language study": "languages", "ancient history": "history", "geography": "maps",
    "archaeology": "relics", "local history": "history",
    "film clubs": "films cinema", "video editing": "edits video", "animation": "animates",
    "acting": "acts stage", "documentaries": "docs", "classic films": "cinema movies",
    "movie scores": "scores", "theater": "stage theater",
}
# Paired sets keep aliases coherent even when a handle uses no biographical data.
_ALIASES = (
    ("blue silver red copper golden little quiet sleepy lucky cedar willow north winter",
     "fox sparrow otter finch bear jay owl wolf wren badger deer hare"),
    ("afterhours midnight indie retro sunday analog lazy electric velvet neon evening",
     "radio vinyl rhythm synth stereo echo soul sound groove tapes"),
    ("slow morning tiny sunday iced sweet daily extra double honey vanilla cozy",
     "brew coffee latte espresso mocha toast waffle chai matcha"),
    ("lunar amber blue neon faded dusk retro hidden violet cloudy pixel cosmic misty",
     "orbit skyline sunset sky comet nova glow moon haze horizon"),
    ("pine west north east silver wild rocky misty cedar oak willow sunset green timber",
     "ridge creek trail lake summit coast canyon grove falls valley bay"),
    ("tiny paper pocket lost quiet blank blue little ink vintage midnight random",
     "pages notes pencil notebook studio canvas sketches prints postcards"),
)
_TRANSLIT = str.maketrans({"ø": "o", "ł": "l", "đ": "d", "ð": "d",
                           "þ": "th", "æ": "ae", "œ": "oe", "ı": "i"})


def _letters(text: str) -> str:
    text = unicodedata.normalize("NFKD", text.casefold().translate(_TRANSLIT))
    return "".join(c for c in text if "a" <= c <= "z")


def _alias() -> tuple[str, str]:
    left, right = secrets.choice(_ALIASES)
    return secrets.choice(left.split()), secrets.choice(right.split())


def _words(p: Profile | Identity, style: int) -> tuple[str, ...]:
    first, middle, last = map(_letters, (p.first, p.middle, p.last))
    if not first or not middle or not last:
        return _alias()
    name = first
    if first in _SHORT and secrets.randbelow(2):
        name = secrets.choice(_SHORT[first].split())
    initials = first[0] + middle[0] + last[0]
    pair = first[0] + last[0]
    if style < 34:
        return secrets.choice(((name, last), (name, last[0]), (first[0], last),
                               (first[0] + middle[0], last), (last, first[0]),
                               (name, middle[0] + last[0]), (name, middle)))
    if style < 50:
        return (secrets.choice((name, name, last, initials, pair)),)
    if style < 62:
        return secrets.choice((("its", name), ("hey", name), ("just", name),
                               ("thisis", name), ("by", name), ("hello", name),
                               (name, "here"), (name, "online")))
    if style < 76:
        # Older saved profiles can lack one or both places. Skip invented
        # locations and generic "fromtown" handles in this case.
        born = bool(p.birth_city) and (not p.city or secrets.randbelow(2) == 1)
        place = place_token(p.birth_city if born else p.city)
        if place == "town":
            return _alias()
        tag = secrets.choice((name, last, pair, initials))
        return secrets.choice(((tag, place), (place, tag), (name, "from" if born else "in", place)))
    if style < 88:
        themes = [word for label in (*p.hobbies, *p.interests)
                  for word in _THEMES.get(label.casefold(), "").split()]
        if themes:
            return secrets.choice((name, name, pair, initials, last)), secrets.choice(themes)
    return _alias()


def _number(year: int, draw: int) -> str:
    if draw < 16:
        return f"{year % 100:02d}"
    if draw < 24:
        return str(year)
    if draw < 41:
        limit = secrets.choice((10, 100, 100, 1000))
        return str(secrets.randbelow(limit))
    return ""


def username(profile: Profile | Identity, birthday: date) -> str:
    """Vary spelling, separators, capitalization and numbers independently."""
    while True:
        style = secrets.randbelow(100)
        words = _words(profile, style)
        if len(set(words)) < len(words):
            continue
        number = _number(birthday.year, secrets.randbelow(100))
        if len(words) == 1 and not number:
            # Very short initials alone are uncommon and rarely available.
            number = _number(birthday.year, secrets.randbelow(41))
        separator = secrets.choice(("", "", "", "", "", "_", "_", "."))
        # Give short initials next to place/hobby tags a visible word boundary.
        if 62 <= style < 88 and len(words) == 2 and min(map(len, words)) <= 3:
            separator = separator or secrets.choice(("_", "."))
        if secrets.randbelow(6) == 0:
            first, middle, last = (_letters(v)[:1] for v in (profile.first, profile.middle, profile.last))
            initials = {first + middle, first + last, middle + last, first + middle + last}
            words = tuple(w.upper() if w in initials else w.capitalize() for w in words)
        stem = separator.join(words)
        if number and not separator and secrets.randbelow(7) == 0:
            stem += "_"
        handle = stem + number
        if 5 <= len(handle) <= 20:
            return handle
