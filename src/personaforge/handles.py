"""Short, fictional handles. Never consult a website or derive a password here."""

import secrets
import unicodedata
from datetime import date
from typing import TYPE_CHECKING

from .area_codes import area_codes
from .careers import HANDLE_WORDS as _PROFESSIONS, SUFFIXES, prefixes
from .pastimes import HANDLE_WORDS as _THEMES
from .phrases import Combination, choose
from .postal_abroad import local_codes
from .profiles import PRONOUNS, Profile, place_token
from .studies import HANDLE_WORDS as _EDUCATION, StudyWords
from .zip_codes import zip_codes

if TYPE_CHECKING:
    from .identity import Identity


# Separate draws keep study and job words optional. Missing catalog entries
# fall through to name styles without making assumptions about a profile.
_STUDY_STYLES = range(16, 24)
_JOB_STYLES = range(24, 34)
_PREFIX_STYLES = range(34, 37)
_SUFFIX_STYLES = range(37, 40)
_HOME_REGION = (52, 53)
_BIRTH_REGION = (54, 55)
_BIRTH_COUNTRY = 56
_MONTH_DAY = 59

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


def _handle_names(p: Profile | Identity) -> tuple[str, str, str]:
    # Use one family name for space-limited handles. Preserve both on the profile.
    parts = p.last.split()
    surname = parts[-1 if p.birth_country == "Brazil" else 0] if parts else ""
    return _letters(p.first), _letters(p.middle), _letters(surname)


def _nickname(first: str) -> str:
    if first in _SHORT and secrets.randbelow(2):
        return secrets.choice(_SHORT[first].split())
    return first


def _study_options(study: StudyWords) -> tuple[str, ...]:
    # Prefer subjects when present. Never infer a major from the job.
    return study.field if study.field and secrets.randbelow(3) else study.level


# Only compact recognized public labels. In particular, do not treat an
# arbitrary saved string as a title, pronoun set, gender or country.
_GENDER_WORDS = {"Man": ("man", "guy"), "Woman": ("woman", "gal")}
_PRONOUN_WORDS = {p: p.replace("/", "") if p != "it/its" else "its" for p in PRONOUNS}
_COUNTRY_WORDS = {
    "United States": "usa", "United Kingdom": "uk", "Canada": "canada",
    "Australia": "australia", "Brazil": "brazil", "Colombia": "colombia",
    "France": "france", "Mexico": "mexico", "Philippines": "ph", "Spain": "spain",
}
_MONTH_WORDS = (
    ("jan", "january"), ("feb", "february"), ("mar", "march"), ("apr", "april"),
    ("may",), ("jun", "june"), ("jul", "july"), ("aug", "august"),
    ("sep", "september"), ("oct", "october"), ("nov", "november"), ("dec", "december"),
)
_REGION_SHORT = {
    "District of Columbia": "dc", "Massachusetts": "mass", "Newfoundland and Labrador": "nl",
    "New York": "ny", "California": "cali", "New Jersey": "jersey",
    "Rio Grande do Sul": "rs", "Rio Grande do Norte": "rn", "Mato Grosso do Sul": "ms",
}


def _region_token(region: str) -> str:
    return _REGION_SHORT.get(region) or place_token(region.replace("-", " "), "")


def _name_marker(p: Profile | Identity, *, prefix: bool) -> str:
    if prefix:
        if (p.gender not in _GENDER_WORDS
                or p.prefix not in prefixes(p.gender, p.profession, p.education)):
            return ""
        return _letters(p.prefix)
    return _letters(p.suffix) if p.suffix in SUFFIXES else ""


def _known_birthplace(p: Profile | Identity) -> bool:
    if p.birth_country == "United States":
        return bool(zip_codes(p.birth_city, p.birth_state))
    return bool(local_codes(p.birth_city, p.birth_state, p.birth_country,
                            p.birth_zip, postal=False))


