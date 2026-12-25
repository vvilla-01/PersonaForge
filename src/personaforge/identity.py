"""Generate fictional account details using independent OS random draws."""

import secrets
import string
from dataclasses import dataclass
from datetime import date

from .handles import username
from .postal_abroad import is_postal_area, postal_codes
from .profiles import make_profile

# Printable precomposed Latin-1 letters. Exclude the multiplication/division
# signs, spaces, invisible formatting and combining marks. Even all two-byte
# characters would take only 64 UTF-8 bytes.
_ACCENTS = "".join(chr(n) for n in range(0xC0, 0x100) if chr(n).isalpha())
_CLASSES = (string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation)
_ALPHABET = "".join(_CLASSES) + _ACCENTS
_PASSWORD_LENGTH = 32


@dataclass(frozen=True, slots=True, repr=False)
class Identity:
    service: str
    first: str
    middle: str
    last: str
    birthday: date
    username: str
    password: str
    # Saved identities from 1.0.x may not have any of the following fields.
    city: str = ""
    state: str = ""
    birth_city: str = ""
    birth_state: str = ""
    birth_country: str = ""
    hobbies: tuple[str, ...] = ()
    interests: tuple[str, ...] = ()
    gender: str = ""
    pronouns: str = ""
    prefix: str = ""
    suffix: str = ""
    profession: str = ""
    education: str = ""
    residence_zip: str = ""
    birth_zip: str = ""

    @property
    def full_name(self) -> str:
        return " ".join(filter(None, (self.prefix, self.first, self.middle, self.last, self.suffix)))

    @property
    def residence(self) -> str:
        region = " ".join(filter(None, (self.state, self.residence_zip)))
        return ", ".join(filter(None, (self.city, region)))

    @property
    def birthplace(self) -> str:
        code = self.birth_zip
        place = self.birth_city, self.birth_state, self.birth_country
        if code and is_postal_area(*place) and code in postal_codes(*place):
            code = f"({code} area)"
        region = " ".join(filter(None, (self.birth_state, code)))
        return ", ".join(filter(None, (self.birth_city, region, self.birth_country)))

    def summary(self) -> str:
        """Explicit allowlist shared by the clipboard and KeePass notes."""
        fields = (
            ("Service", self.service),
            ("Name", self.full_name),
            ("Birthday", self.birthday.isoformat()),
            ("Gender", self.gender),
            ("Pronouns", self.pronouns),
            ("Residence", self.residence),
            ("Birthplace", self.birthplace),
            ("Profession", self.profession),
            ("Education", self.education),
            ("Hobbies", ", ".join(self.hobbies)),
            ("Interests", ", ".join(self.interests)),
            ("Username", self.username),
        )
        return "\n".join(f"{key} — {value}" for key, value in fields if value)


def clean_service(value: str) -> str:
    if not value.isprintable():
        raise ValueError("Use a single line of visible text for the service.")
    value = value.strip()
    if len(value) > 100:
        raise ValueError("Use 100 characters or fewer for the service.")
    return value


def _birthday(today: date) -> date:
    # Sample calendar days in (today - 66 years, today - 21 years].
    # A February 29 birthday advances on March 1 in non-leap years.
    def cutoff(years: int) -> int:
        try:
            return today.replace(year=today.year - years).toordinal()
        except ValueError:
            return date(today.year - years, 2, 28).toordinal()

    lower, upper = cutoff(66), cutoff(21)
    return date.fromordinal(upper - secrets.randbelow(upper - lower))


def new_password() -> str:
    # Every permitted string has the same chance. Replacing missing classes
    # in particular positions or independently shuffling them would add bias.
    while True:
        candidate = "".join(secrets.choice(_ALPHABET) for _ in range(_PASSWORD_LENGTH))
        if (all(any(c in group for c in candidate) for group in _CLASSES)
                and sum(c in _ACCENTS for c in candidate) >= 2):
            return candidate


def new_username(item: Identity) -> str:
    """Replace only the handle of a draft, keeping the person and password."""
    while True:
        other = username(item, item.birthday)
        if other.casefold() != item.username.casefold():
            return other


def generate(service: str = "", *, today: date | None = None) -> Identity:
    service = clean_service(service)
    today = today or date.today()
    birthday = _birthday(today)
    profile = make_profile(birthday, today=today)
    return Identity(service=service, first=profile.first, middle=profile.middle,
                    last=profile.last, birthday=birthday, username=username(profile, birthday),
                    password=new_password(), city=profile.city, state=profile.state,
                    birth_city=profile.birth_city, birth_state=profile.birth_state,
                    birth_country=profile.birth_country, hobbies=profile.hobbies,
                    interests=profile.interests, gender=profile.gender, pronouns=profile.pronouns,
                    prefix=profile.prefix, suffix=profile.suffix,
                    profession=profile.profession, education=profile.education,
                    residence_zip=profile.residence_zip, birth_zip=profile.birth_zip)
