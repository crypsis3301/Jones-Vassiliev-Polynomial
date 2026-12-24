from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import prod, gcd, factorial


def basis(columns):
    pivots = {}
    for b in columns:
        while b:
            p = b & -b
            if p not in pivots:
                pivots[p] = b
                break
            b ^= pivots[p]
    return pivots


def remainder(pivots, b):
    for p in sorted(pivots):
        if b & p:
            b ^= pivots[p]
    return b


def flat_check(columns, y, x):
    # Generate flats by closure, keeping the complement of each discovered flat.
    seen = set()
    energies = Counter()
    todo = [()]
    while todo:
        spanning = todo.pop()
        f = basis(spanning)
        images = [remainder(f,b) for b in columns]
        outside = tuple(j for j,img in enumerate(images) if img)
        if outside in seen:
            continue
        seen.add(outside)
        energy = len(f) + sum(y[j] for j in outside)
        energies[energy] += 1
        if energy == 0:
            # a counts boxes of weight two only.
            optimum = (len(f), len(set(images)-{0}),
                       sum(u == 2 and remainder(f,1 << i)==0
                           for i,u in enumerate(x)))
        todo.extend(spanning+(columns[j],) for j in outside)
    return min(energies), energies[0], energies[1], optimum


def jets(x, y, columns, order=5):
    N = len(x)
    D = [[Q(0)]*(order+1) for _ in range(order+1)]
    D[0][0] = 1
    def mul(a,b):
        return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(order+1)]
    d = [Q(1,4),0,Q(-1,16),0,Q(1,96),0]
    for j in range(1,order+1):
        D[j] = mul(D[j-1],d)
    # Work with monomials in (1-exp(w*h)), with empty selected state
    # as origin. Subsets of size > order have zero contribution.
    answer = D[0][:]
    weights = x+y
    from functools import lru_cache
    @lru_cache(None)
    def rank(mask):
        rows=mask & ((1<<N)-1)
        cols=mask>>N
        return len(basis(columns[j]&rows for j in range(len(y)) if cols>>j&1))
    for n in range(2,order+1):
        for indices in combinations(range(len(weights)), n):
            if indices[0]>=N or indices[-1]<N:
                continue
            mask=sum(1<<i for i in indices)
            counts=Counter()
            subset=mask
            while True:
                counts[rank(subset)]+=(-1)**(n-subset.bit_count())
                if not subset:
                    break
                subset=(subset-1)&mask
            if not any(counts.values()):
                continue
            factor=[sum(c*D[j][k] for j,c in counts.items()) for k in range(order+1)]
            for i in indices:
                factor=mul(factor,[0]+[Q(-weights[i]**k,factorial(k))
                                       for k in range(1,order+1)])
            answer=[u+v for u,v in zip(answer,factor)]
    return answer


def check(x, singles, pairs, first):
    n=len(x)
    y=[]; columns=[]
    for j,w in enumerate(singles+pairs):
        if w:
            y.append(w)
            columns.append(1<<j if j<n else 1+(1<<(j-n+1)))
    assert len(set(columns)) == len(columns)
    degrees=Counter()
    for b,w in zip(columns,y):
        degrees[sum(u for i,u in enumerate(x) if b>>i&1)]+=w
    assert any(q<r and degrees[q]>0>degrees[r] for q in degrees for r in degrees)
    positive=basis(b for b,w in zip(columns,y) if w>0)
    assert len(basis(columns))==n and len(positive)==(10 if first else 8)
    assert (gcd(*x),gcd(*y))==((4,2) if first else (2,2))
    for b,w in zip(columns,y):
        for i,u in enumerate(x):
            if (b>>i)&1:
                assert u%4==0 or (w>0 and w%4==0)
    # Arrowhead matrix of tree paths in the star.
    den=[1-u*(a+b) for u,a,b in zip(x[1:],singles[1:],pairs)]
    det=prod(den)*(1-x[0]*(singles[0]+sum(pairs))-
                   x[0]*sum(Q(u*b*b,v) for u,b,v in zip(x[1:],pairs,den)))
    j=jets(x,y,columns)
    print('rank, positive rank, V(-1), jets:',n,len(positive),det,j)
    if first:
        assert det==1 and j==[1,0,0,0,0,-132344760]
    else:
        assert j[:4]==[1,0,0,0]
        flats=flat_check(columns,y,x)
        print('L, counts, (r,s,a):',flats)
        assert flats==(0,1,18,(8,3,1))


if __name__=='__main__':
    assert __debug__
    check([4,4,4,4,20,84,144,8,56,700],
          [160,22,22,10,200,2,2,-2,-2,-2],
          [-20,-16,-2,-190,-2,-2,2,2,2],True)
    check([4]*5+[36,36,2,24,32,32],[-6]+[2]*4+[0]*6,
          [2]*6+[4,-4,-2,-2],False)
