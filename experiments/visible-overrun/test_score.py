import unittest

from score import compare, flags


class TestReturns(unittest.TestCase):
    def test_strict(self):
        self.assertEqual(flags(4, 5, 6), (True, True))
        self.assertEqual(flags(4, 4, 6), (False, True))
        self.assertEqual(flags(4, 5, 4), (True, False))

    def test_fixed_margins(self):
        # One hit, one false alarm, one correct rejection.
        self.assertEqual(compare([(1, 1), (1, 0), (0, 0)]), (1, 0, 2, -2, 1))
        self.assertEqual(compare([(0, 1), (0, 0)]), (0, 0, 0, 0, 0))


if __name__ == "__main__":
    unittest.main()
