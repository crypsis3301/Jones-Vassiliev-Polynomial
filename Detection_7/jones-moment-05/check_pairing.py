#!/usr/bin/env python3
"""Reproduce the examples and the finite distance test. Python 3, no packages."""
from collections import Counter
from itertools import product
if not __debug__:
    raise RuntimeError("Turn assertions on")


def mul(A, B):
    out = Counter()
    for (x,y), n in A.items():
        for (i,j), m in B.items():
            out[x+i,y+j] += n*m
    return out


def euler(A):
    out = Counter()
    for (i,j), n in A.items():
        out[j] += (-1)**(i%2)*n
    return {j:m for j,m in out.items() if m}


def endpoints(C, t=0):
    bars, f = C
    A = Counter({(0, f): 1})
    for (i,j,b), n in bars.items():
        if b>t:
            A[i,j] += n
            A[i+1,j+b] += n
    return A


def mirror(C):
    bars, f = C
    return Counter({(-i-1,-j-b,b):m for (i,j,b),m in bars.items()}), -f


def tensor(C, D):
    A,u = C
    B,v = D
    out = Counter()
    for (i,j,a),n in A.items():
        out[i,j+v,a] += n
        for (k,l,b),m in B.items():
            out[i+k,j+l,min(a,b)] += n*m
            out[i+k+1,j+l+max(a,b),min(a,b)] += n*m
    for (k,l,b),m in B.items():
        out[k,l+u,b] += m
    return out, u+v


def residual(A):
    # Each key is (i, j) or (i, j, length). Capacity matching at step 1.
    B = A.copy()
    for p in sorted(A):
        q = (p[0]+1,) + p[1:]
        count = min(B[p],B[q])
        B[p] -= count
        B[q] -= count
    return sum(B.values())


def unrestricted(C):
    rows = Counter()
    for (i,j,b), m in C[0].items():
        rows[j,b] += (-1)**(i%2)*m
    return sum(map(abs,rows.values()))


def hull(A):
    pts = sorted(set(A))
    if len(pts)<3:
        return pts
    def side(pts):
        result = []
        for x,y in pts:
            while len(result)>1:
                a,b = result[-2]
                c,d = result[-1]
                if (c-a)*(y-b) > (d-b)*(x-a):
                    break
                result.pop()
            result.append((x,y))
        return result[:-1]
    return side(pts) + side(pts[::-1])


def vertex_distance(A,v):
    # For cap matchings. At a hull vertex all j-preserving substitutions
    # move in one direction. A minimal odd move uses at most 2J+1 letters.
    delta = {(x-v[0],y-v[1]) for x,y in A}
    J = max(y for x,y in A)-min(y for x,y in A)
    assert (0,0) in delta
    reach = {(0,0)}
    for _ in range(2*J+1):
        reach = {(x+u,y+v) for x,y in reach for u,v in delta}
    return min((abs(x) for x,y in reach if y==0 and x%2), default=float('inf'))


def critical_cap(C):
    """Theorem 7 for formal normal forms. Infinity means failure at all caps."""
    double = tensor(C,mirror(C))
    bound = 1
    for t in {0} | {b for i,j,b in C[0]}:
        if list(euler(endpoints(C,t)).values()) != [1]:
            return float('inf')
        A = endpoints(double,t)
        assert A == mul(endpoints(C,t),endpoints(mirror(C),t))
        if sum(A.values()) == 1:
            continue
        for v in hull(A):
            bound = max(bound,vertex_distance(A,v))
    return bound


unit = (Counter(),0)
C = Counter((i,0,1) for i in (0,1,4,7,10,11)),0
assert critical_cap(C) == 1
L = tensor(C,mirror(C))
p = unit
for n in range(1,6):
    p = tensor(p,L)
    cnt = (sum(p[0].values()),residual(p[0]),residual(endpoints(p)))
    assert cnt == ((13**(2*n)-1)//2,8 if n==1 else 0,17 if n==1 else 1)
    print("Double power",n,"total bars, unmatched bars, unmatched indices",cnt)
for odd in (3,5,7):
    example = Counter({(0,0,1):1,(odd,0,1):1}),0
    assert critical_cap(example)==odd
    p = unit
    L = tensor(example,mirror(example))
    for n in range(1,6):
        p = tensor(p,L)
        assert residual(p[0])==sum(p[0].values())
print("Trapped full cutoffs at caps below 3, 5 and 7 verified.")

block = [(-1,0,1),(6,3,1),(2,0,3),(3,1,3)]
assert critical_cap((Counter(block),0))==float('inf')
for h in range(1,34,2):
    q,delta = divmod((h-1)//2,2)
    copies,extra = divmod(q,2)
    bars = Counter(block*copies)
    if extra:
        bars.update([(0,0,3),(1,2,1)])
    if delta:
        bars.update([(0,2*extra,2)])
    C = bars,2*(extra+delta)
    R = 2*q+1
    assert euler(endpoints(C))=={0:1}
    p = unit
    for n in range(1,9):
        p = tensor(p,C)
        assert sum(p[0].values()) == (h**n-1)//2
        assert unrestricted(p)==R**n-1+delta*n*R**(n-1)
print("Theorem 1 equality on all 136 parity-refined examples.")

sites = {(a,b,c):(a+b+3*c,a+2*c) for a,b,c in product(range(2),repeat=3)}
for key,(x,y) in sites.items():
    for coord,jump in enumerate(((1,1),(1,0),(3,2))):
        if key[coord] == 0:
            target = key[:coord]+(1,)+key[coord+1:]
            u,v = sites[target]
            assert (u-x,v-y)==jump
for copies in (1,2,7):
    C = Counter({(x,y,1):copies for (a,b,c),(x,y) in sites.items() if not a}),0
    assert critical_cap(C)==1
    p = unit
    for n in range(1,7):
        p = tensor(p,C)
        assert residual(p[0])==0 and sum(p[0].values())==((1+8*copies)**n-1)//2
print("Three commuting directions and 18 adjacent-pair checks passed.")


base17 = Counter({(-2+b+3*c,-2+3*c,1):2 for b,c in product(range(2),repeat=2)})
for m in (0,1,4):
    addition = Counter({(x,y,1):m for (a,b,c),(x,y) in sites.items() if not a})
    C = base17 + addition,0
    assert critical_cap(C)==1 and euler(endpoints(C)) == {0:1}
    p = unit
    for n in range(1,7):
        p = tensor(p,C)
        assert residual(p[0])==0 and sum(p[0].values())==((17+8*m)**n-1)//2
print("Rank-17 formal input plus contractible copies: 18 adjacent-pair checks passed.")
