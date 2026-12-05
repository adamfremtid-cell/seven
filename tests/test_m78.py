import unittest
from graphlib import CycleError
from seven.m78 import Node, run

class RuntimeTests(unittest.TestCase):
    def test_dag(self):
        records = run([Node("c", "+", ("a", "b")), Node("a", "literal", literal="1/3"), Node("b", "literal", literal="1/6")])
        self.assertEqual(records[-1].value, "1/2")
        self.assertEqual(records[-1].status, "EXECUTED")
    def test_cycle(self):
        with self.assertRaises(CycleError):
            run([Node("a", "+", ("a", "a"))])
    def test_missing(self):
        with self.assertRaises(ValueError):
            run([Node("a", "+", ("b", "c"))])
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            run([Node("a", "literal", literal="1")]*2)
    def test_failure(self):
        records = run([Node("a", "literal", literal="1/0"), Node("b", "+", ("a", "a")), Node("c", "literal", literal="2")])
        self.assertEqual({r.id:r.status for r in records}, {"a":"ERROR","b":"BLOCKED","c":"EXECUTED"})
