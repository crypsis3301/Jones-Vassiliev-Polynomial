"""Verify the three-color formula and lower bounds over F2 against actual closed cubes."""
from collections import Counter, defaultdict
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Please run with assertions enabled")
path = Path(__file__).resolve().parents[1] / "jones-moment-05" / "geometric_check.py"
spec = spec_from_file_location("geo", path)
geo = module_from_spec(spec)
spec.loader.exec_module(geo)


@lru_cache(None)
def reduced(word):
    """Use identical labels and constant pivots in the three sectors."""
    edges, ends = geo.tangle(word)
    grad, d = geo.cube(len(word), edges, dict.fromkeys(ends, 0))
    m, f = {}, {}
    for colors in ((0, 0, 1, 1), (0, 1, 1, 0)):
        pins = dict(zip(ends, colors))
        g, b = geo.cube(len(word), edges, pins)
        names = {}
        for x, degree in g.items():
            s, labels = x
            circles, _, _ = geo.cut.smoothing(s, edges, pins)
            lab = [0]*len(labels)
            for circle in circles:
                for port in circle:
                    lab[port] = labels[port]
            z = names[x] = s, tuple(lab)
            assert z not in m and degree == grad[z]
            m[z] = degree
        f.update({(names[i], names[j]): a for (i, j), a in b.items()})
    assert m == grad

    def simplify(diff):
        out, g = dict(diff), dict(grad)
        while True:
            pair = min((a for a, b in out.items() if b == 0), default=None)
            if pair is None:
                return g, out
            y, x = pair
            del g[y], g[x]
            col = [(i, a) for (i, j), a in out.items() if j == x and i in g]
            row = [(j, a) for (i, j), a in out.items() if i == y and j in g]
            out = {(i, j): a for (i, j), a in out.items() if i in g and j in g}
            for (i, a), (j, b) in product(col, row):
                if (i, j) in out:
                    assert out.pop((i, j)) == a+b
                else:
                    out[i, j] = a+b

    g, d = simplify(d)
    h, f = simplify(f)
    assert g == h
    return g, d, f, [set(a for a, k in mat.items() if k == power)
               for mat, power in ((d, 1), (d, 2), (f, 2))]


def linear(fn, v):
    y = set()
    for x in v:
        y ^= fn[x]
    return y


def subspace(vectors):
    basis = {}
    for v in vectors:
        while v:
            pivot = min(v)
            if pivot not in basis:
                basis[pivot] = v
                break
            v = v ^ basis[pivot]
    return list(basis.values())


def ker_mod(vectors, fn, base=()):
    pivots = {}
    null = []
    for w, v in [(set(), v) for v in base]+[(w, linear(fn, w)) for w in vectors]:
        while v:
            p = min(v)
            if p not in pivots:
                pivots[p] = (w, v)
                break
            w, v = w ^ pivots[p][0], v ^ pivots[p][1]
        if not v and w:
            null.append(w)
    return null


def rank_mod(vectors, base):
    return len(subspace(base+vectors))-len(base)


def path_bound(d):
    """Maximum weight of a subset with disjoint incident edges."""
    dp = Counter()
    for i, q in sorted(d):
        dp[i, q] = (max(dp[i-1, q-2], dp[i-2, q-4]+d[i, q])
                    if (i-1, q-2) in d else d[i, q])
    # Gaps require treating disconnected paths separately.
    return sum(v for (i, q), v in dp.items() if (i+1, q+2) not in d)


