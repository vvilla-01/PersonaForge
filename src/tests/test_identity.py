import string
import unittest
from datetime import date
from unittest.mock import patch

from personaforge import careers, handles, identity


def age(born, today):
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))


class IdentityTests(unittest.TestCase):
    def test_summary_separates_password_and_includes_username(self):
        entry = identity.Identity(
            "My shop", "Alma", "Marie", "Baker", date(1997, 2, 1),
            "bluemoon123456", "never-on-this-clipboard",
        )
        self.assertEqual(entry.full_name, "Alma Marie Baker")
        self.assertEqual(entry.summary().splitlines(), [
            "Service — My shop",
            "Name — Alma Marie Baker",
            "Birthday — 1997-02-01",
            "Username — bluemoon123456",
        ])
        self.assertNotIn(entry.password, repr(entry))
        self.assertNotIn("Service — ", identity.generate().summary())

    def test_summary_preserves_full_name_and_keeps_credentials_separate(self):
        entry = identity.Identity(
            "Book club", "Rafael", "Andrés", "García Pérez", date(1983, 5, 6),
            "rafael_reads206", "never-on-this-clipboard",
            city="Seattle", state="Washington", birth_city="San Antonio",
            birth_state="Texas", birth_country="United States", gender="Man", pronouns="he/him",
            prefix="Dr.", suffix="III", profession="University professor",
            education="Ph.D. in history", hobbies=("Reading", "Cycling"),
            interests=("Poetry", "Sports history"),
        )
        self.assertEqual(entry.full_name, "Dr. Rafael Andrés García Pérez III")
        self.assertEqual(entry.summary().splitlines(), [
            "Service — Book club",
            "Name — Dr. Rafael Andrés García Pérez III",
            "Birthday — 1983-05-06",
            "Gender — Man",
            "Pronouns — he/him",
            "Residence — Seattle, Washington",
            "Birthplace — San Antonio, Texas, United States",
            "Profession — University professor",
            "Education — Ph.D. in history",
            "Hobbies — Reading, Cycling",
            "Interests — Poetry, Sports history",
            "Username — rafael_reads206",
        ])
        self.assertNotIn("Ph.D.", entry.full_name)
        self.assertNotIn(entry.password, entry.summary())
        self.assertNotIn(entry.password, repr(entry))

    def test_service(self):
        self.assertEqual(identity.clean_service("   "), "")
        self.assertEqual(identity.clean_service("  Café & 家  "), "Café & 家")
        self.assertEqual(identity.clean_service("a" * 100), "a" * 100)
        for invalid in ("a" * 101, "x\r", "x\ny", "\t", "x\0", "\u202e", "\u200b", "\u2028"):
            with self.subTest(value=invalid), self.assertRaises(ValueError):
                identity.generate(invalid)

    def test_age_boundaries(self):
        cases = (
            (date(2026, 12, 31), date(1961, 1, 1), date(2005, 12, 31)),
            (date(2024, 2, 29), date(1958, 3, 1), date(2003, 2, 28)),
            (date(2026, 2, 28), date(1960, 2, 29), date(2005, 2, 28)),
            (date(2025, 2, 28), date(1959, 3, 1), date(2004, 2, 28)),
            (date(2025, 3, 1), date(1959, 3, 2), date(2004, 3, 1)),
        )
        for today, oldest, youngest in cases:
            with self.subTest(today=today):
                with patch.object(identity.secrets, "randbelow", return_value=0):
                    self.assertEqual(identity._birthday(today), youngest)
                with patch.object(identity.secrets, "randbelow", side_effect=lambda n: n - 1):
                    self.assertEqual(identity._birthday(today), oldest)
                self.assertEqual(age(oldest, today), 65)
                self.assertEqual(age(youngest, today), 21)

    def test_profile_uses_the_same_date_as_the_birthday_draw(self):
        today = date(2026, 2, 28)
        birthday = date(2004, 2, 29)
        with (patch.object(identity, "_birthday", return_value=birthday) as draw,
              patch.object(identity, "make_profile", wraps=identity.make_profile) as profile):
            entry = identity.generate(today=today)
            draw.assert_called_once_with(today)
            profile.assert_called_once_with(birthday, today=today)
            self.assertEqual(entry.birthday, birthday)

    def test_password_rejects_missing_classes(self):
        valid = "aB3!éÜ" + "x" * 26
        for missing in ("a", "B", "3", "!", "é", "Ü"):
            invalid = valid.replace("x", "a").replace(missing, "7" if missing == "a" else "a")
            with self.subTest(missing=missing), patch.object(
                identity.secrets, "choice", side_effect=invalid + valid
            ):
                self.assertEqual(identity.new_password(), valid)

    def test_uniform_password_draws_and_utf8_limit(self):
        alphabet = identity._ALPHABET
        self.assertEqual(len(set(alphabet)), len(alphabet))
        self.assertEqual(len(alphabet), 156)
        self.assertTrue(all(c.isprintable() and not c.isspace() for c in alphabet))
        for char in alphabet:
            candidate = "éA2!ay" + char * 25 + "Ü"
            with patch.object(identity.secrets, "choice", side_effect=candidate) as choose:
                self.assertEqual(identity.new_password(), candidate)
                self.assertEqual(choose.call_count, 32)
                self.assertTrue(all(call.args == (alphabet,) for call in choose.call_args_list))
            self.assertLessEqual(len(candidate.encode("utf-8")), 64)

    def test_username_uses_distinct_personal_and_unrelated_styles(self):
        p = identity.Identity("Test", "Zoë", "Áine", "Sørensen", date(2003, 5, 8),
                              "zoe03", "example", "New York", "New York", "Montréal",
                              "Quebec", "Canada", ("Running",), ("Jazz",), "Woman")
        self.assertEqual(handles._number(2003, 0), "03")
        self.assertEqual(handles._number(1984, 17), "1984")
        self.assertEqual(handles._number(1984, 90), "")
        with patch.object(handles.secrets, "choice", side_effect=lambda values: values[0]):
            self.assertEqual(handles._words(p, 0), ("zoe", "sorensen"))
            self.assertEqual(handles._words(p, 78), ("zoe", "runs"))
            self.assertEqual(handles._words(p, 95), ("blue", "fox"))
            for born, place in ((0, "nyc"), (1, "montreal")):
                with patch.object(handles.secrets, "randbelow", return_value=born):
                    self.assertIn(place, handles._words(p, 67))
        with patch.object(handles.secrets, "choice", side_effect=lambda values: values[-1]):
            self.assertEqual(handles._words(p, 40), ("zoe", "aine", "s"))
        with patch.object(identity, "username", side_effect=["Zoe03", "newname"]):
            self.assertEqual(identity.new_username(p), "newname")

    def test_generated_fields(self):
        today = date(2026, 12, 25)
        paths = {(role.profession, education): role
                 for role in careers._CAREERS for education in role.education}
        for _ in range(500):
            entry = identity.generate("  Library  ", today=today)
            self.assertEqual(entry.service, "Library")
            self.assertTrue(entry.first and entry.middle and entry.last)
            expected_name = f"{entry.prefix} {entry.first} {entry.middle} {entry.last}"
            if entry.suffix:
                expected_name += f" {entry.suffix}"
            self.assertEqual(entry.full_name, expected_name)
            self.assertNotEqual(entry.first, entry.middle)
            years = age(entry.birthday, today)
            self.assertIn(years, range(21, 66))
            self.assertIn(entry.gender, ("Woman", "Man"))
            path = paths[entry.profession, entry.education]
            self.assertGreaterEqual(years, path.minimum_age)
            self.assertTrue(any(h in entry.hobbies and i in entry.interests
                                for h, i in path.pairings))
            self.assertIn(entry.prefix, careers.prefixes(
                entry.gender, entry.profession, entry.education
            ))
            self.assertIn(entry.suffix, ("", *careers.SUFFIXES))
            if years < 45:
                self.assertNotEqual(entry.suffix, "Sr.")
            if entry.suffix:
                self.assertIn(entry.birth_country, ("United States", "Canada", "Philippines"))
            self.assertRegex(entry.username, r"^[A-Za-z][A-Za-z0-9]*(?:[._][A-Za-z0-9]+)*$")
            self.assertIn(len(entry.username), range(9, 21))
            for value in (entry.full_name, entry.gender, entry.pronouns, entry.residence,
                          entry.birthplace, entry.profession, entry.education,
                          *entry.hobbies, *entry.interests, entry.username):
                self.assertTrue(value)
                self.assertIn(value, entry.summary())
            password = entry.password
            self.assertEqual(len(password), 32)
            self.assertTrue(password.isprintable())
            self.assertFalse(any(c.isspace() for c in password))
            for group in (string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation):
                self.assertFalse(set(password).isdisjoint(group))
            self.assertGreaterEqual(sum(c >= "\x80" for c in password), 2)
            self.assertEqual(password.encode("latin-1").decode("latin-1"), password)
            self.assertNotIn(password, entry.summary())


if __name__ == "__main__":
    unittest.main()
