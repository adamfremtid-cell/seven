import unittest
from seven.hawk_alpha import analyze

class DataflowTests(unittest.TestCase):
    def test_versions(self):
        graph = analyze("x = a + 1\nx = x * 2\ny = x + a")
        self.assertEqual(graph.unresolved_inputs, ("a",))
        self.assertEqual(graph.nodes[1].dependencies, ("x@1",))
        self.assertEqual(graph.nodes[2].dependencies, ("a@0", "x@2"))
    def test_unsupported(self):
        for source in ["if x: y = 1", "x = f()", "x = [i for i in a]"]:
            with self.subTest(source=source):
                with self.assertRaises(ValueError):
                    analyze(source)
    def test_empty(self):
        self.assertEqual(analyze("").nodes, ())
