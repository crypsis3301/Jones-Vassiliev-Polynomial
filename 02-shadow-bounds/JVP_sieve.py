#!/usr/bin/env python3
"""Exact finite check for the rank-four and rank-six parts of the shadow bound.

Run with Python 3 and NumPy. No input files or knot tables are required.
All calculations are integer. Do not use python -O because checks use assert.

A is the adjacency matrix of the interlacement graph after isolated chords
have been removed. The conditional sieve uses crossing bits, and the final
check counts exact atoms in signs. It constructs an unknot certificate using
opposite-sign pairs with equal neighborhoods outside the pair. The underlying
flype and cancellation lemma, the large multiplicity bound, and the remaining
ranks are mathematical arguments outside this finite computation.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb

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


def cancellation_certificate(graph):
    """Repeatedly delete isolated vertices and a pair identical off the pair.

    Opposite signs cancel all external contributions and leave -A[i,j].
    Each such constraint divides the guaranteed unknot count by two.
    """
    pairs = []
    value = 0
    current = list(range(len(graph)))
    while current:
        current = [i for i in current if any(graph[i, j] for j in current)]
        if not current:
            break
        for i, j in combinations(current, 2):
            if all(graph[i, k] == graph[j, k] for k in current if k not in (i, j)):
                pairs.append((i, j))
                value -= int(graph[i, j])
                current.remove(i)
                current.remove(j)
                break
        else:
            raise AssertionError(("irreducible graph", graph))
    return value, pairs


def verify(rank):
    binary = (np.arange(2**rank)[:, None] >> np.arange(rank)) & 1
    linear = (np.arange(4**rank)[:, None] >> (2 * np.arange(rank))) & 3
    linear_values = linear @ binary.T
    shifts = np.array([((linear + v) % 4) @ (4**np.arange(rank)) for v in binary])
    nodes, final, pairs_used = Counter(), Counter(), Counter()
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
        # For a plane curve, diagonal entries of A^2 and entries at
        # nonedges are even. The second test never prunes later extensions.
        if not ((graph @ graph) * (1 - graph) % 2).any():
            _, indices, mult = np.unique(graph, axis=0, return_index=True,
                                         return_counts=True)
            if max(mult) < 15:
                accepted += 1
                atoms = exact_atoms(graph, indices, mult)
                half = 1 << (n - 1)
                if max(atoms.values()) >= half:
                    value, pairs = cancellation_certificate(graph)
                    residual = atoms.copy()
                    residual[value] -= 1 << (n - len(pairs))
                    assert residual[value] >= 0
                    assert max(residual.values()) < half, (code, columns, pairs, atoms)
                    final[n] += 1
                    pairs_used[len(pairs)] += 1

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
    print("certificates by number of opposite pairs", dict(sorted(pairs_used.items())))
    print("total certificates", sum(final.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the verification assertions.")
    verify(4)
    verify(6)
    print("All checks passed.")

