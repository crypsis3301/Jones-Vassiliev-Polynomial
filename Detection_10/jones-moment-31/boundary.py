"""Unreduced eight-strand bracket for the example in two-bands.tex, page 5.

Input exponents are in u, with q = u^(-4). The last circle is removed.
Only the Python standard library is required.
"""
from collections import defaultdict
from fractions import Fraction
from math import comb

disk = (7, 2, 1, 4, 3, 6, 5, 0)
caps = (3, 2, 1, 0, 7, 6, 5, 4)

def braid_step(states, i, sign):
    """Act on positions i, i+1 (zero-based) by u^sign I + u^(-sign) e."""
    out = defaultdict(int)
    j = i + 1
    for (pair, deg), c in states.items():
        if pair[i] == j:
            out[pair, deg - 3*sign] -= c
        else:
            joined = list(pair)
            joined[pair[i]], joined[pair[j]] = pair[j], pair[i]
            joined[i], joined[j] = j, i
            out[pair, deg + sign] += c
            out[tuple(joined), deg - sign] += c
    return {k: c for k, c in out.items() if c}

def close(pair):
    count = 0
    unseen = set(range(8))
    while unseen:
        count += 1
        pos = min(unseen)
        while pos in unseen:
            unseen.remove(pos)
            unseen.remove(pair[pos])
            pos = caps[pair[pos]]
    return count

def evaluate(word):
    states = {(disk, 0): 1}
    for letter in word:
        i = 2*abs(letter) - 1
        for index in (i, i-1, i+1, i):
            states = braid_step(states, index, 1 if letter > 0 else -1)
    out = defaultdict(int)
    for (pair, deg), c in states.items():
        m = close(pair) - 1
        for s in range(m+1):
            out[deg+4*s-2*m] += (-1)**m * comb(m, s)*c
    assert all(k % 4 == 0 for k, c in out.items() if c)
    return dict(sorted((-k//4, c) for k, c in out.items() if c))

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert evaluate([2]) == {0: 1}
    V = evaluate([1, 1, 2, 2, -1, -1, -2])
    assert V == {-2:-1, -1:1, 0:1, 2:1, 3:-1, 4:1, 5:-1, 8:-1, 9:1}
    moments = [sum(k**j*c for k, c in V.items()) for j in range(4)]
    assert moments == [1, 0, 0, 144]
    at_two = sum(c*Fraction(1,16)**k for k, c in V.items())
    assert at_two == Fraction(-16423702298639,68719476736)
    print("Jones coefficients by q exponent", V)
    print("V at u=2", at_two)
    print("logarithmic derivatives of V through order 3", moments)
