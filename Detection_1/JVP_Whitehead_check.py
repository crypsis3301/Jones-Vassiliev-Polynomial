#!/usr/bin/env python3
"""Finite checks for ordinary Jones measurements on iterated Whitehead doubles.

Run with Python 3.10+ and no dependencies. Indices n,m are dimensions starting
at 1. The reduced colored Jones value of an unknot is 1, and q = exp(h).
The first two checks use rational arithmetic. The third uses Taylor series
modulo one prime through the highest tested determinant order. The last checks
four-column interpolation and the rational phase bounds. Finite checks
do not replace the proof for unbounded colors and levels.

References for the normalizations
  Beliakova, Blanchet and Le, Fund. Math. 201 (2008), p. 225, section 1.4
  Habiro, arXiv:math/0605314, sections 6.3.2 and 6.3.3
"""
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb, factorial, prod


def require(condition, *case):
    if not condition:
        raise AssertionError(case)


def leading(i, j):
    """B_ij(0) from (x+x^{-1}-2)^i in the odd character basis."""
    def coeff(l):
        return (-1)**(i-l) * comb(2*i, i-l)
    value = sum((coeff(l) - coeff(l+1) if l < i else 1) * (2*l+1)
                * prod((2*l+1)**2-a*a for a in range(1, j+1))
                for l in range(i+1))
    return F(factorial(i)*value, factorial(2*i+1))


def det(a):
    a = [r[:] for r in a]
    value = F(1)
    for j in range(len(a)):
        k = next((k for k in range(j, len(a)) if a[k][j]), None)
        if k is None:
            return F(0)
        if k != j:
            a[j], a[k] = a[k], a[j]
            value *= -1
        value *= a[j][j]
        for k in range(j+1, len(a)):
            z = a[k][j] / a[j][j]
            for s in range(j, len(a)):
                a[k][s] -= z*a[j][s]
    return value


def check_leading(size=12):
    b = [[leading(i, j) for j in range(1, size+2)] for i in range(1, size+1)]
    for k in range(1, size+1):
        require(all(x == 0 for x in b[k-1][:k-1]), "triangular", k)
        require(det([r[:k] for r in b[:k]]) != 0, "principal", k)
        require(det([r[1:k+1] for r in b[:k]]) != 0, "shifted", k)
    require(b[0][0] == 4, "Whitehead multiplier")
    print(f"Rational leading matrix: {2*size} principal and shifted minors passed.")


def check_habiro():
    """Compare the link formula and annular evaluation at regular rational q."""
    count = 0
    for v in map(F, (2, 3, F(1, 2), F(1, 3))):
        q = v*v
        def dim(n):
            return (v**n-v**(-n))/(v-v**(-1))

        def poch(a, i):
            return prod(1-q**(a+j) for j in range(i))

        def pair(n, i):
            return poch(1+n, i)*poch(1-n, i)

        def H(n, i):
            return prod(q**n+q**(-n)-q**a-q**(-a) for a in range(1, i+1))

        @cache
        def char(i):
            # Laurent coefficients of H_i(x + 1/x), then adjacent differences.
            c = {0: F(1)}
            for a in range(1, i+1):
                c = {j: c.get(j-1, 0)+c.get(j+1, 0)
                     -(q**a+q**(-a))*c.get(j, 0) for j in range(-a, a+1)}
            return [c[l]-c.get(l+1, 0) for l in range(i+1)]

        def pattern(n, core):
            # The argument core(m) is the unreduced evaluation of the m-core.
            return sum((-1)**i*v**(i*(i+1))*(1-q)/poch(i+1, i+1)*H(n, i)
                       *sum(a*core(2*l+1) for l, a in enumerate(char(i)))
                       for i in range(n))

        for n in range(1, 6):
            require(pattern(n, dim) == 1, "unknot", n, v)
            for m in range(1, 8):
                direct = sum((-1)**i*v**(-i*(i+1))*(1-q)/poch(i+1, i+1)
                             *pair(n, i)*pair(m, i) for i in range(min(n, m)))
                require(pattern(n, lambda j: dim(j*m)/dim(m)) == direct,
                        "Hopf pairing", n, m, v)
                count += 1

        for knot in ("trefoil", "figure-eight"):
            @cache
            def J(n, depth):
                if depth:
                    return pattern(n, lambda j: dim(j)*J(j, depth-1))
                return sum(pair(n, i)*(q**(-i*(i+2)) if knot == "trefoil"
                           else (-1)**i*v**(-i*(i+1))) for i in range(n))
            for k in (1, 2, 3):
                difference = J(2, k)-1
                require(difference != 0 and
                        difference == (q-1)*dim(3)/(q*(1+q))*(J(3, k-1)-1),
                        "ordinary clasp", v, knot, k)
                count += 1
    print(f"Exact Habiro evaluations: {count} link and iterated clasp checks passed.")


# Ordinary coefficients of polynomials in h over F_p, modulo h^(N+1).
P, N = 1_000_000_007, 20
zero = (0,)*(N+1)
one = (1,) + zero[1:]


def add(x, y):
    return tuple((a+b) % P for a, b in zip(x, y))


def scale(x, a):
    return tuple((a*b) % P for b in x)


def mul(x, y):
    z = [0]*(N+1)
    for i, a in enumerate(x):
        if a:
            for j in range(N+1-i):
                z[i+j] += a*y[j]
    return tuple(a % P for a in z)


