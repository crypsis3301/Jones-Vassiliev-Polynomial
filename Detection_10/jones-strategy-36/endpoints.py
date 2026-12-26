"""Reduced Khovanov endpoint test, using the Knot Atlas PD for 10_132.

Compute exact ranks over Q and F2 in the outer gradings, and the graded
Euler characteristic everywhere. Work in the marked subcomplex (X label on
arc 1) with quantum normalization +1. Only Python's standard library is used.
"""
from collections import Counter, defaultdict
from fractions import Fraction

PD = [(4,2,5,1),(8,4,9,3),(5,12,6,13),(15,18,16,19),(9,16,10,17),
      (17,10,18,11),(13,20,14,1),(19,14,20,15),(11,6,12,7),(2,8,3,7)]
N = len(PD)
NEG = sum((b+1-d)%(2*N) == 0 for a,b,c,d in PD)
assert NEG == 7

def circles(s):
    # Bit sets of arc labels in each circle.
    sets = [1 << i for i in range(2*N)]
    for i, row in enumerate(PD):
        h = s >> i & 1
        for k in (0,2):
            a,b = (row[(h+k+j)%4]-1 for j in (0,1))
            ca,cb = sets[a], sets[b]
            sets = [ca | cb if v in (ca,cb) else v for v in sets]
    return tuple(dict.fromkeys(sets))

C = [circles(s) for s in range(1 << N)]
basis = defaultdict(dict)
euler = Counter()
for s,cc in enumerate(C):
    r = s.bit_count()
    assert cc[0]&1
    for mask in range(1 << (len(cc)-1)):
        # u is the union of the circles labelled 1. Other circles carry X.
        u = sum(c for h,c in enumerate(cc[1:]) if mask >> h & 1)
        j = r + N - 3*NEG + 1 - len(cc) + 2*mask.bit_count()
        group = basis[r,j]
        group[s,u] = len(group)
        euler[j] += (-1)**(r+NEG)

def edge(s,t,u):
    old,new = C[s],C[t]
    if len(old) > len(new):
        a,b = [c for c in old if c not in new]
        if u&a and u&b:           # 1 times 1
            yield u
        elif u&(a|b):             # 1 times X
            yield u & ~(a|b)
    else:
        a,b = [c for c in new if c not in old]
        if u&a:                   # coproduct of 1
            yield u & ~a
            yield u & ~b
        else:                     # coproduct of X
            yield u

def differential(r,j):
    columns = []
    for s,u in basis[r,j]:
        col = {}
        for k in range(N):
            if s>>k & 1:
                continue
            t = s | 1<<k
            sign = (-1)**((s & ((1<<k)-1)).bit_count())
            for v in edge(s,t,u):
                col[basis[r+1,j][t,v]] = sign
        columns.append(col)
    return columns

def rank(cols, binary):
    pivots = {}
    for col in cols:
        c = {i:1 if binary else Fraction(v) for i,v in col.items()}
        while c:
            p = max(c)
            if p not in pivots:
                pivots[p] = c
                break
            other = pivots[p]
            ratio = 1 if binary else c[p]/other[p]
            for i,v in other.items():
                x = c.get(i,0)-v*ratio
                if binary:
                    x %= 2
                if x:
                    c[i] = x
                else:
                    c.pop(i,None)
    return len(pivots)

def audit(j):
    d = [differential(r,j) for r in range(N+1)]
    for first,second in zip(d,d[1:]):
        for col in first:
            terms = Counter()
            for i,x in col.items():
                for k,y in second[i].items():
                    terms[k] += x*y
            assert not any(terms.values())
    result = []
    for binary in (False,True):
        ranks = [0]+[rank(cols,binary) for cols in d]
        betti = [len(cols)-ranks[r]-ranks[r+1] for r,cols in enumerate(d)]
        assert min(betti) >= 0
        result.append({i-NEG:m for i,m in enumerate(betti) if m})
    return result

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    v = {j:e for j,e in sorted(euler.items()) if e}
    print("Jones in V(q^2):",v)
    assert v == {-14:-1,-12:1,-10:-1,-8:1,-4:1}
    for j in sorted(euler):
        if -12 < j < -2:
            continue
        q,binary = audit(j)
        print("j",j,"Q",q,"F2",binary)
        if j == -14:
            assert q == binary == {-7:1}
        if j == -2:
            assert q == binary == {-1:1,0:1}
        if j == -12:
            assert q and binary
        if j < -14 or j > -2:
            assert not q and not binary
