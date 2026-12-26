"""Paper VI. Exact finite checks, Python 3.9+ with assertions enabled.

Stack bracket diagrams over Z[A,A^-1] for two and three strands and
over Z[u]/(u^11), A=1+u, for five strands. No knot tables are used.
"""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import comb


@cache
def stack(a, b, close=False):
    """Matchings list partners on top then bottom, both left to right."""
    n = len(a) // 2
    parent = list(range(3*n))

    def root(i):
        while i != parent[i]:
            i = parent[i]
        return i

    for matching, offset in ((a, 0), (b, n)):
        for i, j in enumerate(matching):
            if i < j:
                parent[root(i+offset)] = root(j+offset)
    if close:
        for i in range(n):
            parent[root(i)] = root(i+2*n)
    components = len({root(i) for i in range(3*n)})
    if close:
        return (), components-1  # one circle has value one
    ends = defaultdict(list)
    for i in range(2*n):
        ends[root(i if i < n else i+n)].append(i)
    partners = [None]*(2*n)
    for i, j in ends.values():
        partners[i], partners[j] = j, i
    return tuple(partners), components-n


def clean(poly):
    return {i: x for i, x in poly.items() if x}


class TL:
    """Maps from strand matchings to sparse Laurent polynomials or u-jets."""

    def __init__(self, n, order=None):
        self.order = order
        self.one = tuple(range(n, 2*n)) + tuple(range(n))
        self.e = {}
        for i in range(1, n):
            pairs = list(self.one)
            for j in (i, i+n):
                pairs[j-1:j+1] = [j, j-1]
            self.e[i] = tuple(pairs)
        self.loops = [{0: 1}]
        delta = self.poly((-1, 2), (-1, -2))
        for _ in range(n-1):
            self.loops.append(self.times(self.loops[-1], delta))

    def poly(self, *terms):
        """Sum of c A^r over (c,r) in terms."""
        out = defaultdict(int)
        for c, r in terms:
            if self.order is None:
                out[r] += c
            else:
                for j in range(self.order+1):
                    out[j] += c
                    c = c*(r-j)//(j+1)
        return clean(out)

    def times(self, f, g):
        out = defaultdict(int)
        for i, x in f.items():
            for j, y in g.items():
                if self.order is None or i+j <= self.order:
                    out[i+j] += x*y
        return out

    def mul(self, a, b, *rest, close=False):
        assert not (close and rest)
        out = defaultdict(lambda: defaultdict(int))
        for da, f in a.items():
            for db, g in b.items():
                diagram, loops = stack(da, db, close)
                h = self.times(f, g)
                if loops and h:
                    h = self.times(h, self.loops[loops])
                for i, x in h.items():
                    out[diagram][i] += x
        result = {d: clean(p) for d, p in out.items() if any(p.values())}
        return self.mul(result, *rest) if rest else result

    def braid(self, word, raw=False):
        a = {self.one: {0: 1}}
        for i in word:
            s = 1 if i > 0 else -1
            c, r, q = (1, s, -s) if raw else (-1, -2*s, -4*s)
            a = self.mul(a, {self.one: self.poly((c, r)),
                             self.e[abs(i)]: self.poly((c, q))})
        return a


def layers():
    t = TL(2)
    one, e = t.one, t.e[1]

    def turn(a):
        return {one if d == e else e: p for d, p in a.items()}

    b = turn(t.braid([-1, -1], raw=True))
    twist = t.braid([1, 1], raw=True)
    assert b == {one: {0: 1, 4: -1}, e: {-2: 1}}
    assert twist == {one: {2: 1}, e: {0: 1, -4: -1}}

    def layer(a):
        return t.mul(turn(t.mul(a, b)), twist)

    assert layer(t.braid([])) == t.braid([])
    assert layer({e: {0: 1}}) == t.mul({one: {-4: -1, 4: -1}}, twist)
    jet = TL(2, 11)
    a = twist  # test input with a simple zero of beta, independent of H
    beta = a[e]
    for k in range(1, 11):
        a = layer(a)
        beta = clean(t.times(beta, {-8: 1, 0: 1, -4: -1, 4: -1}))
        assert a[e] == beta
        series = jet.poly(*[(c, r) for r, c in a[e].items()])
        assert min(series) == k+1 and series[k+1] == 4*(-8)**k
    print('TL2 Laurent: layer on both basis elements and beta recurrence to k=10')


