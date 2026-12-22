#!/usr/bin/env python3
"""Exact checks for the uniform realization proof, using only the standard library.

Run with Python 3.10 or later via python3 JVP_uniform_check.py.
The input is the two-box Jones formula, tested separately in JVP_growth_check.py.
This script checks the interpolation matrix, its integral multiples and the
common denominator in the proof. It also checks the sharpness examples directly from Laurent Burau matrices.
Finite checks do not establish asymptotics.
"""

from fractions import Fraction
from functools import cache
from math import comb, factorial

MAX_ORDER = 16
SCALES = (1, 2, 4, 8)


@cache
def double_twist_derivatives(p, q):
    """C_0 through C_MAX_ORDER for D(2p,2q), with C_0 set to zero.

    Evaluate V(t) by exact ordinary polynomial division at nonnegative p,q.
    Compute derivatives of log V(exp(z)) from the coefficients of V.
    """
    assert 0 <= p <= q
    x, y = 2*p, 2*q
    # (1+t)^2 V = (1+t)^2 - (1+t+t^2)(t^x-1)(t^y-1).
    dividend = [1, 2, 1] + [0]*(x+y)
    for shift, sign in ((x+y, -1), (x, 1), (y, 1), (0, -1)):
        for j in range(3):
            dividend[shift+j] += sign
    coeff = [0]*(x+y+1)
    for j in range(x+y, -1, -1):
        coeff[j] = dividend[j+2]
        dividend[j+1] -= 2*coeff[j]
        dividend[j] -= coeff[j]
    assert dividend[:2] == [0, 0]
    terms = [(j, c) for j, c in enumerate(coeff) if c]
    moments = [sum(c*j**a for j, c in terms) for a in range(MAX_ORDER+1)]
    assert moments[:2] == [1, 0]
    values = [0]
    for a in range(1, MAX_ORDER+1):
        values.append(moments[a] - sum(
            comb(a-1, b-1)*values[b]*moments[a-b] for b in range(1, a)
        ))
    return tuple(values)


def cardinal_polynomial(d, i):
    """Coefficients in ascending powers of d! times Lagrange basis i on 0,...,d."""
    poly = [(-1)**(d-i) * comb(d, i)]
    for j in range(d+1):
        if j == i:
            continue
        # Multiply by X-j.
        poly = [a-j*b for a, b in zip([0]+poly, poly+[0])]
    return poly


def grid_matrix(d, scale):
    """Integer (a,k) matrix from scaled interpolation, for 2 <= a,k <= d.

    Entry (a,k) is (d!)^2 [X^(k-1) Y] C_a(D(2 scale X, 2 scale Y)).
    """
    indices = range(d+1)
    orders = range(2, d+1)
    basis = [cardinal_polynomial(d, i) for i in indices]
    # Check all univariate coefficient functionals on monomials.
    for r in indices:
        for s in indices:
            assert sum(basis[i][r]*i**s for i in indices) == factorial(d)*(r == s)
    grid = [[double_twist_derivatives(scale*min(i, j), scale*max(i, j))
             for j in indices] for i in indices]
    matrix = []
    for a in orders:
        in_y = [sum(basis[j][1]*grid[i][j][a] for j in indices) for i in indices]
        matrix.append([sum(basis[i][k-1]*in_y[i] for i in indices) for k in orders])
    return matrix, basis, grid


def reciprocal_derivatives(c):
    """Derivatives at 0 of 1/(c+exp(z)+exp(-z)) by the product rule."""
    deriv = [Fraction(1, c+2)]
    for n in range(1, MAX_ORDER+1):
        value = sum((2*comb(n, k)*deriv[n-k] for k in range(2, n+1, 2)), Fraction(0))
        deriv.append(-value/(c+2))
    return deriv


def check_columns(d, scale, matrix, g):
    """Check every normalized entry against -2^k z^k g(z/scale)/(k-1)!."""
    for a in range(2, d+1):
        for k in range(2, d+1):
            actual = Fraction(matrix[a-2][k-2], factorial(d)**2*factorial(a)*scale**a)
            expected = 0
            if a >= k:
                expected = -2**k*g[a-k]/(factorial(k-1)*factorial(a-k)*scale**(a-k))
            assert actual == expected, (d, scale, a, k, actual, expected)


