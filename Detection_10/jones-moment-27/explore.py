"""Exact check of the four-projection norm gap. Uses only the standard library."""
from math import gcd, lcm
from itertools import permutations
from fractions import Fraction
from collections import Counter

def generate_involutions(labels):
    if not labels:
        yield ()
        return
    a,*rest = labels
    for b in labels:
        for rel in generate_involutions([c for c in rest if c!=b]):
            vals = iter(rel)
            yield tuple(b if x==a else a if x==b else next(vals) for x in labels)

def pair_list(n):
    # Simultaneous relabeling makes P a product of adjacent transpositions.
    I=range(n)
    for h in range(n//2+1):
        P=tuple(i^1 if i<2*h else i for i in I)
        for Q in generate_involutions(list(I)):
            if all(P[i]!=Q[i] for i in I):
                yield P,Q

def matrix(P,Q,S):
    n=len(P)
    for i,j in enumerate(S):
        row=[0]*n
        row[i]+=3;row[P[i]]+=1;row[j]-=3;row[Q[j]]-=1
        yield row

def kernel(M):
    n=len(M)
    pivots=[]
    A=[list(map(Fraction,r)) for r in M]
    for j in range(n):
        p=len(pivots)
        k=next((i for i in range(p,n) if A[i][j]),None)
        if k is None: continue
        pivots.append(j); A[k],A[p]=A[p],A[k]
        A[p]=[x/A[p][j] for x in A[p]]
        for i in range(n):
            if i!=p and A[i][j]: A[i]=[x-A[i][j]*y for x,y in zip(A[i],A[p])]
    return [tuple(int(i==k) if i not in pivots else -A[pivots.index(i)][k]
               for k in range(n) if k not in pivots) for i in range(n)]

def rank(M):
    # Exact integer row operations. Apply to a fresh copy.
    n=len(M)
    p=0
    for j in range(n):
        k=next((i for i in range(p,n) if M[i][j]),None)
        if k is None:
            continue
        M[k],M[p]=M[p],M[k]
        for i in range(p+1,n):
            if M[i][j]:
                M[i]=[M[p][j]*x-M[i][j]*y for x,y in zip(M[i],M[p])]
        p+=1
    return p

A=((0,0),(3,0),(5,-6),(5,6),(10,-2),(10,2))
B=((1,-2),(1,2),(6,-6),(6,6),(8,0),(11,0))

def normalize(U,V):
    start=min(x for x,y in U+V)
    d=gcd(*(x-start for x,y in U+V),*(y for x,y in U+V))
    return tuple(sorted(tuple(sorted(((x-start)//d,y//d) for x,y in W))
                        for W in (U,V)))

def test(n):
    I=range(n)
    count=Counter()
    for P,Q in pair_list(n):
        count['pairs']+=1
        for S in permutations(I):
            if any(S[i]==i or S[i]==Q[P[i]] or S[i]==Q[S[P[i]]] for i in I):
                continue
            count['trials']+=1
            M=list(matrix(P,Q,S))
            r=rank([row.copy() for row in M])
            assert r in (n-1,n-2)
            if r==n-1:
                continue
            count['nullity2']+=1
            u=kernel(M)
            assert len(u[0])==2
            denom=lcm(*(a.denominator for a,b in u))
            w=[int(denom*a) for a,b in u]
            assert len(set(w))>1 and all(sum(a*b for a,b in zip(row,w))==0 for row in M)
            U,V=[[(w[i]+w[R[i]],w[i]-w[R[i]]) for i in I] for R in (P,Q)]
            assert normalize(U,V) in ((A,B),normalize([(-x,y) for x,y in A],[(-x,y) for x,y in B]))
    return tuple(count[key] for key in ('pairs','trials','nullity2'))

if __name__=='__main__':
    assert set(A).isdisjoint(B)
    for slope in (-2,-1,0,1,2):
        assert sorted(y+slope*x for x,y in A)==sorted(y+slope*x for x,y in B)
    assert set((11-x,y) for x,y in A)==set(B)
    for n,expected in enumerate(((13,32,0),(18,32,0),(108,4880,16),(204,33408,0)),4):
        counts=test(n)
        print(n,*counts,flush=True)
        assert counts==expected
