"""Check the strategy note on unshifted reduced F2 cubes of 3-braids."""
from collections import Counter, defaultdict


def circles(m, word):
    # Indices label the three strands immediately above each crossing,
    # with the last crossing joined to the top by braid closure.
    n = 6 * m
    p = list(range(n))

    def root(x):
        while p[x] != x:
            x = p[x]
        return x

    def link(x, y):
        p[root(x)] = root(y % n)

    for t in range(2 * m):
        a = 3 * t
        if word >> t & 1:
            h = a + t % 2
            link(h, h + 1)
            link(h + 3 if h + 3 < n else h + 3 - n, h + 4)
            v = a + 2 * (1 - t % 2)
            link(v, v + 3)
        else:
            for v in range(a, a + 3):
                link(v, v + 3)
    masks = defaultdict(int)
    for v in range(n):
        masks[root(v)] |= 1 << v
    return tuple(sorted(masks.values(), key=lambda x: not (x & 1)))


def check(m):
    states = [circles(m, s) for s in range(1 << (2 * m))]
    rows = []
    degrees = []
    dims = Counter()
    for s, cs in enumerate(states):
        row = defaultdict(list)
        i = s.bit_count()
        for x in range(1 << (len(cs) - 1)):
            # Bit 1 labels an unmarked circle by 1. The mark carries X.
            j = i + 2 * x.bit_count() - len(cs) + 1
            label = sum(c for h, c in enumerate(cs[1:]) if x >> h & 1)
            row[j].append((label, len(degrees)))
            dims[i, j] += 1
            degrees.append((i, j))
        rows.append(row)
    d = [[] for _ in degrees]
    for s, cs in enumerate(states):
        for t in range(2 * m):
            u = s | (1 << t)
            if u == s:
                continue
            assert abs(len(cs) - len(states[u])) == 1
            fixed = sum(set(cs) & set(states[u]))
            # For m and Delta each same-degree extension of the unchanged
            # labels occurs with coefficient one.
            for j, ls in rows[s].items():
                for x, a in ls:
                    for y, b in rows[u].get(j, []):
                        if not (x ^ y) & fixed:
                            d[a].append(b)
    pivots = {}
    h = dims.copy()
    for a, col in enumerate(d):
        z = set()
        for b in col:
            z.symmetric_difference_update(d[b])
        assert not z
        w = set(col)
        while w:
            b = max(w)
            if b not in pivots:
                pivots[b] = w
                h[degrees[a]] -= 1
                h[degrees[b]] -= 1
                break
            w ^= pivots[b]
    assert min(h.values()) >= 0
    euler = Counter()
    for (i, j), b in h.items():
        euler[j] += (-1)**i * b
    expected = Counter({-2: 1, 2: 1})
    expected[2*m] += 2 if m % 3 == 0 else -1
    assert euler == expected
    if m == 5:
        assert {(i, j): b for (i, j), b in h.items() if j >= 8 and b} == {
            (5, 8): 1, (6, 8): 1, (7, 10): 1}
    print('m =', m, 'generators =', len(d), 'homology =', sorted((+h).items()))


def check_amplification(k):
    m, b = 24*k + 1, 30*k + 1
    for j in range(-k, k + 1):
        if j % 2:
            continue
        used = set()
        for a in range(3*k, 4*k):
            options = set()
            for r in ((2,) if j % 6 == 0 else (-2, 0)):
                if (r - 2 - j) % 6 == 0:
                    ap = a - 2*k + (r - 2 - j) // 6
                    x, y = 6*a + r, 6*ap + 2
                else:
                    assert (j - 2 + r) % 6 == 0
                    ap = a + 2*k + (j - 2 + r) // 6
                    x, y = 6*ap + 2, 6*a + r
                assert 1 <= ap < 7*k and 3*ap + 2 <= min(m, b)
                assert 2*m + x - 2*b - y == j
                options.add((x, y))
            assert not used & options
            used |= options
    poly = Counter()
    mod = Counter()
    for u, f in ((2*m-2, 1), (2*m+2, 1), (4*m, -1)):
        for v, g in ((2*b-2, 1), (2*b+2, 1), (4*b, -1)):
            poly[u - v] += f*g
            mod[(u - v) % (12*k)] += f*g
    assert min(abs(t) for t in poly) > k
    assert len(poly) == 8 and sum(map(abs, poly.values())) == 9
    assert mod == Counter({0: 1})


if __name__ == '__main__':
    for m in range(1, 6):
        check(m)
    for k in range(1, 61):
        check_amplification(k)
    print('60 simultaneous interval checks passed')
