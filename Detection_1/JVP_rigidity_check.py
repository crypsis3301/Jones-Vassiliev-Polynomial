#!/usr/bin/env python3
"""Exact arithmetic for JVP_rigidity.tex. Requires Python 3.10+ and SymPy.

For a custom presentation feed equation(signs, cube) all reference resolutions
as Laurent expressions in t. Masks index the labels in order, from bit zero.
lift(H, m, p) returns the integral solution above a residue hit, or None.
Only integer polynomial arithmetic is used for the level tests.
"""
from collections import Counter, defaultdict
from itertools import product
from math import prod
import sympy as sp

t = sp.Symbol('t')


def a(s):
    return (t+t**3 if s == 1 else 1+t**-2)/(1+t)


def laurent(poly):
    """Convert an integral Laurent expression to exponent -> coefficient."""
    if poly == 0:
        return {}
    num, den = sp.cancel(poly).as_numer_denom()
    d = sp.Poly(den, t)
    assert d.is_monomial and d.LC() == 1
    return {int(j-d.degree()): int(c) for (j,), c in sp.Poly(num, t, domain=sp.ZZ).terms()
            if c != 0}


def indices(mask, q):
    return [i for i in range(q) if mask >> i & 1]


def subset_sum(mask, vector):
    return sum(vector[i] for i in indices(mask, len(vector)))


def equation(signs, cube):
    """Return (dimension, {(reference exponent, mask): signed coefficient})."""
    q = len(signs)
    assert all(s in (-1, 1) for s in signs) and len(cube) == 1 << q
    coeffs = defaultdict(int)
    coeffs[0] = -(1+t)**q
    for mask in range(1 << q):
        op = sp.cancel(cube[mask] * (1+t)**q *
                       prod(a(s) for i, s in enumerate(signs) if not mask >> i & 1))
        sub = (1 << q) - 1 - mask
        while True:
            coeffs[mask | sub] += (-1)**sub.bit_count() * op
            if not sub:
                break
            sub = (sub-1) & ~mask
    H = {(j, m): c for m, v in coeffs.items() for j, c in laurent(v).items()}
    assert sum(H.values()) == 0
    return q, H


def bounds(data):
    q, H = data
    powers = [j for j, _ in H]
    B = max(powers)-min(powers)
    M = sum(map(abs, H.values()))
    return B, M, (q+1)**(q+1)*max(1, B)**2  # P squared


def evaluate(data, turns):
    q, H = data
    assert len(turns) == q
    return sp.cancel(1 + sum(c*t**(j+2*subset_sum(D, turns))
                             for (j, D), c in H.items())/(1+t)**q)


def packets(data, turns, p):
    q, H = data
    assert len(turns) == q and p > 2
    out = defaultdict(list)
    shift = [2*subset_sum(D, turns) for D in range(1 << q)]
    for (j, D), c in H.items():
        out[(j+shift[D]) % p].append((j, D, c))
    return out


def level_hit(data, turns, p):
    """Prime levels only. H(1,1)=0 makes the residue sum test exact."""
    assert p > 2 and sp.isprime(p)
    return all(sum(c for j, D, c in g) == 0 for g in packets(data, turns, p).values())


def lift(data, turns, p):
    q, H = data
    B, M, P2 = bounds(data)
    if not sp.isprime(p) or p*p <= P2:
        raise ValueError("Choose an odd prime above the proven threshold.")
    if not level_hit(data, turns, p):
        return None
    rows = []
    for group in packets(data, turns, p).values():
        j0, D0, _ = group[0]
        for j, D, _ in group[1:]:
            rows.append([2*((D >> i & 1)-(D0 >> i & 1)) for i in range(q)]+[j0-j])
    reduced, pivots = sp.Matrix(rows).rref()
    assert pivots == tuple(range(q))
    assert all(u.is_Integer for u in reduced[:q, q])
    answer = tuple(map(int, reduced[:q, q]))
    assert all((u-m) % p == 0 for u, m in zip(answer, turns))
    assert (2*sum(map(abs, answer)))**2 <= P2 and evaluate(data, answer) == 1
    return answer


def meridian_cube(signs, shift):
    """The rightmost two nested posts, with the traveler looping about the first.

    If q=3 the leftmost label is external. shift gives initial inverse turns.
    This example uses the two-post matrices to build the entire reference cube.
    """
    q = len(signs)
    assert q in (2,3)
    S = 1+t+1/t
    X = sp.Matrix([[-t,0],[-t,t**2]])
    Z = sp.Matrix([[t**2,1-t**2],[0,1/t]])
    theta = sp.cancel((sp.Matrix([[1, -(1+t)/S]]) * X*Z*X.inv())[0]/t**2)
    assert sp.cancel(theta-S**-2-(1-S**-2)*t**-3) == 0
    k = [shift[i]+int(i == q-2) for i in range(q)]
    pair = 3 << (q-2)
    cube = {}
    for T in range(1 << q):
        V = 0
        for D in range(1 << q):
            if D & ~T:
                continue
            V += (theta if D & pair == pair else 1)*t**(2*subset_sum(D, k))*prod(
                (1-a(signs[i]) if D >> i & 1 else a(signs[i])) for i in indices(T, q))
        cube[T] = sp.cancel(V)
        assert sum(laurent(cube[T]).values()) == 1
    return cube


