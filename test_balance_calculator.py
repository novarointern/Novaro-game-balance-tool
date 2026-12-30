import unittest

from balance_calculator import calculate_progression


class BalanceCalculatorTests(unittest.TestCase):
    def test_rounds_up_to_whole_actions(self):
        result = calculate_progression(target=750, reward=85)
        self.assertEqual(result["actions"], 9)
        self.assertEqual(result["earned"], 765)
        self.assertEqual(result["extra"], 15)

    def test_calculates_time(self):
        result = calculate_progression(target=100, reward=25, seconds_per_action=4)
        self.assertEqual(result["actions"], 4)
        self.assertEqual(result["duration_seconds"], 16)

    def test_zero_target(self):
        result = calculate_progression(target=0, reward=10)
        self.assertEqual(result["actions"], 0)

    def test_rejects_zero_reward(self):
        with self.assertRaises(ValueError):
            calculate_progression(target=100, reward=0)


if __name__ == "__main__":
    unittest.main()
