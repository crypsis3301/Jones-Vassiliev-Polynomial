#!/usr/bin/env python3
"""Check the contour construction on rooted plane trees, Python 3.10+.

Usage: python3 shadow_count_check.py [maximum_number_of_edges]

A Dyck word visits each rooted ordered tree shape exactly once. We test
every directed interval, every center class and its leaf-pruning order.
We also test the dimension bound for sample even contact weights. The
weights need not be geometrically realizable. This is a combinatorial
check, independent of the topological argument about knot diagrams.
"""
import argparse
from math import comb


def contours(r):
    """Yield each cyclic contour as the sequence of dart tail vertices."""
    walk = [0] * (2*r)
    parent = [-1] * (r + 1)

    def generate(t, vertex, discovered):
        if t == 2*r:
            assert vertex == 0 and discovered == r
            yield tuple(walk)
            return
        walk[t] = vertex
        if discovered < r:
            child = discovered + 1
            parent[child] = vertex
            yield from generate(t+1, child, child)
        if vertex != 0:
            yield from generate(t+1, parent[vertex], discovered)

    yield from generate(0, 0, 0)


def centers(walk):
    """Map ordered pairs to twice their contour midpoint, modulo 4r."""
    period = len(walk)
    p = period//2 + 1
    adjacency = [0] * p
    classes = [[] for _ in range(2*period)]
    directed = set()
    for start, u in enumerate(walk):
        v = walk[(start + 1) % period]
        adjacency[u] |= 1 << v
        # Stop at the first return to u. The first visit to each
        # vertex reached on this excursion completes its unique arc.
        seen = 0
        for length in range(1, period):
            v = walk[(start + length) % period]
            if v == u:
                break
            if seen & (1 << v):
                continue
            seen |= 1 << v
            assert (u, v) not in directed
            directed.add((u, v))
            center = (2*start + length) % (2*period)
            classes[center].append((length, start, u, v))
    assert sum(a.bit_count() for a in adjacency) == 2*(p-1)
    assert all((u, v) in directed for u in range(p) for v in range(p) if u != v)
    assert len(directed) == p*(p-1)
    return adjacency, classes


def check_schedule(adjacency, arcs):
    """Trim unused leaves singly until both prescribed vertices are leaves."""
    p = len(adjacency)
    period = 2*(p-1)
    active = (1 << p) - 1
    protected = 0
    previous = None
    pairs = set()
    for length, start, u, v in arcs:
        if previous is not None:
            outer_length, outer_start = previous
            offset = (start - outer_start) % period
            assert 0 < offset and 2*offset + length == outer_length
        previous = length, start
        endpoints = (1 << u) | (1 << v)
        assert not (protected & endpoints)
        protected |= endpoints
        pairs.add((min(u, v), max(u, v)))
    assert len(pairs) == len(arcs)

    singles = 0
    root_bits = 0
    for _, _, u, v in arcs:
        assert protected & active == protected
        while ((adjacency[u] & active).bit_count() != 1 or
               (adjacency[v] & active).bit_count() != 1):
            candidates = active & ~protected
            while candidates:
                leaf = candidates & -candidates
                if (adjacency[leaf.bit_length()-1] & active).bit_count() == 1:
                    break
                candidates ^= leaf
            assert candidates, "No expendable leaf can be pruned"
            active ^= leaf
            singles += 1
            root_bits += 1
        # Adjacent leaves can only be the final two vertices.
        adjacent = bool(adjacency[u] & (1 << v))
        assert adjacent == (active.bit_count() == 2)
        root_bits += 1 if adjacent else 2
        endpoints = (1 << u) | (1 << v)
        active ^= endpoints
        protected ^= endpoints
    assert protected == 0
    # The residual tree, if nonempty, can be pruned singly to one vertex.
    root_bits += max(0, active.bit_count()-1)
    assert root_bits == p-1
    return pairs, singles


def check_tree(walk):
    adjacency, classes = centers(walk)
    r = len(adjacency) - 1
    # A weight h stands for 2h transverse crossings. The profiles test
    # zero, uniform, tree-edge-supported and varying weights.
    base = {(i,j): (0, 1, int(bool(adjacency[i] & (1 << j))),
                    ((i+2)*(j+5) + r*r) % (3*r+1))
            for i in range(r+1) for j in range(i+1, r+1)}
    frequencies = dict.fromkeys(base, 0)
    totals = list(map(sum, zip(*base.values())))
    maxima = [0] * len(totals)
    sums = [0] * len(totals)
    histories = singles = largest = 0
    for arcs in classes:
        if not arcs:
            continue
        histories += 1
        largest = max(largest, len(arcs))
        pairs, trimmed = check_schedule(adjacency, sorted(arcs, reverse=True))
        singles += trimmed
        for pair in pairs:
            frequencies[pair] += 1
        for index, value in enumerate(map(sum, zip(*(base[pair] for pair in pairs)))):
            sums[index] += value
            maxima[index] = max(maxima[index], value)
    assert set(frequencies.values()) == {2}
    for total, maximum, score in zip(totals, maxima, sums):
        n = r + 2*total
        assert score == 2*total
        assert 4*r*maximum >= n-r
        # If any contacts lie outside the selected pairs, at least one
        # deleted block can also be switched from all-over to all-under.
        d = r + maximum + int(maximum < total)
        assert d*d >= n
    return histories, singles, largest


def main(limit):
    all_trees = all_arcs = all_histories = all_singles = max_pairs = 0
    print(" edges       trees   directed arcs   nonempty centers   max pairs")
    for r in range(1, limit+1):
        trees = histories = singles = largest = 0
        for walk in contours(r):
            h, s, m = check_tree(walk)
            trees += 1
            histories += h
            singles += s
            largest = max(largest, m)
        assert trees == comb(2*r, r)//(r+1)
        directed = trees*r*(r+1)
        all_trees += trees
        all_arcs += directed
        all_histories += histories
        all_singles += singles
        max_pairs = max(max_pairs, largest)
        print(f"{r:6} {trees:11,} {directed:15,} {histories:18,} {largest:11}")
    print(f" Total {all_trees:11,} {all_arcs:15,} {all_histories:18,} {max_pairs:11}")
    print(f"Single leaf trims before scheduled pairs: {all_singles:,}")
    print("All combinatorial checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please enable assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int, nargs="?", default=10)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("limit must be positive")
    main(args.limit)