def _combined(p: Profile | Identity) -> Combination | None:
    first, middle, last = _handle_names(p)
    if not first or not middle or not last:
        return None
    home = place_token(p.city, p.state) if zip_codes(p.city, p.state) else ""
    birth = place_token(p.birth_city, p.birth_state) if _known_birthplace(p) else ""
    initials = secrets.choice((first[0] + last[0], first[0] + middle[0] + last[0]))
    return choose(p, _nickname(first), last, initials,
                  _name_marker(p, prefix=True), _name_marker(p, prefix=False),
                  home if home != "town" else "", birth if birth != "town" else "")


def _capitalize(phrase: Combination) -> tuple[str, ...]:
    words = [word.capitalize() for word in phrase.words]
    if phrase.kind == "suffix" and phrase.words[1] in ("ii", "iii", "iv"):
        words[1] = words[1].upper()
    if phrase.kind in ("interests", "by", "with"):
        words[-1] = words[-1].upper()
    if phrase.kind == "study" and len(words[1]) <= 3:
        words[1] = words[1].upper()
    return tuple(words)


def _phrase_handle(phrase: Combination, year: int, old_suffix: str) -> str:
    """Keep the break between phrases. Never clip a word to fit a number."""
    words, split = phrase.words, phrase.split
    size = sum(map(len, words))
    if size >= 12 and (size == 19 or secrets.randbelow(2)):
        ending = ""
        separator = secrets.choice(("_", "."))
    else:
        # Keep the trailing name or initials legible after two longer words.
        signed = phrase.kind in ("interests", "route")
        limit = 15 if signed else 16
        ending = f"{year % 100:02d}" if size > limit or secrets.randbelow(2) else _random_digits()
        if ending == old_suffix:
            return ""
        room = 20 - size - len(ending)
        separators = ("_", ".") if signed else ("", "", "_", ".")
        separator = secrets.choice(separators) if room else ""
        if secrets.randbelow(4) == 0:
            words = _capitalize(phrase)
    return "".join(words[:split]) + separator + "".join(words[split:]) + ending


def _profile_word(p: Profile | Identity, style: int, birthday: date | None) -> str:
    if style == 50 and p.gender in _GENDER_WORDS:
        return secrets.choice(_GENDER_WORDS[p.gender])
    if style == 51:
        return _PRONOUN_WORDS.get(p.pronouns, "")
    if style in _HOME_REGION and zip_codes(p.city, p.state):
        return _region_token(p.state)
    if style in _BIRTH_REGION and _known_birthplace(p):
        return _region_token(p.birth_state)
    if style == _BIRTH_COUNTRY:
        return _COUNTRY_WORDS.get(p.birth_country, "")
    if style in (57, 58) and birthday:
        return secrets.choice(_MONTH_WORDS[birthday.month - 1])
    return ""


def _words(p: Profile | Identity, style: int, birthday: date | None = None) -> tuple[str, ...]:
    first, middle, last = _handle_names(p)
    if not first or not middle or not last:
        return _alias()
    name = _nickname(first)
    initials = first[0] + middle[0] + last[0]
    pair = first[0] + last[0]
    options = ()
    if style in _STUDY_STYLES:
        study = _EDUCATION.get(p.education)
        if study:
            options = _study_options(study)
    elif style in _JOB_STYLES:
        options = _PROFESSIONS.get(p.profession, ())
    if options:
        word = secrets.choice(options)
        return secrets.choice(((name, word), (last, word), (initials, word), (pair, word),
                               (word, name), (word, last), (name, middle[0], word)))
    if style < 34 or style == _MONTH_DAY:
        return secrets.choice(((name, last), (name, last[0]), (first[0], last),
                               (first[0] + middle[0], last), (last, first[0]),
                               (name, middle[0] + last[0]), (name, middle)))
    if style in _PREFIX_STYLES or style in _SUFFIX_STYLES:
        prefix = style in _PREFIX_STYLES
        marker = _name_marker(p, prefix=prefix)
        if marker:
            parts = secrets.choice(((name,), (last,), (name, last), (first[0], last)))
            return (marker, *parts) if prefix else (*parts, marker)
    if style < 50:
        return secrets.choice(((name, middle[0], last), (first[0], middle[0], last),
                               ("its", name, last[0]), (name, middle, last[0])))
    if style < 62:
        word = _profile_word(p, style, birthday)
        if word:
            tag = secrets.choice((name, last, initials))
            return secrets.choice(((tag, word), (word, tag), (name, last[0], word)))
        return secrets.choice((("its", name), ("hey", name), ("just", name),
                               ("this", "is", name), ("by", name), ("hello", name),
                               (name, "here"), (name, "online")))
    if style < 76:
        # Older saved profiles can lack one or both places. Skip invented
        # locations and generic "fromtown" handles in this case.
        born = bool(p.birth_city) and (not p.city or secrets.randbelow(2) == 1)
        place = (place_token(p.birth_city, p.birth_state) if born
                 else place_token(p.city, p.state))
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