def glued(left, right):
    l, ld, lf, _ = reduced(left)
    r, rd, rf, _ = reduced(right)
    grad, d = {}, {}

    def add(y, x, k):
        assert k >= 0 and not k % 2
        if (y, x) in d:
            assert d.pop((y, x)) == k
        else:
            d[y, x] = k

    def matched(z):
        return l[z[0]][2] != r[z[1]][2]

    for i, j in product(l, r):
        x = i, j
        for shift in ((1, -1) if matched(x) else (0,)):
            grad[x, shift] = l[i][0]+r[j][0], l[i][1]+r[j][1]+shift, None
        for mixed, (d1, d2) in enumerate(((ld, rd), (lf, rf))):
            if mixed and not matched(x):
                continue
            col = [((y, j), k) for (y, z), k in d1.items() if z == i]
            col += [((i, y), k) for (y, z), k in d2.items() if z == j]
            for y, k in col:
                if mixed:
                    add((y, -1), (x, -1), k)
                    add((y, -1), (x, 1), k-2)
                elif matched(x) and matched(y):
                    add((y, 1), (x, 1), k)
                    add((y, -1), (x, 1), k-2)
                elif matched(x):
                    add((y, 0), (x, 1), k-1)
                elif matched(y):
                    add((y, 1), (x, 0), k+1)
                    add((y, -1), (x, 0), k-1)
                else:
                    add((y, 0), (x, 0), k)
    for (y, x), k in d.items():
        assert grad[y][:2] == (grad[x][0]+1, grad[x][1]+k)
    return grad, d


def bars(data):
    g, d, pairs = geo.cancel(*data)
    assert len(g) == 1 and not d
    return next(iter(g.values())), Counter(pairs)


