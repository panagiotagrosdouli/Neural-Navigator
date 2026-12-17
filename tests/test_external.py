import unittest
from neural_navigator.external_eval import evaluate
class TestExternal(unittest.TestCase):
    def test_coverage(self):
        r=evaluate([{"scan":"x","instructions":["go to lab","turn left then walk","go to the red door"]}])
        self.assertEqual(r["supported_prefix"],2)
        self.assertEqual(r["single_token_target_syntax"],1)
