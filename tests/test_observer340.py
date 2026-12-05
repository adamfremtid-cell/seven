import unittest
from hashlib import sha256
from seven.observer340 import observe

class ObserverTests(unittest.TestCase):
    def test_clean_is_not_verified(self):
        result = observe("x = 1")
        self.assertEqual(result.verification, "UNKNOWN")
        self.assertEqual(result.findings, ())
        self.assertEqual(result.source_sha256, sha256(b"x = 1").hexdigest())
        self.assertGreaterEqual(result.elapsed_ns, 0)

    def test_finding_is_recorded(self):
        result = observe("x / 0")
        self.assertEqual(result.findings[0].rule, "E006")
        self.assertEqual(result.to_dict()["verification"], "UNKNOWN")

    def test_source_identity(self):
        self.assertNotEqual(observe("x=1").source_sha256, observe("x=2").source_sha256)
