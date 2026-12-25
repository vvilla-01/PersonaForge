import unittest
from unittest.mock import patch

from personaforge import profiles, us_names


class USNameTests(unittest.TestCase):
    def test_all_state_and_decade_pools(self):
        states = {state for _, state, _ in profiles._US}
        self.assertEqual(len(states), 50)
        self.assertEqual(set(us_names._TABLES), {
            (gender, decade) for gender in ("Woman", "Man")
            for decade in range(1960, 2001, 10)
        })
        distinct = set()
        for (gender, decade), (names, masks) in us_names._TABLES.items():
            self.assertEqual(set(masks), states)
            self.assertGreaterEqual(len(set(masks.values())), 45)
            self.assertEqual(names, sorted(set(names)))
            for state in states:
                common = set(us_names._pool(state, gender, decade, True))
                full = set(us_names._pool(state, gender, decade, False))
                self.assertEqual(len(common), 36)
                self.assertEqual(len(full), 144)
                self.assertLess(common, full)
                self.assertIn(us_names.first_name(state, gender, decade), full)
                distinct.update(full)
        self.assertGreater(len(distinct), 1200)
        self.assertTrue(all(name.isascii() and name.isalpha() and name.istitle()
                            for name in distinct))
        self.assertTrue(distinct.isdisjoint({"Baby", "Infant", "Unknown", "Notnamed", "Unnamed"}))

    def test_periods_and_clamping(self):
        def pool(year):
            return us_names._pool("Texas", "Woman", year, False)

        self.assertEqual(pool(1880), pool(1960))
        self.assertEqual(pool(1960), pool(1969))
        self.assertNotEqual(pool(1969), pool(1970))
        self.assertEqual(pool(2000), pool(2005))
        self.assertEqual(pool(2005), pool(2100))
        self.assertIn("Deborah", pool(1960))
        self.assertIn("Madison", pool(2005))
        self.assertNotIn("Madison", pool(1960))

    def test_common_and_full_draws_use_state_of_birth(self):
        for draw, common in ((0, True), (3, False)):
            expected = us_names._pool("California", "Man", 1999, common)
            with (patch.object(us_names.secrets, "randbelow", return_value=draw),
                  patch.object(us_names.secrets, "choice", side_effect=lambda values: values[-1]) as pick):
                self.assertEqual(us_names.first_name("California", "Man", 1999), expected[-1])
                pick.assert_called_once_with(expected)
