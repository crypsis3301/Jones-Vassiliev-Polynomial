#!/usr/bin/env python3
"""Mirror-double identities over F2 and the formal fan obstruction.
Standard library, Python 3.10 or later. Run with assertions enabled.
The fan modification is a formal change of maps, not a knot construction.
"""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb
from random import Random


def dims(K, cutoff=0):
    """K=(degree of free generator, [(cohomological p, Jones j, length)])."""
    j0, bars = K
    out = Counter({(0, j0): 1})
    for p, j, c in bars:
        if c > cutoff:
            out[p, j] += 1
            out[p+1, j+c] += 1
    return out


def euler(K, cutoff=0):
    pol = Counter()
    for (p, j), mult in dims(K, cutoff).items():
        pol[j] += (-1)**(p % 2)*mult
    return {j: a for j, a in pol.items() if a}


def norm2(P):
    return sum(m*m for m in P.values())


def dual(K):
    f, bars = K
    return -f, [(-p-1, -j-c, c) for p, j, c in bars]


def tensor(K, L):
    f, left = K
    g, right = L
    bars = [(p, j+g, c) for p, j, c in left]
    bars += [(p, j+f, c) for p, j, c in right]
    for (p, i, c), (q, j, d) in product(left, right):
        bars += [(p+q, i+j, min(c,d)), (p+q+1, i+j+max(c,d), min(c,d))]
    return f+g, bars


def autocorrelation(P):
    ans = Counter()
    for ((p, j), x), ((q, k), y) in product(P.items(), repeat=2):
        ans[p-q, j-k] += x*y
    return ans


def test(K):
    D = tensor(K, dual(K))
    targets = Counter((c, p+1) for p, j, c in D[1] if j+c == 0)
    n = max([0]+[c for p, j, c in K[1]])
    N = Counter()
    for c in range(n+1):
        U = dims(K,c)
        W = dims(D,c)
        assert W == autocorrelation(U)
        assert norm2(U) == W[0,0] and norm2(euler(K,c)) == euler(D,c).get(0,0)
        if c:
            assert old_B-norm2(U) == 2*targets[c,0]
            assert targets[c,0] >= sum(length == c for p,j,length in K[1])
            for (a,p), count in targets.items():
                if a == c:
                    N[c,p%2] += count
            assert old_norm-norm2(euler(K,c)) == 2*(N[c,0]-N[c,1])
        old_B, old_norm = norm2(U), norm2(euler(K,c))
    assert 1+2*sum(v for (c,p),v in targets.items() if not p) == norm2(dims(K))
    return N


def torus(k):
    """T(3,3k+1) by taking X=0 in Schuetz, Thm 5.3(2)."""
    return 3*k, ([(4*i+2,3*k+3*i+2,1) for i in range(k)] +
                 [(4*i,3*k+3*i,2) for i in range(1,k+1)])


def check_torus(k):
    K = torus(k)
    assert euler(K) == {3*k:1, 3*k+2:1, 6*k+2:-1}
    assert [norm2(euler(K,c)) for c in range(3)] == [3, 2*k+1, 1]
    central = {p:v for (p,j),v in dims(tensor(K,dual(K))).items() if j == 0}
    assert central == {-1:2*k-1,0:4*k+1,1:2*k-1}
    N = test(K)
    assert (N[1,0],N[1,1],N[2,0],N[2,1]) == (k,2*k-1,k,0)
    for L in range(1,3*k+1):
        if 3*k % L == 0:
            folded = Counter()
            for j,x in euler(K).items():
                folded[j%L] += x
            assert folded == Counter({0:1})


def rank(cols):
    pivots = {}
    for x in cols:
        while x:
            key = x.bit_length()
            if key not in pivots:
                pivots[key] = x
                break
            x ^= pivots[key]
    return len(pivots)


def subsets(E, size):
    return combinations(E,size)


