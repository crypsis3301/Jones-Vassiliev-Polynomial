"""Exact integral check for the six-plat in plan.md. Python 3, no packages."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from runpy import run_path

# The Note 13 routine takes words from top to bottom.
base = run_path(str(Path(__file__).resolve().parents[1] / "../Detection_9/jones-moment-13" / "redcheck.py"))
inv, caps, turnback = base["inverse"], base["CAPS"], base["turnback"]
pairs = [caps, (1, 0, 5, 4, 3, 2), (3, 2, 1, 0, 5, 4),
         (5, 2, 1, 4, 3, 0), (5, 4, 3, 2, 1, 0)]
D = [1, 2] * 3
h, k, E = D * 2, [3, 2, 4, 3], [2, 4]


def comm(a, b):
    return a + b + inv(a) + inv(b)


def pol(*degrees):
    return {i: 1 for i in degrees}


def add(a, b, sign=1):
    out = defaultdict(int, a)
    for i, c in b.items():
        out[i] += sign * c
    return {i: c for i, c in out.items() if c}


def mul(a, b):
    out = defaultdict(int)
    for i, c in a.items():
        for j, d in b.items():
            out[i + j] += c * d
    return {i: c for i, c in out.items() if c}


def det(a, b, c):
    def term(i, j, l):
        return mul(a[i], add(mul(b[j], c[l]), mul(b[l], c[j]), -1))
    return add(add(term(0, 1, 2), term(1, 2, 0)), term(2, 0, 1))


def act(word, x):
    for letter in word:
        sign = 1 if letter > 0 else -1
        y = [mul(a, pol(sign)) for a in x]
        for i, a in enumerate(x):
            p, loop = turnback(pairs[i], abs(letter) - 1)
            j = pairs.index(p)
            term = mul(a, pol(-sign - 2, -sign + 2) if loop else pol(-sign))
            y[j] = add(y[j], term, -1 if loop else 1)
        x = y
    return x


def reduce8(a):
    out = defaultdict(int)
    for i, c in a.items():
        q, r = divmod(i, 8)
        out[r] += -c if q % 2 else c
    return {i: c for i, c in out.items() if c}


basis = [[pol(0) if j == i else {} for j in range(5)] for i in range(5)]
u = basis[0]
f = [pol(-2, 2), pol(0), pol(0), pol(-2, 2), pol(-4, 0, 4)]
assert act(D, f) == [mul(pol(6), c) for c in f]
for direction in (1, -1):
    word = h if direction == 1 else inv(h)
    for b in basis:
        diff = [add(a, mul(pol(-12 * direction), c), -1)
                for a, c in zip(act(word, b), b)]
        assert diff == [mul(diff[1], c) for c in f]

v = [mul(pol(2), a) for a in act(inv(E), u)]
assert v == [pol(0), pol(2), pol(2), pol(4), {}]
rows = list(zip(f, act(inv(k), f), v))[1:]
minors = [det(*three) for three in combinations(rows, 3)]
assert minors == [{}, {}, {8: -1, 16: -1}, {8: -1, 16: -1}]
word = comm(h, comm(h, k + h + inv(k))) + E
x = act(word, u)
assert (reduce8(x[1]), reduce8(x[4])) == ({0: 9}, {0: 8})

writhe = base["topology"](word)  # Checks connectedness and arrows.
V = base["jones"](word, writhe)
moments = [sum((-a if j % 2 else a) * j**r for j, a in V.items()) for r in range(4)]
assert (len(word), writhe, min(V), max(V), V[-14], V[22]) == (154, 2, -14, 22, -1, 1)
assert moments == [1, 0, 0, 0]
print("4x4 minors with row 1", minors)
print("coordinates 2 and 5 mod 1+A^8", reduce8(x[1]), reduce8(x[4]))
print("crossings, writhe, least and greatest Jones exponents", len(word), writhe, min(V), max(V))
print("Euler derivatives at -1 through order 3", moments)
