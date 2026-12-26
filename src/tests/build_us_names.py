"""Rebuild the US first-name tables from a local SSA archive.

Run from src with python3 -B tests/build_us_names.py /path/to/namesbystate.zip
SSA source https://www.ssa.gov/oact/babynames/state/namesbystate.zip
Pinned 1910–2018 archive, preserved by David Baron
https://raw.githubusercontent.com/dbaron/ssa-names-data/f3e55f3fe2e665337bdc81b6cf8039bfd3751124/namesbystate.zip
Data license CC0 1.0, according to SSA's catalog entry US-GOV-SSA-339
https://catalog.data.gov/dataset/baby-names-from-social-security-card-applications-state-and-district-of-columbia-data

SSA groups card applications by birth state, sex and year. The source omits
small counts, strips spaces and hyphens, and counts spelling variants separately.
Its labels can contain errors. These pools are for fictional names only.
https://www.ssa.gov/oact/babynames/background.html
"""

import argparse
import hashlib
import textwrap
from collections import Counter, defaultdict
from pathlib import Path
from zipfile import ZipFile

_DIGEST = "ef482662d1c51e993314bbc3d41f73288c89a5a5fa39ad4d25e2fb2fd003af04"
_CODES = """AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO
MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY""".split()
_STATES = (
    "Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|District of Columbia|Florida|Georgia|"
    "Hawaii|Idaho|Illinois|Indiana|Iowa|Kansas|Kentucky|Louisiana|Maine|Maryland|Massachusetts|"
    "Michigan|Minnesota|Mississippi|Missouri|Montana|Nebraska|Nevada|New Hampshire|New Jersey|"
    "New Mexico|New York|North Carolina|North Dakota|Ohio|Oklahoma|Oregon|Pennsylvania|"
    "Rhode Island|South Carolina|South Dakota|Tennessee|Texas|Utah|Vermont|Virginia|Washington|"
    "West Virginia|Wisconsin|Wyoming"
).split("|")
_SKIP = {"Baby", "Babyboy", "Babygirl", "Boy", "Girl", "Unknown", "Infant", "Notnamed",
         "Unnamed", "Noname", "Nameless", "Male", "Female", "Newborn"}

_HEADER = '''"""Offline first names by birth state and decade, 1960–2005.

Derived from SSA state aggregates (CC0 1.0). See tests/build_us_names.py
for archive provenance, SSA data limitations and deterministic regeneration.
"""

import secrets


def _pool(state: str, gender: str, year: int, common: bool) -> tuple[str, ...]:
    decade = max(1960, min(year, 2005)) // 10 * 10
    names, states = _TABLES[gender, decade]
    mask = states[state][0 if common else 1]
    return tuple(name for i, name in enumerate(names) if mask & (1 << i))


def first_name(state: str, gender: str, year: int) -> str:
    """Favor familiar names while giving mid-ranked names a chance."""
    return secrets.choice(_pool(state, gender, year, common=secrets.randbelow(4) == 0))


# Generated from counts per state and decade. For each state, the two masks
# select its top 36 and top 144 names. Bit zero denotes the first listed name.
_TABLES = {
'''


def aggregate(path):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != _DIGEST:
            raise ValueError("Expected the pinned SSA 1910–2018 ZIP. See the builder docstring.")
        stream.seek(0)
        pools = defaultdict(dict)
        with ZipFile(stream) as archive:
            for code, state in zip(_CODES, _STATES, strict=True):
                counts = defaultdict(Counter)
                for row in archive.read(code + ".TXT").splitlines():
                    if not b"1960" <= row[5:9] <= b"2005":
                        continue
                    _, sex, year, name, count = row.decode("ascii").split(",")
                    if name in _SKIP or not name.isalpha():
                        continue
                    counts[sex, int(year) // 10 * 10][name] += int(count)
                for (sex, decade), tally in counts.items():
                    gender = {"F": "Woman", "M": "Man"}[sex]
                    ranked = sorted(tally, key=lambda n: (-tally[n], n))
                    if len(ranked) < 144:
                        raise ValueError(f"Insufficient names in {state} {decade} {sex}")
                    pools[gender, decade][state] = ranked[:144]
    return pools


def render(pools):
    lines = [_HEADER]
    for key, states in sorted(pools.items()):
        if set(states) != set(_STATES):
            raise ValueError(f"Incomplete state coverage for {key}")
        names = sorted(set().union(*states.values()))
        bits = {name: 1 << i for i, name in enumerate(names)}
        lines.append(f'    {key!r}: ("""\n')
        lines.append(textwrap.fill(" ".join(names), width=96))
        lines.append('\n""".split(), {\n')
        for state, ranked in sorted(states.items()):
            common = sum(bits[name] for name in ranked[:36])
            full = sum(bits[name] for name in ranked)
            lines.append(f'        "{state}": ({common:#x}, {full:#x}),\n')
        lines.append("    }),\n")
    return "".join(lines) + "}\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    target = Path(__file__).resolve().parents[1] / "personaforge" / "us_names.py"
    target.write_text(render(aggregate(parser.parse_args().archive)), encoding="utf-8")
