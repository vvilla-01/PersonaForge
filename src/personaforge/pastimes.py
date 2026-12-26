"""Related hobbies and interests, with short words for optional username themes."""

# Each pair groups six hobbies with six related interests. Keep the display
# spelling and the possible handle words together so they stay in sync.
_GROUPS = (
    (
        {
            "Hiking": "hikes trails", "Camping": "camps outdoors", "Backpacking": "treks",
            "Trail running": "trails runs", "Geocaching": "caches trails",
            "Orienteering": "maps compass",
        },
        {
            "National parks": "parks", "Mountains": "peaks", "Trail maps": "trails maps",
            "Geology": "rocks", "Wilderness skills": "outdoors", "Scenic trails": "trails",
        },
    ),
    (
        {
            "Birding": "birds birding", "Nature walks": "walks", "Beekeeping": "bees honey",
            "Wildlife tracking": "tracks", "Butterfly spotting": "butterfly",
            "Foraging": "forages",
        },
        {
            "Wildlife": "wildlife", "Bird migration": "birds", "Pollinators": "bees",
            "Wetlands": "marsh", "Native species": "nature", "Conservation": "wildlife",
        },
    ),
    (
        {
            "Gardening": "grows gardens", "Herb gardening": "herbs",
            "Flower arranging": "blooms", "Composting": "grows",
            "Growing vegetables": "veggies", "Bonsai": "bonsai",
        },
        {
            "Trees": "trees", "Botany": "plants", "Wildflowers": "flowers",
            "Houseplants": "plants", "Orchids": "orchids", "Garden design": "gardens",
        },
    ),
    (
        {
            "Kayaking": "paddles", "Fishing": "fishing", "Swimming": "swims",
            "Canoeing": "canoe", "Sailing": "sails", "Paddleboarding": "paddles",
        },
        {
            "Marine life": "ocean", "Rivers": "river", "Lakes": "lakes", "Boats": "boats",
            "Coastal towns": "coast", "Island travel": "islands",
        },
    ),
    (
        {
            "Cooking": "cooks eats", "Grilling": "grills bbq", "Pickling": "pickles",
            "Making pasta": "pasta", "Smoking meats": "bbq", "Canning": "cans",
        },
        {
            "Food history": "foodie", "Local markets": "markets",
            "World cuisines": "eats foodie", "Street food": "eats", "Herbs and spices": "spice",
            "Seasonal cooking": "foodie",
        },
    ),
    (
        {
            "Bread making": "bread bakes", "Baking": "bakes", "Cake decorating": "cakes",
            "Pie baking": "pies", "Chocolate making": "cocoa", "Making pastries": "pastry",
        },
        {
            "Sourdough": "dough", "Desserts": "sweets", "Pastry shops": "pastry",
            "Food science": "foodlab", "Family recipes": "recipes", "French pastry": "pastry",
        },
    ),
    (
        {
            "Coffee roasting": "roasts", "Latte art": "latte", "Tea tasting": "tea",
            "Home brewing": "brews", "Café hopping": "cafes", "Making mocktails": "mixes",
        },
        {
            "Coffee": "coffee brews", "Tea culture": "tea", "Espresso": "espresso",
            "Specialty drinks": "sips", "Local cafés": "cafes", "Coffee beans": "beans",
        },
    ),
    (
        {
            "Knitting": "knits", "Sewing": "sews", "Weaving": "weaves", "Quilting": "quilts",
            "Crochet": "crochet yarn", "Embroidery": "stitches",
        },
        {
            "Textiles": "threads", "Fashion": "style", "Folk art": "folkart",
            "Vintage clothing": "vintage", "Natural dyes": "dyes", "Fabric design": "fabric",
        },
    ),
    (
        {
            "Woodworking": "woodworks", "Furniture repair": "fixes", "Upcycling": "remakes",
            "Home improvement": "diy", "Wood carving": "carves", "Cabinetmaking": "woodworks",
        },
        {
            "Architecture": "arch", "Furniture design": "design", "Craftsmanship": "crafts",
            "Interior design": "interiors", "Hand tools": "tools", "Restoration": "restores",
        },
    ),
    (
        {
            "Sketching": "sketches draws", "Painting": "paints", "Printmaking": "prints",
            "Digital art": "art draws", "Drawing comics": "comics", "Painting murals": "murals",
        },
        {
            "Street art": "murals", "Illustration": "draws", "Art history": "gallery",
            "Graphic design": "designs studio", "Color theory": "color", "Modern art": "art",
        },
    ),
    (
        {
            "Photography": "frames photos", "Film photography": "film",
            "Photo editing": "edits", "Photo walks": "snaps", "Darkroom printing": "darkroom",
            "Taking portraits": "portraits",
        },
        {
            "Vintage cameras": "cameras", "Photojournalism": "photos", "Portraits": "faces",
            "Landscapes": "views", "Camera gear": "lenses", "Street photography": "streetphoto",
        },
    ),
    (
        {
            "Guitar": "guitar riffs", "Piano": "keys piano", "Singing": "sings vocals",
            "Drumming": "drums beats", "Songwriting": "songs lyrics",
            "Playing violin": "violin",
        },
        {
            "Jazz": "jazz", "Live music": "gigs music", "Folk music": "folk",
            "Rock music": "rocks", "Classical music": "classical", "Blues": "blues",
        },
    ),
    (
        {
            "Music production": "beats", "DJing": "dj mixes", "Making beats": "beats",
            "Mixing music": "mixes", "Collecting records": "vinyl", "Playing synths": "synth",
        },
        {
            "Vinyl records": "vinyl", "Electronic music": "electro", "Hip-hop": "hiphop",
            "Soul music": "soul", "Sound design": "sound", "Music festivals": "gigs",
        },
    ),
    (
        {
            "Running": "runs miles", "Cycling": "rides bikes", "Climbing": "climbs",
            "Weight training": "lifts", "Yoga": "yoga", "Pilates": "pilates",
        },
        {
            "Track and field": "track", "Sports nutrition": "fitness",
            "Endurance sports": "miles", "Mobility training": "mobility",
            "Exercise science": "fitness", "Marathons": "races",
        },
    ),
    (
        {
            "Tennis": "tennis", "Playing soccer": "soccer", "Playing softball": "softball",
            "Playing volleyball": "volley", "Pickup basketball": "hoops",
            "Pickleball": "pickleball",
        },
        {
            "Baseball": "baseball", "Basketball": "hoops", "Sports history": "sports",
            "College sports": "sports", "Soccer leagues": "soccer",
            "Sports statistics": "stats",
        },
    ),
    (
        {
            "Reading": "reads books", "Book clubs": "books reads", "Library visits": "books",
            "Reading comics": "comics", "Collecting books": "books", "Audiobooks": "reads",
        },
        {
            "Fantasy": "fantasy", "Mystery novels": "mysteries", "Science fiction": "scifi",
            "Historical fiction": "fiction", "Memoirs": "stories", "Graphic novels": "comics",
        },
    ),
    (
        {
            "Journaling": "notes journal", "Creative writing": "writes", "Blogging": "blogs",
            "Writing poetry": "poems", "Writing letters": "letters", "Screenwriting": "scripts",
        },
        {
            "Poetry": "writes poems", "Short stories": "stories", "Storytelling": "stories",
            "Creative nonfiction": "essays", "Folklore": "tales", "Literary magazines": "lit",
        },
    ),
    (
        {
            "Gaming": "plays games", "Chess": "chess", "Board games": "dice games",
            "Card games": "cards", "Tabletop RPGs": "dice", "Playing Go": "goplayer",
        },
        {
            "Indie games": "indie games", "Game design": "gamedev",
            "Strategy games": "strategy", "Retro games": "retro", "Esports": "esports",
            "Game lore": "lore",
        },
    ),
    (
        {
            "Crosswords": "crosswords", "Sudoku": "sudoku", "Jigsaw puzzles": "jigsaw",
            "Trivia nights": "trivia", "Escape rooms": "escape", "Solving riddles": "riddles",
        },
        {
            "Puzzles": "puzzles", "Wordplay": "words", "Logic games": "logic",
            "Optical illusions": "optics", "Math puzzles": "math", "Brain teasers": "riddles",
        },
    ),
    (
        {
            "Tinkering": "makes tinkers", "Coding": "codes dev", "Building PCs": "builds tech",
            "3D printing": "prints", "Radio building": "radio", "Building robots": "robots",
        },
        {
            "Robotics": "robots", "Electronics": "tech circuits", "Open source": "opensource",
            "Computer hardware": "tech", "Radio": "radio", "Maker fairs": "makes",
        },
    ),
    (
        {
            "Traveling": "travels roams", "Museum visits": "museums", "Walking tours": "walks",
            "Language study": "languages", "Road trips": "roadtrips", "Train travel": "trains",
        },
        {
            "Ancient history": "history", "Geography": "maps", "Archaeology": "relics",
            "Local history": "history", "World cultures": "world", "Travel guides": "travel",
        },
    ),
    (
        {
            "Film clubs": "films cinema", "Video editing": "edits video",
            "Animation": "animates", "Making short films": "films", "Watching movies": "movies",
            "Movie marathons": "cinema",
        },
        {
            "Documentaries": "docs", "Classic films": "cinema movies", "Movie scores": "scores",
            "World cinema": "films", "Film festivals": "cinema", "Cinematography": "frames",
        },
    ),
    (
        {
            "Acting": "acts stage", "Community theater": "stage", "Dance classes": "dances",
            "Improv": "improv", "Salsa dancing": "salsa", "Stand-up comedy": "comedy",
        },
        {
            "Theater": "stage theater", "Musicals": "musicals", "Comedy": "comedy",
            "Ballet": "ballet", "Stage design": "stage", "Live shows": "shows",
        },
    ),
    (
        {
            "Pottery": "clay pottery", "Metalworking": "metal", "Jewelry making": "beads",
            "Glass painting": "glass", "Leatherwork": "leather", "Candle making": "candles",
        },
        {
            "Ceramics": "clay ceramics", "Sculpture": "sculpture",
            "Handmade jewelry": "jewelry", "Craft fairs": "crafts", "Decorative arts": "art",
            "Studio crafts": "studio",
        },
    ),
    (
        {
            "Calligraphy": "ink", "Scrapbooking": "scraps", "Bookbinding": "binds",
            "Origami": "folds", "Card making": "cards", "Paper cutting": "paper",
        },
        {
            "Typography": "type", "Stationery": "paper", "Fountain pens": "pens",
            "Paper art": "paper", "Hand lettering": "letters", "Book design": "books",
        },
    ),
    (
        {
            "Stargazing": "stars", "Telescope making": "scopes", "Meteor watching": "meteors",
            "Rocket modeling": "rockets", "Astrophotography": "astrophoto",
            "Eclipse chasing": "eclipse",
        },
        {
            "Astronomy": "astro stars", "Spaceflight": "space orbit", "Planets": "planets",
            "Cosmology": "cosmos", "Night skies": "stars", "Space history": "space",
        },
    ),
    (
        {
            "Dog training": "dogs", "Pet fostering": "paws", "Aquarium keeping": "fish",
            "Dog walking": "walks", "Horse riding": "rides", "Pet photography": "pets",
        },
        {
            "Animal behavior": "animals", "Animal rescue": "rescue", "Dog breeds": "dogs",
            "Pet care": "pets", "Animal welfare": "paws", "Veterinary science": "vet",
        },
    ),
    (
        {
            "Car restoration": "cars", "Bike repair": "bikes", "Motorcycling": "moto",
            "Karting": "karting", "Car detailing": "autos", "Track days": "track",
        },
        {
            "Classic cars": "cars", "Motorsports": "racing", "Engine design": "motors",
            "Electric vehicles": "ev", "Motorcycles": "moto", "Custom bikes": "bikes",
        },
    ),
    (
        {
            "Volunteering": "helps", "Mentoring": "mentor", "Litter cleanups": "cleanup",
            "Tree planting": "trees", "Food bank shifts": "helps", "Tutoring": "tutor",
        },
        {
            "Local events": "local", "Community gardens": "gardens", "Public parks": "parks",
            "Youth programs": "youth", "Mutual aid": "helps", "Local charities": "local",
        },
    ),
    (
        {
            "Genealogy": "roots", "Antiquing": "antiques", "Coin collecting": "coins",
            "Stamp collecting": "stamps", "Thrifting": "thrift", "Flea markets": "finds",
        },
        {
            "Family history": "roots", "Vintage finds": "vintage", "Old maps": "maps",
            "Local archives": "archives", "Antiques": "antiques", "Historic homes": "history",
        },
    ),
    (
        {
            "Model building": "builds models", "Model trains": "trains",
            "Miniature painting": "minis", "Building dioramas": "minis",
            "Plane spotting": "planes", "Flying drones": "drones",
        },
        {
            "Aviation": "flight", "Railways": "rail", "Mechanical design": "design",
            "Transport history": "transit", "Miniatures": "minis", "Model kits": "models",
        },
    ),
    (
        {
            "Podcasting": "podcasts", "Recording audio": "audio", "Voice acting": "voice",
            "Field recording": "sounds", "Listening to radio": "radio",
            "Audio editing": "edits",
        },
        {
            "Podcasts": "pods", "Public radio": "radio", "Oral history": "voices",
            "Audio dramas": "audio", "Sound recording": "sound", "Broadcasting": "radio",
        },
    ),
    (
        {
            "Archery": "archery", "Disc golf": "discs", "Golf": "golf", "Bowling": "bowls",
            "Playing pool": "pool", "Darts": "darts",
        },
        {
            "Precision sports": "aim", "Sports gear": "gear", "Local leagues": "leagues",
            "Pro tournaments": "sports", "Sports psychology": "focus",
            "Tournament play": "games",
        },
    ),
    (
        {
            "Skiing": "skis", "Snowboarding": "snow", "Ice skating": "skates",
            "Snowshoeing": "snow", "Playing hockey": "hockey", "Curling": "curling",
        },
        {
            "Winter sports": "winter", "Alpine resorts": "alpine", "Ice hockey": "hockey",
            "Figure skating": "skates", "Winter Olympics": "winter", "Snow conditions": "snow",
        },
    ),
    (
        {
            "Meal prepping": "meals", "Meditation": "zen", "Tai chi": "flow",
            "Fitness walking": "steps", "Stretching": "stretch", "Aqua aerobics": "aqua",
        },
        {
            "Nutrition": "greens", "Mindfulness": "calm", "Healthy aging": "health",
            "Sleep science": "sleep", "Human anatomy": "anatomy", "Stress relief": "relax",
        },
    ),
    (
        {
            "Budget planning": "budget", "Couponing": "deals", "Fantasy sports": "stats",
            "Investing": "stocks", "Data visualization": "charts", "Tracking expenses": "savings",
        },
        {
            "Personal finance": "savings", "Economics": "econ", "Stock markets": "markets",
            "Statistics": "stats", "Consumer trends": "trends", "Small business": "biz",
        },
    ),
    (
        {
            "Debating": "debate", "Public speaking": "talks", "Language exchange": "lingo",
            "Sign language": "signs", "Story hours": "stories", "Science fairs": "science",
        },
        {
            "Education": "learning", "Linguistics": "words", "Public policy": "civic",
            "Child development": "kids", "Psychology": "mind", "Science outreach": "science",
        },
    ),
    (
        {
            "Home decorating": "decor", "Party planning": "parties", "Fashion blogging": "style",
            "Makeup artistry": "makeup", "Hosting dinners": "dinners", "Nail art": "nails",
        },
        {
            "Personal style": "style", "Beauty trends": "beauty", "Color palettes": "color",
            "Event design": "events", "Home decor": "decor", "Table settings": "tables",
        },
    ),
)

THEMES = tuple((tuple(hobbies), tuple(interests)) for hobbies, interests in _GROUPS)
HANDLE_WORDS = {label.casefold(): words for group in _GROUPS
                for choices in group for label, words in choices.items()}
