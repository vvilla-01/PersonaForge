import unittest
from dataclasses import replace
from datetime import date
from unittest.mock import patch

from personaforge import handles, identity, profiles
from personaforge.postal_abroad import is_postal_area, postal_codes
from personaforge.zip_codes import zip_codes


class PostalTests(unittest.TestCase):
    def test_home_and_birthplace_share_a_code_for_the_same_city(self):
        for city, state, _ in profiles._US:
            with self.subTest(city=city), patch.object(
                    profiles.secrets, "choice", side_effect=lambda rows: rows[-1]) as pick:
                codes = zip_codes(city, state)
                self.assertEqual(profiles._postal_pair(city, state, city, state, "United States"),
                                 (codes[-1], codes[-1]))
                pick.assert_called_once_with(codes)

    def test_multiple_us_cities_include_more_than_five_choices(self):
        for city, state in (("New York", "New York"), ("Chicago", "Illinois"),
                            ("Seattle", "Washington"), ("Los Angeles", "California")):
            self.assertGreater(len(zip_codes(city, state)), 5)

    def test_all_five_boroughs_shared_zips_and_group_housing(self):
        new_york = set(zip_codes("New York", "New York"))
        self.assertTrue({"10001", "10470", "11201", "11375", "10301"} <= new_york)
        self.assertIn("10470", zip_codes("Yonkers", "New York"))
        self.assertIn("47405", zip_codes("Bloomington", "Indiana"))
        self.assertIn("80913", zip_codes("Colorado Springs", "Colorado"))
        self.assertNotIn("10020", new_york)  # No confirmed residents in this snapshot.

    def test_code_persists_on_refresh_and_is_printed_with_its_location(self):
        p = identity.Identity("Book club", "Nora", "Louise", "Porter", date(1994, 5, 17),
                              "nora.reads02116", "not copied", "Boston", "Massachusetts",
                              "Seattle", "Washington", "United States",
                              residence_zip="02116", birth_zip="98103")
        self.assertEqual(p.residence, "Boston, Massachusetts 02116")
        self.assertEqual(p.birthplace, "Seattle, Washington 98103, United States")
        self.assertEqual(handles._local_code(p, ("nora", "sea"), postal=True), "98103")
        for _ in range(50):
            p = replace(p, username=identity.new_username(p))
            digits = p.username[len(p.username.rstrip("0123456789")):]
            if len(digits) == 5:
                self.assertIn(digits, ("02116", "98103"))
            self.assertIn("Residence — Boston, Massachusetts 02116", p.summary())
            self.assertIn("Birthplace — Seattle, Washington 98103, United States", p.summary())
            self.assertNotIn(p.password, p.summary())

    def test_foreign_codes_are_local_and_are_never_us_zip_suffixes(self):
        for city, state, country in profiles._ABROAD:
            with self.subTest(city=city), patch.object(
                    profiles, "_origin", return_value=(city, state, country)):
                options = postal_codes(city, state, country)
                self.assertTrue(options)
                self.assertEqual(len(options), len(set(options)))
                self.assertTrue(all(v and v == v.strip() and v.isprintable() for v in options))
                self.assertFalse(postal_codes(city, "", country))
                entry = identity.generate()
                self.assertIn(entry.birth_zip, options)
                self.assertIn(entry.birth_zip, entry.birthplace)
                self.assertIn(entry.birthplace, entry.summary())
                self.assertEqual(" area)" in entry.birthplace, is_postal_area(city, state, country))
                self.assertEqual(handles._local_code(entry, postal=True), entry.residence_zip)
                words = ("zoe", "from", profiles.place_token(city))
                self.assertFalse(handles._local_code(entry, words, postal=True))

    def test_full_delivered_code_is_not_labeled_as_an_area(self):
        item = replace(identity.generate(), birth_city="Toronto", birth_state="Ontario",
                       birth_country="Canada", birth_zip="M5V 2T6")
        self.assertEqual(item.birthplace, "Toronto, Ontario M5V 2T6, Canada")
        self.assertEqual(replace(item, birth_zip="").birthplace, "Toronto, Ontario, Canada")

    def test_initial_username_uses_the_selected_codes(self):
        for _ in range(300):
            item = identity.generate()
            self.assertIn(item.residence_zip, zip_codes(item.city, item.state))
            self.assertIn(item.residence_zip, item.residence)
            allowed = {item.residence_zip}
            if item.birth_country == "United States":
                self.assertIn(item.birth_zip, zip_codes(item.birth_city, item.birth_state))
                allowed.add(item.birth_zip)
            end = item.username[len(item.username.rstrip("0123456789")):]
            if len(end) == 5:
                self.assertIn(end, allowed)
            self.assertIn(item.birth_zip, item.birthplace)
