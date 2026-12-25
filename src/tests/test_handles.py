import unittest
from dataclasses import replace
from datetime import date
from unittest.mock import patch

from personaforge import handles, profiles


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
            self.assertEqual(handles.username(self.profile, self.birthday), "ZAL_Sketches")

    def test_long_handles_are_redrawn_in_full(self):
        draws = (("christopher", "crosswords"), ("zoe", "draws"))
        with (patch.object(handles, "_words", side_effect=draws),
              patch.object(handles.secrets, "randbelow", side_effect=(78, 99, 5, 78, 99, 5)),
              patch.object(handles.secrets, "choice", side_effect=lambda values: values[0])):
            self.assertEqual(handles.username(self.profile, self.birthday), "zoe_draws")