def check_denominator(d, matrix, reciprocal_g, basis, grid):
    """Check the common denominator directly in the integral C coordinates.

    Construct X solving matrix X = D I by integer forward substitution.
    Check the explicit inverse entry formula and both product identities.
    """
    D = 2**(d+1)*3**(d+1)*factorial(d)**3
    size = d-1
    X = [[0]*size for _ in range(size)]
    for i in range(size):
        for j in range(size):
            target = D*(i == j) - sum(matrix[i][r]*X[r][j] for r in range(i))
            X[i][j], remainder = divmod(target, matrix[i][i])
            assert remainder == 0, (d, i+2, j+2, remainder)
            k, a = i+2, j+2
            expected = 0
            if k >= a:
                expected = (-D*factorial(k-1)*reciprocal_g[k-a] /
                            (factorial(d)**2 * 2**k * factorial(a) * factorial(k-a)))
            assert X[i][j] == expected, (d, k, a, X[i][j], expected)
    for left, right in ((matrix, X), (X, matrix)):
        for i in range(size):
            for j in range(size):
                assert sum(left[i][r]*right[r][j] for r in range(size)) == D*(i == j)
    # Construct D J on the original grid as (d!)^2 H X. Check W(1) D J = D I
    # using the original unscaled C_a values without interpolation.
    indices = range(d+1)
    for col in range(size):
        weights = [sum(basis[i][b+1]*X[b][col] for b in range(size)) for i in indices]
        Dj = [[basis[j][1]*weights[i] for j in indices] for i in indices]
        for row in range(size):
            total = sum(grid[i][j][row+2]*Dj[i][j] for i in indices for j in indices)
            assert total == D*(row == col), (d, row+2, col+2, total)


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    # g(z) = 1 - 1/(2+exp(z)+exp(-z)).
    g = [-v for v in reciprocal_derivatives(2)]
    g[0] += 1
    reciprocal_g = reciprocal_derivatives(1)
    reciprocal_g[0] += 1
    for n in range(MAX_ORDER+1):
        assert 3**(n+1) % reciprocal_g[n].denominator == 0
        assert sum(comb(n, k)*g[k]*reciprocal_g[n-k] for k in range(n+1)) == (n == 0)
    entries = 0
    for d in range(2, MAX_ORDER+1):
        for scale in SCALES:
            matrix, basis, grid = grid_matrix(d, scale)
            check_columns(d, scale, matrix, g)
            entries += (d-1)**2
            if scale == 1:
                check_denominator(d, matrix, reciprocal_g, basis, grid)
    print(f"Orders 2 through {MAX_ORDER}, scales {SCALES}.")
    print(f"All {entries:,} scaled grid entries agree with the triangular formula.")
    print(f"All {MAX_ORDER-1} integral matrices at scale one passed both inverse identities.")
    print("The unscaled grids satisfy W(1) (D J) = D I in every tested order.")
    print("The common denominator 2^(d+1) 3^(d+1) (d!)^3 cleared every tested inverse.")


# The next calculation works in the Laurent ring before expanding at t=1.
# It does not use any of the logarithmic coefficient identities.
def plus(*polys):
    out = {}
    for poly in polys:
        for i, a in poly.items():
            out[i] = out.get(i, 0) + a
    return {i: a for i, a in out.items() if a}


def shift(poly, n, sign=1):
    return {i + n: sign*a for i, a in poly.items()}


@cache
def closure(blocks):
    """Jones polynomial for a three-braid starting with an A-block."""
    a, b, c, d = {0: 1}, {}, {}, {0: 1}
    perm = [0, 1, 2]
    for idx, n in enumerate(blocks):
        u = idx % 2
        if n % 2:
            perm[u], perm[u+1] = perm[u+1], perm[u]
        for _ in range(abs(n)):
            # Right multiplication by the given generator or its inverse.
            if u == 0 and n > 0:
                a, b, c, d = shift(a, 1, -1), plus(a, b), shift(c, 1, -1), plus(c, d)
            elif u == 0:
                a, b = shift(a, -1, -1), plus(shift(a, -1), b)
                c, d = shift(c, -1, -1), plus(shift(c, -1), d)
            elif n > 0:
                a, b = plus(a, shift(b, 1)), shift(b, 1, -1)
                c, d = plus(c, shift(d, 1)), shift(d, 1, -1)
            else:
                a, b = plus(a, b), shift(b, -1, -1)
                c, d = plus(c, d), shift(d, -1, -1)
    assert all(i != j for i, j in enumerate(perm)) and sum(blocks) % 2 == 0
    value = shift(plus(a, d, {1: 1, -1: 1}), sum(blocks)//2)
    assert sum(value.values()) == 1
    return value


def taylor(poly, mirror=False):
    """Expansion through degree eight in t-1, including negative powers."""
    out = [0]*9
    for n, a in poly.items():
        exponent = -n if mirror else n
        for k in range(9):
            out[k] += a
            a, rem = divmod(a*(exponent-k), k+1)
            assert rem == 0
    return out


def product_test(terms, expected):
    out = [1]+[0]*8
    for v, mirror in terms:
        u = taylor(v, mirror)
        out = [sum(out[i]*u[k-i] for i in range(k+1)) for k in range(9)]
    assert out == [1]+[0]*7+[expected], (len(terms), out)
    print(f"{len(terms)} summands: Z_7 holds and u_8 = {out[-1]}.")


def check_sharpness():
    def W(k):
        return closure((1+4*k, 1-4*k, -2*k, 2*k))

    def F(n):
        return closure((1, -1)*n)

    def pair(v):
        return [(v, False), (v, True)]

    assert taylor(W(1))[:5] == [1, 0, 0, 0, 12]
    # The last B stabilizes the two-braid for T(2,5).
    product_test(88*pair(W(1))+8*pair(F(10))+9*pair(F(11))+
                 4*pair(closure((5, 1))), -193812)
    for k, count, params, expected in [
        (3, 1, [-23, -1, -1, 3, 3, 3, 4, 5, 7], -1655442),
        (6, 2, [-116, -32, 20, 28, 44, 56], -1104765120),
    ]:
        product_test(count*pair(W(k))+[(F(abs(1-3*x)), False) for x in params],
                     expected)



if __name__ == "__main__":
    main()
    check_sharpness()
