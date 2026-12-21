#!/usr/bin/env python3
"""Checks for Logarithmic averages and two crossing signs on shadow cubes.

Run python3 JVP_log_average_check.py, Python 3.10+, standard library only.
Small map counts use the known theorem through 24 crossings only to
identify the Jones units as unknots. The marked braid has an independent
reduction certificate for each unknot resolution.
"""
from collections import Counter, deque
from itertools import product
from fractions import Fraction as Fr
from math import comb, log, sqrt


def pairings(n):
    """All paired linear words on 2n positions."""
    def rec(rest, pairs):
        if not rest:
            yield pairs
            return
        for j in range(1, len(rest)):
            yield from rec(rest[1:j] + rest[j+1:], pairs + [(rest[0], rest[j])])
    yield from rec(list(range(2*n)), [])


def planar_count(pairs):
    # Incoming/outgoing darts at visit i are 2i and 2i+1.
    n = len(pairs)
    m = 4*n
    rev = [(i+1 if i % 2 else i-1) % m for i in range(m)]
    total = 0
    for mask in range(1 << n):
        nxt = [0]*m
        for b, (i, j) in enumerate(pairs):
            rot = (2*i, 2*j, 2*i+1, 2*j+1)
            if mask >> b & 1:
                rot = rot[::-1]
            for x, y in zip(rot, rot[1:] + rot[:1]):
                nxt[rev[x]] = y
        faces = 0
        for i in range(m):
            if nxt[i] == -1:
                continue
            faces += 1
            while nxt[i] != -1:
                nxt[i], i = -1, nxt[i]
        total += (faces == n+2)
    return total


def graph(pairs):
    return [{j for j, (p, q) in enumerate(pairs) if (a < p < b) != (a < q < b)}
            for a, b in pairs]


def components(G):
    left = set(range(len(G)))
    while left:
        seen = {left.pop()}
        todo = list(seen)
        while todo:
            new = G[todo.pop()] - seen
            todo.extend(new)
            seen |= new
            left -= new
        yield seen


