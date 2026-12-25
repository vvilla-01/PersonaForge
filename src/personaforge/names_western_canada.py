"""Provincial name samples keyed by Canadian birth city. No runtime lookups."""

# Forebears' aggregate surname tables for Ontario, British Columbia and Alberta.
# Include common names and some ranking higher provincially than nationally.
# These province-wide observations add local variety to each city's pool.
# https://forebears.io/canada/ontario/surnames
# https://forebears.io/canada/british-columbia/surnames
# https://forebears.io/canada/alberta/surnames
REGIONAL_FAMILIES = {
    "Toronto": (
        "Anderson Brown Campbell Chan Johnson Johnston Jones Khan Lee Li MacDonald "
        "Martin Miller Moore Patel Reid Robinson Scott Singh Smith Stewart Taylor "
        "Thompson Walker White Williams Wilson Wong Wright Young"
    ),
    "Vancouver": (
        "Anderson Bell Brown Campbell Chan Chen Clark Davis Evans Gill Hall Jackson "
        "Johnson Jones Kim Lam Lee Leung Li Liu MacDonald Miller Mitchell Nelson Roberts "
        "Robertson Smith Taylor Wang Watson Williams Wilson Wong Wood Wu Zhang"
    ),
    "Calgary": (
        "Anderson Brown Campbell Clark Clarke Davis Fraser Friesen Graham Jackson "
        "Johnson Johnston Jones King Lee MacDonald Martin McDonald Miller Mitchell "
        "Nelson Peters Robinson Schmidt Scott Smith Stewart Taylor Thomas Thompson "
        "Walker Watson White Williams Wilson Wright"
    ),
}

# Women before 1985, women from 1985, men before 1985, men from 1985.
# Illustrative high-frequency choices from selected years. The oldest Alberta
# sample only covers 1980–84, so it is a proxy for the wider earlier cohort.
REGIONAL_FIRSTS = {
    # BC Ministry of Health, Baby's Most Chosen Names in British Columbia.
    # Sample years 1965, 1975, 1979, 1980 and every five years from 1985–2005.
    # https://connect.health.gov.bc.ca/baby-names/year
    "Vancouver": (
        (
            "Amanda Andrea Angela Barbara Brenda Christina Christine Crystal Deborah "
            "Donna Erin Heather Jennifer Jessica Karen Linda Lisa Melissa Michelle "
            "Nicole Patricia Sandra Sarah Shannon Susan Tanya Wendy"
        ),
        (
            "Alexandra Amanda Ashley Ava Brittany Courtney Danielle Ella Emily Emma Erin "
            "Grace Hannah Isabella Jennifer Jessica Laura Lauren Madison Megan Melissa "
            "Nicole Olivia Samantha Sarah Stephanie Taylor"
        ),
        (
            "Allan Andrew Brian Christopher Daniel David Ian James Jason Jeffrey John "
            "Joseph Kevin Mark Matthew Michael Paul Richard Robert Ryan Scott Sean Shawn "
            "Stephen Steven William"
        ),
        (
            "Alexander Andrew Anthony Benjamin Bradley Brandon Christopher Daniel David "
            "Dylan Ethan Jacob James Jeffrey Jordan Joseph Joshua Justin Kevin Kyle Liam "
            "Matthew Michael Nathan Nicholas Noah Robert Ryan Tyler"
        ),
    ),
    # Service Alberta, Frequency and Ranking of Baby Names by Year and Gender.
    # https://open.alberta.ca/opendata/frequency-and-ranking-of-baby-names-by-year-and-gender
    # Checked 1980–84 via the Alberta Baby Name Explorer's yearly series for
    # candidate names. The sample is selective and has no frequency weights.
    # https://babynames.ranek.org/about.html
    # https://babynames.ranek.org/Jennifer.html
    # Later samples use provincial registration tables for both sexes in
    # 1990, 1995 and 2000, e.g.
    # https://www.servicealberta.ca/pdf/vs/1990_Girls.pdf
    # https://www.servicealberta.ca/pdf/vs/2000_Boys.pdf
    "Calgary": (
        (
            "Amanda Amy Andrea Angela Ashley Christina Christine Crystal Danielle Erin "
            "Heather Jennifer Jessica Kelly Kimberly Laura Lindsay Lisa Megan Melissa "
            "Michelle Nicole Rebecca Sarah Shannon Stephanie Tanya"
        ),
        (
            "Alexandra Alyssa Amanda Amy Ashley Brittany Chelsea Courtney Danielle Emily "
            "Hannah Jennifer Jessica Kayla Lauren Madison Megan Melissa Michelle Nicole "
            "Rachel Rebecca Samantha Sarah Stephanie Sydney Taylor"
        ),
        (
            "Adam Andrew Bradley Brian Christopher Daniel David James Jason Jeffrey "
            "Justin Kevin Kyle Mark Matthew Michael Patrick Robert Ryan Scott Sean Shane "
            "Shawn Stephen Steven Travis Tyler"
        ),
        (
            "Adam Alexander Andrew Austin Benjamin Brandon Christopher Cody Daniel David "
            "Dylan Eric Jacob James Jesse Jordan Joshua Justin Kevin Kyle Matthew "
            "Michael Nathan Nicholas Ryan Tyler Zachary"
        ),
    ),
}
