"""Offline postal and telephone geography for foreign birthplaces.

Base tables are sorted by UTF-8 bytes. Rows contain city, region and
pipe-separated postal:area-code groups. A leading ~ means a postal area.
For CA and GB these base tables now preserve area labels on older accounts.
New selections use the complete codes in the corresponding unit tables.
Country identifiers are mapped to fixed filenames, never used as paths.
"""

import secrets
from bisect import bisect_left
from functools import lru_cache
from pathlib import Path


_FILES = {
    "Australia": "AU", "Brazil": "BR", "Canada": "CA", "Colombia": "CO",
    "France": "FR", "Mexico": "MX", "Philippines": "PH", "Spain": "ES",
    "United Kingdom": "GB",
}


_UNIT_COUNTRIES = {"Canada", "United Kingdom"}
type _Groups = dict[str, list[tuple[str, str]]]


@lru_cache(maxsize=2)
def _units(country: str) -> tuple[tuple[tuple[str, str], ...], dict[tuple[str, str], _Groups]]:
    """Index public data by place and all but the last two characters.

    Each line groups codes with identical telephone options. The endings
    are comma-delimited pairs. Keep them packed even for large cities.
    """
    path = Path(__file__).with_name("birthplaces") / (_FILES[country] + "_units.tsv")
    places: dict[tuple[str, str], _Groups] = {}
    with path.open(encoding="utf-8") as rows:
        for line in rows:
            city, state, prefix, phones, endings = line.rstrip("\n").split("\t")
            groups = places.setdefault((city, state), {})
            groups.setdefault(prefix, []).append((phones, endings))
    return tuple(places), places


def _groups(city: str, state: str, country: str) -> _Groups:
    return _units(country)[1].get((city, state), {})


def random_postal_code(city: str, state: str, country: str) -> str:
    if country not in _UNIT_COUNTRIES:
        codes = postal_codes(city, state, country)
        return secrets.choice(codes) if codes else ""

    # Draw uniformly over complete codes, without expanding an entire city.
    groups = _groups(city, state, country)
    if not groups:
        return ""
    count = sum((len(ends) + 1) // 3 for blocks in groups.values() for _, ends in blocks)
    offset = 3 * secrets.randbelow(count)
    for prefix, blocks in groups.items():
        for _, ends in blocks:
            if offset < len(ends):
                return prefix + ends[offset:offset + 2]
            offset -= len(ends) + 1
    raise ValueError("Invalid postal data")


@lru_cache(maxsize=len(_FILES))
def _rows(key: str) -> list[bytes]:
    # Only public reference data is cached. Decode the selected row on demand.
    return (Path(__file__).with_name("birthplaces") / (key + ".tsv")).read_bytes().splitlines()


def random_birthplace(country: str) -> tuple[str, str, str]:
    if country in _UNIT_COUNTRIES:
        city, state = secrets.choice(_units(country)[0])
        return city, state, country
    row = secrets.choice(_rows(_FILES[country]))
    city, region, _ = row.split(b"\t", 2)
    return city.decode(), region.decode(), country


def _lookup(city: str, state: str, country: str) -> str:
    if country not in _FILES or not city or not state or "\t" in city or "\t" in state:
        return ""
    rows = _rows(_FILES[country])
    prefix = f"{city}\t{state}\t".encode()
    index = bisect_left(rows, prefix)
    if index < len(rows) and rows[index].startswith(prefix):
        return rows[index][len(prefix):].decode()
    return ""


def postal_codes(city: str, state: str, country: str) -> tuple[str, ...]:
    if country in _UNIT_COUNTRIES:
        return tuple(prefix + ending
                     for prefix, blocks in _groups(city, state, country).items()
                     for _, endings in blocks for ending in endings.split(","))
    row = _lookup(city, state, country)
    return tuple(group.partition(":")[0].removeprefix("~") for group in row.split("|") if group)


def _entry(city: str, state: str, country: str, code: str) -> tuple[bool, str]:
    if code and not any(separator in code for separator in "|~:"):
        # Some large cities have thousands of CEPs. Match a complete field
        # without splitting the whole city into objects on every refresh.
        row = "|" + _lookup(city, state, country)
        for marker in ("|", "|~"):
            key = marker + code + ":"
            start = row.find(key)
            if start != -1:
                start += len(key)
                end = row.find("|", start)
                return marker == "|~", row[start:end if end != -1 else None]
    return False, ""


def is_postal_area(city: str, state: str, country: str, code: str) -> bool:
    if country in _UNIT_COUNTRIES and len(code.partition(" ")[2]) == 3:
        return False
    return _entry(city, state, country, code)[0]


def local_codes(city: str, state: str, country: str, code: str, *, postal: bool) -> tuple[str, ...]:
    """A partial area is useful for phone geography but never a delivery code."""
    if country in _UNIT_COUNTRIES:
        # Validate the complete, spaced unit against this locality before
        # removing the space for a username. Never expand a saved area.
        if len(code.partition(" ")[2]) != 3:
            return ()
        for phones, endings in _groups(city, state, country).get(code[:-2], ()):
            if "," + code[-2:] + "," in "," + endings + ",":
                return (code.replace(" ", ""),) if postal else tuple(phones.split(","))
        return ()
    partial, phones = _entry(city, state, country, code)
    if not phones:
        return ()
    if postal:
        return () if partial else (code.replace("-", ""),)
    return tuple(phones.split(","))
