"""Compose separate name components locally, conditioned on birth location and year."""

import secrets
import unicodedata

from . import names_britain_australia, names_canada_france, names_latin, names_regional
from . import names_western_canada, us_names

LOCAL_NAME_POOLS = (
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


_PROFILES = {**names_latin.POOLS, **names_britain_australia.POOLS}
_REGIONAL = {**names_britain_australia.REGIONAL_FIRSTS, **names_regional.REGIONAL_FIRSTS,
             **names_western_canada.REGIONAL_FIRSTS}
_FAMILIES = {**names_latin.REGIONAL_FAMILIES, **names_britain_australia.REGIONAL_FAMILIES,
             **names_canada_france.REGIONAL_FAMILIES, **names_regional.REGIONAL_FAMILIES,
             **names_western_canada.REGIONAL_FAMILIES}

# Curated middle and family names for the remaining combinations.
_ENGLISH = (
    ("Anne Beth Brooke Camille Catherine Claire Dawn Elise Evelyn Faith Grace Helen Hope "
     "Ivy Jane Jean Joy June Louise Lynn Mae Marie Noelle Paige Patricia Pearl Renee Rose "
     "Simone"),
    ("Alan Alexander Andrew Anthony Blake Charles Christopher David Dean Edward Elliott "
     "Francis George Grant Henry James Joseph Jude Lee Louis Mark Michael Paul Peter Ray "
     "Scott Thomas Wayne"),
    ("Adams Allen Anderson Armstrong Bailey Baker Banks Barnes Bell Bennett Brooks Brown "
     "Bryant Campbell Carter Chan Chen Clark Cole Collins Cook Cooper Crawford Cruz Davis "
     "Diaz Edwards Ellis Evans Fisher Flores Ford Foster Fox Freeman Garcia Gilbert "
     "Gonzalez Gordon Graham Grant Green Hall Harris Hayes Henderson Hill Hoffman Howard "
     "Hughes Hunt Jackson James Jenkins Johnson Jones Kelly Kim King Lee Lewis Lin Lopez "
     "Martin Martinez Mason Miller Mitchell Moore Morales Morris Murphy Nelson Nguyen "
     "Ortiz Owens Park Parker Patel Perry Phillips Powell Price Ramirez Reed Reyes Rivera "
     "Roberts Robinson Rodriguez Rogers Ross Russell Scott Shah Simmons Singh Smith "
     "Stewart Stone Taylor Thomas Thompson Torres Tran Turner Walker Ward Washington "
     "Watson White Williams Wilson Wong Wood Wright Young"),
)
_FRENCH = (
    ("Anne Camille Catherine Claire Élise Hélène Jeanne Louise Marie Rose Simone Sophie"),
    ("André Antoine Charles François Henri Jacques Jean Louis Michel Paul Pierre René"),
)


def _stems(name: str) -> set[str]:
    parts = unicodedata.normalize("NFKD", name.casefold()).replace("-", " ").split()
    return {"".join(c for c in part if c.isalpha())[:4] for part in parts}


def _different(pool: str, *used: str, short: bool = False) -> str:
    stems = set().union(*map(_stems, used))
    choices = [name for name in pool.split() if stems.isdisjoint(_stems(name))]
    if short:
        choices = [name for name in choices if len(name) <= 5] or choices
    return secrets.choice(choices)


def _given_names(city: str, state: str, country: str, gender: str, year: int) -> tuple[str, str, str]:
    male = int(gender == "Man")
    decade = max(1960, min(year, 2005)) // 10 * 10
    cohort = 2 * male + (year >= 1985)
    if country == "United States":
        return us_names.first_name(state, gender, year), _ENGLISH[male], _ENGLISH[2]
    local_place = (city, state, country) in LOCAL_NAME_POOLS
    if country in ("Canada", "France"):
        french = country == "France" or state == "Quebec"
        if country == "France":
            # Use both French regional cohorts as proxies outside their home regions.
            source = {"Auvergne-Rhône-Alpes": "Lyon", "Pays de la Loire": "Nantes"}.get(state)
            if source is None:
                source = secrets.choice(("Lyon", "Nantes"))
        else:
            source = "Quebec" if french else "Ontario"
        firsts = names_canada_france.COHORTS[source, decade, gender]
        middles = (_FRENCH if french else _ENGLISH)[male]
        if country == "France":
            families = _FAMILIES[source]
        else:
            families = _FAMILIES["Montréal"] if french else _ENGLISH[2]
    else:
        if country == "United Kingdom":
            style = _PROFILES["Scotland" if state == "Scotland" else "England"]
        else:
            style = _PROFILES[country]
        firsts = style[cohort]
        middles, families = style[4 + male], style[6]

        if local_place and city == "Seville" and secrets.randbelow(4):
            return secrets.choice(names_latin.SEVILLE[decade, gender]), middles, families
        if country in names_latin.COMPOUNDS and secrets.randbelow(5) == 0:
            return secrets.choice(names_latin.COMPOUNDS[country][cohort]), middles, families

    # Smaller lists supplement broader age cohorts. Do not let a local
    # top-five list dominate all the births in a 20-year period.
    if local_place and city in _REGIONAL:
        local = _REGIONAL[city][cohort]
        if local and secrets.randbelow(30) < min(20, len(local.split())):
            firsts = local
    return secrets.choice(firsts.split()), middles, families


def name_for(city: str, state: str, country: str, gender: str, year: int) -> tuple[str, str, str]:
    first, middles, families = _given_names(city, state, country, gender, year)

    def family(*used: str) -> str:
        # Keep a share of broader choices to allow for families who moved.
        local = (city, state, country) in LOCAL_NAME_POOLS
        pool = _FAMILIES[city] if local and secrets.randbelow(4) else families
        return _different(pool, *used)

    if " " in first:
        first, middle = first.split(" ", 1)
    elif country == "Philippines":
        middle = family(first)
    elif country == "Brazil" and secrets.randbelow(2):
        # Represent the first surname as the middle component in this form.
        middle = family(first)
        return first, middle, family(first, middle)
    else:
        middle = _different(middles, first, short=len(first) >= 7 and bool(secrets.randbelow(3)))
    last = family(first, middle)
    if country in ("Mexico", "Colombia", "Spain") or (country == "Brazil" and secrets.randbelow(3)):
        last += " " + family(first, middle, last)
    return first, middle, last
