"""Regional vocabulary for fictional names, drawn from aggregate tables.

Each tuple holds women's then men's given names (before 1985 and from 1985
through 2005 for each), women's and men's middle names, then family names.
The British middle names are curated from familiar given names.
"""

# Given names are selections from historical top 100 lists, regrouped by age.
# Office for National Statistics and National Records of Scotland
# Contains public sector information licensed under the Open Government Licence v3.0.
# https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
POOLS = {
    # England and Wales, ONS registration snapshots for 1964/74/84 and 1994/2004.
    # Family names from the Guild of One-Name Studies' 1991–2000 register summary,
    # which also covers Wales and the Isle of Man. No frequency weights.
    # https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/livebirths/datasets/babynamesenglandandwalestop100babynameshistoricaldata
    # https://one-name.org/modern-british-surnames/statistics/top-surnames/england-wales/top-500-names/
    "England": (
        ("Alison Amanda Angela Caroline Catherine Claire Clare Dawn Deborah Donna Elizabeth "
         "Emma Fiona Helen Jacqueline Jane Jennifer Joanne Julie Karen Katherine Laura Lisa "
         "Louise Lucy Maria Melanie Michelle Nicola Rachel Rebecca Ruth Sally Samantha Sarah "
         "Sharon Susan Suzanne Tracey Tracy Victoria"),
        ("Abigail Alice Amber Amelia Amy Anna Bethany Charlotte Chloe Eleanor Elizabeth Ella "
         "Ellie Emily Emma Francesca Freya Gemma Georgia Georgina Grace Hannah Harriet Holly "
         "Imogen Jasmine Jessica Katie Laura Lauren Leah Lucy Megan Molly Natasha Niamh "
         "Nicole Olivia Paige Phoebe Rachel Rebecca Sarah Shannon Sophie Zoe"),
        ("Adam Adrian Alan Andrew Anthony Carl Christopher Colin Craig Daniel Darren David "
         "Dean Gareth Gary Graham Ian James Jason John Jonathan Keith Kevin Lee Mark Martin "
         "Matthew Michael Mohammed Neil Nicholas Nigel Patrick Paul Peter Philip Richard "
         "Robert Simon Stephen Steven Stuart Thomas Timothy Wayne William"),
        ("Aaron Adam Alexander Alfie Ben Benjamin Bradley Callum Charlie Christopher Connor "
         "Daniel David Edward George Harry Harvey Jack Jacob Jake James Jamie Joseph Joshua "
         "Kieran Kyle Lewis Liam Luke Matthew Michael Mohammed Muhammad Nathan Oliver Rhys "
         "Robert Ryan Sam Samuel Thomas Toby William"),
        ("Alice Ann Anne Caroline Catherine Charlotte Claire Clare Elizabeth Emily Frances "
         "Grace Hannah Helen Jane Kate Laura Louise Lucy Margaret Maria Marie Mary May "
         "Rachel Rebecca Rose Ruth Sarah Victoria Zoe"),
        ("Alan Alexander Andrew Anthony Arthur Benjamin Charles Christopher Daniel David "
         "Edward Francis George Harry Henry Jack James John Joseph Mark Matthew Michael Paul "
         "Peter Philip Richard Robert Stephen Thomas William"),
        ("Adams Ali Allen Anderson Bailey Baker Barnes Bell Bennett Brown Carter Chapman "
         "Clark Clarke Collins Cook Cooper Cox Davies Davis Dixon Edwards Ellis Evans Foster "
         "Gray Green Griffiths Hall Harris Harrison Harvey Hill Holmes Hughes Hunt Hussain "
         "Jackson James Johnson Jones Kelly Khan King Knight Lee Lewis Marshall Martin Mason "
         "Miller Mills Mitchell Moore Morgan Morris Murphy Palmer Parker Patel Phillips "
         "Powell Price Richards Richardson Roberts Robinson Rogers Scott Shaw Simpson Singh "
         "Smith Taylor Thomas Thompson Turner Walker Ward Watson Webb White Wilkinson "
         "Williams Wilson Wood Wright Young"),
    ),
    # National Records of Scotland. The first-name series starts in 1974,
    # so 1974–84 also approximates earlier births. Family names use 1975–2005.
    # https://www.nrscotland.gov.uk/publications/babies-first-names-2024/
    # https://www.nrscotland.gov.uk/publications/most-common-surnames-2024/
    "Scotland": (
        ("Aileen Alison Amanda Angela Caroline Catherine Catriona Claire Deborah Donna "
         "Elaine Elizabeth Emma Fiona Gillian Heather Jacqueline Jennifer Joanne Julie Karen "
         "Kelly Kirsteen Kirsty Laura Lesley Lisa Lorna Lorraine Louise Lynn Lynne Lynsey "
         "Margaret Mhairi Michelle Morag Nicola Pamela Sarah Sharon Shona Susan Tracy "
         "Victoria"),
        ("Aimee Amy Caitlin Catriona Chloe Claire Danielle Eilidh Emily Emma Erin Gemma "
         "Hannah Heather Holly Iona Isla Jade Jennifer Katie Kayleigh Kirsten Kirsty Laura "
         "Lauren Lisa Louise Lucy Megan Melissa Mhairi Natalie Natasha Niamh Nicola Nicole "
         "Rachael Rachel Rebecca Robyn Samantha Sarah Shannon Sophie Stephanie Zoe"),
        ("Alan Alasdair Alexander Alistair Allan Andrew Angus Barry Brian Christopher Colin "
         "Craig Darren David Derek Donald Douglas Duncan Fraser Gary Gavin Gordon Graeme "
         "Graham Iain Ian James John Kenneth Kevin Malcolm Mark Martin Michael Neil Paul "
         "Peter Richard Robert Ross Scott Stephen Steven Stuart Thomas William"),
        ("Adam Aidan Alasdair Alexander Andrew Angus Blair Callum Calum Cameron Christopher "
         "Connor Craig Daniel Darren David Douglas Euan Ewan Finlay Fraser Grant Gregor Jack "
         "James Jamie John Jordan Kieran Kyle Lee Lewis Liam Mark Matthew Michael Paul "
         "Robert Rory Ross Ryan Scott Sean Stephen Steven Stuart Thomas William"),
        ("Alison Ann Anne Catherine Catriona Christina Claire Elizabeth Ellen Fiona Frances "
         "Gillian Grace Heather Helen Jane Jean Jennifer Kirsty Laura Louise Lynne Margaret "
         "Marie Mary May Patricia Rose Ruth Sarah Shona"),
        ("Alan Alexander Alistair Andrew Angus Charles David Donald Douglas Duncan Fraser "
         "George Gordon Graham Grant Hugh Iain Ian James John Kenneth Malcolm Michael Neil "
         "Paul Robert Ross Scott Stewart Thomas William"),
        ("Allan Anderson Bell Black Boyle Brown Bruce Burns Cameron Campbell Clark Craig "
         "Crawford Cunningham Davidson Dickson Docherty Douglas Duncan Ferguson Fleming "
         "Fraser Gibson Gordon Graham Grant Gray Hamilton Henderson Hughes Hunter Johnston "
         "Johnstone Jones Kelly Kennedy Kerr MacDonald MacKay MacKenzie MacLeod Marshall "
         "Martin McDonald McGregor McIntosh McKay McKenzie McLean McMillan Millar Miller "
         "Milne Mitchell Morrison Muir Munro Murphy Murray Paterson Reid Ritchie Robertson "
         "Ross Russell Scott Shaw Simpson Sinclair Smith Stevenson Stewart Sutherland Taylor "
         "Thomson Walker Wallace Watson Watt White Williamson Wilson Wood Wright Young"),
    ),
    # NSW Registry of Births, Deaths & Marriages, Popular Baby Names (CC BY).
    # New South Wales is a regional proxy for Australia. Registry first names
    # cover 1960–2005. Middle names draw on the separate 2024 NSW list.
    # Family names are a selection informed by Forebears' Australian aggregates.
    # https://data.nsw.gov.au/data/dataset/popular-baby-names-from-1952
    # https://www.nsw.gov.au/family-and-relationships/births/popular-baby-names
    # https://forebears.io/australia/surnames
    "Australia": (
        ("Alison Amanda Angela Belinda Bronwyn Catherine Christine Deborah Donna Elizabeth "
         "Fiona Jacqueline Jane Janelle Jennifer Joanne Jodie Julie Karen Katherine Kathryn "
         "Kelly Kerrie Kim Kylie Leanne Linda Lisa Louise Lynette Maree Maria Melissa "
         "Michelle Narelle Natalie Nicole Rebecca Robyn Sandra Sarah Sharon Susan Tanya "
         "Tracey"),
        ("Alexandra Amy Ashleigh Ashley Bianca Brooke Caitlin Chloe Courtney Danielle Ebony "
         "Elizabeth Emily Emma Erin Georgia Grace Hannah Hayley Holly Isabella Jade Jasmine "
         "Jessica Kate Laura Lauren Lucy Madeline Melissa Monique Natalie Natasha Nicole "
         "Olivia Rachel Rebecca Samantha Sarah Sophie Stephanie Tahlia Tayla Zoe"),
        ("Adam Andrew Anthony Benjamin Bradley Brett Christopher Craig Daniel Darren David "
         "Dean Geoffrey Glenn Grant Gregory Ian James Jason John Mark Matthew Michael "
         "Nicholas Paul Peter Phillip Richard Robert Rodney Scott Shane Simon Stephen Steven "
         "Stuart Timothy Trevor Troy Warren Wayne William"),
        ("Aaron Adam Alexander Andrew Angus Anthony Beau Benjamin Blake Bradley Brendan "
         "Cameron Christopher Cooper Daniel David Dylan Hayden Jack Jackson Jacob Jake James "
         "Jarrod Jason Joel John Jordan Joseph Joshua Lachlan Liam Luke Matthew Michael "
         "Mitchell Nathan Nicholas Patrick Peter Ryan Samuel Thomas Timothy William"),
        ("Ann Anne Catherine Christine Claire Elizabeth Frances Grace Helen Jade Jane Jean "
         "Jennifer Josephine Joy June Kate Kathleen Kay Lee Leigh Louise Maree Margaret "
         "Marie Mary May Michelle Nicole Rose Ruth Therese"),
        ("Alan Andrew Anthony Benjamin Charles Christopher Daniel David Edward Francis "
         "Geoffrey George Gregory James John Joseph Kenneth Lee Mark Matthew Michael Patrick "
         "Paul Peter Philip Ray Robert Scott Stephen Thomas Wayne William"),
        ("Allen Anderson Bailey Baker Bell Bennett Brown Cameron Campbell Chan Chen Clark "
         "Clarke Collins Cook Cooper Davis Edwards Evans Green Hall Harris Hill Hughes "
         "Jackson Johnson Johnston Jones Kelly Kennedy King Lee Lewis Li Martin McDonald "
         "Miller Mills Mitchell Moore Morgan Murphy Murray Nguyen O'Brien O'Connor O'Neill "
         "Parker Patel Phillips Price Reid Richardson Roberts Robinson Rogers Ryan Scott "
         "Singh Smith Stewart Sullivan Taylor Thomas Thompson Tran Turner Walker Walsh Wang "
         "Ward Watson Webb White Williams Wilson Wong Wood Wright Young"),
    ),
}


