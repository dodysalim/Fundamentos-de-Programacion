import unittest
from fundamentos import summarize


class SummaryTests(unittest.TestCase):
    def test_summary(self):
        self.assertEqual(summarize([5, 12, 18, 20]), {"count": 4, "min": 5, "max": 20, "mean": 13.75})

    def test_single(self):
        self.assertEqual(summarize([-1])["mean"], -1)

    def test_empty(self):
        with self.assertRaises(ValueError):
            summarize([])


if __name__ == "__main__":
    unittest.main()