def jones_cube(pairs):
    # Each traversal segment i runs from visit i to visit i+1.
    n = len(pairs)
    data = []
    for state in range(1 << n):
        parent = list(range(2*n))
        def root(x):
            x %= 2*n
            while x != parent[x]:
                x = parent[x]
            return x
        for k, (i, j) in enumerate(pairs):
            if state >> k & 1:
                parent[root(i-1)] = root(j-1)
                parent[root(i)] = root(j)
            else:
                parent[root(i-1)] = root(j)
                parent[root(i)] = root(j-1)
        loops = len({root(x) for x in parent})
        m = loops-1
        data.append({4*i-2*m: (-1)**m * comb(m, i) for i in range(m+1)})

    def step(P, Q, s):
        tmp = Counter({k+s: c for k, c in P.items()})
        tmp.update({k-s: c for k, c in Q.items()})
        return {k: c for k, c in tmp.items() if c}

    for k in range(n):
        b = 1 << k
        for mask in range(1 << n):
            if mask & b:
                continue
            P, Q = data[mask], data[mask | b]
            data[mask], data[mask | b] = step(P, Q, 1), step(P, Q, -1)
    for mask, P in enumerate(data):
        writhe = n-2*mask.bit_count()
        assert all((3*writhe-k) % 4 == 0 for k in P)
        V = {(3*writhe-k)//4: (-1)**n * c for k, c in P.items()}
        assert sum(V.values()) == 1 and sum(k*c for k, c in V.items()) == 0
        yield V


def map_check(N=6):
    A, P = [1], [0]
    for n in range(1, N+1):
        shadows = A_n = P_n = 0
        face = Counter()
        for pairs in pairings(n):
            p = planar_count(pairs)
            if not p:
                continue
            shadows += p
            units = p * sum(v == {0: 1} for v in jones_cube(pairs))
            assert units > 0
            A_n += units
            comps = list(components(graph(pairs)))
            if len(comps) == 1:
                P_n += units
            dim = 0
            for C in comps:
                visits = [x for i in C for x in pairs[i]]
                if max(visits)-min(visits)+1 == len(visits):
                    dim += len(C)
            face[dim] += units
        A.append(A_n)
        P.append(P_n)
        # Check the full generating function for interval-face dimensions
        # at this coefficient, evaluated at q=0,...,n. Degree is at most n.
        for q in range(n+1):
            C = [P[i]*(q**i-1) for i in range(n+1)]
            B = [1]
            for i in range(1, n+1):
                B.append(sum(C[j]*B[i-j] for j in range(1, i+1)))
            # B = 1/(1-C), F = sum_m A_m z^m B^(2m+1)
            def mul(f, g):
                return [sum(f[j]*g[i-j] for j in range(i+1)) for i in range(n+1)]
            f = B[:]
            rhs = 0
            for m in range(n+1):
                rhs += A[m]*f[n-m]
                f = mul(mul(f, B), B)
            assert rhs == sum(c*q**j for j, c in face.items())
        print(f'n={n}: shadows={shadows}, unknots={A_n}, connected unknots={P_n}, '
              f'dimension counts={dict(sorted(face.items()))}')
    return A, P


def braid_pairs(word):
    pos = 1
    visits = []
    for _ in range(3):
        for k, a in enumerate(word):
            i = abs(a)
            if pos in (i, i+1):
                pos = 2*i+1-pos
                visits.append(k)
        if pos == 1:
            break
    assert len(visits) == 2*len(word)
    times = [[] for _ in word]
    for j, k in enumerate(visits):
        times[k].append(j)
    return times


def inv(w):
    return tuple(-a for a in reversed(w))


def reduces(w):
    # Use cyclic rotations and the six-letter braid relator in both directions.
    rel = (1, 2, 1, -2, -1, -2)
    rules = {r[:3]: inv(r[3:]) for t in (rel, inv(rel))
             for i in range(6) for r in (t[i:]+t[:i],)}
    def rep(v):
        return min((v[i:]+v[:i] for i in range(len(v))), default=())
    seen = {rep(w)}
    todo = deque(seen)
    while todo:
        v = todo.popleft()
        if len(v) == 2 and abs(v[0]) != abs(v[1]):
            return True
        for i in range(len(v)):
            t = v[i:]+v[:i]
            moves = []
            if t[0] == -t[1]:
                moves.append(t[2:])
            if t[:3] in rules:
                moves.append(rules[t[:3]] + t[3:])
            for x in moves:
                y = rep(x)
                if y not in seen:
                    seen.add(y)
                    todo.append(y)
    return False


def bigon_check():
    w = (1, 1, 1, 2, 1, 1, 2, 2)
    pairs = braid_pairs(w)
    G = graph(pairs)
    assert len(list(components(G))) == 1 and G[0]-{1} == G[1]-{0}
    V = list(jones_cube(pairs))
    unit = {i for i, v in enumerate(V) if v == {0: 1}}
    assert all(reduces(tuple(-x if m >> i & 1 else x for i, x in enumerate(w)))
               for m in unit)
    f = [sum(k*k*c for k, c in v.items())//2 for v in V]
    Z2 = {i for i, u in enumerate(f) if not u}
    assert (len(unit), len(Z2), Z2-unit) == (116, 118, {48, 207})
    assert V[48] == {1: 2, 2: -2, 3: 3, 4: -3, 5: 2, 6: -2, 7: 1}
    small = list(jones_cube(braid_pairs(w[2:])))
    for m in range(256):
        signs = [1-2*(m >> i & 1) for i in range(8)]
        for i in range(8):
            assert 2*(f[m ^ (1 << i)]-f[m]) == 3*signs[i]*sum(signs[j] for j in G[i])
        if m % 4 in (1, 2):
            assert V[m] == small[m >> 2]
        else:
            L = sum(signs[i] for i in G[0]-{1})
            assert L % 2 == 1
            assert 2*(f[m]-f[m ^ 1]) == -3*(1+signs[0]*L)
    def coh(M, i, j):
        return sum(((m >> i) ^ (m >> j)) & 1 == 0 for m in M)
    bias = {(i, j): coh(Z2, i, j)*len(unit)-coh(unit, i, j)*len(Z2)
            for i, row in enumerate(G) for j in row if j > i}
    assert sum(bias.values()) == 0 and bias[0, 1] > 0
    assert coh(unit, 0, 1) == 44 and coh(Z2, 0, 1) == 46
    print('Bigon: all 256 resolutions, 116 certified unknots, 118 quadratic zeros.')
    print('Opposite 72 in both sets. Symbol, switch, deletion and bias identities passed.')


def burau(w):
    a, b, c, f = 1, 0, 0, 1
    for x in w:
        if abs(x) == 1:
            b, f = b+x*a, f+x*c
        else:
            a, c = a-(x//2)*b, c-(x//2)*f
    return a, b, c, f


def balanced(r, bits):
    if r == 1:
        return (2, 2 if bits & 1 else -2)
    h = r//2
    x = balanced(h, bits)
    y = balanced(h, bits >> h)
    G = conjugators[h]
    v = G+y+inv(G)
    return x+v+inv(x)+inv(v)


conjugators = {}


def commutators():
    for r in (1, 2, 4, 8, 16):
        word = balanced(r, (1 << r)-1)
        a, b, c, f = burau(word)
        assert a*f-b*c == 1 and (a+f) % 4 == 2 and (c or b)
        conjugators[r] = (1, 1) if c else (2, 2)
        det, s, t = max((abs(a+f-a*s*t+c*s-b*t-2), s, t)
                        for s, t in product((1, -1), repeat=2))
        assert det > 1
        full = word+(s, 2*t)
        assert len(full) == (14*r*r-2)//3
        if r >= 2:
            assert len(list(components(graph(braid_pairs(full))))) == 1
        tests = range(2**r-1) if r <= 8 else [(1 << r)-1-(1 << j) for j in range(r)]
        for bits in tests:
            v = balanced(r, bits)
            assert tuple(map(abs, v)) == tuple(map(abs, word))
            stack = []
            for x in v:
                if stack and stack[-1] == -x:
                    stack.pop()
                else:
                    stack.append(x)
            assert not stack
        print(f'r={r}, length={len(full)}, |V(-1)| has {len(str(det))} digits, '
              f'{len(tests)} inactive assignments freely reduced.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    A, P = map_check()
    assert A == [1, 4, 32, 332, 4016, 53828, 775968]
    assert P == [0, 4, 0, 12, 48, 260, 2304]
    # Iterate with explicit downward rounding to keep denominators small.
    y = Fr(1)
    for step in range(25):
        h = 1+sum(c*(y*y/24)**j for j, c in enumerate(P))
        y = Fr((h*10**8)//1, 10**8)
    a0 = Fr(12773, 10000)
    assert y > a0
    v = 1-2*sum(j*c*a0**(2*j-1)/24**j for j, c in enumerate(P) if j)
    assert 0 < v < Fr(5451, 10000)
    # log(2) = 2 atanh(1/3), geometric bound on the tail.
    log2 = sum(Fr(2, (2*j+1)*3**(2*j+1)) for j in range(10)) + Fr(9, 4*3**21)
    assert v*log2 < Fr(378, 1000)
    assert v*log2*a0**(-49) < Fr(234, 10**8)
    print('Refined rates: full < 0.378, interval face < 2.34e-6.')
    bigon_check()
    commutators()
    a = 3-sqrt(3)
    bound = log(2)*a**(-49)/sqrt(3)
    assert bound < 3.56e-6
    print(f'Curl-only interval bound using detection through 24: {bound:.10g}')
    print('All checks passed.')
