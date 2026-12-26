"""Paper V. Exact finite checks only. Run python3 -I check.py (Python 3.9+).

No searches for Jones units or assumptions about a crossing database.
The tests are independent of the geometry and the asymptotic arguments.
"""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations
from math import comb, prod


def multiply(a,b):
    result = [0]*(len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            result[i+j] += u*v
    return result


def determinant(matrix):
    if not matrix:
        return 1
    acc = 0
    for j, entry in enumerate(matrix[0]):
        if entry:
            acc += (-1)**j * entry * determinant([row[:j]+row[j+1:]
                                                  for row in matrix[1:]])
    return acc


def norm7(polynomial):
    # Z[t]/(Phi_7) in basis 1,t,...,t^5. First reduce modulo t^7 - 1.
    cols = []
    for shift in range(6):
        a = [0]*7
        for j, value in enumerate(polynomial):
            a[(j+shift) % 7] += value
        cols.append([c-a[6] for c in a[:6]])
    return abs(determinant(cols))


def arithmetic():
    g = [1,0,1,1]
    bar = g[::-1]
    assert sum(g) % 2 == g[0] == 1  # neither 0 nor 1 is a root
    assert [c % 2 for c in multiply(g,bar)] == [1]*7
    t_power = 1
    for i in range(1,8):
        t_power <<= 1
        if t_power & 8:
            t_power ^= 0b1101
        assert (t_power == 1) == (i == 7)
    print('mod 2: Phi_7 = (t^3+t^2+1)(t^3+t+1), ord(t) = 7')
    print('absolute norms at a primitive seventh root for g and 2:', norm7(g), norm7([2]))
    # Elements of (2,g)^h, formed as sums of its monomial generators.
    # Purely algebraic examples. No claim of realization by knots.
    tests = 0
    for h in range(1,6):
        basis = []
        v = [1]
        for i in range(h+1):
            basis.append([c * 2**(h-i) for c in v])
            v = multiply(v,g)
        for weights in product((-1,0,1),repeat=h+1):
            a = [0]*(3*h+1)
            for weight, row in zip(weights, basis):
                for j, c in enumerate(row):
                    a[j] += weight*c
            norm = norm7(a)
            assert norm % 8**h == 0
            assert norm <= sum(map(abs,a))**6
            tests += 1
    print('ideal-power norm checks:', tests)


def cyclic_starts():
    # Test reconstruction of successive pairs from one list on one side.
    # No endpoints are allowed inside an interval on the same side.
    cases = 0
    for n in range(2,8):
        edges = [(i,(i+1)%n) for i in range(n)]
        for k in range(1,n+1):
            for corners in combinations(edges,k):
                for shift in range(n):
                    feet = sorted(((i-shift)%n) for edge in corners for i in edge)
                    wanted = Counter(((a-shift)%n,(b-shift)%n) for a,b in corners)
                    assert any(Counter(zip(seq[::2],seq[1::2])) == wanted
                               for seq in (feet, feet[1:]+feet[:1]))
                    cases += 1
    print('cyclic lists with shared feet and varying cuts:', cases)


def union_loss():
    # All 3 by 4 incidence tables with a nonempty list in each row.
    # Rows are child orbits, columns denote records in the selected union.
    n = simultaneous = 0
    for masks in product(range(1,16),repeat=3):
        menus = [[j for j in range(4) if mask >> j & 1] for mask in masks]
        d = max(sum(j in menu for menu in menus) for j in range(4))
        multiplicity = Counter(frozenset(a) for a in product(*menus))
        for support, value in multiplicity.items():
            counts = [len(support.intersection(m)) for m in menus]
            assert value <= prod(counts)
            assert prod(counts)*3**3 <= (len(support)*d)**3 <= (3*d)**3
            if len(support) < 3:
                simultaneous += 1
            n += 1
    print('record unions:', n, 'including repeated selections:', simultaneous)


def weights():
    for q in range(70):
        share = sum(Fraction(comb(q,k),2**q) for k in range(3,q+1))
        assert share <= 1
        assert share + sum(Fraction(comb(q,k),2**q)
                           for k in range(min(q,2)+1)) == 1
    print('subset weights for 0 through 69 terminal pieces passed')


def multisets():
    for n in range(3,10):
        sizes = Counter(tuple(map(word.count, range(3)))
                        for word in product(range(3),repeat=n))
        assert sum(sizes.values()) == 3**n
        assert len(sizes) == comb(n+2,2) <= (n+1)**3
        assert max(sizes.values())*(n+1)**3 >= 3**n
    print('three-letter multiset bounds through word length 9 passed')


if __name__ == '__main__':
    arithmetic()
    cyclic_starts()
    union_loss()
    weights()
    multisets()
