#!/usr/bin/env python3
"""Finite tests for Agreement with unknot profiles under connected sum.

Python 3.10+, standard library. Keep JVP_layer_check.py in this directory.
All histograms, rank checks and numerical margin tests use exact integers
or fractions. Only the illustrative Fourier comparisons use complex floats.
"""
from collections import Counter
from cmath import exp
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, cos, pi
from random import Random
from JVP_layer_check import (bracket_states, check, jones, quadratic, rank_mod5,
                             signed_edges, edges)


def bin_tail(n, p, j):
    return sum(comb(n, k) * p**k * (1-p)**(n-k) for k in range(j, n+1))


def margins():
    a = F(17, 64)*bin_tail(40, F(1, 4), 3)
    b = F(39, 89)*bin_tail(12, F(1, 2), 3)*F(5, 8)
    check(min(a, b) > F(13, 50))
    print("Limits for the two contradictions:", float(a), float(b))
    for n in range(5, 1000):
        k = (n-1)//2
        check((n-2*k) % 5 != 0)
    for p in (5, 7, 11):
        check(len({d % p for d in range(-2, 3)}) == 5)


def matrix(word, signs):
    n = len(signs)
    a = [[0]*n for _ in signs]
    for (i, j), b in zip(edges(n), signed_edges(tuple(word), signs), strict=True):
        a[i][j] = a[j][i] = b
    return a


