"""Local fictional career paths. No location, gender or name restrictions on jobs."""

from dataclasses import dataclass
import secrets


@dataclass(frozen=True, slots=True)
class Career:
    profession: str
    minimum_age: int
    education: tuple[str, ...]
    hobbies: tuple[str, ...] = ()


# Typical U.S. training paths inform these fictional combinations.
# https://www.bls.gov/emp/tables/education-and-training-by-occupation.htm
# Age floors allow time for study and experience. They are sampling choices,
# not eligibility requirements. Education describes this person, not every
# possible route into the profession.
_SCHOOL = ("High school diploma", "Some college")
_SERVICE = (*_SCHOOL, "Associate degree")
_CAREERS = (
    Career("Fast food crew member", 21, _SCHOOL, ("Cooking", "Grilling")),
    Career("Barista", 21, _SERVICE, ("Baking", "Coffee roasting", "Latte art")),
    Career("Grocery clerk", 21, _SERVICE, ("Cooking", "Gardening")),
    Career("Hotel receptionist", 21, _SERVICE, ("Traveling", "Language study")),
    Career("Delivery driver", 21, _SCHOOL),
    Career("Warehouse associate", 21, _SCHOOL),
    Career("Retail sales associate", 21, _SERVICE),
    Career("Restaurant server", 21, _SERVICE, ("Cooking",)),
    Career("Baker", 21, ("High school diploma", "Pastry arts certificate"),
           ("Bread making", "Baking", "Cake decorating")),
    Career("Line cook", 21, ("High school diploma", "Culinary arts certificate"),
           ("Grilling", "Pickling", "Cooking", "Herb gardening")),
    Career("Chef", 27, ("Culinary arts certificate", "Associate degree in culinary arts"),
           ("Bread making", "Gardening", "Pickling")),
    Career("Restaurant manager", 26, ("Some college", "Bachelor’s degree in hospitality"),
           ("Cooking", "Grilling")),
    Career("Landscaper", 21, ("High school diploma", "Horticulture certificate"),
           ("Gardening", "Beekeeping", "Composting")),
    Career("Florist", 21, ("High school diploma", "Floral design certificate"),
           ("Gardening", "Photography", "Flower arranging")),
    Career("Tailor", 22, ("High school diploma", "Apparel construction certificate"),
           ("Sewing", "Quilting", "Embroidery", "Upcycling")),
    Career("Hairstylist", 21, ("Cosmetology certificate",)),
    Career("Carpenter", 23, ("High school diploma and apprenticeship",),
           ("Woodworking", "Furniture repair", "Home improvement")),
    Career("Electrician", 23, ("High school diploma and apprenticeship",),
           ("Tinkering", "Building PCs", "Radio building")),
    Career("Plumber", 23, ("High school diploma and apprenticeship",), ("Tinkering",)),
    Career("Welder", 21, ("Welding certificate", "Associate degree in welding technology"),
           ("Model building", "Furniture repair", "Metalworking")),
    Career("Automotive technician", 21, ("Automotive technology certificate",),
           ("Tinkering", "Model building", "Car restoration")),
    Career("HVAC technician", 22, ("HVAC trade certificate",), ("Tinkering",)),
    Career("Machinist", 22, ("Machining certificate", "High school diploma and apprenticeship"),
           ("Model building", "Tinkering")),
    Career("Bus driver", 23, _SCHOOL),
    Career("Postal carrier", 21, _SERVICE, ("Walking tours", "Hiking")),
    Career("Office assistant", 21, _SERVICE),
    Career("Bookkeeper", 21, ("Some college", "Associate degree in accounting")),
    Career("Customer support specialist", 21, _SERVICE),
    Career("Library assistant", 21, _SERVICE, ("Reading", "Book clubs")),
    Career("Veterinary technician", 21, ("Associate degree in veterinary technology",),
           ("Birding", "Nature walks", "Pet fostering")),
    Career("Dental hygienist", 21, ("Associate degree in dental hygiene",)),
    Career("Medical assistant", 21, ("Medical assisting certificate",)),
    Career("Registered nurse", 21, ("Associate degree in nursing",)),
    Career("Registered nurse", 22, ("Bachelor’s degree in nursing",)),
    Career("Paramedic", 22, ("Paramedic certificate", "Associate degree in paramedicine")),
    Career("Radiologic technologist", 21, ("Associate degree in radiography",)),
    Career("Paralegal", 21, ("Associate degree in paralegal studies",), ("Reading",)),
    Career("IT support technician", 21, ("IT support certificate", "Associate degree in IT"),
           ("Building PCs", "Gaming")),
    Career("Web developer", 22, ("Associate degree in web development", "Bachelor’s degree in computing"),
           ("Coding", "Sketching")),
    Career("Software developer", 22, ("Bachelor’s degree in computer science",),
           ("Coding", "Building PCs", "Gaming")),
    Career("Network administrator", 24, ("Bachelor’s degree in information technology",),
           ("Building PCs", "Tinkering")),
    Career("IT manager", 29, ("Bachelor’s degree in information systems",),
           ("Building PCs", "Coding")),
    Career("Accountant", 22, ("Bachelor’s degree in accounting",)),
    Career("Financial analyst", 23, ("Bachelor’s degree in finance",)),
    Career("Marketing coordinator", 22, ("Bachelor’s degree in marketing",),
           ("Photography", "Video editing")),
    Career("Human resources specialist", 22, ("Bachelor’s degree in human resources",)),
    Career("Graphic designer", 22, ("Bachelor’s degree in graphic design",),
           ("Sketching", "Printmaking", "Photography", "Digital art", "Calligraphy")),
    Career("Photographer", 21, ("Photography certificate", "Associate degree in photography"),
           ("Photography", "Video editing")),
    Career("Film editor", 23, ("Bachelor’s degree in film production",),
           ("Film clubs", "Video editing", "Animation")),
    Career("Sound technician", 21, ("Audio production certificate",),
           ("Guitar", "Drumming", "Songwriting", "Music production", "DJing")),
    Career("Journalist", 22, ("Bachelor’s degree in journalism",),
           ("Journaling", "Photography", "Reading", "Podcasting")),
    Career("Copy editor", 23, ("Bachelor’s degree in English",),
           ("Reading", "Creative writing", "Book clubs")),
    Career("Elementary school teacher", 22, ("Bachelor’s degree in elementary education",),
           ("Reading", "Painting")),
    Career("Music teacher", 22, ("Bachelor’s degree in music education",),
           ("Piano", "Guitar", "Singing", "Playing violin")),
    Career("History teacher", 23, ("Bachelor’s degree in history",),
           ("Museum visits", "Walking tours", "Genealogy")),
    Career("Social worker", 22, ("Bachelor’s degree in social work",), ("Volunteering",)),
    Career("Civil engineer", 22, ("Bachelor’s degree in civil engineering",),
           ("Model building", "Sketching")),
    Career("Mechanical engineer", 22, ("Bachelor’s degree in mechanical engineering",),
           ("Tinkering", "Model building", "3D printing", "Bike repair")),
    Career("Architect", 27, ("Bachelor of Architecture", "Master of Architecture"),
           ("Sketching", "Model building", "Photography")),
    Career("Park ranger", 22, ("Bachelor’s degree in environmental science",),
           ("Camping", "Hiking", "Birding", "Geocaching")),
    Career("Wildlife biologist", 22, ("Bachelor’s degree in wildlife biology",),
           ("Birding", "Nature walks", "Photography")),
    Career("Forester", 22, ("Bachelor’s degree in forestry",),
           ("Hiking", "Camping", "Backpacking")),
    Career("Athletic trainer", 24, ("Master’s degree in athletic training",),
           ("Running", "Cycling", "Playing soccer", "Weight training")),
    Career("Librarian", 24, ("Master’s degree in library science",),
           ("Book clubs", "Reading", "Creative writing", "Bookbinding")),
    Career("Museum curator", 26, ("Master’s degree in museum studies", "Master’s degree in art history"),
           ("Museum visits", "Traveling", "Painting")),
    Career("Urban planner", 24, ("Master’s degree in urban planning",),
           ("Walking tours", "Cycling")),
    Career("School counselor", 25, ("Master’s degree in school counseling",), ("Mentoring",)),
    Career("Nurse practitioner", 27, ("Master’s degree in nursing",)),
    Career("Occupational therapist", 25, ("Master’s degree in occupational therapy",)),
    Career("Attorney", 26, ("Juris Doctor (J.D.)",), ("Reading", "Creative writing")),
    Career("Family physician", 30, ("Doctor of Medicine (M.D.)", "Doctor of Osteopathic Medicine (D.O.)")),
    Career("Pediatrician", 30, ("Doctor of Medicine (M.D.)",)),
    Career("Dentist", 27, ("Doctor of Dental Surgery (D.D.S.)",)),
    Career("Veterinarian", 27, ("Doctor of Veterinary Medicine (D.V.M.)",),
           ("Birding", "Nature walks", "Dog training")),
    Career("University professor", 31, ("Ph.D. in history",), ("Museum visits", "Reading")),
    Career("Research physicist", 29, ("Ph.D. in physics",), ("Stargazing", "Tinkering")),
    Career("Clinical psychologist", 29, ("Ph.D. in clinical psychology",)),
)