def fan(s,L):
    """Test the actual cut relations on all low-degree contracted minors."""
    n = s*(L-1)
    edges = [(a-1,a) for a in range(1,n+1)]+[(0,i*(L-1)) for i in range(1,s+1)]
    spokes = tuple(range(n,n+s))
    # z_e is the list of fundamental cycles using e.
    z = [tuple(i for i in range(s) if a < (i+1)*(L-1)) for a in range(n)]
    z += [(i,) for i in range(s)]
    for t in range(s+1):
        for T in subsets(spokes,t):
            E = tuple(e for e in range(len(edges)) if e not in T)
            for i in range(t,L-1):
                d = i-t
                sets = list(subsets(E,d))
                ids = {S:k for k,S in enumerate(sets)}
                mon = {S:k for k,S in enumerate(combinations_with_replacement(range(s),d))}
                imgs = []
                for S in sets:
                    out = 0
                    for a in product(*(z[e] for e in S)):
                        out ^= 1 << mon[tuple(sorted(a))]
                    imgs.append(out)
                assert rank(imgs) == len(mon) == comb(s+d-1,d)
                rel = []
                if d:
                    for U in subsets(E,d-1):
                        # A cut vanishing on T and U is constant on their components.
                        parent = list(range(n+1))
                        def root(k):
                            while parent[k] != k:
                                k = parent[k]
                            return k
                        for e in T+U:
                            v,w = map(root,edges[e])
                            assert v != w
                            parent[w] = v
                        for h in range(n+1):
                            if h == root(h) and h != root(0):
                                bits = val = 0
                                for e,(v,w) in enumerate(edges):
                                    if (root(v)==h) != (root(w)==h):
                                        idx = ids[tuple(sorted(U+(e,)))]
                                        bits ^= 1 << idx
                                        val ^= imgs[idx]
                                assert val == 0
                                rel.append(bits)
                assert rank(rel)+len(mon) == len(sets)
                if t:
                    # Removing a negative duplicate brings its positive edge
                    # back as a factor in the squarefree monomial.
                    assert all(z[e] == (e-n,) for e in T)
    print('Cut relations on all low-degree minors verified:',s,L)


def strand(s,i,fake):
    """Degree i strand. T stores the singleton factors in the exterior power."""
    vertices = {}
    for t in range(min(s,i)+1):
        for T in subsets(range(s),t):
            for m in combinations_with_replacement(range(s),i-t):
                vertices[T,m] = len(vertices)
    cols = []
    for T,m in vertices:
        col = 0
        for e in T:
            U = tuple(v for v in T if v != e)
            if fake and T == (s-1,) and m == (s-1,)*(i-1):
                for a in range(s-1):
                    col ^= 1 << vertices[(),(a,)*i]
            else:
                col ^= 1 << vertices[U,tuple(sorted(m+(e,)))]
        cols.append(col)
    for x in cols:
        y = 0
        while x:
            y ^= cols[x.bit_length()-1]
            x ^= 1 << (x.bit_length()-1)
        assert y == 0
    if fake:
        star = [cols[vertices[(a,), (a,)*(i-1)]] for a in range(s)]
        assert rank(star) == s-1
        for j in range(s):
            assert rank(star[:j]+star[j+1:]) == s-1
    out = Counter(i-len(T) for T,m in vertices)
    for t in range(1,min(s,i)+1):
        rk = rank(cols[v] for (T,m),v in vertices.items() if len(T)==t)
        out[i-t] -= rk
        out[i-t+1] -= rk
    return +out


def modified(s,L):
    assert L >= 4 and L%2 == 0 and s>=2
    K = (0,[(i-1+k,i,1) for i in range(1,L-1,2) for k in range(2)])
    for i in range(1,L-1):
        assert strand(s,i,False) == {}
        assert strand(s,i,True) == Counter({p:mult for (p,j),mult in dims(K).items() if j==i})
    assert euler(K,0) == euler(K,1) == {0:1}
    N = test(K)
    assert norm2(dims(K)) == 2*L-3 and N[1,0] == N[1,1] == L-2
    print('Formal change only, s =',s,'L =',L,'central rank =',2*L-3)


def span_table(vectors):
    """Reverse map from each element to a chosen expression in generators."""
    tab = {0:0}
    for i,v in enumerate(vectors):
        if v not in tab:
            tab.update({x^v:m | (1<<i) for x,m in tab.items()})
    return tab


