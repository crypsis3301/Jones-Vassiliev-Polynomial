"""Recheck the five-crossing insertion by all 32 states, without dependencies."""
from collections import Counter, defaultdict
from itertools import product
from math import comb


def add_loops(poly, shift, count):
    # Multiply a smoothing term by d**count, d = -A**2 - A**(-2).
    for i in range(count + 1):
        poly[shift + 4*i - 2*count] += (-1)**count * comb(count, i)


def clean(poly):
    return {i: c for i, c in sorted(poly.items()) if c}


def resolve(mirror, capped):
    sums = defaultdict(Counter)
    for state in product([0, 1], repeat=5):
        # At depth j, point (box,j,side) is just below j crossings.
        nodes = [(b, j, i) for b, h in enumerate((2, 3))
                 for j in range(h+1) for i in (0, 1)]
        group = {p: p for p in nodes}

        def root(p):
            while group[p] != p:
                p = group[p]
            return p

        def join(a, b):
            group[root(a)] = root(b)

        exponent = 0
        for b, h in enumerate((2, 3)):
            sign = (-1)**(b + mirror)
            for j in range(h):
                turn = state[2*b+j]
                exponent += sign * (1-2*turn)
                for i in (0, 1):
                    if turn:
                        join((b, j+i, 0), (b, j+i, 1))
                    else:
                        join((b, j, i), (b, j+1, i))
        # Horizontal joining arcs.
        join((0, 0, 1), (1, 0, 0))
        join((0, 2, 1), (1, 3, 0))
        tl, tr, bl, br = (0, 0, 0), (1, 0, 1), (0, 2, 0), (1, 3, 1)
        if capped:
            join(tl, tr)
            join(bl, br)
            label = "closed"
        elif root(tl) == root(bl):
            assert root(tr) == root(br) != root(tl)
            label = "I"
        else:
            assert root(tl) == root(tr) != root(bl) == root(br)
            label = "e"
        loops = len({root(p) for p in nodes}) - (0 if capped else 2)
        assert loops >= 0
        add_loops(sums[label], exponent, loops)
    return {label: clean(poly) for label, poly in sums.items()}


for mirror in (0, 1):
    sign = (-1)**mirror
    raw = resolve(mirror, False)
    rho = {-4*sign: 1, 8*sign: 1, 12*sign: -1}
    assert {i+3*sign: -c for i, c in raw["I"].items()} == rho
    closed = resolve(mirror, True)["closed"]
    assert closed == {-sign: 1, -5*sign: 1}
    print("mirror", bool(mirror), "coefficients", raw, "capped", closed)

# Each of a,b counts one of the two stack factors across both halves.
for m in range(1, 41):
    digits = {(12*a+4*b, 4*a+12*b)
              for a, b in product(range(m+1), repeat=2)}
    assert len(digits) == (m+1)**2
    assert all(0 <= u <= 16*m and 0 <= v <= 16*m for u, v in digits)
    assert 24*m < 40*m+1
print("All bracket states checked for both hands, stack digit pairs through m=40.")
