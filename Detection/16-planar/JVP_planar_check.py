#!/usr/bin/env python3
"""Check cut spaces, ranks of filtered mod-2 differentials, and determinant tests.
Python 3.10+, standard library. Run with assertions enabled.
The resolution and exterior helpers are adapted from JVP_radius_check.py.
"""
from collections import Counter, defaultdict
from math import comb, isqrt

def indices(bits):
    while bits:
        bit = bits & -bits
        yield bit.bit_length() - 1
        bits ^= bit


def braid_data(word, strands):
    pos, path, x = [[] for a in word], [], 1
    for h in range(strands):
        for i, a in enumerate(word):
            j = abs(a)
            if x in (j, j+1):
                pos[i].append(len(path))
                path.append((i, (x == j) == (a > 0)))
                x = 2*j+1-x
        if x == 1:
            break
    if h != strands-1 or len(path) != 2*len(word):
        raise ValueError("not a knot")
    A = [sum(1 << j for j, (c, d) in enumerate(pos)
             if (a < c < b) != (a < d < b)) for a, b in pos]
    return A, path


def quotient(A, b):
    """H_b^* is the quotient by rows of A+diag b. Use free columns."""
    n = len(A)
    rows = [row ^ (b & (1 << i)) for i, row in enumerate(A)]
    r, pivots = 0, {}
    for i in range(n):
        p = next((j for j in range(r, n) if (rows[j] >> i) & 1), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for j in range(n):
            if j != r and (rows[j] >> i) & 1:
                rows[j] ^= rows[r]
        pivots[i] = r
        r += 1
    free = tuple(i for i in range(n) if i not in pivots)
    images = []
    for i in range(n):
        x = (1 << i) ^ (rows[pivots[i]] if i in pivots else 0)
        images.append(sum(((x >> j) & 1) << h for h, j in enumerate(free)))
    return free, tuple(images)


def exterior_columns(source, target, edge):
    """Images of wedge monomials. A split also multiplies by [e_edge]."""
    basis, images = source[0], target[1]
    split = len(target[0]) - len(basis)
    assert split in (-1, 1)
    assert bool(images[edge]) == (split == 1)
    out = [{1 << j for j in indices(images[edge])} if split == 1 else {0}]
    for i in basis:
        new = []
        for terms in out:
            result = set()
            for z in terms:
                for j in indices(images[i] & ~z):
                    v = z | (1 << j)
                    if v in result:
                        result.remove(v)
                    else:
                        result.add(v)
            new.append(result)
        out.extend(new)
    return out



def reduce_bits(rows):
    piv = {}
    for row in rows:
        x = row
        while x:
            h = x.bit_length()-1
            if h not in piv:
                piv[h] = x
                break
            x ^= piv[h]
    return piv


def projection(V, edges):
    """Return P projecting onto cycles along cuts by eliminating a tagged basis."""
    n = len(edges)
    B = [sum(1 << j for j, e in enumerate(edges) if e.count(v) == 1) for v in range(1, V)]
    assert len(reduce_bits(B)) == V-1
    piv = {}
    for v in B:
        x, cut = v, v
        while x.bit_length() in piv:
            r, s = piv[x.bit_length()]
            x, cut = x ^ r, cut ^ s
        assert x
        piv[x.bit_length()] = (x, cut)
    base = dict(piv)
    for i in range(n):
        if i+1 in base:
            continue
        z = 1 << i
        for j, (row, _) in sorted(base.items()):
            if (z & row).bit_count() % 2:
                z ^= 1 << (j-1)
        assert all((b & z).bit_count() % 2 == 0 for b in B)
        x, cut = z, 0
        while x and x.bit_length() in piv:
            r, s = piv[x.bit_length()]
            x, cut = x ^ r, cut ^ s
        assert x, "nonzero bicycle"
        piv[x.bit_length()] = (x, cut)
    P = []
    for j in range(n):
        x, z = 1 << j, 1 << j
        while x:
            a, b = piv[x.bit_length()]
            x, z = x ^ a, z ^ b
        assert all((z & row).bit_count() % 2 == 0 for row in B)
        P.append(z)
    d = sum(p & (1 << j) for j, p in enumerate(P))
    A = [p ^ (d & 1 << j) for j, p in enumerate(P)]
    assert all(A[j] >> i & 1 for i in range(n) for j in indices(A[i]))
    return A, d

def filtered(A, neg, d, normalized=False):
    """Reduce the boundary matrix in filtration order, recording pivot lengths.
    Here t=|T|, so the differential lowers t. A pivot of length k is a d_k pair.
    """
    n = len(A)
    full = (1 << n)-1
    M = neg ^ d
    wr = n - 2*neg.bit_count()
    spaces = [quotient(A, b) for b in range(1 << n)]
    r = len(spaces[d][0])
    order = sorted(range(1 << n), key=lambda b: (((b ^ d) & M).bit_count(),
                                                  -(b ^ neg).bit_count()))
    offsets, labels = {}, []
    euler = Counter()
    for b in order:
        offsets[b] = len(labels)
        k, a = len(spaces[b][0]), (b ^ neg).bit_count()
        S = b ^ d
        t, i = (S & M).bit_count(), (S & ~M).bit_count()
        assert (3*wr-n+2*a+2*k) % 4 == 0
        for x in range(1 << k):
            j = (3*wr-n+2*a+2*k)//4-x.bit_count()
            labels.append((t, j, S & M, i, a))
            euler[j] += (-1)**((k+n) % 2)
    pivots, paired, ranks = {}, set(), Counter()
    images = []
    for b in order:
        cols = [set() for _ in range(1 << len(spaces[b][0]))]
        for e in indices(full ^ b ^ neg):
            c = b ^ (1 << e)
            for col, vals in zip(cols, exterior_columns(spaces[b], spaces[c], e)):
                col.update(offsets[c]+v for v in vals)
        for col in cols:
            u = len(images)
            t, j, T, i, a = labels[u]
            assert all(labels[v][1] == j and labels[v][4] == a+1 for v in col)
            twice = set()
            for v in col:
                twice ^= images[v]
            assert not twice
            images.append(col.copy())
            while col:
                v = max(col)
                if v in pivots:
                    col ^= pivots[v]
                else:
                    pivots[v] = col
                    assert v not in paired and u not in paired
                    paired.update((v, u))
                    k = t - labels[v][0]
                    assert k >= 0
                    if k == 0:
                        assert labels[v][2] == T
                    if normalized:
                        assert k <= 1
                    ranks[k, j] += 1
                    break
    H = Counter(labels[u][1] for u in range(len(labels)) if u not in paired)
    V = {j: c for j, c in sorted(euler.items()) if c}
    return V, H, ranks, len(labels), r


def wheel(k, normalize=False):
    edges = [(0,i) for i in range(1,k+1)]
    edges += [(i,i%k+1) for i in range(1,k+1)]
    M = ((1 << k)-1) << k
    if normalize:
        M ^= (1 << (2*k-1)) | (1 << (2*k))
        edges += [(k,k+1), (k+1,1), (k+1,1)]
    return k+1+normalize, edges, M

def minors(V, edges, M):
    n = len(edges)
    b = [((1 << u) ^ (1 << v)) >> 1 for u,v in edges]
    r = V-1
    full = (1 << n)-1
    def rk(S):
        return len(reduce_bits(b[i] for i in indices(S)))
    assert rk(M) == M.bit_count() and rk(full ^ M) == r
    A,d = projection(V, edges)
    w = n-2*(M ^ d).bit_count()
    j0 = (3*w-n+2*M.bit_count()-2*r)//4
    F = defaultdict(Counter)
    trees = 0
    for S in range(1 << n):
        T = S & M
        a = rk(S)
        u, v = r-a, S.bit_count()-a
        trees += (u == v == 0)
        assert len(quotient(A, d ^ S)[0]) == u+v
        assert len(reduce_bits(A[e] & ~S for e in indices(S))) == a+rk(full ^ S)-r
        for ell in range(u+v+1):
            F[j0+a-T.bit_count()+ell][T] += (-1)**((ell+v)%2)*comb(u+v,ell)
    assert all(min(C.values()) >= 0 for C in F.values())
    assert sum(sum(C.values()) for C in F.values()) == trees
    return {j: +C for j,C in sorted(F.items()) if +C}


def act(matrix, vec):
    dest = set()
    for j in vec:
        dest ^= matrix[j]
    return dest


def cancel(pivots, col, label):
    x, y = set(col), set(label)
    while x and max(x) in pivots:
        v, w = pivots[max(x)]
        x ^= v
        y ^= w
    return x, y


def install(pivots, col, label):
    x, y = cancel(pivots, col, label)
    if x:
        pivots[max(x)] = x, y
    else:
        return y


def induced(A, neg, d):
    """Compute d_1 in a basis homogeneous for (T, i, exterior cut and cycle degrees)."""
    n = len(A)
    size = 1 << n
    spaces = [quotient(A, b) for b in range(size)]
    r = len(spaces[d][0])
    M = neg ^ d
    j0 = (3*(n-2*neg.bit_count())-n+2*M.bit_count()-2*r)//4
    offsets, labels = [], []
    for state, (free, _) in enumerate(spaces):
        offsets.append(len(labels))
        S = state ^ d
        T, i = S & M, (S & ~M).bit_count()
        cyc = sum(1 << k for k, e in enumerate(free) if S & (1 << e))
        assert len(free)-2*cyc.bit_count() == r-S.bit_count()
        for x in range(1 << len(free)):
            a, b = (x & ~cyc).bit_count(), (cyc & ~x).bit_count()
            labels.append((T, i, a, b))
    plus = [set() for _ in labels]
    minus = [set() for _ in labels]
    for state in range(size):
        for e in indices((size-1) ^ state ^ neg):
            dest = state ^ (1 << e)
            diff = minus if M & (1 << e) else plus
            for z, terms in enumerate(exterior_columns(spaces[state], spaces[dest], e)):
                diff[offsets[state]+z].update(offsets[dest]+x for x in terms)
    # First compute bases of positive cycles and boundaries separately.
    piv, span, gens, basis = {}, {}, [], []
    for u, col in enumerate(plus):
        install(span, col, ())
        cyc = install(piv, col, {u})
        if cyc:
            gens.append(cyc)
    assert len(piv) == len(span)
    del piv
    # Extend the boundary basis to a cycle basis, tagging each representative.
    for z in gens:
        if install(span, z, {len(basis)}) is None:
            basis.append(z)
    types = []
    for z in basis:
        assert len({labels[u] for u in z}) == 1
        T, i, a, b = labels[next(iter(z))]
        assert i+a-b == r-T.bit_count()
        types.append((T, i+j0, a, b))
    D = []
    for u, z in enumerate(basis):
        rest, col = cancel(span, act(minus,z), ())
        assert not rest
        T, j, a, b = types[u]
        for v in col:
            U, k, c, f = types[v]
            assert k == j and (T ^ U).bit_count() == 1 and U < T
            assert (c-a,f-b) in ((1,0),(0,-1))
        D.append(col)
    assert all(not act(D,col) for col in D)
    return types, D


def support_matching(types, D, j):
    """Maximum matching even with just the nonzero entries of the actual d_1."""
    nbrs = defaultdict(set)
    for u,col in enumerate(D):
        if types[u][1] != j:
            continue
        for v in col:
            a, b = (u,v) if types[u][0].bit_count()%2 else (v,u)
            nbrs[a].add(b)
    mates = {}
    def grow(c, tried):
        for row in sorted(nbrs[c]):
            if row in tried:
                continue
            tried.add(row)
            if row not in mates or grow(mates[row],tried):
                mates[row] = c
                return True
        return False
    return sum(grow(c,set()) for c in nbrs)


def capacitated(types, D, j):
    """Maximum parity pairing subject to every individual homogeneous block rank."""
    src, sink = 'source', 'sink'
    graph = defaultdict(Counter)
    blocks = defaultdict(list)
    for u, (T,k,a,b) in enumerate(types):
        if k != j:
            continue
        if T.bit_count()%2:
            graph[src][types[u]] += 1
        else:
            graph[types[u]][sink] += 1
        terms = Counter()
        for v in D[u]:
            terms[types[v]] += 1 << v
        for h, col in terms.items():
            blocks[types[u],h].append(col)
    for (x,y), cols in blocks.items():
        if not x[0].bit_count()%2:
            x,y = y,x
        graph[x][y] += len(reduce_bits(cols))
    ans = 0
    while True:
        prev = {src: None}
        queue = [src]
        for v in queue:
            for u,c in graph[v].items():
                if c and u not in prev:
                    prev[u] = v
                    queue.append(u)
        if sink not in prev:
            return ans
        u = sink
        while u != src:
            v = prev[u]
            graph[v][u] -= 1
            graph[u][v] += 1
            u = v
        ans += 1



def nul(A, b):
    piv = {}
    for i, row in enumerate(A):
        v = row ^ (b & 1 << i)
        while v:
            x = v & -v
            if x not in piv:
                piv[x] = v
                break
            v ^= piv[x]
    return len(A)-len(piv)


def determinants(A, mask):
    n = len(A)
    d = [0]*(1 << n)
    for b in range(1 << n):
        if nul(A, b):
            continue
        wr = n-2*mask.bit_count()
        exponent = 3*wr - (n-2*(b ^ mask).bit_count())
        assert exponent % 4 == 0
        d[b] = (-1)**((n+exponent//4) % 2)
    # Switching coordinates F multiplies this summand by (-1)^|F minus b|.
    for i in range(n):
        for b in range(1 << n):
            if b & (1 << i):
                continue
            c = b ^ (1 << i)
            d[b], d[c] = d[b]+d[c], d[c]-d[b]
    return d


def check_squares(A, mask):
    d = determinants(A, mask)
    n = len(A)
    bad = []
    for i in range(n):
        for j in range(i):
            a, b = 1 << i, 1 << j
            v = d[a]*d[b]-d[0]*d[a ^ b]
            if (mask >> i ^ mask >> j) & 1:
                v = -v
            if v < 0 or v % 4 or isqrt(v//4)**2 != v//4:
                bad.append((j, i, d[b], d[a], d[a ^ b], v))
    print(n, 'coordinates, determinant', d[0], 'bad pairs', len(bad), bad[:1])
    return bad



def det(rows):
    if not rows:
        return 1
    a = [list(row) for row in rows]
    n = len(a)
    sign = last = 1
    for k in range(n-1):
        h = next((j for j in range(k,n) if a[j][k]), None)
        if h is None:
            return 0
        if h != k:
            a[k],a[h] = a[h],a[k]
            sign *= -1
        for i in range(k+1,n):
            for j in range(k+1,n):
                v = a[k][k]*a[i][j]-a[i][k]*a[k][j]
                assert v % last == 0
                a[i][j] = v//last
        last = a[k][k]
    return sign*a[-1][-1]


def check_lift(V, edges, M, counts):
    n = len(edges)
    B = [[int(u==k)-int(v==k) for k in range(1,V)] for u,v in edges]
    sig = [1-2*(M >> i & 1) for i in range(n)]
    L = [[sum(s*b[i]*b[j] for s,b in zip(sig,B)) for j in range(V-1)]
         for i in range(V-1)]
    den = det(L)
    assert abs(den) == 1
    E = [[(-1)**(i+j)*det([row[:i]+row[i+1:] for row in L[:j]+L[j+1:]])//den
          for j in range(V-1)] for i in range(V-1)]
    Q = [[sig[j]*sum(x*E[h][l]*y for h,x in enumerate(u) for l,y in enumerate(v))
          for j,v in enumerate(B)] for u in B]
    A,d = projection(V,edges)
    for i in range(n):
        for j in range(n):
            assert sum(Q[i][k]*Q[k][j] for k in range(n)) == Q[i][j]
            assert Q[i][j]%2 == ((A[i] ^ ((1 << i) & ~d)) >> j & 1)
    neg = list(indices(M))
    R = [[int(i==j)-2*Q[i][j] for j in neg] for i in neg]
    tau = sum(sum(c.values()) for c in counts.values())
    assert abs(det(R)) == tau
    for x in (-2,-1,0,1,2,3):
        num = den*det([[int(i==j)+(x-1)*Q[i][j] for j in neg] for i in neg])
        assert num == sum(c*(-x)**T.bit_count() for C in counts.values() for T,c in C.items())
    print('signed determinant',den,'tree count',tau,'negative block of I-2Q',R)


def wheel_test():
    w = (1,2)*5
    A0,_ = braid_data(w,3)
    expected = {4:1,6:1,10:-1}
    kh = {4:1,6:1,7:2,9:2,10:1}
    A,d = projection(*wheel(5)[:2])
    order = [a for i in range(5) for a in (i,5+i)]
    assert A0 == [sum(1 << j for j,y in enumerate(order) if (A[x] >> y) & 1)
                  for x in order]
    assert d == wheel(5)[2]
    assert filtered(A,0,d)[:2] == (expected,kh)
    assert filtered(A0,0,0)[:2] == (expected,kh)
    V,E,M = wheel(5,True)
    A,d = projection(V,E)
    assert d == 992 and (M ^ d).bit_count() == 2
    assert not check_squares(A, M ^ d)
    jones, H, ranks, total, r = filtered(A,M ^ d,d,True)
    types,D = induced(A,M ^ d,d)
    counts = minors(V,E,M)
    assert (jones,H) == (expected,kh)
    assert len(types) == 495 and total == 53871
    assert sum(v for (k,j),v in ranks.items() if k == 1) == 244
    check_lift(V,E,M,counts)
    print('degree   dim    Euler   match   flow    rank   homology')
    for j,C in counts.items():
        assert C == Counter(T for T,k,_,_ in types if k == j)
        b = sum(C.values())
        chi = sum((-1)**T.bit_count()*v for T,v in C.items())
        assert abs(chi) == abs(jones.get(j,0))
        rank = len(reduce_bits(sum(1 << v for v in D[u])
                               for u,t in enumerate(types) if t[1] == j))
        assert rank == ranks[1,j] and b-2*rank == H[j]
        m = support_matching(types,D,j)
        f = capacitated(types,D,j)
        assert m == f == (b-abs(chi))//2
        print(*(f'{x:7}' for x in [j,b,jones.get(j,0),m,f,rank,H[j]]))


def braid_tests():
    for k in range(1,6):
        n = 2*k+1
        full = (1 << n)-1
        A = [full ^ (1 << i) for i in range(n)]
        neg = (1 << k)-1
        for d in [0,full]:
            s = (neg ^ d).bit_count()
            V,H,ranks,total,r = filtered(A,neg,d)
            assert V == H == {0:1}
            assert total == 3**n//2+2
            assert sum(v for (l,j),v in ranks.items() if l == s) > 0
            assert max(l for (l,j),v in ranks.items() if v) == s
            print('two-braid',n,'negative Tait edges',s,'last differential',s)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    wheel_test()
    A = (10456,8916,9306,8533,175,7952,1295,4115,616,14626,2148,13857,2720,2575)
    bad = check_squares(A,701)
    assert len(bad) == 69 and bad[0] == (0,1,-15,-3,13,-32)
    braid_tests()
    print('All checks passed.')
