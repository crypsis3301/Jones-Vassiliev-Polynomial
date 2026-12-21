#!/usr/bin/env python3
"""Exact checks for Switch compression and a sublinear Jones test.

Run on Python 3.10 or later, without optimization. No packages required.
The braid computation uses the regular action on planar matchings.
In particular the eigenvalues under test are not input to the braid action.
"""
from collections import defaultdict
from itertools import product
from math import factorial, comb


def norm_checks():
    count = 0
    for n in range(1, 10):
        for tail in product((-1, 0, 1), repeat=n-1):
            for last in (-1, 1):
                a = (1,)+tail+(last,)
                m = next(j for j in range(n+1)
                         if sum(x*comb(i, j) for i, x in enumerate(a)))
                assert (sum(x*x for x in a)*factorial(n)**2 >=
                        factorial(n-m)*factorial(n+m))
                count += 1
    return count


# A state maps (matching, exponent of v) to an integer coefficient.
def identity(s):
    return {(tuple(range(s, 2*s))+tuple(range(s)), 0): 1}


def combine(*terms):
    out = defaultdict(int)
    for a, d, p in terms:
        for (matching, j), b in p.items():
            out[matching, j+d] += a*b
    return {k: v for k, v in out.items() if v}


def cross(state, index):
    """Apply v^sign I + v^(-sign) e_i at neighboring top endpoints."""
    out = defaultdict(int)
    i, sign = abs(index)-1, 1 if index > 0 else -1
    for (p, j), b in state.items():
        l, r = p[i:i+2]
        out[p, j+sign] += b
        if l == i+1:  # loop factor -v^2-v^(-2)
            for shift in (2, -2):
                out[p, j-sign+shift] -= b
        else:
            q = list(p)
            q[i], q[i+1] = i+1, i
            q[l], q[r] = r, l
            out[tuple(q), j-sign] += b
    return {k: v for k, v in out.items() if v}


def braid(p, word):
    for index in word:
        p = cross(p, index)
    return p


def reverse(word):
    return tuple(-i for i in word[::-1])


def twist(s):
    return tuple(range(1, s))*s


def full_twist_checks(s):
    I, w = identity(s), twist(s)
    eigen = [j*(j+2)-3*s for j in range(s, -1, -2)]
    assert braid(I, w+reverse(w)) == I
    # d = product over i<j of (lambda_i-lambda_j)
    pairs = [(i, j) for i in range(len(eigen)) for j in range(i+1, len(eigen))]

    def factors(p, skip=None):
        for i, j in pairs:
            if skip not in (i, j):
                p = combine((1, eigen[i], p), (-1, eigen[j], p))
        return p

    def residual(skip=None):
        p = I
        for i, exponent in enumerate(eigen):
            if i != skip:
                p = combine((1, 0, braid(p, w)), (-1, exponent, p))
        return p

    assert not residual()
    scaled = [factors(residual(i), i) for i in range(len(eigen))]
    for k in (-3, -1, 0, 1, 2, 5):
        direct = braid(I, w*k if k >= 0 else reverse(w)*(-k))
        expr = combine(*[((-1)**i, k*e, scaled[i]) for i, e in enumerate(eigen)])
        assert expr == factors(direct), (s, k)
    # Full twist on all s times inverse full twist on s-1 fixed strands.
    # The equivalent traveller word traverses the other strands twice.
    path = tuple(range(s-1, 0, -1))+tuple(range(1, s))
    assert braid(I, w+reverse(twist(s-1))) == braid(I, path)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    print("Polynomials checked:", norm_checks())
    for s in range(2, 7):
        full_twist_checks(s)
        print("Full twist, six signed powers and traveller on", s, "strands verified.")
