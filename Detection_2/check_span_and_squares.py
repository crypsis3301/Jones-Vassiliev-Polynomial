"""python3 -I -B run/05-check.py, standard library. Finite tests only."""
from collections import Counter
from itertools import combinations, product
from math import comb


def rank_mod(rows, p):
    basis = {}
    for a in rows:
        a = [v % p for v in a]
        while any(a):
            j = next(j for j, x in enumerate(a) if x)
            if j not in basis:
                basis[j] = [x*pow(a[j], -1, p) % p for x in a]
                break
            a = [(x-a[j]*y) % p for x,y in zip(a,basis[j])]
    return len(basis)


def prism(n):
    return [(i, i+n) for i in range(n)] + [
        (b+i, b+(i+1)%n) for b in [0,n] for i in range(n)]


def cubic(edges):
    # All rotation choices, including abstract surfaces. Keep a single face.
    n = 2*len(edges)//3
    darts = [[] for _ in range(n)]
    for j, (a,b) in enumerate(edges):
        darts[a].append(2*j)
        darts[b].append(2*j+1)
    assert all(len(v) == 3 for v in darts)
    g = (len(edges)-n+1)//2
    counts = Counter()
    for signs in product([1,-1], repeat=n):
        sigma = {d:v[(i+e)%3] for e,v in zip(signs,darts)
                 for i,d in enumerate(v)}
        pos = {}
        d = 0
        while d not in pos:
            pos[d] = len(pos)
            d = sigma[d^1]
        if len(pos) != len(sigma):
            continue
        assert sum(pos[d] >= pos[sigma[d]] for d in pos) == len(edges)+1
        chord = [sorted((pos[2*i],pos[2*i+1])) for i in range(len(edges))]
        A = [[int((a<c<b) != (a<d<b)) for c,d in chord] for a,b in chord]
        assert rank_mod(A,2) == 2*g
        trials = 0
        for v in darts:
            star = [d//2 for d in v]
            assert all(sum(row[i] for i in star)%2 == 0 for row in A)
            if sum(pos[d] >= pos[sigma[d]] for d in v) == 2:
                assert sum(A[i][j] for i in star for j in star) == 6
                trials += 1
        assert trials == 2*g
        r = rank_mod(A, 1000003)
        assert r > 2*g
        counts[r] += 1
    assert counts
    print("genus",g,"edges",len(edges),"rank frequencies",dict(counts))


def weights(x):
    states = [{0:1}]
    for a in x:
        def selected(f):
            z = Counter(f)
            z.subtract({i+a:y for i,y in f.items()})
            return {i:v for i,v in z.items() if v}
        states = [{i+a:v for i,v in f.items()} for f in states]+[selected(f) for f in states]
    return states


def bouquet(p, m):
    # Exact Jones numerator over (1+t)^(2R) using rank states.
    vertices = [4]+[2,4,-2]*p if not m else [3*m]+[m,3*m,-m]*p
    y = []
    edges = []
    for i in range(p):
        a,b,c = 3*i+1,3*i+2,3*i+3
        edges += [(0,a),(a,b),(b,c),(c,0)]
        y += ([-2,2,-2,2] if m and i >= p//2 else [2,-2,2,-2])
    B = [[int(i in edge) for i in range(len(vertices))] for edge in edges]
    R = rank_mod(B,2)
    assert R == 3*p
    f = Counter()
    g = Counter()
    cols = weights(y)
    for s,row in enumerate(weights(vertices)):
        res = Counter()
        for j,col in enumerate(cols):
            r = rank_mod(([v for i,v in enumerate(line) if s>>i&1]
                          for k,line in enumerate(B) if j>>k&1),2)
            h = 2*(R-r)
            for v,mult in col.items():
                for q in range(h+1):
                    res[v+r+q] += mult*comb(h,q)
        for a,v in row.items():
            for b,u in res.items():
                f[a+b] += v*u
                if a==0:
                    g[b] += v*u
    V = {}
    for i in range(max(f),min(f)+2*R-1,-1):
        if f[i]:
            val = V[i-2*R] = f[i]
            for k in range(2*R+1):
                f[i-k] -= val*comb(2*R,k)
    assert not any(f.values()) and len(V)>1
    assert sum((-1)**(a%2)*b for a,b in V.items()) == 1
    assert [sum(a**k*b for a,b in V.items()) for k in range(5)] == [1,0,0,0,0]
    if m:
        for q in range(2*R+1):
            g[q] -= comb(2*R,q)
        assert [sum(a**k*b for a,b in g.items()) for k in range(3)] == [0,0,3*p*2**(2*R-1)]
    print("squares",p,"scale",m,"Jones range",min(V),max(V))


if __name__ == "__main__":
    cubic([(0,1)]*3)
    cubic(prism(3))
    cubic([(a,b) for a in range(3) for b in range(3,6)])
    cubic(prism(5))
    cubic(prism(7))
    bouquet(1,0)
    bouquet(2,0)
    bouquet(2,24)
