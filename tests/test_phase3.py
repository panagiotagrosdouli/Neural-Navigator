import unittest
from neural_navigator.guarded import guarded,benchmark
from neural_navigator.learned import Intent
class TestPhase3(unittest.TestCase):
    def test_composite_rejected(self):
        with self.assertRaises(ValueError): guarded("go to then find lab",Intent().fit())
    def test_unreachable(self):
        with self.assertRaises(ValueError): guarded("go to storage",Intent().fit())
    def test_ambiguity(self):
        with self.assertRaises(ValueError): guarded("go to mug",Intent().fit())
    def test_repeat(self):
        self.assertEqual(benchmark(1,10),benchmark(1,10))
