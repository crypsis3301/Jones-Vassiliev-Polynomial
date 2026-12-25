"""Trial 21. Exact cancellation and its cost on the pentagonal bipyramid."""
from collections import Counter, defaultdict
from itertools import combinations

edges = [(i, (i + 1) % 5) for i in range(5)]
edges += [(j, i) for i in range(5) for j in (5, 6)]
m = len(edges)


def connected(indices):
    seen = {0}
    while True:
        before = len(seen)
        for i in indices:
            a, b = edges[i]
            if a in seen or b in seen:
                seen.update((a, b))
        if len(seen) == before:
            return len(seen) == 7


def mask(indices):
    return sum(1 << i for i in indices)


def binary_rank(rows):
    pivots = {}
    for x in rows:
        while x:
            i = x.bit_length()
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


trees = [t for t in combinations(range(m), 6) if connected(t)]
bits = [mask(t) for t in trees]
index = set(bits)
assert len(bits) == 1805
weights, signs = [], []
cov = [0] * m
b = 0
for t, x in zip(trees, bits):
    b ^= x
    active = set(range(m))
    for i in t:
        cov[i] ^= x
        for j in range(m):
            if j not in t and x ^ (1 << i) ^ (1 << j) in index:
                active.discard(max(i, j))
    signs.append((-1) ** len(active))
    weights.append([(2 * (i in t) - 1) * (1 - 4 * (i in active)) for i in range(m)])
rank = binary_rank(x ^ (b if b >> i & 1 else 0) for i, x in enumerate(cov))
print("trees", len(trees), "binary covariance rank", rank)

# Walsh transform of tree indicators gives signed tree sums for all assignments.
walsh = [int(x in index) for x in range(1 << m)]
for i in range(m):
    for x in range(1 << m):
        if not (x >> i & 1):
            y = x | (1 << i)
            walsh[x], walsh[y] = walsh[x] + walsh[y], walsh[x] - walsh[y]

# Precompute two half sums of each activity vector.
def partial_sums(start, stop):
    table = [[sum(w[start:stop]) for w in weights]]
    for i in range(start, stop):
        table += [[v - 2 * w[i] for v, w in zip(row, weights)] for row in table]
    return table


low, high = partial_sums(0, 8), partial_sums(8, m)
dets = units = isolated = 0
pair_ranks = Counter()
matchings = set()
for neg in range(0, 1 << m, 2):  # fix the first sign positive
    if abs(walsh[neg]) != 1:
        continue
    dets += 1
    degrees = [u + v for u, v in zip(low[neg & 255], high[neg >> 8])]
    groups = defaultdict(lambda: ([], []))
    for i, (a, j) in enumerate(zip(signs, degrees)):
        groups[j][a > 0].append(i)
    hist = {j: len(p) - len(n) for j, (n, p) in groups.items()}
    if sum(map(abs, hist.values())) != 1:
        continue
    units += 1
    pairs = tuple(sorted((i, h) for n, p in groups.values() for i, h in zip(n, p)))
    matchings.add(pairs)
    r = binary_rank(bits[i] ^ bits[h] for i, h in pairs)
    assert 2 * r >= rank
    pair_ranks[r] += 1
    bad = [i for i, j in enumerate(degrees) if not hist[j]
           and all((bits[i] ^ bits[h]).bit_count() != 2 for h in groups[j][signs[i] < 0])]
    isolated += bool(bad)
    if neg == mask((4, 8, 9, 12)):
        i = trees.index((0, 1, 2, 7, 10, 13))
        assert i in bad and signs[i] == -1 and degrees[i] == -7
        print("witness degrees (negative, positive)",
              sorted((j, (len(n), len(p))) for j, (n, p) in groups.items()))
        print("witness neighbors (degree, sign)",
              sorted(Counter((degrees[h], signs[h]) for h in range(len(bits))
                             if (bits[h] ^ bits[i]).bit_count() == 2).items()))
print("determinant one", dets, "monomial", units, "balanced isolation", isolated)
print("different sorted pairings", len(matchings), "binary ranks", sorted(pair_ranks.items()))