# A professional degree such as a J.D. does not automatically imply Dr.
_DOCTOR_ROLES = frozenset({
    "Family physician", "Pediatrician", "Dentist", "Veterinarian",
    "University professor", "Research physicist", "Clinical psychologist",
})
SUFFIXES = ("Jr.", "Sr.", "II", "III", "IV")


def career_for(age: int) -> Career:
    eligible = [role for role in _CAREERS if role.minimum_age <= age]
    return secrets.choice(eligible)


def prefixes(gender: str, profession: str, education: str) -> tuple[str, ...]:
    choices = ("Ms.", "Mrs.") if gender == "Woman" else ("Mr.",)
    if profession in _DOCTOR_ROLES and any(
        c.profession == profession and education in c.education for c in _CAREERS
    ):
        return ("Dr.", *choices)
    return choices


def name_parts(gender: str, age: int, profession: str, education: str) -> tuple[str, str]:
    choices = prefixes(gender, profession, education)
    prefix = choices[0]
    if prefix == "Ms." and secrets.randbelow(100) < (12 if age < 28 else 35):
        prefix = "Mrs."
    # Family suffixes are independent of degrees. Most names have none.
    suffix = ""
    if secrets.randbelow(100) < (9 if gender == "Man" else 1):
        pool = ("Jr.", "Jr.", "Jr.", "II", "III", "IV")
        suffix = secrets.choice(pool + (("Sr.", "Sr.") if age >= 45 else ()))
    return prefix, suffix
