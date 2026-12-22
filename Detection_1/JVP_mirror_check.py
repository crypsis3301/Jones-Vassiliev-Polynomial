#!/usr/bin/env python3
"""Exact checks of the double-commutator obstruction. Requires Python 3 and SymPy."""
from functools import lru_cache

import sympy as sp

t = sp.Symbol("t")
phi = sp.cyclotomic_poly(5, t)
I = sp.eye(4)
u, e4 = I[:, 0], I[:, 3]
X = sp.Matrix([[-t, t+1, 0, 0], [0, 1/t, 0, 0],
               [-t, t, t**2, 0], [0, 1, 0, -t]])
swap = sp.eye(4)
swap.row_swap(1, 2)
Y = swap*X*swap
C = sp.Matrix([[t**2, 1-t**2, 0, 1-t**2], [0, 1/t, 0, 0],
               [0, 0, t**2, 1-t], [0, 0, 0, 1/t]])


def simplify(m):
    return m.applyfunc(sp.cancel)


@lru_cache(None)
def red(f):
    num, den = sp.fraction(sp.cancel(f))
    return sp.rem(num*sp.invert(den, phi, t), phi, t)


def at_root(m):
    return m.applyfunc(red)


def derivative5(m):
    """Evaluate (t/5) d(m^5)/dt directly by the product rule."""
    powers = [I]
    for _ in range(5):
        powers.append(at_root(powers[-1]*m))
    assert powers[-1] == I
    dm = at_root(m.diff(t))
    terms = (at_root(powers[i]*dm)*powers[4-i] for i in range(5))
    return at_root(t*sum(terms, sp.zeros(4))/5)


def verify():
    B = simplify(Y*C*Y.inv())
    J = simplify(C*B*Y**2)
    T = simplify(X**2*B*X.inv()**2)
    S = 1+t+1/t
    Q = sp.Matrix([[1, -(1+t)/S, -(1+t)/S, -(1+t)*(t+1/t)/S**2],
                   [0, 1, 0, -1/S], [0, 0, 1, -1/S], [0, 0, 0, 1]])
    assert Q*u == u
    c = sp.diag(1, t**-3, 1, t**-3)
    j = sp.diag(1, 1, t**-3, t**-3)
    assert simplify(Q*C-t**2*c*Q) == sp.zeros(4)
    assert simplify(Q*J-t**4*j*Q) == sp.zeros(4)
    assert simplify((c-I)*(j-I)-(t**-3-1)**2*e4*e4.T) == sp.zeros(4)

    # In the new basis the last axis is the Gram radical at level five.
    D, a, b = 1-S**-2, -(1+t)/S, -(1+t)*(t+1/t)/S**2
    G = sp.Matrix([[1, a, a, b], [a.subs(t, 1/t), (S+1)/S, (S+1)/S**2, 0],
                   [a.subs(t, 1/t), (S+1)/S**2, (S+1)/S, 0],
                   [b.subs(t, 1/t), 0, 0, D]])
    gram = sp.diag(1, D, D, D*phi/(1+t+t**2)**2)
    assert simplify(G-Q.subs(t, 1/t).T*gram*Q) == sp.zeros(4)
    assert red(D) != 0

    # All possible pair-type fifth powers, and the central ambiguity.
    post = simplify((X*Y)**3)
    A = simplify(X*B*X.inv())
    assert simplify(post*C*B*A) == t**6*I
    for M in (X**2, C, J, post):
        power = I
        for _ in range(5):
            power = at_root(power*M)
        assert power == I

    # Differentiate in the original basis before specializing.
    L = at_root(Q*derivative5(T)*Q.inv())
    assert L[1, 2] != 0 and L[2, 0] != 0
    d = L*u
    assert d[1] != 0 and d[2] != 0
    assert d[3] == -3*t**3+6*t**2-3*t
    orbit = [tuple(at_root(c**r*j**s*d)[:3]) for r in range(5) for s in range(5)]
    assert len(set(orbit)) == 25
    for r in range(5):
        for s in range(5):
            H = c**r*j**s
            assert red(H[2, 2]/H[0, 0]-t**(-3*s)) == 0
            assert red(H[1, 1]/H[2, 2]-t**(-3*(r-s))) == 0
            assert red(H[3, 3]/H[0, 0]-t**(-3*(r+s))) == 0
    cols = []
    for r in range(5):
        v = at_root((c-I)*(j-I)*c**r*d)
        assert v == at_root(-15*t**(4-3*r)*e4)
        cols.append(sp.Matrix([sp.expand(v[3]).coeff(t, i) for i in range(4)]))
    coeff = sp.Matrix.hstack(*cols)
    assert abs(coeff[:, :4].det()) == 15**4
    assert coeff*sp.ones(5, 1) == sp.zeros(4, 1)
    print("Checked diagonalization, radical, all pair types and 25 distinct columns.")
    print("Radical coefficient matrix in the power basis (columns j=0,...,4)")
    print(coeff)


if __name__ == "__main__":
    verify()
