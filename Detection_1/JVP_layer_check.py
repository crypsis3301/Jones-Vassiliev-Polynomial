#!/usr/bin/env python3
"""Finite checks for the single-layer Jones measurement theorem.

Run with Python 3.10+ and the standard library. No knot tables are used.
The signed chord graph and the normalized Kauffman bracket are computed
independently. The examples of ambiguity and sharpness concern recovery
of a labelled matrix. Neither gives a counterexample to unknot detection.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from random import Random


def check(condition, *details):
    if not condition:
        raise AssertionError(details)


def edges(n):
    return tuple(combinations(range(n), 2))


def layer(n, k):
    return (frozenset(s) for s in combinations(range(n), k))


def cut_row(pairs, subset):
    return [int((a in subset) != (b in subset)) for a, b in pairs]


def dot(v, w):
    return sum(a*b for a, b in zip(v, w, strict=True))


def rank_mod5(rows):
    """Incremental exact row reduction over the five-element field."""
    basis = {}
    for row in rows:
        v = list(row)
        for j, x in enumerate(v):
            if not x:
                continue
            if j not in basis:
                unit = pow(x, -1, 5)
                basis[j] = [(unit*a) % 5 for a in v]
                break
            b = basis[j]
            for t in range(j, len(v)):
                v[t] = (v[t] - x*b[t]) % 5
    return len(basis)


def check_layer_ranks():
    layers = 0
    for n in range(5, 16):
        pairs = edges(n)
        k = (n-1)//2
        for size in sorted({k, n//2}):
            observed = rank_mod5(cut_row(pairs, s) for s in layer(n, size))
            # At exact balance the kernel consists of arrays a_i+a_j
            # subject to size * sum(a_i) = 0. Otherwise only a constant
            # array can survive, when its cut size vanishes modulo five.
            nullity = (n-int(size % 5 != 0) if 2*size == n
                       else int(size*(n-size) % 5 == 0))
            check(observed == len(pairs)-nullity, "rank", n, size, observed)
            layers += 1
    for n in range(5, 1001):
        k = (n-1)//2
        check(16*k*(k-1)*(n-k)*(n-k-1) >= n*(n-1)*(n-2)*(n-3),
              "contrast bound", n)
    print(f"Cut ranks: {layers} exact layers for 5 <= n <= 15. "
          "Four-index inequality through n = 1000.")


def occurrences(word):
    n = len(word)//2
    check(len(word) == 2*n and Counter(word) == Counter({i: 2 for i in range(n)}),
          "paired word", word)
    return tuple((word.index(i), word.index(i, word.index(i)+1)) for i in range(n))


def face_count(word, rotation):
    """Face cycles of an oriented 4-valent rotation system.

    The darts at visit t are 2t (incoming), 2t+1 (outgoing). Opposite
    darts are paired by traversal. A uniform reversal of rotations
    merely reflects the oriented sphere.
    """
    N = 2*len(word)
    around = [None]*N
    for (a, b), sign in zip(occurrences(word), rotation, strict=True):
        cycle = [2*a, 2*b, 2*a+1, 2*b+1]
        if sign < 0:
            cycle.reverse()
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            around[x] = y
    unseen = set(range(N))
    faces = 0
    while unseen:
        faces += 1
        p = next(iter(unseen))
        while p in unseen:
            unseen.remove(p)
            # Across an edge, then around the next vertex.
            p = around[(p+1 if p % 2 else p-1) % N]
    return faces


def signed_edges(word, signs):
    pos = occurrences(word)
    values = []
    for i, j in edges(len(pos)):
        a, b = pos[i]
        c, d = pos[j]
        alt = (a < c < b) != (a < d < b)
        values.append(int(alt)*signs[i]*signs[j])
    return values


def bracket_states(word):
    """For each smoothing mask compute the number of unmarked circles.

    Arc t runs from visit t to t+1. Smoothing 0 is oriented.
    """
    pos = occurrences(word)
    for mask in product((0, 1), repeat=len(pos)):
        labels = list(range(len(word)))
        for (a, b), reverse in zip(pos, mask):
            if reverse:
                pairs = ((a-1, b-1), (a, b))
            else:
                pairs = ((a-1, b), (a, b-1))
            for x, y in pairs:
                old, new = labels[x], labels[y]
                labels = [new if i == old else i for i in labels]
        yield tuple(1-2*x for x in mask), len(set(labels))-1


def jones(states, signs):
    """Normalized bracket (-A^3)^(-w)<D> in q=A^(-4)."""
    w = sum(signs)
    result = Counter()
    for state, t in states:
        power = dot(state, signs) - 3*w + 2*t
        check(power % 4 == 0, "fractional knot power", power, signs)
        factor = -1 if (w+t) % 2 else 1
        for j in range(t+1):
            result[j-power//4] += factor*comb(t, j)
    return {j: x for j, x in result.items() if x}


def quadratic(poly):
    val = sum(a*j*j for j, a in poly.items())
    check(val % 2 == 0, "nonintegral quadratic coefficient", poly)
    return val//2


def diagram(word, rotation, signs):
    n = len(signs)
    check(face_count(word, rotation) == n+2, "nonspherical word", word)
    states = tuple(bracket_states(word))
    matrix = signed_edges(word, signs)
    pairs = edges(n)
    center = jones(states, signs)
    values = {}
    for k in range(n+1):
        for switch in layer(n, k):
            new_signs = [s if i not in switch else -s for i, s in enumerate(signs)]
            poly = jones(states, new_signs)
            delta = quadratic(poly)-quadratic(center)
            weight = dot(matrix, cut_row(pairs, switch))
            check(2*delta == 3*weight, "bracket / cut", word, switch, poly)
            values[switch] = quadratic(poly)
    return center, matrix, values


def check_diagrams():
    # Positive trefoil calibration.
    v, _, _ = diagram((0, 1, 2)*2, (1, -1, 1), (1, 1, 1))
    check(v == {1: 1, 3: 1, 4: -1}, "trefoil", v)

    # Sharpness: a descending realization of K_2,2 and four isolated curls.
    word = (0, 1, 2, 3, 1, 0, 3, 2)
    descent = (1, -1, -1, 1)
    v, b, f = diagram(word, descent, descent)
    u, c, g = diagram((0, 0, 1, 1, 2, 2, 3, 3), (1,)*4, (1,)*4)
    check(v == u == {0: 1} and b != c, "sharpness centers", v, u)
    for S, value in f.items():
        x = [int(i in S) for i in range(4)]
        check(value-g[S] == 3*(x[0]-x[1])*(x[2]-x[3]), "sharpness", S)
    for n in range(5, 17):
        k = (n-1)//2
        bad = sum((f[S & set(range(4))]-g[S & set(range(4))]) % 5 != 0
                  for S in layer(n, k))
        check(bad == 4*comb(n-4, k-2), "padded distance", n, bad)

    # An exact half-layer collision under a relabelling of a Jones unit.
    word = (0, 1, 2, 0, 3, 4, 5, 3, 1, 2, 4, 5)
    rotation = (-1, 1, -1, 1, -1, 1)
    signs = (1, 1, 1, 1, -1, -1)
    perm = (3, 1, 2, 0, 4, 5)
    v, b, f = diagram(word, rotation, signs)
    u, c, g = diagram(tuple(perm[t] for t in word), tuple(rotation[i] for i in perm),
                      tuple(signs[i] for i in perm))
    a = [1, 0, 0, -1, 0, 0]
    check(v == u == {0: 1} and b != c, "balanced centers", v, u)
    check([x-y for x, y in zip(b, c)] == [a[i]+a[j] for i, j in edges(6)],
          "balanced kernel")
    check(all(f[S] == g[S] for S in layer(6, 3)), "balanced collision")
    check(any((f[S]-g[S]) % 5 for S in layer(6, 2)), "near-half separation")
    print("Bracket: 168 switch evaluations on five labelled examples. "
          "Balanced collision and sharpness with curls verified.")


def check_bipartite():
    # For K_{2,n-2}, the word is 0 1 A 1 0 rev(A), A = 2,3,...,n-1.
    # The signed array is a_i+a_j, with a=(1,-1,0,...,0).
    # An edgeless curl shadow has all cuts zero.
    for n in range(4, 11, 2):
        big = tuple(range(2, n))
        word = (0, 1) + big + (1, 0) + big[::-1]
        rotation = (1, -1) + tuple((-1)**(i+1) for i in big)
        signs = (1, -1) + (1,)*(n-2)
        pairs = edges(n)
        check(face_count(word, rotation) == n+2, "bipartite faces", n)
        check(jones(tuple(bracket_states(word)), signs) == {0: 1},
              "bipartite center", n)
        b = signed_edges(word, signs)
        a = (1, -1) + (0,)*(n-2)
        check(b == [a[i]+a[j] for i, j in pairs], "bipartite array", n)
        for size in range(n+1):
            for S in layer(n, size):
                check(dot(b, cut_row(pairs, S)) == (n-2*size)*sum(a[i] for i in S),
                      "bipartite cut", n, S)
    print("Bipartite ambiguity: exact centers and all cuts for n = 4, 6, 8, 10.")


def check_cube():
    # Test the auxiliary constants in the asymptotic support estimate.
    for t, p, threshold in ((40, Fraction(1, 4), Fraction(16, 17)),
                            (12, Fraction(1, 2), Fraction(4, 5))):
        probability = 1-sum(comb(t, j)*p**j*(1-p)**(t-j) for j in range(3))
        check(probability > threshold, "packing threshold", t, probability)
    x3 = list(product((0, 1), repeat=3))
    for slopes in product(range(1, 5), repeat=3):
        atoms = Counter(dot(x, slopes) % 5 for x in x3)
        check(max(atoms.values()) <= 3, "affine support", slopes)

    # Sample six-bit quadratics with a fixed three-edge matching.
    # All constants are covered by taking the most frequent value.
    x6 = list(product((0, 1), repeat=6))
    pairs = edges(6)
    features = [tuple(x) + tuple(x[i]*x[j] for i, j in pairs) for x in x6]
    rng = Random(1729)
    for _ in range(1024):
        coeff = [rng.randrange(5) for _ in range(6+len(pairs))]
        for edge in ((0, 1), (2, 3), (4, 5)):
            coeff[6+pairs.index(edge)] = rng.randrange(1, 5)
        atoms = Counter(dot(row, coeff) % 5 for row in features)
        check(max(atoms.values()) <= 64-17, "quadratic support", coeff)
    print("Cube estimates: 2 exact tails, 64 affine slope triples and "
          "1024 seeded quadratic samples.")


def check_predictions():
    """Match layer agreement counts by enumeration and polynomial convolution."""
    count = 0
    for m in range(1,7):
        k = (3*m-1)//2
        triples = tuple(7 << (3*i) for i in range(m))
        for d in range(m+1):
            observed = Counter()
            for S in combinations(range(3*m), k):
                mask = sum(1 << i for i in S)
                diff = 0
                for j in range(d):
                    b = (mask & triples[j]) >> (3*j)
                    diff += -3*((b in (1,6))-(b in (2,5)))
                observed[diff % 5] += 1
            # Local factor for unequal choices is 1+(1+x^3+x^(-3))(z+z^2)+z^3.
            poly = Counter({(0,0):1})
            for j in range(m):
                nxt = Counter()
                for (weight,residue), value in poly.items():
                    for h in range(4):
                        changes = (0,-3,3) if j < d and h in (1,2) else (0,)*comb(3,h)
                        for t in changes:
                            nxt[weight+h,(residue+t)%5] += value
                poly = nxt
            check(all(observed[a]==poly[k,a] for a in range(5)), "convolution",m,d)
            count += 1
    for n in range(3,10):
        # Exact span of all curl-padded three-crossing decoys in the
        # nonadaptive decision lower bound.
        pairs = edges(n)
        rows = []
        for block in combinations(range(n),3):
            for i in block:
                rows.append([(-1 if i in e else 1) if set(e)<=set(block) else 0
                             for e in pairs])
        check(rank_mod5(rows)==len(pairs), "decoy span", n)
    print(f"Prediction: {count} exact agreement histograms, "
          "seven mod-five spanning checks.")


if __name__ == "__main__":
    check_layer_ranks()
    check_diagrams()
    check_bipartite()
    check_cube()
    check_predictions()
