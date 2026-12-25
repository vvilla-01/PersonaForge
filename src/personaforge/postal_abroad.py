"""Postal codes and coarser postal areas for supported foreign birthplaces.

Offline snapshot checked 2026-12-25. City and postal boundaries can overlap.
The entries describe general locations and cannot verify delivery.
"""

# Postal data credits are separate from the software licence. The GeoNames
# CA, MX, CO and ES extracts contain selected, deduplicated postal codes.
# GeoNames (https://www.geonames.org/), Creative Commons Attribution 4.0.
# https://download.geonames.org/export/zip/
# https://creativecommons.org/licenses/by/4.0/


def _sectors(groups: str) -> tuple[str, ...]:
    """Each district lists the individually observed sector digits after /."""
    sectors = []
    for group in groups.split():
        district, digits = group.split("/")
        sectors.extend(f"{district} {digit}" for digit in digits)
    return tuple(sectors)


_AREAS = {
    # GeoNames CA forward sortation areas selected by city and component
    # neighbourhood. Includes shared postal areas, excludes nearby towns.
    # https://www.canadapost-postescanada.ca/cpc/en/support/articles/addressing-guidelines/postal-codes.page
    ("Toronto", "Ontario", "Canada"): tuple(
        "M1B M1C M1E M1G M1H M1J M1K M1L M1M M1N M1P M1R M1S M1T M1V M1W M1X M2H M2J M2K "
        "M2L M2M M2N M2P M2R M3A M3B M3C M3H M3J M3K M3L M3M M3N M4A M4B M4C M4E M4G M4H "
        "M4J M4K M4L M4M M4N M4P M4R M4S M4T M4V M4W M4X M4Y M5A M5B M5C M5E M5G M5H M5J "
        "M5K M5L M5M M5N M5P M5R M5S M5T M5V M5X M6A M6B M6C M6E M6G M6H M6J M6K M6L M6M "
        "M6N M6P M6R M6S M8V M8W M8X M8Y M8Z M9A M9B M9C M9L M9M M9N M9P M9R M9V M9W"
        .split()
    ),
    ("Vancouver", "British Columbia", "Canada"): tuple(
        "V5K V5L V5M V5N V5P V5R V5S V5T V5V V5W V5X V5Y V5Z V6A V6B V6C V6E V6G V6H V6J "
        "V6K V6L V6M V6N V6P V6R V6S V6T V6Z"
        .split()
    ),
    ("Calgary", "Alberta", "Canada"): tuple(
        "T1Y T2A T2B T2C T2E T2G T2H T2J T2K T2L T2M T2N T2P T2R T2S T2T T2V T2W T2X T2Y "
        "T2Z T3A T3B T3C T3E T3G T3H T3J T3K T3L T3M T3N T3P T3R T3S"
        .split()
    ),
    ("Montréal", "Quebec", "Canada"): tuple(
        "H1A H1C H1E H1G H1H H1J H1K H1L H1M H1N H1P H1R H1S H1T H1V H1W H1X H1Y H1Z H2A "
        "H2B H2C H2E H2G H2H H2J H2K H2L H2M H2N H2P H2R H2S H2T H2V H2W H2X H2Y H2Z H3A "
        "H3B H3C H3E H3G H3H H3J H3K H3L H3M H3N H3S H3T H3V H3W H4A H4B H4C H4E H4G H4H "
        "H4J H4K H4L H4M H4N H4R H4S H4T H8N H8P H8R H8S H8T H8Y H8Z H9C H9E H9H"
        .split()
    ),
    # ONS Postcode Directory, November 2026. Aggregate counts by postcode
    # sector for Greater London (E12000007) and Glasgow City (S12000049).
    # Retain sectors with at least ten active small-user postcodes in the
    # area. No individual postcode units or address records are included.
    # https://www.arcgis.com/home/item.html?id=bc14339a136b40c99684a9f9e19c019c
    # https://www.ons.gov.uk/methodology/geography/licences
    # Source: Office for National Statistics licensed under the Open Government Licence v.3.0
    # https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
    # Contains OS data © Crown copyright and database right 2026
    # Contains Royal Mail data © Royal Mail copyright and database right 2026
    ("London", "England", "United Kingdom"): _sectors(
        "BR1/123459 BR2/06789 BR3/13456 BR4/09 BR5/1234 BR6/06789 BR7/56 CR0/0123456789 "
        "CR2/06789 CR3/0 CR4/1234 CR5/123 CR7/678 CR8/12345 DA1/34 DA14/456 DA15/789 "
        "DA16/123 DA17/56 DA18/4 DA5/123 DA6/78 DA7/4569 DA8/123 E1/012345678 E10/567 "
        "E11/1234 E12/56 E13/089 E14/023456789 E15/1234 E16/1234 E17/3456789 E18/12 E1W/123 "
        "E2/06789 E20/13 E22/3 E3/2345 E4/6789 E5/089 E6/12356 E7/089 E8/1234 E9/567 "
        "EC1A/2479 EC1M/3456 EC1N/278 EC1R/01345 EC1V/01234789 EC1Y/08 EC2A/1234 "
        "EC2M/123457 EC2N/12 EC2R/678 EC2V/5678 EC2Y/589 EC3A/578 EC3M/157 EC3N/124 "
        "EC3R/5678 EC3V/039 EC4A/1234 EC4M/79 EC4N/67 EC4R/0 EC4V/3456 EC4Y/01789 EN1/1234 "
        "EN2/06789 EN3/4567 EN4/089 EN5/12345 EN8/8 HA0/1234 HA1/1234 HA2/06789 HA3/056789 "
        "HA4/06789 HA5/12345 HA6/123 HA7/1234 HA8/056789 HA9/06789 IG1/12349 IG11/0789 "
        "IG2/67 IG3/89 IG4/5 IG5/0 IG6/123 IG7/46 IG8/0789 IG9/56 KT1/12349 KT2/567 "
        "KT3/3456 KT4/78 KT5/89 KT6/4567 KT8/9 KT9/12 N1/0123456789 N10/123 N11/123 "
        "N12/0789 N13/456 N14/4567 N15/3456 N16/056789 N17/06789 N18/123 N19/345 N1C/4 "
        "N2/089 N20/089 N21/123 N22/5678 N3/123 N4/1234 N5/12 N6/456 N7/06789 N8/0789 "
        "N9/0789 NW1/0123456789 NW10/0123456789 NW11/06789 NW2/12345678 NW3/1234567 "
        "NW4/1234 NW5/1234 NW6/1234567 NW7/1234 NW8/06789 NW9/0456789 RM1/1234 RM10/789 "
        "RM11/123 RM12/456 RM13/789 RM14/123 RM2/56 RM3/0789 RM4/1 RM5/23 RM6/456 RM7/0789 "
        "RM8/123 RM9/456 SE1/0123456789 SE10/089 SE11/456 SE12/089 SE13/567 SE14/56 "
        "SE15/123456 SE16/234567 SE17/123 SE18/1234567 SE19/123 SE2/09 SE20/78 SE21/78 "
        "SE22/089 SE23/123 SE24/09 SE25/456 SE26/456 SE27/09 SE28/08 SE3/0789 SE4/12 "
        "SE5/05789 SE6/12349 SE7/78 SE8/345 SE9/123456 SM1/12349 SM2/567 SM3/89 SM4/4569 "
        "SM5/1234 SM6/0789 SM7/1 SW10/09 SW11/12345678 SW12/089 SW13/089 SW14/78 "
        "SW15/123456 SW16/123456 SW17/06789 SW18/123459 SW19/12345678 SW1A/12 SW1E/56 "
        "SW1H/09 SW1P/1234 SW1V/1234 SW1W/089 SW1X/0789 SW1Y/456 SW2/12345 SW20/089 "
        "SW3/123456 SW4/06789 SW5/09 SW6/1234567 SW7/12345 SW8/12345 SW9/06789 TN14/7 "
        "TN16/23 TW1/12349 TW10/567 TW11/089 TW12/123 TW13/4567 TW14/089 TW2/567 TW3/12349 "
        "TW4/567 TW5/09 TW6/123 TW7/4567 TW8/089 TW9/1234 UB1/123 UB10/089 UB11/1 UB2/45 "
        "UB3/12345 UB4/089 UB5/456 UB6/0789 UB7/0789 UB8/123 UB9/6 W10/456 W11/1234 "
        "W12/0789 W13/089 W14/089 W1B/12345 W1C/12 W1D/1234567 W1F/0789 W1G/06789 "
        "W1H/124567 W1J/056789 W1K/1234567 W1S/1234 W1T/1234567 W1U/12345678 W1W/5678 "
        "W2/123456 W3/06789 W4/12345 W5/123459 W6/06789 W7/123 W8/45679 W9/123 WC1A/12 "
        "WC1B/345 WC1E/67 WC1H/089 WC1N/123 WC1R/45 WC1V/67 WC1X/089 WC2A/123 WC2B/456 "
        "WC2E/789 WC2H/0789 WC2N/456 WC2R/013"
    ),
    ("Glasgow", "Scotland", "United Kingdom"): _sectors(
        "G1/12345 G11/567 G12/089 G13/1234 G14/09 G15/678 G2/123456789 G20/06789 G21/1234 "
        "G22/567 G23/5 G3/678 G31/12345 G32/06789 G33/123456 G34/09 G4/09 G40/1234 "
        "G41/12345 G42/0789 G43/12 G44/345 G45/09 G46/78 G5/089 G51/1234 G52/1234 G53/567 "
        "G61/1 G69/678 G71/7 G76/9"
    ),
    # Correios, 2026 collection and reverse-logistics coverage. Selected
    # three-digit postal sectors in the published ranges. Finer service
    # ranges can contain unassigned codes, so omit the rest of each CEP.
    # https://www.correios.com.br/enviar/precisa-de-ajuda/tudo-sobre-cep
    # https://www2.correios.com.br/encomendas/servicosOnline/logisticaReversa/abrangencia/dsp/listaAreaAbrangenciaPDF.cfm
    # https://drive.prefeitura.sp.gov.br/cidade/secretarias/upload/saude/arquivos/sinasc/ManualEnderecoResid_07_09.pdf
    ("São Paulo", "São Paulo", "Brazil"): tuple(
        "010 011 012 013 014 015 020 021 022 023 024 025 026 027 028 029 030 031 032 033 "
        "034 035 036 037 038 039 040 041 042 043 044 045 046 047 048 049 050 051 052 053 "
        "054 055 056 057 058 059 080 081 082 083 084"
        .split()
    ),
    ("Belo Horizonte", "Minas Gerais", "Brazil"): tuple(
        "301 302 303 304 305 306 307 308 310 311 312 313 314 315 316 317 318 319"
        .split()
    ),
}

