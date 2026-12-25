"""Four-point gluing tests over F2. Run with python3 -IB geometric_check.py."""
from collections import Counter
from functools import lru_cache
from importlib.util import spec_from_file_location, module_from_spec
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


path = Path(__file__).resolve().parents[1] / 'jones-moment-04' / 'check_cuts.py'
spec = spec_from_file_location('cut', path)
cut = module_from_spec(spec)
spec.loader.exec_module(cut)
cut.p = 2
cut.scale = (1, 1)
cut.cases = set()


def cube(n, edges, pins):
    data = {s: cut.smoothing(s, edges, pins) for s in cut.bits(n)}
    grad, d = {}, {}
    for s, (circles, arcs, states) in data.items():
        for x in states:
            parity = None
            if len(arcs) == 2:
                # The dict of colors is in cyclic order.
                k, l = list(pins)[:2]
                parity = int(not any(k in a and l in a for a in arcs))
            q = sum(s)+sum(1-2*x[1][min(a)] for a in circles)
            grad[x] = (sum(s), q, parity)
        for j, bit in enumerate(s):
            if not bit:
                t = s[:j]+(1,)+s[j+1:]
                if states and data[t][2]:
                    for (y, x, power), coeff in cut.saddle(data[s], data[t], j):
                        assert coeff == 1
                        d[y, x] = power
    assert all(grad[y][:2] == (grad[x][0]+1, grad[x][1]+p)
               for (y, x), p in d.items())
    return grad, d


def cancel(grad, diff, cutoff=10**6):
    """Cancel homogeneous pairs with u-power strictly below cutoff."""
    g, d = dict(grad), dict(diff)
    bars = []
    while d:
        y, x = min(d, key=d.get)
        p = d[y, x]
        if p >= cutoff:
            break
        if p:
            bars.append((p, g[x], g[y]))
        if g[x][2] is not None:
            assert (g[x][2] ^ g[y][2]) == p % 2
        del g[x], g[y]
        col = [(i, h) for (i, j), h in d.items() if j == x and i in g]
        row = [(j, h) for (i, j), h in d.items() if i == y and j in g]
        d = {(i, j): h for (i, j), h in d.items() if i in g and j in g}
        for i, a in col:
            for j, b in row:
                h = a+b-p
                if (i, j) in d:
                    assert d.pop((i, j)) == h
                else:
                    d[i, j] = h
    return g, d, bars


