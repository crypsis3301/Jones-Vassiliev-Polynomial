"""Exact sparse polynomial verification of the signed table in bridge.md."""
from collections import Counter


def add(*maps):
    out = Counter()
    for f in maps:
        out.update(f)
    return {k: v for k, v in out.items() if v}


def scale(f, n, shift=0):
    return {(x, y, i + shift): n * c for (x, y, i), c in f.items()}


def compose(f, g):
    return add(*({(x, z, i + j): a * b}
                 for (x, y, i), a in g.items()
                 for (t, z, j), b in f.items() if y == t))


def bracket(f, g):
    return add(compose(f, g), compose(g, f))


def arrows(spec, degree):
    ans = {}
    for edge in spec.split():
        s = edge.lstrip("-")
        x, y = s[:2], s[2:]
        dj = ord(y[0]) - ord(x[0])
        assert (dj + int(x[1]) - int(y[1]), dj) == degree
        ans[x, y, 0] = -1 if edge.startswith("-") else 1
    return ans


b = arrows("A1A0 -D3D2", (1, 0))
T = arrows("A2B2 A3B3 C0D0 C1D1", (1, 1))
J = arrows("A0D2 A1D3", (1, 3))
N = arrows("A1C0 A2C1 -B2D1 B3D2", (3, 2))
L = arrows("A0D0 -A3D3", (3, 3))
E = add(scale(b, 2), scale(T, 1, 1), scale(J, 1, 3))
Ew = {k: v * (-2)**k[2] for k, v in E.items()}
F = add(N, scale(L, 1, 1))
assert not compose(E, E) and not compose(F, F) and not bracket(Ew, F)
assert not bracket(b, N) and not bracket(b, T)
mixed = bracket(T, N)
assert mixed == bracket(b, L) == arrows("A1D0 A3D2", (4, 3))

# Eliminate unit entries via the signed Schur complement.
total = add(Ew, F)
for (x, y, _), c in N.items():
    assert total[x, y, 0] == c and abs(c) == 1
    patch = add(*({(a, d, i + j): -c * u * v}
                  for (a, r, i), u in total.items() if r == y
                  for (s, d, j), v in total.items() if s == x))
    total = {k: v for k, v in add(total, patch).items()
             if {x, y}.isdisjoint(k[:2])}
assert total == scale(L, 1, 1)

# Every map counted here is a partial signed permutation within a copy.
for f in (b, T, N, L, mixed):
    for pos in (0, 1):
        assert len({k[pos] for k in f}) == len(f)
w = Counter()
for shift in (0, 0, 1, 1):
    for x, y, _ in T:
        w[shift + int(x[1]) + (x[0] == "C")] += 1 if x[0] == "A" else -1
assert dict(w) == {1: -2, 2: -2, 3: 2, 4: 2}
assert sum(map(abs, w.values())) == 4 * len(mixed) == 4 * len(b) == 8
print("Passed integral identities and cancellations. Four copies give t = rho = 8.")