def full_twist():
    t = TL(3)
    z = t.braid([1, 2]*3)
    ef = stack(t.e[1], t.e[2])[0]
    fe = stack(t.e[2], t.e[1])[0]
    assert z == {t.one: {-12: 1}, t.e[1]: {-14: 1, -22: -1},
                 t.e[2]: {-14: 1, -22: -1}, ef: {-16: 1, -20: -1},
                 fe: {-16: 1, -20: -1}}
    w = {t.e[1]: t.loops[1], t.e[2]: t.loops[1], ef: {0: -1}, fe: {0: -1}}
    assert t.mul(w, w) == t.mul({t.one: {4: 1, 0: 1, -4: 1}}, w)
    assert not t.mul({d: p for d, p in z.items() if d != t.one},
                     {**z, t.one: {-12: 1, -24: -1}})
    # Reduce Z^2 modulo A^4+1, corresponding to t=-1.
    for d, f in t.mul(z, z).items():
        out = defaultdict(int)
        for r, c in f.items():
            out[r % 4] += c if r % 8 < 4 else -c
        assert clean(out) == ({0: 1} if d == t.one else {})
    print('TL3 Laurent: twist expansion, W^2, quadratic relation and Z^2 at t=-1')


def inverse(word):
    return [-i for i in reversed(word)]


M = 2
D = 48*M


def generators(t):
    pairs = list(combinations(range(1, 6), 2))
    triples = list(combinations(range(1, 6), 3))
    result = []
    for p in pairs:
        w = {q: -1 if len(set(p) & set(q)) == 1 else 2 for q in triples}
        assert sum(w.values()) == 2
        for r in pairs:
            assert sum(w[q] for q in triples if set(r) <= set(q)) == 6*(p == r)
        if p not in [(1, 2), (2, 3), (3, 4)]:
            continue
        word = []
        for q in triples:
            # Carry 1,2,3 to q by moving 3 first, then 2, then 1.
            lift = [j for i, x in enumerate(q, 1) for j in range(x-1, i-1, -1)]
            z = [1, 2]*(3*M*abs(w[q]))
            word += lift + (z if w[q] > 0 else inverse(z)) + inverse(lift)
        g, h = t.braid(word), t.braid(inverse(word))
        assert t.mul(g, h) == t.braid([])
        assert {d: a[0] for d, a in g.items() if 0 in a} == {t.one: 1}
        assert {d: a[1] for d, a in g.items() if 1 in a} == {
            t.one: -24*M, t.e[p[0]]: 24*M}
        result.append((g, h))
    return result


def logarithm(f, k):
    """Use f' = f (log f)' with rational coefficients."""
    assert f[0] == 1 and 1 not in f
    out = [Fraction(0)]
    for i in range(1, k+1):
        lower = sum(j*out[j]*f.get(i-j, 0) for j in range(1, i))
        out.append(f.get(i, 0) - lower/Fraction(i))
    return out


def corrections(t, powers, n):
    beta = t.braid([1, 2, 3, 4])
    x, y, z = powers

    def comm(a, b):
        g, gi = a
        h, hi = b
        return t.mul(g, h, gi, hi), t.mul(h, g, hi, gi)

    results = {}
    c = y
    for j in range(2, t.order+1):
        pair = comm(x if j % 2 == 0 else z, c)
        for sign, h in zip((-1, 1), pair):
            assert h[t.one][0] == 1
            assert min(i for d, a in h.items() for i in a if i or d != t.one) == j
            f = t.mul(beta, h, close=True)[()]
            ell = logarithm(f, t.order)
            assert not any(ell[1:j]) and ell[j] == sign*3*(D*n)**j//4
            for r in range(j+1, t.order+1):
                for p, nu in ((2, 5), (3, 1)):
                    bound = (j-4-3*(r-j))*nu
                    assert (ell[r]/Fraction(p)**bound).denominator % p
            results[j, sign] = ell
        if j < t.order:
            c = pair if j % 2 == 0 else comm(x, c)
    return results


