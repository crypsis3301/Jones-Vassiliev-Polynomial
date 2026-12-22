#!/usr/bin/env python3
"""All meridian powers and all three internal turns, up to three syllables.

Requires SymPy and JVP_three_post_check.py. Labels 0,1,2 are A,B,C.
The variable neg is the negative label or 3 if all signs are positive.
None denotes an unrestricted integer, including zero in the group check.
"""
from random import Random
from JVP_three_post_check import diagram, easy, certify, inv, eliminate
import sympy as s
from itertools import product, permutations, combinations
from functools import lru_cache
from math import gcd, lcm
from fractions import Fraction as F
from collections import Counter
t = s.symbols('t')
S = 1 + t + 1 / t
X = s.Matrix([[-t, t + 1, 0, 0], [0, 1 / t, 0, 0], [-t, t, t ** 2, 0], [0, 1, 0, -t]])
Y = X.extract([0, 2, 1, 3], [0, 2, 1, 3])
Z = s.Matrix([[t ** 2, 1 - t ** 2, 0, 1 - t ** 2], [0, 1 / t, 0, 0], [0, 0, t ** 2, 1 - t], [0, 0, 0, 1 / t]]) / t ** 2
U = s.Matrix([[-t, 0], [-t, t ** 2]])
V = s.Matrix([[1, 1 / t ** 2 - 1], [0, t ** (-3)]])
M = {2: ((U * V * U.inv()).applyfunc(s.expand), V), 3: ((X * Y * Z * Y.inv() * X.inv()).applyfunc(s.expand), (Y * Z * Y.inv()).applyfunc(s.expand), Z)}
R = {2: s.Matrix([[S * S, -(1 + t) * S]]), 3: s.Matrix([[S * S, -(1 + t) * S, -(1 + t) * S, -(1 + t) * (1 + t * t) / t]])}
orders = ['', 'X', 'Y', 'XY', 'YX', 'XYX']
ends = [(2, 1, 0), (2, 0, 1), (1, 2, 0), (0, 2, 1), (1, 0, 2), (0, 1, 2)]
labels = (0, 1, 2)
masks = list(product([0, 1], repeat=3))

def terms(p):
    """Convert a Laurent polynomial to its exact degree dictionary."""
    values = {}
    for z in s.expand(p).as_ordered_terms():
        if z == 0:
            continue
        degree = int(z.as_powers_dict().get(t, 0))
        coef = int(z.as_coeff_Mul()[0])
        assert degree not in values and z == coef * t ** degree
        values[degree] = coef
    return values

@lru_cache(None)
def interp(o, seq, neg):
    """Expand the three-post formula in the independent monomials t^(-3j). Each active sector has the common denominator cleared."""
    e = ends[o]
    size = len(seq)
    a = [t + t ** 3 if i != neg else (t * t + 1) / t ** 2 for i in labels]
    b = [1 - t ** 3 if i != neg else (t ** 3 - 1) / t ** 2 for i in labels]
    for i in labels:
        assert (a[i] + b[i] - 1 - t).expand() == 0
    out = []
    for bits in masks:
        J = tuple((i for i in labels if bits[i]))
        r = len(J)
        coef = s.prod((b[i] if bits[i] else a[i] for i in labels))
        if not J:
            coef -= (1 + t) ** 3
        if r < 2:
            out.append((bits, (0,) * size, terms(coef * S ** 2 * (t ** (-3) - 1) ** size)))
            continue
        row = R[r]
        if r == 3:
            for l in orders[o][::-1]:
                row = (row * (X if l == 'X' else Y).inv()).applyfunc(s.expand)
        elif e.index(J[0]) < e.index(J[1]):
            row = (row * U.inv()).applyfunc(s.expand)
        for choices in product([0, 1], repeat=size):
            v = s.eye(M[r][0].rows)[:, 0]
            for h, i in zip(choices, seq):
                if i not in J:
                    if h:
                        break
                    v = v * (t ** (-3) - 1)
                else:
                    P = M[r][J.index(i)]
                    v = (P - s.eye(P.rows) if h else s.eye(P.rows) / t ** 3 - P) * v
                v = v.applyfunc(s.expand)
            else:
                val = terms((row * v)[0] * coef)
                if val:
                    out.append((bits, choices, val))
    return out

