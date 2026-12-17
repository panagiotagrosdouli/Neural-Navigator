import unittest
from neural_navigator.learned import Intent,resolve,benchmark
class TestAdvanced(unittest.TestCase):
    def test_negative_guard(self):
        with self.assertRaises(ValueError):
            resolve("do not go to lab",[("lab",(1,0))],(0,0),(2,2),model=Intent().fit())
    def test_ambiguity(self):
        with self.assertRaises(ValueError):
            resolve("go to lab",[("lab",(1,0)),("lab",(1,1))],(0,0),(2,2))
    def test_training(self):
        m=Intent().fit()
        self.assertGreater(m.predict("go to"),m.predict("do not go to"))
    def test_repeatable(self):
        self.assertEqual(benchmark(1,10),benchmark(1,10))
