"""Exact four-row test and reconstruction. Levels are integers. No dependencies."""
from collections import Counter
from itertools import product
from functools import lru_cache

A, B, C, D = range(4)
def sign(k):
    return 1-2*(k % 2)

def euler(vertices, j0):
    return [sum(n*sign(j0+r-d) for (r,d),n in vertices.items() if r==t)
            for t in range(4)]

def pair(out,r,d,s,e,k):
    assert k>=0
    out[r,d]+=k
    out[s,e]+=k

def solve(j0,L,U,H,Y):
    """Return a witness, or None when the corner or parity tests fail."""
    assert -3<=j0<=0 and U-L>=3 and Y[1]==j0+Y[0] and 0<=Y[0]<4
    assert min(H.values())>=0
    assert all(L<=d<=U for r,d in [*H,Y])
    assert sum(euler(H,j0))==sum(sign(d)*n for (r,d),n in H.items())==1
    K=H.copy()
    K[Y]-=1
    if min(K[A,L],K[B,L],K[C,U],K[D,U])<0:
        return
    I=range(L,U+1)
    t=Counter()
    for d in I:
        t[d]=K[A,d]-K[B,d]-K[C,d-1]+K[D,d-1]-t[d-1]
    assert t[U]==K[D,U]-K[C,U]
    E=[int(j0+r==0)-sign(Y[1])*(r==Y[0]) for r in range(4)]
    c,m=Counter(),Counter()
    for p in range(2):
        k=sum(t[d] for d in I if d%2==p)-sign(p)*(E[A]-E[B])
        if k<0:
            m[next(d for d in range(L+1,U) if d%2!=p)]=-k
            continue
        for d in range(L,U-1):
            if d%2!=p:
                continue
            c[d]=min(k,K[A,L] if d==L else K[D,U] if d==U-2 else k)
            k-=c[d]
        if k:
            return
    q=0
    BN=Counter([Y])
    for d in I:
        q+=t[d]-c[d]+c[d-1]-c[d-2]+m[d]
        pair(BN,A,d,C,d+1,max(q,0))
        pair(BN,B,d,D,d+1,max(-q,0))
        pair(BN,A,d,D,d+2,c[d])
        pair(BN,B,d,C,d,m[d])
    assert q==0
    R=H.copy()
    R.subtract(BN)
    N=H.copy()
    assert R[A,L]==R[B,L] and R[C,U]==R[D,U]
    pair(BN,A,L,B,L,R[A,L])
    pair(BN,C,U,D,U,R[C,U])

    def square(d,P,Q,u,v):
        pair(N,A,d,C,d-1,P)
        pair(N,B,d,D,d-1,Q)
        pair(BN,A,d,B,d,u)
        pair(BN,C,d-1,D,d-1,v)
    for d in range(L+1,U+1):
        P=max(0,R[B,d]-R[A,d],-R[A,d],-R[C,d-1])
        Q=P+R[A,d]-R[B,d]
        square(d,P,Q,P+R[A,d],P+R[C,d-1])
    k=(int(j0==0)-euler(N,j0)[0])*sign(j0)
    if k:
        square(next(d for d in range(L+1,U+1) if sign(d)*k>0),*([abs(k)]*4))
    assert +N==+BN and all(L<=d<=U for r,d in +N)
    assert euler(N,j0)==[int(r+j0==0) for r in range(4)]
    return +N

@lru_cache(None)
def matching(cells):
    """Independent literal search for a perfect BN matching on a small population."""
    if not cells:
        return True
    r,d=cells[0]
    for b in range(1,len(cells)):
        s,e=cells[b]
        if r<s and e-d==s-r-1 and matching(cells[1:b]+cells[b+1:]):
            return True
    return False

def small():
    checked=0
    for H in [Counter([(r,d)]) for r,d in product(range(4),range(0,4,2)) if r%2==0]:
        found=set()
        for counts in product(range(3),repeat=6):
            N=H.copy()
            for ((r,d),k) in zip(product(range(2),range(1,4)),counts):
                pair(N,r,d,r+2,d-1,k)
            if euler(N,0)!=[1,0,0,0]:
                continue
            for y in range(4):
                if N[y,y]==0:
                    continue
                M=N.copy()
                M[y,y]-=1
                if matching(tuple(sorted(M.elements()))):
                    found.add(y)
                    checked+=1
        assert found=={y for y in range(4) if solve(0,0,3,H,(y,y))}
    assert solve(0,0,3,Counter([(C,2)]),(C,2)) is None
    assert solve(0,0,3,Counter([(A,0)]),(C,2))
    print('Small-box literal matching witnesses:',checked)

if __name__=='__main__':
    small()
    ok=fail=0
    for w in range(3,8):
        for j0,L in product(range(-3,1),range(-3,1)):
            U=L+w
            for x in product(range(2),repeat=w+1):
                v=sum(sign(d)*k for d,k in enumerate(x,L))
                if v not in (0,1):
                    continue
                for r in range(4):
                    if (j0+r)%2!=v:
                        continue
                    for s in range(L,U+1):
                        if s%2!=v:
                            continue
                        H=Counter([(r,s)])
                        for d,k in enumerate(x,L):
                            pair(H,A,d,D,d,k)
                        for y in range(4):
                            if L<=j0+y<=U:
                                if solve(j0,L,U,H,(y,j0+y)):
                                    ok+=1
                                else:
                                    fail+=1
    print('Reconstructed four-row populations:',ok,'rejected:',fail)
