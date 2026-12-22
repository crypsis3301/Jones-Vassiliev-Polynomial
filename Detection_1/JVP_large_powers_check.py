#!/usr/bin/env python3
"""Exact finite checks for the large meridian powers criterion.

Run from Detection_1 with Python 3 and SymPy, with assertions enabled.
"""
import sympy as sp
from JVP_conductor12_check import B, C, I, t

L = sp.diag(1/(1+t), 1, 1, 1)
u, v = I[:,0], I[:,3]
phi = sp.Matrix([[-1/(1+t),0,0,1]])
f = phi * L.inv()
P = v * f
Q = I-P


def gauge(M):
    return (L*M*L.inv()).applyfunc(sp.cancel)


def bounds(M):
    support = set()
    for entry in M:
        for term in sp.expand(entry).as_ordered_terms():
            if term:
                degree = term.as_powers_dict().get(t, sp.Integer(0))
                assert degree.is_Integer and (term/t**degree).is_Integer
                support.add(int(degree))
    return min(support),max(support)


def main():
    assert f == sp.Matrix([[-1,0,0,1]])
    assert Q*Q == Q and P*P == P and P*Q == sp.zeros(4)
    assert (1+t)*L*u == u
    assert [bounds(gauge(g)) for g in (B, B.inv(), C, C.inv())] == [
        (-2,3), (-3,2), (-1,2), (-2,1)]
    R, S = (gauge(g).subs(t,-1) for g in (B,C))
    assert R**2 == S**2 == I and R*S == S*R
    orbit = [I, R, S, R*S]
    V = sp.Matrix.hstack(*(a*v for a in orbit))
    rows = sp.Matrix.vstack(*(f*a for a in orbit))
    assert rows*V == 4*I-3*sp.ones(4)
    assert V*sp.ones(4,1) == 8*u
    for j in range(4):
        reset = I.copy()
        for k in range(4):
            reset[j,k] = 0 if j==k else 3
        assert (I-V[:,j]*rows[j,:])*V == V*reset
    print("Laurent degree bounds and all four parity projections checked.")

    # Leading coefficients of a bridge at t=1 for an arbitrary nonempty
    # run of complementary projections. Products of Q(1) reduce to Q(1).
    a = phi.subs(t,1)
    R0 = I-v*a
    assert R0**2 == R0
    J = [g.diff(t).subs(t,1) for g in (B,C)]
    assert sp.Matrix([[(a*g*R0*h*v)[0] for h in J] for g in J]) == sp.Matrix([[2,-1],[-1,2]])
    assert [(a*g*R0*u)[0] for g in J] == [0,-1]
    print("First-jet bridge and endpoint coefficients checked.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
