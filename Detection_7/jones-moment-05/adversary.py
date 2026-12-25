#!/usr/bin/env python3
"""Exact small checks. Run python3 -IB adversary.py with jones-moment-04 adjacent."""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("assertions required")
spec = spec_from_file_location("cuts", Path(__file__).resolve().parents[1] /
                               "jones-moment-04" / "check_cuts.py")
cuts = module_from_spec(spec)
spec.loader.exec_module(cuts)
cuts.p, cuts.iota, cuts.scale, cuts.cases = 2, 1, (1, 1), set()


def cube(n, edges, pins):
    smooth = {s: cuts.smoothing(s, edges, pins) for s in cuts.bits(n)}
    basis = {x for _, _, v in smooth.values() for x in v}
    d = {}
    for s, source in smooth.items():
        if source[2]:
            for j, val in enumerate(s):
                if not val:
                    dest = smooth[s[:j] + (1,) + s[j+1:]]
                    if dest[2]:
                        d.update(cuts.saddle(source, dest, j))
    return smooth, basis, d


def rank(entries):
    vectors = Counter()
    for i, j in entries:
        vectors[j] ^= 1 << i
    pivots = {}
    for v in vectors.values():
        while v:
            k = v.bit_length()
            if k not in pivots:
                pivots[k] = v
                break
            v ^= pivots[k]
    return len(pivots)


def bockstein(n, d0, d1):
    # rank mod u^2 minus twice the rank mod u
    return rank(d0 | {(i + n, j + n) for i, j in d0} |
                {(i + n, j) for i, j in d1}) - 2 * rank(d0)


