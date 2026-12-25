import unittest
from datetime import date
from unittest.mock import patch

from personaforge import careers, profiles


class CareerTests(unittest.TestCase):
    def test_only_age_eligible_training_paths_are_drawn(self):
        for age in range(21, 66):
            with self.subTest(age=age), patch.object(
                careers.secrets, "choice", side_effect=lambda choices: choices[-1]
            ) as pick:
                selected = careers.career_for(age)
                offered = pick.call_args.args[0]
                self.assertCountEqual(offered, [job for job in careers._CAREERS
                                                if job.minimum_age <= age])
                self.assertIn(selected, offered)
                self.assertIn("Fast food crew member", {job.profession for job in offered})

    def test_education_and_experience_floors(self):
        paths = {}
        for job in careers._CAREERS:
            self.assertTrue(job.profession and job.education)
            self.assertIn(job.minimum_age, range(21, 66))
            for education in job.education:
                self.assertTrue(education)
                key = (job.profession, education)
                self.assertNotIn(key, paths)
                paths[key] = job.minimum_age
                for degree, floor in (("Bachelor", 22), ("Master", 24), ("Ph.D.", 29)):
                    if education.startswith(degree):
                        self.assertGreaterEqual(job.minimum_age, floor)
        for key, floor in (
            (("Registered nurse", "Associate degree in nursing"), 21),
            (("Registered nurse", "Bachelor’s degree in nursing"), 22),
            (("Electrician", "High school diploma and apprenticeship"), 23),
            (("Librarian", "Master’s degree in library science"), 24),
            (("Attorney", "Juris Doctor (J.D.)"), 26),
            (("IT manager", "Bachelor’s degree in information systems"), 29),
            (("Family physician", "Doctor of Medicine (M.D.)"), 30),
            (("University professor", "Ph.D. in history"), 31),
        ):
            self.assertEqual(paths[key], floor)
        self.assertNotIn(("Family physician", "High school diploma"), paths)
        self.assertNotIn(("Registered nurse", "Bachelor’s degree in accounting"), paths)

    def test_completed_age_and_hobby_links_reach_profile(self):
        birthday = date(2004, 2, 29)
        job = next(c for c in careers._CAREERS if c.profession == "Baker")
        for today, expected in ((date(2026, 2, 28), 21), (date(2026, 3, 1), 22)):
            with (patch.object(profiles, "career_for", return_value=job) as choose,
                  patch.object(profiles, "_pastimes", wraps=profiles._pastimes) as pastimes):
                p = profiles.make_profile(birthday, today=today)
                choose.assert_called_once_with(expected)
                pastimes.assert_called_once_with(job.hobbies)
                self.assertEqual(p.profession, job.profession)
                self.assertIn(p.education, job.education)

    def test_every_work_hobby_has_a_companion_interest(self):
        groups = {hobby: interests for hobbies, interests in profiles._THEMES for hobby in hobbies}
        links = {hobby for job in careers._CAREERS for hobby in job.hobbies}
        self.assertIn("Coding", links)
        self.assertIn("Bread making", links)
        with patch.object(profiles.secrets, "randbelow", return_value=0):
            for hobby in links:
                with self.subTest(hobby=hobby):
                    hobbies, interests = profiles._pastimes((hobby,))
                    self.assertIn(hobby, hobbies)
                    self.assertTrue(set(interests).intersection(groups[hobby]))
                    self.assertGreaterEqual(len({groups[h] for h in hobbies}), 2)

    def test_pastimes_can_be_independent_of_profession(self):
        themes = [group for group in profiles._THEMES if "Coding" not in group[0]]
        with (patch.object(profiles.secrets, "randbelow", return_value=1),
              patch.object(profiles._RNG, "sample", return_value=themes[:3])):
            hobbies, _ = profiles._pastimes(("Coding",))
            self.assertNotIn("Coding", hobbies)

    def test_doctor_title_requires_matching_profession_and_degree(self):
        for gender, ordinary in (("Woman", ("Ms.", "Mrs.")), ("Man", ("Mr.",))):
            for job in careers._CAREERS:
                for education in job.education:
                    with self.subTest(gender=gender, job=job.profession, degree=education):
                        doctoral = education.startswith(("Ph.D.", "Doctor of "))
                        expected = ("Dr.", *ordinary) if doctoral else ordinary
                        self.assertEqual(careers.prefixes(gender, job.profession, education), expected)
                        prefix, suffix = careers.name_parts(
                            gender, job.minimum_age, job.profession, education
                        )
                        self.assertIn(prefix, expected)
                        if doctoral:
                            self.assertEqual(prefix, "Dr.")
                        self.assertIn(suffix, ("", *careers.SUFFIXES))
            for role, degree in (("Attorney", "Juris Doctor (J.D.)"),
                                 ("Dentist", "Ph.D. in history"),
                                 ("Delivery driver", "Doctor of Medicine (M.D.)"),
                                 ("Family physician", ""), ("", "Ph.D. in physics")):
                self.assertEqual(careers.prefixes(gender, role, degree), ordinary)

    def test_family_suffixes_and_courtesy_titles(self):
        self.assertEqual(set(careers.SUFFIXES), {"Jr.", "Sr.", "II", "III", "IV"})
        role = ("Barista", "High school diploma")
        with patch.object(careers.secrets, "randbelow", return_value=99):
            self.assertEqual(careers.name_parts("Woman", 40, *role), ("Ms.", ""))
            self.assertEqual(careers.name_parts("Man", 65, *role), ("Mr.", ""))
        with (patch.object(careers.secrets, "randbelow", return_value=0),
              patch.object(careers.secrets, "choice", side_effect=lambda options: options[-1]) as pick):
            for gender, expected in (("Man", "Mr."), ("Woman", "Mrs.")):
                prefix, suffix = careers.name_parts(gender, 44, *role)
                self.assertEqual(prefix, expected)
                self.assertNotEqual(suffix, "Sr.")
                self.assertEqual(set(pick.call_args.args[0]), set(careers.SUFFIXES) - {"Sr."})
                self.assertEqual(careers.name_parts(gender, 45, *role), (expected, "Sr."))

    def test_profile_applies_birthplace_suffix_rules(self):
        places = (("Seattle", "Washington", "United States"),
                  ("Toronto", "Ontario", "Canada"), ("Manila", "Metro Manila", "Philippines"),
                  ("Guadalajara", "Jalisco", "Mexico"), ("Lyon", "Auvergne-Rhône-Alpes", "France"))
        for place in places:
            with (self.subTest(place=place),
                  patch.object(profiles, "_origin", return_value=place),
                  patch.object(profiles, "name_parts", return_value=("Mr.", "Jr."))):
                p = profiles.make_profile(date(1990, 3, 10), today=date(2026, 12, 25))
                expected = "Jr." if place[2] in ("United States", "Canada", "Philippines") else ""
                self.assertEqual(p.suffix, expected)