def test_lifts():
    signs = (1, -1)
    data = equation(signs, meridian_cube(signs, (0,0)))
    B, M, P2 = bounds(data)
    p = int(sp.nextprime(sp.floor(sp.sqrt(P2))+B+M.bit_length()+1))
    assert lift(data, (4*p, 1-2*p), p) == (0,1)
    assert lift(data, (1,0), p) is None
    assert evaluate(data, (4*p, 1-2*p)).subs(t, 9) != 1
    hits = [m for m in product(range(p), repeat=2) if level_hit(data, m, p)]
    lifts = [lift(data, m, p) for m in hits]
    assert len(set(lifts)) == len(lifts)
    print('All two-post residues at prime', p, 'lift to', lifts)
    # Nontrivial reference displacement checks the orientation and sign of the lift.
    shift = (-3, 4, 9)
    signs = (1, 1, -1)
    three = equation(signs, meridian_cube(signs, shift))
    B, M, P2 = bounds(three)
    p = int(sp.nextprime(sp.floor(sp.sqrt(P2))+B+M.bit_length()+1))
    u = (3,-4,-8)
    hit = tuple(i+p*j for i,j in zip(u, (100, -70, 311)))
    assert lift(three, hit, p) == u
    print('Three-post displaced lift at prime', p, 'gives', u)


def order_at(poly, p):
    factor = sp.Poly(sp.cyclotomic_poly(p, t), t)
    f = sp.Poly(sp.cancel(poly).as_numer_denom()[0], t)
    assert not f.is_zero
    d = 0
    while f.rem(factor).is_zero:
        d += 1
        f = f.exquo(factor)
    return d


def test_aliases():
    original, flipped = (-1,1,1), (1,1,-1)
    old = equation(original, meridian_cube(original, (0,0,0)))
    new = equation(flipped, meridian_cube(flipped, (0,0,0)))
    assert evaluate(new, (0,0,1)) == 1
    for s in (-1, 1):
        assert sp.cancel(a(s)-t**(3*s)*a(-s)) == 0
        assert sp.cancel((1-a(s))+t**(2*s)*(1-a(-s))) == 0
        assert sp.cancel((1+t)*a(s)).subs(t,-1) == -2*s
        assert sp.simplify(sp.diff(a(s), t).subs(t, sp.I)+1-s*sp.I) == 0
    for r in range(3,28,2):
        m = ((r-1)//2,0,(r+3)//2)
        diff = evaluate(old, m)-1
        assert diff != 0 and order_at(diff, 2*r) >= 1
    p = 53
    trivial = equation((1,1), [sp.S.One]*4)
    assert order_at(evaluate(trivial, (p,-p))-1, p) == 2
    print('Balanced sign change, derivative identities and double zero verified.')


def orbit_energy(expr, p):
    """Exact squared norm over every embedding via integral power-basis reduction."""
    num, den = sp.cancel(expr).as_numer_denom()
    modulus = sp.cyclotomic_poly(p, t)
    rep = sp.Poly(sp.rem(num*sp.invert(den, modulus, t), modulus, t), t)
    assert all(c.is_Integer for c in rep.all_coeffs())
    c = list(map(int, rep.all_coeffs()))
    return p*sum(v*v for v in c)-sum(c)**2


def test_energies():
    S = 1 + t + 1/t
    for p in (5, 7, 11, 13, 17, 19):
        assert orbit_energy(t**(-3), p) == p-1
        # The normalized interlaced pair at its simplest exchange.
        m = (-pow(3, -1, p)) % p
        assert orbit_energy(-1/S, p) >= m*(p-m)
        for j in range(-3,4):
            diff = (1-a(1))*(t**(2*j)-1)
            e = orbit_energy(diff, p)
            assert (not e and j == 0) or e >= 4*p
    print("Galois energy tests over six primes verified.")


def test_fibers():
    for signs, bound in [((1,1,1), 6), ((1,1,-1), 4), ((-1,1,1), 4)]:
        data = equation(signs, meridian_cube(signs, (0,0,0)))
        q, H = data
        for D in range(1,8):
            v = sum(sp.Integer(c)*sp.Integer(9)**j for (j,E),c in H.items() if E == D)
            n, d = (int(x) for x in sp.fraction(v/(10**q)))
            def val(a):
                assert a
                return (abs(a) & -abs(a)).bit_length()-1
            assert val(n)-val(d) == 2*D.bit_count()
        biggest = []
        for p in (5, 7, 11, 13):
            fibers = Counter()
            for m in product(range(p), repeat=3):
                row = [0]*p
                for j, group in packets(data, m, p).items():
                    row[j] = sum(c for _,_,c in group)
                fibers[tuple(row)] += 1
            biggest.append(max(fibers.values()))
        assert max(biggest) <= bound
        print('Largest sample fibers for', signs, 'at 5,7,11,13:', biggest)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    test_lifts()
    test_aliases()
    test_fibers()
    test_energies()
