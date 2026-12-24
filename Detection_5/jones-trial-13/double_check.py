"""Independent check of the final example in extreme-review.md (Trial 13, dcdfcce1).

The arithmetic checks out and both extremes are invisible. This
tests an obstruction to an extreme-row strategy for Jones unit detection.
It leaves open the case where every noncentral row has zero Euler sum.

No project modules or precomputed state data are used. The only diagram
inputs are the cyclic orders and A choices. The standard reduced mod-two
cube, mirror duality and connected sum formula are assumed. The positive
two-braid has two all-A circles. With s > 0 B smoothings there is one
circle in each cyclic gap between successive B smoothings, including the
wraparound gap. Thus neither end admits a split toward the interior and
each extreme row consists of a single generator.

The extra pair in row 8 of K raises the lower bound on H_2(Q) to 10.
Taking constant terms of (2/x + 5 + 10x)^n and substituting x/sqrt(5)
gives the symmetric weights (2 sqrt(5), 5, 2 sqrt(5)). Since 5 > 2 sqrt(5),
the same unimodality argument gives H_0(Q_n) >= (5 + 4 sqrt(5))^n/(2n+1).
"""
from collections import Counter
from itertools import combinations
from math import comb

rotation = ((0, 6, 11, 10), (1, 4, 0), (2, 8, 12, 7, 1), (3, 5, 2),
            (10, 9, 3), (11, 6, 4, 7), (12, 8, 5, 9))
c = 13
A = 63
ALL = (1 << c) - 1
edges = [tuple(i for i, r in enumerate(rotation) if e in r) for e in range(c)]
assert edges == [(0, 1), (1, 2), (2, 3), (3, 4), (1, 5), (3, 6),
                 (0, 5), (2, 5), (2, 6), (4, 6), (0, 4), (0, 5), (2, 6)]
arc = {}
for i, r in enumerate(rotation):
    for e, f in zip(r, r[1:] + r[:1]):
        x = 4 * e + 2 * edges[e].index(i) + 1
        y = 4 * f + 2 * edges[f].index(i)
        arc[x], arc[y] = y, x