def tangle(word):
    """Start at a crossing and append twists at consecutive boundary ends."""
    edges = []
    ends = [(i+word[0]) % 4 for i in range(4)]
    for j, side in enumerate(word[1:], 1):
        a, b = side % 4, (side+1) % 4
        nw, ne, se, sw = [4*j+(i+side//4) % 4 for i in range(4)]
        edges.extend([(ends[a], ne), (ends[b], nw)])
        ends[a], ends[b] = se, sw
    return tuple(edges), tuple(ends)


@lru_cache(None)
def local(word, colors):
    edges, ends = tangle(word)
    return cancel(*cube(len(word), edges, dict(zip(ends, colors))), 1)


def tail(grad, d, t):
    return len(cancel(grad, d, t+1)[0])


def test(left, right, stats):
    n = len(left)+len(right)
    a, x = tangle(left)
    b, y = tangle(right)
    offset = 4*len(left)
    y = [offset+v for v in y]
    e = list(a)+[(offset+i, offset+j) for i, j in b]
    pairs = [(x[j], y[-j]) for j in range(4)]
    adj = {p: q for i, j in e+pairs for p, q in [(i, j), (j, i)]}
    colors, incoming = {}, set()
    p = x[0]
    for j in range(2*n):
        if p in colors:
            return
        incoming.add(p)
        colors[p] = j % 2
        p ^= 2
        colors[p] = 1-j % 2
        p = adj[p]
    assert p == x[0] and len(colors) == 4*n
    neg = sum((4*i in incoming) == (4*i+1 in incoming) for i in range(n))
    def norm(z):
        return z[0]-neg, z[1]+n-3*neg
    first = tuple(colors[h] for h in x)
    second = tuple(colors[h] for h in y)
    stats[('color', first)] += 1

    c, dc = cube(n, e+pairs[1:], {x[0]: 0, y[0]: 0})
    g, _, bars = cancel(c, dc)
    assert len(g) == 1 and all(k % 2 == 0 for k, x0, y0 in bars)
    actual = Counter(norm(z) for z in cancel(c, dc, 1)[0].values())
    assert 1+2*len(bars) == actual.total()
    local_bars = []
    free = 0
    for word, col in [(left, first), (right, second)]:
        f, _, t = cancel(*local(word, col)[:2])
        assert len(f) == 1
        free += next(iter(f.values()))[1]
        local_bars.append([k for k, _, _ in t])
    assert abs(next(iter(g.values()))[1]-free) <= 1
    ds = sum(local_bars, [])+[min(i, j) for i, j in product(*local_bars)]*2
    for t in range(2*n+2):
        cnt = lambda lengths, t: sum(h > t for h in lengths)
        lengths = [k for k, _, _ in bars]
        assert cnt(lengths, t+2) <= cnt(ds, t)
        assert cnt(ds, t+2) <= cnt(lengths, t)

    # Compute the three layers directly on the two local homologies.
    z = (0,)*4
    l, dl, _ = local(left, z)
    r, dr, _ = local(right, z)
    E = Counter()
    m = 0
    def matched(i, j):
        # Endpoints on the second disk are glued in reverse order.
        return l[i][2] != r[j][2]
    for i, j in product(l, r):
        same = matched(i, j)
        m += same
        for shift in ((1, -1) if same else (0,)):
            E[norm((l[i][0]+r[j][0], l[i][1]+r[j][1]+shift))] += 1
    total = E.total()
    # Column reduction of S, tracked by the degrees of each pivot.
    seen = {}
    for i, j in product(l, r):
        image = {(y, j) for (y, x0), k in dl.items() if x0 == i and k == 1}
        image |= {(i, y) for (y, x0), k in dr.items() if x0 == j and k == 1}
        while image:
            pivot = min(image)
            if pivot not in seen:
                seen[pivot] = image
                a0, b0 = pivot
                assert matched(i, j) != matched(a0, b0)
                s = int(matched(i, j))
                h, q = norm((l[i][0]+r[j][0], l[i][1]+r[j][1]+s))
                E[h, q] -= 1
                E[h+1, q] -= 1
                break
            image ^= seen[pivot]
    assert min(E.values()) >= 0 and E >= actual
    assert E.total() == m+tail(l, dl, 1)*tail(r, dr, 1)
    stats['T nonzero'] += E.total() > actual.total()
    stats['S nonzero'] += total > E.total()
    def euler(v):
        a0 = Counter()
        for (i, q), count in v.items():
            a0[q] += (-1 if i % 2 else 1)*count
        return a0
    assert euler(E) == euler(actual)
    if euler(E) == Counter({0: 1}):
        stats['unit'] += 1
        p = Counter()
        for (i, q), v in E.items():
            p[q, i % 2] += min(v, E[i+1, q+2])
        overlap = sum(min(p[q, 0], p[q, 1]) for q in {j for j, parity in p})
        bound = 2*overlap+(abs(free+n-3*neg)+1)//2
        bound += sum(2+h//2 for h in ds if h >= 2)
        assert len(bars) <= bound
        stats['bound zero'] += bound == 0


if __name__ == '__main__':
    stats = Counter()
    words = [(0,), (1,), (0, 0), (0, 4), (1, 4), (0, 1), (1, 5),
             (0, 1, 1), (0, 1, 5), (0, 1, 2), (0, 4, 1), (1, 1, 1),
             (0, 1, 2, 3), (0, 5, 2, 7), (0, 1, 1, 1)]
    for left, right in product(words, repeat=2):
        if len(left)+len(right) <= 6:
            test(left, right, stats)
    print(stats)
