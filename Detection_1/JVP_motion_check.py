#!/usr/bin/env python3
"""Exact enumeration for post braids. Run with Python 3.10+ and assertions.

Requires JVP_three_post_check.py in this directory for the independent
specialization at -4 and the Wirtinger/Tietze verification. Word products
use the rightmost factor first, unlike that file's chronological strings.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
import JVP_three_post_check as direct


# Finite Laurent dictionaries, keyed by signed exponents. The empty dict is 0.
def add(*args):
    out = Counter()
    for f in args:
        out.update(f)
    return {k: v for k, v in out.items() if v}


def shift(f, n, c=1):
    return {j+n: c*a for j, a in f.items()}


def mul(*args):
    f = {0: 1}
    for g in args:
        f = add(*(shift(f, k, a) for k, a in g.items()))
    return f


one = {0: 1}
S, T = {-1: 1, 0: 1, 1: 1}, {-1: 1, 1: 1}
U, L = {0: 1, 2: 1}, {0: 1, 1: -1}
zero = (0, 0, 0)


def neg_t(n):
    return {n: 1 if n % 2 == 0 else -1}


def target(n, k, minus):
    """Compute (1-t)^2 times the required W, then divide exactly."""
    d = [one if i != minus else {-1: -1} for i in range(3)]
    K = sum(k)
    g = mul(L, L, S, S)
    for i in range(3):
        p, q = (i+1) % 3, (i+2) % 3
        pair = add(mul(T, neg_t(n[i])), {2*n[i]: 1})
        g = add(g, mul(U, U, d[p], d[q], add(one, {2*k[i]: -1})),
                mul(U, L, d[i], add(S, shift(pair, 2*(K-k[i]), -1))))
    g = add(shift(g, -2*K), shift(mul(T, L, L, neg_t(sum(n))), 0, -1))
    h = {}
    while g:
        x = min(g)
        if x+2 > max(g):
            return None
        h[x] = g[x]
        g = add(g, shift(mul(L, L), x, -g[x]))
    return h


def determinant(n, k, minus):
    a, b, c = [(1 if i != minus else -1)-4*k[i] for i in range(3)]
    x, y, z = n
    return a*b*c-4*(a*x*x+b*y*y+c*z*z)+16*x*y*z


def links(word):
    p, n = list(range(3)), [0]*3
    for letter in word[::-1]:
        i = int(letter in "Yy")
        n[p[2-2*i]] += 1 if letter.isupper() else -1
        p[i], p[i+1] = p[i+1], p[i]
    return tuple(n), tuple(p)


def extremes(w):
    length = len(w)
    if not length:
        return -2, 2
    if len(set(w)) == 1:
        return ((length-2, 2*length+1-(length == 1)) if w[0] == 'X'
                else (-2*length-1+(length == 1), 2-length))

    def outside(c):
        return sum(length-len(u.lstrip(c)) for u in (w, w[::-1]))

    a, b = w.count('X'), w.count('y')
    return (-length-b-1+2*outside('X')+(b == 1),
            length+a+1-2*outside('y')-(a == 1))


def coefficient(word):
    """l times the three-dimensional quotient applied to e_1."""
    a, b, c = one, {}, {}
    for l in word[::-1]:
        if l == 'X':
            a, b, c = (add(shift(a, 1, -1), b, shift(b, 1)), shift(b, -1),
                       add(shift(a, 1, -1), shift(b, 1), shift(c, 2)))
        else:
            assert l == 'y'
            a, b, c = (add(shift(a, -1, -1), c, shift(c, 1)),
                       add(shift(a, -2, -1), shift(b, -2), shift(c, -1)),
                       shift(c, 1))
    return add(mul(add(mul(S, S), shift(T, 0, -1)), a),
               mul({0: -1, 1: -1}, S, add(b, c)))


def delta(d):
    return "XYX"*d if d >= 0 else "xyx"*(-d)


@lru_cache(None)
def forms(width, exponent):
    """Materialize both possible final half twists. No prefix pruning."""
    rows = []
    for size in range(width+1):
        for letters in product("Xy", repeat=size):
            w = ''.join(letters)
            d, remainder = divmod(exponent-w.count("X")+w.count("y"), 3)
            if remainder:
                continue
            lo, hi = extremes(w)
            if hi-lo != width:
                continue
            for eps in range(2 if w else 1):
                braid = delta(d-eps)+w+delta(eps)
                n, p = links(braid)
                rows.append((n, p, lo+2*d, w, d, braid))
    return tuple(rows)


def cases(mixed):
    if not mixed:
        for n in product(range(-3, 4), repeat=3):
            m = sum(a % 2 for a in n)
            for k in product(range(-2, 1), repeat=3):
                if sum(k) == -m and determinant(n, k, 3) == 1:
                    yield n, k, 3
    else:
        for minus in range(3):
            for n in product(range(-3, 4), repeat=3):
                r = abs(n[minus])
                if sorted(map(abs, n)) == [0, r, r] and determinant(n, zero, minus) == -1:
                    yield n, zero, minus


def verify(mixed):
    counts, spans = Counter(), Counter()
    for n, k, minus in cases(mixed):
        f = target(n, k, minus)
        if not f:
            continue
        width = max(f)-min(f)
        spans[width] += 1
        for ns, p, lo, w, d, braid in forms(width, sum(n)):
            if n != ns or min(f) != lo or f != shift(coefficient(w), 2*d):
                continue
            # Check against the earlier four-dimensional action and group.
            u, perm = direct.u0, direct.p0
            for letter in braid[::-1]:
                u, perm = direct.letter(u, perm, letter)
            assert perm == p and (minus, k) in direct.solve(u, p, len(braid))
            visits, signs = direct.diagram(braid[::-1], p, zero, minus, k)
            assert direct.certify(visits, signs), (braid, k, minus)
            counts[''.join("ABC"[i] for i in p[::-1])] += 1
    print("Mixed, small r" if mixed else "All positive", "widths", dict(sorted(spans.items())))
    print("Certified by second visit order", dict(sorted(counts.items())))
    assert max(spans) == (14 if mixed else 9)
    assert sum(counts.values()) == (35 if mixed else 63)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for size in range(9):
        for letters in product("Xy", repeat=size):
            word = ''.join(letters)
            f = coefficient(word)
            assert (min(f), max(f)) == extremes(word)
    for mixed in (False, True):
        verify(mixed)


def projection_checks():
    """Check the local inputs of the two-conjugate argument and its example."""
    import sympy as sp
    from JVP_conductor12_check import A, B, C, X, Y, I, t
    clean = lambda a: a.applyfunc(sp.cancel)
    P = clean((t*C-I)/(t**3-1))
    assert clean(P**2-P).is_zero_matrix
    assert P[:, [0, 2]] == I[:, [0, 2]]
    assert clean(P).trace().simplify() == 2
    for entry in P:
        num, den = sp.fraction(sp.cancel((1+t+t**-1)*entry))
        assert sp.Poly(num, t, domain=sp.ZZ) is not None
        assert sp.Poly(den, t).is_monomial and sp.Poly(den, t).LC() == 1
    order = [0, 3, 1, 2]
    for M in (X**2, Y**2, Y*X**2*Y.inv(), A, B, C, P):
        assert M.subs(t, -1).extract(order, order).is_lower
    phi = (1+sp.sqrt(5))/2
    assert sp.simplify((3-phi)*(phi+1)/phi**2) == 3-phi > 1
    h = clean(A*B*A.inv()*B.inv())
    Q = clean(h*P*h.inv())
    R = clean(P*(I-Q)).extract([0, 2], [0, 2])
    assert R.subs(t, 1).is_zero_matrix
    assert R.subs(t, -1).trace() == 0
    assert R.subs(t, -1).det() == 0
    assert sp.cancel(R.trace()) != 0
    # Generic closed form for l X^p with formal variables z=(-t)^p and d=t^(2p).
    z, d = sp.symbols("z d")
    T0, S0 = t+1/t, 1+t+1/t

    def row(r, v):
        return sp.Matrix([[r*T0**2+v*S0, -(1+t)*(r*T0+v), -(1+t)*S0*v]])

    assert clean(row(z, d)*X[:3, :3]-row(-t*z, t**2*d)).is_zero_matrix
    assert clean(row(z, d)*Y[:3, :3].inv()[:, 0] -
                 sp.Matrix([[z*(1-t)*T0/t-d]])).is_zero_matrix
    print("Projection integrality, triangularity at -1, fifth-root bound and row recurrence passed.")


if __name__ == "__main__":
    projection_checks()
