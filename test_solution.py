import unittest

from solution import minimum_coins


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(minimum_coins([1, 3, 4], 6), 2)

    def test_case_2(self):
        self.assertEqual(minimum_coins([2], 3), -1)
        self.assertEqual(minimum_coins([], 0), 0)


if __name__ == "__main__":
    unittest.main()
