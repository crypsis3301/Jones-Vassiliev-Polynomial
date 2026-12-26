"""Integer certificates for fixed crossings.  Run python3 -IB uniform12.py.
Supersedes the exploratory search. A constant map is checked as a singleton.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from barrier12 import W, pair, data, grow, construction
from collections import Counter
from fractions import Fraction

def obstruction():
    f,g,S,E,pairs=data(5,W,1)
    def roots(fn):
        a,b,c=map(fn,(0,1,2))
        assert all(x+z==2*y for x,y,z in zip(a,b,c))
        assert not set(a)&{1,-1}
        return {(t-x)//(y-x) for x,y in zip(a,b) if y!=x for t in (-1,1) if not (t-x)%(y-x)}
    bad=set()
    def A(i,p):return f(i,i)+g[i]**2*p
    def B(i,j,p):return f(i,j)+g[i]*g[j]*p
    for i,s in enumerate(S):
        bad|=roots(lambda p:[A(i,p),1-s*A(i,p)])
    for i,j,o in pairs:
        bad|=roots(lambda p:pair(A(i,p),o*B(i,j,p),A(j,p),S[i],S[j]))
    for i in E:
        for u,v,_ in pairs:
            if i not in (u,v) or u in E and v in E:continue
            j=u if v==i else v
            for l in E:
                for sign in (-1,1):
                    bad|=roots(lambda p: pair(S[i]*f(l,l)+g[l]**2*A(i,p),sign*g[l]*B(i,j,p),A(j,p),S[i]*S[l],S[j]))
    assert len(bad)==131
    while True:
        pre={(S[i]*t-f(i,i))//(g[i]**2) for t in bad for i in E
             if (S[i]*t-f(i,i))%(g[i]**2)==0}
        if pre<=bad:break
        bad.update(pre)
    print('Integral bad set',len(bad),min(bad),max(bad))
    assert (len(bad),min(bad),max(bad))==(150,-711,6187)
    return bad

def pre(G,C):
    """Return an integer preimage set or None if every input can hit C."""
    r=set()
    for u,v,s in G:
        if not v:
            if s*u in C:return None
        else:
            r.update((s*b-u)//v for b in C if not (s*b-u)%v)
    return r

def amps(k):
    _,w,_=construction(k,[1])
    assert len(w)==56*k+11
    f,g,S,E,pairs=data(8,w,7)
    return [(f(i,i),g[i]**2,S[i]) for i in range(len(w))]

def total():
    C=obstruction()
    bad={0:C,**{k:pre(amps(k),C) for k in (5,6,7)}}
    assert all(d is not None for d in bad.values())
    assert pre([(-1,0,-1)],C) is None
    assert pre([(-1,0,-1)],bad[5])==set()
    g=grow(-22,22)
    assert len(g)==437
    assignment=[next(k for k,d in bad.items() if pre([t],d)==set()) for t in g]
    count=Counter(assignment)
    print('Amplifier multiplicities',count)
    assert count=={0:326,5:88,6:20,7:3}
    size=sum(56*k+11 if k else 1 for k in assignment)
    assert size==34083 and size*4148==141376284
    print('Crossings per box',size*4148)
    r=Fraction(13,4)
    vals={16*x for s in (-1,1) for t in (-1,1) for x in pair(s*r,0,t*r,s,t)}
    assert all(v.denominator==1 and abs(v)<=403 and abs(v)!=16 and (v==0 or abs(v)>16) for v in vals)
    print('Absolute constants times 16',sorted({int(abs(v)) for v in vals}))
    g=grow(-5,5)
    assert len(g)==97 and all(v==0 or v>=16 for u,v,s in g)
    print('Nonzero slopes have modulus at least 16.')

if __name__=='__main__':
    assert __debug__
    total()
