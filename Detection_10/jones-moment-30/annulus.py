"""Annular coefficients at the classical point, using only integer arithmetic.
x=A^(-2)=1+h. Keep terms of h-degree at most four.
The trace uses the variable w with z=w+w^-1 for the annular core.
"""
from functools import lru_cache
from pathlib import Path
from runpy import run_path
from itertools import combinations
from math import prod
data=run_path(str(Path(__file__).resolve().parents[1]/'../Detection_9/jones-moment-08/fresh.py'))
B=data['B']
Z=(0,)*5
I=(1,0,0,0,0)

def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))

def times(a,b):
    u,v,w,y,z=a
    c,d,e,f,g=b
    return (u*c,u*d+v*c,u*e+v*d+w*c,u*f+v*e+w*d+y*c,u*g+v*f+w*e+y*d+z*c)

def signed(x,s):
    return tuple(i*s for i in x)

@lru_cache(None)
def X(n):
    coeff=[1]
    for i in range(4):
        coeff.append(coeff[-1]*(n-i)//(i+1))
    return tuple(coeff)

def accumulate(d,k,v):
    if v!=Z: d[k]=plus(d[k],v) if k in d else v

@lru_cache(None)
def states(r,a):
    return [(sum(1<<k for k in u),sum(r-a+j-i for j,i in enumerate(u)))
            for u in combinations(range(r),a)]

@lru_cache(None)
def norm(r,a):
    v=Z
    for _,n in states(r,a):
        v=plus(v,X(-2*n))
    return v

@lru_cache(None)
def matrix(r,a,b,s):
    """Sort order is least significant bit first."""
    v={A+(B<<r):X(-j-k) for A,j in states(r,a) for B,k in states(r,b)}
    scalar=X(s)
    stay=plus(I,signed(X(2*s),-1))
    for i in range(r):
        for j in range(r+i-1,i-1,-1):
            u={}
            for w,t in v.items():
                ab=(w>>j)&3
                if ab in (0,3): accumulate(u,w,t)
                else:
                    accumulate(u,w^(3<<j),times(t,scalar))
                    if ab==(1 if s==1 else 2): accumulate(u,w,times(t,stay))
            v=u
    res=[]
    for c in range(max(0,a+b-r),min(r,a+b)+1):
        d=a+b-c
        value=v.get((2**c-1)<<(r-c) | (2**d-1)<<(2*r-d),Z)
        for A,j in states(r,c):
            for D,k in states(r,d):
                assert v.get(A+(D<<r),Z)==times(value,X(-j-k))
        if value!=Z:res.append((c,d,value))
    return res

def mult(seq):
    p=I
    for a in seq: p=times(p,a)
    return p

def quotient(n,d):
    v=[]
    for i in range(5):
        c=n[i]-sum(v[j]*d[i-j] for j in range(i))
        assert c%d[0]==0
        v.append(c//d[0])
    return tuple(v)

def trace(r,shift,gap=3):
    total=Z
    m=r-shift
    denom=mult(norm(r,j) for j in range(r+1))
    cups=[signed(mult([X(k)]+[norm(r,j) for j in range(r+1) if j!=k]),(-1)**k) for k in range(r+1)]
    caps=[signed(times(X(k-r),norm(r,k)),(-1)**(r-k)) for k in range(r+1)]
    for a in range(m+1):
        for b in range(m-a+1):
            c=m-a-b
            v={(a,b,c,k,r-k):u for k,u in enumerate(cups)}
            for t in [1]*gap+B:
                j=abs(t)-1
                w={}
                for st,z in v.items():
                    if z==Z:continue
                    for aa,bb,u in matrix(r,st[j],st[j+1],1 if t>0 else -1):
                        accumulate(w,st[:j]+(aa,bb)+st[j+2:],times(z,u))
                v=w
            for k,f in enumerate(caps):
                total=plus(total,times(f,v.get((k,r-k,a,b,c),Z)))
    return signed(quotient(total,denom),(-1)**(r*gap))

if __name__=='__main__':
    if not __debug__: raise ValueError('enable assertions')
    assert data['top']()==0
    assert data['trace'](B,[1]*3) !=0
    for r in range(1,6):
        for shift in range(r,0,-1):
            print(r,shift,trace(r,shift),flush=True)
