"""Reproduce the A5 and twisted cohomology certificates of maps.md."""
from itertools import permutations, product

L = (3, 3, 2, 3, 2, -1, -1, 3, -2, -3, -3, 2, -3, -2, -1, -2, 3, 3, 2)
R = (-2, 3, 3, -2, -1, 2, -1, -3, -3, -3, 2, 1, 3)
G = [g for g in permutations(range(5))
     if sum(x > y for i, x in enumerate(g) for y in g[i+1:]) % 2 == 0]
assert len(G) == 60
mul = [[G.index(tuple(f[i] for i in g)) for g in G] for f in G]
inv = [row.index(0) for row in mul]
core = [[mul[mul[a][inv[b]]][a] for b in range(60)] for a in range(60)]


def color(braid, labels, operation):
    t = list(labels)
    for s in braid:
        i = abs(s) - 1
        a, b = t[i], t[i+1]
        t[i], t[i+1] = (operation(a, b), a) if s > 0 else (b, operation(b, a))
    return t


def solutions(braid):
    for x, y, z in product(range(60), repeat=3):
        t = [0, x, y, z]
        if color(braid, t, lambda a, b: core[a][b]) == t:
            yield t


def linear_core(a, b):
    # (u,f)(v,g)^(-1)(u,f) has vector u + f g^(-1) (u-v).
    f, u = a
    g, v = b
    translate = mul[inv[mul[f][inv[g]]]]
    return core[f][g], [[x + y - z for x, y, z in zip(u[i], u[j], v[j])]
                        for i, j in enumerate(translate)]


def relations(labels):
    inputs = [(f, [[int(60*(k-1)+i == j) for j in range(180)] for i in range(60)])
              for k, f in enumerate(labels)]
    outputs = color(L, inputs, linear_core)
    return [[x-y for x, y in zip(a, b)]
            for (_, u), (_, v) in zip(outputs, inputs) for a, b in zip(u, v)]


def minor(rows, p):
    pivots = {}
    chosen = []
    for k, row in enumerate(rows):
        v = [x % p for x in row]
        for i in range(len(row)):
            if not v[i]:
                continue
            if i not in pivots:
                chosen.append(k)
                c = pow(v[i], -1, p)
                pivots[i] = [c * x % p for x in v]
                break
            v = [(x - v[i]*y) % p for x, y in zip(v, pivots[i])]
    # Pivot rows and columns give a nonzero minor over the integers.
    assert len(chosen) == len(pivots) == 121
    b = [[rows[i][j] for j in pivots] for i in chosen]
    # Bareiss determinant, with every division checked.
    n = len(b)
    last = 1
    for k in range(n-1):
        t = b[k][k]
        assert t != 0
        for i in range(k+1, n):
            u = b[i][k]
            for j in range(k+1, n):
                b[i][j], remainder = divmod(t*b[i][j]-u*b[k][j], last)
                assert remainder == 0
        last = t
    return abs(b[-1][-1])


if __name__ == '__main__':
    from math import gcd
    left, right = list(solutions(L)), list(solutions(R))
    assert len(left) == 241 and right == [[0, 0, 0, 0]]
    print('A5 maps from the double covers', len(left), len(right))
    common = 0
    for phi, p in [([0, 0, 16, 5], 1009), ([0, 3, 15, 6], 7)]:
        assert phi in left
        subgroup = set(phi)
        while True:
            larger = subgroup | {mul[a][b] for a in subgroup for b in phi}
            if larger == subgroup:
                break
            subgroup = larger
        assert len(subgroup) == 60
        matrix = relations(phi)
        assert len(matrix) == 240
        d = minor(matrix, p)
        print(phi, 'image order', len(subgroup), 'absolute 121-minor', d)
        common = gcd(common, d)
    assert common == 2
    print('gcd', common)
