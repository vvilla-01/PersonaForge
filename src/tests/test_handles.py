import unittest
from dataclasses import replace
from datetime import date
from unittest.mock import patch

from personaforge import careers, handles, profiles
from personaforge.area_codes import area_codes
from personaforge.identity import Identity, new_username
from personaforge.zip_codes import _PLACES, zip_codes


class HandleTests(unittest.TestCase):
    birthday = date(1984, 6, 30)
    profile = profiles.Profile("Zoë", "Anne", "Lee", "Woman",
                               "Fort Lauderdale", "Florida", "Belo Horizonte",
                               "Minas Gerais", "Brazil", (), ())

    def test_every_activity_can_inspire_a_handle(self):
        for hobbies, interests in profiles._THEMES:
            for label in hobbies + interests:
                with self.subTest(activity=label):
                    person = replace(self.profile,
                                     hobbies=(label,) if label in hobbies else (),
                                     interests=(label,) if label in interests else ())
                    words = handles._THEMES[label.casefold()].split()
                    for word in words:
                        self.assertRegex(word, r"^[a-z]{2,12}$")
                    with patch.object(handles.secrets, "choice", side_effect=lambda values: values[0]):
                        self.assertEqual(handles._words(person, 78), ("zoe", words[0]))

    def test_all_professions_have_usable_username_words(self):
        self.assertEqual(set(handles._PROFESSIONS), {c.profession for c in careers._CAREERS})
        for path in careers._CAREERS:
            self.assertEqual(handles._PROFESSIONS[path.profession], path.handle_words)
        for job, options in handles._PROFESSIONS.items():
            person = replace(self.profile, profession=job)
            self.assertGreaterEqual(len(set(options)), 3)
            self.assertEqual(len(options), len(set(options)))
            for word in options:
                with self.subTest(profession=job, word=word):
                    self.assertRegex(word, r"^[a-z]{3,12}$")
                    with patch.object(handles.secrets, "choice",
                                      side_effect=lambda seq: word if seq is options else seq[0]):
                        self.assertEqual(handles._words(person, 28), ("zoe", word))

    def test_job_word_can_use_initials_and_a_local_suffix(self):
        person = replace(self.profile, profession="Cartographer", city="Boston",
                         state="Massachusetts", residence_zip="02116", birth_city="")
        with (patch.object(handles.secrets, "randbelow", side_effect=(28, 74, 0)),
              patch.object(handles.secrets, "choice", side_effect=lambda seq: (
                  seq[2] if isinstance(seq[0], tuple) else seq[0]
              ))):
            self.assertEqual(handles.username(person, self.birthday), "ZAL_Maps02116")

    def test_job_word_can_be_used_without_numbers(self):
        person = replace(self.profile, first="Morgan", profession="Baker", hobbies=("Reading",))
        with (patch.object(handles.secrets, "randbelow", side_effect=(105, 0, 1)),
              patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0])):
            self.assertEqual(handles.username(person, self.birthday), "morganlee_baker")

    def test_job_word_refresh_rejects_repeated_stems_and_suffixes(self):
        item = Identity("Site", "Zoë", "Anne", "Lee", self.birthday, "Zoe.Baker1984",
                        "example", profession="Baker")
        options = handles._PROFESSIONS[item.profession]
        draws = iter(("baker", "bakes", "dough"))
        with (patch.object(handles.secrets, "randbelow", side_effect=(28, 28, 17, 28, 40, 6321, 1)),
              patch.object(handles.secrets, "choice",
                           side_effect=lambda seq: next(draws) if seq is options else seq[0])):
            self.assertEqual(new_username(item), "zoe_dough7321")

    def test_unknown_professions_use_name_styles(self):
        for title in ("", "Former Baker", "Private / employer #42"):
            person = replace(self.profile, profession=title)
            with (patch.object(handles, "_alias", return_value=("quiet", "pages")),
                  patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0])):
                self.assertEqual(handles._words(person, 28), ("zoe", "lee"))
                self.assertEqual(handles._word_handle(person), "zoe_quietpages")

    def test_all_catalog_education_levels_and_subjects_can_be_used(self):
        labels = {e for path in careers._CAREERS for e in path.education}
        self.assertEqual(set(handles._EDUCATION), labels)
        general = {
            "Some high school", "Some college", "Associate degree", "High school diploma",
            "High school diploma and apprenticeship", "High school diploma and on-the-job training",
            "High school equivalency (GED)", "High school equivalency (GED) and apprenticeship",
        }
        for label, study in handles._EDUCATION.items():
            person = replace(self.profile, education=label)
            with self.subTest(education=label):
                self.assertTrue(study.level)
                self.assertEqual(bool(study.field), label not in general)
                words = study.level + study.field
                self.assertEqual(len(words), len(set(words)))
                for word in words:
                    self.assertRegex(word, r"^[a-z]{2,12}$")
                for draw, bank in ((0, study.level), (1, study.field or study.level)):
                    with (patch.object(handles.secrets, "randbelow", return_value=draw),
                          patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0])):
                        self.assertEqual(handles._words(person, 20), ("zoe", bank[0]))

    def test_education_uses_the_selected_qualification(self):
        for label, level, field in (
            ("Associate degree in nursing", "assoc", "nursing"),
            ("Bachelor’s degree in nursing", "bachelors", "nursing"),
            ("Master’s degree in nursing", "masters", "nursing"),
            ("Doctor of Nursing Practice (D.N.P.)", "dnp", "nursing"),
            ("Culinary arts certificate", "cert", "culinary"),
            ("Ph.D. in astronomy", "phd", "astro"),
            ("Doctor of Medicine (M.D.)", "md", "medicine"),
            ("Master of Business Administration", "mba", "business"),
        ):
            study = handles._EDUCATION[label]
            self.assertIn(level, study.level)
            self.assertIn(field, study.field)
        for label in ("Some high school", "Some college"):
            study = handles._EDUCATION[label]
            self.assertFalse(study.field)
            self.assertTrue(set(study.level).isdisjoint({"grad", "alum", "diploma", "bachelors"}))

    def test_education_skips_unknown_labels_and_never_guesses_from_the_job(self):
        for label in ("", "Ph.D. in PrivateSubject", "Employer #4 certificate"):
            person = replace(self.profile, profession="Software developer", education=label)
            with patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0]):
                self.assertEqual(handles._words(person, 20), ("zoe", "lee"))
        person = replace(self.profile, profession="Data scientist",
                         education="Bachelor’s degree in statistics")
        with (patch.object(handles.secrets, "randbelow", return_value=1),
              patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0])):
            self.assertEqual(handles._words(person, 20), ("zoe", "stats"))
            self.assertEqual(handles._words(person, 28), ("zoe", "data"))

    def test_study_word_with_local_code_and_number_free_refresh(self):
        person = replace(self.profile, first="Morgan", city="Boston", state="Massachusetts",
                         residence_zip="02116", birth_city="", profession="Software developer",
                         education="Bachelor’s degree in computer science")
        with (patch.object(handles.secrets, "randbelow", side_effect=(20, 1, 74, 0, 1)),
              patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0])):
            handle = handles.username(person, self.birthday)
        self.assertEqual(handle, "MorganCompsci02116")
        item = Identity("Site", person.first, person.middle, person.last, self.birthday, handle,
                        "example", profession=person.profession, education=person.education)
        with (patch.object(handles.secrets, "randbelow", side_effect=(105, 0, 0, 1)),
              patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0])):
            self.assertEqual(new_username(item), "morganlee_bachelors")

    def test_selected_titles_and_family_suffixes_keep_their_positions(self):
        person = replace(self.profile, first="Morgan", last="Stone",
                         profession="Dentist", education="Doctor of Dental Surgery (D.D.S.)")
        for gender, title in (("Man", "Mr."), ("Woman", "Ms."), ("Woman", "Mrs."),
                              ("Man", "Dr."), ("Woman", "Dr.")):
            item = replace(person, prefix=title, gender=gender)
            marker = title[:-1].lower()
            with (self.subTest(title=title, gender=gender),
                  patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0])):
                self.assertEqual(handles._words(item, 34), (marker, "morgan"))
                with patch.object(handles.secrets, "randbelow", side_effect=(116,)):
                    self.assertEqual(handles.username(item, self.birthday), marker + "_morganstone")
        for suffix in careers.SUFFIXES:
            item = replace(person, suffix=suffix)
            marker = suffix.rstrip(".").lower()
            with (self.subTest(suffix=suffix),
                  patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0])):
                self.assertEqual(handles._words(item, 37), ("morgan", marker))
                with patch.object(handles.secrets, "randbelow", side_effect=(118,)):
                    self.assertEqual(handles.username(item, self.birthday), "morganstone_" + marker)

    def test_missing_unknown_and_ineligible_markers_are_skipped(self):
        for prefix, suffix in (("", ""), ("Private Title", "Private Suffix"), ("Dr.", "J.D.")):
            item = replace(self.profile, prefix=prefix, suffix=suffix,
                           profession="Attorney", education="Juris Doctor (J.D.)")
            for before in (True, False):
                self.assertEqual(handles._name_marker(item, prefix=before), "")
                self.assertEqual(handles._marked_handle(item, prefix=before), "")
        unknown = replace(self.profile, gender="custom", pronouns="private", state="other",
                          birth_state="unknown", birth_country="custom")
        for style in range(50, 57):
            self.assertEqual(handles._profile_word(unknown, style, self.birthday), "")

    def test_refresh_uses_current_name_parts_without_service_or_password(self):
        item = Identity("Private service", "Morgan", "Lee", "Stone", self.birthday,
                        "ms_morgan1984", "Private password", gender="Woman", prefix="Mrs.",
                        suffix="III", pronouns="they/she")
        for style, expected in ((34, "Mrs_Morgan6421"), (37, "Morgan_III6421"),
                                (51, "Morgan_Theyshe6421")):
            for current in (item, replace(item, service="Another site", password="Changed")):
                with (patch.object(handles.secrets, "randbelow", side_effect=(style, 40, 5421, 0)),
                      patch.object(handles.secrets, "choice",
                                   side_effect=lambda seq: "_" if "_" in seq else seq[0])):
                    self.assertEqual(new_username(current), expected)

    def test_pronouns_are_independent_of_gender(self):
        self.assertEqual(set(handles._PRONOUN_WORDS), set(profiles.PRONOUNS))
        for gender in ("Man", "Woman"):
            for pronouns in profiles.PRONOUNS:
                item = replace(self.profile, gender=gender, pronouns=pronouns)
                with patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0]):
                    token = "its" if pronouns == "it/its" else pronouns.replace("/", "")
                    self.assertEqual(handles._words(item, 51), ("zoe", token))
                    self.assertEqual(handles._words(item, 50), ("zoe", gender.lower()))

    def test_region_and_country_hints_keep_the_correct_local_codes(self):
        item = replace(self.profile, city="Boston", state="Massachusetts", residence_zip="02116",
                       birth_city="Toronto", birth_state="Ontario", birth_country="Canada",
                       birth_zip="M5V 2T6")
        for style, token, code in ((52, "mass", "02116"), (54, "ontario", "M5V2T6"),
                                   (56, "canada", "M5V2T6")):
            with (self.subTest(style=style),
                  patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0])):
                words = handles._words(item, style)
                self.assertEqual(words, ("zoe", token))
                with patch.object(handles.secrets, "randbelow", return_value=74):
                    self.assertEqual(handles._suffix(item, words, style, 1984), code)
                with patch.object(handles.secrets, "randbelow", return_value=86):
                    phone = handles._suffix(item, words, style, 1984)
                    options = (area_codes(item.city, item.state, item.residence_zip) if style == 52
                               else handles.local_codes("Toronto", "Ontario", "Canada",
                                                        "M5V 2T6", postal=False))
                    self.assertIn(phone, options)

    def test_month_day_instead_of_year_preserves_leading_zero_and_leap_day(self):
        for birthday, ending in ((date(1984, 2, 29), "0229"), (date(2000, 1, 2), "0102")):
            with (patch.object(handles.secrets, "randbelow", side_effect=(59, 1, 1)),
                  patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0])):
                self.assertEqual(handles.username(self.profile, birthday), "zoelee" + ending)
                self.assertEqual(handles._words(self.profile, 57, birthday),
                                 ("zoe", "feb" if birthday.month == 2 else "jan"))

    def test_location_with_missing_fields(self):
        with patch.object(handles.secrets, "choice", side_effect=lambda values: values[-1]):
            only_birth = replace(self.profile, city="")
            only_home = replace(self.profile, birth_city="")
            self.assertEqual(handles._words(only_birth, 67), ("zoe", "from", "bh"))
            self.assertEqual(handles._words(only_home, 67), ("zoe", "in", "ftl"))
            with patch.object(handles, "_alias", return_value=("quiet", "fox")):
                missing = replace(only_home, city="")
                self.assertEqual(handles._words(missing, 67), ("quiet", "fox"))

    def test_initials_have_a_visible_boundary(self):
        with (patch.object(handles, "_words", return_value=("zal", "sketches")),
              patch.object(handles.secrets, "randbelow", side_effect=(78, 99, 0)),
              patch.object(handles.secrets, "choice", side_effect=lambda values: values[0])):
            self.assertEqual(handles.username(self.profile, self.birthday), "ZAL_Sketches954")

    def test_long_handles_are_redrawn_in_full(self):
        draws = (("christopher", "crosswords"), ("zoe", "draws"))
        with (patch.object(handles, "_words", side_effect=draws),
              patch.object(handles.secrets, "randbelow", side_effect=(78, 99, 5, 5, 78, 99, 5)),
              patch.object(handles.secrets, "choice", side_effect=lambda values: values[0])):
            self.assertEqual(handles.username(self.profile, self.birthday), "zoe_draws954")

    def test_local_codes_are_city_and_state_specific(self):
        for city, state, _ in profiles._US:
            with self.subTest(city=city, state=state):
                for postal in zip_codes(city, state):
                    codes = area_codes(city, state, postal)
                    self.assertTrue(codes)
                    self.assertEqual(len(set(codes)), len(codes))
                    for code in codes:
                        self.assertRegex(code, r"^[2-9][0-9]{2}$")
        for city, state, expected in (("New York", "New York", "212"),
                                      ("Fort Lauderdale", "Florida", "954"),
                                      ("Cleveland", "Ohio", "216"),
                                      ("Saint Paul", "Minnesota", "651"),
                                      ("Minneapolis", "Minnesota", "612"),
                                      ("Seattle", "Washington", "206"),
                                      ("Portland", "Maine", "207"), ("Portland", "Oregon", "503")):
            self.assertIn(expected, area_codes(city, state))

    def test_birthplace_and_home_are_not_confused(self):
        person = replace(self.profile, birth_city="Seattle", birth_state="Washington",
                         birth_country="United States")
        self.assertIn(handles._local_code(person, ("zoe", "from", "sea")), area_codes("Seattle", "Washington"))
        self.assertIn(handles._local_code(person, ("zoe", "in", "ftl")), area_codes("Fort Lauderdale", "Florida"))
        self.assertEqual(handles._local_code(self.profile, ("zoe", "from", "bh")), "")
        self.assertIn(handles._local_code(replace(person, city="")), area_codes("Seattle", "Washington"))
        self.assertEqual(handles._local_code(replace(self.profile, city="")), "")
        self.assertIn(handles._local_code(replace(person, birth_country="Canada")), area_codes("Fort Lauderdale", "Florida"))

    def test_zip_coverage_and_format(self):
        places = {(city, state) for city, state, _ in profiles._US}
        self.assertEqual({(city, state) for state, cities in _PLACES.items()
                          for city in cities}, places)
        for city, state in places:
            with self.subTest(city=city, state=state):
                codes = zip_codes(city, state)
                self.assertTrue(codes)
                self.assertEqual(len(set(codes)), len(codes))
                for code in codes:
                    self.assertRegex(code, r"^[0-9]{5}$")
                    self.assertNotEqual(code, "00000")
        for city, state in (("Seattle", "Florida"), ("Portland", "Unknown"),
                            ("London", "England"), ("", "")):
            self.assertEqual(zip_codes(city, state), ())

    def test_zip_matches_the_city_in_the_handle(self):
        home = zip_codes(self.profile.city, self.profile.state)[0]
        birth = zip_codes("Seattle", "Washington")[0]
        person = replace(self.profile, birth_city="Seattle", birth_state="Washington",
                         birth_country="United States", residence_zip=home, birth_zip=birth)
        # Deliberately pick the last available option. Choosing a new code from
        # the city list would differ from the first codes set on this profile.
        with (patch.object(handles.secrets, "randbelow", return_value=74),
              patch.object(handles.secrets, "choice", side_effect=lambda values: values[-1])):
            for words in (("zoe", "from", "sea"), ("sea", "lee"), ("zal", "sea")):
                self.assertEqual(handles._suffix(person, words, 67, 1984), birth)
            for words in (("zoe", "in", "ftl"), ("ftl", "zoe"), ("zl", "ftl")):
                self.assertEqual(handles._suffix(person, words, 67, 1984), home)
            self.assertEqual(handles._local_code(person, postal=True), birth)
            foreign = replace(self.profile, residence_zip=home, birth_zip="31000")
            self.assertEqual(handles._local_code(foreign, postal=True), home)

    def test_no_new_zip_for_an_older_or_inconsistent_profile(self):
        for code in ("", "123", "00000", zip_codes("Seattle", "Washington")[0]):
            with self.subTest(code=code):
                profile = replace(self.profile, residence_zip=code)
                self.assertEqual(handles._local_code(profile, postal=True), "")

    def test_no_zip_for_unavailable_or_ambiguous_location(self):
        local = replace(self.profile, residence_zip=zip_codes(self.profile.city, self.profile.state)[0])
        unknown = replace(local, state="Georgia")
        for person, tags in ((local, ("zoe", "from", "bh")),
                             (local, ("ftl", "bh")), (unknown, ()),
                             (replace(self.profile, city=""), ()),
                             (replace(self.profile, city="", birth_city="Seattle",
                                      birth_state="Washington", birth_country="Canada"), ())):
            self.assertEqual(handles._local_code(person, tags, postal=True), "")
        with (patch.object(handles.secrets, "randbelow", return_value=85),
              patch.object(handles, "_random_digits", return_value="6351")):
            self.assertEqual(handles._suffix(self.profile, ("zoe", "bh"), 67, 1984), "6351")
            self.assertEqual(handles._suffix(unknown, ("zoe", "lee"), 10, 1984), "6351")
            self.assertEqual(handles._suffix(self.profile, ("quiet", "fox"), 92, 1984), "6351")

    def test_full_username_preserves_leading_zero_and_switches_suffix_on_reroll(self):
        person = Identity("Site", "Anna", "Lee", "Clark", self.birthday, "a.clark1984",
                          "example", "Boston", "Massachusetts")
        code = zip_codes(person.city, person.state)[0]
        self.assertTrue(code.startswith("0"))
        person = replace(person, residence_zip=code)
        with (patch.object(handles, "_words", return_value=("anna", "reads")),
              patch.object(handles.secrets, "randbelow", side_effect=(78, 85, 1, 1)),
              patch.object(handles.secrets, "choice", side_effect=lambda values: values[0])):
            self.assertEqual(handles.username(person, self.birthday), "annareads" + code)
        reroll = replace(person, username="annareads" + code)
        with (patch.object(handles, "_words", return_value=("anna", "clark")),
              patch.object(handles.secrets, "randbelow", side_effect=(1, 74, 1, 86, 1, 1)),
              patch.object(handles.secrets, "choice", side_effect=lambda values: values[0])):
            self.assertEqual(handles.username(reroll, self.birthday),
                             "annaclark" + area_codes(person.city, person.state, code)[0])

    def test_compact_postcode_is_complete_and_refresh_changes_stem_and_suffix(self):
        for city, region, country, code, compact in (
                ("Toronto", "Ontario", "Canada", "M5V 2T6", "M5V2T6"),
                ("London", "England", "United Kingdom", "WC1H 9AA", "WC1H9AA"),
                ("Glasgow", "Scotland", "United Kingdom", "G1 1AB", "G11AB"),
                ("Aghalee", "Northern Ireland", "United Kingdom", "BT67 0DD", "BT670DD")):
            with self.subTest(city=city):
                item = Identity("Site", "Anna", "Lee", "Clark", self.birthday, "a.clark1984",
                                "example", "Boston", "Massachusetts", city, region, country,
                                residence_zip="02116", birth_zip=code)

                def choose(values):
                    return compact if compact in values else values[0]

                # Reject an overlength suggestion as a whole, then use a shorter stem.
                with (patch.object(handles, "_words", side_effect=(
                        ("alexandra", "travels"), ("anna", "reads"))),
                      patch.object(handles.secrets, "randbelow", side_effect=(78, 74, 1, 1, 78, 85, 1, 1)),
                      patch.object(handles.secrets, "choice", side_effect=choose)):
                    username = handles.username(item, self.birthday)
                self.assertEqual(username.lower(), "annareads" + compact.lower())
                self.assertEqual(item.birth_zip, code)
                self.assertIn(code, item.summary())
                # Reject the old stem and then the old suffix, even if it ends in letters.
                with (patch.object(handles, "_words", side_effect=(
                        ("anna", "reads"), ("anna", "clark"), ("lee", "draws"))),
                      patch.object(handles.secrets, "randbelow", side_effect=(78, 78, 74, 78, 17, 1, 1)),
                      patch.object(handles.secrets, "choice", side_effect=choose)):
                    reroll = handles.username(replace(item, username=username.lower()), self.birthday)
                self.assertEqual(reroll, "lee_draws1984")

    def test_postcode_case_is_randomized_per_letter_only_in_the_username(self):
        for city, region, country, code, mixed in (
                ("Toronto", "Ontario", "Canada", "M5V 2T6", "m5V2t6"),
                ("London", "England", "United Kingdom", "WC1H 9AA", "wC1h9Aa")):
            item = replace(self.profile, birth_city=city, birth_state=region,
                           birth_country=country, birth_zip=code, residence_zip="33301")
            compact = code.replace(" ", "")
            for expected in (mixed, compact.lower(), compact):
                bits = [int(c.islower()) for c in expected if c.isalpha()]
                with (self.subTest(code=code, expected=expected),
                      patch.object(handles, "_words", return_value=("anna", "reads")),
                      patch.object(handles.secrets, "randbelow", side_effect=(78, 74, 1, 1)),
                      patch.object(handles.secrets, "choice",
                                   side_effect=lambda values: compact if compact in values else values[0]),
                      patch.object(handles.secrets, "randbits", side_effect=bits) as draw):
                    self.assertEqual(handles.username(item, self.birthday), "annareads" + expected)
                    self.assertEqual(draw.call_count, len(bits))
                    self.assertEqual(item.birth_zip, code)
                    self.assertEqual(handles.local_codes(city, region, country, code, postal=True),
                                     (compact,))

    def test_suffix_classes(self):
        with (patch.object(handles, "_random_digits", return_value="6351"),
              patch.object(handles.secrets, "randbelow", side_effect=(0, 0, 17, 91, 91))):
            self.assertEqual(handles._suffix(self.profile, ("zoe", "a", "lee"), 40, 1984), "84")
            self.assertEqual(handles._suffix(self.profile, ("zoe", "lee"), 1, 1984), "6351")
            self.assertEqual(handles._suffix(self.profile, ("zoe", "lee"), 1, 1984), "1984")
            self.assertIn(handles._suffix(self.profile, ("zoe", "ftl"), 70, 1984),
                          area_codes("Fort Lauderdale", "Florida"))
            self.assertEqual(handles._suffix(self.profile, ("zoe", "bh"), 70, 1984), "6351")
            self.assertEqual(handles._suffix(self.profile, ("quiet", "fox"), 92, 1984), "6351")

    def test_random_suffix_avoids_simple_runs_and_unrelated_years(self):
        with patch.object(handles.secrets, "randbelow", side_effect=(111, 234, 987, 1001, 3321, 4857)):
            self.assertEqual(handles._random_digits(), "5857")

    def test_regeneration_replaces_both_stem_and_suffix(self):
        person = Identity("Site", "Anna", "Lee", "Clark", self.birthday, "Anna.Lakes_8419", "example")
        with (patch.object(handles, "_words", side_effect=(("anna", "lakes"), ("anna", "c"),
                                                           ("anna", "clark"))),
              patch.object(handles, "_suffix", side_effect=("8419", "3629")),
              patch.object(handles.secrets, "choice", return_value="."),
              patch.object(handles.secrets, "randbelow", return_value=2)):
            self.assertEqual(handles.username(person, self.birthday), "anna.clark3629")

    def test_word_only_handles_require_three_parts_and_twelve_letters(self):
        person = replace(self.profile, first="Anna", middle="Jane", last="Lim")
        with (patch.object(handles, "_alias", return_value=("quiet", "lakes")),
              patch.object(handles.secrets, "randbelow", return_value=110),
              patch.object(handles.secrets, "choice", side_effect=lambda values: values[0])):
            self.assertEqual(handles.username(person, self.birthday), "anna_quietlakes")
        with (patch.object(handles, "_alias", return_value=("red", "fox")),
              patch.object(handles.secrets, "choice", side_effect=lambda values: values[0])):
            self.assertEqual(handles._word_handle(person), "")

    def test_generated_handles_have_a_distinctive_component(self):
        for person in (self.profile, replace(self.profile, city="", birth_city="")):
            for _ in range(250):
                handle = handles.username(person, self.birthday)
                self.assertTrue(9 <= len(handle) <= 20)
                if not handle[-1].isdigit():
                    self.assertRegex(handle, r"^[a-z]+[._][a-z]+$")
                    self.assertGreaterEqual(len(handles._letters(handle)), 12)
                    continue
                self.assertRegex(handle, r"^[A-Za-z]+(?:[._][A-Za-z]+)*[._]?[0-9]{2,5}$")
                number = handle[len(handle.rstrip("0123456789")):]
                if len(number) == 2:
                    self.assertEqual(number, "84")
                elif len(number) == 3:
                    self.assertIn(number, area_codes(person.city, person.state, person.residence_zip))
                elif len(number) == 5:
                    self.assertEqual(number, person.residence_zip)
                elif 1900 <= int(number) < 2100:
                    self.assertEqual(number, "1984")