def trace(present):
    """Trace circles as flag bitsets and collect incoming flags."""
    unseen = (1 << (4 * c)) - 1
    incoming = 0
    circles = []
    while unseen:
        start = x = (unseen & -unseen).bit_length() - 1
        circle = 0
        while True:
            incoming |= 1 << x
            y = x ^ (2 if present is None else 1 + 2 * ((present >> (x // 4)) & 1))
            circle |= (1 << x) | (1 << y)
            x = arc[y]
            if x == start:
                break
        unseen ^= circle
        circles.append(circle)
    return tuple(circles), incoming


knot, oriented = trace(None)
assert len(knot) == 1
negative = [e for e in range(c)
            if ((oriented >> (4 * e)) & 15) in ((9, 6) if e < 6 else (3, 12))]
assert negative == [4, 5, 10]
minus = len(negative)
plus = c - minus
shift = plus - 2 * minus
states = [trace(A ^ s)[0] for s in range(1 << c)]
assert len(states[A]) + len(states[ALL ^ A]) == c + 2  # plane embedding
a, b = len(states[0]), len(states[ALL])
assert (a, b) == (1, 6)
assert all(len(states[ALL ^ (1 << i)]) == b - 1 for i in range(c))
assert all(len(states[1 << i]) == a + 1 for i in range(c))


def rank(columns):
    pivots = {}
    for x in columns:
        while x:
            i = x.bit_length()
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


masks = [sum(1 << i for i in range(6)
             if len(states[(1 << i) + (1 << j)]) != a + 2) for j in range(6, c)]
assert masks == [17, 18, 36, 40, 15, 17, 36] and rank(masks) == 4


def add_state(poly, height, circles, multiplicity, offset, neg):
    for p in range(circles):
        j = offset + height - circles + 1 + 2 * p
        poly[j] += (-1) ** ((height - neg) % 2) * multiplicity * comb(circles - 1, p)


def clean(poly):
    return {j: n for j, n in poly.items() if n}


def product(*factors):
    result = {0: 1}
    for factor in factors:
        tmp = Counter()
        for i, x in result.items():
            for j, y in factor.items():
                tmp[i + j] += x * y
        result = clean(tmp)
    return result


def mirror(poly):
    return {-j: x for j, x in poly.items()}


def absolute(poly):
    return {j: abs(x) for j, x in poly.items()}


F = Counter()
for s, circles in enumerate(states):
    add_state(F, s.bit_count(), len(circles), 1, shift, minus)
F = clean(F)
assert F == {6: 1, 10: 2, 12: -2, 14: 2, 16: -3, 18: 2, 20: -2, 22: 1}
assert abs(sum(x * (-1) ** (j // 2) for j, x in F.items())) == 15


def row(j):
    """Compute a whole reduced cube row. The circle containing flag 0 is X."""
    bases = [{} for _ in range(c + 1)]
    for s, circles in enumerate(states):
        h = s.bit_count()
        twice = j - shift - h + len(circles) - 1
        if 0 <= twice <= 2 * (len(circles) - 1) and twice % 2 == 0:
            for ones in combinations(circles[1:], twice // 2):
                bases[h][s, frozenset(ones)] = len(bases[h])
    counts = list(map(len, bases))
    ranks = []
    previous = []
    for h, basis in enumerate(bases):
        columns = []
        for s, ones in basis:
            col = 0
            for e in range(c):
                t = s | (1 << e)
                if t == s:
                    continue
                old = set(states[s]).difference(states[t])
                new = set(states[t]).difference(states[s])
                fixed = ones - old
                k = len(ones & old)
                # Delta(X)=XX, Delta(1)=1X+X1, X*X=0, X*1=X, 1*1=1.
                need = k if len(old) == 1 else k - 1
                if need >= 0:
                    for extra in combinations(new - {states[t][0]}, need):
                        col ^= 1 << bases[h + 1][t, fixed.union(extra)]
            columns.append(col)
        for x in previous:
            check = 0
            while x:
                check ^= columns[x.bit_length() - 1]
                x ^= 1 << (x.bit_length() - 1)
            assert check == 0
        ranks.append(rank(columns))
        previous = columns
    hom = clean({h - minus: n - ranks[h] - ranks[h - 1] for h, n in enumerate(counts)})
    assert sum((-1) ** (i % 2) * n for i, n in hom.items()) == F.get(j, 0)
    if j == 4:
        assert counts == [1, 13, 62, 136, 143, 71, 15, 1] + [0] * 6
        assert ranks == [1, 12, 50, 85, 57, 14, 1] + [0] * 7
    return hom


rows = {j: row(j) for j in (4, 6, 8, 18, 20, 22)}
assert rows[4] == {0: 1, 1: 1} and rows[22] == {10: 1}
assert rows[8] == {2: 1, 3: 1}
print('K homology by quantum and cohomological degree', rows)
B = Counter()
for s in range(18):
    add_state(B, s, s or 2, comb(17, s), 17, 0)
B = clean(B)
assert B == {16: 1, **{16 + 2*j: (-1)**j for j in range(2, 18)}}
Q = product(F, mirror(F), B)
assert min(Q) == 0 and Q[0] == 1 and max(Q) == 66 and Q[66] == -1
print('Q Jones coefficients', sorted(Q.items()))
P, N, aa, bb = plus + minus + 17, minus + plus, a + b + 2 - 2, b + a + 17 - 2
assert (P, N, aa, bb) == (30, 13, 7, 22)
assert (P - 2*N - aa + 1, 2*P - N + bb - 1) == (-2, 68)
low = absolute(F)
low[4] = sum(rows[4].values())
degrees = (-2, 0, 2, 66, 68)
bounds = product(low, mirror(low), absolute(B))
assert [bounds[j] for j in degrees] == [2, 5, 8, 7, 2]
assert [(i, -j, k, low[i]*low[j]*abs(B[k])) for i in sorted(low)
        for j in low for k in B if i-j+k == 0] == [(4, -20, 16, 4), (6, -22, 16, 1)]
low.update({j: sum(h.values()) for j, h in rows.items()})
better = product(low, mirror(low), absolute(B))
assert [better[j] for j in degrees] == [2, 5, 10, 7, 2]
print('Q lower bounds using computed K rows', {j: better[j] for j in degrees})

# For every n, disjoint interlacement matrices add ranks and the
# extremal homologies tensor, giving rank 4n and dimension 2**n. The product
# Q**n has support in [0,66n] with both endpoint coefficients units. Selecting
# k copies at either outer row and n-k adjacent rows gives the stated bounds.
# For central growth substitute x/2. Multiplication by 1+4(x^-1+1+x)
# preserves symmetric unimodality by summing three adjacent entries and
# adding the original sequence. The maximum is at least the average.
power = sym = central = {0: 1}
for n in range(1, 17):
    power = product(power, bounds)
    sym = product(sym, {-1: 4, 0: 5, 1: 4})
    central = product(central, {-1: 2, 0: 5, 1: 8})
    assert power[0] >= central[0] == sym[0] == max(sym.values())
    assert sym[0] * (2*n+1) >= 13**n
    for k in range(1, n+1):
        assert power[-2*k] >= comb(n, k) * 2**k * 5**(n-k)
        assert power[66*n+2*k] >= comb(n, k) * 2**k * 7**(n-k)
print('Simultaneous extreme check passed')
