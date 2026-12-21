#!/usr/bin/env python3
"""Exact checks for Two applications of the Jones--Vassiliev expansion.
Python 3.10+, no dependencies. Use --full for independent TL checks on
the long 5- and 30-divisible examples too. Never uses floats.
"""
import sys
from math import gcd, prod, factorial, comb
from itertools import combinations


def inverse(w):
    return [-s for s in w[::-1]]


def comm(u, v):
    return u + v + inverse(u) + inverse(v)


a = [-1, 2, 1, 3, -2, -3] * 4
b = [2,2,1,-2,-2,-3,-3,2,-1,-1,-1,-2,3,-2,1,2,2,-3,-3,-1,-2,-2,
     1,-2,-2,1,3,-2,3,2,2,2,1,-2,3,-2,1,-2,-2,1,3,3,2,-3]
alpha = ('1213221313222131221312213131232112322131232213132221312213'
         '1222131232213123221312321131313221312213122213221313212131'
         '3212131232113221332213322131232113212131321213132213222131')
c = inverse([1,2,3,1,2,1])*29 + list(map(int, alpha))
F = [1,-3]
P, Q = [1,2,3], [2,1,3]
W6 = comm(comm(a,F),b)
W5 = comm(c,F)
W30 = comm(W6, c + [-s for s in c])


def add(dst, src, shift=0, scale=1):
    for k,v in src.items():
        j = k + shift
        dst[j] = dst.get(j,0) + scale*v
        if dst[j] == 0:
            del dst[j]


def burau(w, n=4):
    """Unreduced Burau matrix over Z[t,t^-1], multiplied on the right."""
    matrix = [[{0:1} if i==j else {} for j in range(n)] for i in range(n)]
    for s in w:
        i = abs(s)-1
        for row in matrix:
            x,y = row[i:i+2]
            if s>0:
                z = x.copy()
                add(z,x,1,-1)
                add(z,y)
                row[i],row[i+1] = z, {k+1:v for k,v in x.items()}
            else:
                z = x.copy()
                add(z,y)
                add(z,y,-1,-1)
                row[i],row[i+1] = {k-1:v for k,v in y.items()},z
    return matrix


def minus_identity(M):
    for i,row in enumerate(M):
        add(row[i],{0:-1})
    return M


def content(M):
    return gcd(*(v for row in M for col in row for v in col.values()))


def jet(tpoly, r):
    return sum(v*prod(range(k-r+1,k+1))//factorial(r)
               for k,v in tpoly.items())


def matrix_jet(M,r):
    return [[jet(q,r) for q in row] for row in M]


def mul(A,B):
    return [[sum(x*y for x,y in zip(r,s)) for s in zip(*B)] for r in A]


def bracket(A,B):
    return [[x-y for x,y in zip(u,v)] for u,v in zip(mul(A,B),mul(B,A))]


def trace(A):
    return sum(row[i] for i,row in enumerate(A))


