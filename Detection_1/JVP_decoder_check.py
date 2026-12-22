#!/usr/bin/env python3
"""Verify quotient matrices and test the exact post-center decoder.

Run with Python 3.10+ and SymPy, with assertions enabled. The exhaustive
part uses sparse integer Laurent polynomials. It tests the decoder,
not the geometric input to the three-post normalization.
"""
from itertools import product
import sympy as s


def matrices():
    t = s.Symbol('t')
    X = s.Matrix([[-t,t+1,0,0], [0,1/t,0,0], [-t,t,t**2,0], [0,1,0,-t]])
    Y = X.extract([0,2,1,3], [0,2,1,3])
    phi = s.Matrix([[1,0,0,-1-t]])
    for z in (X,Y):
        assert (z[:,3]+t*s.eye(4)[:,3]).is_zero_matrix
        assert (phi*z+t*phi).applyfunc(s.cancel).is_zero_matrix
    swap = s.eye(3).extract([0,2,1],[0,1,2])
    assert ((X*Y*X)[:3,:3]-t**2*swap).applyfunc(s.cancel).is_zero_matrix
    u = s.Matrix([[1],[0],[0]])
    for z,key in [(X,'X'), (X.inv(),'x'), (Y,'Y'), (Y.inv(),'y')]:
        a = s.Matrix(s.symbols('a:3'))
        got = step(key, tuple({0:c} for c in a))
        polynomial = s.Matrix([sum(t**k*c for k,c in p.items()) for p in got])
        assert (z[:3,:3]*a-polynomial).applyfunc(s.cancel).is_zero_matrix
    assert ((X*Y)**3)[:3,:3].applyfunc(s.cancel)*u == t**4*u


# Each polynomial is exponent -> coefficient with no zero entries.
def lin(*terms):
    out = {}
    for p,deg,c in terms:
        for i,a in p.items():
            out[i+deg] = out.get(i+deg,0)+a*c
    return {i:a for i,a in out.items() if a != 0}


def step(j,v):
    a,b,c = v
    if j in 'Yy':
        z = step('X' if j=='Y' else 'x',(a,c,b))
        return z[0],z[2],z[1]
    if j == 'X':
        return (lin((a,1,-1),(b,0,1),(b,1,1)), lin((b,-1,1)),
                lin((a,1,-1),(b,1,1),(c,2,1)))
    assert j == 'x'
    return (lin((a,-1,-1),(b,0,1),(b,1,1)), lin((b,1,1)),
            lin((a,-2,-1),(b,-1,1),(c,-2,1)))


def direct(word, swap):
    v = ({0:1},{},{})
    for j in reversed(word):
        v = step(j,v)
    return (v[0],v[2],v[1]) if swap else v


def low(v):
    return min(i for p in v for i in p)


def direction(v):
    k = low(v)
    return tuple(i for i,p in enumerate(v) if k in p)


def decode(v):
    # Products of the generators on e_1 are primitive over Z[t,t^-1].
    height = max(i for p in v for i in p) - low(v)
    lead = direction(v)
    swap = lead in {(2,), (0,1)}
    if swap:
        v = (v[0],v[2],v[1])
    prefix = ''
    while direction(v) == (1,):
        assert len(prefix) < height+1
        k = low(v)
        a = v[2].get(k+2,0)
        assert all(i >= k+2 for i in v[2])
        assert a in {0, v[1][k]}
        j = 'X' if a else 'y'
        prefix += j
        v = step(j.swapcase(),v)
    a,b,c = v
    assert not b and len(a)==1
    d = lin((a,0,1),(c,0,-1),(c,1,-1))
    assert len(d)==1
    k = min(d)-min(a)
    assert k>=0 and d[min(d)]==a[min(a)]*(-1)**k
    assert len(prefix)+k <= height+1
    return prefix+'X'*k, swap


def check(limit=10):
    matrices()
    count = 0
    for n in range(limit+1):
        for chars in product('Xy', repeat=n):
            w = ''.join(chars)
            k = n-len(w.rstrip(w[-1:])) if n else 0
            for flip in (False,True):
                v = direct(w,flip)
                assert decode(v) == (w,flip and n>0)
                b = max(i for p in v for i in p)-low(v)
                expected = n-int(bool(n) and w[0]=='X') if k==n else 3*n-2*k-1
                assert b==expected
                count += 1
    print(f"Verified matrices, row and {count:,} decoder inputs through length {limit}.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
