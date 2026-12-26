"""Profile phrases are optional and must match the current draft."""

from dataclasses import replace
from datetime import date
import unittest
from unittest.mock import patch

from personaforge import handles, identity, phrases


class CombinationTests(unittest.TestCase):
    person = identity.Identity(
        "service-canary", "Ava", "Claire", "Reed", date(1972, 5, 4), "", "secret-canary",
        gender="Woman", prefix="Ms.", suffix="Jr.", city="Boston", state="Massachusetts",
        residence_zip="02116", birth_city="Seattle", birth_state="Washington",
        birth_country="United States", birth_zip="98103", profession="Software developer",
        education="Bachelor’s degree in computer science", hobbies=("Coding", "Baking", "Reading"),
        interests=("Open source", "Desserts", "Science fiction"),
    )

    def candidates(self, person):
        # Record every available alternative without relying on random coverage.
        found = {}

        def inspect(seq):
            if isinstance(seq[0], phrases.Combination):
                for item in seq:
                    found.setdefault(item.kind, set()).add(item.words)
            return seq[0]

        with patch.object(handles.secrets, "choice", side_effect=inspect):
            handles._combined(person)
        return found

    def test_patterns_follow_the_current_person(self):
        expected = {
            "local": ("ava", "codes", "bos"),
            "title": ("ms", "reed", "reads"),
            "suffix": ("reed", "jr", "bakes"),
            "by": ("code", "by", "ava", "r"),
            "with": ("bake", "with", "ar"),
            "pair": ("ava", "reads", "scifi"),
            "role": ("the", "baking", "dev"),
            "study": ("ava", "cs", "grad"),
            "route": ("sea", "to", "bos", "ava"),
            "interests": ("books", "and", "code", "ar"),
        }
        options = self.candidates(self.person)
        self.assertEqual(options.keys(), expected.keys())
        for kind, words in expected.items():
            self.assertIn(words, options[kind])
        self.assertNotIn(("the", "coding", "dev"), options["role"])
        self.assertEqual(options, self.candidates(replace(
            self.person, service="another website", password="other password")))

    def test_missing_and_unrecognized_values_are_skipped(self):
        legacy = identity.Identity("example", "Ann", "Lou", "Li", self.person.birthday, "", "")
        self.assertIsNone(handles._combined(legacy))
        unknown = replace(legacy, hobbies=("Unlisted activity",), interests=("Other",),
                          profession="Unlisted", education="Bachelor’s degree in something",
                          city="Unknown", state="Nowhere", prefix="Dr.", suffix="Esq.")
        self.assertIsNone(handles._combined(unknown))
        for changes, excluded in (
            (dict(suffix="", prefix="Dr."), {"title", "suffix"}),
            (dict(education="High school diploma"), {"study"}),
            (dict(profession="Baker"), {"study"}),
            (dict(city=""), {"local", "route"}),
            (dict(birth_city="Boston", birth_state="Massachusetts", birth_zip="02116"), {"route"}),
            (dict(hobbies=("Reading",), interests=("Fantasy",)), {"interests"}),
            (dict(hobbies=("Reading",), interests=("Jazz",)), {"pair"}),
            (dict(hobbies=("Piano",), interests=("Science fiction",)), {"pair"}),
        ):
            with self.subTest(changes=changes):
                self.assertTrue(excluded.isdisjoint(self.candidates(replace(self.person, **changes))))

    def test_catalog_terms_are_known_and_safe(self):
        hobbies = {h for group, _ in phrases.THEMES for h in group}
        interests = {i for _, group in phrases.THEMES for i in group}
        self.assertLessEqual(phrases._ACTIVITIES.keys(), hobbies)
        self.assertLessEqual(phrases._TOPICS.keys(), hobbies | interests)
        self.assertLessEqual(phrases._ROLES.keys(), handles._PROFESSIONS.keys())
        words = list(phrases._ROLES.values()) + list(phrases._TOPICS.values())
        for activity in phrases._ACTIVITIES.values():
            words.extend(word for word in activity if word)
        for group, verb, objects in phrases._PAIRS:
            self.assertLessEqual(set(group), hobbies)
            self.assertLessEqual(objects.keys(), interests)
            words.extend((verb, *objects.values()))
        for word in words:
            self.assertRegex(word, r"^[a-z]+$")

    def test_refresh_retries_repeated_stems_and_endings(self):
        person = replace(self.person, username="AvaReads_SciFi72")
        repeat = phrases.Combination("pair", ("ava", "reads", "scifi"), 1)
        local = phrases.Combination("local", ("ava", "runs", "bos"), 2)
        with (patch.object(handles, "_combined", side_effect=[repeat, local, local]),
              patch.object(handles.secrets, "randbelow", side_effect=[120, 121, 1, 159, 0, 5421, 1]),
              patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[-1])):
            self.assertEqual(identity.new_username(person), "avaruns.bos6421")
        self.assertEqual(person.username, "AvaReads_SciFi72")

    def test_long_phrases_keep_complete_words(self):
        phrase = phrases.Combination("interests", ("coffee", "and", "guitars", "acr"), 3)
        with patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[0]):
            self.assertEqual(handles._phrase_handle(phrase, 1972, ""), "coffeeandguitars_acr")

    def test_number_free_and_capitalized_forms(self):
        phrase = phrases.Combination("pair", ("mia", "reads", "scifi"), 1)
        with (patch.object(handles.secrets, "choice", side_effect=lambda seq: seq[-1]),
              patch.object(handles.secrets, "randbelow", side_effect=[1, 0, 1, 0])):
            self.assertEqual(handles._phrase_handle(phrase, 1994, ""), "mia.readsscifi")
            self.assertEqual(handles._phrase_handle(phrase, 1994, ""), "Mia.ReadsScifi94")
