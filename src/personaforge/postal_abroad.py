"""Offline postal and telephone geography for foreign birthplaces.

Each country file is sorted by UTF-8 bytes. Rows contain city, region and
pipe-separated postal:area-code groups. A leading ~ means a postal area.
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


@lru_cache(maxsize=len(_FILES))
def _rows(key: str) -> list[bytes]:
    # Only public reference data is cached. Decode the selected row on demand.
    return (Path(__file__).with_name("birthplaces") / (key + ".tsv")).read_bytes().splitlines()


def random_birthplace(country: str) -> tuple[str, str, str]:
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
    return _entry(city, state, country, code)[0]


def local_codes(city: str, state: str, country: str, code: str, *, postal: bool) -> tuple[str, ...]:
    """A partial area is useful for phone geography but never a delivery code."""
    partial, phones = _entry(city, state, country, code)
    if not phones:
        return ()
    if postal:
        return () if partial else (code.replace("-", ""),)
    return tuple(phones.split(","))
