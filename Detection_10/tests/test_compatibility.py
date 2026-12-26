import json
import unittest
from pathlib import Path

from math_explorer import compatibility as c
from math_explorer.alternating import probe, primes_for_bound
from math_explorer.bridges import solve_pair, bracket, exact_jones, explore
from math_explorer.colors import verify_witness

DATA = Path(__file__).resolve().parents[1] / "exploration" / "v2"


class CompatibilityTests(unittest.TestCase):
    def test_exact_survivor_check(self):
        self.assertEqual(exact_jones([1, 2, -3, -4], 5), {0: 1})
        figure_eight = [1, -2, 1, -2]
        poly = exact_jones(figure_eight, 3)
        self.assertEqual(poly, {-2: 1, -1: -1, 0: 1, 1: -1, 2: 1})
        self.assertEqual(bracket(figure_eight, 3, 11, 2),
                         sum(a * pow(4, k, 11) for k, a in poly.items()) % 11)
        with self.assertRaises(ValueError):
            exact_jones([], 3)

    def test_generic_probe(self):
        gen = [[1, 2, 0, 3, 4], [1, 2, 3, 4, 0]]
        self.assertEqual(probe(gen, gen[0])["status"], "alternating")
        self.assertEqual(probe(gen, list(range(5)))["status"], "trigger fixes all labels")
        self.assertEqual(probe(gen, gen[1], 0)["status"], "no certificate within budget")
        self.assertEqual(primes_for_bound(1161), [1153, 1151])
        with self.assertRaises(ValueError):
            probe(gen, [0]*5)

    def test_certificate(self):
        self.assertEqual(json.loads(json.dumps(c.run())),
                         json.loads((DATA / "certificate.json").read_text()))

    def test_ring_and_braid_relations(self):
        for mod, x in [(0, None), (30, None), (11, 2)]:
            def image(word):
                return c.tl(word, 5, mod, x)
            self.assertEqual(image([1, -1]), image([]))
            self.assertEqual(image([4, 3, 4]), image([3, 4, 3]))
            self.assertEqual(image([-1, 3]), image([3, -1]))
            self.assertNotEqual(image([1, 1]), image([]))
        self.assertTrue(c.burau_kernel([1, 2, 1, -2, -1, -2]))
        self.assertFalse(c.burau_kernel([1, 1]))
        self.assertNotEqual(c.minus_one(c.tl([1], 5)), c.tl([], 5))
        self.assertEqual(c.link_row([1, 2, 1, -2, -1, -2]), [1, 0, 0, 0, 0])

    def test_component_and_triple_controls(self):
        gen = [[1, 2, 0, 3], [2, 0, 1, 3]]
        self.assertEqual(c.component(gen, [0, 1, 2]), 3)
        self.assertIsNone(c.three_cycle(gen, [1, 2]))
        self.assertEqual(c.three_cycle(gen, [-1])[1], [0, 1, 2])
        self.assertEqual(c.component(gen + [[0, 1, 3, 2]], [0, 1, 2]), 4)

    def test_pair_search_keeps_second_endpoint(self):
        def step(point, move):
            return move[point]
        def done(a, b):
            return (a, b) == (0, 2)
        args = (0, 1, [(0, 2, 1)], step, done)
        self.assertEqual(solve_pair(*args, 0), (None, 1))
        self.assertEqual(solve_pair(*args, 1), ([(0, 2, 1)], 2))
        self.assertEqual(explore(0, 1)["cases"][0]["conjugator"], None)

    def test_actual_example(self):
        g = [-4, -3, -1, -2, 1]
        p = [1, 2, -3, -4]
        w = g + c.comm(*c.words()) + c.inverse(g) + p
        self.assertTrue(verify_witness(5, w, c.initial()))
        self.assertFalse(verify_witness(5, p, c.initial()))
        self.assertEqual(bracket(p, 5, 11, 2), 1)
        self.assertEqual(bracket(w, 5, 11, 2), 3)
        self.assertEqual(bracket(w, 5, 11, -2), 3)
        self.assertEqual(explore(5, 1)["cases"][0]["conjugator"], g)

    def test_odd_cycle_construction(self):
        for p in [7, 11, 13]:
            u, v = list(range(1, p)) + [0, p], list(range(1, p-1)) + [p, p-1, 0]
            length = (p+1)//2
            self.assertEqual(c.cycles([u[v[i]] for i in range(p+1)]),
                             [length, length])
