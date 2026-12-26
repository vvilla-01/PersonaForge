import unittest
from dataclasses import FrozenInstanceError
from datetime import date
from unittest.mock import patch

from personaforge import handles, naming, profiles, us_names
from personaforge.postal_abroad import postal_codes


class ProfileTests(unittest.TestCase):
    def test_profile_is_immutable_and_private_by_default(self):
        profile = profiles.make_profile(date(2000, 2, 29))
        self.assertFalse(hasattr(profile, "__dict__"))
        with self.assertRaises(FrozenInstanceError):
            profile.first = "Changed"
        self.assertNotIn(profile.first, repr(profile))
        self.assertIsInstance(profile.hobbies, tuple)
        self.assertIsInstance(profile.interests, tuple)

    def test_locations_and_tokens(self):
        locations = profiles._US
        self.assertEqual(len({state for _, state, _ in locations}), 51)
        self.assertEqual(len({(city, state) for city, state, _ in locations}), len(locations))
        for city, state, region in locations:
            self.assertGreater(len(state), 2)
            self.assertIn(city, profiles._REGIONS[region][state])
            if state != "District of Columbia":
                self.assertGreater(len(profiles._REGIONS[region][state]), 1)
        for city, state, _ in locations + profiles._ABROAD:
            token = profiles.place_token(city, state)
            self.assertRegex(token, r"^[a-z]{2,12}$")
            if (city, state) not in profiles._PLACE_TOKENS and 2 <= len(profiles._letters(city)) <= 12:
                self.assertEqual(token, profiles._letters(city))
        for city, expected in (("New York", "nyc"), ("St. Louis", "stl"),
                               ("Fort Lauderdale", "ftl"), ("Corpus Christi", "corpus"),
                               ("Colorado Springs", "cos"), ("Belo Horizonte", "bh"),
                               ("Santa Clara", "santaclara"), ("Carmel by the Sea", "cbts"),
                               ("Salt Lake City", "slc"), ("São Paulo", "saopaulo"),
                               ("Montréal", "montreal"), ("", "town")):
            state = next((state for name, state in profiles._PLACE_TOKENS if name == city), "")
            self.assertEqual(profiles.place_token(city, state), expected)
        self.assertEqual(profiles.place_token("Portland", "Oregon"), "pdx")
        self.assertEqual(profiles.place_token("Portland", "Maine"), "portland")
        self.assertEqual(profiles.place_token("Austin", "Minnesota"), "austin")
        self.assertEqual(profiles.place_token("Washington", "District of Columbia"), "dc")

    def test_move_types_without_relying_on_chance(self):
        home = next(row for row in profiles._US if row[:2] == ("Seattle", "Washington"))
        by_city = {(city, state): region for city, state, region in profiles._US}
        for move in (0, 15, 30, 48, 65, 99):
            with self.subTest(move=move), patch.object(profiles.secrets, "randbelow", return_value=move):
                city, state, country = profiles._origin(home)
                if move == 0:
                    self.assertIn((city, state, country), profiles._ABROAD)
                    self.assertNotEqual(country, "United States")
                    continue
                self.assertEqual(country, "United States")
                self.assertIn((city, state), by_city)
                self.assertEqual(move >= 30, by_city[city, state] == home[2])
                self.assertEqual(move >= 48, state == "Washington")
                self.assertEqual(move >= 65, city == "Seattle")

    def test_all_regional_pools(self):
        cities = {c for c, _, _ in profiles._ABROAD}
        self.assertEqual(set(naming._FAMILIES), cities)
        self.assertTrue(set(naming._REGIONAL) <= cities)
        self.assertEqual(len(cities), 21)
        for city, region, country in profiles._ABROAD:
            local = naming._FAMILIES[city].split()
            self.assertGreaterEqual(len(set(local)), 15)
            for gender in ("Man", "Woman"):
                for year in (1961, 1973, 1984, 1985, 1996, 2005):
                    with self.subTest(city=city, year=year, gender=gender):
                        with patch.object(naming.secrets, "randbelow", return_value=1):
                            first, middle, last = naming.name_for(city, region, country, gender, year)
                        stems = [naming._stems(v) for v in (first, middle, *last.split())]
                        self.assertEqual(sum(map(len, stems)), len(set.union(*stems)))
                        self.assertTrue(set(last.split()) <= set(local))
                        if country == "Philippines":
                            self.assertIn(middle, local)
                        if country in ("Mexico", "Colombia", "Spain"):
                            self.assertEqual(len(last.split()), 2)
                        if city in naming._REGIONAL:
                            row = 2 * (gender == "Man") + (year >= 1985)
                            options = naming._REGIONAL[city][row].split()
                            if len(options) > 1:
                                self.assertIn(first, options)

    def test_birth_state_and_year_determine_us_pool(self):
        for state in {state for _, state, _ in profiles._US}:
            for year in range(1964, 2006, 10):
                for gender in ("Woman", "Man"):
                    name, _, _ = naming.name_for("", state, "United States", gender, year)
                    self.assertIn(name, us_names._pool(state, gender, year, False))

    def test_seville_preserves_compound_given_names(self):
        for (decade, gender), entries in naming.names_latin.SEVILLE.items():
            self.assertEqual(len(set(entries)), 20)
            with patch.object(naming.secrets, "randbelow", return_value=1):
                first, middle, _ = naming.name_for("Seville", "Andalusia", "Spain", gender, decade)
                self.assertTrue(first in entries or f"{first} {middle}" in entries)
        with (patch.object(naming.secrets, "randbelow", return_value=1),
              patch.object(naming.secrets, "choice", side_effect=lambda seq:
                           "José María" if "José María" in seq else seq[0])):
            first, middle, _ = naming.name_for("Seville", "Andalusia", "Spain", "Man", 1976)
            self.assertEqual((first, middle), ("José", "María"))

    def test_decade_and_department(self):
        for (area, decade, gender), options in naming.names_canada_france.COHORTS.items():
            city = {"Ontario": "Toronto", "Quebec": "Montréal"}.get(area, area)
            country = "France" if area == city else "Canada"
            region = {"Lyon": "Auvergne-Rhône-Alpes", "Nantes": "Pays de la Loire"}.get(area, area)
            first, _, _ = naming.name_for(city, region, country, gender, decade + 2)
            self.assertIn(first, options.split())
            self.assertNotIn("Baby", options.split())

    def test_foreign_namesakes_do_not_inherit_the_wrong_country(self):
        with patch.object(naming.secrets, "randbelow", return_value=1):
            first, _, last = naming.name_for("Seville", "Victoria", "Australia", "Woman", 1992)
            self.assertIn(first, naming._PROFILES["Australia"][1].split())
            self.assertIn(last, naming._PROFILES["Australia"][6].split())
            first, _, last = naming.name_for("London", "Ontario", "Canada", "Man", 1970)
            self.assertIn(first, naming.names_canada_france.COHORTS["Ontario", 1970, "Man"].split())
            self.assertIn(last, naming._ENGLISH[2].split())

    def test_compound_names_do_not_echo_and_handles_keep_one_surname(self):
        self.assertEqual(naming._different("Marie Ève Louise", "Marie-Ève"), "Louise")
        for country, expected in (("Brazil", "lima"), ("Colombia", "silva")):
            p = profiles.Profile("José", "Luís", "Silva Lima", "Man", "Seattle", "Washington",
                                 "", "", country, (), ())
            self.assertEqual(handles._handle_names(p), ("jose", "luis", expected))

    def test_pronoun_styles(self):
        self.assertEqual(len(set(profiles.PRONOUNS)), len(profiles.PRONOUNS))
        for gender, common, mixed in (("Woman", "she/her", "she/they"), ("Man", "he/him", "he/they")):
            for index, expected in ((0, common), (86, mixed), (92, "they/them"), (99, "xe/xem")):
                with (patch.object(profiles.secrets, "randbelow", return_value=index),
                      patch.object(profiles.secrets, "choice", side_effect=lambda values: values[0])):
                    self.assertEqual(profiles._pronouns(gender), expected)
                    self.assertIn(expected, profiles.PRONOUNS)

    def test_pastime_catalog_has_distinct_labels_and_username_words(self):
        hobbies = [label for choices, _ in profiles._THEMES for label in choices]
        interests = [label for _, choices in profiles._THEMES for label in choices]
        for labels in hobbies, interests:
            self.assertGreaterEqual(len(labels), 228)
            for label in labels:
                self.assertEqual(label, label.strip())
                self.assertTrue(label.isprintable())
                self.assertNotIn(",", label)
        keys = [label.casefold() for label in hobbies + interests]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(set(keys), set(handles._THEMES))
        for activities, topics in profiles._THEMES:
            self.assertTrue(activities and topics)

    def test_generated_fields(self):
        domestic = {(city, state) for city, state, _ in profiles._US}
        hobby_group = {h: i for i, (hobbies, _) in enumerate(profiles._THEMES) for h in hobbies}
        interest_group = {h: i for i, (_, interests) in enumerate(profiles._THEMES) for h in interests}
        for i in range(250):
            p = profiles.make_profile(date(1961 + i % 45, 1, 1), today=date(2026, 12, 25))
            self.assertIn((p.city, p.state), domestic)
            if p.birth_country == "United States":
                self.assertIn((p.birth_city, p.birth_state), domestic)
            else:
                self.assertIn(p.birth_zip, postal_codes(p.birth_city, p.birth_state, p.birth_country))
            self.assertIn(p.gender, ("Woman", "Man"))
            self.assertIn(p.pronouns, profiles.PRONOUNS)
            self.assertTrue(all(c.isalpha() or c in " -'’" for c in p.first + p.middle + p.last))
            self.assertEqual(len({profiles._letters(v) for v in (p.first, p.middle, p.last)}), 3)
            for values in (p.hobbies, p.interests):
                self.assertIn(len(values), (2, 3))
                self.assertEqual(len(set(values)), len(values))
            self.assertTrue(set(p.hobbies).isdisjoint(p.interests))
            related = {hobby_group[h] for h in p.hobbies} & {interest_group[h] for h in p.interests}
            self.assertGreaterEqual(len(related), 2)
