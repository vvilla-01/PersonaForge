import string
import unittest
from datetime import date
from unittest.mock import patch

from personaforge import identity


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
        self.assertNotIn("Service", identity.generate().summary())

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

    def test_password_rejects_missing_classes(self):
        valid = "aB3!éÜ" + "x" * 22
        for missing in ("a", "B", "3", "!", "é", "Ü"):
            invalid = valid.replace("x", "a").replace(missing, "7" if missing == "a" else "a")
            with self.subTest(missing=missing), patch.object(
                identity.secrets, "choice", side_effect=invalid + valid
            ):
                self.assertEqual(identity._password(), valid)

    def test_generated_fields(self):
        today = date(2026, 12, 25)
        for _ in range(500):
            entry = identity.generate("  Library  ", today=today)
            self.assertEqual(entry.service, "Library")
            self.assertEqual(len(entry.full_name.split()), 3)
            self.assertNotEqual(entry.first, entry.middle)
            self.assertIn(age(entry.birthday, today), range(21, 66))
            self.assertRegex(entry.username, r"^[a-z]{6,10}[0-9]{6}$")
            password = entry.password
            self.assertEqual(len(password), 28)
            self.assertTrue(password.isprintable())
            self.assertFalse(any(c.isspace() for c in password))
            for group in (string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation):
                self.assertFalse(set(password).isdisjoint(group))
            self.assertGreaterEqual(sum(c >= "\x80" for c in password), 2)
            self.assertEqual(password.encode("latin-1").decode("latin-1"), password)
            self.assertNotIn(password, entry.summary())


if __name__ == "__main__":
    unittest.main()
