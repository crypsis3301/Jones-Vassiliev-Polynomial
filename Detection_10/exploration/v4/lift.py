"""Exact six-point checks independent of the five-coordinate braid formulas.

Run with python3 -IB exploration/v4/lift.py. Exponents in dictionary keys
are powers of x. Pairings are fixed-point-free involutions on 0,...,5.
"""
from collections import Counter
from itertools import product


def pairing(*pairs):
    m = [-1] * 6
    for i, j in pairs:
        m[i] = j
        m[j] = i
    assert sorted(m) == list(range(6))
    return tuple(m)


def turn(m, i):
    j = (i + 1) % 6
    if m[i] == j:
        return m
    n = list(m)
    n[i], n[j] = j, i
    n[m[i]], n[m[j]] = m[j], m[i]
    return tuple(n)


v = pairing((0, 1), (2, 3), (4, 5))
u = pairing((1, 2), (3, 4), (5, 0))
arcs = dict(zip("abcdef", [1, 3, 5, 4, 0, 2]))
basis = [u, v] + [turn(v, i) for i in (1, 3, 5)]
assert len(set(basis)) == 5


def inverse(word):
    return word.swapcase()[::-1]


def apply(state, word):
    for ch in word:
        i = arcs[ch.lower()]
        eps = -1 if ch.isupper() else 1
        new = Counter()
        for (m, k), c in state.items():
            r = turn(m, i)
            if r == m:  # 1 - x^eps d = -x^(2 eps)
                new[m, k + 2*eps] -= c
            else:
                new[m, k] += c
                new[r, k + eps] -= c
        state = {z: c for z, c in new.items() if c}
    return state


def loops(m, r):
    seen = set()
    for i in range(6):
        if i not in seen:
            yield i
            j = i
            while j not in seen:
                seen.update([j, m[j]])
                j = r[m[j]]


def close(state):
    out = Counter()
    for (m, k), c in state.items():
        n = len(list(loops(m, u))) - 1
        for terms in product((-1, 1), repeat=n):
            e = k + sum(terms)
            assert e % 2 == 0
            out[e // 2] += c
    return {e: c for e, c in out.items() if c}


def block(s):
    # A conjugate of two full twists on three consecutive strands.
    left = s[:-2] * 2
    twist = s[-2:]
    assert twist in ("ea", "af", "fb", "FA", "BF", "AE")
    return left + twist * 6 + inverse(left)


def knot(words):
    word = ''.join(block(s) for s in words.split())
    strands = list(range(6))
    writhe = exponent = 0
    for ch in word:
        i = arcs[ch.lower()]
        j = (i+1) % 6
        sign = -1 if ch.isupper() else 1
        exponent += sign
        writhe += sign if strands[i] % 2 == strands[j] % 2 else -sign
        strands[i], strands[j] = strands[j], strands[i]
    assert strands == list(range(6)) and len(list(loops(v, u))) == 1
    assert writhe % 2 == 0 and (exponent - 3*writhe) % 4 == 0
    shift = -(exponent - 3*writhe) // 4
    state = apply({(v, 2*shift): 1}, word)
    assert apply(state, inverse(word)) == {(v, 2*shift): 1}
    jones = close(state)
    assert sum(jones.values()) == 1 and sum(k*c for k, c in jones.items()) == 0
    assert sum((-1 if k % 2 else 1)*c for k, c in jones.items()) == 1
    def residue(t):
        r = [0]*5
        for (m, k), c in state.items():
            i = basis.index(m)
            assert k % 2 == int(i >= 2)
            r[i] = (r[i] + c * pow(t, k//2, 11)) % 11
        assert sum(c*pow(t, k, 11) for k, c in jones.items()) % 11 == 1
        return r
    span = max(jones)-min(jones)
    print(len(word), "half twists, t shift", shift, "Jones span", span,
          "residues", residue(2), residue(6))
    return residue(2), residue(6), span


def poly(a, b):
    c = Counter()
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def ideal():
    h = (1, -3, 3, 0, -3, 3)
    g = (-1, 4, -6, 4, 1, -4, 3, -1)
    a = (218, -444, 426, -54, -300, 282, -117)
    b = (207, -270, 90, 144, -351)
    comb = poly(a, h)
    comb.update(poly(b, g))
    assert {i: v for i, v in comb.items() if v} == {0: 11}
    def trim(p):
        while p and p[-1] == 0:
            p.pop()
        return p
    p, q = [x % 11 for x in h], [x % 11 for x in g]
    while q:
        while len(p) >= len(q):
            f = p[-1]*pow(q[-1], -1, 11)
            for i in range(len(q)):
                p[i-len(q)] = (p[i-len(q)] - f*q[i]) % 11
            trim(p)
        p, q = q, p
    assert [x*pow(p[-1], -1, 11) % 11 for x in p] == [9, 1]
    print("Ideal of the proposed column is (11, t-2)")


def representation(s, t):
    # Normalized block, in the basis u, v, x z1, x z2, x z3.
    # Each positive block has braid exponent 12 and writhe -4.
    columns = []
    for j, m in enumerate(basis):
        w = apply({(m, -12 + int(j >= 2)): 1}, block(s))
        r = [0]*5
        for (n, k), c in w.items():
            i = basis.index(n)
            k -= int(i >= 2)
            assert k % 2 == 0
            e = k//2
            r[i] += c*(pow(t, e, 11) if t != -1 else (-1 if e % 2 else 1))
        columns.append([z % 11 for z in r] if t != -1 else r)
    return columns   # row convention for left-to-right products


def congruences():
    names = "ea af fb cea baf eaf fea dfb afb".split()
    identity = [[int(i == j) for j in range(5)] for i in range(5)]

    def mul(a, b):
        return [[sum(x*y for x, y in zip(r, c)) % 11 for c in zip(*b)] for r in a]

    def power(a, e):
        r = identity
        for _ in range(e):
            r = mul(r, a)
        return r

    for s in names:
        assert representation(s, -1) == identity
    edges = [(s, 'af' if s in ('cea', 'fea') else 'ea')
             for s in names if s != 'ea']
    for t in (2, 6):
        mats = {s: representation(s, t) for s in names}
        assert mats['ea'][1] == identity[1]
        assert all(power(a, 5) == identity for a in mats.values())
        for s, r in edges:
            assert power(mul(mats[s], power(mats[r], 4)), 4) == identity
        # Reconstruct the two witnesses independently by their block matrices.
        for words, target6 in [
            ("cea af baf eFA dBF FA afb baf cea", [7, 6, 9, 9, 9]),
            ("cea eaf BF cea fea af baf eFA af fAE", [10, 0, 0, 0, 0]),
        ]:
            state = identity
            for s in words.split():
                a = (power(mats[s[:-2]+inverse(s[-2:])], 4)
                     if s[-1].isupper() else mats[s])
                state = mul(state, a)
            assert state[1] == ([10, 0, 0, 0, 0] if t == 2 else target6)
    print("Full matrices at -1, both order-five tests and all eight edges pass")


if __name__ == "__main__":
    ideal()
    congruences()
    minus_u = [10, 0, 0, 0, 0]
    assert knot("cea af baf eFA dBF FA afb baf cea") == (
        minus_u, [7, 6, 9, 9, 9], 34)
    assert knot("cea eaf BF cea fea af baf eFA af fAE") == (
        minus_u, minus_u, 68)
