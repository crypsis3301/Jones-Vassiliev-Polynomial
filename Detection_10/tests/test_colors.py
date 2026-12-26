import json
from itertools import combinations, permutations, product
from unittest import TestCase

from math_explorer.colors import braid_action, find_witness, orbit_representatives, verify_witness
from math_explorer.joneslab import jones


def mul(a, b):
    return tuple(a[x] for x in b)


def conjugate(p, a):
    return tuple(p[a[p.index(x)]] for x in range(5))


class ColorTests(TestCase):
    def test_open_boundaries(self):
        a = [1, 2, 0, 3, 4]
        b = [0, 2, 3, 1, 4]
        self.assertEqual(braid_action([1], [a, b]), [[3, 1, 0, 2, 4], a])
        for top in orbit_representatives(3):
            self.assertEqual(braid_action([1, 2, 1], top), braid_action([2, 1, 2], top))
            word = [1, -2, -2, 1, 2, -1]
            bottom = braid_action(word, top)
            self.assertEqual(braid_action([-x for x in reversed(word)], bottom),
                             list(map(list, top)))

    def test_orbit_partition_by_direct_expansion(self):
        # Rebuild the whole target domain, including both A5 classes of
        # 5-cycles. Every tuple must occur in exactly one expanded orbit.
        s5 = list(permutations(range(5)))
        a5 = [p for p in s5 if sum(i > j for i, j in combinations(p, 2)) % 2 == 0]
        classes = {frozenset(conjugate(p, x) for p in a5) for x in a5}
        self.assertEqual(sorted(map(len, classes)), [1, 12, 12, 15, 20])
        remaining = {top for c in classes for top in product(c, repeat=3)
                     if any(mul(a, b) != mul(b, a) for a, b in combinations(top, 2))}
        self.assertEqual(len(remaining), 14520)
        reps = list(orbit_representatives(3))
        self.assertEqual(len(reps), 123)
        for top in reps:
            orbit = {tuple(conjugate(p, a) for a in top) for p in s5}
            self.assertTrue(orbit <= remaining)
            remaining.difference_update(orbit)
        self.assertFalse(remaining)

    def test_basic_knots_and_stabilization(self):
        for n, word in [(1, []), (2, [-1]), (3, [1, -2]), (4, [1, -2, 3])]:
            self.assertIsNone(find_witness(n, word))
        for n, word in [(2, [1]*3), (2, [-1]*3), (3, [1, -2]*2),
                        (4, [1, 2]*5 + [-3])]:
            top = json.loads(json.dumps(find_witness(n, word)))
            self.assertTrue(verify_witness(n, word, top))
            self.assertEqual(braid_action(word, top), top)

    def test_determinant_one_controls(self):
        word = [1, 2]*5
        poly = jones(word)
        self.assertNotEqual(poly, {0: 1})
        self.assertEqual(abs(sum((-1)**i * v for i, v in poly.items())), 1)
        top = find_witness(3, word)
        self.assertTrue(verify_witness(3, word, top))
        # This witness generates all of A5.
        group = {tuple(range(5))}
        while True:
            bigger = group | {mul(a, b) for a in group for b in top}
            if bigger == group:
                break
            group = bigger
        self.assertEqual(len(group), 60)
        # T(3,7) is another nontrivial determinant-one knot. In any A5
        # image of <x,y | x^3=y^7>, y=(y^7)^13=x^39 since y^30=1.
        self.assertIsNone(find_witness(3, [1, 2]*7))

    def test_bad_witness_and_domain(self):
        a, b = find_witness(2, [1]*3)
        self.assertFalse(verify_witness(2, [1], [a, b]))
        for bad in (None, [a], [a, b, b], [a, a], [a, [0]*5],
                    [a, [1, 0, 2, 3, 4]], [[False, *a[1:]], b]):
            self.assertFalse(verify_witness(2, [1]*3, bad))
        for n, word in [(0, []), (True, []), (2, [0]), (2, [True]),
                        (2, [2]), (2, [-2]), (3, [1]), (2, [1, 1])]:
            with self.assertRaises(ValueError):
                find_witness(n, word)
            with self.assertRaises(ValueError):
                verify_witness(n, word, [a, b])
