"""Finite checks for algebra.md. Run python3 -IB algebra_check.py."""
from collections import Counter, defaultdict
from fractions import Fraction


def indices(bars, free, cutoff):
    counts = Counter({(0, free): 1})
    for (i, j, b), count in bars.items():
        if b > cutoff:
            counts[i, j] += count
            counts[i + 1, j + b] += count
    return counts


def euler(counts):
    answer = Counter()
    for (i, j), value in counts.items():
        answer[j] += (-1 if i % 2 else 1) * value
    return {j: v for j, v in answer.items() if v}


def unmatched(counts, shift=None):
    if shift is None:
        return sum(abs(x) for x in euler(counts).values())
    # Vertices in one row and residue class form a path with vertex capacities.
    left = counts.copy()
    for i, j in sorted(left):
        take = min(left[i, j], left[i + shift, j])
        left[i, j] -= take
        left[i + shift, j] -= take
    return sum(left.values())


def tensor(xs, xf, ys, yf):
    out = Counter()
    for (i, j, b), m in xs.items():
        out[i, j + yf, b] += m
    for (i, j, b), m in ys.items():
        out[i, j + xf, b] += m
    for (i, j, b), m in xs.items():
        for (p, q, a), l in ys.items():
            out[i + p, j + q, min(a, b)] += m * l
            out[i + p + 1, j + q + max(a, b), min(a, b)] += m * l
    return out


def verify(bars, f, nmax):
    whole = indices(bars, f, 0)
    assert euler(whole) == {0: 1}
    h = sum(whole.values())
    span = max(i for i, _ in whole) - min(i for i, _ in whole)
    shifts = list(range(1, span + 1, 2))
    lengths = Counter()
    for (_, _, b), m in bars.items():
        lengths[b] += m
    cutoffs = range(max(lengths) + 1)
    E = {d: [unmatched(indices(bars, f, t), d) for t in cutoffs]
         for d in [None] + shifts}
    assert max(E[None]) <= (h + 1) // 2
    assert min(max(E[d]) for d in shifts) <= h - Fraction(h - 1, len(shifts) + 1)
    power = Counter()
    for n in range(1, nmax + 1):
        power = tensor(power, (n - 1) * f, bars, f)
        assert 1 + 2 * sum(power.values()) == h**n
        by_length = defaultdict(Counter)
        for (i, j, b), m in power.items():
            by_length[b][i, j] += m
        for d, e in E.items():
            bound = sum(m * sum(e[b]**k * e[b-1]**(n-1-k) for k in range(n))
                        for b, m in lengths.items())
            actual = sum(unmatched(items, d) for items in by_length.values())
            assert actual <= bound
            if d is None:
                for t in cutoffs:
                    for z in (-1, 2):
                        value = sum(v * z**j for j, v in euler(indices(bars, f, t)).items())
                        assert 1 - value**n == sum(
                            (1-z**b) * sum(v*z**j for j, v in euler(items).items())
                            for b, items in by_length.items() if b <= t)


block = Counter([(-1, 0, 1), (6, 3, 1), (2, 0, 3), (3, 1, 3)])
arrows = [((-1, 0), (4, 4)), ((2, 0), (7, 4)), ((0, 1), (3, 3)), ((3, 1), (6, 3))]
assert Counter(x for arrow in arrows for x in arrow) + Counter({(0, 0): 1}) == indices(block, 0, 0)
assert all(p - i >= 3 and (p - i) % 2 and q - j == p - i - 1
           for (i, j), (p, q) in arrows)
assert euler(indices(block, 0, 1)) == {0: 2, 1: -1, 3: -1, 4: 1}
verify(block, 0, 7)
verify(Counter({(0, 0, 2): 1}), 2, 6)
verify(Counter({(1, 0, 4): 1, (0, 0, 2): 1, (0, 2, 2): 1}), 0, 6)
for a in (1, 2, 4):
    for b in (3, 5):
        for d in (1, 3, 7):
            extra = Counter({(0, 1, a): 2, (d, 1, a): 2, (-3, 0, b): 1, (4, 0, b): 1})
            verify(extra + block, 0, 4)
print("Passed 21 formal normal forms, all allowed single shifts, unsigned counts, and sharp block checks.")
