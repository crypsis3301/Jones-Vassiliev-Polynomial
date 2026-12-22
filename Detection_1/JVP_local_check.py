#!/usr/bin/env python3
"""Exact checks for JVP_detection_bounds.tex. Python 3.10+, standard library.

The local calculation uses the full eight-dimensional tensor representation.
End-to-end examples form an ordinary one-variable Jones polynomial mod 5,
discard all other data, then decode using only its coefficients and n.
No Khovanov homology program or general unknot solver is used here.
"""
from itertools import product, combinations
from math import comb
from fractions import Fraction as Q

# A Laurent monomial is indexed by (power of u=sqrt(t), power of X).
def mon(k=0, j=0, c=1):
    return {(k, j): c} if c else {}

def add(*args):
    result = {}
    for p in args:
        for key, c in p.items():
            result[key] = result.get(key, 0) + c
    return {k: v for k, v in result.items() if v}

def mul(p, q):
    r = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            z = i+k, j+l
            r[z] = r.get(z, 0) + a*b
    return {k: v for k, v in r.items() if v}

def scale(c, p):
    return {z: c*a for z, a in p.items() if c*a}

def sub(p, q):
    return add(p, scale(-1, q))

one = mon()
delta = add(mon(-1, c=-1), mon(1, c=-1))
d4 = mul(mul(delta, delta), mul(delta, delta))

# Matrices stored as rows. Bit 0 is the leftmost tensor factor.
def bit(i, shift):
    return (i >> shift) & 1

def local(n, site, p, q):
    """p I + q e_site. e on 01,10 has rows (-u,1), (1,-1/u)."""
    size = 1 << n
    k = n-2-site
    result = [[{} for _ in range(size)] for _ in range(size)]
    for i in range(size):
        result[i][i] = p
        if bit(i, k+1) != bit(i, k):
            result[i][i] = sub(p, mul(q, mon(1-2*bit(i, k+1))))
            result[i][i ^ (3 << k)] = q
    return result

def mm(a, b):
    return [[add(*(mul(c, d) for c, d in zip(row, col) if c and d))
             for col in zip(*b)] for row in a]

def sequence(items):
    items = iter(items)
    r = next(items)
    for m in items:
        r = mm(r, m)
    return r

def g(site, s):
    return local(3, site, mon(s, c=-1), mon(2*s, c=-1))

def closure3(a):
    return [[add(*(mul(mon(1-2*b, c=-1), a[2*i+b][2*j+b])
                   for b in (0, 1))) for j in range(4)] for i in range(4)]

def local_check(eps, a):
    # Each outer twist contributes delta*I + (X^{+/-1}-1)*e.
    def block(s):
        return [local(3, 1, delta, sub(mon(0, 1), one)), g(0, s), g(0, s),
                local(3, 1, delta, sub(mon(0, -1), one))]
    t = closure3(sequence(block(a) + [g(0, eps), g(1, 1)] + block(-a)))
    r = {s: local(2, 0, mon(s, c=-1), mon(2*s, c=-1)) for s in (1, -1)}
    diff = [[sub(t[i][j], mul(d4, r[eps][i][j])) for j in range(4)]
            for i in range(4)]
    cross = [[sub(r[1][i][j], r[-1][i][j]) for j in range(4)] for i in range(4)]
    for i, j in product(range(4), repeat=2):
        assert mul(diff[i][j], cross[0][0]) == mul(diff[0][0], cross[i][j])
    # diff_00 = delta^4 lambda (-u+1/u). Evaluate and differentiate at u=1.
    assert not add(*(mon(0, j, v) for (k, j), v in diff[0][0].items()))
    derivative = add(*(mon(0, j, k*v) for (k, j), v in diff[0][0].items()))
    assert derivative == scale(-8*a, add(mon(0, 1), mon(0, -1), mon(c=-2)))
    p, q = t[0][0], t[1][2]
    assert t == local(2, 0, p, q)
    assert add(mul(p, delta), q) == d4  # normalized closure is an unknot value
    return p, q

def mod5(p):
    return {k: v % 5 for k, v in p.items() if v % 5}

def specialize(p, m):
    out = {}
    for (k, j), v in p.items():
        key = k+4*m*j, 0
        out[key] = out.get(key, 0)+v
    return mod5(out)

def divide_delta(p):
    """Exact division by -(u + 1/u) over F_5 in one variable."""
    c = {k: v for (k, j), v in p.items() if v % 5}
    if not c:
        return {}
    lo, hi = min(c), max(c)
    out = {}
    for k in range(hi, lo+1, -1):
        v = c.get(k, 0) % 5
        if v:
            out[k-1, 0] = (-v) % 5
            c[k-2] = c.get(k-2, 0) - v
    assert c.get(lo, 0) % 5 == c.get(lo+1, 0) % 5 == 0
    return out

def labels(n):
    p = max(3, n+1)
    while any(p % i == 0 for i in range(2, int(p**0.5)+1)):
        p += 1
    return [4*p*p+2*p*i+i*i % p for i in range(n)]

