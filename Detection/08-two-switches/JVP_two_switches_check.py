#!/usr/bin/env python3
"""Checks for Two switches from a descending diagram.
Python 3.10+, standard library only, run without -O.
Braid lists are in time order. Pairings include the return strand 0.
"""
from collections import Counter
from itertools import product
from random import Random

TOP = (1, 0, 3, 2, 5, 4)
X = (2, 1, 3, 2)
B = (4, 3, 3, 4)


def power(w, n):
    return w*n if n >= 0 else tuple(-i for i in w[::-1])*(-n)


A = power(X, -1)+B+X
C = (4, 3, 2, 1, 1, 2, 3, 4)


def join(pair, i):
    """Cap adjacent sites. Return new external matching and loop count."""
    j = list(pair)
    a, b = j[i:i+2]
    if a == i+1:
        return pair, 1
    j[a], j[b] = b, a
    j[i], j[i+1] = i+1, i
    return tuple(j), 0


def add(state, pair, poly, k, factor=1):
    dst = state.setdefault(pair, Counter())
    for deg, coeff in poly.items():
        if coeff:
            dst[deg+k] += factor*coeff


def cross(state, letter):
    i, s = abs(letter), 1 if letter > 0 else -1
    out = {}
    for pair, poly in state.items():
        q, loop = join(pair, i)
        if loop:
            add(out, pair, poly, -3*s, -1)
        else:
            add(out, pair, poly, s)
            add(out, q, poly, -s)
    return out


def cap(state, i):
    out = {}
    for pair, poly in state.items():
        q, loop = join(pair, i)
        q = tuple(a-2*(a > i+1) for a in q[:i]+q[i+2:])
        if loop:
            add(out, q, poly, 2, -1)
            add(out, q, poly, -2, -1)
        else:
            add(out, q, poly, 0)
    return out


def raw(w):
    state = {TOP: {0: 1}}
    for i in w:
        state = cross(state, i)
    return state


