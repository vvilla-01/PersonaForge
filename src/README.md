# Build PersonaForge

[Signed release and verification](https://github.com/vvilla-01/PersonaForge/releases/tag/v1.2.0)

Build and test as a regular user from the directory containing the Makefile.

```sh
sudo dnf install rpm-build redhat-rpm-config gcc make libselinux-devel libseccomp-devel checkpolicy policycoreutils desktop-file-utils python3-pykeepass python3-gobject python3-cairo gtk4 libadwaita
top="$PWD/rpmbuild"
mkdir -p "$top/SOURCES"
tar --transform='s,^,personaforge-1.2.0/,' -czf "$top/SOURCES/personaforge-1.2.0.tar.gz" README.md Makefile launcher.c plasma.c packaging personaforge resources selinux tests -C "$(test -f LICENSE && echo . || echo ..)" LICENSE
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

The application combines individual name components from local lists. The birthplace and year guide name selection. Current residence, pronouns and occupation do not determine origin. All 50 states and the District of Columbia use local birth data, and each of the 21 international locations has its own regional surname choices. A birthplace can refer to a province, metropolitan area or department in the underlying tables. Weights and age cutoffs are design choices for fiction. Names may coincide with real people.

- **United States.** [Social Security Administration](https://www.ssa.gov/oact/babynames/background.html) state aggregates, grouped into five birth periods from 1960 through 2005. See `tests/build_us_names.py` for the pinned archive and build steps. Family and middle names are curated.
- **Canada.** Contains information licensed under the [Open Government Licence – Ontario](https://www.ontario.ca/page/open-government-licence-ontario). Toronto uses provincial birth decades. British Columbia and Alberta supplement these with provincial samples. The earliest Alberta sample covers 1980–84. Retraite Québec, [Banque de prénoms](https://www.donneesquebec.ca/recherche/dataset/banque-de-prenoms-filles), [CC BY](https://www.donneesquebec.ca/licence/#cc-by), grouped by decade with spelling adjustments. Pre-1980 Québec given names are curated.
- **France and Spain.** [INSEE](https://www.insee.fr/fr/statistiques/8595130) department tables for Rhône and Loire-Atlantique. [INE](https://www.ine.es/daco/daco42/nombyapel/nombres_por_fecha.xlsx) given names by decade for Seville province, including compound names. Accents restored where available.
- **United Kingdom and Australia.** Historical ONS and National Records of Scotland lists. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). [NSW Registry of Births, Deaths & Marriages](https://data.nsw.gov.au/data/dataset/popular-baby-names-from-1952), Popular Baby Names, CC BY, adapted into two age groups. Victoria supplements the regional proxy with a small 2000 sample.
- **Mexico and Colombia.** Regional surnames from Forebears state and department tables. Given names draw on local studies, civil registry examples and curated pairs. They are broad age groups.
- **Brazil.** [IBGE](https://censo2022.ibge.gov.br/nomes/) census aggregates for São Paulo and Minas Gerais. National cohort rankings and state counts refer to different census years.
- **Philippines.** National given-name patterns with a maternal family name as the middle component. Local surname selections from [Todd Cabrera Lucero, The Filipino Genealogy Project](https://www.filipinogenealogy.com/p/top-50-surnames-database.html) cover Cebu City and nearby Metro Manila municipalities.

The `personaforge/names_*.py` modules include source links for the individual regions and notes on curation. The reference material retains its applicable terms. The code is released under the Unlicense.

Career and education combinations draw on [BLS training assignments](https://www.bls.gov/emp/tables/education-and-training-by-occupation.htm). Some hobbies are chosen to relate to the profession. The program generates fictional combinations. It cannot verify credentials or the availability of usernames.

## Postal codes

Each new profile chooses a postal code for its U.S. residence and a local code or area for its birthplace. If both locations are the same city and state, they share one ZIP. The two values appear with the locations in the window, identity copy and KeePass notes. Saved and exported entries also have separate postal fields. Older records keep their previous details. The app does not infer a location from a username.

Some suggestions end in a three-digit area code or a five-digit ZIP from the fictional U.S. residence or birthplace. If the suggestion includes a location tag, any ZIP or area code must match that location. Area codes are looked up using the city, state and selected ZIP. If a location tag is ambiguous, neither geographic suffix is used. Refreshing a username keeps the profile's codes, including leading zeros. Passwords are generated independently. No location services, street addresses or network requests are involved.

### Coverage and sources

- **United States.** The [offline table](personaforge/us_locations.tsv) covers 45,973 distinct locality and state combinations, 29,197 ZIPs and 363 geographic telephone area codes. The 90,309 locality and ZIP pairs include incorporated places, Census-designated places, governmental towns and townships, New York City boroughs and postal communities in all 50 states and D.C. A locality name can refer to multiple communities in the same state. ZIP-specific calling codes distinguish them where the data permits. The table leaves out territories, PO-box-only and unique codes, and places without a supported residential ZIP. It is a snapshot, so recent changes and local names can be missing.
- **How locations are chosen.** Each row stores a state, a location, a selection weight and one or more ZIPs with their area codes. The weight sums Census population estimates over supported ZIPs, taking the larger count when multiple layers overlap within a pair. The minimum weight is 500, including postal locations without a separate population figure. Larger places therefore appear more often while small towns remain selectable. Overlapping geographic layers and the weight floor mean these are fictional sampling weights. They do not reproduce the population distribution. Each listed ZIP in the chosen place has an equal chance.
- **ZIP sources.** We combined the [2025 Census Gazetteer](https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.2025.html), [Geocorr 2022](https://mcdc.missouri.edu/applications/geocorr2022.html) inhabited place and county subdivision overlaps, [HUD–USPS ZIP and county data](https://www.huduser.gov/portal/datasets/usps_crosswalk.html) from June 2026, [USPS delivery classes](https://postalpro.usps.com/ZIP_Locale_Detail) from October 2026 and [Census occupancy and group quarters tables](https://www.census.gov/programs-surveys/acs/data/summary-file.html). Newer ZIPs can lack a Census area. Postal and municipal boundaries differ. A ZIP can serve several localities and have a different preferred mailing city.
- **Telephone sources.** The starting points are Census ZIP and place geography and [UCLA's 2015 area boundaries](https://github.com/1ec5/nanp-boundaries). We checked [NANPA geographic assignments and overlays](https://www.nanpa.com/reports/npa-reports) and [in-service exchange records](https://www.nanpa.com/reports/co-code-reports/cocodes_assign) on December 25, 2026. A shared overlay does not make its other coverage areas interchangeable. Aggregate area codes from the [2025–26 NCES school directory](https://nces.ed.gov/ccd/psu_rev.asp) and [2024 IMLS library survey](https://www.imls.gov/research-evaluation/surveys/public-libraries-survey-pls) helped resolve differences. Some boundary cases use local evidence, including [Carteret County](https://eccog.org/about-ecc/ecc-local-governments/carteret/), [Sacramento](https://www.cityofsacramento.gov/police/your-sacpd/about/police-facilities/evidence-and-property-facility) and [New York](https://www.nyc.gov/site/probation/about/contact-probation.page). The app includes no subscriber numbers. Telephone service areas can cross ZIP boundaries, so these are geographic suggestions and cannot verify address-level service.
- **International birthplaces.** Thirteen cities use full postal codes. In Canada, the United Kingdom and Brazil, eight cities use forward sortation areas, postcode sectors or CEP sectors. These appear with the label “area”. Neither a code nor an area establishes a deliverable address. The [international table](personaforge/postal_abroad.py) gives sources and geographic limits.
- **Data credits.** Postal values for Canada, Colombia, Mexico and Spain were selected and deduplicated from [GeoNames](https://download.geonames.org/export/zip/). Melbourne values were extracted from [City of Melbourne, Postcodes](https://data.melbourne.vic.gov.au/explore/dataset/postcodes/). Both are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Sydney uses [NSW Electoral Commission council data](https://elections.nsw.gov.au/elections/find-my-electorate/councils/sydney). French commune codes come from [La Poste, Base officielle des codes postaux](https://www.data.gouv.fr/datasets/base-officielle-des-codes-postaux), Licence Ouverte 2.0. Brazilian sectors use [Correios](https://www.correios.com.br/enviar/precisa-de-ajuda/tudo-sobre-cep). Philippine ZIPs use [PHLPost](https://phlpost.gov.ph/zip-code-locator/) and local references.
- **UK postcode sectors.** Aggregated from the [November 2026 ONS Postcode Directory](https://www.arcgis.com/home/item.html?id=bc14339a136b40c99684a9f9e19c019c). Source: Office for National Statistics licensed under the [Open Government Licence v.3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Contains OS data © Crown copyright and database right 2026. Contains Royal Mail data © Royal Mail copyright and database right 2026.
