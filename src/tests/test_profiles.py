import unittest
from dataclasses import FrozenInstanceError
from datetime import date
from unittest.mock import patch

from personaforge import profiles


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
        self.assertEqual(len({state for _, state, _ in locations}), 50)
        self.assertEqual(len({city for city, _, _ in locations}), len(locations))
        for city, state, region in locations:
            self.assertGreater(len(state), 2)
            self.assertIn(city, profiles._REGIONS[region][state])
            self.assertGreater(len(profiles._REGIONS[region][state]), 1)
        for city, *_ in locations + profiles._ABROAD:
            token = profiles.place_token(city)
            self.assertRegex(token, r"^[a-z]{2,12}$")
            self.assertNotEqual(token, "town")
            if city not in profiles._PLACE_TOKENS:
                self.assertEqual(token, profiles._letters(city))
        for city, expected in (("New York", "nyc"), ("St. Louis", "stl"),
                               ("Fort Lauderdale", "ftl"), ("Corpus Christi", "corpus"),
                               ("Colorado Springs", "cos"), ("Belo Horizonte", "bh"),
                               ("Santa Clara", "santaclara"), ("Carmel by the Sea", "cbts"),
                               ("Salt Lake City", "slc"), ("São Paulo", "saopaulo"),
                               ("Montréal", "montreal"), ("", "town")):
            self.assertEqual(profiles.place_token(city), expected)

    def test_move_types_without_relying_on_chance(self):
        home = next(row for row in profiles._US if row[0] == "Seattle")
        by_city = {city: (state, region) for city, state, region in profiles._US}
        for move in (0, 15, 30, 48, 65, 99):
            with self.subTest(move=move), patch.object(profiles.secrets, "randbelow", return_value=move):
                city, state, country, style = profiles._origin(home)
                if move == 0:
                    self.assertIn((city, state, country, style), profiles._ABROAD)
                    self.assertNotEqual(country, "United States")
                    continue
                self.assertEqual(country, "United States")
                self.assertEqual(state, by_city[city][0])
                self.assertEqual(move >= 30, by_city[city][1] == home[2])
                self.assertEqual(move >= 48, state == "Washington")
                self.assertEqual(move >= 65, city == "Seattle")

    def test_dependent_name_choices(self):
        for city, region, country, style in profiles._ABROAD:
            self.assertTrue(all((city, region, country)))
            for gender, row in (("Woman", style.woman), ("Man", style.man)):
                with self.subTest(city=city, gender=gender):
                    with patch.object(profiles.secrets, "randbelow", return_value=0):
                        first, middle, last = profiles._names(style, gender, 1985)
                    self.assertIn(first, row[0].split())
                    self.assertIn(middle, row[1].split())
                    self.assertIn(last, style.family.split())
                    self.assertEqual(len({profiles._letters(v)[:4] for v in (first, middle, last)}), 3)

    def test_unisex_names_are_available_to_both_genders(self):
        for gender in ("Man", "Woman"):
            with patch.object(profiles.secrets, "randbelow", side_effect=lambda n: n - 1):
                first, middle, _ = profiles._names(profiles._ENGLISH, gender, 1985)
            self.assertIn(first, profiles._ENGLISH.neutral[0].split())
            self.assertIn(middle, profiles._ENGLISH.neutral[1].split())

    def test_generation_can_use_each_birth_decade(self):
        for decade, rows in profiles._BY_DECADE.items():
            for gender, choices in zip(("Woman", "Man"), rows):
                with patch.object(profiles.secrets, "randbelow", return_value=1):
                    first, _, _ = profiles._names(profiles._ENGLISH, gender, decade + 6)
                self.assertIn(first, choices.split())

    def test_pronoun_styles(self):
        self.assertEqual(len(set(profiles.PRONOUNS)), len(profiles.PRONOUNS))
        for gender, common, mixed in (("Woman", "she/her", "she/they"), ("Man", "he/him", "he/they")):
            for index, expected in ((0, common), (86, mixed), (92, "they/them"), (99, "xe/xem")):
                with (patch.object(profiles.secrets, "randbelow", return_value=index),
                      patch.object(profiles.secrets, "choice", side_effect=lambda values: values[0])):
                    self.assertEqual(profiles._pronouns(gender), expected)
                    self.assertIn(expected, profiles.PRONOUNS)

    def test_generated_fields(self):
        domestic = {(city, state) for city, state, _ in profiles._US}
        foreign = {(city, region, country) for city, region, country, _ in profiles._ABROAD}
        hobby_group = {h: i for i, (hobbies, _) in enumerate(profiles._THEMES) for h in hobbies}
        interest_group = {h: i for i, (_, interests) in enumerate(profiles._THEMES) for h in interests}
        for i in range(250):
            p = profiles.make_profile(date(1961 + i % 45, 1, 1))
            self.assertIn((p.city, p.state), domestic)
            if p.birth_country == "United States":
                self.assertIn((p.birth_city, p.birth_state), domestic)
            else:
                self.assertIn((p.birth_city, p.birth_state, p.birth_country), foreign)
            self.assertIn(p.gender, ("Woman", "Man"))
            self.assertIn(p.pronouns, profiles.PRONOUNS)
            self.assertTrue(all(v.isalpha() for v in (p.first, p.middle, p.last)))
            self.assertEqual(len({profiles._letters(v) for v in (p.first, p.middle, p.last)}), 3)
            for values in (p.hobbies, p.interests):
                self.assertIn(len(values), (2, 3))
                self.assertEqual(len(set(values)), len(values))
            self.assertTrue(set(p.hobbies).isdisjoint(p.interests))
            related = {hobby_group[h] for h in p.hobbies} & {interest_group[h] for h in p.interests}
            self.assertGreaterEqual(len(related), 2)
