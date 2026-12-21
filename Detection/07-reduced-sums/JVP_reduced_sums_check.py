#!/usr/bin/env python3
"""Conditional limits on reduced knot shadows. Python 3.10+, no packages.

Use the closed 3-braid trace formula with integer Laurent coefficients.
Words and roots are counted with multiplicity, without identifying
isomorphic rooted maps. The finite checks do not prove a limit.
"""
from collections import Counter, deque
from fractions import Fraction
from functools import lru_cache
from itertools import product

ONE = {0: 1}


def add(a, b):
    c = Counter(a)
    c.update(b)
    return {x: y for x, y in c.items() if y}


def shift(a, k, s=1):
    return {x+k: y*s for x, y in a.items()}


def mul(a, b):
    out = Counter()
    for x, y in a.items():
        for u, v in b.items():
            out[x+u] += y*v
    return {x: y for x, y in out.items() if y}


def row_step(a, b, letter):
    # Right multiplication by reduced Burau matrices.
    if letter == 1:
        return shift(a, 1, -1), add(a, b)
    if letter == -1:
        return shift(a, -1, -1), add(shift(a, -1), b)
    if letter == 2:
        return add(a, shift(b, 1)), shift(b, 1, -1)
    assert letter == -2
    return add(a, b), shift(b, -1, -1)


@lru_cache(None)
def jones(w):
    a, b, c, e = ONE, {}, {}, ONE
    for x in w:
        a, b = row_step(a, b, x)
        c, e = row_step(c, e, x)
    writhe = sum(1 if x > 0 else -1 for x in w)
    assert writhe % 2 == 0
    V = shift(add(add(a, e), {1: 1, -1: 1}), writhe//2)
    assert sum(V.values()) == 1 and sum(k*t for k, t in V.items()) == 0
    return V


def u2(V):
    a = sum(k*k*t for k, t in V.items())
    assert a % 2 == 0
    return a//2


def visits(w):
    x = 1
    out = []
    for _ in range(3):
        for i, a in enumerate(w):
            if x in (a, a+1):
                out.append((i, 1 if x == a else -1))
                x = 2*a+1-x
        if x == 1:
            break
    return out if len(out) == 2*len(w) else []


def root_data(w, path):
    pos = [[] for _ in w]
    eta = [0]*len(w)
    for j, (i, sign) in enumerate(path):
        if not pos[i]:
            eta[i] = sign
        pos[i].append(j)
    G = [{j for j, (a, b) in enumerate(pos) if (x < a < y) != (x < b < y)}
         for x, y in pos]
    assert all(len(row) % 2 == 0 for row in G)
    return pos, G, tuple(eta)


def intervals(pos, start=0):
    yield ()
    for i, (a, b) in enumerate(pos):
        if a >= start:
            for rest in intervals(pos, b+1):
                yield (i,)+rest


def signed(w, eta, changed):
    return tuple(a*s*(-1 if i in changed else 1)
                 for i, (a, s) in enumerate(zip(w, eta)))


def check_intervals(n):
    roots = singles = multi = 0
    for w in product((1, 2), repeat=n):
        path = visits(w)
        if not path or not all(root_data(w, path)[1]):
            continue
        for cut in range(2*n):
            pos, G, eta = root_data(w, path[cut:]+path[:cut])
            assert jones(signed(w, eta, ())) == ONE
            roots += 1
            single = []
            for i, row in enumerate(G):
                v = jones(signed(w, eta, (i,)))
                f = sum(eta[j] for j in row)
                assert 2*u2(v) == 3*eta[i]*f
                assert (v == ONE) == (f == 0)
                singles += 1
                single.append(v)
            for F in intervals(pos):
                if len(F) < 2:
                    continue
                multi += 1
                v = ONE
                for i in F:
                    v = mul(v, single[i])
                assert v == jones(signed(w, eta, F))
                assert (v == ONE) == all(single[i] == ONE for i in F)
    print(f'n={n}: {roots} rooted words, {singles} single switches, '
          f'{multi} disjoint multiple switches')
    return roots, singles, multi


def inverse(w):
    return tuple(-a for a in w[::-1])


def unknot_proof(w):
    # Search by cyclic conjugation, cancellation and the braid relation.
    rel = (1, 2, 1, -2, -1, -2)
    rules = {s[:3]: inverse(s[3:]) for v in [rel, inverse(rel)]
             for i in range(6) for s in [v[i:]+v[:i]]}
    seen = {w}
    q = deque([w])
    while q:
        s = q.popleft()
        if len(s) == 2 and abs(s[0]) != abs(s[1]):
            return True
        if not s:
            continue
        moves = [s[1:]+s[:1]]
        if s[0] == -s[1]:
            moves.append(s[2:])
        if s[:3] in rules:
            moves.append(rules[s[:3]]+s[3:])
        for v in moves:
            if v not in seen:
                q.append(v)
                seen.add(v)
    return False


def probabilities():
    w = (1, 1, 1, 2, 1, 1, 2, 2)
    pos, G, eta = root_data(w, visits(w))
    assert all(G)
    words = [signed(w, eta, {i for i in range(len(w)) if bits >> i & 1})
             for bits in range(1 << len(w))]
    V = [jones(x) for x in words]
    units = [v == ONE for v in V]
    assert sum(units) == 116
    assert all(unknot_proof(x) for x in words if jones(x) == ONE)
    assert sum(u2(v) == 0 for v in V) == 118
    # Unnormalized weights for p=1/5, denominator 5^8 in each trial.
    weights = [4**(8-i.bit_count()) for i in range(256)]
    assert sum(weights) == 5**8
    base = sum(t*b for t, b in zip(weights, units))
    full = low = 0
    for i in range(256):
        for j in range(256):
            mass = weights[i]*weights[j]
            v = mul(V[i], V[j])
            assert (v == ONE) == (units[i] and units[j])
            full += mass*(v == ONE)
            low += mass*(u2(v) == 0)
    assert full == base**2 and full < low
    print(f'Ordered pairs: full conditional = {Fraction(base**2, full)}, '
          f'order-two conditional = {Fraction(base**2, low)}')
    assert Fraction(2*48**3, 2**18) == Fraction(27, 32)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    results = [check_intervals(n) for n in (4, 6, 8, 10)]
    print('Totals:', tuple(map(sum, zip(*results))))
    probabilities()
    print('All finite checks passed.')
