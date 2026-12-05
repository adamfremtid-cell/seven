import unittest
from fractions import Fraction
from seven.hawk_beta import calculate

class ArithmeticTests(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(calculate("1/3 + 1/6"), Fraction(1, 2))
        self.assertEqual(calculate("-(2+3)*4"), Fraction(-20))
        self.assertEqual(calculate("2/3/4"), Fraction(1, 6))
    def test_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate("1/0")
    def test_reject(self):
        for expression in ["eval('1')", "2**100", "True", "x+1", "0.1", "[1]", "1"*4097]:
            with self.subTest(expression=expression[:20]):
                with self.assertRaises(ValueError):
                    calculate(expression)
