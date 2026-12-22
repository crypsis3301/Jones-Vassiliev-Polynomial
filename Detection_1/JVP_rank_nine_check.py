#!/usr/bin/env python3
"""Check the finite combinatorics of JVP_rank_nine.tex with exact integers.

For each n, the Bar-Natan test covers arbitrary (unbounded) j positions using
integer difference constraints. The default range is finite in n. The code
does not verify the topological inputs or the chain transfer.
"""
from argparse import ArgumentParser
from itertools import product


def matchings(indices):
    """All partitions into unordered pairs."""
    if not indices:
        yield ()
        return
    a, *tail = indices
    for i, b in enumerate(tail):
        for pairs in matchings(tail[:i] + tail[i+1:]):
            yield ((a, b),) + pairs


def with_survivor(indices):
    for survivor in indices:
        for pairs in matchings([i for i in indices if i != survivor]):
            yield survivor, pairs


def vertical(n, g):
    """Check every source choice p and splitting of V on the 2-step path.

    Maslov values initially have the common offset m subtracted. The single
    survivor determines this offset. A pair must decrease both A and M.
    """
    b = g-1
    outcomes = set()
    for p, v in product((n, -n), (0, 1)):
        u = p+v
        if not (0 <= u <= g+p):
            continue
        M = {-g: 0, -b: 1, g: 2*g, b: 2*g-1, p: 1, -p: 1-2*p, 0: 2*v}
        for survivor, pairs in with_survivor(sorted(M, reverse=True)):
            if all((a, c) != (-b, -g) and M[c] == M[a]-1 for a, c in pairs):
                m = -M[survivor]
                levels = tuple(M[a]+m-a for a in (g, b, n, 0))
                outcomes.add((p, v, m, levels))
    H = g+2*n-1
    if outcomes != {(n, 1, 2*n-1, (H, H, n, 2*n+1))}:
        raise AssertionError((n, outcomes))


def feasible(edges):
    """Bellman-Ford. Each edge (a,b,w) requires q[b] - q[a] <= w.

    All potentials start at zero, equivalent to using a super-source. A
    solution can be shifted by a constant to fix q[0] = 0.
    """
    q = [0]*4
    for _ in range(4):
        changed = False
        for a, b, w in edges:
            if q[b] > q[a]+w:
                q[b] = q[a]+w
                changed = True
        if not changed:
            return True
    return False


def bar_natan(n, g):
    H, C, D = g+2*n-1, n, 2*n+1
    levels = (H, H, H, H, C, C, D)
    # j = 2*q[pos]+parity[pos], where pos indexes (0, x, y, z).
    pos = (0, 1, 2, 3, 2, 3, 1)
    parity = (0, 0, 1, 1)

    def le(a, b, k):
        # j[b]-j[a] <= k
        return (a, b, (k+parity[a]-parity[b])//2)

    def options(a, b):
        for start, end in ((a, b), (b, a)):
            r = 1+levels[end]-levels[start]
            if r > 0:
                u, v = pos[start], pos[end]
                yield (le(u, v, r), le(v, u, -r))

    counts = [0, 0, 0]
    for survivor, pairs in with_survivor(range(7)):
        s = pos[survivor]
        bound = [le(0, s, g), le(s, 0, g)]
        gap = [le(1, 2, -(2+D-C))]  # x-y >= 2+D-C
        for oriented in product(*(options(a, b) for a, b in pairs)):
            edges = [le(3, 2, 0)]  # y <= z
            for pair in oriented:
                edges.extend(pair)
            counts[0] += feasible(edges+bound)
            counts[1] += feasible(edges+gap)
            counts[2] += feasible(edges+bound+gap)
    # Each hypothesis separately allows formal configurations.
    if not counts[0] or not counts[1] or counts[2]:
        raise AssertionError((n, counts))
    return counts


def nonfibered(g):
    """Enumerate the five-generator vertical matching in section 5.

    In order of descending A, the relative Maslov values are s, s-1,
    c, t+1, t. A top-bottom pair forces s-t in {1, 2, 3}, and the
    opposite parity of the levels excludes 2.
    """
    patterns = set()
    for difference in (1, 3):
        rel = [difference, difference-1, None, 1, 0]
        for survivor, pairs in with_survivor(range(5)):
            if survivor == 2 or (0, 1) in pairs or (3, 4) in pairs:
                continue
            M = rel.copy()
            for a, b in pairs:
                if a == 2:
                    M[a] = M[b]+1
                elif b == 2:
                    M[b] = M[a]-1
            if all(M[a] == M[b]+1 for a, b in pairs):
                patterns.add(tuple(M[i]-M[survivor] for i in (0, 4, 2)))
    if patterns != {(1, 0, 2), (0, -1, -2), (3, 0, 2), (0, -3, -2)}:
        raise AssertionError(patterns)
    for s in (1, 3):
        # Ordered generators (g_u, g_v, b_u, b_v, Z, -b_u, -b_v, -g_u, -g_v).
        A = [g, g, g-1, g-1, 0, 1-g, 1-g, -g, -g]
        M = [2*g, s, 2*g-1, s-1, 2, 1, s+1-2*g, 0, s-2*g]
        def possible(i, j):
            u, rem = divmod(M[j]-M[i]+1, 2)
            v = u+A[i]-A[j]
            if rem or u < 0 or v < 0 or u+v == 0:
                return False
            if (i, j) == (5, 7):  # Wang forces this vertical d1 to vanish.
                return False
            # The first differential squares to zero, so b_u has no
            # vertical d1 and -b_u has no horizontal d1.
            if (u, v) == (0, 1) and i == 2:
                return False
            if (u, v) == (1, 0) and i == 5:
                return False
            return True
        target = 7 if s == 1 else 4
        paths = [k for k in range(9) if possible(3, k) and possible(k, target)]
        if paths != [1]:
            raise AssertionError((g, s, paths))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=201)
    limit = parser.parse_args().max_n
    if limit < 3:
        parser.error("--max-n must be at least 3")
    ns = range(3, limit+1, 2)
    for genus in range(2, limit+1):
        nonfibered(genus)
    print(f"Verified the nonfibered two-step obstruction in genera 2 through {limit}.")
    totals = [0]*3
    for n in ns:
        g = (n*n+1)//2
        vertical(n, g)
        totals = [a+b for a, b in zip(totals, bar_natan(n, g))]
    print(f"Verified vertical gradings for {len(ns)} odd n from 3 through {ns[-1]}.")
    print("Feasible directed Bar-Natan matchings, summed across these n")
    print(f"  genus bound alone   {totals[0]}")
    print(f"  minus gap alone     {totals[1]}")
    print(f"  both conditions     {totals[2]}")


if __name__ == "__main__":
    main()
