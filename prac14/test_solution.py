
import unittest
from solution import calculate


class CalculatorTests(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(calculate(10, 5, "+"), 15)

    def test_subtraction(self):
        self.assertEqual(calculate(10, 5, "-"), 5)

    def test_multiplication(self):
        self.assertEqual(calculate(10, 5, "*"), 50)

    def test_division(self):
        self.assertEqual(calculate(10, 5, "/"), 2)

    def test_zero(self):
        self.assertEqual(calculate(0, 5, "+"), 5)

    def test_negative_numbers(self):
        self.assertEqual(calculate(-10, 5, "+"), -5)

    def test_decimal_numbers(self):
        self.assertAlmostEqual(calculate(5.5, 2, "*"), 11.0)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(10, 0, "/")

    def test_unknown_operation(self):
        with self.assertRaises(ValueError):
            calculate(10, 5, "%")

    def test_operation_with_spaces(self):
        self.assertEqual(calculate(10, 5, " + "), 15)


if __name__ == "__main__":
    unittest.main(verbosity=2)