def small_fan_cube():
    """All 1024 states, using the cut and cycle spaces directly."""
    edges = [(a-1,a) for a in range(1,7)] + [(0,3),(0,6)]*2
    n = len(edges)
    M = 3 << 8
    code = [sum(1 << i for i,(x,y) in enumerate(edges)
                if ((b>>x)^(b>>y))&1) for b in range(0,128,2)]
    cycles = [b for b in range(1<<n)
              if all((b&x).bit_count()%2 == 0 for x in code)]
    assert set(code).intersection(cycles) == {0}

    def basis(S):
        out = []
        for v in [x for x in code if not (x&S)]+[x for x in cycles if not (x&~S)]:
            if rank(out+[v]) > len(out):
                out.append(v)
        return out

    H = [basis(S) for S in range(1<<n)]
    labels, start = [], []
    for S,B in enumerate(H):
        start.append(len(labels))
        height = (S^M).bit_count()
        # The two negative writhe crossings are from the R2 pairs.
        shift = 3*(n-4)-n+2*height+2*len(B)
        assert shift % 4 == 0
        labels.extend((height-2,shift//4-j.bit_count()) for j in range(1<<len(B)))
    assert len(labels)==7413
    cols = [set() for _ in labels]
    for S,B in enumerate(H):
        for e in range(n):
            if (S^M) & (1<<e):
                continue
            T = S ^ (1<<e)
            split = len(H[T]) > len(B)
            small, large = (B,H[T]) if split else (H[T],B)
            assert len(large) == len(small)+1
            tab = span_table(large)
            restriction = [sum(1<<i for i,v in enumerate(small) if tab[v] & (1<<j))
                           for j in range(len(large))]
            if split:
                lifts = span_table(restriction)
                images = [lifts[1<<i] for i in range(len(small))]
                xi = sum(1<<j for j,v in enumerate(large) if v & (1<<e))
                assert xi
                wedges = [{1<<i for i in range(len(large)) if xi & (1<<i)}]
            else:
                images = restriction
                wedges = [{0}]
            for img in images:
                new = []
                for col in wedges:
                    v = set()
                    for w in col:
                        for i in range(len(H[T])):
                            bit = 1<<i
                            if img & bit and not w & bit:
                                v ^= {w|bit}
                    new.append(v)
                wedges += new
            for j,col in enumerate(wedges):
                cols[start[S]+j].update(start[T]+w for w in col)
    for j,col in enumerate(cols):
        p,q = labels[j]
        twice = set()
        for v in col:
            assert labels[v]==(p+1,q)
            twice ^= cols[v]
        assert not twice
    rem = Counter(labels)
    for p,q in list(rem):
        d = rank(sum(1<<v for v in col) for k,col in enumerate(cols) if labels[k]==(p,q))
        rem[p,q] -= d
        rem[p+1,q] -= d
    assert rem==Counter({(0,0):1})
    print('Full fan cube: 7413 generators, one surviving class at (0,0)')



def traces():
    """Direct supertraces on the formal, rank-nine unit, without a cycle formula."""
    K = (0,[(i-1+k,i,1) for i in (1,3) for k in (0,1)])
    W = tuple(dims(K).elements())
    assert len(W) == 9 and euler(K) == {0:1}
    # Seven distinct basis vectors give a nonzero sum mod two.
    assert len(set(permutations(W[:7]))) == 5040
    for n in (2,3,4):
        weights = (2,1,-1,4)[:n]
        for pi in permutations(range(n)):
            inversions = [(i,j) for i in range(n) for j in range(i+1,n) if pi[i]>pi[j]]
            tr = Counter()
            for w in product(W,repeat=n):
                if any(w[i]!=w[pi[i]] for i in range(n)):
                    continue
                eps = sum(p for p,j in w)+sum(w[i][0]*w[j][0] for i,j in inversions)
                tr[sum(a*j for a,(p,j) in zip(weights,w))] += (-1)**(eps%2)
            assert tr == Counter({0:1})
    print('Formal trace probes through four factors and the seven-factor orbit passed')



def main():
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    rng = Random(2703)
    for _ in range(120):
        K = (rng.randrange(-2,3), [(rng.randrange(-4,5),rng.randrange(-3,4),rng.randrange(1,6))
                                  for _ in range(rng.randrange(1,12))])
        test(K)
    print('120 formal normal forms, including repeated bidegrees, passed')
    for k in range(1,25):
        check_torus(k)
    print('T(3,3k+1), k = 1 through 24, passed')
    for s,L in [(2,4),(2,6),(3,4),(3,6),(4,4)]:
        fan(s,L)
        modified(s,L)
    modified(4,10)
    small_fan_cube()
    traces()
    print('All checks passed')


if __name__ == '__main__':
    main()