def fourier(rng):
    # Exhaust the 2 x 2 matrices and all conditioning subsets for the
    # largest-atom bound for N(y-y'). Then check actual quadratic phases.
    ys = list(product(range(2), repeat=2))
    checks = 0
    for a, b, c, d in product(range(5), repeat=4):
        if (a*d-b*c) % 5 == 0:
            continue
        freq = Counter(((a*(i-k)+b*(j-l)) % 5, (c*(i-k)+d*(j-l)) % 5)
                       for (i,j), (k,l) in product(ys, repeat=2))
        for subset in [(), (0,), (1,), (0, 1)]:
            check(sum(n for z, n in freq.items()
                      if all(z[i] == 0 for i in subset)) <= 16//(2**len(subset)))
            checks += 1
    count = 0
    for r in range(1, 6):
        n = 2*r
        for _ in range(6):
            # Invertible triangular mixed matrix over F5.
            m = {(i,j): rng.randrange(5) for i, j in edges(n)}
            for i in range(r):
                for j in range(i+1):
                    m[i,r+j] = rng.randrange(1,5) if j == i else 0
            linear = [rng.randrange(5) for _ in range(n)]
            hist = Counter()
            for x in product(range(2), repeat=n):
                value = sum(v*x[i]*x[j] for (i,j),v in m.items())
                value += sum(s*t for s,t in zip(linear,x,strict=True))
                hist[sum(x), value % 5] += 1
            for t in range(1,5):
                for theta in (0, 0.15, 0.75, 2.9):
                    z = sum(f*exp(1j*(theta*w+2*pi*t*v/5))
                            for (w,v),f in hist.items())/(2**n)
                    check(abs(z) <= cos(pi/10)**r + 1e-10)
                    count += 1
    print(f"Fourier: {checks} pivot probability tests and {count} phase tests.")


def pivots(rng):
    # Greedily extend a nonsingular disjoint minor. Its maximality under
    # bordering suffices for the Schur identity, even without global maximality.
    count = 0
    for n in range(5, 19):
        for _ in range(18):
            w = list(range(n))*2
            rng.shuffle(w)
            m = matrix(w, [rng.choice((-1, 1)) for _ in range(n)])
            rng.shuffle(w)
            d = matrix(w, [rng.choice((-1, 1)) for _ in range(n)])
            m = [[(m[i][j]-d[i][j]) % 5 for j in range(n)] for i in range(n)]
            rem = set(range(n))
            residual = [row[:] for row in m]
            I, J = [], []
            while True:
                ij = next(((i,j) for i in rem for j in rem
                           if i != j and residual[i][j]), None)
                if ij is None:
                    break
                i, j = ij
                I.append(i)
                J.append(j)
                rem.difference_update({i,j})
                v = pow(residual[i][j], -1, 5)
                for x in rem:
                    for y in rem:
                        residual[x][y] = (residual[x][y] -
                                          v*residual[x][j]*residual[i][y]) % 5
            r = len(I)
            check(rank_mod5([[m[x][y] for y in J] for x in I]) == r)
            for x in rem:
                for y in rem:
                    if x != y:
                        check(rank_mod5([[m[u][v] for v in J+[y]]
                                         for u in I+[x]]) == r)
                        count += 1
    check(count > 0)
    print(f"Schur complements: {count} ordered disjoint border checks.")


def two_arcs():
    # Anchor chords (0,12) and (6,18). U=(0,6) union (12,18).
    def meets(c, d):
        a,b = c
        i,j = d
        return int((a < i < b) != (a < j < b))
    left, right = (0,12), (6,18)
    G, H = set(range(1,6)), set(range(13,18))
    inside = G | H
    avail = set(range(24)) - {0, 6, 12, 18}
    outside = avail-inside
    for c in combinations(sorted(avail),2):
        check((meets(c,left)^meets(c,right)) == len(set(c)&inside) % 2)
    count = 0
    for j in combinations(sorted(inside),2):
        spans = int(len(set(j)&G) == 1)
        for k in combinations(sorted(outside),2):
            check(meets(j,k) == spans*meets(left,k))
            count += 1
    print(f"Two-arc confinement: {count} inside/outside pairs.")


def transitions(rng):
    # Choose one chord per occupied pair of gaps. The linear rank lemma
    # orders by the second endpoints. Test every red/blue gap coloring.
    total = 0
    for t in range(3, 10):
        for _ in range(6):
            chosen = [a for a in combinations(range(t),2) if rng.randrange(5)]
            parts = [[] for _ in range(t)]
            for i,(a,b) in enumerate(chosen):
                parts[a].append(i)
                parts[b].append(i)
            for gap in parts:
                rng.shuffle(gap)
            word = tuple(x for part in parts for x in part)
            M = matrix(word, (1,)*len(chosen))
            order = [x for j,part in enumerate(parts) for x in part if chosen[x][1]==j]
            pairs = [(x,y) for x,y in zip(order,order[1:])
                     if chosen[x][1] == chosen[y][1]]
            count = 0
            for red in product((False, True),repeat=t):
                rows = {x for x in order if red[chosen[x][0]]}
                cols = [x for x in order if x not in rows and not red[chosen[x][1]]]
                leading = []
                for x,y in pairs:
                    if x not in rows or y not in cols:
                        continue
                    count += 1
                    z = next((u for u in order[order.index(x)+1:]
                              if chosen[x][0] == chosen[u][0]), None)
                    if z is None:
                        continue
                    v = [M[x][u]-M[z][u] for u in cols]
                    check(next((u for u,a in zip(cols,v,strict=True) if a),None)==y)
                    leading.append(v)
                check(rank_mod5(leading) == len(leading))
                check(rank_mod5([[M[i][j] for j in cols] for i in rows]) >= len(leading))
                total += 1
            check(8*count == len(pairs)*(2**t))
    print(f"Gap transitions: {total} colorings with triangular rank checks.")


def triple_layer(lengths):
    """Counts by weight and signed cut mod five, after parallel tripling.

    Across distinct boxes every edge is present. Within each box the
    original vertices are independent, and each becomes a 3-clique.
    """
    global_dp = Counter({(0,0,0):1})
    writhe = 0
    for length in lengths:
        s = 1 if length > 0 else -1
        triple = Counter()
        for x,y,z in product((0,1), repeat=3):
            u = s*(x-y+z)
            triple[x+y+z, u, u*(s-u)] += 1
        local = Counter({(0,0,0):1})
        for _ in range(abs(length)):
            nxt = Counter()
            for (w,u,c),a in local.items():
                for (k,t,v),b in triple.items():
                    nxt[w+k,(u+t)%5,(c+v)%5] += a*b
            local = nxt
        nxt = Counter()
        for (w,u,c),a in global_dp.items():
            for (k,t,v),b in local.items():
                delta = u*(length-t)+t*(writhe-u)
                nxt[w+k,(u+t)%5,(c+v+delta)%5] += a*b
        writhe += length
        global_dp = nxt
    hist = Counter()
    for (k,u,c),v in global_dp.items():
        hist[k, (4*c)%5] += v  # 3/2 modulo 5, omitting central constant
    return hist


def connected_sums():
    # Cross-check the counting recurrence on a tripled trefoil.
    tri = triple_layer((1,1,1))
    mat = matrix(tuple(range(9))*2, (1,-1,1)*3)
    brute = Counter()
    for x in product((0,1), repeat=9):
        v = sum(mat[i][j] for i,j in edges(9) if x[i] != x[j])
        brute[sum(x),(4*v)%5] += 1
    check(brute == tri)
    # Three odd antiparallel boxes 5,7,-3 give a determinant-one knot.
    w = tuple(range(15))+tuple(range(4,-1,-1))+tuple(range(11,4,-1))+(14,13,12)
    v = jones(bracket_states(w),(1,)*12+(-1,)*3)
    check(v != {0:1} and abs(sum(a*(-1)**(j%2) for j,a in v.items()))==1)
    check(quadratic(v)==0 and sum(j**3*a for j,a in v.items())==6*36)
    hist = triple_layer((5,7,-3))
    total = Counter({(0,0):1})
    print("Exact 45m-crossing middle-layer counts against curls:")
    for m in range(1,9):
        nxt = Counter()
        for (w,a),na in total.items():
            for (k,b),nb in hist.items():
                nxt[w+k,(a+b)%5] += na*nb
        total = nxt
        n = 45*m
        check(all(sum(total[j,a] for a in range(5))==comb(n,j) for j in range(n+1)))
        k = (n-1)//2
        row = tuple(total[k,a] for a in range(5))
        check(sum(row) == comb(n,k))
        if m in (1,2,4,8):
            print(m, row, "maximum deviation", float(max(
                abs(F(v,comb(n,k))-F(1,5)) for v in row)))


if __name__ == "__main__":
    rng = Random(20261222)
    margins()
    fourier(rng)
    pivots(rng)
    two_arcs()
    transitions(rng)
    connected_sums()
