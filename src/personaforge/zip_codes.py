"""Offline U.S. locations. Read only the installed, signed reference table.

Each line has state, city, selection weight, and a space-separated list of
ZIP:area[,area...] groups. Keep ZIPs as text. Area codes are specific to
the entire combination, even for places sharing a name or postal code.
See README.md for the source snapshots and limits.
"""

from pathlib import Path


def _load():
    states = {}
    with Path(__file__).with_name("us_locations.tsv").open(encoding="utf-8") as data:
        for line in data:
            state, city, weight, codes = line.rstrip("\n").split("\t")
            states.setdefault(state, {})[city] = (int(weight), codes)
    return states


# Leave the codes packed until needed. Only parse the row for the requested
# place, and never cache the user's generated choices.
_PLACES = _load()


def cities(state: str) -> tuple[str, ...]:
    return tuple(_PLACES[state])


def weight(city: str, state: str) -> int:
    return _PLACES[state][city][0]


def _codes(city: str, state: str) -> list[str]:
    return _PLACES.get(state, {}).get(city, (0, ""))[1].split()


def zip_codes(city: str, state: str) -> tuple[str, ...]:
    return tuple(item[:5] for item in _codes(city, state))