def _random_digits() -> str:
    """Avoid simple runs and numbers resembling unrelated birth years."""
    while True:
        number = 1000 + secrets.randbelow(9000)
        if 1900 <= number < 2100:
            continue
        value = str(number)
        if len(set(value)) > 1 and value not in "01234567890" and value not in "09876543210":
            return value


def _number(year: int, draw: int) -> str:
    """Reserve the last part of the draw for a local code when available."""
    if draw < 16:
        return f"{year % 100:02d}"
    if draw < 33:
        return str(year)
    if draw < 74:
        return _random_digits()
    return ""


def _local_code(p: Profile | Identity, tags: tuple[str, ...] = (), *,
                postal: bool = False, birthplace: bool | None = None) -> str:
    home = (p.city, p.state)
    birth = (p.birth_city, p.birth_state)
    places = {home: p.residence_zip}
    if birth != home:
        places[birth] = p.birth_zip
    if birthplace is not None:
        place = birth if birthplace else home
        places = {place: places[place]}
    if tags:
        # A name or initials can also spell a place token. Do not silently
        # attach a home code to a foreign or ambiguous birthplace tag.
        matches = {place for place in (home, birth)
                   if place[0] and place_token(*place) in tags}
        if len(matches) != 1:
            return ""
        places = {place: code for place, code in places.items() if place in matches}
    # Resolve each place against the postal value already on the draft. A
    # foreign code can look exactly like a U.S. ZIP, even in a different city.
    codes = []
    for place, selected in places.items():
        if place != home and p.birth_country != "United States":
            codes.extend(local_codes(*place, p.birth_country, selected, postal=postal))
        elif postal:
            if selected and selected in zip_codes(*place):
                codes.append(selected)
        else:
            codes.extend(area_codes(*place, selected))
    return secrets.choice(codes) if codes else ""


def _suffix(p: Profile | Identity, words: tuple[str, ...], style: int, year: int) -> str:
    if style >= 88:
        # Keep unrelated aliases independent of personal details.
        return _random_digits()
    draw = secrets.randbelow(100)
    suffix = _number(year, draw)
    if not suffix:
        # 74–85 request a complete postal code, 86–99 a telephone area code.
        # A state, region or country hint must use the same side of the
        # profile for any ZIP, postal or phone code that follows it.
        if style in _HOME_REGION or style in _BIRTH_REGION or style == _BIRTH_COUNTRY:
            suffix = _local_code(p, postal=draw < 86, birthplace=style not in _HOME_REGION)
        else:
            suffix = _local_code(p, words if 62 <= style < 76 else (), postal=draw < 86)
    # A two-digit birth year is more distinctive following a three-part stem.
    if not suffix or (draw < 16 and len(words) < 3):
        return _random_digits()
    return suffix


def _marked_handle(p: Profile | Identity, *, prefix: bool) -> str:
    """Keep number-free titles and suffixes next to the correct end of the name."""
    marker = _name_marker(p, prefix=prefix)
    first, _, last = _handle_names(p)
    if not marker or not first or not last or len({marker, first, last}) != 3:
        return ""
    if len(first + last + marker) < 12:
        return ""
    parts = (marker, first + last) if prefix else (first + last, marker)
    return secrets.choice(("_", ".")).join(parts)


