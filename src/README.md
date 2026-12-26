# Build PersonaForge

[Signed release and verification](https://github.com/vvilla-01/PersonaForge/releases/tag/v1.3.8)

Build and test as a regular user from the directory containing the Makefile.

```sh
sudo dnf install rpm-build redhat-rpm-config gcc make libselinux-devel libseccomp-devel checkpolicy policycoreutils desktop-file-utils python3-pykeepass python3-gobject python3-cairo gtk4 libadwaita
top="$PWD/rpmbuild"
mkdir -p "$top/SOURCES"
tar --transform='s,^,personaforge-1.3.8/,' -czf "$top/SOURCES/personaforge-1.3.8.tar.gz" README.md Makefile launcher.c plasma.c packaging personaforge resources selinux tests -C "$(test -f LICENSE && echo . || echo ..)" LICENSE
rpmbuild --define "_topdir $top" -bb packaging/personaforge.spec
```

`make check` runs the generator, encrypted storage, clipboard, desktop-entry and syscall checks. If KeePassXC is installed it also verifies the exported fields with keepassxc-cli. With python3-setools installed, `python3 selinux/verify.py` checks the linked policy after installation. These checks complement live testing on an enforcing desktop.

With Weston installed, run the additional privacy tests on a temporary private Wayland display from the source directory.

```sh
python3 -I -B tests/gui_lifetime.py
```

## Check SELinux confinement

The desktop shortcut starts a small settings reader in `personaforge_theme_t`. It can read user configuration and passes a light or dark preference to the main program. The main program runs in `personaforge_t` and cannot open those files. Both executables check their own domain, global enforcement and per-domain enforcement before processing data. Directly launching `/usr/bin/personaforge` skips the preference reader.

Keep the verified `selinux/personaforge.te` next to `selinux/verify.py`. After installation, run the following as your normal desktop user.

```sh
getenforce
ls -Z /usr/libexec/personaforge-plasma /usr/bin/personaforge
python3 -I -B selinux/verify.py
ps -C personaforge -o label,pid,comm
```

Expect `Enforcing`, executable types `personaforge_theme_exec_t` and `personaforge_exec_t`, and an open window running under `personaforge_t`. The script compares the linked policy on disk with the release's grants and transitions, including the named data directory and private shared memory. It rejects permissive domains, added attributes and conditional grants. Live enforcement and file labels are separate checks. Keep SELinux enabled and investigate mismatches before using the app.

## Profile data

The application combines individual name components from local lists. The birthplace and year guide name selection. Current residence, pronouns and occupation do not determine origin. All 50 states and the District of Columbia use local birth data. The original 21 international locations have local surname pools. Other towns use broader regional or national names, including proxy age cohorts where local records are unavailable. The generator keeps the existing country mix and selects from the full list for that country on four out of five international draws. Weights and age cutoffs are design choices for fiction. Names may coincide with real people.

- **United States.** [Social Security Administration](https://www.ssa.gov/oact/babynames/background.html) state aggregates, grouped into five birth periods from 1960 through 2005. See `tests/build_us_names.py` for the pinned archive and build steps. Family and middle names are curated.
- **Canada.** Contains information licensed under the [Open Government Licence – Ontario](https://www.ontario.ca/page/open-government-licence-ontario). Toronto uses provincial birth decades. British Columbia and Alberta supplement these with provincial samples. The earliest Alberta sample covers 1980–84. Retraite Québec, [Banque de prénoms](https://www.donneesquebec.ca/recherche/dataset/banque-de-prenoms-filles), [CC BY](https://www.donneesquebec.ca/licence/#cc-by), grouped by decade with spelling adjustments. Pre-1980 Québec given names are curated.
- **France and Spain.** [INSEE](https://www.insee.fr/fr/statistiques/8595130) department tables for Rhône and Loire-Atlantique. [INE](https://www.ine.es/daco/daco42/nombyapel/nombres_por_fecha.xlsx) given names by decade for Seville province, including compound names. Accents restored where available.
- **United Kingdom and Australia.** Historical ONS and National Records of Scotland lists. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). [NSW Registry of Births, Deaths & Marriages](https://data.nsw.gov.au/data/dataset/popular-baby-names-from-1952), Popular Baby Names, CC BY, adapted into two age groups. Victoria supplements the regional proxy with a small 2000 sample.
- **Mexico and Colombia.** Regional surnames from Forebears state and department tables. Given names draw on local studies, civil registry examples and curated pairs. They are broad age groups.
- **Brazil.** [IBGE](https://censo2022.ibge.gov.br/nomes/) census aggregates for São Paulo and Minas Gerais. National cohort rankings and state counts refer to different census years.
- **Philippines.** National given-name patterns with a maternal family name as the middle component. Local surname selections from [Todd Cabrera Lucero, The Filipino Genealogy Project](https://www.filipinogenealogy.com/p/top-50-surnames-database.html) cover Cebu City and nearby Metro Manila municipalities.

The `personaforge/names_*.py` modules include source links for the individual regions and notes on curation. The reference material retains its applicable terms. The code is released under the Unlicense.

The [career catalog](personaforge/careers.py) includes 231 professions and 285 education descriptions, with 460 possible combinations. Typical training paths draw on [U.S. Bureau of Labor Statistics guidance](https://www.bls.gov/emp/tables/education-and-training-by-occupation.htm). The minimum ages are estimates for fictional profiles that allow time for study and work experience. They do not establish licensing requirements. The generator chooses a profession available at the person’s age, then an eligible education path. For example, a school psychologist can hold a specialist degree at 26 or a Ph.D. at 30. The title Dr. requires a matching doctorate and profession.

Each profile draws two or three hobbies and two or three interests from [38 themes](personaforge/pastimes.py) with 228 choices in each list. One pair relates to the profession, such as bookbinding and book design for a librarian. The other choices come from different themes, and at least two interests relate to the selected hobbies. Each label also has short words that can appear in username suggestions. PersonaForge cannot verify credentials or username availability.

New and refreshed usernames can also draw directly from the selected profession. Each profession has three short words, such as `baker`, `bakes` and `dough` for a baker. These can appear alongside a name or initials, with or without a number. Only exact catalog matches supply job words. A missing or unfamiliar title is never copied into the username. Refresh the suggestion to omit a job clue.

A username can also include a word from the profile’s [education level or field of study](personaforge/studies.py). For example, a master’s degree in computer science can suggest `masters` or `compsci`. The app uses the exact education label, independently of the profession. All 285 labels supply a level or training word. The 277 that specify a subject also supply field words. Missing or unfamiliar education labels are skipped. A username may reveal education details, so refresh it before saving if you want to omit them.

## Username suggestions

Some suggestions [combine details](personaforge/phrases.py). For example, a reader interested in science fiction could get `mia.readsscifi`. A teacher who hikes might get `thehiking_teacher`. Other patterns pair an activity with a city, credit a creator by name or join two interests with initials. The generator also keeps simpler names and unrelated aliases in rotation. It never checks a website for availability.

A combination can reveal several details at once, including both birthplace and residence. Refresh the draft username if you prefer a different suggestion. Updates leave saved usernames unchanged.

## Postal codes

Each new profile chooses a postal code for its U.S. residence and a local code or area for its birthplace. If both locations are the same city and state, they share one ZIP. The two values appear with the locations in the window, identity copy and KeePass notes. Saved and exported entries also have separate postal fields. Older records keep their previous details. The app does not infer a location from a username.

Usernames can include the selected prefix before a name or the family suffix after it, with or without a number. Other occasional suggestions use the profile’s gender, compact pronouns, state or region of residence or birth, birth country, birth month or month and day (MMDD). A region or country hint limits postal and telephone codes to the corresponding location. The generator never uses the service label, password, current age or complete birth date. Editing a title, suffix or pronouns leaves the current username intact. Refresh the draft username to draw again with the updated choices. Review it before sharing if you want to keep those details private.

A username can include the selected full postal code or a geographic telephone prefix. A place tag limits those choices to the named place. An ambiguous tag suppresses both options. Refreshing a username keeps the profile's postal values, including leading zeros. Hyphens in Brazilian CEPs are omitted in usernames. The birthplace keeps the uppercase Canadian or UK postcode with its usual space in the profile, clipboard copy and KeePass fields. A username can end in that code without spaces. Each letter can be uppercase or lowercase, as in `m5V2t6` or `wC1h9Aa`. Only codes matched to the selected birthplace are eligible. Older partial areas are excluded. A full postcode may identify a small area or building. Refresh the username to remove that clue. The generator can also choose unrelated digits or a birth year. Passwords are generated independently. All lookups run offline.

### Coverage and sources

- **United States.** The [offline table](personaforge/us_locations.tsv) covers 45,973 distinct locality and state combinations, 29,197 ZIPs and 363 geographic telephone area codes. The 90,309 locality and ZIP pairs include incorporated places, Census-designated places, governmental towns and townships, New York City boroughs and postal communities in all 50 states and D.C. A locality name can refer to multiple communities in the same state. ZIP-specific calling codes distinguish them where the data permits. The table leaves out territories, PO-box-only and unique codes, and places without a supported residential ZIP. It is a snapshot, so recent changes and local names can be missing.
- **How locations are chosen.** Each row stores a state, a location, a selection weight and one or more ZIPs with their area codes. The weight sums Census population estimates over supported ZIPs, taking the larger count when multiple layers overlap within a pair. The minimum weight is 500, including postal locations without a separate population figure. Larger places therefore appear more often while small towns remain selectable. Overlapping geographic layers and the weight floor mean these are fictional sampling weights. They do not reproduce the population distribution. Each listed ZIP in the chosen place has an equal chance.
- **ZIP sources.** We combined the [2025 Census Gazetteer](https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.2025.html), [Geocorr 2022](https://mcdc.missouri.edu/applications/geocorr2022.html) inhabited place and county subdivision overlaps, [HUD–USPS ZIP and county data](https://www.huduser.gov/portal/datasets/usps_crosswalk.html) from June 2026, [USPS delivery classes](https://postalpro.usps.com/ZIP_Locale_Detail) from October 2026 and [Census occupancy and group quarters tables](https://www.census.gov/programs-surveys/acs/data/summary-file.html). Newer ZIPs can lack a Census area. Postal and municipal boundaries differ. A ZIP can serve several localities and have a different preferred mailing city.
- **Telephone sources.** The starting points are Census ZIP and place geography and [UCLA's 2015 area boundaries](https://github.com/1ec5/nanp-boundaries). We checked [NANPA geographic assignments and overlays](https://www.nanpa.com/reports/npa-reports) and [in-service exchange records](https://www.nanpa.com/reports/co-code-reports/cocodes_assign) on December 25, 2026. A shared overlay does not make its other coverage areas interchangeable. Aggregate area codes from the [2025–26 NCES school directory](https://nces.ed.gov/ccd/psu_rev.asp) and [2024 IMLS library survey](https://www.imls.gov/research-evaluation/surveys/public-libraries-survey-pls) helped resolve differences. Some boundary cases use local evidence, including [Carteret County](https://eccog.org/about-ecc/ecc-local-governments/carteret/), [Sacramento](https://www.cityofsacramento.gov/police/your-sacpd/about/police-facilities/evidence-and-property-facility) and [New York](https://www.nyc.gov/site/probation/about/contact-probation.page). The app includes no subscriber numbers. Telephone service areas can cross ZIP boundaries, so these are geographic suggestions and cannot verify address-level service.

#### International birthplaces

The [nine country tables](personaforge/birthplaces) cover 128,207 locality and region combinations. They include municipalities, villages, suburbs and postal communities. Names shared within one region can represent more than one settlement. Coverage varies and can omit new or uncertain places. Each postal value links to a specific place and its geographic calling prefixes. In Canada and the UK, the unit tables group codes by locality, common prefix and phone choices. They store only listed two-character endings. A draw samples the complete codes for that locality uniformly. The older tables remain available to label saved areas. The app carries no subscriber numbers or street addresses.

| Country | Localities | Full postal matches | Partial area matches | Distinct phone prefixes |
| --- | ---: | ---: | ---: | ---: |
| Australia | 17,128 | 17,676 | 0 | 4 |
| Brazil | 5,571 | 74,097 | 69 | 67 |
| Canada | 7,297 | 941,742 | 0 | 55 |
| Colombia | 1,122 | 3,681 | 0 | 7 |
| France | 34,116 | 35,353 | 0 | 10 |
| Mexico | 4,931 | 35,236 | 0 | 401 |
| Philippines | 1,634 | 1,854 | 0 | 37 |
| Spain | 31,244 | 36,584 | 0 | 58 |
| United Kingdom | 25,164 | 1,579,181 | 0 | 597 |

A match counts one locality paired with one postal value. The same code can serve several towns. New Canadian and UK profiles always show complete codes. Previously saved partial values keep the label “area”. The full-code lookup omits 155 UK locality names from version 1.3.0 where the evidence did not support a complete match, including 143 in Northern Ireland. Telephone prefixes reflect geographic assignments, including historic ones. Telephone exchanges, postal areas and municipal boundaries can overlap. These data cannot verify service or delivery at a particular address.

We selected, grouped and standardized data from [GeoNames](https://download.geonames.org/export/zip/) for Australia, Canada, Colombia, Mexico, the Philippines, Spain and Northern Ireland under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The December 2026 snapshot also uses the following sources.

- **Australia.** We checked delivery categories against [Australian Postcodes](https://github.com/matthewproctor/australianpostcodes) and [Australia Post](https://auspost.com.au/postcode/0800). Sydney includes [NSW Electoral Commission council data](https://elections.nsw.gov.au/elections/find-my-electorate/councils/sydney). Melbourne includes postcodes extracted from [City of Melbourne](https://data.melbourne.vic.gov.au/explore/dataset/postcodes/) under CC BY 4.0. Geographic prefixes follow the [numbering plan, Schedule 1](https://www.legislation.gov.au/F2025L00409/asmade/2025-03-24/text/original/pdf). Checks for border exceptions used aggregate prefixes from [NSW](https://data.nsw.gov.au/data/en/dataset/nsw-education-nsw-public-schools-master-dataset/resource/3e6d5f6a-055c-440d-a690-fc0537c31095) and [Victoria](https://discover.data.vic.gov.au/dataset/school-locations-2025) school directories.
- **Brazil.** Municipal identifiers in [Anatel](https://informacoes.anatel.gov.br/paineis/areas-tarifarias/codigos-nacionais) give the DDD. Full CEPs come from aggregated [INEP 2024 school census](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-escolar) geography and [Boa Esperança do Norte](https://www.boaesperancadonorte.mt.gov.br/pages/ceps). São Paulo and Belo Horizonte also retain [Correios](https://www.correios.com.br/enviar/precisa-de-ajuda/tudo-sobre-cep) sectors.
- **Canada.** We matched [full GeoNames postal codes](https://download.geonames.org/export/zip/CA_full.csv.zip) by community, province or territory and [forward sortation area](https://www.canadapost-postescanada.ca/cpc/en/support/articles/addressing-guidelines/postal-codes.page). The 894,703 distinct codes include municipal aliases for [Toronto](https://www.toronto.ca/city-government/accountability-operations-customer-service/access-city-information-or-records/city-of-toronto-archives/whats-in-the-archives/research-by-topic/resources-on-former-municipalities/) and [Montréal](https://montreal.ca/en/boroughs). We excluded seven mainly institutional or commercial areas. Some rural communities share codes. We checked [exchange areas](https://cnac.ca/data/ExchangeAreaListing.csv), [in-service prefixes](https://cnac.ca/data/COCodeStatus_ALL.zip) and NANPA assignments. Unresolved localities can use province-wide overlays or UCLA geographic estimates in Ontario and Quebec.
- **Colombia.** Municipal postal values use the department's fixed-line prefix under the [CRC numbering plan](https://www.crcom.gov.co/sites/default/files/normatividad/00007674.pdf).
- **France.** The [government API](https://geo.api.gouv.fr/communes) and [La Poste](https://www.data.gouv.fr/datasets/base-officielle-des-codes-postaux) supply commune and postal data under Licence Ouverte 2.0. Traditional metropolitan fixed-line prefixes are regional clues only. [Arcep](https://www.arcep.fr/mes-demarches-et-services/consommateurs/fiches-pratiques/fin-du-decoupage-geographique-des-numeros-fixes-les-nouvelles-regles-en-vigueur.html) lifted the mainland geographic restriction in 2023.
- **Mexico.** We matched [2019 IFT locality assignments](https://github.com/jeokrohn/mxnumplan/blob/5130238da5d9090c3f2fadc355aa8518bb30eea0/pnn_Publico_13_05_2019.zip) to blocks in the [December 2026 public numbering plan](https://sns.ift.org.mx/sns-frontend/planes-numeracion/descarga-publica.xhtml). The newer plan uses zones. Local NIR geography is historical. We omitted ambiguous matches without sufficient local evidence.
- **Philippines.** We checked postal codes against [PHLPost](https://phlpost.gov.ph/zip-code-locator/) and municipal spellings against [PSGC listings](https://psgc.gitlab.io/api/cities-municipalities/). Geographic prefixes use [Bangko Sentral ng Pilipinas, pages iii–iv](https://www.bsp.gov.ph/Lists/Download%20Section/Attachments/105/exporters.pdf), with local exceptions such as [Obando](https://www.lgrcbulacan.region3.dilg.gov.ph/about-us/partners-and-stakeholders/local-government-units/obando).
- **Spain.** Localities use traditional provincial telephone prefixes from the [national numbering guide, Annex I](https://avance.digital.gob.es/es-ES/Servicios/Numeracion/Documents/Guia_Numeracion.pdf). The table excludes special provincial capital codes ending in 070, 071 and 080.
- **Great Britain.** For England, Wales and Scotland, we matched [OS Open Names](https://www.ordnancesurvey.co.uk/products/os-open-names) populated-place identifiers to 1,530,191 live small-user postcodes in the same nation from the [November 2026 ONS Postcode Directory](https://www.arcgis.com/home/item.html?id=c30935856807445cb57da840abf54b29). We excluded large-user postcodes and 109 units with conflicting phone evidence. Places use the associated settlement name, which can differ from the preferred mailing town.
- **Northern Ireland.** We matched 48,990 complete BT codes from [GeoNames GB](https://download.geonames.org/export/zip/GB_full.csv.zip) to postal towns and districts. A smaller locality can replace its post town where the same code and locality were also observed in [Food Standards Agency open data](https://ratings.food.gov.uk/open-data). No business names, ratings or addresses are included. Northern Ireland uses the [028 geographic prefix](https://www.ofcom.org.uk/phones-and-broadband/phone-numbers/telephone-area-codes-tool). These records lack the small-user filter used in Great Britain.
- **UK telephone prefixes.** We checked [Ofcom dialling codes](https://www.ofcom.org.uk/phones-and-broadband/phone-numbers/telephone-area-codes-tool), [allocations](https://www.ofcom.org.uk/phones-and-broadband/phone-numbers/numbering-data) and aggregate prefix evidence from [Department for Education](https://www.arcgis.com/home/item.html?id=4dbf29eb5ee0418c874782669aecf38d), [Scottish Government](https://www.gov.scot/publications/school-contact-details/) and [DataMapWales](https://datamap.gov.wales/layers/geonode%3Amaintained_schools_wg).

[GeoNames postal data](https://download.geonames.org/export/zip/readme.txt) adapted under CC BY 4.0. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), including Food Standards Agency data. Department for Education © Crown copyright 2015. Contains Ordnance Survey data © Crown copyright and database rights 2015. Contains Royal Mail data © Royal Mail copyright and database right 2015. Contains National Statistics data © Crown copyright and database right 2015.

Source: Office for National Statistics licensed under the Open Government Licence v.3.0. Contains OS data © Crown copyright and database right 2026. Contains Royal Mail data © Royal Mail copyright and database right 2026. Contains National Statistics data © Crown copyright and database right 2026.
