#!/usr/bin/env python3
"""Finite tests for the fixed-shadow Fourier list obstruction.

Python 3.10+, standard library. Keep JVP_layer_check.py and
JVP_layer_fibers.py beside this file. Integers and F5 are used for
the rank and counting tests. Phase comparisons use complex floats.
"""
from collections import Counter
from cmath import exp
from itertools import combinations, product
from math import comb, cos, pi
from random import Random

from JVP_layer_check import rank_mod5
from JVP_layer_fibers import BLOCKS, check_blocks, graph, layer, require

RHO = cos(pi / 10)
OMEGA = exp(2j * pi / 5)


def examples(r):
    for w in product(BLOCKS, repeat=r):
        yield sum(w, ()) + (1, 1)


def index_sets(r):
    return [
        (tuple(range(3, 6*r, 6)), tuple(range(1, 6*r, 6))),
        (tuple(range(4, 6*r, 6)), tuple(range(2, 6*r, 6))),
        (tuple(range(6, 6*r, 6)), tuple(range(1, 6*(r-1), 6))),
    ]


def triangles(signs, graph_rows):
    r = (len(signs)-2)//6
    return tuple(tuple(tuple(signs[i] * signs[j] * int(j in graph_rows[i])
                             for j in J) for i in I)
                 for I, J in index_sets(r))


def signature(signs):
    r = (len(signs)-2)//6
    x, y, z = (signs[i:6*r:6] for i in range(3))
    return (tuple(-a*b for a, b in zip(x, y, strict=True))
            + tuple(-b*c for b, c in zip(y, z, strict=True))
            + tuple(a*b for a, b in zip(x[1:], y[:-1], strict=True)))


def check_triangles():
    count = pairs = 0
    for r in range(1, 21):
        n = 6*r+2
        graph_rows = graph(n)  # trace the braid and read its Gauss word
        for I, J in index_sets(r):
            require(not set(I).intersection(J), "disjoint indices")
            require(all((j in graph_rows[i]) == (b <= a)
                        for a, i in enumerate(I) for b, j in enumerate(J)),
                    "triangle", r)
        if r > 5:
            continue
        multiplicity = Counter()
        data = []
        for signs in examples(r):
            require(sum(signs) == 2, "writhe")
            blocks = triangles(signs, graph_rows)
            diag = tuple(row[j] for m in blocks for j, row in enumerate(m))
            require(diag == signature(signs), "diagonal", signs)
            multiplicity[diag] += 1
            data.append((diag, blocks))
            count += 1
        require(sum(multiplicity.values()) == 6**r, "family size")
        require(set(multiplicity.values()) == {2}, "twofold signature")
        if r > 3:
            continue
        for (sig1, b1), (sig2, b2) in combinations(data, 2):
            distance = sum(x != y for x, y in zip(sig1, sig2, strict=True))
            ranks = [rank_mod5([[(x-y) % 5 for x, y in zip(u, v, strict=True)]
                                for u, v in zip(m, n1, strict=True)])
                     for m, n1 in zip(b1, b2, strict=True)]
            require(3*max(ranks) >= distance, "rank distance", r)
            pairs += 1
    print(f"Three triangles on 20 shadows, {count} signatures and {pairs} "
          "pairwise signed rank comparisons.")


def verify_rank_ball(M):
    r = len(M)
    ranks = Counter()
    for y in product((-1, 1), repeat=r):
        N = [[((y[i] if i == j else 0) - M[i][j]) % 5 for j in range(r)]
             for i in range(r)]
        ranks[rank_mod5(N)] += 1
    for d in range(r+1):
        require(sum(ranks[j] for j in range(d+1))
                <= sum(comb(r, j) for j in range(d+1)), "minor bound", M, d)
    return ranks


def check_rank_ball():
    count = 0
    for r in (1, 2):
        for entries in product(range(5), repeat=r*r):
            verify_rank_ball([entries[i*r:i*r+r] for i in range(r)])
            count += 1
    rng = Random(20261222)
    for r in range(3, 9):
        I = [[int(i == j) for i in range(r)] for j in range(r)]
        ranks = verify_rank_ball(I)
        require(all(ranks[d] == comb(r, d) for d in range(r+1)), "sharpness")
        for _ in range(20):
            verify_rank_ball([[rng.randrange(5) for _ in range(r)]
                              for _ in range(r)])
            count += 1
    print(f"Rank-ball checks on {count} comparison matrices plus equality "
          "at six identity matrices.")


def check_phases():
    # The independent bracket routine verifies the direct eight-crossing
    # evaluations. The fourteen-crossing layer is evaluated by signed cuts.
    checks = 0
    for r in (1, 2):
        n = 6*r+2
        k = (n-1)//2
        L = 2**n / comb(n, k)
        graph_rows = graph(n)
        masks = list(map(frozenset, combinations(range(n), k)))
        signs = list(examples(r))
        laws = []
        sig = []
        for w in signs:
            law = tuple((4*sum(w[i]*w[j] for i in S
                               for j in graph_rows[i]-S)) % 5 for S in masks)
            if r == 1:
                require(law == tuple(x % 5 for x in layer(w)), "direct bracket")
            laws.append(law)
            sig.append(signature(w))
        hist = [[Counter((a-b) % 5 for a, b in zip(x, y, strict=True))
                 for y in laws] for x in laws]
        for t in (1, 2, 3, 4):
            for i,row in enumerate(hist):
                inner = []
                for j,values in enumerate(row):
                    norm = abs(sum(m*OMEGA**(v*t) for v,m in values.items()))/len(masks)
                    distance = sum(x != y for x,y in zip(sig[i],sig[j],strict=True))
                    require(norm <= L*RHO**(distance/3)+1e-10, "phase bound")
                    inner.append(norm)
                    checks += 1
                for q in (1, 2, 4, 8):
                    require(sum(v**q for v in inner)
                            <= 2*L**q*(1+RHO**(q/3))**(3*r-1)+1e-9,
                            "tensor Gram row", r, t, i, q)
    print(f"Checked {checks} phase inner products and tensor Gram row sums "
          "at four tensor powers.")


if __name__ == "__main__":
    check_blocks()
    check_triangles()
    check_rank_ball()
    check_phases()