def inverse(x):
    a = pow(x[0], -1, P)
    r = [a]
    for i in range(1, N+1):
        r.append(-a*sum(x[j]*r[i-j] for j in range(1, i+1)) % P)
    return tuple(r)


@cache
def exp_tail(a, skip=0):
    return tuple(pow(a, k, P)*pow(factorial(k), -1, P) % P
                 for k in range(skip, N+1+skip))


@cache
def y(a, skip=0):
    return add(exp_tail(a, skip), exp_tail(-a, skip))


@cache
def X(n, j):
    if j == 0:
        return one
    if j >= n:
        return zero
    return mul(X(n, j-1), add(y(n, 2), scale(y(j, 2), -1)))


def transfer():
    # Rows i=1,...,8 suffice for four observations after level 0.
    # Compute H_i in the character basis using chi_3 chi_m decomposition.
    rows = {}
    a = [one]
    for i in range(1, 9):
        neg = scale(y(i), -1)
        b = [zero]*(i+1)
        for l, old in enumerate(a):
            b[l+1] = add(b[l+1], old)
            b[l] = add(b[l], mul(neg, old))
            if l:
                b[l-1] = add(b[l-1], old)
            else:
                b[0] = add(b[0], scale(old, -1))
        a = b
        # u_i = h^i (-1)^i q^(i(i+1)/2) (1-q)/(q^(i+1);q)_(i+1)
        unit = mul(exp_tail(i*(i+1)//2), exp_tail(1, 1))
        for s in range(i+1, 2*i+2):
            unit = mul(unit, inverse(exp_tail(s, 1)))
        weight = zero[:i]+unit[:-i]
        rows[i] = {}
        for j in range(1, 2*i+1):
            entry = zero
            for l in range(1, i+1):
                dim = one
                for s in range(1, l+1):
                    dim = add(dim, y(s))
                entry = add(entry, mul(a[l], mul(dim, X(2*l+1, j))))
            t = mul(weight, entry)
            lead = leading(i, j)
            require(t[i] == lead.numerator*pow(lead.denominator, -1, P) % P,
                    "leading coefficient", i, j)
            rows[i][j] = t
    return rows


def order(x):
    return next((i for i, a in enumerate(x) if a), N+1)


def check_observations():
    T = transfer()
    count = 0
    for signs in ((1, 1, 1, 1), (1, -1, 1, -1), (-1, -1, 1, 1)):
        obs = [{1: one}]
        for k in range(1, 5):
            row = {1: one}
            for sign in reversed(signs[:k]):
                out = {}
                for i, v in row.items():
                    for j, t in T[i].items():
                        if sign < 0:
                            t = tuple(a*(-1)**l for l, a in enumerate(t))
                        out[j] = add(out.get(j, zero), mul(v, t))
                row = out
            obs.append(row)
            require(order(row[1]) == k and
                    row[1][k] == 4**k*prod(signs[:k]) % P, "order", signs, k)

        @cache
        def minor(times, cols):
            if not times:
                return one
            x = zero
            for l, j in enumerate(cols):
                a = obs[times[0]].get(j, zero)
                if a != zero:
                    term = mul(a, minor(times[1:], cols[:l]+cols[l+1:]))
                    x = add(x, scale(term, (-1)**l))
            return x

        for d in range(1, 5):
            for times in combinations(range(5), d):
                cost = sum((d-i)*k for i, k in enumerate(times))
                require(cost <= N, "increase Taylor cutoff")
                for cols in combinations(range(1, 7), d):
                    val = order(minor(times, cols))
                    require(val >= cost, "lower bound", times, cols, val)
                    if cols == tuple(range(1, d+1)):
                        require(val == cost, "equality", times, cols, val)
                    count += 1
    print(f"Modulo {P} through h^{N}: {count} observation minors passed.")


def check_columns(limit=24):
    """Rational interpolation and bounds from the four-column argument."""
    cases = integral = 0
    for D in combinations(range(1, limit+1), 4):
        a, b, c, d = D
        x = [2**j for j in D]
        def e2(v):
            return sum(l*r for l, r in combinations(v, 2))

        def weight(i):
            y = x[:]
            y[i] = 1
            return F(x[i]**2*e2(y), e2(x)) * prod(
                F(1-x[j], x[i]-x[j]) for j in range(4) if i != j)
        C = [weight(i) for i in range(4)]
        for k in (-2, -1, 1, 2):
            require(sum(u * F(v)**k for u, v in zip(C, x)) == 1, D, k)
        require(e2(x)*(sum(C)-1) == -prod(1-v for v in x), D, "Alexander")
        cases += 1
        lam = [prod(F(j, j-i) for j in D if i != j) for i in D]
        if any(u.denominator > 1 for u in lam):
            continue
        integral += 1
        s, S = a+b, sum(D)
        require(abs(lam[3]) >= 1 and lam[2]+lam[3] >= 1, D)
        require((d-c)**2 <= a*b and (c-s)*(d-s) <= a*b, D)
        require(2*d < S and 4*s < 2*S <= 9*s and 2*(b-a+d-c) < S, D)
    print(f"Four columns at t=2: {cases} interpolations, "
          f"{integral} integral weight cases passed the phase inequalities.")


if __name__ == "__main__":
    check_leading()
    check_habiro()
    check_observations()
    check_columns()
