#!/usr/bin/env python3
"""Checks for Counting Jones units and cancelling finite Jones orders.

Run python3 JVP_growth_check.py. Python 3.10+, standard library only.
The double-twist diagrams are evaluated using two-strand bracket products.
All checks use exact integers or fractions. These are finite tests.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from random import Random
from math import comb, factorial


# Laurent polynomials in A as dictionaries {exponent: coefficient}.
ONE = {0: 1}
DELTA = {2: -1, -2: -1}


def add(*terms):
    p = Counter()
    for term in terms:
        p.update(term)
    return {k: c for k, c in p.items() if c}


def mul(*terms):
    out = ONE
    for term in terms:
        new = Counter()
        for i, a in out.items():
            for j, b in term.items():
                new[i+j] += a*b
        out = {k: c for k, c in new.items() if c}
    return out


# In a I + b E, I joins horizontally and E vertically.
def horizontal(first, second):
    a, b = first
    c, d = second
    return mul(a, c), add(mul(a, d), mul(b, c), mul(DELTA, b, d))


def rotate(box):
    return box[1], box[0]


@cache
def braid(k):
    """Build a vertical braid one crossing at a time, including negative powers."""
    result = ({}, ONE)
    sign = 1 if k >= 0 else -1
    crossing = ({-sign: 1}, {sign: 1})
    for _ in range(abs(k)):
        result = rotate(horizontal(rotate(result), rotate(crossing)))
    return result


def numerator(box, writhe):
    """Numerator closure with writhe correction. Return V(t) for t=A^(-4)."""
    a, b = box
    bracket = add(mul(DELTA, a), b)
    correction = -1 if writhe % 2 else 1
    assert all((i-3*writhe) % 4 == 0 for i in bracket)
    V = {(3*writhe-i)//4: correction*c for i, c in bracket.items()}
    assert sum(V.values()) == 1
    assert sum(i*c for i, c in V.items()) == 0
    return V


def double_twist(x, y):
    assert x % 2 == y % 2 == 0
    return numerator(horizontal(braid(-x), rotate(braid(-y))), x+y)


def log_derivatives(V, order):
    """Derivatives of log V(exp(h)) at h=0, including factorials."""
    D = [sum(c * i**j for i, c in V.items()) for j in range(order+1)]
    assert D[0] == 1 and D[1] == 0
    L = [0]
    for j in range(1, order+1):
        L.append(D[j] - sum(comb(j-1, k-1)*L[k]*D[j-k] for k in range(1, j)))
    return L


def check_double_twists():
    assert double_twist(2, 2) == {1: 1, 3: 1, 4: -1}
    assert double_twist(-2, 2) == {-2: 1, -1: -1, 0: 1, 1: -1, 2: 1}
    # q(t) here denotes t+2+t^(-1). The dictionaries now use exponents of t.
    q, qm1 = {-1: 1, 0: 2, 1: 1}, {-1: 1, 0: 1, 1: 1}
    values = range(-14, 15, 2)
    samples = {}
    for x, y in product(values, repeat=2):
        V = double_twist(x, y)
        assert mul(q, V) == add(q, mul(qm1, add(ONE, {x: -1}),
                                       add(ONE, {y: -1}), {0: -1}))
        L = log_derivatives(V, 12)
        assert 2*L[2] == -3*x*y
        assert (V == ONE) == (x*y == 0)
        samples[x, y] = L

    # Mixed leading coefficient of X^(j-1) Y in L_j is -3/(4*(j-1)!).
    # Differences below use step two on both axes. Divide out the factorial
    # in the stored derivative to recover the coefficient in log V(exp(h)).
    for j in range(2, 13):
        for y in values:
            diff = [samples[x, y][j] for x in values]
            for _ in range(j-1):
                diff = [b-a for a, b in zip(diff, diff[1:])]
            leading = Fraction(diff[0], 2**(j-1)*factorial(j-1)*factorial(j))
            assert len(set(diff)) == 1
            assert leading == Fraction(-3*y, 4*factorial(j-1))
    print(f'Double twists: {len(samples)} parameter pairs. Leading terms verified through order 12.')


@cache
def two_coordinates(x, y):
    """Use actual Jones polynomials to read A=-C2/6, B=-C3/36."""
    v = double_twist(2*x, 2*y)
    c = log_derivatives(v, 3)
    assert c[2] % 6 == c[3] % 36 == 0
    a, b = -c[2]//6, -c[3]//36
    assert a == x*y and 2*b == x*y*(x+y)
    return a, b


def power_digits(n, base):
    assert n >= 0
    s = 1
    while n:
        n, digit = divmod(n, base)
        yield s, digit
        s *= 2


def realize(a, b):
    """List the double twists, in half-writhe coordinates, for a target."""
    boxes = []
    sign = -1 if b < 0 else 1
    for s, digit in power_digits(abs(b), 8):
        boxes += [(sign*s, sign*s)] * digit
    remaining = a - sum(s*t for s, t in boxes)
    if remaining < 0:
        for s, digit in power_digits(-remaining, 4):
            boxes += [(s,-s)] * digit
    else:
        for s, digit in power_digits(remaining//2, 4):
            boxes += [(s,s),(-s,-s)] * digit
        if remaining % 2:
            boxes += [(1,1),(-1,-1),(1,-1)]
    return boxes


def common_shadow(R):
    # Up to seven octal, six base-four, and three unit-correction
    # slots per scale are enough for all targets in this box.
    max_a = R**2 + 7*sum(s*s for s, _ in power_digits(R**3, 8))
    return Counter({s: 16 for s, _ in power_digits(max_a, 4)})


def check_target(a, b, slots):
    boxes = realize(a, b)
    assert all(abs(x) == abs(y) for x, y in boxes)
    used = Counter(abs(x) for x, y in boxes)
    assert not (used-slots)
    A = B = 0
    for x, y in boxes:
        i, j = two_coordinates(x, y)
        A += i
        B += j
    assert (A,B) == (a,b)


def check_realization():
    R = 6
    slots = common_shadow(R)
    count = 0
    for a in range(-R**2, R**2+1):
        for b in range(-R**3, R**3+1):
            check_target(a,b,slots)
            count += 1
    print(f'Every one of {count:,} targets in the R={R} box fits one common shadow.')
    rng = Random(182496)
    for R in (9, 18, 35, 64):
        slots = common_shadow(R)
        for _ in range(200):
            check_target(rng.randint(-R**2, R**2), rng.randint(-R**3, R**3), slots)
        for u, v in product((-1,1), repeat=2):
            check_target(u*R**2, v*R**3, slots)
        print(f'R={R}, all 204 additional targets passed.')
    m = 1000
    boxes = realize(-m, -m)
    check_target(-m,-m,common_shadow(32))
    cost = sum(2*(abs(x)+abs(y)) for x,y in boxes)
    print(f'Through order three, {m} positive trefoils admit correction in {cost} crossings.')


def check_directions():
    # Check scaled directions at N = 2^(8d) and epsilon = 2/N.
    # For small rational epsilon the two matrices are close to +/- A.
    from fractions import Fraction as Q
    for d in range(2, 11):
        k = d-1
        # Explicit inversion of the Vandermonde matrix with row factors.
        A = [[Q(-3*a,4)*j**(a-1) for j in range(1,d)] for a in range(2,d+1)]
        P = [r+[Q(i==j) for j in range(k)] for i,r in enumerate(A)]
        for j in range(k):
            pivot = P[j][j]
            assert pivot
            P[j] = [v/pivot for v in P[j]]
            for i in range(k):
                if i != j:
                    t = P[i][j]
                    P[i] = [u-t*v for u,v in zip(P[i],P[j])]
        assert all(P[i][j] == int(i==j) for i in range(k) for j in range(k))
        inverse = [r[k:] for r in P]
        # The unscaled C_a(D(x,y)) polynomial from the two-box formula.
        # Divide exponential-generating series via the derivative rule.
        def cumulants(x,y):
            M = [1]
            C = [0]
            for a in range(1,d+1):
                def e(i):
                    return (x+y)**i-x**i-y**i+int(i==0)
                q = [4]+[1+(-1)**i for i in range(1,a+1)]
                rhs = q[a]-sum(comb(a,i)*(q[i]-int(i==0))*e(a-i) for i in range(a+1))
                m4 = rhs-sum(comb(a,i)*q[i]*M[a-i] for i in range(1,a+1))
                assert m4%4 == 0
                M.append(m4//4)
                C.append(M[a]-sum(comb(a-1,i-1)*C[i]*M[a-i] for i in range(1,a)))
            return C[2:]
        assert cumulants(8,-6)==log_derivatives(double_twist(8,-6),d)[2:]
        N = 2**(8*d)
        for j, sign in product(range(1,d), (-1,1)):
            nums = cumulants(j*N, sign*2)
            col = [Q(v,2*N**(a-1)) for a,v in enumerate(nums,start=2)]
            for i,row in enumerate(inverse):
                dev = sum(p*q for p,q in zip(row,col))-sign*int(i==j-1)
                assert abs(dev) < Q(1,2*k)
    print('Exact scaled direction estimates passed for d=2 through 10.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    check_double_twists()
    check_realization()
    check_directions()
    print('All checks passed.')
