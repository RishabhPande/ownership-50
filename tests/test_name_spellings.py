import unittest

from ofac50.engine import InputError, Seed, Stake, evaluate


class NameSpellings(unittest.TestCase):
    def test_near_identical_spellings_are_rejected(self):
        for other in ("BLOCKED CO", "Blocked Co ", "Blocked  Co", "Blocked\u00a0Co"):
            with self.subTest(other=other), self.assertRaisesRegex(InputError, "one spelling"):
                evaluate([Seed("Blocked Co")], [Stake(other, "Target", 60)])

    def test_split_stakes_are_not_silently_cleared(self):
        stakes = [Stake("X", "Target", 30), Stake("Y", "target", 30)]
        with self.assertRaisesRegex(InputError, "one spelling"):
            evaluate([Seed("X"), Seed("Y")], stakes)

    def test_different_names_still_evaluate(self):
        result = evaluate([Seed("Blocked Co")], [Stake("Blocked Co", "Blocked Company", 60)])
        self.assertEqual(result["Blocked Company"].status, "blocked")


if __name__ == "__main__":
    unittest.main()
