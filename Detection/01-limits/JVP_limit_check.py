#!/usr/bin/env python3
"""Exact finite checks for knot shadows and three-braids. Python 3.10+, standard library.

Run python3 JVP_limit_check.py with assertions enabled. All assignments of
crossing signs are tested on the knot shadows listed in main(). Counts refer
to input words and diagrams, without identifying symmetries.
The four-block test also checks every exponent in [-8,8]. No knot tables.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb


def pair(edges, x, y):
    assert x not in edges and y not in edges
    edges[x], edges[y] = y, x


# Ports at crossing i are 4i+0,1,2,3 clockwise starting at the top left.
def braid(strands, word):
    """External wires of a braid closure, with generator indices starting at 0."""
    wire = {}
    for j in range(strands):
        track = [4*i + j-a for i, a in enumerate(word) if a <= j <= a+1]
        if not track:
            return None
        for x, y in zip(track[-1:] + track[:-1], track):
            pair(wire, x ^ 3, y)
    return wire


def pretzel(lengths):
    """Vertical boxes. Neighboring top ends and neighboring bottom ends join."""
    wire, ends = {}, []
    i = 0
    for length in lengths:
        a = i
        for _ in range(length-1):
            pair(wire, i+3, i+4)
            pair(wire, i+2, i+5)
            i += 4
        ends.append((a, a+1, i+2, i+3))
        i += 4
    for u, v in zip(ends[-1:] + ends[:-1], ends):
        pair(wire, u[1], v[0])
        pair(wire, u[2], v[3])
    return wire


def orient(wire):
    """Return a Gauss word and the mask of antiparallel sites, or skip links."""
    word, incoming = [], set()
    x = 0
    while x not in incoming:
        incoming.add(x)
        word.append(x // 4)
        x = wire[x ^ 2]
    if 2*len(word) != len(wire):
        return None
    reverse = sum(1 << i for i in range(len(wire)//4)
                  if (4*i in incoming) != (4*i+1 in incoming))
    return word, reverse


def components(n, edges):
    par = list(range(n))

    def root(i):
        while par[i] != i:
            i = par[i]
        return i

    for x, y in edges:
        par[root(x)] = root(y)
    return [root(i) for i in range(n)]


def smoothed(wire, cups):
    """A 1-bit means the cup-cap smoothing. A 0-bit means vertical strands."""
    edges = [(x, y) for x, y in wire.items() if x < y]
    for i in range(len(wire)//4):
        change = 1 if cups >> i & 1 else 3
        edges.extend([(4*i, 4*i+change), (4*i+2, 4*i+(2 ^ change))])
    return components(len(wire), edges)


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask -= b


def sign(n):
    return -1 if n % 2 else 1


def bracket(n, loops, reverse, negatives):
    """Direct all-state normalized bracket in A. Convert t=A^(-4) at the end."""
    w = n - 2*negatives.bit_count()
    braid_negative = negatives ^ reverse
    out = Counter()
    for cups, count in enumerate(loops):
        e = n - 2*(cups ^ braid_negative).bit_count() - 3*w
        d = count - 1
        for j in range(d+1):
            a = e + 4*j - 2*d
            assert a % 4 == 0
            out[-a//4] += sign(w+d)*comb(d, j)
    return {k: v for k, v in out.items() if v}


def q_power(k):
    # q=t+2+t^(-1)=t^(-1)(1+t)^2
    return {j-k: comb(2*k, j) for j in range(2*k+1)}


def series_classes(n, edges, cyclic):
    """Delete bridges and join incident edges through degree-two vertices."""
    inc = defaultdict(list)
    for i in bits(cyclic):
        a, b = edges[i]
        inc[a].append(i)
        inc[b].append(i)
    classes = components(n, [vs for vs in inc.values() if len(vs) == 2])
    groups = defaultdict(int)
    for i in bits(cyclic):
        groups[classes[i]] |= 1 << i
    return list(groups.values())


def seifert_expansion(n, edges, loops, reverse):
    """Compute every F_R by Boolean inversion, verifying the graph bounds."""
    v = loops[reverse]
    b = n-v+1
    assert b >= 0 and b % 2 == 0
    vertices = set(x for edge in edges for x in edge)
    rename = {x: i for i, x in enumerate(sorted(vertices))}
    assert v == len(vertices)
    edges = [(rename[x], rename[y]) for x, y in edges]
    mu, h = [], []
    for u in range(1 << n):
        comp = components(v, [edges[i] for i in bits(u)])
        mu.append(u.bit_count() - v + len(set(comp)))
        twice = u.bit_count() + loops[u ^ reverse] - v
        assert twice % 2 == 0 and 0 <= twice//2 <= mu[u] <= b
        h.append(twice//2)
    assert mu[-1] == b
    full = (1 << n)-1
    cyclic = sum(1 << i for i in range(n) if mu[full ^ (1 << i)] < b)
    groups = series_classes(n, edges, cyclic)
    assert len(groups) <= max(0, 3*b-3)
    polynomials = [Counter({k: 1}) for k in h]
    for i in range(n):
        for r in range(1 << n):
            if r >> i & 1:
                polynomials[r].subtract(polynomials[r ^ (1 << i)])
    terms = []
    for r, poly in enumerate(polynomials):
        bridge = any(mu[r ^ (1 << i)] == mu[r] for i in bits(r))
        if not bridge:
            assert r & ~cyclic == 0
            assert all((r & group) in (0, group) for group in groups)
        coeff = {k: a for k, a in poly.items() if a}
        if not coeff:
            continue
        assert not bridge and max(coeff) <= mu[r]
        laurent = Counter()
        for k, a in coeff.items():
            for j, c in q_power(k).items():
                laurent[j] += a * c * sign(r.bit_count())
        terms.append((r, mu[r], {k: a for k, a in laurent.items() if a}))
    assert terms[0] == (0, 0, {0: 1})
    assert len(terms) <= 2**len(groups)
    return b//2, groups, terms


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            j = row.bit_length()-1
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
    return len(pivots)


def interlace_classes(word, g, edges, paths, terms):
    """Test equality of interlacement row space and Seifert cycle space."""
    n = len(word)//2
    rows = []
    for i in range(n):
        a, b = [k for k, x in enumerate(word) if x == i]
        row = 0
        for e in word[a+1:b]:
            row ^= 1 << e
        rows.append(row)
        odd = set()
        for e in bits(row):
            for v in edges[e]:
                odd.symmetric_difference_update([v])
        assert not odd
    assert rank(rows) == 2*g
    partition = defaultdict(int)
    for i, row in enumerate(rows):
        if row:
            partition[row] |= 1 << i
    blocks = list(partition.values())
    assert all(any(p & block == p for block in blocks) for p in paths)
    assert len(blocks) <= max(0, 6*g-3)
    reps = list(partition)
    for choice in range(1 << len(blocks)):
        assert choice.bit_count() <= 3*rank([reps[i] for i in bits(choice)])
    for r, mu, coeff in terms:
        assert all((r & block) in (0, block) for block in blocks)
    return blocks


def check(wire, known=None):
    if not wire or not (orientation := orient(wire)):
        return Counter()
    word, reverse = orientation
    n = len(word)//2
    base = smoothed(wire, reverse)
    edges = [(base[4*i], base[4*i+2]) for i in range(n)]
    loops = [len(set(smoothed(wire, cups))) for cups in range(1 << n)]
    g, groups, terms = seifert_expansion(n, edges, loops, reverse)
    groups = interlace_classes(word, g, edges, groups, terms)
    qg = q_power(g)
    values, jets = {}, []
    counts = Counter(shadows=1, resolutions=1 << n,
                     nonsingleton_classes=sum(group.bit_count() > 1 for group in groups))
    for neg in range(1 << n):
        def signed(mask):
            return mask.bit_count() - 2*(mask & neg).bit_count()

        V = bracket(n, loops, reverse, neg)
        if known is not None and neg == 0:
            assert V == known
        assert sum(V.values()) == 1 and sum(k*a for k, a in V.items()) == 0
        jets.append(sum(k*(k-1)//2*a for k, a in V.items()))
        key = tuple(map(signed, groups))
        assert values.setdefault(key, V) == V
        direct, graph = Counter(), Counter()
        for i, a in V.items():
            for j, b in qg.items():
                direct[i+j] += a*b
        balanced = False
        for r, mu, contribution in terms:
            shift = signed(r)
            if r and abs(shift) <= mu:
                balanced = True
            for j, b in contribution.items():
                graph[shift+j] += b
        assert graph == direct
        if g and not balanced:
            counts['excluded_by_balance'] += 1
            assert V != {0: 1}
        if V == {0: 1}:
            assert g == 0 or balanced
            counts['unit'] += 1
    for i, j in combinations(range(n), 2):
        a, b = [k for k, x in enumerate(word) if x == i]
        target = -3 if word[a+1:b].count(j) == 1 else 0
        x, y = 1 << i, 1 << j
        for m in range(1 << n):
            if m & (x | y) == 0:
                assert jets[m] - jets[m+x] - jets[m+y] + jets[m+x+y] == target
    return counts


def plus(*terms):
    result = Counter()
    for term in terms:
        result.update(term)
    return {k: a for k, a in result.items() if a}


def mul(x, y):
    result = Counter()
    for i, a in x.items():
        for j, b in y.items():
            result[i+j] += a*b
    return {k: a for k, a in result.items() if a}


def mat(X, Y):
    return tuple(plus(mul(X[i], Y[j]), mul(X[i+1], Y[j+2]))
                 for i in (0, 2) for j in (0, 1))


def four_blocks(limit=8):
    """Multiply Laurent Burau matrices independently of the factored jet formulas."""
    one, t, negt, invt = {0: 1}, {1: 1}, {1: -1}, {-1: 1}
    identity = (one, {}, {}, one)

    def powers(gen, inv):
        out = {0: identity}
        for i in range(1, limit+1):
            out[i] = mat(out[i-1], gen)
            out[-i] = mat(out[1-i], inv)
        assert mat(gen, inv) == identity
        return out

    A = powers((negt, one, {}, one), ({-1: -1}, invt, {}, one))
    B = powers((one, {}, t, negt), (one, {}, one, {-1: -1}))
    pairs = {(m, a): mat(x, y) for m, x in A.items() for a, y in B.items()}
    count = Counter()
    for (m, a), first in pairs.items():
        for (n, b), second in pairs.items():
            odd = all(k % 2 for k in (m, a, n, b))
            mixed = (m+n) % 2 and (a+b) % 2
            if not (odd or mixed):
                continue
            count['knots'] += 1
            w = m+a+n+b
            trace = plus(*(mul(first[i], second[j])
                           for i, j in enumerate([0, 2, 1, 3])))
            V = mul({w//2: 1}, plus(t, invt, trace))
            assert sum(V.values()) == 1 and sum(k*v for k, v in V.items()) == 0
            D2, D3, D4 = (sum(k**r*v for k, v in V.items()) for r in range(2, 5))
            assert 8*(D3-3*w*D2) == 6*w*(w*w-4)
            if (m, a, n, b) == (5, -3, -2, 2):
                assert (D2, D3, D4) == (0, 0, 288)
                word = [0]*5 + [1]*3 + [0]*2 + [1]*2
                wire = braid(3, word)
                loops = [len(set(smoothed(wire, mask))) for mask in range(1 << 12)]
                assert bracket(12, loops, 0, 31 << 5) == V
            if D2 or D3:
                assert V != one
                continue
            count['through_3'] += 1
            e = -1 if w < 0 else 1
            W = abs(w)
            assert W in (0, 2)
            s = e*(m+n)
            if odd:
                u = ((m-n)//2)**2
                v = ((a-b)//2)**2
                if W == 0:
                    assert 2*(u+v) == s*s+4
                    F = (s*s-4*s-4*u+4)*(s*s+4*s-4*u+4)
                else:
                    assert 2*(u+v) == s*s-2*s+2
                    F = (s*s-4*s-4*u+4)*(s*s-12*s-4*u+12)
                assert D4*256 == 24*F
            else:
                x = e*(n if m % 2 else m)
                y = e*(b if a % 2 else a)
                if W == 0:
                    assert x*y == 1-s*s
                    F = (s*s-1)*((s-x)**2-1)*(2*s*s+s*x+2*x*x-2)
                else:
                    z = s-1
                    assert x*y == -z*z
                    F = z*z*(z-x)*((z-x)*(2*z*z+z*x+2*x*x)+3*x*(z+x))
                assert D4*16*x*x == 24*F
            assert (D4 == 0) == (V == one)
            if D4:
                continue
            count['through_4'] += 1
            if 0 in (m, a, n, b):
                assert abs(m+n) == abs(a+b) == 1
            else:
                assert any(h in (m, n) and h in (a, b) and abs(w-h) == 1
                           for h in (-1, 1))
    return count


def main():
    assert __debug__
    assert check(braid(2, (0,)*3), {1: 1, 3: 1, 4: -1})['shadows'] == 1
    braids, pretzels = Counter(), Counter()
    for strands, lengths in [(2, (1, 3, 5, 7)), (3, (2, 4, 6)), (4, (3, 5, 7))]:
        for n in lengths:
            for word in product(range(strands-1), repeat=n):
                braids.update(check(braid(strands, word)))
    for lengths in [(1, 1, 1), (1, 3, 3), (3, 3, 3), (2, 3, 3), (1, 2, 1, 3)]:
        count = check(pretzel(lengths))
        assert count['shadows'] == 1
        pretzels.update(count)
    print('Braid words', dict(braids))
    print('Pretzel diagrams', dict(pretzels))
    print('Four-block three-braid words', dict(four_blocks()))
    print('All checks passed.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable verification assertions.')
    main()
