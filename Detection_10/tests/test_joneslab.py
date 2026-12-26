import json
import unittest

from math_explorer.joneslab import _multiply, _support, analyze, jones, run


class JonesTests(unittest.TestCase):
    def test_known_knots_and_mirror(self):
        self.assertEqual(jones([1, -2]), {0: 1})
        self.assertEqual(jones([1, 2] * 2), {1: 1, 3: 1, 4: -1})
        self.assertEqual(jones([-1, -2] * 2), {-1: 1, -3: 1, -4: -1})
        self.assertEqual(jones([1, -2] * 2), {-2: 1, -1: -1, 0: 1, 1: -1, 2: 1})
        self.assertEqual(jones([1, 2] * 4), {3: 1, 5: 1, 8: -1})

    def test_braid_relations_on_each_basis_word(self):
        for basis in [(), (1,), (2,), (1, 2), (2, 1)]:
            identity = {(basis, 0): 1}

            def multiply(word):
                state = identity
                for x in word:
                    state = _multiply(state, x)
                return state

            for generator in (-2, -1, 1, 2):
                self.assertEqual(multiply([generator, -generator]), identity)
            self.assertEqual(multiply([1, 2, 1]), multiply([2, 1, 2]))

    def test_bounds_and_component_check(self):
        for h in (0, -1, 3, 6, 7, True, 1.0, "4", 10**50):
            with self.assertRaises(ValueError):
                run(h)
        for shadow in ([], [1], [1, 2] * 3, [1, 2] * 7, [1, -2], [1, 3]):
            with self.assertRaises(ValueError):
                analyze(shadow)
        self.assertEqual(analyze([1, 1, 1, 2])["unit_count"], 12)

    def test_eight_crossings(self):
        r = run()
        self.assertEqual(json.loads(json.dumps(r)), r)
        self.assertEqual((r["assignments"], r["unit_count"], r["descending_count"]),
                         (256, 88, 32))
        self.assertTrue(set(r["descending_masks"]) < set(r["unit_masks"]))
        self.assertEqual(r["cuts"]["partition_count"], 119)
        self.assertEqual(r["cuts"]["min_edges"], 6)
        self.assertFalse(r["cuts"]["possible_four_point_cut"])
        witness = r["witness"]
        self.assertEqual(jones(witness["braid"]), {0: 1})
        seen = set()
        for encounter in witness["encounters"]:
            vertex = encounter["vertex"]
            self.assertEqual(encounter["over"], vertex not in seen)
            seen.add(vertex)
        self.assertEqual(seen, set(range(8)))
        self.assertEqual(len(witness["encounters"]), 16)

        support = r["support"]
        self.assertEqual(support["minimum_degree"], 4)
        self.assertEqual([(row["rank"], row["columns"]) for row in support["ranks"]],
                         [(1, 1), (9, 9), (37, 37), (93, 93), (147, 163)])
        terms = support["monomial_masks"]
        self.assertEqual(max(m.bit_count() for m in terms), 4)
        values = [a for a in range(256) if sum((a & m) == m for m in terms) % 2]
        self.assertEqual(values, support["support_masks"])
        self.assertTrue(values)
        self.assertLessEqual(set(values), set(r["unit_masks"]))

    def test_smaller_and_larger_shadows(self):
        self.assertIsNone(run(1)["cuts"]["min_edges"])
        self.assertTrue(run(2)["cuts"]["possible_four_point_cut"])
        r = run(5)
        self.assertEqual((r["unit_count"], r["support"]["minimum_degree"]), (330, 5))

    def test_rank_against_exhaustive_three_variable_functions(self):
        # Enumerate all nonzero ANFs independently of elimination.
        best = {}
        for coefficients in range(1, 256):
            terms = [m for m in range(8) if coefficients >> m & 1]
            output = sum(1 << a for a in range(8) if sum(a & m == m for m in terms) % 2)
            best[output] = max(m.bit_count() for m in terms)
        for target in range(1, 256):
            units = [a for a in range(8) if target >> a & 1]
            degree = min(d for output, d in best.items() if output & ~target == 0)
            self.assertEqual(_support(3, units)["minimum_degree"], degree)
