#!/usr/bin/env python3
"""Finite tests of the circuit argument in Section 4. Requires Python 3.10+."""
from itertools import combinations


def powerspan(vectors):
    values = {0}
    for v in vectors:
        values |= {x ^ v for x in values}
    return values


def diagrams(rotation, split=None):
    # Words around vertex disks in the split planar pieces. Each letter names an
    # edge. Different pieces have independent planar orientations. If split is
    # present, merge disks 0 and 1 according to the prescribed interleaving.
    edges = sorted(set("".join(rotation)))
    r = len(edges)
    pos = [[] for _ in edges]
    disks = []
    for word in rotation:
        disk = []
        for letter in word:
            i = edges.index(letter)
            disk.append(2 * i + len(pos[i]))
            pos[i].append(letter)
        disks.append(disk)
    assert all(len(row) == 2 for row in pos)

    def pairing(disks):
        pairs = {}
        for disk in disks:
            for i, j in zip(disk, disk[1:] + disk[:1]):
                pairs[2*i+1] = 2*j
                pairs[2*j] = 2*i+1
        return pairs

    def circuits(pairs, parity):
        seen = set()
        result = []
        for start in range(4*r):
            if start in seen:
                continue
            tour = []
            q = start
            while q not in seen:
                edge = q // 4
                tour.append(edge)
                seen.add(q)
                q ^= 3 ^ ((parity >> edge) & 1)
                seen.add(q)
                q = pairs[q]
            assert q == start
            result.append(tour)
        return result

    b = int(split is not None)
    assert len(circuits(pairing(disks), 0)) == 2*(1+b) - len(disks) + r
    if split:
        it = [iter(disks[0]), iter(reversed(disks[1]))]
        merged = [next(it[j]) for j in split]
        assert len(merged) == len(disks[0]) + len(disks[1])
        # Reverse the port order at inner-side attachments.
        swaps = {2*d+u for d in disks[1] for u in [0,1]}
        disks = [merged] + disks[2:]
    else:
        swaps = set()
    port = lambda i: i ^ int(i in swaps)
    pairs = {port(i): port(j) for i,j in pairing(disks).items()}
    assert min(map(len,disks)) >= 3
    D = sum(len(vertex)-3 for vertex in disks)
    h, odd = divmod(r-len(disks)+1, 2)
    assert not odd and D == 6*h-3-r
    stars = []
    for disk in disks:
        mask = 0
        for dart in disk:
            mask ^= 1 << (dart // 2)
        stars.append(mask)
    cuts = powerspan(stars)
    assert len(cuts) == 2**(len(disks)-1)
    knots = {}
    for x in cuts:
        tours = circuits(pairs,x)
        if len(tours) != 1:
            continue
        tour = tours[0]
        rows = []
        for i in range(r):
            j = tour.index(i)
            acc = 0
            for k in tour[j+1:tour.index(i,j+1)]:
                acc ^= 1 << k
            rows.append(acc)
        assert len(powerspan(rows)) == 2**(2*h)
        assert all((row & x).bit_count()%2 == 0 for row in rows for x in cuts)
        knots[x] = rows
    # For every affine subspace of cuts yielding knots, force a low-weight
    # representative in terms of vertex stars. Enumerate by doubling flats.
    flats = {frozenset([x]) for x in knots}
    todo = list(flats)
    for F in todo:
        s = (len(cuts)//len(F)).bit_length()-1
        origin = next(iter(F))
        assert any(F.intersection(powerspan(B)) for B in combinations(stars, s))
        assert 2*h <= D+b+2*s
        for x in set(knots)-F:
            G = F.union(y ^ origin ^ x for y in F)
            if G.issubset(knots) and G not in flats:
                flats.add(G)
                todo.append(G)
    return len(knots),len(flats),len(circuits(pairs,0))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that the checks execute.")
    assert diagrams(["abc","cba"]) == (1,1,3)
    assert diagrams(["aa","bb"], [0,1,0,1]) == (1,1,1)
    assert diagrams(["aa","bb"], [0,0,1,1]) == (0,0,3)
    for plane in (
        ["abcd","afe","beg","cgh","dhf"],
        ["agc","bha","cib","dfg","edh","fei"],
    ):
        print(plane, diagrams(plane))
    for n in (3,4,5):
        a,b = "abcde"[:n],"pqrst"[:n]
        rows = [a,b,a[::-1],b[::-1]]
        result = []
        for zero in combinations(range(2*n),n):
            result.append(diagrams(rows,[int(i not in zero) for i in range(2*n)]))
        print("paired bundles",n,"interleavings",len(result),"knots",sum(x for x,_,_ in result))
