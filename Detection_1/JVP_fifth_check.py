#!/usr/bin/env python3
"""Exact level-five identities. Requires sibling JVP_conductor12_check.py."""
import sympy as sp
from JVP_conductor12_check import A, B, C, X, Y, I, t, star, bar

fifth = sp.cyclotomic_poly(5, t)


def reduce_entry(v):
    n, d = sp.fraction(sp.cancel(v))
    return sp.rem(n*sp.invert(d, fifth, t), fifth, t)


def reduce_matrix(m):
    return m.applyfunc(reduce_entry)


def verify_fifth():
    S = 1+t+1/t
    D = 1-1/S**2
    a = -(1+t)/S
    b = -(1+t)*(1+t**2)/(t*S**2)
    G = sp.Matrix([[1, a, a, b], [bar(a), (S+1)/S, (S+1)/S**2, 0],
                   [bar(a), (S+1)/S**2, (S+1)/S, 0], [bar(b), 0, 0, D]])
    Q = sp.Matrix([[1, a, a, b], [0, 1, 0, -1/S],
                   [0, 0, 1, -1/S], [0, 0, 0, 1]])
    Gdiag = sp.diag(1, D, D, D*fifth/sp.cyclotomic_poly(3, t)**2)
    assert (G-star(Q)*Gdiag*Q).applyfunc(sp.cancel) == sp.zeros(4)

    L = sp.Matrix([[0, 0, 1, 1+t**2+t**3], [1, t**3, 0, t**3],
                   [1+t+t**3, 0, 0, -t]])
    assert reduce_entry(L[:, :3].det()) == 1+t**2
    assert reduce_matrix(L*Q.inv()[:, 3]) == sp.zeros(3, 1)
    edges = I[:, :3]-I[:, 1:]
    for i, (row, m, e) in enumerate([((-t, 1, 0), -X/t, 1),
                                    ((t, -t, 1), -Y/t, 1),
                                    ((0, t, -t), C/t**2, 2)]):
        r = sp.eye(3)
        r[i, :] = sp.Matrix([row])
        arc = sp.eye(4)
        arc[i:i+2, i:i+2] = sp.Matrix([[1-t, 1], [t, 0]])
        assert (arc*edges-edges*r).applyfunc(sp.cancel) == sp.zeros(4, 3)
        assert reduce_matrix(L*m-r**e*L) == sp.zeros(3, 4)

    J = (C*B*Y**2).applyfunc(sp.cancel)
    post = ((X*Y)**3).applyfunc(sp.cancel)
    Z = (post*C*B*A).applyfunc(sp.cancel)
    assert Z == t**6*I
    assert J[:, 0] == t**4*I[:, 0]
    assert C[:, 0] == t**2*I[:, 0]
    for m in (X**2, C, J, post, Z):
        p = I
        for _ in range(5):
            p = reduce_matrix(p*m)
        assert p == I
    print("Checked the radical, Burau intertwiner and all twist powers at level five.")



def verify_columns():
    # Work in the full matching space, before dividing by the Gram radical.
    from functools import lru_cache
    from sympy.polys.domains import QQ
    from sympy.polys.matrices import DomainMatrix
    K = QQ.cyclotomic_field(5, alias="b")

    def fieldmat(m):
        values = [[K.from_sympy(reduce_entry(q).subs(t, K.ext.as_expr()))
                   for q in row] for row in m.tolist()]
        return DomainMatrix(values, m.shape, K)

    def coefficients(m):
        flat = []
        for row in m.to_list():
            q = row[0].to_list()
            flat.extend(list(reversed(q))+[0]*(4-len(q)))
        return sp.Matrix(flat)

    generators = {ch: fieldmat(m) for ch, m in zip("ABC", (A, B, C))}
    for ch in "ABC":
        generators[ch.lower()] = generators[ch].inv()
    identity = fieldmat(I)
    u = fieldmat(I[:, 0])
    P = fieldmat((C-t**2*I)/(1/t-t**2))
    assert P*P == P and P*u == fieldmat(sp.zeros(4, 1))

    @lru_cache(None)
    def word(s):
        if not s:
            return identity
        return word(s[:-1])*generators[s[-1]]

    cols = []
    for s in ("", "A", "B", "C", "a", "b", "c",
                           "AA", "AB", "AC", "Ab", "Ac", "BA", "BB"):
        g = word(s+"ABab"+s[::-1].swapcase())
        v = g*P*g.inv()*u
        cols.append(coefficients(v))
    matrix = sp.Matrix.hstack(*cols)
    rows = matrix.T.rref()[1]
    assert list(rows) == list(range(12)) + [13, 14]
    assert len(rows) == 14
    det = matrix[list(rows), :].det()
    assert det == 86207701264648437500
    print("Independent fifth-root columns. Minor rows (one-based):",
          [i+1 for i in rows], "determinant:", det)



if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify_fifth()
    verify_columns()


def all_prime_columns():
    """Two Laurent coordinates certify independence for arbitrarily large p."""
    h = (A*B*A.inv()*B.inv()).applyfunc(sp.cancel)
    P = (C-t**2*I)/(1/t-t**2)
    v = h*P*h.inv()*I[:, 0]
    a = 2*t**8-t**7-t**6+4*t**5-2*t**4-t**3+3*t**2-1
    b = 2*t**4+t**3+3*t-1
    d, e = t**2+t+1, t**2-t+1
    assert sp.cancel((P*v)[1]+(t-1)**2*(t+1)**2*e*a/(t**6*d)) == 0
    assert sp.cancel(((I-P)*v)[0]-(t-1)**4*(t+1)**5*e**2*b/(t**7*d**2)) == 0
    for f in (a, b):
        for p in (5, 7):
            assert sp.rem(f, sp.cyclotomic_poly(p, t), t) != 0
        assert sp.degree(f, t) < 10
    print("Two nonzero projected coordinates for every prime p >= 5.")


if __name__ == "__main__":
    all_prime_columns()