# City and metropolitan surname selections from Forebears' aggregate tables.
# These describe local populations across ages. They do not measure surnames
# at birth or an individual's ancestry. The intended use is a regional mix.
REGIONAL_FAMILIES = {
    # https://forebears.io/england/greater-london/surnames
    "London": (
        "Ahmed Ali Brown Clarke Davies Edwards Evans Green Harris Hussain Johnson Jones "
        "Khan King Lee Lewis Martin Patel Roberts Shah Singh Smith Taylor Thomas Thompson "
        "White Williams Wilson Wright"
    ),
    # https://forebears.io/scotland/glasgow-city
    "Glasgow": (
        "Anderson Boyle Brown Cameron Campbell Clark Docherty Ferguson Graham Hamilton "
        "Johnston Kelly Kerr MacDonald Martin McDonald McLean Miller Morrison Murphy Murray "
        "Paterson Reid Robertson Ross Scott Smith Stewart Taylor Thomson Watson Wilson Young"
    ),
    # https://forebears.io/australia/new-south-wales/greater-metropolitan-sydney
    "Sydney": (
        "Brown Chan Chen Johnson Jones Kim Lee Li Nguyen Singh Smith Taylor Tran Wang "
        "Williams Wilson Wong Zhang"
    ),
    # https://forebears.io/australia/victoria/greater-melbourne
    "Melbourne": (
        "Anderson Brown Harris Johnson Jones King Lee Martin Nguyen Ryan Singh Smith "
        "Taylor Thomas Thompson Tran Walker Wang White Williams Wilson Young"
    ),
}