def intersections(o, seq, neg, k, extra=None):
    """Find all exponent flats by canceling extreme Laurent coefficients."""
    E = []
    for bits, choices, val in interp(o, seq, neg):
        m = tuple((-3 * x for x in choices))
        if extra is not None:
            m += (2 * sum((a * b for a, b in zip(bits, extra))),)
        E.append((m + (2 * sum((a * b for a, b in zip(bits, k))),), val))
    n = len(m)

    def moment(t):
        """The order n+3 moment at zero or a standard basis vector."""
        return sum((c * (a[-1] + u + (0 if t == n else a[t])) ** (3 + len(seq)) for a, g in E for u, c in g.items()))
    c = moment(n)
    initial = tuple((moment(i) - c for i in range(n))) + (c,)
    seen = set()

    def on(free, den):
        """The original variables restricted to a flat have rows free / den."""
        if (free, den) in seen:
            return
        seen.add((free, den))
        # Merge terms with identical linear parts before testing extrema.
        tables = {}
        constant_row = (0,) * n + (den,)
        for a, g in E:
            code = tuple((sum((x * y for x, y in zip(a, col))) for col in zip(*free, constant_row)))
            l = code[:-1]
            d = code[-1]
            b = tables.setdefault(l, {})
            for u, p in g.items():
                z = u * den + d
                b[z] = b.get(z, 0) + p
        tables = {a: {u: c for u, c in g.items() if c} for a, g in tables.items() if any(g.values())}
        if not tables:
            yield tuple((tuple((F(x, den) for x in row)) for row in free))
            return
        if len(tables) == 1:
            return

        def cand(fn):
            """Opposite-sign pairs of extreme coefficients give possible ties."""
            r = []
            for a, g in tables.items():
                v = fn(g)
                r.append((a + (v,), g[v]))
            return [tuple((x - y for x, y in zip(a, b))) for (a, u), (b, v) in combinations(r, 2) if u * v < 0]
        opts = min(cand(min), cand(max), key=len)
        # At the root only, the cubic Jones condition is affine.
        if den == 1 and len(seen) == 1 and any(initial):
            opts = [initial]
        # Solve one new linear equation, retaining only possible integer points.
        for v in opts:
            g = gcd(*v[:-1])
            if not g or v[-1] % g:
                continue
            m = next((i for i, x in enumerate(v) if x))
            p = v[m]
            g *= 1 if p > 0 else -1
            h = p // g
            sub = tuple((tuple((x * h - a[m] * (y // g) for x, y in zip(a, v))) for a in free))
            d = gcd(den * h, *(x for a in sub for x in a))
            if d != 1:
                sub = tuple((tuple((x // d for x in a)) for a in sub))
            if any((not any(r) for r in sub[:len(seq)])):
                continue
            if any((r[-1] % gcd(den * h // d, *r[:-1]) for r in sub)):
                continue
            yield from on(sub, den * h // d)
    return list(on(tuple((tuple((int(i == j) for i in range(n + 1))) for j in range(n))), 1))

def link(w, turns, j, e, mirror):
    """Build a group mapping onto the knot group for every filling of *."""
    R = []
    p = [1, -1, 2, -2, 3, -3, 4, -4]

    def cross(g):
        g *= mirror
        i = abs(g)
        a, b = p[i:i + 2]
        c = len(R) + 6
        if g > 0:
            R.append((a, b, -a, -c))
            p[i:i + 2] = (c, a)
        else:
            R.append((-b, a, b, -c))
            p[i:i + 2] = (b, c)
    for l in w:
        if l == '*':
            # 5 conjugates the moving triple and commutes with its product.
            q = p[-3:]
            R.append((5, *q, -5, *inv(q)))
            for i in range(5, 8):
                c = len(R) + 5
                R.append((5, p[i], -5, -c))
                p[i] = c
        else:
            for g in {'X': [2, 1, 3, 2], 'Y': [4, 3, 5, 4], 'Z': [6, 5, 5, 6]}[l.upper()]:
                cross(g if l.isupper() else -g)
    for i, b in enumerate(turns):
        for _ in range(abs(b) * 2):
            cross((1 + 2 * i) * (1 if b > 0 else -1))
    for i in (6, 4, 2):
        l = i if e[(6 - i) // 2] == j else -i
        cross(l)
        cross(l)
        R.append(tuple(p[-3:-1]))
        del p[-3:-1]
    R.append(tuple(p))
    assert len({abs(v) for r in R for v in r}) == len(R)
    return R

def check(o, seq, neg, k, j):
    """Certify one knot or an entire free line. The string is chronological."""
    e = ends[o]
    p = e[::-1]
    n = [0] * 3
    w = ''
    for i, u in zip(seq, j):
        n[i] += u or 0
        l = ['xy', 'y', ''][i]
        r = l[::-1].upper()
        w += l + (('Z' if u > 0 else 'z') * abs(u) if u != None else '*') + r
    w += orders[o].lower()
    if '*' not in w:
        D, s = diagram(w, p, n, neg, k)
        return certify(easy(D, s), s)
    turns = [n[i] - k[i] for i in p]
    for mirror in [1, -1]:
        R = link(w, turns, neg, e, mirror)
        for i in range(6):
            if eliminate(R, False, True) or eliminate(R, True, True):
                return True
            Random(i).shuffle(R)
    return False

def cases(n):
    """Fix the shorter majority winding and eliminate the minority winding."""
    for o, e in enumerate(ends):
        for seq in product(labels, repeat=n):
            if seq and (seq[0] == 2 or seq[-1] == e[0]) or any((a == b for a, b in zip(seq, seq[1:]))):
                continue
            for k in product(range(-2, 1), repeat=3):
                if sum(k) == -len(orders[o]) and (o != 5 or min(k) == -2):
                    yield (o, seq, 3, k, None)
            for neg in labels:
                m = sum((-1 if neg in (u, v) else 1 for u, v in combinations(labels, 2) if e.index(u) < e.index(v)))
                for x, y in permutations((i for i in labels if i != neg)):
                    for a in range(-2, 3):
                        if o == 5 and a:
                            continue
                        k = [0] * 3
                        k[x] = a
                        k[neg] = a + m
                        yield (o, seq, neg, tuple(k), tuple((int(i != x) for i in labels)))

def hit(n):
    """Deduplicate and absorb isolated points lying on a verified line."""
    cand = set()
    total = 0
    for o, seq, neg, k, extra in cases(n):
        total += 1
        for v in intersections(o, seq, neg, k, extra):
            assert all((x.denominator == 1 for r in v for x in r))
            w = tuple((None if any(r[:-1]) else int(r[-1]) for r in v))
            assert w.count(None) <= 1 and (extra == None or w[-1] != None), (o, seq, neg, k, extra, w)
            if extra:
                a = k[extra.index(0)]
                if abs(w[-1]) < abs(a):
                    continue
                kk = tuple((ki + f * w[-1] for ki, f in zip(k, extra)))
            else:
                kk = k
            cand.add((o, seq, neg, kk, w[:n]))
    print(n, 'powers,', total, 'systems,', len(cand), 'solutions before merging')
    return sorted([r for r in cand if not any((u[:4] == r[:4] and any((y == None for y in u[-1])) and all((x == y or y == None for x, y in zip(r[-1], u[-1]))) for u in cand if u != r))], key=str)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable all assertions.')
    totals = Counter()
    for n in range(4):
        results = hit(n)
        counts = Counter()
        for case in results:
            o, seq, neg, k, powers = case
            if not check(*case):
                print("UNRESOLVED", case, flush=True)
                raise RuntimeError("Group not certified.")
            counts[o, None in powers] += 1
        print("points, lines", [(counts[o, False], counts[o, True]) for o in range(6)], flush=True)
        totals.update(counts)
    print("all orders",[(totals[o, False], totals[o, True]) for o in range(6)])