def ordinary(word, sites):
    """Input is a closed braid word. Return the tagged knot's Jones mod 5."""
    n = len(word)
    strands = max(abs(k) for k in word)+1
    mats = []
    for letter, s in zip(word, labels(n)):
        eps = 1 if letter > 0 else -1
        p, q = (specialize(w, 16*n*s) for w in sites[eps, eps])
        mats.append(local(strands, abs(letter)-1, p, q))
    b = sequence(mats)
    poly = mod5(add(*(mul(b[i][i], mon(strands-2*i.bit_count(), c=(-1)**strands))
                      for i in range(1 << strands))))
    for _ in range(4*n+1):
        poly = divide_delta(poly)
    assert all(i % 2 == j == 0 for i, j in poly)
    assert sum(poly.values()) % 5 == 1
    return {i//2: v for (i, _), v in poly.items()}

def decode(n, poly):
    p = {(2*k, 0): v for k, v in poly.items()}
    for _ in range(n):
        p = mod5(mul(p, d4))
    s = labels(n)
    blocks = {}
    for (i, _), v in p.items():
        j = (i+32*n)//(64*n)
        k = i-64*n*j
        assert abs(k) <= 28*n
        # u^k = exp(h k/2). Degree-two coefficient k^2/8.
        blocks[j] = (blocks.get(j, 0)+v*k*k*pow(8, -1, 5)) % 5
    # At nonzero frequencies there is no constant or linear coefficient.
    factor = (-3*pow(16, -1, 5)*pow(-2, 4*n, 5)) % 5
    return {(i, j): ((blocks.get(s[i]+s[j], 0)*pow(factor, -1, 5)+2) % 5)-2
            for i, j in combinations(range(n), 2)}

def actual_graph(word):
    """Independent Gauss-word traversal, checking that the closure is a knot."""
    strands = max(map(abs, word))+1
    pos = 0
    seen = set()
    visits = [[] for _ in word]
    while pos not in seen:
        seen.add(pos)
        for i, letter in enumerate(word):
            j = abs(letter)-1
            if pos in (j, j+1):
                visits[i].append(sum(map(len, visits)))
                pos = 2*j+1-pos
    assert len(seen) == strands and all(len(v) == 2 for v in visits)
    out = {}
    for i, j in combinations(range(len(word)), 2):
        a, b = visits[i]
        hits = sum(a < x < b for x in visits[j])
        out[i, j] = (1 if word[i]*word[j] > 0 else -1) if hits == 1 else 0
    return out

def layer_checks():
    # Quadratic cuts of two-braid and pretzel witnesses for the excluded layers.
    count = 0
    for n in range(6, 100):
        seq = labels(n)
        assert len({i+j for i, j in combinations(seq, 2)}) == comb(n, 2)
        assert 2*min(seq) > max(seq)-min(seq)
        for k in range(2, n-1):
            diff = n-2*k
            if n % 2 == 1 and diff % 5 in (1, 4):
                assert (diff**2-1) % 5 == 0
            elif n % 2 == 0 and diff % 5 == 0:
                assert all(((diff+b)**2-1) % 5 == 0 for b in (-1, 1))
            elif n % 2 == 1 and diff % 5 == 0:
                for b, c in product((0, 1), repeat=2):
                    r = k-b-c
                    cut = r*(n-2-r)-2*(r*(1-c)+(n-2-r)*c)+2*(b != c)
                    assert (-3*((n-4)**2-1)+12*cut) % 5 == 0
            else:
                continue
            count += 1
    print("Excluded layer examples and spacing tests passed:", count, "layers")

def matched_checks():
    # Direct enumeration for a nonsingular two-by-two path matrix.
    count = 0
    for x, y, a, b in product((2, 4, 6), (2, 4), (-4, -2, 2, 4), (-6, -2, 2, 4)):
        rows, cols = (x,y), (a,b)
        incidence = ((1,1),(0,1))
        v, h2 = 0, Q(0)
        for s, t in product(range(4), repeat=2):
            ri = [i for i in range(2) if (s >> i) & 1]
            ci = [i for i in range(2) if (t >> i) & 1]
            rank = 2 if s == t == 3 else int(any(incidence[i][j] for i in ri for j in ci))
            if len(ri) + len(ci) != 2*rank:
                continue
            w = 1
            for i in ri:
                w *= rows[i]
            for j in ci:
                w *= cols[j]
            v += (-1)**rank*w
            if rank == 1:
                h2 -= Q(3*w, 4)
        assert v == (1-x*(a+b))*(1-y*b)-x*y*b*b
        assert h2 == -Q(3, 4)*(x*(a+b)+y*b)
        count += 1
    print("Matched determinant and quadratic tests passed:", count)

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    sites = {(eps, a): local_check(eps, a) for eps, a in product((-1,1), repeat=2)}
    print("All four signed tangle identities passed.")
    for word in [(1,), (1,2), (1,1,1), (1,-1,1), (1,-2,1,-2), (1,2,1,-2)]:
        v = ordinary(word, sites)
        b = decode(len(word), v)
        assert b == actual_graph(word)
        print("Decoded", word, "from", len(v), "nonzero terms mod 5:", list(b.values()))
    matched_checks()
    layer_checks()

