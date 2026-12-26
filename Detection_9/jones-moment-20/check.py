"""Exact finite examples for the divisibility paper, Python 3.9+.

This checks marker parameters, the two bracket coordinates, the correction
on slopes, and a finite sample of the counting inequalities. It cannot
check the topological proofs, asymptotic statements or any detection claim.
"""
from fractions import Fraction
from math import comb, gcd, isqrt, lcm


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n)+1))


def first_factor(n):
    for j in range(2, isqrt(n)+1):
        if n % j == 0:
            return j
    return n


def suitable_factor(n, q):
    # Only factors not congruent to one modulo q are needed.
    while n > 1:
        d = first_factor(n)
        if d % q != 1:
            return d
        n //= d
    raise AssertionError("missing prime factor")


def turn(pair, j):
    a, b = pair
    return j*a - b, a


def coordinates(y, m, j):
    # Coefficients (u,v) in I,e/d, modulo a common unit.
    # Horizontal integer tangle, then one quarter-turn.
    d2 = (2-y-pow(y, -1, m)) % m
    u, v = (pow(y, j, m)-1) % m, d2
    return u, (u+v) % m


def example(t, D):
    mirrored = abs(t) < 1
    y0 = -1/t if mirrored else -t
    a, b = y0.numerator, y0.denominator
    assert abs(a) > b > 0 and D % 2 == 0
    q = D+1
    while q <= abs(a)+b or not prime(q):
        q += D
    Q = a*a-a*b+b*b
    F = Q*a**(q-1)-b**(q+1)
    G = a**q+b*b*sum(a**(q-2-j)*b**j for j in range(q-1))
    assert F == G*(a-b) > 0 and abs(G) % q == abs(a)
    assert gcd(G, a*b*Q*(a-b)*6*q) == 1
    m = suitable_factor(abs(G), q)
    assert prime(m) and m > 3 and m % q != 1 and G % m == 0
    y = a * pow(b, -1, m) % m
    assert pow(y, -q, m) == (y + pow(y, -1, m) - 1) % m
    assert (2-y-pow(y, -1, m)) % m not in (0, 1)
    # m-1 is an available multiple of the order, avoiding discrete logs.
    period = lcm(D, m-1)
    ell = (-(q+1)*pow(q*q, -1, period)) % period
    if not ell:
        ell = period
    choices = []
    for l in (ell, ell+period):
        p = l*q*q+q+1
        assert p % period == 0 and gcd(p, q) == 1 and (l+2) % D == 0
        left, right = coordinates(y, m, p), coordinates(y, m, -q)
        assert left[0] == right[1] == 0
        assert all(u*v % m == 0 for u, v in zip(left, right))
        kernel, fiber = (p-q, p*q), (1, 0)
        for j in (q, -l, q*q):
            kernel, fiber = turn(kernel, j), turn(fiber, j)
        assert kernel == (0, -1) and abs(fiber[0]) == p*q
        a1, b1 = fiber
        assert abs(a1*(b1-D*a1)-a1*b1) == D*(p*q)**2
        choices.append(p)
    assert choices[1] > choices[0] > q
    print("t", str(t).rjust(4), "mirrored", int(mirrored),
          "D", D, "q", q, "m", m, "cone orders", *choices)


def check_multiplicities():
    for h in range(1, 65):
        z = Fraction(1, 2*h)
        limit = (1-z)**(-h)-1
        assert 0 < limit <= 1
        partial = sum(comb(k+h-1, h-1)*z**k for k in range(1, 65))
        assert 0 < partial < limit
        for k in range(1, 65):
            assert comb(k+h-1, k) == comb(k+h-1, h-1)
            if h <= 2:
                assert comb(k+h-1, k) == (1 if h == 1 else k+1)
    print("Multiplicity and weighted sum checked for 1 <= h,k <= 64.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for point in (-2, 2, -3, 3, Fraction(-5, 3), Fraction(5, 3),
                  Fraction(-2, 3), Fraction(2, 3), Fraction(1, 2)):
        for D in (2, 4, 6):
            example(Fraction(point), D)
    check_multiplicities()
    print("All finite checks passed.")
