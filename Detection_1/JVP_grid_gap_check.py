#!/usr/bin/env python3
"""Exact checks for the row and column degree gap. Run beside JVP_conductor12_check.py."""
from itertools import product
import sympy as sp
from JVP_conductor12_check import t, I, X, Y, C, B, star


def simplify(M):
    return M.applyfunc(sp.cancel)


def same(A, B):
    assert simplify(A-B) == sp.zeros(*A.shape)


def order(f):
    n, d = sp.cancel(f).as_numer_denom()
    assert n and d
    return sp.Poly(n, t).terms()[-1][0][0] - sp.Poly(d, t).terms()[-1][0][0]


S = 1+t+1/t
a = -(1+t)/S
b = -(1+t)*(1+t**2)/(t*S**2)
Q = sp.Matrix([[1, a, a, b], [0, 1, 0, -1/S],
               [0, 0, 1, -1/S], [0, 0, 0, 1]])
E = simplify(Q.inv())
P = sp.eye(4)
P.row_swap(1, 2)
R = simplify(B*Y**2)
D = simplify(Q*B*E)
T = simplify(Q*R.inv()*E)
same(T, sp.diag(t**-2, t**-5, t, t**-2))
same(t**4*P*Q*R.inv()*X.inv()**2*E*P, D)
same(t**-4*P*Q*R*E*P, T)
same(Q*C*R*E, sp.diag(t**4, t**4, t, t))
same(Q*C*E, sp.diag(t**2, 1/t, t**2, 1/t))
r = (S**2-1)/S**2
s = (S**2-S-1)/S**2
metric = sp.diag(1, r, r, r*s)
for M in (D, T):
    same(star(M)*metric*M, metric)
    same(M[:2, 2:], sp.zeros(2))
    same(M[2:, :2], sp.zeros(2))


def check_block(d, i, tau):
    Z, W = D[i:i+2, i:i+2], T[i:i+2, i:i+2]
    same(W, sp.diag(*(t**e for e in tau)))
    J = sp.eye(2)
    A = simplify((Z-J/t)/(t**2-1/t))
    same(A*A, A)
    assert sp.cancel(sp.trace(A)-1) == 0
    assert sp.cancel(A[0, 0]-(t**2 if d == 2 else t*(1+t)**2)/(1+t+t**2)**2) == 0
    for mat in (A, J-A):
        for x, y in product(range(2), repeat=2):
            f = mat[x, y]
            lead = sp.cancel(f*t**(-order(f))).subs(t, 0)
            assert lead == (-1 if mat != A and x != y else 1)
    for label, mat in enumerate((A, J-A)):
        for j, k in product(range(2), repeat=2):
            # Twice the order in the rescaled basis.
            rescaled = 2*order(mat[j, k]) + (4-d)*(k-j)
            assert rescaled == d*((j == label)+(k == label))
    assert order(A[1, 0]) == 2 and order(A[0, 1]) == d-2
    for x, y, z in product((-1, 1), repeat=3):
        saving = d*((x == y)+(y == z)-1)
        assert 3 > saving
    for exps in [(-1,), (2,), (1, -1, 1), (-1, -1, 1), (1, 1, 1),
                 (-1, 1, -1, 1, 1)]:
        H = J
        m = 0
        for j, k in enumerate(exps):
            if j % 2:
                H = simplify(H*W**k)
                m += min(e*k for e in tau)
            else:
                H = simplify(H*(t**(2*k)*A+t**(-k)*(J-A)))
                m += min(2*k, -k)
        count = lambda v: sum(x*y > 0 for x, y in zip(v, v[1:]))
        for x, y in product(range(2), repeat=2):
            labels = (2*x-1,)+exps+(2*y-1,)
            assert 2*order(H[x, y]) == 2*m+d*count(labels)+(4-d)*(x-y)
        p = sp.cancel(-H[0, 1]*H[1, 0]/H.det())
        assert -order(p) == -order(1-p) == 3*sum(map(abs, exps))-d*(1+count(exps))
        assert sp.cancel(p+H[0, 0]*H[0, 0].subs(t, 1/t)-1) == 0


def check_path():
    # Compare the bit-dependent part of each entry with the projection count.
    for a, b, z, x, y in product((0, 1), repeat=5):
        m = int(a != b)
        d = 2-z
        p, q, total = -2, 3, 6
        order2 = (6*total*z+d*(m+int(a == x)+int(b == y))
                  +(4-d)*(x-y)-6*(p*x+q*y))
        base = 2*(m+2-a-b)
        formula2 = (6*total*z-(m+2-a-b)*z
                    +2*(2*a+(1-a)*z-3*p)*x
                    +2*(-2+2*b-b*z-3*q)*y)
        assert order2 == base+formula2
    k, x, y = sp.symbols('k x y')
    def change(a, b, m, total, left, right, prev, nxt):
        assert prev+nxt == 1
        return (3*(total-left-right)-(m+2-a-b)//2
                +(1-prev-a)*x+(1-b-nxt)*y)
    assert change(1, 1, 0, k, k, -k, 1, 0) == 3*k-x
    assert change(0, 0, 2, -2*k, k, -k, 1, 0) == -6*k-2+y


def check_windows():
    # For any disagreeing pair, bound 2F - (6*ell - m).
    for a, b, prev in product((0, 1), repeat=3):
        nxt = 1-prev
        offsets = [a+b-2+2*(1-prev-a)*x+2*(1-b-nxt)*y
                   for x, y in product((0, 1), repeat=2)]
        assert -3 <= min(offsets) <= max(offsets) <= 1
        if a == b:
            assert (min(offsets), max(offsets)) == (-2, 0)
    # Inside sign counts of the two possible types of factors.
    for word, expected in [('DTdt'*2, 3), ('TDtd'*4, 7)]:
        mid = word.strip('Tt')
        m = sum(a.isupper() == b.isupper() for a, b in zip(mid, mid[1:]))
        assert m == expected
        # No multiple of 30 in [m-1, m+3].
        assert all(num % 30 for num in range(m-1, m+4))


if __name__ == '__main__':
    check_windows()
    check_path()
    check_block(2, 0, (-2, -5))
    check_block(1, 2, (1, -2))
    print('Grid symmetry, metrics, spectral orders, strict gaps, sample entries and norms OK.')
