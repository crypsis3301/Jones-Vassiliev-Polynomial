#!/usr/bin/env python3
"""Optional small checks for Sharp bounds for the Jones polynomial on a shadow cube.

Python 3.11 with NumPy, no data files. Run without -O. All arithmetic is
integral. These tests are independent of the two rank-enumeration programs.
"""
from collections import Counter
from itertools import combinations, product
from math import comb

import numpy as np


def check_graphs(n, general):
    """Enumerate labeled simple graphs, with the last row forced for even degrees."""
    size = n if general else n - 1
    edges = list(combinations(range(n), 2))
    left, right = zip(*edges)
    total = 1 << comb(size, 2)
    signs = 1 - 2 * ((np.arange(1 << (n-1))[:, None] >> np.arange(n)) & 1)
    # Fix the last sign to remove simultaneous complementation.
    monomials = (signs[:, left] * signs[:, right]).T.astype(np.int16)
    count = equality = 0
    block = 4096
    for start in range(0, total, block):
        bits = np.arange(start, min(start + block, total))
        adj = np.zeros((len(bits), n, n), np.int16)
        for bit, (i, j) in enumerate(combinations(range(size), 2)):
            adj[:, i, j] = adj[:, j, i] = (bits >> bit) & 1
        if not general:
            adj[:, -1, :] = adj.sum(axis=1) % 2
            adj[:, :, -1] = adj[:, -1, :]
        deg = adj.sum(axis=-1)
        keep = deg.min(axis=1) >= 2
        adj, deg = adj[keep], deg[keep]
        if not len(adj):
            continue
        q = adj[:, left, right] @ monomials
        freq = np.zeros((len(adj), 2 * len(edges) + 1), np.int16)
        np.add.at(freq, (np.arange(len(adj))[:, None], q + len(edges)), 1)
        mass = freq.max(axis=1)
        limit = (1 << (n-2)) + comb(n-2, (n-2)//2)
        assert (mass <= limit).all()
        target = sorted([2] * (n-2) + [n-2 + n % 2] * 2)
        match = (np.sort(deg) == target).all(axis=1)
        if n >= 6 and n % 2 == 0:
            # K_{2,n-2} also requires the two high-degree vertices to be nonadjacent.
            match &= ~np.any(adj.astype(bool) & (deg[:, None, :] > 2)
                             & (deg[:, :, None] > 2), axis=(1, 2))
        assert np.array_equal(match, mass == limit)
        count += len(adj)
        equality += int((mass == limit).sum())
    print("Graphs", n, "general" if general else "even", count, "equality", equality)
    return count


def braid_test(strands, word):
    """Check the entire cube for one braid shadow. Skip links and nugatory sites."""
    n = len(word)
    visits = [[] for _ in range(strands)]
    order = list(range(strands))
    for i, j in enumerate(word):
        for a in (j, j+1):
            visits[order[a]].append(i)
        order[j], order[j+1] = order[j+1], order[j]
    pos, seen, cyclic = 0, set(), []
    while pos not in seen:
        seen.add(pos)
        cyclic.extend(visits[pos])
        pos = order.index(pos)
    if len(seen) != strands:
        return 0

    def interlace(i, j):
        a, b = [k for k, s in enumerate(cyclic) if s == i]
        return cyclic[a+1:b].count(j) == 1

    edges = {(i, j) for i, j in combinations(range(n), 2) if interlace(i, j)}
    if len({i for edge in edges for i in edge}) != n:
        return 0

    def circles(state):
        # Join the ends of every smoothing in the closed braid.
        parent = list(range(strands * n))

        def root(k):
            while k != parent[k]:
                k = parent[k]
            return k

        def join(i, j):
            parent[root(i)] = root(j)

        for k, x in enumerate(word):
            i, j = k * strands, ((k+1) % n) * strands
            for a in range(strands):
                if state[k] == 1 or a not in (x, x+1):
                    join(i+a, j+a)
            if state[k] == -1:
                join(i+x, i+x+1)
                join(j+x, j+x+1)
        return len({root(i) for i in range(len(parent))})

    signs = 1 - 2 * ((np.arange(1 << n)[:, None] >> np.arange(n)) & 1)
    loops = np.array([circles(t)-1 for t in signs])
    # A = exp(-h/4), delta = -2 cosh(h/2). Rows index writhe choices,
    # columns index bracket states. Include (-A^3)^(-writhe).
    a = signs @ signs.T - 3 * signs.sum(axis=1)[:, None]
    c = (-1)**(n + loops) * 2**loops
    assert c.sum() == 1 and (a @ c == 0).all()
    f = (a*a + 4*loops) @ c
    g = -(a**3 + 12*a*loops) @ c
    assert not (f % 32).any() and not (g % 384).any()
    f //= 32
    g //= 384

    q = sum(signs[:, i] * signs[:, j] for i, j in edges)
    assert np.ptp(4*f + 3*q) == 0
    residual = 4*g.copy()
    for triple in combinations(range(n), 3):
        r = len(edges.intersection(combinations(triple, 2)))
        residual += 3 * max(r-1, 0) * np.prod(signs[:, triple], axis=1)
    # Project onto singleton Walsh characters.
    assert np.array_equal(signs @ (signs.T @ residual), (1 << n)*residual)
    assert g[0] < 0 and len(set(zip(f, g))) >= n
    assert max(Counter(f).values()) <= 2**(n-1) + 2*comb(n-2, (n-2)//2)
    return 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to keep assertions enabled.")
    total = sum(check_graphs(n, n <= 6) for n in range(3, 9))
    assert total == 1899616
    braids = 0
    for strands, lengths in [(2, (3, 5, 7, 9)), (3, (4, 6, 8)), (4, (5, 7))]:
        for n in lengths:
            count = sum(braid_test(strands, w)
                        for w in product(range(strands-1), repeat=n))
            print("Braid words", strands, "strands", n, "sites", count, "tested")
            braids += count
    assert braids == 358
    print("All checks passed.")