_CODES = {
    # Municipal coverage including partial overlaps. NSW Electoral Commission,
    # City of Sydney Council, June 2026. City of Melbourne, Postcodes, 2022
    # (CC BY 4.0, postcode values extracted from mccid_int).
    # https://elections.nsw.gov.au/elections/find-my-electorate/councils/sydney
    # https://data.melbourne.vic.gov.au/explore/dataset/postcodes/
    ("Sydney", "New South Wales", "Australia"): tuple(
        "2000 2001 2006 2007 2008 2009 2010 2011 2015 2016 2017 2018 2021 2037 2038 2042 "
        "2043 2044 2050"
        .split()
    ),
    ("Melbourne", "Victoria", "Australia"): tuple(
        "3000 3002 3003 3004 3005 3006 3008 3010 3031 3032 3050 3051 3052 3053 3054 3141 "
        "3207"
        .split()
    ),
    # GeoNames MX, distinct municipal codes. State/municipality IDs
    # 14/039, 21/114, 19/039 and 02/004 respectively.
    ("Guadalajara", "Jalisco", "Mexico"): tuple(
        "44009 44100 44110 44130 44140 44150 44158 44160 44170 44180 44190 44200 44210 "
        "44214 44215 44216 44217 44218 44219 44220 44227 44230 44240 44246 44247 44249 "
        "44250 44257 44258 44259 44260 44265 44266 44267 44268 44270 44280 44290 44298 "
        "44299 44300 44306 44307 44320 44329 44330 44340 44350 44360 44370 44380 44390 "
        "44395 44398 44399 44400 44410 44419 44420 44430 44438 44440 44450 44460 44467 "
        "44469 44470 44490 44493 44500 44509 44510 44520 44530 44535 44538 44540 44549 "
        "44550 44559 44560 44580 44600 44610 44619 44620 44630 44635 44638 44639 44647 "
        "44648 44650 44656 44657 44658 44659 44660 44665 44667 44668 44670 44678 44679 "
        "44680 44689 44690 44700 44710 44716 44719 44720 44723 44724 44725 44726 44727 "
        "44729 44730 44737 44739 44740 44748 44750 44755 44757 44760 44765 44766 44768 "
        "44769 44770 44780 44790 44799 44800 44810 44815 44817 44818 44820 44824 44825 "
        "44827 44828 44829 44840 44860 44870 44879 44890 44895 44896 44897 44898 44899 "
        "44900 44910 44918 44919 44920 44929 44930 44940 44948 44949 44950 44956 44959 "
        "44960 44966 44967 44969 44970 44977 44978 44980 44984 44985 44986 44987 44989 "
        "44990"
        .split()
    ),
    ("Puebla", "Puebla", "Mexico"): tuple(
        "72000 72007 72008 72009 72010 72013 72014 72015 72016 72017 72019 72020 72023 "
        "72029 72030 72040 72044 72045 72050 72060 72062 72070 72072 72080 72089 72090 "
        "72094 72100 72103 72104 72105 72106 72108 72110 72114 72115 72116 72120 72124 "
        "72127 72130 72135 72140 72150 72154 72160 72161 72170 72176 72180 72189 72190 "
        "72193 72194 72195 72196 72197 72200 72210 72219 72220 72223 72225 72227 72228 "
        "72229 72230 72240 72243 72250 72260 72266 72267 72270 72280 72290 72300 72303 "
        "72304 72307 72308 72309 72310 72314 72320 72330 72340 72350 72359 72360 72363 "
        "72365 72370 72373 72377 72379 72380 72390 72400 72403 72410 72420 72423 72424 "
        "72425 72430 72440 72450 72453 72454 72456 72459 72460 72464 72468 72470 72474 "
        "72477 72478 72480 72482 72483 72484 72490 72492 72494 72495 72496 72497 72498 "
        "72499 72500 72501 72503 72504 72505 72508 72510 72520 72523 72530 72532 72533 "
        "72534 72538 72539 72540 72543 72550 72560 72564 72565 72567 72570 72573 72574 "
        "72575 72580 72582 72583 72587 72589 72590 72592 72593 72594 72595 72596 72597 "
        "72599 72900 72943 72960 72967 72968 72970 72971 72973 72975 72977 72978"
        .split()
    ),
    ("Monterrey", "Nuevo León", "Mexico"): tuple(
        "64000 64004 64006 64007 64009 64010 64018 64019 64020 64030 64040 64049 64050 "
        "64060 64070 64100 64102 64103 64104 64105 64106 64107 64108 64109 64110 64116 "
        "64117 64118 64119 64120 64130 64140 64145 64148 64150 64157 64158 64159 64160 "
        "64165 64166 64167 64168 64170 64178 64180 64186 64190 64200 64204 64205 64206 "
        "64208 64209 64210 64215 64217 64218 64219 64220 64225 64226 64227 64228 64229 "
        "64230 64233 64234 64235 64236 64237 64238 64240 64244 64245 64246 64247 64248 "
        "64249 64250 64258 64259 64260 64264 64265 64266 64268 64269 64270 64280 64290 "
        "64299 64300 64310 64320 64330 64339 64340 64344 64345 64346 64347 64348 64349 "
        "64350 64360 64365 64366 64367 64368 64369 64370 64380 64390 64400 64410 64420 "
        "64429 64430 64440 64442 64450 64460 64470 64480 64488 64489 64490 64500 64508 "
        "64510 64517 64520 64530 64536 64540 64549 64550 64560 64568 64570 64571 64580 "
        "64590 64600 64610 64618 64619 64620 64623 64630 64632 64633 64634 64635 64636 "
        "64637 64638 64639 64640 64649 64650 64659 64660 64700 64710 64715 64718 64720 "
        "64723 64730 64740 64750 64753 64754 64760 64764 64765 64769 64770 64780 64783 "
        "64788 64790 64798 64800 64810 64820 64830 64833 64834 64836 64840 64844 64845 "
        "64846 64849 64850 64858 64859 64860 64865 64878 64880 64890 64893 64897 64898 "
        "64899 64900 64909 64910 64920 64925 64926 64930 64940 64949 64950 64960 64968 "
        "64969 64970 64978 64979 64980 64983 64984 64985 64986 64987 64988 64989 64990 "
        "64996 64997"
        .split()
    ),
    ("Tijuana", "Baja California", "Mexico"): tuple(
        "22000 22010 22014 22015 22020 22024 22025 22030 22034 22035 22040 22044 22045 "
        "22046 22050 22054 22055 22056 22100 22104 22105 22106 22110 22114 22115 22116 "
        "22117 22120 22123 22124 22125 22126 22127 22160 22163 22164 22165 22170 22180 "
        "22183 22185 22186 22190 22194 22195 22196 22200 22203 22204 22205 22206 22207 "
        "22210 22214 22215 22216 22217 22220 22223 22224 22225 22226 22230 22234 22235 "
        "22236 22237 22244 22245 22246 22250 22253 22254 22255 22260 22263 22330 22333 "
        "22334 22335 22400 22404 22405 22406 22410 22414 22415 22416 22420 22424 22425 "
        "22426 22427 22430 22434 22435 22436 22439 22440 22444 22446 22450 22454 22455 "
        "22456 22457 22460 22464 22465 22470 22473 22474 22476 22500 22504 22505 22506 "
        "22510 22515 22516 22517 22520 22523 22524 22525 22526 22530 22534 22535 22536 "
        "22537 22540 22544 22545 22550 22555 22557 22560 22563 22564 22565 22566 22567 "
        "22600 22604 22605 22606 22607 22610 22614 22615 22616 22620 22624 22625 22626 "
        "22630 22634 22635 22636 22637 22640 22643 22644 22645 22646 22647 22650 22654 "
        "22660 22663 22664 22665 22666 22667 22720"
        .split()
    ),
    # GeoNames CO, urban and rural municipality codes. Cross-checked
    # against Servicios Postales Nacionales, Códigos Postales Nacionales.
    # https://www.datos.gov.co/d/ixig-z8b5
    ("Medellín", "Antioquia", "Colombia"): tuple(
        "050001 050002 050003 050004 050005 050006 050007 050010 050011 050012 050013 "
        "050014 050015 050016 050017 050018 050020 050021 050022 050023 050024 050025 "
        "050026 050027 050028 050029 050030 050031 050032 050033 050034 050035 050036 "
        "050037 050040 050041 050042 050043 050044 050047 050048"
        .split()
    ),
    ("Cali", "Valle del Cauca", "Colombia"): tuple(
        "760001 760002 760003 760004 760006 760007 760008 760009 760010 760011 760012 "
        "760013 760014 760015 760016 760020 760021 760022 760023 760024 760025 760026 "
        "760030 760031 760032 760033 760034 760035 760036 760040 760041 760042 760043 "
        "760044 760045 760046 760050"
        .split()
    ),
    # GeoNames ES, Sevilla locality in municipality 41091 only.
    ("Seville", "Andalusia", "Spain"): tuple(
        "41001 41002 41003 41004 41005 41006 41007 41008 41009 41010 41011 41012 41013 "
        "41014 41015 41016 41017 41018 41019 41020 41092"
        .split()
    ),
    # La Poste, Base officielle des codes postaux, Licence Ouverte 2.0.
    # Commune codesPostaux from the French government's geographic API.
    # https://www.data.gouv.fr/datasets/base-officielle-des-codes-postaux
    # https://geo.api.gouv.fr/communes/69123
    # https://geo.api.gouv.fr/communes/44109
    ("Lyon", "Auvergne-Rhône-Alpes", "France"): tuple(
        "69001 69002 69003 69004 69005 69006 69007 69008 69009"
        .split()
    ),
    ("Nantes", "Pays de la Loire", "France"): ("44000", "44100", "44200", "44300"),
    # Ordinary four-digit ZIP codes for the City of Manila and Cebu City.
    # Exclude dedicated organizations, PO boxes and other Metro Manila cities.
    # https://phlpost.gov.ph/zip-code-locator/
    # https://www.mapaph.com/tools/zip-codes/manila
    # https://www.cebucity.gov.ph/cebu-city-medical-center/
    ("Manila", "Metro Manila", "Philippines"): tuple(
        "1000 1001 1002 1003 1004 1005 1006 1007 1008 1009 1010 1011 1012 1013 1014 1015 "
        "1016 1017 1018"
        .split()
    ),
    ("Cebu City", "Central Visayas", "Philippines"): ("6000",),
}


def postal_codes(city: str, state: str, country: str) -> tuple[str, ...]:
    """Return local codes or postal areas, or an empty tuple on a mismatch."""
    location = (city, state, country)
    return _CODES.get(location) or _AREAS.get(location, ())


def is_postal_area(city: str, state: str, country: str) -> bool:
    """Whether this location uses partial postal areas."""
    return (city, state, country) in _AREAS