def test(left, right, stats, compare_closed=True):
    n = len(left)+len(right)
    a, x = geo.tangle(left)
    b, y = geo.tangle(right)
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

    l, _, _, dl = reduced(left)
    r, _, _, dr = reduced(right)
    M, W = defaultdict(list), defaultdict(list)
    S, G, F = [defaultdict(set) for _ in range(3)]
    P = set()
    for i, j in product(l, r):
        key = l[i][0]+r[j][0], l[i][1]+r[j][1]
        if l[i][2] != r[j][2]:
            M[key].append({(i, j)})
            if l[i][2] == 0:
                P.add((i, j))
        else:
            W[key].append({(i, j)})
        for fn, lmat, rmat in zip((S, G, F), dl, dr):
            fn[i, j] = {(z, j) for z, v in lmat if v == i}
            fn[i, j] |= {(i, z) for z, v in rmat if v == j}
    J = {v: F[v] ^ G[v] for v in S}
    for v in S:
        assert not linear(S, S[v]) and not linear(F, F[v])
        assert linear(S, G[v]) == linear(G, S[v])
    K, I = defaultdict(list), defaultdict(list)
    E = Counter()
    for i, q in list(M):
        K[i, q] = ker_mod(M[i, q], S)
        I[i, q] = subspace(linear(S, v) for v in W[i-1, q-1])
        E[i, q+1] += len(K[i, q])
        E[i, q-1] += len(M[i, q])-len(I[i, q])
    for i, q in list(W):
        E[i, q] += len(ker_mod(W[i, q], S))-len(M[i-1, q-1])+len(K[i-1, q-1])
    raw = E.copy()
    t, floor, dots, extra = [Counter() for _ in range(4)]
    by_rank = Counter()
    for z in list(M):
        i, q = z
        y = i+1, q+2
        k, ii = K[z], I[z]
        t[z] = rank_mod([linear(J, v) for v in k], I[y])
        E[i, q+1] -= t[z]
        E[i+1, q+1] -= t[z]
        A = [linear(F, v) for v in ii]
        a0 = rank_mod(A, I[y])
        b0 = rank_mod([linear(F, v) for v in k], K[y])
        ell = rank_mod(A, K[y])
        floor[z] = a0+b0-ell
        assert floor[z] <= t[z]
        gamma = rank_mod([linear(G, v) for v in k], I[y])
        fprime = rank_mod([linear(F, v) for v in k], I[y])-floor[z]
        lower = gamma-(b0-ell)-(a0-ell)
        upper = min(gamma, len(k)-len(ii)-(b0-ell), len(K[y])-len(I[y])-(a0-ell))
        by_rank[z] = max(0, lower-fprime, fprime-upper)
        assert floor[z]+by_rank[z] <= t[z]
        null = ker_mod(k, J, I[y])
        image = [linear(J, v) for v in K[i-1, q-2]]
        assert rank_mod([v & P for v in null]+null+image, ii) == rank_mod(image, ii)
        dots[z] = rank_mod(k+[v & P for v in ii], ii)
        # Each paired W-W tensor switch supplies one independent new class.
        both = subspace({(h, g) for h, u in dl[0] for g, v in dr[0]
                         if (u, v) == next(iter(w))} for w in W[i-1, q-1])
        assert dots[z] == len(k)-len(ii)+len(both)
        U = ker_mod(k, F, K[y])
        prev_A = [linear(F, v) for v in I[i-1, q-2]]
        extra[z] = rank_mod(U+prev_A, ii)-rank_mod(prev_A, ii)
    if compare_closed:
        closed = geo.cube(n, e+pairs[1:], dict.fromkeys(pairs[0], 0))
        actual = Counter((i, q) for i, q, _ in geo.cancel(*closed, 1)[0].values())
        assert E == actual
        assert bars(closed) == bars(glued(left, right))
    residual = Counter({k: t[k]-v for k, v in floor.items()})
    for (i, q), v in dots.items():
        assert t[i, q]+t[i-1, q-2] >= v
        assert residual[i, q]+residual[i-1, q-2] >= extra[i, q]
        assert extra[i, q]+floor[i, q]+floor[i-1, q-2] >= v
    bound1 = path_bound(dots)
    bound2 = floor.total()+path_bound(extra)
    assert bound1 <= bound2 <= t.total()
    weight = Counter({(i, q): max(0, v-by_rank[i, q]-by_rank[i-1, q-2])
                      for (i, q), v in extra.items()})
    bound3 = floor.total()+by_rank.total()+path_bound(weight)
    assert bound2 <= bound3 <= t.total()
    stats["rank refinement strict"] += bound3 > bound2
    euler = Counter()
    for (i, q), v in raw.items():
        euler[q+n-3*neg] += v*(-1 if (i-neg) % 2 else 1)
    stats['knots'] += 1
    stats['units'] += euler == Counter({0: 1})
    stats['nonzero T'] += t.total() > 0
    stats['dot positive'] += bound1 > 0
    stats['mixed positive'] += bound2 > 0
    stats['mixed strict'] += bound2 > bound1
    stats['dot strict'] += bound1 > bound2
    stats['residual positive'] += bound2 > floor.total()
    stats['sharp nonzero'] += max(bound1, bound2) == t.total() > 0
    stats['rank T total'] += t.total()
    stats['bound total'] += max(bound1, bound2)
    return t.total(), bound1, bound2, E.total(), euler, bound3


if __name__ == '__main__':
    stats = Counter()
    words = [(0,), (1,), (0, 0), (0, 4), (1, 4), (0, 1), (1, 5),
             (0, 1, 1), (0, 1, 5), (0, 1, 2), (0, 4, 1), (1, 1, 1),
             (0, 1, 2, 3), (0, 5, 2, 7), (0, 1, 1, 1)]
    for left, right in product(words, repeat=2):
        if len(left)+len(right) <= 6:
            test(left, right, stats)
    print(stats)
    sample = test((0, 0), (0, 0, 5, 5), Counter())
    assert sample[:4] == (7, 3, 6, 1) and sample[4] == Counter({0: 1})
    print("Extra unit (actual rank, dot bound, mixed bound, closed rank, refined bound)", sample[:4]+(sample[5],))
    assert sample[5] == 7
    sample = test((0, 0, 0), (0, 0, 5, 5), Counter())
    assert sample[:4] == (11, 4, 9, 1) and sample[4] == Counter({0: 1}) and sample[5] == 9
    print("Extra unit (actual rank, dot bound, mixed bound, closed rank, refined bound)", sample[:4]+(sample[5],))
