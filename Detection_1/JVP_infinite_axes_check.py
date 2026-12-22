#!/usr/bin/env python3
"""Exact tables for the infinite meridian family.

Run from Detection_1 with Python 3 and SymPy, with assertions enabled.
"""
from functools import lru_cache
import sympy as sp
from JVP_conductor12_check import A, B, C, I, t

phi = sp.Matrix([[-1/(1+t), 0, 0, 1]])
u, v = I[:, 0], I[:, 3]
letters = dict(B=B, C=C, b=B.inv().applyfunc(sp.cancel), c=C.inv().applyfunc(sp.cancel))
core = ('', 'cbCBCB', 'cbCBBC')


def inverse(w):
    return w[::-1].swapcase()


@lru_cache(None)
def rho(w):
    if not w:
        return I
    return (letters[w[0]] * rho(w[1:])).applyfunc(sp.cancel)


def pole(f):
    a, b = sp.fraction(sp.cancel(f))
    assert a and b
    return sp.Poly(b, t).terms()[-1][0][0] - sp.Poly(a, t).terms()[-1][0][0]


def ker(g, h):
    return (phi * rho(inverse(g)) * rho(h) * v)[0]


def end(g):
    return -(1+t) * (phi * rho(inverse(g)) * u)[0]


P = ((C-I/t)/(t**2-1/t)).applyfunc(sp.cancel)
Q = I-P
L, R = 'B', 'Bc'


def coeffs(row, col):
    return tuple(sp.cancel((row*M*col)[0]) for M in (P,Q))


def table():
    assert (C*B*A - t**2*I - (1-t**2)*v*phi).applyfunc(sp.cancel) == sp.zeros(4)
    assert (P*P-P).applyfunc(sp.cancel) == sp.zeros(4)
    assert (C-t**2*P-Q/t).applyfunc(sp.cancel) == sp.zeros(4)
    p = [[pole(ker(i,j)) for j in core] for i in core]
    e = [pole(end(i)) for i in core]
    assert p == [[0,6,7], [5,0,3], [9,5,0]]
    assert e == [0,3,5]
    left = phi * rho(inverse(R))
    x = [tuple(map(pole, coeffs(phi*rho(inverse(i))*rho(L), rho(R)*v))) for i in core]
    y = [tuple(map(pole, coeffs(left, rho(inverse(L))*rho(i)*v))) for i in core]
    z = tuple(map(pole, coeffs(-(1+t)*left, rho(inverse(L))*u)))
    assert x == [(3,1), (7,5), (10,9)]
    assert y == [(4,5), (9,10), (10,11)]
    assert z == (0,2)
    assert tuple(map(pole, coeffs(left, rho(R)*v))) == (3,3)
    assert all((a-b) % 3 for a,b in x+y+[z])
    print("All core and spectral coefficient pole orders checked.")

    # Inequalities on both coordinates imply the max inequalities for all
    # integer indices.  A common sign of the two indices is unnecessary.
    for i in range(3):
        for s in range(2):
            assert y[i][s]+e[i] > z[s]
            assert x[i][s]+z[s] > e[i]
            assert y[i][s]+x[i][s] > 3
        for j in range(3):
            for s in range(2):
                assert x[i][s]+y[j][s] > p[i][j]
            if i == j:
                continue
            assert p[i][j]+e[j] > e[i]
            for s in range(2):
                assert p[i][j]+x[j][s] > x[i][s]
                assert y[i][s]+p[i][j] > y[j][s]
            for k in range(3):
                if j != k:
                    assert p[i][j]+p[j][k] > p[i][k]
    print("All coefficient inequalities for arbitrary integer indices checked.")


def reduce_word(w):
    stack = []
    for c in w:
        if stack and stack[-1] == c.swapcase():
            stack.pop()
        else:
            stack.append(c)
    return ''.join(stack)


def comm(a,b):
    return a + b + inverse(a) + inverse(b)


def deletion(w, letter):
    return reduce_word(''.join(c for c in w if c.upper()!=letter))


def meridian(g):
    return g + 'CBA' + inverse(g)


def examples():
    a, h, x = core
    assert reduce_word(h+'CB'+inverse(h)) == x
    H, X, O = map(meridian, (h,x,a))
    v1 = X + inverse(H)
    v2 = X + H + inverse(O) + inverse(H)
    assert not deletion(v1,'B') and not deletion(v1,'C')
    assert not deletion(v2,'A')
    w = reduce_word(comm(v1,v2))
    assert w and not any(deletion(w,g) for g in 'ABC')
    for n in [0,-1,1,4,-7]:
        g = L + ('C' if n >= 0 else 'c')*abs(n) + R
        w = reduce_word(comm(w, meridian(g)))
        assert w and not any(deletion(w,q) for q in 'ABC')
    print("Core relation and five successive tail commutators checked.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    table()
    examples()
