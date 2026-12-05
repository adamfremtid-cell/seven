import unittest
from seven.ultra_eye import detect

class DetectorTests(unittest.TestCase):
    def test_rules(self):
        cases = {
            "E001": "def :",
            "E002": "try:\n pass\nexcept:\n pass",
            "E003": "eval('1')",
            "E004": "def f(x=[]): pass",
            "E005": "x is 42",
            "E006": "x / 0",
        }
        for rule, source in cases.items():
            with self.subTest(rule=rule):
                self.assertIn(rule, {f.rule for f in detect(source)})
    def test_clean(self):
        self.assertEqual(detect("def f(x=None): return x"), [])
