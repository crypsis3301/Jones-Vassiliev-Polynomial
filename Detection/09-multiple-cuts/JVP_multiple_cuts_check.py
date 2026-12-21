#!/usr/bin/env python3
"""Exact examples for Geometric descent at cuts of arbitrary width.
Python 3.10+ with SymPy, run without -O. No external data.
"""
from collections import Counter
from itertools import permutations, product
from math import comb
import sympy as sp

t = sp.Symbol("t")
S = t+1+1/t


def add(*ps):
    a = Counter()
    for p in ps:
        a.update(p)
    return {k: v for k, v in a.items() if v}


def shift(p, n, s=1):
    return {i+n: s*a for i, a in p.items()}


def mul_loop(p):
    return add(shift(p, 2, -1), shift(p, -2, -1))


def bracket(word, n):
    """Close an n-braid by an exterior return for each moving strand."""
    start = tuple(reversed(range(2*n)))
    states = {start: {0: 1}}
    for letter in word:
        i = n+abs(letter)-1
        s = 1 if letter > 0 else -1
        new = {}
        for p, poly in states.items():
            a, b = p[i:i+2]
            if a == i+1:
                new[p] = add(new.get(p, {}), shift(poly, -3*s, -1))
            else:
                q = list(p)
                q[a], q[b] = b, a
                q[i], q[i+1] = i+1, i
                q = tuple(q)
                new[p] = add(new.get(p, {}), shift(poly, s))
                new[q] = add(new.get(q, {}), shift(poly, -s))
        states = new
    total = {}
    for p, poly in states.items():
        unseen = set(range(2*n))
        loops = 0
        while unseen:
            i = next(iter(unseen))
            loops += 1
            while i in unseen:
                unseen.remove(i)
                unseen.remove(p[i])
                i = start[p[i]]
        for _ in range(loops-1):
            poly = mul_loop(poly)
        total = add(total, poly)
    wr = sum(1 if i > 0 else -1 for i in word)
    assert all((3*wr-j) % 4 == 0 for j in total)
    return sum((-1)**(wr % 2)*a*t**((3*wr-j)//4) for j, a in total.items())


def shadow(w, n, root):
    path = []
    x = 1
    for _ in range(n):
        for i, k in enumerate(w):
            if x in (k, k+1):
                path.append((i, 1 if x == k else -1))
                x = 2*k+1-x
        if x == 1:
            break
    assert x == 1 and len(path) == 2*len(w)
    pos = [[] for _ in w]
    eta = [0]*len(w)
    for j, (i, sign) in enumerate(path[root:]+path[:root]):
        if not pos[i]:
            eta[i] = sign
        pos[i].append(j)
    degrees = [sum((l < a < r) != (l < b < r) for a, b in pos) for l, r in pos]
    assert min(degrees) > 0
    return eta, pos


def cut_table(w, n, root, cut, i, j, A, B):
    eta, pos = shadow(w, n, root)
    assert pos[i][1] < cut <= pos[j][0]
    assert pos[A][0] < pos[B][0] < cut <= pos[B][1] < pos[A][1]
    def V(F):
        return bracket([x*s*(-1 if k in F else 1)
                        for k, (x, s) in enumerate(zip(w, eta))], n)
    b, c = [(1-t**(-3*eta[x]))/(1+t**(-eta[x])) for x in (A, B)]
    tables = []
    for X in [set(), {i}, {j}, {i, j}]:
        v, va, vb, vab = [V(X | T) for T in [set(), {A}, {B}, {A, B}]]
        p = [v, v+(va-v)/b, v+(vb-v)/c,
             v+(va-v)/b+(vb-v)/c+(vab-va-vb+v)/(b*c)]
        p = list(map(sp.factor, p))
        assert sp.cancel((1-b)*(1-c)*p[0]+b*(1-c)*p[1]+(1-b)*c*p[2]+b*c*p[3]-vab) == 0
        assert sp.limit(p[3], t, 1) == 1
        assert sp.simplify(p[3].diff(t).subs(t, -1)
                           -p[1].diff(t).subs(t, -1)-p[2].diff(t).subs(t, -1)
                           +p[0].diff(t).subs(t, -1)) == 0
        tables.append(([v, va, vb, vab], p))
    print('Shadow', w, 'signs', eta, 'selected intervals', [pos[k] for k in (i,j,A,B)])
    for row in tables:
        print(*row)
    return tables


def transformed(values, signs):
    """Input is indexed by bit mask (bit 0 first). Apply (1) in q*2^q steps."""
    assert len(values) == 2**len(signs) and all(s in (-1, 1) for s in signs)
    p = list(map(sp.sympify, values))
    for i, s in enumerate(signs):
        b = (1-t**(3*s))/(1+t**s)
        for j in range(len(p)):
            if j & (1 << i):
                base = p[j ^ (1 << i)]
                p[j] = sp.cancel(base+(p[j]-base)/b)
    return p


def laurent(x):
    """Return rational coefficients, or None for a non-Laurent function."""
    p, q = sp.cancel(x).as_numer_denom()
    q = sp.Poly(q, t)
    if len(q.terms()) != 1:
        return None
    d = q.degree()
    return {i-d: c/q.LC() for (i,), c in sp.Poly(p, t).terms() if c}


def half_exp(x):
    L = laurent(x)
    if L is not None and len(L) == 1:
        d, c = next(iter(L.items()))
        if c == 1 and d % 2 == 0:
            return d//2
    return None


def calibrate(values, signs):
    """Return the simultaneous internal turns of Proposition 3.2, or None."""
    p = transformed(values, signs)
    turns = [half_exp(p[1 << i]) for i in range(len(signs))]
    if None in turns:
        return None
    for j, v in enumerate(p):
        k = sum(h for i, h in enumerate(turns) if j & (1 << i))
        if sp.cancel(v-t**(2*k)) != 0:
            return None
    return turns


def orbit_from_tests(plain, meridian, signs=(1,1)):
    """Proposition 6.1. Supply coherent terminal data in order (), A, B, AB.
    The second list uses the extra A meridian on the same upper tangle.
    Returns a witness (word, a, b) or None. The search can be exponential.
    """
    w = transformed(plain, signs)
    v = transformed(meridian, signs)
    ka, kb = map(half_exp, w[1:3])
    if w[0] != 1 or ka is None or kb is None:
        return None
    if any(sp.cancel(x-y) != 0 for x, y in zip(v[:3], (w[0], t**2*w[1], w[2]))):
        raise ValueError("The two sets of measurements are inconsistent")
    pb = w[3]
    pa = (v[3]-pb/t)/(1-t)
    x, y = laurent(S*pa), laurent(S*pb)
    if x is None or y is None:
        return None  # candidate orbit always has both scaled entries Laurent
    return search(x, y, ka, kb)


def test_search():
    # Plain AB and additional A AB measurements from the six-point bracket
    # of the two-switch companion, with W=ABA and no internal twists.
    b = (1-t**3)/(1+t)
    def solo(k):
        return sp.cancel(1-b+b*t**(2*k))
    v = -t**8+2*t**7-4*t**6+6*t**5-7*t**4+8*t**3-6*t**2+5*t-3+1/t
    u = -t**10+2*t**9-3*t**8+3*t**7-2*t**6+3*t**4-4*t**3+6*t**2-6*t+5-3/t+t**-2
    x = [1, solo(2), solo(1), v]
    y = [1, solo(3), solo(1), u]
    assert calibrate(x, (1,1)) is None
    witness = orbit_from_tests(x, y)
    assert witness == ((1,2,1), 0, 0)
    print('Recovered motion from eight polynomials', witness)
    turns = (-1, 2, 3)
    vals = [sp.prod(solo(k) for i, k in enumerate(turns) if mask & (1 << i))
            for mask in range(8)]
    assert calibrate(vals, (1,1,1)) == list(turns)



def examples():
    tab = cut_table((1,1,1,2,1,2), 3, 1, 6, 1, 4, 3, 5)
    assert tab[0][0] == tab[3][0] == [1]*4
    assert calibrate(tab[1][0], (-1, 1)) is None
    x, y = tab[1][1], tab[2][1]
    assert x[1] == x[2] == t**2 and y[1] == y[2] == t**-2
    assert sp.cancel(x[3]-t*(t**3+t+1)/(t*t+t+1)) == 0
    assert sp.cancel(y[3]-(t**3+t*t+1)/(t*t*(t*t+t+1))) == 0
    assert sp.cancel(1-x[3]*y[3]) != 0
    tab = cut_table((3,1,2,1,3,2,3,4,4,3,3,2,4,3), 5, 5, 13, 8, 13, 1, 3)
    assert all(v[0] == v[3] == 1 for v, p in tab)
    assert calibrate(tab[1][0], (1, -1)) is None
    for _, p in tab[1:3]:
        assert all(sp.cancel(u-1+t-t**-3) == 0 for u in p[1:3])


def words(n):
    """Freely reduced nonempty words ending with A or its inverse."""
    if n == 1:
        yield (1,)
        yield (-1,)
    else:
        for w in words(n-1):
            for i in (-2, -1, 1, 2):
                if w[0] != -i:
                    yield (i,)+w


def coords(word):
    """S times (p_A,p_B), in t.  Start with S times (c,1)."""
    x, y = {0: -1}, {-1: 1, 0: 1, 1: 1}
    for letter in word[::-1]:
        if abs(letter) == 2:
            x, y = y, x
        h = 1 if letter > 0 else -1
        # c(t^{2h}-t^{-h}) = 1-t^h.
        x, y = shift(x, 2*h), add(shift(y, -h), x, shift(x, h, -1))
        if abs(letter) == 2:
            x, y = y, x
    return x, y


def width(p):
    return max(p)-min(p)-2  # denominator S


def search(pa, pb, ka, kb):
    """Inputs S*p_A, S*p_B as Laurent dictionaries and singleton half-exponents."""
    bound = max([0]+[width(p) for p in (pa, pb) if p])
    for n in range(bound+1):
        for w in (words(n) if n else [()]):
            a = w.count(1)-w.count(-1)-ka
            b = w.count(2)-w.count(-2)-kb
            test = tuple(shift(z, -2*(a+b)) for z in coords(w))
            if test == (pa, pb):
                return w, a, b
    return None


def word_checks():
    count = 0
    for n in range(1, 8):
        for w in words(n):
            same = sum(x != y and x*y > 0 for x, y in zip(w, w[1:]))
            p = coords(w)[1 if abs(w[0]) == 1 else 0]
            assert p and width(p) == 3*n-2*same-2 >= n
            count += 1
    print(count, 'width identities')
    assert search(*coords((1, 2, 1)), 2, 1) == ((1, 2, 1), 0, 0)
    assert search({0: -1}, {0: 2}, 0, 0) is None  # formal inconsistent data


def commutators():
    # S*(p_B-1) as a Laurent dictionary. At the first nonzero
    # Taylor term multiply by (-3/2)^2 / S(1) = 3/4.
    w = (2,)
    for j in range(1, 8):
        if j in (3, 5, 7):
            y = add(coords(w)[1], {-1: -1, 0: -1, 1: -1})
            # Shift Laurent support to zero before binomial expansion.
            base = min(y)
            co = [sum(a*comb(i-base, d) for i, a in y.items())
                  for d in range(j+1)]
            assert co[:-1] == [0]*j
            assert 3*co[-1] == 16*3**(j-2)
            print('commutator', j, 'leading coefficient', 3*co[-1]//4)
        w = (1,)+w+(-1,)+tuple(-i for i in w[::-1])


def rank_checks():
    """Evaluate ordered products of traceless matrices at t=1."""
    # Basis H, E, F for traceless 2 x 2 matrices.
    B = ((1,0,0,-1), (0,1,0,0), (0,0,1,0))
    def mul(x, y):
        a,b,c,d = x
        e,f,g,h = y
        return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
    for r in range(6):
        perms = list(permutations(range(r)))
        data = []
        for args in product(B, repeat=r):
            cols = []
            for p in perms:
                x = (1,0,0,1)
                for i in p:
                    x = mul(x, args[i])
                cols.append(x)
            data.extend(zip(*cols))
        rank = sp.polys.matrices.DomainMatrix.from_list(data, sp.ZZ).rank()
        expected = sum((-1)**j*comb(r,j)*(comb(2*(r+1-j),r+1-j)//(r+2-j)) for j in range(r+1))
        assert rank == expected
        print('active posts', r, 'rank', rank)


if __name__ == '__main__':
    examples()
    test_search()
    word_checks()
    commutators()
    rank_checks()

