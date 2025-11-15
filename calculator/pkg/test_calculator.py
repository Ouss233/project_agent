import unittest
from pkg.calculator import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_evaluate_addition(self):
        self.assertEqual(self.calculator.evaluate("2 + 3"), 5)

    def test_evaluate_subtraction(self):
        self.assertEqual(self.calculator.evaluate("5 - 2"), 3)

    def test_evaluate_multiplication(self):
        self.assertEqual(self.calculator.evaluate("4 * 3"), 12)

    def test_evaluate_division(self):
        self.assertEqual(self.calculator.evaluate("8 / 2"), 4)

    def test_evaluate_precedence(self):
        self.assertEqual(self.calculator.evaluate("2 + 3 * 4"), 14)

    def test_evaluate_complex(self):
        self.assertEqual(self.calculator.evaluate("10 / 2 - 1 + 3 * 2"), 10)

    def test_evaluate_empty_expression(self):
        self.assertIsNone(self.calculator.evaluate(""))

    def test_evaluate_invalid_token(self):
        with self.assertRaises(ValueError):
            self.calculator.evaluate("2 + a")

    def test_evaluate_invalid_expression(self):
        with self.assertRaises(ValueError):
            self.calculator.evaluate("2 + ")

if __name__ == '__main__':
    unittest.main()