def test_cut(word, width, group, marked):
    n = len(word)
    edges = list(cuts.braid(width, word))
    pins = dict.fromkeys(edges.pop(marked), 0)
    sep = [(i, j) for i, j in edges if group[i//4] != group[j//4]]
    inside = [e for e in edges if e not in sep]
    exposed = {h for e in sep for h in e}
    smooth, states, diff = cube(n, edges, pins)
    ids = {s: i for i, s in enumerate(sorted(states))}
    N = len(ids)
    circles = {s: [min(c) for c in closed if c & exposed]
               for s, (closed, _, _) in smooth.items()}
    f = {(s, a): sum(1-2*a[i] for i in circles[s]) for s, a in states}
    b = max(map(len, circles.values()))
    d = {(y, x) for y, x, k in diff if k == 0}
    assert all(0 <= f[x] - f[y] <= 2 for y, x in d)
    layers = [{(ids[y], ids[x]) for y, x in d if f[x]-f[y] == z}
              for z in range(3)]
    union, D = set(), {}
    for cols in cuts.bits(len(sep)):
        fixed = dict(pins)
        fixed.update({v: a for e, a in zip(sep, cols) for v in e})
        _, s, t = cube(n, inside, fixed)
        assert union.isdisjoint(s)
        union.update(s)
        D.update(t)
    assert union == states
    cold = [{(ids[y], ids[x]) for y, x, k in D if k == z} for z in range(2)]
    assert cold[0] == layers[0]
    h = N - 2*rank(set.union(*layers))
    e = N - 2*rank(layers[0])
    r = bockstein(N, *layers[:2])
    a = bockstein(N, *cold)
    assert h <= e - 2*r
    assert a <= (1 << b)*r
    if b <= 1:
        assert a == r
    return b, h, e, r, a


def multiply(m, t):
    a, b, c, d = m
    e, f, g, h = t
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


I = (1, 0, 0, 1)
X = (1, 1, 0, 1)
Y = (1, 0, -1, 1)
letters = {1: X, 2: Y, -1: (1, -1, 0, 1), -2: (1, 0, 1, 1)}
P = (1, 2, -1, -2, 1)
Q = (2, 1, 2, -1, 2, -1, -2)
G = (1, -2)


def inverse(word):
    return tuple(-z for z in reversed(word))


def matrix(word):
    out = I
    for z in word:
        out = multiply(out, letters[z])
    return out


def check_blocks():
    assert matrix(P) == matrix(Q) == (1, 2, 1, 3)
    assert matrix(G) == (2, 1, 1, 1)
    for T in (P+Q, inverse(P)+inverse(Q)):
        src, colors = [0, 1, 2], [0, 0, 0]
        for z in T:
            i = abs(z)-1
            src[i:i+2] = src[i:i+2][::-1]
            colors[i:i+2] = [1-v for v in colors[i:i+2][::-1]]
        assert src == [0, 1, 2] and colors == [0, 0, 0]
    tested = 0
    for n in range(1, 13):
        word = (P+Q)*n + (inverse(P)+inverse(Q))*n + G
        N = len(word)
        assert matrix(word) == matrix(G)
        edges = cuts.braid(3, word)
        graph = Counter(tuple(sorted((a//4, b//4))) for a,b in edges)
        assert graph == Counter(tuple(sorted((j, (j+r) % N)))
                                for j in range(N) for r in (1, 2))
        for start in range(N):
            v = I
            for length in range(1, N+1):
                j = (start+length-1) % N
                sign = -1 if j == 12*n else 1
                v = multiply(v, letters[sign*word[j]])
                # Empirical check with a generous safety factor. The proof
                # uses an unspecified absolute constant and lambda > 3.
                assert 10000 * max(map(abs, v)) >= 3**(length//6)
                tested += 1
    print("Braid shadow, color and corrected matrix intervals:", tested)


if __name__ == "__main__":
    check_blocks()
    tests, examples = Counter(), {}
    fixtures = [(2, (1,1,1)), (2, (1,-1,1)), (3, (1,-2,1,-2)),
                (3, (1,2,1,-2)), (3,(1,2,-2,-1)), (3,(1,2,1,2))]
    for w, word in fixtures:
        n = len(word)
        for grp in [(0,)+g for g in product(range(2), repeat=n-1) if any(g)] + [tuple(range(n))]:
            for j in (0, n+1):
                b, h, e, r, a = test_cut(word, w, grp, j)
                tests[b] += 1
                examples.setdefault(b, (h, e, r, a))
                if a > r:
                    examples["excess"] = (b,h,e,r,a)
    print("Filtered cubes by maximum exposed circle count:", sorted(tests.items()))
    print("Sample (parent rank, E1 rank, parent d1 rank, D length-one count):",
          examples)


def cap_test(word, cap, top):
    # Join two of the three exterior wires, leaving four ends.
    wires = list(range(-3, 0))
    edges = []
    for k, z in enumerate(word):
        j = abs(z)-1
        nw, ne, se, sw = [4*k + (i+(z < 0)) % 4 for i in range(4)]
        edges.extend(zip(wires[j:j+2], (nw, ne)))
        wires[j:j+2] = sw, se
    first = [dict(edges)[i] for i in range(-3,0)]
    inside = [(a,b) for a,b in edges if a >= 0]
    capped, free = (first, wires) if top else (wires, first)
    inside.append(tuple(capped[cap:cap+2]))
    side = capped[2 if cap == 0 else 0]
    pins = dict.fromkeys(free + [side], 0)
    smooth, basis, d = cube(len(word), inside, pins)
    ids = {x: i for i,x in enumerate(sorted(basis))}
    sector = {}
    for s, (_, arcs, _) in smooth.items():
        c = next(a for a in arcs if side in a)
        sector[s] = {0: 1, 2: 0}[next(j for j in range(3) if free[j] in c)]
    d0,d1 = [{(ids[y],ids[x]) for y,x,k in d if k==z} for z in range(2)]
    assert all((sector[x[0]] == sector[y[0]]) == (k == 0)
               for y,x,k in d if k <= 1)
    ranks = tuple(sum(sector[x[0]] == z for x in basis) -
                  2*rank({(ids[y],ids[x]) for y,x,k in d if k==0 and sector[x[0]] == z})
                  for z in (0,1))
    return ranks, sum(ranks)-2*bockstein(len(ids),d0,d1)


if __name__ == "__main__":
    assert test_cut((1,1,1), 2, (0,1,2), 0) == (2,3,15,6,7)
    fib = [0,1]
    for i in range(10):
        fib.append(sum(fib[-2:]))
    for n in range(1,5):
        T,z = cap_test(G*n, 0, True)
        U,w = cap_test(inverse(G)*n, 1, False)
        assert T == tuple(fib[2*n-1:2*n+1])
        assert U == tuple(fib[2*n:2*n+2])
        assert z*w >= fib[2*n-2]*fib[2*n-1]
        if n>=3:
            assert z*w == fib[2*n-2]*fib[2*n-1]
        if n==3:
            assert (z*w-1)//2 == 7
            assert (sum(a*b for a,b in zip(T,U))+z*w-1)//2 == 79
        print("Cap example", n, T, U, "all-zero sector E2", z*w)
