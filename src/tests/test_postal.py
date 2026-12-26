import unittest
from dataclasses import replace
from datetime import date
from unittest.mock import patch

from personaforge import handles, identity, profiles
from personaforge.postal_abroad import is_postal_area, local_codes, postal_codes, random_postal_code
from personaforge.area_codes import area_codes
from personaforge.zip_codes import zip_codes


class PostalTests(unittest.TestCase):
    def test_home_and_birthplace_share_a_code_for_the_same_city(self):
        for city, state in (("Washington", "District of Columbia"), ("Seattle", "Washington"),
                            ("Columbus", "Ohio"), ("Portland", "Maine")):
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

    def test_original_foreign_cities_retain_local_codes(self):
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
                partial = is_postal_area(city, state, country, entry.birth_zip)
                self.assertEqual(" area)" in entry.birthplace, partial)
                words = ("zoe", "from", profiles.place_token(city, state))
                entry = replace(entry, city="Seattle", state="Washington", residence_zip="98103")
                expected = "" if partial else entry.birth_zip.replace("-", "").replace(" ", "")
                self.assertEqual(handles._local_code(entry, words, postal=True), expected)
                self.assertIn(handles._local_code(entry, words),
                              local_codes(city, state, country, entry.birth_zip, postal=False))

    def test_every_country_has_local_calling_codes(self):
        for country, state, city, code, phone, area in (
                ("France", "Île-de-France", "Paris", "75001", "01", False),
                ("United Kingdom", "Northern Ireland", "Belfast", "BT1 1AA", "028", False),
                ("Canada", "Ontario", "Ottawa", "K1B 0A2", "613", False),
                ("Brazil", "Paraná", "Curitiba", "80010-020", "41", False),
                ("Colombia", "Distrito Capital", "Bogotá", "110111", "601", False),
                ("Mexico", "Oaxaca", "Oaxaca de Juárez", "68000", "951", False),
                ("Philippines", "Davao del Sur", "Davao City", "8000", "082", False),
                ("Spain", "Madrid", "Madrid", "28001", "91", False),
                ("Australia", "Victoria", "Wodonga", "3690", "02", False),
                ("Australia", "New South Wales", "Broken Hill", "2880", "08", False)):
            with self.subTest(city=city):
                place = city, state, country
                self.assertIn(code, postal_codes(*place))
                self.assertEqual(is_postal_area(*place, code), area)
                self.assertIn(phone, local_codes(*place, code, postal=False))
                self.assertEqual(local_codes(*place, code, postal=True),
                                 () if area else (code.replace("-", "").replace(" ", ""),))
                for bad in ("", "0000000000", "|" + code, "~" + code):
                    self.assertFalse(local_codes(*place, bad, postal=False))
                self.assertFalse(postal_codes(city, state, "../" + country))

    def test_only_complete_units_are_drawn_and_legacy_areas_keep_their_label(self):
        for country, region, city, old, sample, phone in (
                ("Canada", "Ontario", "Toronto", "M5V", "M5V 2T6", "416"),
                ("Canada", "Quebec", "Montréal", "H2Y", "H2Y 1C6", "514"),
                ("United Kingdom", "England", "London", "WC1H 9", "WC1H 9AA", "020"),
                ("United Kingdom", "Scotland", "Edinburgh", "EH1 1", "EH1 1AD", "0131"),
                ("United Kingdom", "Wales", "Cardiff", "CF10 1", "CF10 1AA", "029"),
                ("United Kingdom", "Northern Ireland", "Aghalee", "BT67", "BT67 0DD", "028")):
            place = city, region, country
            with self.subTest(place=place):
                options = postal_codes(*place)
                self.assertIn(sample, options)
                self.assertNotIn(old, options)
                self.assertIn(phone, local_codes(*place, sample, postal=False))
                self.assertEqual(local_codes(*place, sample, postal=True), (sample.replace(" ", ""),))
                for wrong in (old, sample[:-1], sample[:-2] + "!!", sample.lower(),
                              sample.replace(" ", ""), sample + " ", sample[:-2] + ",,"):
                    self.assertFalse(local_codes(*place, wrong, postal=False))
                    self.assertFalse(local_codes(*place, wrong, postal=True))
                self.assertFalse(local_codes(city, "Elsewhere", country, sample, postal=False))
                item = replace(identity.generate(), birth_city=city, birth_state=region,
                               birth_country=country, birth_zip=old)
                self.assertIn(f"({old} area)", item.birthplace)
                for i in (0, len(options) // 2, len(options) - 1):
                    with patch.object(profiles.secrets, "randbelow", return_value=i):
                        self.assertEqual(random_postal_code(*place), options[i])
                with patch.object(profiles, "_origin", return_value=place):
                    new = identity.generate()
                self.assertIn(new.birth_zip, options)
                self.assertNotIn(" area)", new.birthplace)
                self.assertIn(new.birth_zip, new.summary())
                self.assertTrue(local_codes(*place, new.birth_zip, postal=False))

    def test_unit_phones_require_the_exact_place_and_complete_code(self):
        for place, other in (
                (("Aghalee", "Northern Ireland", "United Kingdom"), "BT1 1AA"),
                (("Toronto", "Ontario", "Canada"), "K1B 0A2"),
                (("London", "Ontario", "Canada"), "WC1H 9AA"),
                (("London", "England", "United Kingdom"), "CF10 1AA")):
            self.assertFalse(local_codes(*place, other, postal=False))
            self.assertFalse(local_codes(*place, other, postal=True))
        self.assertEqual(random_postal_code("Missing", "England", "United Kingdom"), "")

    def test_foreign_location_tag_cannot_borrow_a_us_code(self):
        item = replace(identity.generate(), city="London", state="Ohio", residence_zip="43140",
                       birth_city="London", birth_state="England", birth_country="United Kingdom",
                       birth_zip="WC1H 9AA")
        self.assertIn("WC1H 9AA", postal_codes("London", "England", "United Kingdom"))
        self.assertFalse(handles._local_code(item, ("alex", "london")))
        self.assertFalse(handles._local_code(item, ("alex", "london"), postal=True))
        item = replace(item, city="Boston", state="Massachusetts", residence_zip="02116")
        self.assertEqual(handles._local_code(item, ("alex", "london")), "020")
        self.assertEqual(handles._local_code(item, ("alex", "london"), postal=True), "WC1H9AA")
        self.assertEqual(handles._local_code(item, ("alex", "bos"), postal=True), "02116")
        self.assertFalse(handles._local_code(replace(item, birth_zip=""), ("alex", "london")))

    def test_full_delivered_code_is_not_labeled_as_an_area(self):
        item = replace(identity.generate(), birth_city="Toronto", birth_state="Ontario",
                       birth_country="Canada", birth_zip="M5V 2T6")
        self.assertEqual(item.birthplace, "Toronto, Ontario M5V 2T6, Canada")
        self.assertEqual(replace(item, birth_zip="").birthplace, "Toronto, Ontario, Canada")

    def test_phone_codes_follow_the_selected_zip_and_locality(self):
        for city, state, code, include, exclude in (
                ("New York", "New York", "10004", "212", "718"),
                ("New York", "New York", "11201", "718", "212"),
                ("Chicago", "Illinois", "60707", "773", "708"),
                ("Elmwood Park", "Illinois", "60707", "708", "773"),
                ("Cape Carteret", "North Carolina", "28584", "252", "910"),
                ("Swansboro", "North Carolina", "28584", "910", "252"),
                ("Portland", "Oregon", "97214", "503", "207"),
                ("Portland", "Maine", "04101", "207", "503"),
                ("Washington", "District of Columbia", "20001", "202", "206"),
                ("Sacramento", "California", "95811", "916", "530"),
                ("Santa Ana", "California", "92704", "714", "949"),
                ("Berlin", "New Jersey", "08009", "856", "609")):
            with self.subTest(city=city, state=state, code=code):
                local = area_codes(city, state, code)
                self.assertIn(include, local)
                self.assertNotIn(exclude, local)
        self.assertEqual(area_codes("Portland", "Maine", "97214"), ())
        self.assertEqual(area_codes("Seattle", "Florida"), ())
        self.assertEqual(area_codes("Portland", "Maine", "4101"), ())

    def test_identical_city_names_keep_their_own_codes(self):
        user = replace(identity.generate(), city="Portland", state="Maine", residence_zip="04101",
                       birth_city="Portland", birth_state="Oregon", birth_zip="97214",
                       birth_country="United States")
        for words, code, area in ((("anna", "in", "portland"), "04101", {"207"}),
                                  (("anna", "from", "pdx"), "97214", {"503", "971"})):
            self.assertEqual(handles._local_code(user, words, postal=True), code)
            self.assertIn(handles._local_code(user, words), area)
        self.assertFalse(handles._local_code(user, ("pdx", "portland")))
        invalid = replace(user, residence_zip="97214")
        self.assertFalse(handles._local_code(invalid, ("portland",)))

    def test_all_places_selectable_with_positive_weights_and_ordered_index(self):
        for region, group in enumerate(profiles._REGIONS):
            for state, towns in group.items():
                with self.subTest(state=state):
                    self.assertEqual(list(towns), sorted(set(towns)))
                    totals = profiles._TOTALS[state]
                    self.assertEqual(len(totals), len(towns))
                    self.assertTrue(all(b > a for a, b in zip((0,) + totals, totals)))
                    with patch.object(profiles.secrets, "randbelow", return_value=0):
                        self.assertEqual(profiles._within(state, region), towns[0])
                        self.assertEqual(profiles._within(state, region, towns[0]),
                                         towns[min(1, len(towns) - 1)])
                    with patch.object(profiles.secrets, "randbelow", side_effect=lambda n: n - 1):
                        self.assertEqual(profiles._within(state, region), towns[-1])
                        self.assertEqual(profiles._within(state, region, towns[-1]),
                                         towns[max(0, len(towns) - 2)])

    def test_initial_username_uses_the_selected_codes(self):
        for _ in range(300):
            item = identity.generate()
            self.assertIn(item.residence_zip, zip_codes(item.city, item.state))
            self.assertIn(item.residence_zip, item.residence)
            allowed = {item.residence_zip}
            if item.birth_country == "United States":
                self.assertIn(item.birth_zip, zip_codes(item.birth_city, item.birth_state))
                allowed.add(item.birth_zip)
            else:
                place = item.birth_city, item.birth_state, item.birth_country
                allowed.update(local_codes(*place, item.birth_zip, postal=True))
                allowed.update(local_codes(*place, item.birth_zip, postal=False))
            end = item.username[len(item.username.rstrip("0123456789")):]
            if len(end) == 5:
                self.assertIn(end, allowed)
            self.assertIn(item.birth_zip, item.birthplace)
