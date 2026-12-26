"""Local fictional career paths. No location, gender or name restrictions on jobs."""

from dataclasses import dataclass
import secrets


@dataclass(frozen=True, slots=True)
class Career:
    profession: str
    minimum_age: int
    education: tuple[str, ...]
    pairings: tuple[tuple[str, str], ...]
    handle_words: tuple[str, ...]


def _paths(profession: str, words: str, pairings: tuple[tuple[str, str], ...],
           *routes: tuple[int, tuple[str, ...]]) -> tuple[Career, ...]:
    """Share the same pastimes and username words across a profession’s training paths."""
    handle_words = tuple(words.split())
    return tuple(Career(profession, age, education, pairings, handle_words)
                 for age, education in routes)


# Typical U.S. training paths inform these fictional combinations.
# https://www.bls.gov/emp/tables/education-and-training-by-occupation.htm
# Age floors allow time for study and experience. They are sampling choices,
# not eligibility requirements. Education describes this person, not every
# possible route into the profession.
_CAREERS = (
    *_paths(
        "Fast food crew member", "fries burgers grill",
        (("Cooking", "Street food"), ("Grilling", "Herbs and spices"),
         ("Hosting dinners", "Table settings")),
        (21, ("High school diploma", "Some college", "Some high school",
              "High school equivalency (GED)")),
    ),
    *_paths(
        "Barista", "barista brews espresso",
        (("Baking", "Desserts"), ("Coffee roasting", "Coffee beans"), ("Latte art", "Espresso")),
        (21, ("High school diploma", "Some college", "Associate degree")),
    ),
    *_paths(
        "Grocery clerk", "grocery market produce",
        (("Cooking", "Local markets"), ("Gardening", "Botany"),
         ("Couponing", "Consumer trends")),
        (21, ("High school diploma", "Some college", "Associate degree",
              "High school equivalency (GED)")),
    ),
    *_paths(
        "Hotel receptionist", "hotel checkin lobby",
        (("Traveling", "Travel guides"), ("Language study", "World cultures"),
         ("Party planning", "Event design")),
        (21, ("High school diploma", "Some college", "Associate degree")),
    ),
    *_paths(
        "Delivery driver", "driver delivers routes",
        (("Road trips", "Geography"), ("Geocaching", "Trail maps"),
         ("Car detailing", "Electric vehicles")),
        (21, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Warehouse associate", "freight crates pallets",
        (("Weight training", "Mobility training"), ("Home improvement", "Hand tools"),
         ("Tinkering", "Robotics")),
        (21, ("High school diploma", "Some college", "High school equivalency (GED)")),
    ),
    *_paths(
        "Retail sales associate", "retail shop sales",
        (("Thrifting", "Vintage finds"), ("Fashion blogging", "Personal style"),
         ("Couponing", "Consumer trends")),
        (21, ("High school diploma", "Some college", "Associate degree")),
    ),
    *_paths(
        "Restaurant server", "server tables tips",
        (("Cooking", "World cuisines"), ("Hosting dinners", "Table settings"),
         ("Making mocktails", "Specialty drinks")),
        (21, ("High school diploma", "Some college", "Associate degree", "Some high school")),
    ),
    *_paths(
        "Baker", "baker bakes dough",
        (("Bread making", "Sourdough"), ("Baking", "Food science"),
         ("Cake decorating", "Desserts"),
         ("Hosting dinners", "Table settings")),
        (21, ("High school diploma", "Pastry arts certificate",
              "Baking and pastry arts diploma")),
    ),
    *_paths(
        "Line cook", "cook skillet sizzle",
        (("Grilling", "Street food"), ("Pickling", "Local markets"),
         ("Cooking", "World cuisines"),
         ("Herb gardening", "Botany")),
        (21, ("High school diploma", "Culinary arts certificate")),
    ),
    *_paths(
        "Chef", "chef cooks kitchen",
        (("Bread making", "French pastry"), ("Gardening", "Garden design"),
         ("Pickling", "Seasonal cooking"),
         ("Traveling", "World cultures")),
        (27, ("Culinary arts certificate", "Associate degree in culinary arts")),
    ),
    *_paths(
        "Restaurant manager", "dining menus bistro",
        (("Cooking", "Seasonal cooking"), ("Grilling", "Herbs and spices"),
         ("Hosting dinners", "Event design")),
        (26, ("Some college", "Bachelor’s degree in hospitality")),
    ),
    *_paths(
        "Landscaper", "lawns gardens mulch",
        (("Gardening", "Garden design"), ("Beekeeping", "Pollinators"), ("Composting", "Trees")),
        (21, ("High school diploma", "Horticulture certificate", "Some high school")),
    ),
    *_paths(
        "Florist", "florist blooms petals",
        (("Gardening", "Orchids"), ("Photography", "Landscapes"),
         ("Flower arranging", "Wildflowers")),
        (21, ("High school diploma", "Floral design certificate")),
    ),
    *_paths(
        "Tailor", "tailor sews stitches",
        (("Sewing", "Fashion"), ("Quilting", "Textiles"), ("Embroidery", "Fabric design"),
         ("Upcycling", "Craftsmanship")),
        (22, ("High school diploma", "Apparel construction certificate")),
    ),
    *_paths(
        "Hairstylist", "stylist curls cuts",
        (("Fashion blogging", "Personal style"), ("Makeup artistry", "Beauty trends"),
         ("Painting", "Color theory")),
        (21, ("Cosmetology certificate", "Cosmetology diploma")),
    ),
    *_paths(
        "Carpenter", "carpenter builds sawdust",
        (("Woodworking", "Hand tools"), ("Furniture repair", "Restoration"),
         ("Home improvement", "Architecture"),
         ("Antiquing", "Historic homes")),
        (23, ("High school diploma and apprenticeship",)),
    ),
    *_paths(
        "Electrician", "sparky wires volts",
        (("Tinkering", "Electronics"), ("Building PCs", "Computer hardware"),
         ("Radio building", "Radio"),
         ("Home improvement", "Hand tools")),
        (23, ("High school diploma and apprenticeship",)),
    ),
    *_paths(
        "Plumber", "plumber pipes wrench",
        (("Tinkering", "Maker fairs"), ("Home improvement", "Hand tools"),
         ("Furniture repair", "Restoration")),
        (23, ("High school diploma and apprenticeship",)),
    ),
    *_paths(
        "Welder", "welder welds sparks",
        (("Model building", "Mechanical design"), ("Furniture repair", "Restoration"),
         ("Metalworking", "Sculpture")),
        (21, ("Welding certificate", "Associate degree in welding technology")),
        (23, ("High school diploma and apprenticeship",)),
    ),
    *_paths(
        "Automotive technician", "mechanic garage torque",
        (("Tinkering", "Electronics"), ("Model building", "Model kits"),
         ("Car restoration", "Classic cars")),
        (21, ("Automotive technology certificate", "Associate degree in automotive technology")),
    ),
    *_paths(
        "HVAC technician", "hvac airflow cooling",
        (("Tinkering", "Electronics"), ("Home improvement", "Hand tools"),
         ("Model building", "Mechanical design")),
        (22, ("HVAC trade certificate",)),
    ),
    *_paths(
        "Machinist", "machinist lathe milling",
        (("Model building", "Mechanical design"), ("Tinkering", "Robotics"),
         ("Metalworking", "Studio crafts")),
        (22, ("Machining certificate", "High school diploma and apprenticeship")),
    ),
    *_paths(
        "Bus driver", "driver transit wheels",
        (("Walking tours", "Local history"), ("Car restoration", "Engine design"),
         ("Model trains", "Transport history")),
        (23, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Postal carrier", "mail letters parcels",
        (("Walking tours", "Local history"), ("Hiking", "Scenic trails"),
         ("Stamp collecting", "Local archives")),
        (21, ("High school diploma", "Some college", "Associate degree")),
    ),
    *_paths(
        "Office assistant", "office desk memos",
        (("Party planning", "Event design"), ("Card making", "Stationery"),
         ("Budget planning", "Personal finance")),
        (21, ("High school diploma", "Some college", "Associate degree")),
    ),
    *_paths(
        "Bookkeeper", "books ledger balances",
        (("Budget planning", "Small business"), ("Sudoku", "Math puzzles"),
         ("Tracking expenses", "Personal finance")),
        (21, ("Some college", "Associate degree in accounting", "Bookkeeping certificate")),
    ),
    *_paths(
        "Customer support specialist", "support helpdesk tickets",
        (("Language exchange", "Linguistics"), ("Volunteering", "Mutual aid"),
         ("Solving riddles", "Brain teasers")),
        (21, ("High school diploma", "Some college", "Associate degree")),
    ),
    *_paths(
        "Library assistant", "books stacks pages",
        (("Reading", "Historical fiction"), ("Book clubs", "Mystery novels"),
         ("Story hours", "Child development")),
        (21, ("High school diploma", "Some college", "Associate degree")),
    ),
    *_paths(
        "Veterinary technician", "vettech paws pets",
        (("Birding", "Wildlife"), ("Nature walks", "Conservation"),
         ("Pet fostering", "Animal rescue")),
        (21, ("Associate degree in veterinary technology",)),
    ),
    *_paths(
        "Dental hygienist", "hygienist smiles floss",
        (("Volunteering", "Local charities"), ("Meal prepping", "Nutrition"),
         ("Public speaking", "Education")),
        (21, ("Associate degree in dental hygiene",)),
        (22, ("Bachelor’s degree in dental hygiene",)),
    ),
    *_paths(
        "Medical assistant", "clinic scrubs vitals",
        (("Fitness walking", "Healthy aging"), ("Volunteering", "Mutual aid"),
         ("Yoga", "Exercise science")),
        (21, ("Medical assisting certificate",)),
    ),
    *_paths(
        "Registered nurse", "nurse scrubs nursing",
        (("Meal prepping", "Nutrition"), ("Volunteering", "Mutual aid"),
         ("Meditation", "Stress relief"),
         ("Mentoring", "Youth programs")),
        (21, ("Associate degree in nursing", "Nursing diploma")),
        (22, ("Bachelor’s degree in nursing",)),
        (25, ("Master’s degree in nursing",)),
    ),
    *_paths(
        "Paramedic", "medic paramedic rescue",
        (("Camping", "Wilderness skills"), ("Running", "Endurance sports"),
         ("Volunteering", "Mutual aid")),
        (22, ("Paramedic certificate", "Associate degree in paramedicine")),
    ),
    *_paths(
        "Radiologic technologist", "radtech xray scans",
        (("Film photography", "Camera gear"), ("Stretching", "Human anatomy"),
         ("3D printing", "Electronics")),
        (21, ("Associate degree in radiography",)),
        (22, ("Bachelor’s degree in radiologic science",)),
    ),
    *_paths(
        "Paralegal", "paralegal legal briefs",
        (("Reading", "Mystery novels"), ("Debating", "Public policy"),
         ("Genealogy", "Local archives")),
        (21, ("Associate degree in paralegal studies",)),
        (23, ("Post-baccalaureate certificate in paralegal studies",)),
    ),
    *_paths(
        "IT support technician", "helpdesk fixes reboot",
        (("Building PCs", "Computer hardware"), ("Gaming", "Indie games"),
         ("Tinkering", "Electronics")),
        (21, ("IT support certificate", "Associate degree in IT")),
    ),
    *_paths(
        "Web developer", "webdev codes sites",
        (("Coding", "Open source"), ("Sketching", "Graphic design"),
         ("Calligraphy", "Typography")),
        (21, ("Web development certificate",)),
        (22, ("Associate degree in web development", "Bachelor’s degree in computing")),
    ),
    *_paths(
        "Software developer", "dev coder codes",
        (("Coding", "Open source"), ("Building PCs", "Computer hardware"),
         ("Gaming", "Game design")),
        (22, ("Bachelor’s degree in computer science",)),
        (24, ("Master’s degree in computer science",)),
    ),
    *_paths(
        "Network administrator", "netadmin packets routers",
        (("Building PCs", "Computer hardware"), ("Tinkering", "Electronics"),
         ("Solving riddles", "Logic games")),
        (24, ("Bachelor’s degree in information technology",
              "Associate degree in network administration")),
    ),
    *_paths(
        "IT manager", "tech systems uptime",
        (("Building PCs", "Computer hardware"), ("Coding", "Open source"),
         ("Mentoring", "Youth programs")),
        (29, ("Bachelor’s degree in information systems",
              "Master’s degree in information systems")),
    ),
    *_paths(
        "Accountant", "accountant ledger numbers",
        (("Budget planning", "Personal finance"), ("Sudoku", "Logic games"),
         ("Tracking expenses", "Small business")),
        (22, ("Bachelor’s degree in accounting",)),
        (24, ("Master’s degree in accounting",)),
    ),
    *_paths(
        "Financial analyst", "finance markets charts",
        (("Investing", "Stock markets"), ("Chess", "Strategy games"),
         ("Data visualization", "Economics")),
        (23, ("Bachelor’s degree in finance",)),
        (25, ("Master’s degree in finance",)),
    ),
    *_paths(
        "Marketing coordinator", "brands marketing campaigns",
        (("Photography", "Portraits"), ("Video editing", "Cinematography"),
         ("Blogging", "Storytelling")),
        (22, ("Bachelor’s degree in marketing",)),
    ),
    *_paths(
        "Human resources specialist", "people talent hiring",
        (("Mentoring", "Youth programs"), ("Public speaking", "Psychology"),
         ("Party planning", "Event design")),
        (22, ("Bachelor’s degree in human resources",)),
        (24, ("Graduate certificate in human resources",)),
    ),
    *_paths(
        "Graphic designer", "designer pixels graphics",
        (("Sketching", "Illustration"), ("Printmaking", "Graphic design"),
         ("Photography", "Street photography"),
         ("Digital art", "Color theory"),
         ("Calligraphy", "Typography")),
        (21, ("Associate degree in graphic design",)),
        (22, ("Bachelor’s degree in graphic design",)),
    ),
    *_paths(
        "Photographer", "photo lens snaps",
        (("Photography", "Camera gear"), ("Video editing", "Cinematography"),
         ("Photo walks", "Street photography")),
        (21, ("Photography certificate", "Associate degree in photography")),
        (22, ("Bachelor of Fine Arts in photography",)),
    ),
    *_paths(
        "Film editor", "editor edits reels",
        (("Film clubs", "Film festivals"), ("Video editing", "Documentaries"),
         ("Animation", "Cinematography"),
         ("Audio editing", "Sound recording")),
        (23, ("Bachelor’s degree in film production",)),
    ),
    *_paths(
        "Sound technician", "sound audio mixes",
        (("Guitar", "Live music"), ("Drumming", "Rock music"), ("Songwriting", "Blues"),
         ("Music production", "Sound design"),
         ("DJing", "Electronic music")),
        (21, ("Audio production certificate",)),
    ),
    *_paths(
        "Journalist", "reporter writes news",
        (("Journaling", "Creative nonfiction"), ("Photography", "Photojournalism"),
         ("Reading", "Memoirs"),
         ("Podcasting", "Public radio")),
        (22, ("Bachelor’s degree in journalism",)),
        (24, ("Master’s degree in journalism",)),
    ),
    *_paths(
        "Copy editor", "editor edits commas",
        (("Reading", "Historical fiction"), ("Creative writing", "Short stories"),
         ("Book clubs", "Memoirs"),
         ("Crosswords", "Wordplay")),
        (23, ("Bachelor’s degree in English",)),
    ),
    *_paths(
        "Elementary school teacher", "teacher teaches classroom",
        (("Reading", "Fantasy"), ("Painting", "Illustration"),
         ("Story hours", "Child development")),
        (22, ("Bachelor’s degree in elementary education",)),
        (24, ("Master’s degree in elementary education",)),
    ),
    *_paths(
        "Music teacher", "music notes teaches",
        (("Piano", "Classical music"), ("Guitar", "Jazz"), ("Singing", "Folk music"),
         ("Playing violin", "Classical music"),
         ("Community theater", "Musicals")),
        (22, ("Bachelor’s degree in music education",)),
        (24, ("Master’s degree in music education",)),
    ),
    *_paths(
        "History teacher", "history teaches timelines",
        (("Museum visits", "Ancient history"), ("Walking tours", "Local history"),
         ("Genealogy", "Family history")),
        (23, ("Bachelor’s degree in history",)),
        (25, ("Master’s degree in history",)),
    ),
    *_paths(
        "Social worker", "outreach community advocacy",
        (("Volunteering", "Mutual aid"), ("Mentoring", "Youth programs"),
         ("Sign language", "Education")),
        (22, ("Bachelor’s degree in social work",)),
        (24, ("Master’s degree in social work",)),
    ),
    *_paths(
        "Civil engineer", "civil bridges engineer",
        (("Model building", "Mechanical design"), ("Sketching", "Graphic design"),
         ("Walking tours", "Geography")),
        (22, ("Bachelor’s degree in civil engineering",)),
        (24, ("Master’s degree in civil engineering",)),
    ),
    *_paths(
        "Mechanical engineer", "engineer gears machines",
        (("Tinkering", "Robotics"), ("Model building", "Mechanical design"),
         ("3D printing", "Maker fairs"),
         ("Bike repair", "Custom bikes")),
        (22, ("Bachelor’s degree in mechanical engineering",)),
        (24, ("Master’s degree in mechanical engineering",)),
    ),
    *_paths(
        "Architect", "architect plans arch",
        (("Sketching", "Illustration"), ("Model building", "Miniatures"),
         ("Photography", "Landscapes"),
         ("Home improvement", "Architecture")),
        (27, ("Bachelor of Architecture", "Master of Architecture")),
    ),
    *_paths(
        "Park ranger", "ranger parks trails",
        (("Camping", "National parks"), ("Hiking", "Trail maps"), ("Birding", "Wildlife"),
         ("Geocaching", "Scenic trails")),
        (22, ("Bachelor’s degree in environmental science",)),
    ),
    *_paths(
        "Wildlife biologist", "wildlife ecology fieldwork",
        (("Birding", "Bird migration"), ("Nature walks", "Native species"),
         ("Photography", "Landscapes")),
        (22, ("Bachelor’s degree in wildlife biology",)),
        (24, ("Master’s degree in wildlife biology",)),
    ),
    *_paths(
        "Forester", "forester timber trees",
        (("Hiking", "Mountains"), ("Camping", "Wilderness skills"),
         ("Backpacking", "National parks"),
         ("Tree planting", "Public parks")),
        (22, ("Bachelor’s degree in forestry",)),
    ),
    *_paths(
        "Athletic trainer", "trainer sports recovery",
        (("Running", "Track and field"), ("Cycling", "Endurance sports"),
         ("Playing soccer", "Soccer leagues"),
         ("Weight training", "Sports nutrition")),
        (24, ("Master’s degree in athletic training",)),
    ),
    *_paths(
        "Librarian", "librarian stacks books",
        (("Book clubs", "Science fiction"), ("Reading", "Fantasy"),
         ("Creative writing", "Literary magazines"),
         ("Bookbinding", "Book design")),
        (24, ("Master’s degree in library science",)),
    ),
    *_paths(
        "Museum curator", "curator museum exhibits",
        (("Museum visits", "Archaeology"), ("Traveling", "World cultures"),
         ("Painting", "Art history")),
        (26, ("Master’s degree in museum studies", "Master’s degree in art history")),
    ),
    *_paths(
        "Urban planner", "planner cities zoning",
        (("Walking tours", "Local history"), ("Cycling", "Mobility training"),
         ("Tree planting", "Public parks")),
        (24, ("Master’s degree in urban planning",)),
    ),
    *_paths(
        "School counselor", "counselor guidance school",
        (("Mentoring", "Youth programs"), ("Public speaking", "Child development"),
         ("Tutoring", "Local charities")),
        (25, ("Master’s degree in school counseling",)),
    ),
    *_paths(
        "Nurse practitioner", "nurse clinic scrubs",
        (("Volunteering", "Mutual aid"), ("Fitness walking", "Healthy aging"),
         ("Meal prepping", "Nutrition")),
        (27, ("Master’s degree in nursing",)),
        (29, ("Doctor of Nursing Practice (D.N.P.)",)),
    ),
    *_paths(
        "Occupational therapist", "therapy rehab mobility",
        (("Pottery", "Studio crafts"), ("Pilates", "Mobility training"),
         ("Stretching", "Human anatomy")),
        (25, ("Master’s degree in occupational therapy",)),
        (27, ("Doctor of Occupational Therapy (O.T.D.)",)),
    ),
    *_paths(
        "Attorney", "lawyer legal briefs",
        (("Reading", "Memoirs"), ("Creative writing", "Creative nonfiction"),
         ("Debating", "Public policy")),
        (26, ("Juris Doctor (J.D.)",)),
    ),
    *_paths(
        "Family physician", "familymed clinic physician",
        (("Meal prepping", "Nutrition"), ("Volunteering", "Local charities"),
         ("Fitness walking", "Healthy aging")),
        (30, ("Doctor of Medicine (M.D.)", "Doctor of Osteopathic Medicine (D.O.)")),
    ),
    *_paths(
        "Pediatrician", "peds pediatrics kidsdoc",
        (("Story hours", "Child development"), ("Mentoring", "Youth programs"),
         ("Cooking", "Seasonal cooking")),
        (30, ("Doctor of Medicine (M.D.)", "Doctor of Osteopathic Medicine (D.O.)")),
    ),
    *_paths(
        "Dentist", "dentist dental smiles",
        (("Model building", "Miniatures"), ("Volunteering", "Local charities"),
         ("Pottery", "Sculpture")),
        (27, ("Doctor of Dental Surgery (D.D.S.)", "Doctor of Dental Medicine (D.M.D.)")),
    ),
    *_paths(
        "Veterinarian", "vet pets paws",
        (("Birding", "Wildlife"), ("Nature walks", "Conservation"),
         ("Dog training", "Animal behavior")),
        (27, ("Doctor of Veterinary Medicine (D.V.M.)",)),
    ),
    *_paths(
        "University professor", "prof campus lectures",
        (("Museum visits", "Ancient history"), ("Reading", "Historical fiction"),
         ("Genealogy", "Local archives")),
        (31, ("Ph.D. in history", "Ph.D. in art history", "Ph.D. in archaeology")),
    ),
    *_paths(
        "Research physicist", "physics quantum atoms",
        (("Stargazing", "Cosmology"), ("Tinkering", "Electronics"),
         ("Science fairs", "Science outreach")),
        (29, ("Ph.D. in physics",)),
    ),
    *_paths(
        "Clinical psychologist", "psych mind behavior",
        (("Meditation", "Mindfulness"), ("Journaling", "Creative nonfiction"),
         ("Public speaking", "Psychology")),
        (29, ("Ph.D. in clinical psychology", "Doctor of Psychology (Psy.D.)")),
    ),

    # Healthcare, education, public service and business
    *_paths(
        "Nursing assistant", "caregiver scrubs care",
        (("Fitness walking", "Healthy aging"), ("Volunteering", "Mutual aid"),
         ("Tai chi", "Healthy aging")),
        (21, ("Nursing assistant certificate",
              "High school diploma and nursing assistant training")),
    ),
    *_paths(
        "Home health aide", "caregiver homecare helps",
        (("Meal prepping", "Nutrition"), ("Volunteering", "Local charities"),
         ("Cooking", "Seasonal cooking")),
        (21, ("High school diploma", "Home health aide certificate")),
    ),
    *_paths(
        "Licensed practical nurse", "nurse nursing scrubs",
        (("Tai chi", "Healthy aging"), ("Volunteering", "Mutual aid"),
         ("Meal prepping", "Nutrition")),
        (21, ("Practical nursing diploma", "Practical nursing certificate")),
    ),
    *_paths(
        "Pharmacy technician", "pharmtech pharmacy scripts",
        (("Sudoku", "Math puzzles"), ("Meal prepping", "Nutrition"),
         ("Volunteering", "Local charities")),
        (21, ("High school diploma and on-the-job training", "Pharmacy technician certificate")),
    ),
    *_paths(
        "Dental assistant", "dental smiles teeth",
        (("Volunteering", "Local charities"), ("Meal prepping", "Nutrition"),
         ("Model building", "Miniatures")),
        (21, ("Dental assisting certificate", "Dental assisting diploma")),
    ),
    *_paths(
        "Physical therapist assistant", "rehab movement mobility",
        (("Stretching", "Human anatomy"), ("Weight training", "Mobility training"),
         ("Aqua aerobics", "Healthy aging")),
        (21, ("Associate degree in physical therapist assisting",)),
    ),
    *_paths(
        "Occupational therapy assistant", "rehab therapy skills",
        (("Knitting", "Textiles"), ("Pilates", "Mobility training"),
         ("Tai chi", "Healthy aging")),
        (21, ("Associate degree in occupational therapy assisting",)),
    ),
    *_paths(
        "Respiratory therapist", "respiratory lungs breathing",
        (("Singing", "Live music"), ("Fitness walking", "Healthy aging"),
         ("Running", "Endurance sports")),
        (21, ("Associate degree in respiratory therapy",)),
        (22, ("Bachelor’s degree in respiratory therapy",)),
    ),
    *_paths(
        "Diagnostic medical sonographer", "sono scans ultrasound",
        (("Photography", "Camera gear"), ("Stretching", "Human anatomy"),
         ("Tinkering", "Electronics")),
        (21, ("Associate degree in diagnostic medical sonography",)),
        (22, ("Bachelor’s degree in diagnostic medical sonography",)),
    ),
    *_paths(
        "Emergency medical technician", "emt rescue ambulance",
        (("Hiking", "Wilderness skills"), ("Running", "Endurance sports"),
         ("Volunteering", "Mutual aid")),
        (21, ("Emergency medical technician certificate",)),
    ),
    *_paths(
        "Medical records specialist", "records charts coding",
        (("Genealogy", "Local archives"), ("Sudoku", "Logic games"),
         ("Data visualization", "Statistics")),
        (21, ("Medical coding certificate",
              "Associate degree in health information technology")),
    ),
    *_paths(
        "Medical receptionist", "clinic desk checkin",
        (("Sign language", "Linguistics"), ("Volunteering", "Local charities"),
         ("Fitness walking", "Healthy aging")),
        (21, ("High school diploma", "Medical office administration certificate")),
    ),
    *_paths(
        "Health educator", "health wellness teaches",
        (("Public speaking", "Education"), ("Meal prepping", "Nutrition"),
         ("Mentoring", "Youth programs")),
        (22, ("Bachelor’s degree in health education", "Bachelor’s degree in public health")),
    ),
    *_paths(
        "Health services manager", "health admin healthcare",
        (("Volunteering", "Local charities"), ("Debating", "Public policy"),
         ("Data visualization", "Statistics")),
        (29, ("Bachelor’s degree in healthcare administration",
              "Master’s degree in health administration")),
    ),
    *_paths(
        "Dietitian", "dietitian nutrition eats",
        (("Cooking", "Seasonal cooking"), ("Meal prepping", "Nutrition"),
         ("Weight training", "Sports nutrition")),
        (25, ("Master’s degree in nutrition", "Master’s degree in dietetics")),
    ),
    *_paths(
        "Speech-language pathologist", "speech language words",
        (("Sign language", "Linguistics"), ("Story hours", "Child development"),
         ("Tutoring", "Youth programs")),
        (25, ("Master’s degree in speech-language pathology",)),
    ),
    *_paths(
        "Physician assistant", "clinic scrubs care",
        (("Fitness walking", "Healthy aging"), ("Volunteering", "Mutual aid"),
         ("Running", "Exercise science")),
        (26, ("Master’s degree in physician assistant studies",)),
    ),
    *_paths(
        "Physical therapist", "physio movement rehab",
        (("Stretching", "Human anatomy"), ("Pilates", "Mobility training"),
         ("Cycling", "Endurance sports")),
        (26, ("Doctor of Physical Therapy (D.P.T.)",)),
    ),
    *_paths(
        "Pharmacist", "pharmacist pharmacy scripts",
        (("Volunteering", "Local charities"), ("Meal prepping", "Nutrition"),
         ("Science fairs", "Science outreach")),
        (26, ("Doctor of Pharmacy (Pharm.D.)",)),
    ),
    *_paths(
        "Optometrist", "optometry vision eyes",
        (("Photography", "Camera gear"), ("Telescope making", "Astronomy"),
         ("Jigsaw puzzles", "Optical illusions")),
        (27, ("Doctor of Optometry (O.D.)",)),
    ),
    *_paths(
        "Audiologist", "hearing audio ears",
        (("Audio editing", "Sound recording"), ("Music production", "Sound design"),
         ("Sign language", "Linguistics")),
        (27, ("Doctor of Audiology (Au.D.)",)),
    ),
    *_paths(
        "Psychiatrist", "psych mind wellness",
        (("Meditation", "Mindfulness"), ("Reading", "Memoirs"),
         ("Public speaking", "Psychology")),
        (31, ("Doctor of Medicine (M.D.)", "Doctor of Osteopathic Medicine (D.O.)")),
    ),
    *_paths(
        "General surgeon", "surgeon surgery scrubs",
        (("Model building", "Mechanical design"), ("Stretching", "Human anatomy"),
         ("Mentoring", "Youth programs")),
        (32, ("Doctor of Medicine (M.D.)", "Doctor of Osteopathic Medicine (D.O.)")),
    ),
    *_paths(
        "Cardiologist", "cardio heart pulse",
        (("Running", "Endurance sports"), ("Meal prepping", "Nutrition"),
         ("Cycling", "Exercise science")),
        (33, ("Doctor of Medicine (M.D.)", "Doctor of Osteopathic Medicine (D.O.)")),
    ),
    *_paths(
        "Preschool teacher", "preschool teacher storytime",
        (("Story hours", "Child development"), ("Card making", "Paper art"),
         ("Singing", "Folk music")),
        (21, ("Associate degree in early childhood education",)),
        (22, ("Bachelor’s degree in early childhood education",)),
    ),
    *_paths(
        "Teaching assistant", "classroom school lessons",
        (("Tutoring", "Youth programs"), ("Story hours", "Child development"),
         ("Reading", "Fantasy")),
        (21, ("Some college", "Associate degree in education")),
    ),
    *_paths(
        "Childcare worker", "childcare playtime kids",
        (("Story hours", "Child development"), ("Origami", "Paper art"),
         ("Mentoring", "Youth programs")),
        (21, ("High school diploma", "Early childhood education certificate")),
    ),
    *_paths(
        "Special education teacher", "teacher inclusion learning",
        (("Sign language", "Education"), ("Tutoring", "Youth programs"),
         ("Audiobooks", "Fantasy")),
        (22, ("Bachelor’s degree in special education",)),
        (24, ("Master’s degree in special education",)),
    ),
    *_paths(
        "Math teacher", "math algebra teaches",
        (("Sudoku", "Math puzzles"), ("Tutoring", "Youth programs"),
         ("Data visualization", "Statistics")),
        (22, ("Bachelor’s degree in mathematics education",)),
        (24, ("Master’s degree in mathematics education",)),
    ),
    *_paths(
        "Science teacher", "science teaches labs",
        (("Science fairs", "Science outreach"), ("Stargazing", "Astronomy"),
         ("Nature walks", "Wildlife")),
        (22, ("Bachelor’s degree in science education",)),
        (24, ("Master’s degree in science education",)),
    ),
    *_paths(
        "Art teacher", "art paints teaches",
        (("Painting", "Art history"), ("Pottery", "Ceramics"), ("Sketching", "Illustration")),
        (22, ("Bachelor’s degree in art education",)),
        (24, ("Master’s degree in art education",)),
    ),
    *_paths(
        "Physical education teacher", "physed sports fitness",
        (("Playing volleyball", "College sports"), ("Running", "Track and field"),
         ("Mentoring", "Youth programs")),
        (22, ("Bachelor’s degree in physical education",)),
        (24, ("Master’s degree in physical education",)),
    ),
    *_paths(
        "English teacher", "english lit grammar",
        (("Book clubs", "Historical fiction"), ("Writing poetry", "Literary magazines"),
         ("Crosswords", "Wordplay")),
        (22, ("Bachelor’s degree in English education",)),
        (24, ("Master’s degree in English education",)),
    ),
    *_paths(
        "School psychologist", "school psych learning",
        (("Mentoring", "Youth programs"), ("Story hours", "Child development"),
         ("Meditation", "Mindfulness")),
        (26, ("Education Specialist (Ed.S.) in school psychology",)),
        (30, ("Ph.D. in school psychology",)),
    ),
    *_paths(
        "School principal", "principal school campus",
        (("Mentoring", "Youth programs"), ("Public speaking", "Education"),
         ("Volunteering", "Local charities")),
        (31, ("Master’s degree in educational leadership",
              "Master’s degree in education administration")),
        (34, ("Doctor of Education (Ed.D.)",)),
    ),
    *_paths(
        "Academic advisor", "advisor campus advising",
        (("Tutoring", "Youth programs"), ("Public speaking", "Education"),
         ("Mentoring", "Local charities")),
        (24, ("Master’s degree in higher education", "Master’s degree in counseling")),
    ),
    *_paths(
        "Mental health counselor", "counselor wellness listens",
        (("Meditation", "Stress relief"), ("Public speaking", "Psychology"),
         ("Volunteering", "Mutual aid")),
        (26, ("Master’s degree in clinical mental health counseling",)),
    ),
    *_paths(
        "Marriage and family therapist", "therapist family therapy",
        (("Meditation", "Mindfulness"), ("Public speaking", "Psychology"),
         ("Reading", "Memoirs")),
        (27, ("Master’s degree in marriage and family therapy",)),
    ),
    *_paths(
        "Community health worker", "outreach wellness health",
        (("Volunteering", "Mutual aid"), ("Language exchange", "Education"),
         ("Fitness walking", "Healthy aging")),
        (21, ("High school diploma", "Community health worker certificate")),
    ),
    *_paths(
        "Social services assistant", "outreach community helps",
        (("Food bank shifts", "Mutual aid"), ("Volunteering", "Local charities"),
         ("Sign language", "Education")),
        (21, ("High school diploma", "Associate degree in human services")),
    ),
    *_paths(
        "Nonprofit director", "nonprofit mission impact",
        (("Volunteering", "Local charities"), ("Party planning", "Event design"),
         ("Public speaking", "Public policy")),
        (32, ("Bachelor’s degree in nonprofit management", "Master of Public Administration")),
    ),
    *_paths(
        "Legal secretary", "legal office filings",
        (("Reading", "Mystery novels"), ("Debating", "Public policy"),
         ("Crosswords", "Wordplay")),
        (21, ("Legal office certificate", "Associate degree in legal studies")),
    ),
    *_paths(
        "Court reporter", "steno court transcripts",
        (("Crosswords", "Wordplay"), ("Listening to radio", "Oral history"),
         ("Debating", "Public policy")),
        (22, ("Court reporting certificate", "Associate degree in court reporting")),
    ),
    *_paths(
        "Court clerk", "clerk court docket",
        (("Genealogy", "Local archives"), ("Debating", "Public policy"),
         ("Reading", "Mystery novels")),
        (21, ("High school diploma", "Associate degree in legal studies")),
    ),
    *_paths(
        "Mediator", "mediator dialogue peace",
        (("Debating", "Public policy"), ("Volunteering", "Mutual aid"),
         ("Meditation", "Stress relief")),
        (28, ("Bachelor’s degree in conflict resolution",
              "Master’s degree in dispute resolution")),
    ),
    *_paths(
        "City manager", "civic cityhall admin",
        (("Walking tours", "Local history"), ("Tree planting", "Public parks"),
         ("Debating", "Public policy")),
        (35, ("Master of Public Administration", "Master’s degree in public policy")),
    ),
    *_paths(
        "Public relations specialist", "comms press media",
        (("Public speaking", "Public policy"), ("Blogging", "Storytelling"),
         ("Podcasting", "Broadcasting")),
        (22, ("Bachelor’s degree in communications", "Bachelor’s degree in public relations")),
    ),
    *_paths(
        "Fundraiser", "giving donors fundraising",
        (("Party planning", "Event design"), ("Volunteering", "Local charities"),
         ("Public speaking", "Education")),
        (22, ("Bachelor’s degree in communications",
              "Bachelor’s degree in nonprofit management")),
    ),
    *_paths(
        "Event planner", "planner events parties",
        (("Hosting dinners", "Table settings"), ("Flower arranging", "Orchids"),
         ("Party planning", "Event design")),
        (22, ("Bachelor’s degree in hospitality", "Bachelor’s degree in event management")),
    ),
    *_paths(
        "Bank teller", "teller bank coins",
        (("Coin collecting", "Antiques"), ("Budget planning", "Personal finance"),
         ("Sudoku", "Math puzzles")),
        (21, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Payroll clerk", "payroll numbers payday",
        (("Sudoku", "Logic games"), ("Budget planning", "Personal finance"),
         ("Tracking expenses", "Small business")),
        (21, ("High school diploma", "Associate degree in accounting")),
    ),
    *_paths(
        "Loan officer", "loans lending credit",
        (("Budget planning", "Personal finance"), ("Home improvement", "Architecture"),
         ("Investing", "Economics")),
        (23, ("Bachelor’s degree in finance", "Bachelor’s degree in business administration")),
    ),
    *_paths(
        "Insurance agent", "agent insurance coverage",
        (("Car restoration", "Classic cars"), ("Budget planning", "Personal finance"),
         ("Home improvement", "Restoration")),
        (21, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Claims adjuster", "adjuster claims insurance",
        (("Car restoration", "Classic cars"), ("Home improvement", "Hand tools"),
         ("Photography", "Camera gear")),
        (22, ("High school diploma and on-the-job training", "Associate degree in business")),
    ),
    *_paths(
        "Real estate agent", "homes realty agent",
        (("Home decorating", "Home decor"), ("Walking tours", "Local history"),
         ("Home improvement", "Architecture")),
        (21, ("High school diploma and real estate coursework", "Real estate certificate")),
    ),
    *_paths(
        "Financial planner", "planner finance savings",
        (("Investing", "Stock markets"), ("Budget planning", "Personal finance"),
         ("Mentoring", "Youth programs")),
        (23, ("Bachelor’s degree in finance", "Bachelor’s degree in financial planning")),
    ),
    *_paths(
        "Financial manager", "finance budgets capital",
        (("Investing", "Economics"), ("Chess", "Strategy games"),
         ("Tracking expenses", "Small business")),
        (29, ("Bachelor’s degree in finance", "Master of Business Administration")),
    ),
    *_paths(
        "Actuary", "actuary risk stats",
        (("Fantasy sports", "Statistics"), ("Sudoku", "Math puzzles"),
         ("Chess", "Strategy games")),
        (23, ("Bachelor’s degree in actuarial science", "Bachelor’s degree in mathematics")),
        (25, ("Master’s degree in actuarial science",)),
    ),
    *_paths(
        "Economist", "econ markets economics",
        (("Data visualization", "Economics"), ("Debating", "Public policy"),
         ("Investing", "Stock markets")),
        (24, ("Master’s degree in economics", "Master’s degree in applied economics")),
        (29, ("Ph.D. in economics",)),
    ),
    *_paths(
        "Market research analyst", "trends research insights",
        (("Data visualization", "Consumer trends"), ("Thrifting", "Vintage finds"),
         ("Fantasy sports", "Statistics")),
        (22, ("Bachelor’s degree in marketing", "Bachelor’s degree in statistics")),
    ),
    *_paths(
        "Recruiter", "recruiter talent hiring",
        (("Mentoring", "Youth programs"), ("Public speaking", "Psychology"),
         ("Party planning", "Event design")),
        (22, ("Bachelor’s degree in human resources", "Bachelor’s degree in communications")),
    ),
    *_paths(
        "Project manager", "projects plans milestones",
        (("Party planning", "Event design"), ("Board games", "Strategy games"),
         ("Budget planning", "Small business")),
        (26, ("Bachelor’s degree in business administration",
              "Bachelor’s degree in project management")),
        (27, ("Graduate certificate in project management",)),
    ),
    *_paths(
        "Management consultant", "consultant strategy business",
        (("Public speaking", "Psychology"), ("Data visualization", "Small business"),
         ("Traveling", "World cultures")),
        (25, ("Bachelor’s degree in business administration",
              "Master of Business Administration")),
    ),

    # Trades, transportation, agriculture and services
    *_paths(
        "Bricklayer", "mason bricks mortar",
        (("Home improvement", "Architecture"), ("Antiquing", "Historic homes")),
        (23, ("High school diploma and apprenticeship",
              "High school equivalency (GED) and apprenticeship")),
    ),
    *_paths(
        "Tile setter", "tile grout mosaic",
        (("Pottery", "Ceramics"), ("Home improvement", "Interior design")),
        (21, ("High school diploma", "High school equivalency (GED)")),
    ),
    *_paths(
        "Glazier", "glass panes glazier",
        (("Glass painting", "Decorative arts"), ("Home improvement", "Architecture")),
        (23, ("High school diploma and apprenticeship",
              "High school equivalency (GED) and apprenticeship")),
    ),
    *_paths(
        "House painter", "painter paints colors",
        (("Painting murals", "Color theory"), ("Furniture repair", "Restoration")),
        (21, ("High school diploma", "High school equivalency (GED)")),
    ),
    *_paths(
        "Sheet metal worker", "metal bends steel",
        (("Metalworking", "Studio crafts"), ("Model building", "Mechanical design")),
        (23, ("High school diploma and apprenticeship",
              "High school equivalency (GED) and apprenticeship")),
    ),
    *_paths(
        "Solar panel installer", "solar panels watts",
        (("Tinkering", "Electronics"), ("Home improvement", "Hand tools")),
        (21, ("High school diploma", "Solar installation certificate")),
    ),
    *_paths(
        "Building inspector", "inspector buildings codes",
        (("Home improvement", "Architecture"), ("Walking tours", "Local history"),
         ("Antiquing", "Historic homes")),
        (27, ("High school diploma", "Associate degree in construction technology")),
    ),
    *_paths(
        "Heavy equipment operator", "operator digger diesel",
        (("Model building", "Mechanical design"), ("Car restoration", "Engine design")),
        (22, ("High school diploma", "Heavy equipment operation certificate")),
    ),
    *_paths(
        "Avionics technician", "avionics radar flight",
        (("Radio building", "Electronics"), ("Flying drones", "Aviation"),
         ("Tinkering", "Computer hardware")),
        (22, ("Avionics certificate", "Associate degree in avionics")),
    ),
    *_paths(
        "Aircraft mechanic", "aircraft hangar jets",
        (("Plane spotting", "Aviation"), ("Car restoration", "Engine design"),
         ("Model building", "Model kits")),
        (22, ("Aviation maintenance diploma", "Associate degree in aviation maintenance")),
    ),
    *_paths(
        "Diesel mechanic", "diesel wrench engines",
        (("Car restoration", "Engine design"), ("Metalworking", "Studio crafts")),
        (22, ("High school diploma", "Diesel technology diploma")),
    ),
    *_paths(
        "Motorcycle mechanic", "moto bikes garage",
        (("Motorcycling", "Custom bikes"), ("Road trips", "Travel guides")),
        (21, ("Motorcycle repair certificate", "Motorcycle technology diploma")),
    ),
    *_paths(
        "Bicycle mechanic", "bikes spokes pedals",
        (("Cycling", "Endurance sports"), ("Bike repair", "Custom bikes")),
        (21, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Elevator mechanic", "lifts elevators gears",
        (("Building robots", "Electronics"), ("Model building", "Mechanical design")),
        (23, ("High school diploma and apprenticeship",
              "High school equivalency (GED) and apprenticeship")),
    ),
    *_paths(
        "Appliance repair technician", "fixes repairs tools",
        (("Tinkering", "Electronics"), ("Home improvement", "Hand tools")),
        (21, ("High school diploma", "Appliance repair certificate")),
    ),
    *_paths(
        "Wind turbine technician", "windtech turbines wind",
        (("Climbing", "Endurance sports"), ("Model building", "Mechanical design")),
        (22, ("Wind energy certificate", "Associate degree in wind energy technology")),
    ),
    *_paths(
        "Printing press operator", "printer press ink",
        (("Printmaking", "Color theory"), ("Bookbinding", "Typography")),
        (21, ("High school diploma", "Graphic communications certificate")),
    ),
    *_paths(
        "Upholsterer", "fabric stitches cushions",
        (("Sewing", "Textiles"), ("Furniture repair", "Furniture design"),
         ("Thrifting", "Vintage finds")),
        (21, ("High school diploma", "Upholstery certificate")),
    ),
    *_paths(
        "CNC programmer", "cnc tooling machining",
        (("3D printing", "Maker fairs"), ("Model building", "Mechanical design")),
        (22, ("CNC programming certificate", "Associate degree in manufacturing technology")),
    ),
    *_paths(
        "Jeweler", "jeweler gems silver",
        (("Jewelry making", "Handmade jewelry"), ("Antiquing", "Vintage finds"),
         ("Sketching", "Illustration")),
        (22, ("High school diploma", "Jewelry arts diploma")),
    ),
    *_paths(
        "Electronics assembler", "circuits solder boards",
        (("Building robots", "Electronics"), ("Model trains", "Railways")),
        (21, ("High school diploma", "Electronics assembly certificate")),
    ),
    *_paths(
        "Tool and die maker", "toolmaker tooling steel",
        (("Metalworking", "Sculpture"), ("3D printing", "Maker fairs"),
         ("Model building", "Mechanical design")),
        (23, ("Tool and die certificate", "Associate degree in machine tool technology")),
    ),
    *_paths(
        "Production supervisor", "production factory shifts",
        (("Mentoring", "Youth programs"), ("Tinkering", "Robotics"),
         ("Data visualization", "Statistics")),
        (27, ("High school diploma", "Associate degree in manufacturing technology")),
    ),
    *_paths(
        "Cabinetmaker", "cabinets woodwork joinery",
        (("Wood carving", "Craftsmanship"), ("Sketching", "Illustration"),
         ("Antiquing", "Antiques")),
        (21, ("High school diploma", "Cabinetmaking diploma")),
    ),
    *_paths(
        "Truck driver", "trucker hauls rigs",
        (("Road trips", "Geography"), ("Audiobooks", "Mystery novels"),
         ("Listening to radio", "Public radio")),
        (21, ("Commercial driving certificate", "Truck driving diploma")),
    ),
    *_paths(
        "Railroad conductor", "conductor trains rails",
        (("Model trains", "Transport history"), ("Train travel", "Geography")),
        (22, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Locomotive engineer", "rail trains engines",
        (("Model building", "Railways"), ("Train travel", "Local history")),
        (25, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Flight attendant", "cabincrew flights skies",
        (("Language study", "World cultures"), ("Photography", "Landscapes"),
         ("Traveling", "Travel guides")),
        (22, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Deckhand", "deckhand boats knots",
        (("Sailing", "Boats"), ("Photography", "Landscapes")),
        (21, ("High school diploma", "High school equivalency (GED)")),
    ),
    *_paths(
        "Ship captain", "captain skipper sails",
        (("Sailing", "Coastal towns"), ("Traveling", "Geography"),
         ("Stargazing", "Night skies")),
        (29, ("Marine navigation diploma", "Bachelor’s degree in marine transportation")),
    ),
    *_paths(
        "Shipping clerk", "shipping parcels freight",
        (("Stamp collecting", "Vintage finds"), ("Model trains", "Transport history")),
        (21, ("High school diploma", "High school equivalency (GED)")),
    ),
    *_paths(
        "Logistics coordinator", "logistics cargo routes",
        (("Board games", "Strategy games"), ("Road trips", "Geography")),
        (22, ("Bachelor’s degree in logistics", "Bachelor’s degree in supply chain management")),
    ),
    *_paths(
        "Greenhouse worker", "plants seedlings grows",
        (("Gardening", "Houseplants"), ("Butterfly spotting", "Pollinators"),
         ("Bonsai", "Botany")),
        (21, ("High school diploma", "Horticulture certificate")),
    ),
    *_paths(
        "Farm equipment operator", "tractor harvest fields",
        (("Tinkering", "Electronics"), ("Growing vegetables", "Botany"),
         ("Car restoration", "Engine design")),
        (21, ("High school diploma", "High school equivalency (GED)")),
    ),
    *_paths(
        "Ranch hand", "ranch horses cattle",
        (("Horse riding", "Animal behavior"), ("Camping", "Wilderness skills")),
        (21, ("High school diploma", "High school equivalency (GED)")),
    ),
    *_paths(
        "Orchard worker", "orchard fruit harvest",
        (("Beekeeping", "Pollinators"), ("Canning", "Seasonal cooking"),
         ("Pie baking", "Family recipes")),
        (21, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Farm manager", "farmer farm crops",
        (("Growing vegetables", "Botany"), ("Beekeeping", "Pollinators"),
         ("Canning", "Local markets"),
         ("Budget planning", "Small business")),
        (28, ("High school diploma", "Associate degree in agribusiness")),
    ),
    *_paths(
        "Commercial fisher", "fishing catch nets",
        (("Fishing", "Marine life"), ("Grilling", "Seasonal cooking")),
        (21, ("High school diploma", "High school equivalency (GED)")),
    ),
    *_paths(
        "Bartender", "bartender pours cocktails",
        (("Making mocktails", "Specialty drinks"), ("Trivia nights", "Wordplay"),
         ("Cooking", "Herbs and spices")),
        (21, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Butcher", "butcher cuts steaks",
        (("Smoking meats", "Herbs and spices"), ("Cooking", "Local markets"),
         ("Fishing", "Rivers")),
        (21, ("High school diploma", "Meat cutting certificate")),
    ),
    *_paths(
        "School cafeteria cook", "cook lunches kitchen",
        (("Cooking", "Seasonal cooking"), ("Baking", "Family recipes"),
         ("Food bank shifts", "Local charities"),
         ("Meal prepping", "Nutrition")),
        (21, ("High school diploma", "High school equivalency (GED)")),
    ),
    *_paths(
        "Hotel concierge", "concierge hotel travel",
        (("Walking tours", "Local history"), ("Café hopping", "Local cafés"),
         ("Volunteering", "Local events"),
         ("Party planning", "Event design")),
        (22, ("High school diploma", "Associate degree in hospitality")),
    ),
    *_paths(
        "Tour guide", "guide tours explores",
        (("Museum visits", "Local history"), ("Photo walks", "Street photography"),
         ("Language study", "World cultures"),
         ("Public speaking", "Education")),
        (21, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Pet groomer", "groomer paws clips",
        (("Dog training", "Dog breeds"), ("Volunteering", "Local charities"),
         ("Pet photography", "Pet care")),
        (21, ("High school diploma", "Pet grooming certificate")),
    ),
    *_paths(
        "Nail technician", "nailtech nails polish",
        (("Painting", "Color theory"), ("Jewelry making", "Decorative arts"),
         ("Nail art", "Beauty trends")),
        (21, ("Nail technology certificate", "Cosmetology diploma")),
    ),
    *_paths(
        "Theater usher", "usher tickets shows",
        (("Community theater", "Musicals"), ("Singing", "Live music")),
        (21, ("High school diploma", "Some college")),
    ),

    # Science, technology, design, arts and recreation
    *_paths(
        "Astronomer", "astro stars orbits",
        (("Astrophotography", "Night skies"), ("Telescope making", "Astronomy"),
         ("Stargazing", "Cosmology")),
        (29, ("Ph.D. in astronomy", "Ph.D. in astrophysics")),
    ),
    *_paths(
        "Meteorologist", "weather storms forecast",
        (("Snowshoeing", "Snow conditions"), ("Photography", "Landscapes"),
         ("Sailing", "Coastal towns")),
        (22, ("Bachelor’s degree in meteorology", "Bachelor’s degree in atmospheric science")),
    ),
    *_paths(
        "Geologist", "geo rocks geology",
        (("Hiking", "Geology"), ("Backpacking", "Mountains"), ("Museum visits", "Geography")),
        (22, ("Bachelor’s degree in geology", "Bachelor’s degree in earth science")),
    ),
    *_paths(
        "Hydrologist", "water rivers hydro",
        (("Kayaking", "Rivers"), ("Canoeing", "Lakes"), ("Nature walks", "Wetlands")),
        (22, ("Bachelor’s degree in hydrology", "Bachelor’s degree in geology")),
        (24, ("Master’s degree in hydrology",)),
    ),
    *_paths(
        "Cartographer", "maps atlas carto",
        (("Orienteering", "Trail maps"), ("Antiquing", "Old maps"), ("Traveling", "Geography")),
        (22, ("Bachelor’s degree in cartography", "Bachelor’s degree in geography")),
    ),
    *_paths(
        "Statistician", "stats data numbers",
        (("Playing softball", "Sports statistics"), ("Sudoku", "Math puzzles"),
         ("Card games", "Strategy games"),
         ("Data visualization", "Statistics")),
        (24, ("Master’s degree in statistics", "Master’s degree in applied mathematics")),
    ),
    *_paths(
        "Chemical technician", "chem lab science",
        (("Darkroom printing", "Vintage cameras"), ("Pottery", "Ceramics"),
         ("Weaving", "Natural dyes")),
        (21, ("Associate degree in chemical technology", "Associate degree in chemistry")),
    ),
    *_paths(
        "Archaeologist", "digs relics artifacts",
        (("Museum visits", "Archaeology"), ("Traveling", "Ancient history"),
         ("Pottery", "Decorative arts")),
        (24, ("Master’s degree in archaeology", "Master’s degree in anthropology")),
    ),
    *_paths(
        "Materials scientist", "materials alloys research",
        (("Metalworking", "Sculpture"), ("3D printing", "Maker fairs"),
         ("Glass painting", "Studio crafts")),
        (22, ("Bachelor’s degree in materials science", "Bachelor’s degree in chemistry")),
    ),
    *_paths(
        "Computer systems analyst", "analyst systems tech",
        (("Board games", "Strategy games"), ("Sudoku", "Logic games"),
         ("Tinkering", "Computer hardware")),
        (22, ("Bachelor’s degree in information systems",
              "Bachelor’s degree in computer science")),
    ),
    *_paths(
        "Information security analyst", "infosec cyber security",
        (("Escape rooms", "Logic games"), ("Solving riddles", "Brain teasers"),
         ("Coding", "Open source")),
        (25, ("Bachelor’s degree in cybersecurity",
              "Bachelor’s degree in information technology")),
    ),
    *_paths(
        "Computer research scientist", "research computing code",
        (("Building robots", "Robotics"), ("Coding", "Computer hardware"),
         ("Playing Go", "Strategy games")),
        (24, ("Master’s degree in computer science", "Master’s degree in computer engineering")),
    ),
    *_paths(
        "Computer network architect", "networks systems routing",
        (("Radio building", "Electronics"), ("Building PCs", "Computer hardware"),
         ("Tinkering", "Maker fairs")),
        (29, ("Bachelor’s degree in information technology",
              "Bachelor’s degree in computer engineering")),
    ),
    *_paths(
        "Database administrator", "dba data queries",
        (("Genealogy", "Local archives"), ("Sudoku", "Puzzles"), ("Coding", "Open source")),
        (23, ("Bachelor’s degree in information systems",
              "Bachelor’s degree in information technology")),
    ),
    *_paths(
        "Software tester", "tester tests bugs",
        (("Gaming", "Indie games"), ("Escape rooms", "Puzzles"),
         ("Building PCs", "Open source")),
        (22, ("Bachelor’s degree in computer science",
              "Bachelor’s degree in software engineering")),
    ),
    *_paths(
        "User interface designer", "design pixels layouts",
        (("Calligraphy", "Typography"), ("Digital art", "Color theory"),
         ("Sketching", "Graphic design")),
        (22, ("Bachelor’s degree in interaction design", "Bachelor’s degree in graphic design")),
    ),
    *_paths(
        "Data scientist", "data models stats",
        (("Pickup basketball", "Sports statistics"), ("Solving riddles", "Math puzzles"),
         ("Chess", "Strategy games"),
         ("Data visualization", "Statistics")),
        (22, ("Bachelor’s degree in statistics", "Bachelor’s degree in data science")),
        (24, ("Master’s degree in data science", "Master’s degree in statistics")),
    ),
    *_paths(
        "Aerospace engineer", "aero rockets flight",
        (("Rocket modeling", "Spaceflight"), ("Model building", "Aviation"),
         ("Stargazing", "Space history")),
        (22, ("Bachelor’s degree in aerospace engineering",
              "Bachelor’s degree in mechanical engineering")),
    ),
    *_paths(
        "Electrical engineer", "circuits volts watts",
        (("Radio building", "Radio"), ("Tinkering", "Electronics"),
         ("Playing synths", "Sound design")),
        (22, ("Bachelor’s degree in electrical engineering",)),
    ),
    *_paths(
        "Computer hardware engineer", "hardware chips boards",
        (("Building PCs", "Electronics"), ("Tinkering", "Robotics"), ("Gaming", "Retro games")),
        (22, ("Bachelor’s degree in computer engineering",
              "Bachelor’s degree in electrical engineering")),
    ),
    *_paths(
        "Environmental engineer", "eco water green",
        (("Litter cleanups", "Public parks"), ("Kayaking", "Lakes"),
         ("Nature walks", "Conservation")),
        (22, ("Bachelor’s degree in environmental engineering",
              "Bachelor’s degree in civil engineering")),
    ),
    *_paths(
        "Industrial engineer", "systems process design",
        (("Model building", "Mechanical design"), ("3D printing", "Robotics"),
         ("Board games", "Game design")),
        (22, ("Bachelor’s degree in industrial engineering",
              "Bachelor’s degree in manufacturing engineering")),
    ),
    *_paths(
        "Mechanical drafter", "cad drafts drawings",
        (("Model building", "Model kits"), ("3D printing", "Maker fairs"),
         ("Woodworking", "Furniture design")),
        (21, ("Associate degree in drafting", "Associate degree in mechanical design")),
    ),
    *_paths(
        "Mechatronics technician", "robotics motors sensors",
        (("Building robots", "Electronics"), ("3D printing", "Maker fairs"),
         ("Model trains", "Mechanical design")),
        (21, ("Associate degree in mechatronics", "Associate degree in robotics technology")),
    ),
    *_paths(
        "Mapping technician", "mapping gis maps",
        (("Geocaching", "Trail maps"), ("Orienteering", "Scenic trails"),
         ("Road trips", "Geography")),
        (21, ("High school diploma", "GIS certificate")),
    ),
    *_paths(
        "Archivist", "archivist archives records",
        (("Genealogy", "Family history"), ("Recording audio", "Oral history"),
         ("Collecting books", "Memoirs")),
        (24, ("Master’s degree in archival studies", "Master’s degree in library science")),
    ),
    *_paths(
        "Museum technician", "museum artifacts exhibits",
        (("Flea markets", "Antiques"), ("Museum visits", "Local history"),
         ("Bookbinding", "Book design")),
        (22, ("Bachelor’s degree in museum studies", "Bachelor’s degree in art history")),
    ),
    *_paths(
        "Exhibit designer", "exhibits displays design",
        (("Building dioramas", "Miniatures"), ("Community theater", "Stage design"),
         ("Museum visits", "World cultures")),
        (22, ("Bachelor’s degree in exhibition design", "Bachelor’s degree in interior design")),
    ),
    *_paths(
        "Art director", "art creative studio",
        (("Printmaking", "Graphic design"), ("Photo editing", "Portraits"),
         ("Bookbinding", "Typography")),
        (29, ("Bachelor’s degree in graphic design", "Bachelor’s degree in fine arts")),
    ),
    *_paths(
        "Illustrator", "draws ink sketches",
        (("Drawing comics", "Illustration"), ("Painting", "Color theory"),
         ("Reading comics", "Graphic novels")),
        (22, ("Bachelor’s degree in illustration", "Bachelor’s degree in fine arts")),
    ),
    *_paths(
        "Animator", "animator frames motion",
        (("Digital art", "Illustration"), ("Making short films", "Film festivals"),
         ("Gaming", "Game design")),
        (22, ("Bachelor’s degree in animation", "Bachelor’s degree in digital arts")),
    ),
    *_paths(
        "Fashion designer", "fashion designs style",
        (("Sewing", "Fabric design"), ("Embroidery", "Vintage clothing"),
         ("Thrifting", "Vintage finds"),
         ("Fashion blogging", "Personal style")),
        (22, ("Bachelor’s degree in fashion design", "Bachelor’s degree in apparel design")),
    ),
    *_paths(
        "Interior designer", "interiors decor spaces",
        (("Furniture repair", "Furniture design"), ("Antiquing", "Historic homes"),
         ("Painting", "Modern art"),
         ("Home decorating", "Color palettes")),
        (22, ("Bachelor’s degree in interior design",)),
    ),
    *_paths(
        "Actor", "actor stage acts",
        (("Improv", "Comedy"), ("Community theater", "Musicals"),
         ("Voice acting", "Audio dramas")),
        (21, ("Some college", "Acting certificate")),
    ),
    *_paths(
        "Composer", "composer scores music",
        (("Piano", "Classical music"), ("Watching movies", "Movie scores"),
         ("Songwriting", "Jazz")),
        (25, ("Bachelor’s degree in music composition", "Bachelor’s degree in music")),
    ),
    *_paths(
        "Radio host", "radio onair mic",
        (("Podcasting", "Public radio"), ("Collecting records", "Soul music"),
         ("Listening to radio", "Broadcasting")),
        (22, ("Bachelor’s degree in broadcasting", "Bachelor’s degree in communications")),
    ),
    *_paths(
        "Technical writer", "writer writes docs",
        (("Blogging", "Creative nonfiction"), ("Coding", "Open source"),
         ("Crosswords", "Wordplay")),
        (24, ("Bachelor’s degree in technical communication", "Bachelor’s degree in English")),
    ),
    *_paths(
        "Broadcast technician", "broadcast studio signals",
        (("Radio building", "Electronics"), ("Field recording", "Sound recording"),
         ("Video editing", "Documentaries")),
        (21, ("Associate degree in broadcast technology", "Associate degree in electronics")),
    ),
    *_paths(
        "Lighting technician", "lights stage lighting",
        (("Community theater", "Live shows"), ("Taking portraits", "Camera gear"),
         ("Making short films", "Cinematography")),
        (21, ("Stage lighting certificate", "Associate degree in technical theater")),
    ),
    *_paths(
        "Camera operator", "camera lens film",
        (("Film photography", "Camera gear"), ("Photo walks", "Street photography"),
         ("Film clubs", "Cinematography")),
        (22, ("Bachelor’s degree in film production", "Bachelor’s degree in cinematography")),
    ),
    *_paths(
        "Choreographer", "dance moves choreo",
        (("Dance classes", "Ballet"), ("Salsa dancing", "Live shows"),
         ("Pilates", "Mobility training")),
        (26, ("Some college", "Bachelor’s degree in dance")),
    ),
    *_paths(
        "Soccer coach", "coach soccer goals",
        (("Playing soccer", "Soccer leagues"), ("Mentoring", "Youth programs"),
         ("Running", "Endurance sports")),
        (22, ("Bachelor’s degree in kinesiology", "Bachelor’s degree in sports management")),
    ),
    *_paths(
        "Sports referee", "ref whistle referee",
        (("Pickup basketball", "Basketball"), ("Playing volleyball", "College sports"),
         ("Running", "Track and field")),
        (21, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Fitness instructor", "fitness trains workouts",
        (("Weight training", "Exercise science"), ("Yoga", "Mobility training"),
         ("Cycling", "Sports nutrition"),
         ("Aqua aerobics", "Healthy aging")),
        (21, ("Group fitness certificate", "Associate degree in exercise science")),
    ),
    *_paths(
        "Recreation assistant", "rec games parks",
        (("Disc golf", "Local leagues"), ("Volunteering", "Local events"),
         ("Bowling", "Tournament play")),
        (21, ("High school diploma", "Some college")),
    ),
    *_paths(
        "Lifeguard", "lifeguard swims rescue",
        (("Swimming", "Lakes"), ("Paddleboarding", "Coastal towns"), ("Running", "Marathons")),
        (21, ("High school diploma", "Some college")),
    ),
)

# Use exact catalog matches so custom or missing titles never enter usernames.
HANDLE_WORDS = {path.profession: path.handle_words for path in _CAREERS}

# Match the credential as well as the profession. Some careers have both
# doctoral and non-doctoral routes. A J.D. alone does not confer this title.
_DOCTOR_PATHS = frozenset(
    (path.profession, degree)
    for path in _CAREERS for degree in path.education
    if degree.startswith(("Doctor of ", "Ph.D."))
)
SUFFIXES = ("Jr.", "Sr.", "II", "III", "IV")


def career_for(age: int) -> Career:
    # Pick a profession first so extra training routes do not change its odds.
    eligible: dict[str, list[Career]] = {}
    for path in _CAREERS:
        if path.minimum_age <= age:
            eligible.setdefault(path.profession, []).append(path)
    profession = secrets.choice(tuple(eligible))
    return secrets.choice(eligible[profession])


def prefixes(gender: str, profession: str, education: str) -> tuple[str, ...]:
    choices = ("Ms.", "Mrs.") if gender == "Woman" else ("Mr.",)
    if (profession, education) in _DOCTOR_PATHS:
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