# Same cohort order as POOLS. Empty cells and absent cities use the base pool.
# Glasgow uses the national first names because the available council table
# describes births after 2005.
REGIONAL_FIRSTS = {
    # Office for National Statistics, Table 4, London region. Names appearing
    # in the regional top ten for 1999, 2001, 2003 or 2005.
    # https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/livebirths/datasets/babynamesenglandandwalesbabynamesstatisticsgirls
    # https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/livebirths/datasets/babynamesenglandandwalesbabynamesstatisticsboys
    "London": (
        "",
        ("Charlotte Chloe Ella Ellie Emily Grace Hannah Isabella Jessica Lauren Lucy Megan "
         "Mia Olivia Rebecca Ruby Sophie"),
        "",
        "Alexander Alfie Daniel George Harry Jack James Joseph Joshua Mohammed Oliver Samuel Thomas",
    ),
    # NSW Registry of Births, Deaths & Marriages, Popular Baby Names (CC BY).
    # Statewide top 24 by summed published counts for 1960–84 and 1985–2005.
    # The source contains only the top 100 names per year and sex.
    # https://data.nsw.gov.au/data/dataset/popular-baby-names-from-1952
    "Sydney": (
        ("Amanda Angela Belinda Catherine Deborah Donna Elizabeth Jennifer Joanne Julie "
         "Karen Kim Kylie Leanne Linda Lisa Melissa Michelle Nicole Rebecca Sarah Sharon "
         "Susan Tracey"),
        ("Alexandra Amanda Amy Ashleigh Chloe Elizabeth Emily Emma Georgia Hannah Jessica "
         "Kate Laura Lauren Melissa Natalie Nicole Olivia Rachel Rebecca Samantha Sarah "
         "Sophie Stephanie"),
        ("Adam Andrew Anthony Benjamin Brett Christopher Craig Daniel Darren David Gregory "
         "James Jason John Mark Matthew Michael Paul Peter Robert Scott Stephen Steven Timothy"),
        ("Adam Alexander Andrew Benjamin Christopher Daniel David Dylan Jack Jacob Jake "
         "James Joshua Lachlan Luke Matthew Michael Mitchell Nathan Nicholas Ryan Samuel "
         "Thomas William"),
    ),
    # Registry of Births, Deaths and Marriages Victoria, statewide top five
    # for 2000. One year supplies a small supplement for the younger cohort.
    # https://vgls.sdp.sirsidynix.net.au/client/search/asset/1161674#page=6
    "Melbourne": (
        "",
        "Emily Georgia Jessica Olivia Sarah",
        "",
        "Jack James Joshua Lachlan Thomas",
    ),
}
