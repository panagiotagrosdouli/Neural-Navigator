import unittest
from neural_navigator import ground, route, trial
class TestAlgorithm(unittest.TestCase):
    def test_ambiguous(self):
        with self.assertRaises(ValueError):
            ground("find mug",[("mug",(0,0)),("mug",(1,1))])
    def test_detour(self):
        self.assertEqual(len(route((0,0),(2,0),(3,2),{(1,0)})),5)
    def test_no_route(self):
        self.assertIsNone(route((0,0),(2,0),(3,1),{(1,0)}))
