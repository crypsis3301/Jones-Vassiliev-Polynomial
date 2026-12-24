"""Finite arithmetic checks for Sections 1–5. Only Python standard library."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from collections import Counter


def mul(a,b):
    v = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j] += x*y
    return v


def power(a,n):
    v=[1]
    for _ in range(n):
        v=mul(v,a)
    return v


def det(rows):
    if not rows:
        return 1
    return sum((-1)**i*a*det([r[:i]+r[i+1:] for r in rows[1:]])
               for i,a in enumerate(rows[0]))


dots={1:[1,3,4],2:[1,3,6,8,9],4:[1,3,13,16,18,19],8:[1,3,33,36,38,39]}
for n,holes in dots.items():
    assert [i for i,c in enumerate(power([1,0,1,0,0,-1],n)) if not c]==holes
print('Figure on page 1 checked by direct multiplication.')


def check(roots,multiplicities,n):
    # The first two roots collide under every even powering.
    d=len(roots)
    D=sum(multiplicities)
    factors=[[-a,1] for a in roots]
    R=[1]
    P=[1]
    S=[0]*(d+1)
    for i,(f,m) in enumerate(zip(factors,multiplicities)):
        R=mul(R,f)
        P=mul(P,power(f,m))
        w=[0,m]
        for j,g in enumerate(factors):
            if i!=j:
                w=mul(w,g)
        S=[x+y for x,y in zip(S,w)]
    assert S[d]==D*R[d]
    c=power(P,n)
    assert any(all(c[k:k+d]) for k in range(n*D-d+2))
    for j in range(n*D+d+1):
        assert sum((R[l]*(j-l)-n*S[l])*c[j-l] for l in range(d+1)
                   if 0<=j-l<=n*D)==0
    x=F(5,7)
    def vec(h,a):
        return sum(ck*F(a)**(k-h)/(k-h-x) for k,ck in enumerate(c))
    for a in roots:
        w={h:vec(h,a) for h in range(-d,10)}
        for h in range(10):
            assert sum((R[l]*(x+h-l)-n*S[l])*w[h-l] for l in range(d+1))==0
    H=9
    patterns=[(0,)+t for t in combinations(range(1,H),d-1)]
    values={p:[] for p in patterns}
    for j in range(max(n*D+1,d*H+1)):
        basis=[[F(int(i==k)) for k in range(d)] for i in range(d)]
        e=1
        for h in range(d,H):
            a=[R[l]*(j+h-l)-n*S[l] for l in range(d+1)]
            e*=a[0]
            basis.append([-sum(a[l]*basis[h-l][k] for l in range(1,d+1))/a[0]
                          for k in range(d)])
        scaled=[[int(e*v) for v in row] for row in basis]
        assert all((e*v).denominator==1 for row in basis for v in row)
        for p in patterns:
            b=det([scaled[h] for h in p])
            values[p].append(b)
            if j+p[-1]<=n*D:
                assert all(sum(v*t for v,t in zip(scaled[h],c[j:j+d]))==e*c[j+h]
                           for h in p)
                if b:
                    assert any(c[j+h] for h in p)
    for p,v in values.items():
        if any(v):
            assert v.count(0)<=d*H
        if len(set(b-a for a,b in zip(p,p[1:])))==1:
            assert any(v)
    return len(values)


count=0
for roots,exps in [((1,-1),(1,2)), ((1,-1,-2),(2,2,1)), ((2,-2,3),(3,1,2))]:
    for n in (4,7,10):
        count+=check(roots,exps,n)
print(count,'offset-pattern tests with repeated roots and colliding powers passed.')

# V_{T(3,5)}=t^4+t^6-t^10, Q has lattice 2, e.g. the occupied row law below
# is a separate toy distribution rather than a Khovanov rank calculation.
V=[1,0,1,0,0,0,-1]
Q=mul(V,V[::-1])
for n in (1,2,4,8,16,32):
    c=power(Q,n)
    assert c[6*n]==sum(z*z for z in power(V,n))
    assert max(map(abs,c))==c[6*n]
    w=power([1,2,1],n)
    assert sum(w[::2])*2==sum(w)
    assert all(a==0 for a in c[1::2])
print('Constant terms, Fourier maximum bounds and lattice tests passed.')
