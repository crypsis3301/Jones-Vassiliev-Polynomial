"""Check the finite combinatorics of rotating a matching. No topology oracle."""
from functools import cache
from math import comb

@cache
def match(offset, size):
    if size == 0:
        return ((),)
    return tuple(((offset, j),) + inside + outside
                 for j in range(offset + 1, offset + size, 2)
                 for inside in match(offset + 1, j - offset - 1)
                 for outside in match(j + 1, offset + size - j - 1))

def counts(H):
    pts = sorted(x for pair in H for x in pair)
    index = {a: i for i, a in enumerate(pts)}
    s = sum(index[j] - index[i] not in (1, len(pts)-1) for i, j in H)
    return s, len(H) - 1 + max(0, s - 1)

def check(H):
    k = len(H)
    n = 2*k
    X = tuple(((i+1) % n, (j+1) % n) for i, j in H)
    maps = [{a: b for p in M for a, b in (p, p[::-1])} for M in (H, X)]
    v = 0
    seen = set()
    for b in range(n):
        assert v not in seen
        seen.add(v)
        v = maps[b%2][v]
    assert v == 0 and len(seen) == n
    if k == 1:
        return
    s, w = counts(H)
    assert s <= k - 2
    costs = []
    for l, (i, j) in enumerate(H):
        crossed = [h for h, (a, b) in enumerate(X)
                   if i not in (a, b) and j not in (a, b)
                   and (i < a < j) != (i < b < j)]
        interior = j-i not in (1, n-1)
        assert crossed == ([l] if interior else [])
        a, b = maps[1][i], maps[1][j]
        assert a != j and b != i
        opposite = (i < a < j) != (i < b < j)
        assert opposite == interior
        costs.append(2 * len(crossed) + int(not opposite))
        t, u = counts(H[:l]+H[l+1:])
        assert t <= s and u < w
    assert sum(costs)-max(costs) == w

if __name__ == '__main__':
    total = 0
    for k in range(1, 11):
        cases = match(0, 2*k)
        assert len(cases) == comb(2*k, k)//(k+1)
        for H in cases:
            check(H)
        total += len(cases)
    print(f"Verified the rotation, intersection and deletion counts on {total} matchings through ten pairs.")
