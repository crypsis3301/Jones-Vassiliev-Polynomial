#!/usr/bin/env python3
"""Exact finite check for the rank-four and rank-six parts of the shadow bound.

Run with Python 3 and NumPy. No input files or knot tables are required.
All calculations are integer. Do not use python -O because checks use assert.

A is the adjacency matrix of the interlacement graph after isolated chords
have been removed. The conditional sieve uses crossing bits, and the final
check counts exact atoms in signs. The certificate uses only
descending and unimodal assignments and connected-sum decomposition.
The rank bounds and geometric arguments are separate from this check.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, prod
from functools import lru_cache

import numpy as np


def inverse_mod_two(matrix):
    size = len(matrix)
    eye = np.eye(size, dtype=np.int64)
    array = np.column_stack((matrix, eye))
    for j in range(size):
        pivot = next((i for i in range(j, size) if array[i, j]), None)
        if pivot is None:
            return None
        array[[j, pivot]] = array[[pivot, j]]
        for i in range(size):
            if i != j and array[i, j]:
                array[i] ^= array[j]
    inv = array[:, size:]
    assert np.array_equal((matrix @ inv) % 2, eye)
    return inv


def unlabeled_bases(size):
    """Enumerate every simple graph up to permutation, keeping invertible ones."""
    pairs = list(combinations(range(size), 2))
    edges = np.arange(len(pairs))
    index = np.zeros((size, size), dtype=np.int64)
    for j, (a, b) in enumerate(pairs):
        index[a, b] = index[b, a] = j
    actions = np.array([[index[p[a], p[b]] for a, b in pairs]
                        for p in permutations(range(size))])
    seen = set()
    for code in range(1 << len(pairs)):
        if code in seen:
            continue
        seen.update(((code >> actions) & 1) @ (1 << edges))
        base = (code >> index) & 1
        np.fill_diagonal(base, 0)
        inv = inverse_mod_two(base)
        if inv is not None:
            yield code, base, inv
    assert len(seen) == 1 << len(pairs)


def exact_atoms(graph, indices, multiplicities):
    """Group equal rows and weight each possible sign sum by its binomial count."""
    small = graph[np.ix_(indices, indices)]
    choices = [range(-m, m + 1, 2) for m in multiplicities]
    signs = np.array(list(product(*choices)), dtype=np.int64)
    weights = np.ones(len(signs), dtype=np.int64)
    for j, m in enumerate(multiplicities):
        binomial = np.array([comb(int(m), k) for k in range(m + 1)])
        weights *= binomial[(signs[:, j] + m) // 2]
    q = ((signs @ small) * signs).sum(axis=1) // 2
    atoms = Counter()
    for value, weight in zip(q.tolist(), weights.tolist()):
        atoms[value] += weight
    assert sum(atoms.values()) == 1 << len(graph)
    return atoms


def can_descend(neighborhoods, sizes, x):
    """Can first visits be ordered so all neighbor sums are zero when visited?

    At a first visit to i, an adjacent j has already flipped exactly when
    the first visit to j preceded i. Maintain y as the class sums with each
    previously visited crossing flipped, and a as the remaining counts.
    Sum on unvisited members of class i is (x[i]+y[i])/2.
    """
    @lru_cache(None)
    def recurse(a, y):
        if not any(a):
            return True
        for i,N in enumerate(neighborhoods):
            if not a[i] or sum(y[j] for j in N):
                continue
            b = a[:i] + (a[i]-1,) + a[i+1:]
            for sign in (-1, 1):
                if (x[i]+y[i])*sign > -2*a[i]:
                    v = y[:i] + (y[i]-2*sign,) + y[i+1:]
                    if recurse(b,v):
                        return True
        return False
    result = recurse(sizes,x)
    recurse.cache_clear()
    return result


def check_origin(small, sizes, modal):
    N = [tuple(i for i,b in enumerate(row) if b) for row in small]
    edges = [(i,j) for i,j in combinations(range(len(N)),2) if small[i,j]]
    # Every descending assignment has Q=modal, so this level contains the unknot.
    for x in product(*(range(-m,m+1,2) for m in sizes)):
        if sum(x[i]*x[j] for i,j in edges) != modal:
            assert not can_descend(N,sizes,x), (small,sizes,x)


def unknot_count(small, sizes):
    """Product over components of max(2n, 2^(1+alpha of a neighborhood))."""
    remaining=set(range(len(small)))
    factors=[]
    while remaining:
        seen=set()
        stack=[remaining.pop()]
        while stack:
            i=stack.pop()
            seen.add(i)
            more={j for j in remaining if small[i,j]}
            remaining-=more
            stack.extend(more)
        n=sum(sizes[i] for i in seen)
        best=2*n
        for i in seen:
            neighbors=[j for j in seen if small[i,j]]
            for k in range(1,len(neighbors)+1):
                for subset in combinations(neighbors,k):
                    if not any(small[j,h] for j,h in combinations(subset,2)):
                        best=max(best,1<<(1+sum(sizes[j] for j in subset)))
        factors.append(best)
    return prod(factors)


def idempotent_completion(graph):
    """Determine whether A+D is idempotent for some diagonal D over F2."""
    square = graph @ graph % 2
    if (square * (1-graph)).any():
        return False
    color = {}
    for i in range(len(graph)):
        if i in color:
            continue
        color[i] = 0
        stack = [i]
        while stack:
            j = stack.pop()
            for k in np.flatnonzero(graph[j]):
                need = color[j] ^ 1 ^ int(square[j,k])
                if k in color:
                    if color[k] != need:
                        return False
                else:
                    color[k] = need
                    stack.append(k)
    return True


def verify(rank):
    binary = (np.arange(2**rank)[:, None] >> np.arange(rank)) & 1
    linear = (np.arange(4**rank)[:, None] >> (2 * np.arange(rank))) & 3
    linear_values = linear @ binary.T
    shifts = np.array([((linear + v) % 4) @ (4**np.arange(rank)) for v in binary])
    nodes, final, margins = Counter(), Counter(), Counter()
    accepted = 0
    base_count = 0

    def search(columns, upper):
        nonlocal accepted
        depth = len(columns)
        n = rank + depth
        assert n <= 24   # Overflow guard. Reaching a larger node fails the run.
        nodes[depth] += 1

        # Rank forces the lower-right block by the Schur complement over F_2.
        vectors = binary[list(columns)]
        tail = (vectors @ inv @ vectors.T) % 2
        graph = np.block([[base, vectors.T], [vectors, tail]])
        # Use completion only for this terminal, never to prune future extensions.
        if idempotent_completion(graph):
            _, indices, mult = np.unique(graph, axis=0, return_index=True,
                                         return_counts=True)
            if max(mult) < 15:
                accepted += 1
                atoms = exact_atoms(graph, indices, mult)
                half = 1 << (n - 1)
                if max(atoms.values()) >= half:
                    value, top = atoms.most_common(1)[0]
                    small = graph[np.ix_(indices,indices)]
                    sizes = tuple(map(int,mult))
                    check_origin(small,sizes,value)
                    count = unknot_count(small,sizes)
                    assert count <= top and top - count < half
                    assert all(v < half for z,v in atoms.items() if z != value)
                    final[n] += 1
                    margins[count - (top - half)] += 1

        # Insert an arbitrary nonzero new column in nondecreasing order.
        # M_new(l) = M(l) + M(l+v) still permits an independent target
        # for every external setting. The normalized maximum cannot rise.
        start = columns[-1] if columns else 1
        children = upper + upper[shifts[start:]]
        for offset in np.flatnonzero(children.max(axis=1) >= (1 << n)):
            v = start + int(offset)
            if columns.count(v) < 14:   # larger twins handled analytically
                search(columns + (v,), children[offset])

    for code, base, inv in unlabeled_bases(rank):
        base_count += 1
        quadratic = ((binary @ base) * binary).sum(axis=1) // 2
        residues = (linear_values + quadratic) % 4
        initial = np.maximum.reduce([(residues == c).sum(axis=1) for c in range(4)])
        if max(initial) >= 1 << (rank - 1):
            search((), initial)

    counts = [nodes[i] for i in range(max(nodes) + 2)]
    print(f"rank {rank}, invertible basis types {base_count}")
    print("surviving nodes by depth, including first empty depth", counts)
    print("terminals tested for exact atom sizes", accepted)
    print("large-atom certificates by graph size", dict(sorted(final.items())))
    print("minimum certified margin", min(margins))
    print("total certificates", sum(final.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the verification assertions.")
    verify(4)
    verify(6)
    print("All checks passed.")

