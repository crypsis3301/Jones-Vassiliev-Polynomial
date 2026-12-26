import json
import unittest
from pathlib import Path

from math_explorer import insertions as ins
from math_explorer import lattice, jets4, theta
from math_explorer.compatibility import inverse, words, tl, cycles


DATA = Path(__file__).resolve().parents[1] / "exploration" / "v3"


def read(name):
    return json.loads((DATA/name).read_text())


class LocalInsertionTests(unittest.TestCase):
    def test_first_and_second_obstructions(self):
        cert = ins.run()
        self.assertEqual(json.loads(json.dumps(cert)), read('insertions.json'))
        for key, pivot, counts in [('Z',72,[8,112,88]),('D',276480,[22,234,118])]:
            self.assertEqual(cert[key]['modulus'],pivot)
            self.assertEqual([r['first'] for r in cert[key]['by_caps']],counts)
            self.assertEqual(cert[key]['unresolved'],0)

    def test_pairings(self):
        self.assertEqual(len(set(ins.wirings())),945)
        self.assertEqual(sum(ins.is_knot(p) for p in ins.wirings()),384)
        self.assertFalse(ins.is_knot([(i,i+5) for i in range(5)]))

    def test_link_relations(self):
        unit = (ins.EYE,)+(ins.ZERO,)*6
        self.assertEqual(ins.jets([3,-3],6),unit)
        self.assertEqual(ins.jets([2,3,2],6),ins.jets([3,2,3],6))
        self.assertEqual(ins.jets([2,4],6),ins.jets([4,2],6))
        self.assertNotEqual(ins.jets(words()[1],3)[3],ins.ZERO)
        self.assertEqual(ins.linking([1,1]),{(0,1):2})

    def test_higher_layers(self):
        self.assertEqual(lattice.run(),read("lattice.json"))
        self.assertEqual(lattice.echelon([(4,2),(2,-2),(0,6)]),((2,4),(0,6)))


class JetTests(unittest.TestCase):
    def test_cycle(self):
        self.assertEqual(jets4.check_cycle(),[3,-6,6,-6,-6,6,6,-18])
        for k in range(5,18):
            u, v = jets4.shifts(k)
            self.assertEqual(jets4.extended(u[1],v[1])[0],6)

    def test_impossible(self):
        for bad in ([0],[1,1],[1,0,1],[1,0,0,1],[1,0,0,12,0,0]):
            self.assertEqual(jets4.synthesize(bad)["status"],"impossible")
        for invalid in ([], [True], [1,0,1.5]):
            with self.assertRaises(ValueError):
                jets4.synthesize(invalid)

    def test_reference_and_high_degree(self):
        for d in range(13):
            self.assertEqual(jets4.synthesize([1]+[0]*d)["right_factors"],[])
        self.assertEqual(jets4.synthesize([1]+[0]*8+[6]),read('jet9.json'))

    def test_full_diagrams(self):
        # Compare against direct diagram closure, without using a Burau block.
        from math import comb
        for target in ([1,0,0,12],[1,0,3],[1,0,-3,-3,-1],[1,0,0,0,-6]):
            r = jets4.synthesize(target)
            word = list(r["closer"])
            for item in r["right_factors"]:
                w = jets4.expand(item["commutator"])
                z = item["power"]
                word.extend((w if z>0 else inverse(w))*abs(z))
            coeff = [0]*len(target)
            for (matching,k),v in tl(word,4).items():
                loops = len(cycles([matching[(i+4)%8] for i in range(8)]))//2 - 1
                for j in range(loops+1):
                    # Writhe 1 contributes -x.
                    power = k+1+loops-2*j
                    self.assertEqual(power%2,0)
                    t = -v*(-1)**loops*comb(loops,j)
                    for i in range(len(coeff)):
                        coeff[i] += t
                        t = t*(power//2-i)//(i+1)
            self.assertEqual(coeff,target)

    def test_fixed_module(self):
        unknot = [1]+[0]*8
        target = [1,0,0,12,30,34,21,7,1]
        self.assertEqual(theta.compare(unknot,target)["factor_multiplier"],[1]+[0]*5)
        self.assertEqual(theta.compare(unknot[:4],[1,0,0,6])["status"],"impossible")
        self.assertEqual(theta.compare(unknot[:5],[1,0,0,12,0])["degree"],4)
        self.assertEqual(theta.compare(unknot[:4],[1,0,0,-12])["status"],"attainable")
        self.assertEqual(theta.compare(unknot[:3],[1,0,3])["degree"],2)
        self.assertEqual(theta.compare([1],[1])["factor_multiplier"],[])
        with self.assertRaises(ValueError):
            theta.compare([1],[])

    def test_theta_weights(self):
        for d in range(3,8):
            self.assertEqual(theta.stu(*theta.theta(d)),-12)

    def test_interpolation_orders(self):
        for j in range(31):
            for sign in (-1, 1):
                det = 1+sign*2**(j+4)
                self.assertTrue(theta.interpolate(0,det,0,1,j+2)["attainable"])
                self.assertFalse(theta.interpolate(0,det,0,1,j+3)["attainable"])
        self.assertTrue(theta.interpolate(0,1,0,1,10**9)["attainable"])
        self.assertFalse(theta.interpolate(1,-3,0,1,2)["attainable"])
        with self.assertRaises(ValueError):
            theta.interpolate(0,3,0,1,3)

    def test_interpolation_against_ideal(self):
        # s^3 Phi3 Phi4 has signed evaluation -16 at q=-1.
        for scale in (-16,-5,0,1,2,8,32):
            for order in range(2,11):
                knot = [1,0,0]+[scale*c for c in (6,12,11,5,1)]+[0]*5
                result = theta.compare([1]+[0]*order,knot[:order+1])
                direct = theta.interpolate(0,1,0,1-16*scale,order)
                self.assertEqual(direct["attainable"],result["status"]=="attainable")
