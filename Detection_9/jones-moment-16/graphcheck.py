"""Independent labelled-state check for the examples in constraint.md and graph-review.md."""
from collections import Counter
from itertools import combinations
from math import comb


def rank(n, edges):
    labels = list(range(n))
    for a, b, _ in edges:
        i, j = labels[a], labels[b]
        if i != j:
            labels = [i if v == j else v for v in labels]
    return n - len(set(labels))


def measure(n, edges, full=False):
    """Enumerate by edge position. For j <= 2, |S| = r(S) + v <= n + 1."""
    assert rank(n, edges) == n - 1
    g = sum(rank(n, (e for e in edges if e[2] == s)) for s in (-1, 1)) - n + 1
    bracket = Counter()
    moments = Counter()
    tau = 0
    for size in range((len(edges) if full else n + 1) + 1):
        for state in combinations(edges, size):
            r = rank(n, state)
            u, v = n - 1 - r, size - r
            j = u + v
            m = sum(s for a, b, s in state)
            if j == 0:
                tau += 1
            if j <= 2:
                sign = (-1) ** (u + (size - m) // 2)
                for d in range(3 - j):
                    moments[j, d] += sign * m ** d
            if full:
                # A^(2m) (-A^2-A^(-2))^j omits the separating monomial.
                for h in range(j + 1):
                    bracket[2*m + 4*h - 2*j] += (-1) ** j * comb(j, h)
    D = moments[0, 0]
    assert D in (-1, 1)
    mu, m2, b, c, e2 = [moments[key] // D for key in ((0,1),(0,2),(1,0),(1,1),(2,0))]
    Q = c + 2*e2 - mu*b
    data = (D, mu, m2, b, c, e2, Q, g, tau)
    print("D mu m2 b c e2 Q g tau", data)
    return data, {k: v for k, v in bracket.items() if v}


triangle = [(0,1,-1)]*2 + [(1,2,1)]*3 + [(2,0,1)]*7
mirror = [(a+2 if a else 0, b+2 if b else 0, -s) for a,b,s in triangle]
first, P = measure(3, triangle, full=True)
assert first == (1,42,84,-4,140,-44,220,1,41)
assert 436 == (-4)**2 + (41**2 - 1)//4
assert P == {-8:1, 0:1, 16:-1, 20:1, 24:-1}
pair, _ = measure(5, triangle + mirror)
assert pair == (1,0,-3360,0,616,-104,408,2,1681)
assert 840 == (1681-1)//2

# For the mirror pair the writhe and separating monomials cancel.
V = Counter()
for i, a in P.items():
    for j, b in P.items():
        assert (j-i) % 4 == 0
        V[(j-i)//4] += a*b
for base, expected in [(-1, (1,0,-432)), (1, (1,0,-144))]:
    jet = tuple(sum(v * k**d * base**(k % 2) for k,v in V.items()) for d in range(3))
    assert jet == expected
    print("V, t dV/dt, (t d/dt)^2 V at", base, jet)
assert sum(v for k,v in V.items() if k % 10 == 0) == 5

# The same knot with a cancelling pair and a curl in an unknot summand.
extra = [(0,5,1),(0,5,-1),(0,5,1)]
padded, _ = measure(6, triangle + mirror + extra)
D, mu, m2, b, c, e2, Q, g, tau = padded
W = Q - b*b
assert (g,tau,W) == (3,5043,410)
assert (4*W+g)**g > g**g * tau*tau
assert 4*W < tau*tau - 5**g + 4*g
assert (4*W - tau*tau + 1) % 16 == 0
