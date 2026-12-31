"""A seed's status spelling must not silently change the answer."""
import unittest

from ofac50.engine import InputError, Seed, Stake, evaluate

STAKES = [Stake("X", "A", 100)]


class SeedStatusTests(unittest.TestCase):
    def test_case_and_spaces_still_seed_the_rule(self):
        for status in ("blocked", "Blocked", "BLOCKED", " blocked "):
            with self.subTest(status=status):
                self.assertEqual(evaluate([Seed("X", status=status)], STAKES)["A"].status, "blocked")

    def test_other_designations_still_do_not_seed(self):
        result = evaluate([Seed("X", status="directive")], STAKES)
        self.assertEqual(result["A"].status, "not_blocked")

    def test_missing_status_value_is_rejected(self):
        for status in (None, "", "   ", 1):
            with self.subTest(status=status), self.assertRaises(InputError):
                evaluate([Seed("X", status=status)], STAKES)


if __name__ == "__main__":
    unittest.main()
