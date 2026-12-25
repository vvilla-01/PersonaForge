"""Generate a complete identity from local data and operating-system randomness."""

import secrets
import string
from dataclasses import dataclass
from datetime import date


_GIVEN = """
Ada Adam Adrian Aisha Alan Alba Alejandro Alex Alina Alma Amara Amir Amy André
Angel Anita Anna Anya Aria Arthur Asa Audrey Ava Avery Ayla Ben Bianca Blake
Brianna Bruno Cameron Carmen Casey Cassia Celia Charlie Chloe Clara Colin Cora
Daniel Daniela David Dean Deepa Diego Dylan Eden Elena Eli Elias Elise Elliot
Emilia Emil Emma Eric Erin Ethan Eva Evan Ezra Felix Fiona Flora Fran Gabriel
Gemma Grace Hannah Harper Hazel Henry Hugo Ian Idris Imani Ines Irene Iris
Isabel Isaac Jade Jamie Jane Javier Jay Jesse Jo Joel Jordan Jorge José Joy
Julia Julian June Kai Kara Kate Kellan Kelly Ken Kiara Kim Kira Lara Laura
Leo Leona Liam Lily Lina Logan Luca Lucas Lucy Luis Luna Maya Marcus Maria
Marie Mark Mateo Max Mei Mia Michael Mila Miles Mina Mira Morgan Nadia Naomi
Nathan Neha Nico Nina Noah Noor Nora Oliver Olivia Omar Oscar Owen Paige
Parker Paul Pedro Priya Quinn Rafael Ravi Ray Reese Remy Renee Riley Robin
Rosa Rowan Ruby Ryan Sadie Sam Sara Sasha Sebastian Serena Sofia Sonia Stella
Talia Taylor Theo Thomas Tyler Uma Val Vera Victor Violet Vivian Will Yara
Yasmin Yusuf Zara Zoe
""".split()

_FAMILY = """
Adams Ahmed Ali Allen Alvarez Anderson Armstrong Bailey Baker Bell Bennett
Black Brooks Brown Bryant Campbell Carter Castro Chan Chang Chen Clark Cohen
Cole Collins Cooper Costa Cruz Davis Day Díaz Edwards Ellis Evans Fernandes
Fischer Flores Ford Foster Fox García Gilbert Gómez Gonzales Gordon Graham
Grant Gray Green Gupta Hall Harris Hart Hayes Hernandez Hill Hoffmann Howard
Hughes Hunt Ibrahim Jackson James Johnson Jones Johnston Kapoor Kent Khan Kweon
King Klein Kumar Lane Lee Lewis Li Lim Lin Liu López Martin Martinez Mason
Meyer Miller Mitchell Moore Morales Montes Morris Mota Murphy Müller Nelson
Nguyen Ortiz Owens Park Palmer Patel Perez Perry Peters Phillips Porter Price
Ramos Reed Reyes Richardson Rivera Roberts Robinson Rodriguez Rogers Romero
Rose Ross Ruiz Santos Scott Shah Silva Singh Smith Stone Suzuki Tate Torres
Thompson Tran Turner Vargas Walker Walsh Wang Ward Watson White Williams
Wilson Wong Wood Wright Young Zhang
""".split()

_PREFIX = """
amber aqua arid azure birch black blue bold brass calm clay clear coral crisp
dawn dusk fair fern fine fire frost gold gray green hazel ice ivory jade lake
leaf light lilac lunar mist moss navy new night oak pale pine plum polar red
rose royal rust sage sky slate snow solar star steel sun teal wild
""".split()

_SUFFIX = """
arc arrow atlas bay bear bee bird bloom brook cloud comet crane crow dash deer
delta dove dune eagle elm finch flame fox glen grove gull hare hawk hill ibis
isle jay kite lark lily lynx map moon moth orb orbit otter owl panda peak
pearl plume pond raven reef ridge river robin rock seal shore spark stone
storm swan tiger trail vale wave wolf wren
""".split()

_ACCENTS = "ÀÁÂÄÇÉÑÖÜàáâäçèéêëíñóôöúü"
_CLASSES = (string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation)
_ALPHABET = "".join(_CLASSES) + _ACCENTS


@dataclass(frozen=True, slots=True, repr=False)
class Identity:
    service: str
    first: str
    middle: str
    last: str
    birthday: date
    username: str
    password: str

    @property
    def full_name(self) -> str:
        return f"{self.first} {self.middle} {self.last}"

    def summary(self) -> str:
        """Only these public fields belong on the identity clipboard."""
        service = f"Service — {self.service}\n" if self.service else ""
        return (
            f"{service}Name — {self.full_name}\n"
            f"Birthday — {self.birthday.isoformat()}\n"
            f"Username — {self.username}"
        )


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
        except ValueError:  # February 29 has no counterpart in the target year.
            return date(today.year - years, 2, 28).toordinal()

    lower, upper = cutoff(66), cutoff(21)
    return date.fromordinal(upper - secrets.randbelow(upper - lower))


def _password() -> str:
    # Reject the entire candidate to avoid giving required characters fixed positions.
    while True:
        candidate = "".join(secrets.choice(_ALPHABET) for _ in range(28))
        if all(not set(group).isdisjoint(candidate) for group in _CLASSES) and sum(
            c in _ACCENTS for c in candidate
        ) >= 2:
            return candidate


def generate(service: str = "", *, today: date | None = None) -> Identity:
    service = clean_service(service)
    first = secrets.choice(_GIVEN)
    middle = secrets.choice(_GIVEN)
    while middle == first:
        middle = secrets.choice(_GIVEN)
    username = (
        f"{secrets.choice(_PREFIX)}{secrets.choice(_SUFFIX)}"
        f"{secrets.randbelow(1_000_000):06d}"
    )
    return Identity(
        service, first, middle, secrets.choice(_FAMILY), _birthday(today or date.today()),
        username, _password(),
    )
