#!/usr/bin/env python3
"""Quadratic JVP data, mod-2 reduced Khovanov ranks and isolated vertices.
Run with Python 3.10+ and assertions enabled. No dependencies.
Crossings are indexed from 0, braid generators from 1.
"""
from collections import defaultdict
from math import comb
from sys import argv
from itertools import combinations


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


def sign_mask(word):
    return sum(1 << i for i, x in enumerate(word) if x < 0)


def changes(A, neg):
    rows = [(1-2*(neg >> i & 1))*(row.bit_count()-2*(row & neg).bit_count())
            for i, row in enumerate(A)]
    assert all(v % 2 == 0 for v in rows)
    return tuple(3*v//2 for v in rows)


def recover(f, n):
    """Query u2 only on masks of weight <= 2. Return A and a signing."""
    A, B = [0]*n, [[0]*n for _ in range(n)]
    singles = [f(1 << i) for i in range(n)]
    for i in range(n):
        for j in range(i):
            diff = f(0)-singles[i]-singles[j]+f((1 << i) | (1 << j))
            assert diff in (-3, 0, 3)
            if diff:
                A[i] |= 1 << j
                A[j] |= 1 << i
                B[i][j] = B[j][i] = -diff//3
    signs = [0]*n
    for i in range(n):
        if signs[i]:
            continue
        signs[i] = 1
        stack = [i]
        while stack:
            j = stack.pop()
            for k in indices(A[j]):
                value = signs[j]*B[j][k]
                if not signs[k]:
                    signs[k] = value
                    stack.append(k)
                assert signs[k] == value
    return A, sign_mask(signs)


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


def rank_mod2(columns):
    leading = {}
    for col in columns:
        x = set(col)
        while x:
            h = max(x)
            if h not in leading:
                leading[h] = x
                break
            x ^= leading[h]
    return len(leading)


def homology(A, neg):
    """Return (chain dimension, rank d, homology dimension), checking d^2."""
    n = len(A)
    spaces = [quotient(A, b) for b in range(1 << n)]
    offsets = [0]
    for free, _ in spaces:
        offsets.append(offsets[-1] + (1 << len(free)))
    total = offsets[-1]
    assert total <= 3**n
    columns = [[] for _ in range(total)]
    for b, space in enumerate(spaces):
        for i in indices(((1 << n) - 1) ^ b ^ neg):
            c = b ^ (1 << i)
            for j, image in enumerate(exterior_columns(space, spaces[c], i)):
                columns[offsets[b]+j].extend(offsets[c]+v for v in image)
    for col in columns:
        twice = set()
        for j in col:
            twice.symmetric_difference_update(columns[j])
        assert not twice
    rank = rank_mod2(columns)
    return total, rank, total-2*rank


def jones(n, neg, dims):
    """Jones exponent dictionary from extra circle counts."""
    V = defaultdict(int)
    wr = n-2*neg.bit_count()
    for b, d in enumerate(dims):
        a = n-2*(b ^ neg).bit_count() - 3*wr
        for j in range(d+1):
            k = a + 4*j-2*d
            assert k % 4 == 0
            V[-k//4] += (-1)**((n+d) % 2)*comb(d, j)
    return {k: v for k, v in V.items() if v}


def direct_circles(word, strands, b):
    """Independent smoothing by union-find on braid levels."""
    parent = list(range(strands*len(word)))
    def find(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    def join(i, j):
        parent[find(i)] = find(j)
    for i, x in enumerate(word):
        u, v = i*strands, ((i+1) % len(word))*strands
        j = abs(x)-1
        for z in range(strands):
            if z not in (j, j+1) or not b >> i & 1:
                join(u+z, v+z)
        if b >> i & 1:
            join(u+j, u+j+1)
            join(v+j, v+j+1)
    return len({find(i) for i in range(len(parent))})


def u2(V):
    assert sum(V.values()) == 1 and sum(i*a for i, a in V.items()) == 0
    return sum(i*i*a for i, a in V.items())//2


def check_pair():
    words = [(1,1,-2,-1,-3,-2,-1,-3,2,1,2,3,3),
             (1,1,2,-1,-3,2,-1,-3,-2,1,-2,3,3)]
    n = 13
    A, _ = braid_data(words[0], 4)
    assert all(A) and tuple(map(abs, words[0])) == tuple(map(abs, words[1]))
    seen = 1
    for _ in range(n):
        for j in indices(seen):
            seen |= A[j]
    assert seen == (1 << n)-1
    dims = [direct_circles(words[0], 4, b)-1 for b in range(1 << n)]
    assert dims == [len(quotient(A, b)[0]) for b in range(1 << n)]
    for k, w in enumerate(words):
        neg = sign_mask(w)
        cache = {}
        def query(mask):
            assert mask.bit_count() <= 2
            if mask not in cache:
                cache[mask] = u2(jones(n, neg ^ mask, dims))
            return cache[mask]
        G, recovered = recover(query, n)
        assert (G, recovered) == (A, neg) and len(cache) == 92
        assert query(0) == 0
        assert tuple(query(1 << i) for i in range(n)) == changes(A, neg) == (
            0, 0, -3, 3, -6, 0, -3, -3, 0, 0, 0, 0, 0)
        V = jones(n, neg, dims)
        assert sum((-1)**(i % 2)*c for i, c in V.items()) == [1, 17][k]
        if k == 0:
            assert V == {0: 1}
        ranks = homology(G, recovered)
        assert ranks == [(67155, 33577, 1), (67155, 33553, 49)][k]
        print("Pair", k, "Jones", sorted(V.items()), "ranks", ranks)


def check_small():
    count = 0
    for shadow, strands in [((1,1,1), 2), ((1,2)*2, 3),
                            ((1,1,1,2,2,2), 3), ((2,1,2,1,1,2), 3)]:
        n = len(shadow)
        G, _ = braid_data(shadow, strands)
        dims = [direct_circles(shadow, strands, b)-1 for b in range(1 << n)]
        assert dims == [len(quotient(G, b)[0]) for b in range(1 << n)]
        polys = [jones(n, neg, dims) for neg in range(1 << n)]
        f = list(map(u2, polys))
        for x, V in enumerate(polys):
            A, y = recover(lambda z: f[x ^ z], n)
            assert A == G
            h = homology(A, y)[2]
            assert h == homology(G, x)[2]
            assert (h == 1) == (V == {0: 1}) == (polys[y] == {0: 1})
            count += 1
    print("Small diagrams checked:", count)


def check_clique(k):
    P, Q = 2*k+3, 2*k+2
    w = (1,)*P+(2,1,1,2)+(-1,)*Q+(-2,)*3
    A, visits = braid_data(w, 3)
    assert changes(A, sign_mask(w)) == tuple(3*x for x in
        [1]*P+[-k-2,k+1,k+1,-k-1]+[-2]*Q+[-1]*3)
    clique = (1 << P)-1 | (((1 << Q)-1) << (P+4))
    assert all((A[i] & clique) == (clique ^ (1 << i)) for i in indices(clique))
    radii = []
    for path in (visits, visits[::-1]):
        first = {}
        for i, over in path:
            first.setdefault(i, over)
        switches = sum(1 << i for i, over in first.items() if not over)
        for i, _ in path:
            radii.append(switches.bit_count())
            assert (switches & clique).bit_count() >= 2*k
            switches ^= 1 << i
    assert (min(radii), max(radii)) == (2*k+4, 2*k+8)


def all_values(A, dims):
    """Tensor product of the two-by-two bracket updates for all signatures."""
    n = len(A)
    data = [{4*j-2*d: (-1)**d*comb(d, j) for j in range(d+1)}
            for d in dims]

    def add(a, b):
        out = defaultdict(int)
        for i, c in a.items():
            out[i+1] += c
        for i, c in b.items():
            out[i-1] += c
        return {i: c for i, c in out.items() if c}

    for i in range(n):
        for b in range(1 << n):
            if not (b >> i & 1):
                c = b ^ (1 << i)
                x, y = data[b], data[c]
                data[b], data[c] = add(x, y), add(y, x)
    for mask, R in enumerate(data):
        wr = n-2*mask.bit_count()
        assert all((3*wr-j) % 4 == 0 for j in R)
        data[mask] = {(3*wr-j)//4: (-1)**n*c for j, c in R.items()}
    return data


def run_shell(A, spaces, tests, triples):
    """Precompute the directed blocks, then reduce by homological level."""
    n = len(A)
    sizes = [1 << len(sp[0]) for sp in spaces]
    blocks = []
    for b, source in enumerate(spaces):
        row = []
        for i in range(n):
            target = spaces[b ^ (1 << i)]
            row.append(tuple(sum(1 << j for j in v)
                             for v in exterior_columns(source, target, i)))
        blocks.append(row)
    def compose(first, second):
        result = []
        for x in first:
            y = 0
            for i in indices(x):
                y ^= second[i]
            result.append(y)
        return result
    # Check the two ways around a face for every starting corner.
    count = 0
    for b, row in enumerate(blocks):
        for i, j in combinations(range(n), 2):
            assert compose(row[i], blocks[b ^ (1 << i)][j]) == compose(
                row[j], blocks[b ^ (1 << j)][i])
            count += 1
    print(count, "oriented squares checked")
    residuals = {}
    for mask in sorted(tests | triples):
        levels = [[] for _ in range(n+1)]
        offsets, widths = {}, [0]*(n+1)
        for b, size in enumerate(sizes):
            h = (b ^ mask).bit_count()
            levels[h].append(b)
            offsets[b] = widths[h]
            widths[h] += size
        rank = 0
        for level in levels:
            table = {}
            for b in level:
                pieces = [(blocks[b][i], offsets[b ^ (1 << i)])
                          for i in indices(((1 << n)-1) ^ b ^ mask)]
                for j in range(sizes[b]):
                    col = 0
                    for m, shift in pieces:
                        col |= m[j] << shift
                    while col:
                        h = col.bit_length()
                        if h not in table:
                            table[h] = col
                            break
                        col ^= table[h]
            rank += len(table)
        h = sum(sizes)-2*rank
        if mask in tests:
            assert h == 1
        if mask in triples and h != 1:
            residuals[mask] = h
    print("Rank exceptions at distance 3 from mask 1589:", residuals)
    assert residuals == {701: 17}
    print(len(tests), "units modulo mirror checked at distance <= 2")


def binary_example(shell):
    """The abstract graph is not a classical shadow."""
    n, x, full = 14, 701, 16383
    A = (10456,8916,9306,8533,175,7952,1295,4115,616,14626,2148,13857,2720,2575)
    P = [a ^ ((1 << i) & 4079) for i, a in enumerate(A)]
    cols = [1,2,4,8,16,32,64,63,86,104,89,100,19,3]
    W = [sum(((v >> j) & 1) << i for i, v in enumerate(cols)) for j in range(7)]

    def lin(v, rows):
        out = 0
        for j in indices(v):
            out ^= rows[j]
        return out

    seen = 1
    for i in range(n):
        assert not A[i] >> i & 1
        assert all((A[i] >> j & 1) == (A[j] >> i & 1) for j in range(n))
        assert lin(P[i], P) == P[i] == lin(P[i] & 127, W)
        for j in indices(seen):
            seen |= A[j]
    assert seen == full and all(lin(w, P) == w for w in W)
    assert [cols[j] & 104 for j in (3,5,7,6,10,11,9)] == [8,32,40,64,72,96,104]
    spaces = [quotient(A, b) for b in range(1 << n)]
    V = all_values(A, [len(free) for free, images in spaces])
    units = {m for m, poly in enumerate(V) if poly == {0: 1}}
    assert x in units and len(units) == 644
    assert all(x ^ (1 << i) not in units for i in range(n))
    f = [u2(poly) for poly in V]
    for m in range(1 << n):
        assert changes(A, m) == tuple(f[m ^ (1 << i)] - f[m] for i in range(n))
    # Boolean Moebius transform. All face differences are sums of these
    # anchored coefficients with supports containing the face directions.
    for i in range(n):
        for b in range(1 << n):
            if b >> i & 1:
                c = defaultdict(int, V[b])
                for j, a in V[b ^ (1 << i)].items():
                    c[j] -= a
                V[b] = {j: a for j, a in c.items() if a}
    for b, R in enumerate(V):
        assert all(sum(a*j**i for j, a in R.items()) == 0 for i in range(b.bit_count()))
    ranks = homology(A, x)
    assert ranks == (89217, 44600, 17)
    print("Nonclassical graph:", ranks, "unit count", len(units))
    path = [1331,1335,1847,1845,1589,1573,1637,5733,5701,5829,4805,4813,4812,13004,15052]
    assert path[0] ^ path[-1] == full and set(path) <= units
    assert all((a ^ b).bit_count() == 1 for a, b in zip(path, path[1:]))
    anchors = set(path) | {full ^ v for v in path}
    def distance(u):
        return min((v ^ u).bit_count() for v in anchors)
    assert distance(x) == 3
    tests = {min(m, full ^ m) for m in units if distance(m) <= 2}
    assert len(tests) == 121
    if shell:
        triples = {m for m in units if (m ^ 1589).bit_count() == 3}
        assert len(triples) == 33
        run_shell(A, spaces, tests, triples)



if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_small()
    check_pair()
    for k in range(101):
        check_clique(k)
    print("Isolated vertices: all basings for 0 <= k <= 100 verified.")

    binary_example("--shell" in argv)