H = [[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]


def std(A):
    Z = mul(mul(H,A),H)
    assert not any(Z[0][1:]) and not any(r[0] for r in Z[1:])
    assert all(v%4==0 for r in Z for v in r)
    return [[v//4 for v in r[1:]] for r in Z[1:]]


def seed(w, d, divisor):
    M = minus_identity(burau(w))
    assert content(M)==divisor
    assert all(not any(map(any,matrix_jet(M,i))) for i in range(d))
    return std(matrix_jet(M,d))


def strands(w, omit=None):
    order = list(range(4))
    counts = {p:0 for p in combinations(order,2)}
    out = []
    for s in w:
        i = abs(s)-1
        pair = tuple(sorted(order[i:i+2]))
        sign = 1 if s>0 else -1
        counts[pair] += sign
        if omit is not None and omit not in pair:
            out.append(sign*(i+1-(order.index(omit)<i)))
        order[i],order[i+1] = order[i+1],order[i]
    return order,counts,out


def trace_jones_diff(w, closure):
    """Compute V-1 using the two closed 4-braid traces, t=x**2."""
    z = {}
    for word,sgn in ((w+closure,1),(closure,-1)):
        for i,row in enumerate(burau(word)):
            add(z,row[i],scale=sgn)
    numerator = {}
    for shift in (1,2,3):
        add(numerator,z,shift)
    ans = {}
    for k in range(max(numerator),min(numerator),-1):
        if k in numerator:
            ans[k-1] = numerator.pop(k)
            add(numerator,{k-1:-ans[k-1]})
    assert not numerator
    return ans


def times_delta(dst,src,shift):
    add(dst,src,shift-1,-1)
    add(dst,src,shift+1,-1)


def tl_jones(w, n=4):
    """Independent all-state bracket compressed into planar matchings.
    Top indices 0..n-1, bottom n..2n-1, both ordered left-to-right.
    """
    start = tuple(range(n,2*n))+tuple(range(n))
    terms = {start:{0:1}}
    wr = 0
    for s in w:
        sign = 1 if s>0 else -1
        wr += sign
        i = n+abs(s)-1
        j = i+1
        nxt = {}
        for state,poly in terms.items():
            add(nxt.setdefault(state,{}),poly)
            u,v = state[i],state[j]
            if u==j:
                times_delta(nxt[state],poly,sign)
            else:
                z = list(state)
                z[u],z[v],z[i],z[j] = v,u,j,i
                add(nxt.setdefault(tuple(z),{}),poly,sign)
        terms = {s:p for s,p in nxt.items() if p}
    ans = {}
    for state,poly in terms.items():
        todo = set(range(2*n))
        circles = 0
        while todo:
            circles += 1
            j = next(iter(todo))
            while j in todo:
                todo.remove(j)
                todo.remove(state[j])
                j = start[state[j]]
        for _ in range(circles-1):
            dest = {}
            times_delta(dest,poly,0)
            poly = dest
        add(ans,poly,wr,-1 if wr%2 else 1)
    assert all(k%2==0 for k in ans)
    return {k//2:v for k,v in ans.items()}


def jvp(tpoly):
    """Eliminate the extreme terms in the basis t^-floor(r/2) (t-1)^r."""
    residual = tpoly.copy()
    out = {}
    while residual:
        lo,hi = min(residual),max(residual)
        if hi > -lo:
            r = 2*hi-1
            v = residual[hi]
        else:
            r = -2*lo
            v = residual[lo]
        assert r>=0 and r not in out
        out[r] = v
        add(residual,{i-r//2:(-1)**(r-i)*comb(r,i) for i in range(r+1)},scale=-v)
    return out


def test_words(full):
    assert len(alpha)==174
    for w in (a,b,c):
        assert strands(w)[0]==list(range(4))
    for w in (b,c):
        assert not any(strands(w)[1].values())
    for i in range(4):
        M = minus_identity(burau(strands(c,i)[2],3))
        assert not any(map(any,matrix_jet(M,2)))
    assert seed(a,1,2)==[[4,0,4],[0,0,0],[4,0,-4]]
    assert seed(b,2,3)==[[0,-6,-6],[6,0,6],[6,-6,0]]
    assert seed(c,4,5)==[[0,80,160],[-80,0,0],[-160,0,0]]
    L = std(matrix_jet(burau([1,1]),1))
    for w,m,r,close,expected in (
            (W6,6,3,Q,[144,-144,288]),
            (W5,5,4,P,[-960]),
            (W30,30,7,P,[23040,-299520,46080])):
        assert strands(w)[0]==list(range(4))
        assert sum(1 if s>0 else -1 for s in w)==0
        assert not content(minus_identity(burau([s if abs(s)!=3 else s//3 for s in w],3)))
        M = minus_identity(burau(w))
        assert content(M)%m==0
        assert all(not any(map(any,matrix_jet(M,j))) for j in range(r))
        U = std(matrix_jet(M,r))
        R = std(matrix_jet(burau(close),0))
        for coef in expected:
            assert 3*trace(mul(U,R))==2*coef
            U = bracket(U,L)
        D = trace_jones_diff(w,close)
        assert all(jet(D,i)==0 for i in range(r)) and jet(D,r)==expected[0]
        assert gcd(*D.values())==m
        bounds = {5:(-57,61,121),6:(-40,44,87),30:(-202,207,413)}
        if m==6:
            assert 1+sum((-1 if i%2 else 1)*v for i,v in D.items())==-44141492276593762175
        layers = jvp(D)
        assert min(layers)==r and layers[r]==expected[0]
        assert gcd(*layers.values())==gcd(*D.values())
        assert max(layers)<=3*(len(w)+len(close))
        assert (min(D),max(D),max(layers))==bounds[m]
        if m==6:
            assert layers[4]==-1008 and layers[5]==3864
        if full or m==6:
            J = tl_jones(w+close)
            add(J,{0:-1})
            assert J==D
        print(f'm={m:2}, length={len(w)+len(close)}, support(V-1)=[{min(D)},{max(D)}],'
              f' content={gcd(*D.values())}, first JVP=({r},{layers[r]}), last={max(layers)}')
    assert tl_jones(P)=={0:1} and tl_jones(Q)=={0:1}
    assert tl_jones([1,1,1],2)=={1:1,3:1,4:-1}


def check_coordinates():
    """Three claims about realizable finite lists. Division is over Z[t]."""
    E = {0:1,1:1,2:2,3:1,4:1}
    step = {}
    for i,factor in enumerate([1,-2,1]):
        add(step,E,i,factor)
    T = {1:1,3:1,4:-1}
    for F,base,value in [
        ({3:1,4:1,7:-1}, {0:1}, 1),
        ({8:2,10:2,11:-2,12:1,13:-2}, {0:1}, 9),
        ({6:1,7:1,9:1,10:-1,12:-1}, T, -3),
    ]:
        remainder = F.copy()
        add(remainder,base,scale=-1)
        while remainder and max(remainder)>=6:
            i = max(remainder)
            add(remainder,step,i-6,-remainder[i])
        assert not remainder
        assert sum((-1)**k*v for k,v in F.items())==value
    assert max(jvp({3:1,4:1,7:-1}))==13
    assert 17%16==1 and 17%32 not in (1,31)


def check_symplectic():
    """Check the exact commutator identities in genus three at sample levels."""
    def I():
        return [[int(i==j) for j in range(6)] for i in range(6)]

    def D(i,j,a):
        M = I()
        M[i][j] = a
        M[j+3][i+3] = -a
        return M

    def U(i,j,a):
        M = I()
        M[i][3+j] = M[j][3+i] = a
        return M

    for r in range(1,13):
        a = 2**r
        M = mul(mul(D(0,2,a),D(2,1,2)),mul(D(0,2,-a),D(2,1,-2)))
        assert M==D(0,1,2*a)
        M = mul(mul(D(0,1,a),U(0,1,2)),mul(D(0,1,-a),U(0,1,-2)))
        assert M==U(0,0,4*a)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O so all verification assertions are active.')
    check_symplectic()
    check_coordinates()
    test_words('--full' in sys.argv)
    print('All checks passed.')
