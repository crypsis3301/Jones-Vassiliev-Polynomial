"""Finite checks of the planar reconnection basis, Python 3.10+.
All computations are on endpoint pairings. The proof for general k
and the topological argument are separate in the collected notes.
"""
from functools import lru_cache
from math import comb
from itertools import combinations


@lru_cache(None)
def matchings(n):
    if n == 0:
        return ((),)
    out = []
    for j in range(1, n, 2):
        for a in matchings(j-1):
            for b in matchings(n-j-1):
                out.append((j, *(i+1 for i in a), 0, *(i+j+1 for i in b)))
    return tuple(out)


def components(h, m):
    ids = {}
    for i in range(len(h)):
        j = i
        while j not in ids:
            ids[j] = ids[m[j]] = i
            j = h[m[j]]
    return tuple(ids[i] for i in range(len(h)))


def tree(h, m):
    labels = components(h, m)
    selected = []
    for i in range(len(h)-1):
        x, y = labels[i:i+2]
        if x != y:
            selected.append(i)
            labels = tuple(x if t == y else t for t in labels)
    assert len(set(labels)) == 1
    return selected


def reconnect(m, sites):
    # Arc next to a shared endpoint for the earlier gap lies deeper
    # in the exterior. Thus these disjoint sites compose in this order.
    m = list(m)
    for i in sites:
        a, b = m[i], m[i+1]
        assert a != i+1     # no interior loop
        m[i], m[i+1], m[a], m[b] = i+1, i, b, a
    return tuple(m)


def check(k):
    bases = set(matchings(2*k))
    assert len(bases) == comb(2*k, k)//(k+1)
    checks = 0
    for h in bases:
        for m in bases:
            c = len(set(components(h, m)))
            chosen = tree(h, m)
            assert len(chosen) == c-1 <= k-1
            for size in range(c):
                for sites in combinations(chosen, size):
                    n = reconnect(m, sites)
                    assert n in bases
                    assert all((i-x)%2 == 1 for i,x in enumerate(n))
                    assert len(set(components(h, n))) == c-size
                    assert (n == m) == (size == 0)
                    checks += 1
    print(k, len(bases), len(bases)**2, checks)


if __name__ == "__main__":
    assert __debug__
    print("arcs matchings pairs subforests")
    for k in range(1, 7):
        check(k)