def _word_handle(p: Profile | Identity) -> str:
    """A number-free alternative with at least three distinctive components."""
    first, middle, last = _handle_names(p)
    if not first or not middle or not last:
        return ""
    tag = secrets.choice((first, last, first + middle[0] + last[0]))
    themes = [word for label in (*p.hobbies, *p.interests)
              for word in _THEMES.get(label.casefold(), "").split()]
    job_words = _PROFESSIONS.get(p.profession)
    study = _EDUCATION.get(p.education)
    # Choose the source before the word, regardless of the number of hobbies.
    if study and (not (themes or job_words) or secrets.randbelow(6) == 0):
        options = _study_options(study)
    elif job_words and (not themes or secrets.randbelow(5) == 0):
        options = job_words
    else:
        options = themes
    if options and secrets.randbelow(2):
        words = (first, secrets.choice((last, middle)), secrets.choice(options))
        split = 2
    else:
        left, right = _alias()
        words, split = secrets.choice((((tag, left, right), 1), ((left, right, tag), 2)))
    if len(set(words)) < 3 or len("".join(words)) < 12:
        return ""
    return "".join(words[:split]) + secrets.choice(("_", ".")) + "".join(words[split:])


def username(profile: Profile | Identity, birthday: date) -> str:
    """Generate an offline suggestion. Availability can only be checked by the site."""
    previous = getattr(profile, "username", "")
    old_stem = previous.rstrip("0123456789")
    # Postcodes may end in letters or a single digit. Recognize the whole
    # suffix on refresh so both the stem and the suffix change together.
    if previous and " " in profile.birth_zip:
        for code in local_codes(profile.birth_city, profile.birth_state, profile.birth_country,
                                profile.birth_zip, postal=True):
            if previous.casefold().endswith(code.casefold()):
                old_stem = previous[:-len(code)]
                break
    old_suffix = previous[len(old_stem):].casefold()
    old_letters = _letters(old_stem)
    while True:
        style = secrets.randbelow(160)
        if style >= 120:
            phrase = _combined(profile)
            if phrase and "".join(phrase.words) != old_letters:
                handle = _phrase_handle(phrase, birthday.year, old_suffix)
                if handle:
                    return handle
            continue
        if style >= 100:
            # Four of the number-free draws try the selected title or suffix.
            # Missing or short names retain the other number-free styles.
            handle = _marked_handle(profile, prefix=style < 118) if style >= 116 else ""
            if not handle:
                handle = _word_handle(profile)
            if handle and len(handle) <= 20 and _letters(handle) != old_letters:
                return handle
            continue
        words = _words(profile, style, birthday)
        if len(set(words)) < len(words) or "".join(words) == old_letters:
            continue
        # MMDD replaces the numeric ending. Do not combine it with the year.
        suffix = (f"{birthday.month:02d}{birthday.day:02d}" if style == _MONTH_DAY
                  else _suffix(profile, words, style, birthday.year))
        if suffix.casefold() == old_suffix:
            continue
        separator = secrets.choice(("", "", "", "", "", "_", "_", "."))
        # Give short initials and markers a visible word boundary.
        tagged = 16 <= style < 40 or 50 <= style < 59 or 62 <= style < 88
        if tagged and len(words) == 2 and min(map(len, words)) <= 3:
            separator = separator or secrets.choice(("_", "."))
        if secrets.randbelow(6) == 0:
            first, middle, last = (v[:1] for v in _handle_names(profile))
            initials = {first + middle, first + last, middle + last, first + middle + last}
            if style in _SUFFIX_STYLES and profile.suffix in ("II", "III", "IV"):
                initials.add(profile.suffix.lower())
            words = tuple(w.upper() if w in initials else w.capitalize() for w in words)
        stem = separator.join(words)
        if not separator and secrets.randbelow(7) == 0:
            stem += "_"
        if 9 <= len(stem) + len(suffix) <= 20:
            # Style only the final username. Keep the matched postcode
            # canonical for lookups and case-insensitive refresh checks.
            if not suffix.isdigit():
                suffix = "".join(c.lower() if c.isalpha() and secrets.randbits(1) else c
                                 for c in suffix)
            return stem + suffix
