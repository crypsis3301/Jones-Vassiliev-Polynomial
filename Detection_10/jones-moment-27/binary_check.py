"""Check the binary tangle recursion by direct expansion of the diagrams.

Run python3 -IB binary_check.py from this directory.
Exponents in the bracket routines are powers of A, with x=A^4=t^-1.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path

tools = run_path(str(Path(__file__).resolve().with_name("cycle_check.py")))
add, mul, smooth, start, normalize, topology, jones, cycle, expected = (
    tools[name] for name in
    "add mul smooth start normalize topology jones cycle expected".split()
)
one = {0: 1}
m0 = {0: 1, 4: -1, 8: 1, 12: -1}
m1 = mul(m0, {0: 1, 4: -1, 12: 1})
D = [(1, 1), (1, 0)] * 3
Y = [(-1, 2)] + D + [(1, 2)]


def binary(tangle, bit):
    return ([('cup', 1), (1, 2)] + D * bit
            + [(op, pos + 1) for op, pos in tangle] + Y + [('cap', 1)])


def cap(tangle):
    return [('cup', 0)] + tangle + [('cap', 0)]


def check():
    assert __debug__
    for n in range(1, 41):
        slot = binary([(1, 0)] * (2 * n), 0)
        assert sum(op in [1, -1] for op, _ in slot) == 2*n + 9
        closure = cap(slot)
        assert topology(closure) == (1, -2*n-1)
        assert jones(closure) == one
        coeff = normalize(smooth(start(2) + slot)[(3, 2, 1, 0)], -2*n-1)
        assert coeff == add(add(one, m0, -1), mul(m0, {8*n: 1}))
        assert max(coeff)-min(coeff) == 4*(2*n+2)
    print("40 extra slots checked for cap, cost, writhe, coefficient and span")
    tested = 0
    for length in range(6):
        values = set()
        for word in product((0, 1), repeat=length):
            tangle, a = [], one
            for bit in word:
                tangle = binary(tangle, bit)
                a = add(add(one, m0, -1), mul([m0, m1][bit], a))
            c = cap(tangle)
            components, writhe = topology(c)
            assert (components, writhe) == (1, -length - 2 * sum(word))
            assert jones(c) == one
            measured = normalize(smooth(start(2) + tangle)[(3, 2, 1, 0)], writhe)
            assert measured == a
            values.add(sum(coef * F(2, 3)**(i // 4) for i, coef in measured.items()))
            if length < 4:
                for ns in [(1, 2), (4, 8, 12, 16), (2, 0, 3)]:
                    v = jones(cycle(ns, tangle))
                    assert v == expected(ns, one, a)
                    if 0 in ns:
                        assert v == one
                    else:
                        delta = add(v, one, -1)
                        k = len(ns)
                        # Taylor coefficient in degree k at +1, independently of the word.
                        first = sum(c * (comb(-e // 4, k) if e <= 0 else (-1)**k * comb(e // 4 + k - 1, k))
                                    for e, c in delta.items())
                        predicted = (-2)**k + 2
                        for n in ns:
                            predicted *= n
                        assert first == predicted
            tested += 1
        assert len(values) == 2**length
    print(tested, "binary tangle diagrams passed, 45 cycles with binary insertions passed")
    f = {F(1)}
    for _ in range(14):
        f = {1-F(13,27)+m*a for a in f for m in (F(13,27),F(221,729))}
    assert len(f) == 2**14
    print(len(f), "distinct evaluations from the affine recursion at t=3/2")


if __name__ == '__main__':
    check()
