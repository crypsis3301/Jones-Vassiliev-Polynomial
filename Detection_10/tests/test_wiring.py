import json
import unittest

from math_explorer.rencheck import BASIS, _block, _expand
from math_explorer.wiring import (
    CYCLIC, IDENTITY4, _caps, _cross, _evaluate, _reorder, _unit, run,
)


class WiringTests(unittest.TestCase):
    def test_cap_sets_and_search(self):
        self.assertEqual(len({frozenset(c) for c in _caps()}), 28)
        result = run()
        self.assertEqual(json.loads(json.dumps(result)), result)
        self.assertEqual(result["cap_sets"], 28)
        self.assertEqual(result["one_cap_each_edge"], 9)
        rows = result["by_length"]
        self.assertEqual([r["cases"] for r in rows], [28, 448, 7168])
        self.assertEqual([r["closed"] for r in rows], [6, 48, 1248])
        self.assertEqual([r["units"] for r in rows], [0, 0, 32])
        self.assertEqual(len(result["hits"]), 32)
        for hit in result["hits"]:
            self.assertEqual(hit["circles"], 0)
            self.assertEqual(hit["physical"], hit["diagram"])
            self.assertEqual((hit["power"], hit["coeff"]), (0, 1))

    def test_separated_caps_and_crossing_inverses(self):
        vector = {_reorder(m, CYCLIC): p for m, p in _expand(_block(IDENTITY4)).items()}
        for i in range(1, 9):
            self.assertEqual(_cross(_cross(vector, i), -i), vector)
        for i in range(3):
            for j in range(3):
                baseline = _expand(_block(BASIS[j]), i)
                expected = {_reorder(m, (0, 1, 3, 2)): p for m, p in baseline.items()}
                caps = ((j, j + 1), (6 - i, 7 - i))
                self.assertEqual(_evaluate(vector, caps), expected)

    def test_framing(self):
        m = (1, 0, 3, 2)
        self.assertTrue(_unit({m: {-3: -1}}))
        self.assertFalse(_unit({m: {-3: 1}}))
        self.assertFalse(_unit({m: {1: 1}}))
        self.assertFalse(_unit({m: {0: 1, 6: 1}}))
        self.assertFalse(_unit({m: {0: 1}, (3, 2, 1, 0): {0: 1}}))