def jones(word, a, b, e, s, r):
    # Word in algebraic order with letters +/-1 (A), +/-2 (B).
    braid = ()
    for i in word[::-1]:
        braid += power(A if abs(i) == 1 else B, 1 if i > 0 else -1)
    braid += power((1, 1), a)+power((3, 3), b)+power(X, -e)
    first, second = (s, r) if e else (r, s)
    state = cap(raw(braid+power((4, 4), -first)), 3)
    for i in power((2, 2), -second):
        state = cross(state, i)
    result = cap(state, 1)[(1, 0)]
    wr = 2*(s+r-a-b)
    assert all((d-3*wr) % 4 == 0 for d, x in result.items() if x)
    return {(3*wr-d)//4: x for d, x in result.items() if x}


def parameters(w, a, b):
    return w.count(1)-w.count(-1)-a, w.count(2)-w.count(-2)-b


# Exact Laurent arithmetic in t for the matrix calculation and the cuts.
ONE = {0: 1}
S = {-1: 1, 0: 1, 1: 1}


def plus(*polys):
    c = Counter()
    for p in polys:
        c.update(p)
    return {d: a for d, a in c.items() if a}


def shift(p, k, factor=1):
    return {d+k: factor*a for d, a in p.items()}


def minus(p, q):
    return plus(p, shift(q, 0, -1))


def times(*polys):
    out = ONE
    for p in polys:
        out = plus(*(shift(out, d, a) for d, a in p.items()))
    return out


def coeffs(s):
    # a_s and b_s over common denominator S+1
    b = minus(S, shift(S, 2*s))
    return minus(plus(S, ONE), b), b


def transfer(word, a, b, e, s, r):
    # Coordinate numerators in basis (v_B, v_A), common denominator den.
    x, y, den = ONE, {}, ONE
    for i in word[::-1]:
        h = 1 if i > 0 else -1
        # P_i off-diagonal is -1/S.
        if abs(i) == 1:
            x, y = (times(S, shift(x, -h)),
                    plus(times(S, shift(y, 2*h)), shift(x, -h), shift(x, 2*h, -1)))
        else:
            x, y = (plus(times(S, shift(x, 2*h)), shift(y, -h), shift(y, 2*h, -1)),
                    times(S, shift(y, -h)))
        den = times(den, S)
    if e:
        x, y = y, x
    psi = shift(minus(times(S, x), y), -2*(a+b))
    den = times(den, S)
    aa, ba = coeffs(s)
    ab, bb = coeffs(r)
    k, l = parameters(word, a, b)
    num = plus(times(aa, ab, den), shift(times(ba, ab, den), 2*k),
               shift(times(aa, bb, den), 2*l), times(ba, bb, psi))
    return num, times(den, plus(S, ONE), plus(S, ONE))


def check(case):
    w, a, b, e, s, r = case
    V = jones(*case)
    assert sum(V.values()) == 1 and sum(k*x for k, x in V.items()) == 0
    k, l = parameters(w, a, b)
    assert sum(i*i*x for i, x in V.items()) == -6*(s*k+r*l+e*s*r)
    num, den = transfer(*case)
    assert times(V, den) == num, (case, V)
    return V == ONE


def forms():
    for e, s, r in product((0, 1), (-1, 1), (-1, 1)):
        if not e:
            yield (), 0, 0, e, s, r
            if s != r:
                for l in range(-6, 7):
                    yield power((2, 1), l), 0, 0, e, s, r
        elif s == r:
            for i in range(2):
                if s == 1:
                    yield (), i, 1-i, e, s, r
        else:
            for l in range(-6, 7):
                yield power((2, 1), l), -(s == 1), -(s == -1), e, s, r


def sorted_state(w):
    return {p: {k: x for k, x in poly.items() if x}
            for p, poly in raw(w).items() if any(poly.values())}


def braid_value(word):
    """Jones polynomial via reduced Burau trace of a closed 3-braid."""
    def step(x, y, i):
        if i == 1:
            return shift(x, 1, -1), plus(x, y)
        if i == -1:
            return shift(x, -1, -1), plus(shift(x, -1), y)
        if i == 2:
            return plus(x, shift(y, 1)), shift(y, 1, -1)
        assert i == -2
        return plus(x, y), shift(y, -1, -1)
    a, b, c, d = ONE, {}, {}, ONE
    for i in word:
        a, b = step(a, b, i)
        c, d = step(c, d, i)
    wr = sum(1 if i > 0 else -1 for i in word)
    assert wr % 2 == 0
    return shift(plus({-1: 1, 1: 1}, a, d), wr//2)


def cut_checks():
    """Sample rooted shadows separately, without using the post model."""
    rng = Random(5631)
    seen = set()
    sizes = Counter()
    for trial in range(20000):
        w = rng.choices((1, 2), k=rng.choice((8, 10, 12, 14, 16)))
        path = []
        x = 1
        for strand in range(3):
            for i, a in enumerate(w):
                if x in (a, a+1):
                    path.append((i, 1 if x == a else -1))
                    x = 2*a+1-x
            if x == 1:
                break
        if len(path) != 2*len(w):
            continue
        root = rng.randrange(len(path))
        pos = [[] for _ in w]
        eta = [0]*len(w)
        for j, (i, sign) in enumerate(path[root:]+path[:root]):
            if not pos[i]:
                eta[i] = sign
            pos[i].append(j)
        cut = rng.randrange(2, len(path)-1)
        I = frozenset(i for i, (l, r) in enumerate(pos) if r < cut and rng.randrange(2))
        J = frozenset(i for i, (l, r) in enumerate(pos) if l >= cut and rng.randrange(2))
        live = [i for i, (l, r) in enumerate(pos) if l < cut <= r]
        if not (I and J and live):
            continue
        k = rng.choice(live)
        key = tuple(w), root, I, k, J
        if key in seen:
            continue
        seen.add(key)
        sizes[len(I)+1+len(J)] += 1
        def V(D):
            signs = tuple(a*eta[i]*(-1 if i in D else 1) for i, a in enumerate(w))
            return braid_value(signs)

        a, b = coeffs(-eta[k])
        den = plus(a, b)
        L, R = V(I), V(J)
        assert V(I | J) == times(L, R)
        lhs = times(minus(times(den, V(I | J | {k})), times(a, L, R)),
                    minus(times(den, V({k})), a))
        rhs = times(minus(times(den, V(I | {k})), times(a, L)),
                    minus(times(den, V(J | {k})), times(a, R)))
        assert lhs == rhs, key
        if len(seen) == 600:
            break
    print(len(seen), 'cut identities by switch count', dict(sorted(sizes.items())))
    assert len(seen) == 600 and max(sizes) >= 6


def main():
    assert __debug__
    cut_checks()
    assert sorted_state(A+B) == sorted_state(C)
    rng = Random(1503)
    alphabet = (1, -1, 2, -2)
    tests = [(w, a, b, e, s, r) for size in range(2)
             for w in product(alphabet, repeat=size)
             for a, b, e, s, r in product((-1, 0, 1), (-1, 0, 1),
                                         (0, 1), (-1, 1), (-1, 1))]
    tests.extend((tuple(rng.choices(alphabet, k=rng.randint(2, 10))),
                  rng.randint(-4, 4), rng.randint(-4, 4),
                  rng.randrange(2), rng.choice((-1, 1)), rng.choice((-1, 1)))
                 for _ in range(400))
    count = sum(map(check, tests))
    print(len(tests), 'TL / transfer / quadratic symbol comparisons,', count, 'units')
    residuals = list(forms())
    for case in residuals:
        assert check(case), case
    print(len(residuals), 'residual cases, all exact Jones polynomial 1')


if __name__ == '__main__':
    main()