def cancel(logs, k):
    # Each u^r coefficient is polynomial in n of degree <= r. Expand each
    # G^n by the binomial theorem using G-1 = O(u). Multiplication, closure
    # and the formal logarithm preserve this bound. Use Newton differences
    # at n=0,...,r and check the next sample before evaluating large powers.
    def coefficient(j, sign, r, n):
        row = [0] + [logs[m][j, sign][r] for m in range(1, r+2)]
        value = 0
        for i in range(r+1):
            value += comb(n, i)*row[0]
            row = [b-a for a, b in zip(row, row[1:])]
        assert row == [0]
        return value

    t = TL(2, k)
    trefoil = t.mul(t.braid([1]*3), t.braid([]), close=True)[()]
    assert trefoil == t.poly((1, -4), (1, -12), (-1, -16))
    ell = [D**(10*(k+1))*x for x in logarithm(trefoil, k)]
    digits = []
    for j in range(2, k+1):
        repeat = D**(10*(k-j))
        q = ell[j]/(repeat*(3*D**j//4))
        assert q.denominator == 1
        sign = -1 if q > 0 else 1
        m, n, count = abs(int(q)), 1, 0
        while m:
            m, h = divmod(m, 2**j)
            if h:
                count += 1
                for r in range(j, k+1):
                    ell[r] += repeat*h*coefficient(j, sign, r, n)
            n *= 2
        assert not any(ell[:j+1])
        digits.append(count)
    print(f'Trefoil input, k={k}: log coefficients cleared, nonzero digit counts', *digits)


def five():
    t = TL(5, 10)
    beta = t.braid([1, 2, 3, 4])
    assert t.mul(beta, t.braid([]), close=True) == {(): {0: 1}}
    words = ['xy', 'yx', 'zxy', 'zyx', 'xyz', 'yxz']
    table = []
    for w in words:
        h = t.braid([' xyz'.index(c) for c in w])
        table.append((-1)**len(w)*t.mul(beta, h, close=True)[()][0])
    assert table == [1, 4, 2, 8, 2, 2]
    print('TL5 closure table:', *table)
    base = powers = generators(t)
    print('All 100 pair sums and the three braid derivatives passed')
    k = 5
    logs = {}
    for n in range(1, k+2):
        if n == 3:
            t = TL(5, k)
        if n > 1:
            powers = [tuple(t.mul(g, h) for g, h in zip(pair, gen))
                      for pair, gen in zip(powers, base)]
        logs[n] = corrections(t, powers, n)
    print('M=2, n=1,2, j=2..10: both signs, leading terms and valuations through degree 10')
    cancel(logs, k)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    layers()
    full_twist()
    five()


def endpoints():
    from math import factorial
    from fractions import Fraction as Q
    # Bound theta by 46/25 and compare f(121/125) exactly.
    t = Q(46, 25)
    assert t**3 > t**2+t+1
    assert Q(246, 125)**246 * Q(4, 125)**4 > t**250

    def det(matrix):
        total = Q(1)
        for i, row in enumerate(matrix):
            pivot = row[i]
            total *= pivot
            for later in matrix[i+1:]:
                ratio = Q(later[i], pivot)
                for k in range(i, len(row)):
                    later[k] -= ratio*row[k]
        return total

    def gram(n, r):
        return det([[sum(x**(a+b) for x in range(n)) for a in range(r)]
                    for b in range(r)])

    for n in range(1, 13):
        for r in range(1, n+1):
            assert gram(n, r)/gram(n+1, r) == Q(factorial(n)**2, factorial(n+r)*factorial(n-r))
    print("Gram ratios for 1 <= r <= n <= 12 and the 0.968 comparison passed")

    def cutoff(n, bound):
        a, b = 0, n+1
        rhs = factorial(n)**2 * bound**2
        while b-a > 1:
            m = (a+b)//2
            if factorial(n+m)*factorial(n-m) <= rhs:
                a = m
            else:
                b = m
        return a+1

    print("N | first possible disagreement no later than (norm <= 10, <= 100, <= 1.84^N)")
    for n in (50, 100, 500, 1000, 5000):
        print(n, *(cutoff(n, bound) for bound in (10, 100, t**n)))


if __name__ == '__main__':
    endpoints()
