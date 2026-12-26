import json
import unittest
from collections import Counter

from math_explorer.rencheck import (
    BASIS, IDENTITY, TURNBACK, WORD, _block, _expand, _jet, run,
)


class RenTests(unittest.TestCase):
    def test_all_pairs(self):
        result = run()
        self.assertEqual(json.loads(json.dumps(result)), result)
        self.assertEqual(result["word"], [-2, 1, 1, 1, -2, 4, -5, -5, -5, 4])
        self.assertEqual(result["pairs"], 25)
        self.assertTrue(result["four_through_zero"])
        for i in range(5):
            for j in range(5):
                with self.subTest(row=i, column=j):
                    h = int(max(i, j) < 3 and abs(i - j) == 1)
                    self.assertEqual(result["F"][i][j], 0)
                    self.assertEqual(result["DF"][i][j], 2 * h)
                    self.assertEqual(result["G"][i][j], 4 * h)

    def test_exact_entries_and_derivative(self):
        self.assertEqual(_jet({-2: -1, 2: -1}), (0, 1))
        states = _block(BASIS[0])
        self.assertEqual(sum(states.values()), 2 ** len(WORD))
        # Here F(a) vanishes, while F itself and G(a) are nonzero.
        self.assertEqual(_expand(states, 1), {
            IDENTITY: {-10: 1, -6: -1, 6: -1, 10: 1},
            TURNBACK: {-8: 1, -4: -2, 0: 3, 4: -2, 8: 1},
        })
        self.assertEqual(_expand(states, 4), {TURNBACK: {-2: -1, 2: -1}})

    def test_braid_relations_and_empty_block(self):
        for x in BASIS:
            empty = {x: {-2: -1, 2: -1}}
            self.assertEqual(_expand(_block(x, ())), empty)
            for i in range(1, 6):
                self.assertEqual(_expand(_block(x, (i, -i))), empty)
            for i in range(1, 5):
                self.assertEqual(_expand(_block(x, (i, i + 1, i))),
                                 _expand(_block(x, (i + 1, i, i + 1))))

    def test_laurent_coefficients_including_odd_powers(self):
        # Expand a nonconstant combination before taking the derivative.
        # Keep the coordinates of 1 and a in F_5[a]/(a^2 - 2) separately.
        f, g = Counter(), Counter()
        for j, x in enumerate(BASIS):
            states = _block(x)
            for i in range(5):
                pair = _expand(states, i)
                for target, basis in ((f, IDENTITY), (g, TURNBACK)):
                    for p, c in pair.get(basis, {}).items():
                        # y_i = A^(-2i), x_j = A^(j-1) + 2.
                        target[p - 2*i + j - 1] += c
                        target[p - 2*i] += 2*c
        for coordinate in (0, 1):
            def evaluate(poly, derivative=False):
                return sum(c * pow(2, p // 2, 5) * (3*p if derivative else 1)
                           for p, c in poly.items() if p % 2 == coordinate) % 5

            self.assertEqual(evaluate(f), 0)
            # y_0 + y_2 = 0 and 4 y_1 (x_0 + x_2) = 3 + 3a.
            self.assertEqual(evaluate(g), 3)
            self.assertEqual(evaluate(f, True), 3 * evaluate(g) % 5)
