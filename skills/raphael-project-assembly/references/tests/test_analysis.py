import unittest
from analysis import average


class AnalysisTests(unittest.TestCase):
    def test_measurements_exclude_missing_and_keep_zero(self):
        self.assertEqual(average([0, 10, None]), 5)
