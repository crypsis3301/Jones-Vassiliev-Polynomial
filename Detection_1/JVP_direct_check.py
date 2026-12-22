#!/usr/bin/env python3
"""Regression test for conventions used by JVP_syllables_check.py.

Work on all fourteen unprojected planar matchings. Apply individual crossings
and literal caps with their writhe normalizations. Compare each cleared
Laurent expansion on several signed inputs, then check all retained points
and three sample fillings per line. This test is supplementary only.
"""
from collections import defaultdict
from itertools import product
from functools import lru_cache
from JVP_syllables_check import cases, interp, orders, ends, hit

P = 1000003
x = 2
t = x*x
S = (1 + t + pow(t, -1, P)) % P
delta = (-x - pow(x, -1, P)) % P


@lru_cache(None)
def cap(pairing, i):
    """Cap adjacent points and renumber the remaining points."""
    a, b = pairing[i:i+2]
    v = list(pairing)
    if a != i+1:
        v[a], v[b] = b, a
    del v[i:i+2]
    return tuple(z if z < i else z-2 for z in v), delta if a == i+1 else 1


@lru_cache(None)
def cupcap(pairing, i):
    a, b = pairing[i:i+2]
    if a == i+1:
        return pairing, delta
    v = list(pairing)
    v[a], v[b], v[i], v[i+1] = b, a, i+1, i
    return tuple(v), 1


def direct(order, seq, neg, k, powers):
    """Evaluate V at x=2 modulo P by unprojected gluing."""
    vec = {tuple(i ^ 1 for i in range(8)): 1}
    scalar = 1

    def cross(i, sign):
        nonlocal vec
        new = defaultdict(int)
        for a, c in vec.items():
            b, d = cupcap(a, i)
            new[a] += c
            new[b] += c * d * pow(x, sign, P)
        vec = {a: c % P for a, c in new.items() if c % P}

    def block(letter):
        nonlocal scalar
        sign = 1 if letter.isupper() else -1
        for i in {'X': (2, 1, 3, 2), 'Y': (4, 3, 5, 4),
                  'Z': (6, 5, 5, 6)}[letter.upper()]:
            cross(i, sign)
        scalar = scalar * pow(x, -2*sign, P) % P

    for label, j in zip(seq, powers):
        approach = ['xy', 'y', ''][label]
        for g in approach + ('Z' if j > 0 else 'z')*abs(j) + approach[::-1].upper():
            block(g)
    for g in orders[order].lower():
        block(g)
    for i, label in enumerate(reversed(ends[order])):
        turns = sum(j for a, j in zip(seq, powers) if a == label) - k[label]
        for _ in range(2*abs(turns)):
            cross(2*i+1, 1 if turns > 0 else -1)
        scalar = scalar * pow(x, -4*turns, P) % P
    for i, label in zip((6, 4, 2), ends[order]):
        sign = -1 if label == neg else 1
        cross(i, -sign)
        cross(i, -sign)
        scalar = scalar * pow(x, 4*sign, P) % P
        new = defaultdict(int)
        for a, c in vec.items():
            b, d = cap(a, i-1)
            new[b] += c*d
        vec = {a: c % P for a, c in new.items() if c % P}
    return scalar*vec.get((1, 0), 0) % P


def expanded(o, seq, neg, k, powers):
    value = 0
    for bits, choices, coeff in interp(o, seq, neg):
        shift = 2*sum(a*b for a, b in zip(bits, k))
        shift -= 3*sum(a*b for a, b in zip(choices, powers))
        value += sum(c*pow(t, u+shift, P) for u, c in coeff.items())
    scale = (1+t)**3 * S**2 * (pow(t, -3, P) - 1)**len(seq)
    return (1 + value * pow(scale, -1, P)) % P


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    comparisons = fillings = 0
    for n in range(4):
        for o, seq, neg, k, extra in cases(n):
            for sign in (1, -1):
                powers = tuple(sign*(-1)**i*(i+1) for i in range(n))
                kk = k if extra is None else tuple(a+sign*3*b for a,b in zip(k,extra))
                assert direct(o, seq, neg, kk, powers) == expanded(o, seq, neg, kk, powers)
                comparisons += 1
        for o, seq, neg, k, powers in hit(n):
            for j in ((-4, 0, 5) if None in powers else (0,)):
                jj = tuple(j if p is None else p for p in powers)
                assert direct(o, seq, neg, k, jj) == 1
                fillings += 1
    assert (comparisons, fillings) == (3748, 361)
    print("Passed", comparisons, "comparisons and", fillings, "unit tests at t=4 modulo", P)
