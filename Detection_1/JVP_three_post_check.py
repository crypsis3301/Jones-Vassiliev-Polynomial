#!/usr/bin/env python3
"""Three-post enumeration. Python 3.10+, standard library only.

Run without arguments for the theorem, or specify a maximum word length.
No bound is imposed on the three internal twists. All arithmetic is exact.
Use JVP_three_post_algebra.py for the symbolic derivation of the matrices.
"""
from itertools import product
from collections import Counter
from functools import lru_cache

def letter(u, p, g):
    """Multiply by 64 times the normalized generator at t=-4.

    The first four entries are the full sector. Each remaining pair
    omits one top label, in order. Lower case indicates inverse."""
    a, b, c, d = u[:4]
    inv = g.islower()
    i = 'XYZ'.index(g.upper())
    if i == 1:
        b, c = (c, b)
    if i < 2:
        if inv:
            v = [16 * a - 192 * b, -256 * b, -4 * a - 16 * b + 4 * c, 64 * b + 16 * d]
        else:
            v = [256 * a - 192 * b, -16 * b, 256 * a - 256 * b + 1024 * c, 64 * b + 256 * d]
        if i == 1:
            v[1], v[2] = (v[2], v[1])
    elif inv:
        v = [64 * a - 3840 * (b + d), -4096 * b, 64 * c + 1280 * d, -4096 * d]
    else:
        v = [64 * a - 60 * (b + d), -b, 64 * c + 20 * d, -d]
    for j in range(3):
        a, b = u[4 + 2 * j:6 + 2 * j]
        if i == 2 and j != p[2]:
            if inv:
                v.extend((64 * a - 3840 * b, -4096 * b))
            else:
                v.extend((64 * a - 60 * b, -b))
        elif i < 2 and p[2 - 2 * i] == j:
            if inv:
                v.extend((16 * a, -4 * a + 4 * b))
            else:
                v.extend((256 * a, 256 * a + 1024 * b))
        else:
            v.extend((64 * a, 64 * b))
    if i < 2:
        q = list(p)
        q[i], q[i + 1] = (q[i + 1], q[i])
        p = tuple(q)
    return (tuple(v), p)

def dots(u, L):
    """Evaluate all eight active sectors times 169 * 64**L."""
    a, b, c, d = u[:4]
    f = [169 << 6 * L] * 8
    for i in range(3):
        f[7 - (1 << i)] = 169 * u[4 + 2 * i] - 156 * u[5 + 2 * i]
    f[7] = 169 * a - 156 * (b + c) - 204 * d
    return f

@lru_cache(None)
def data(p, j):
    """Return the signed interlacement count and cleared coefficients of V-1.

    j is the index of the minus sign, or 3 for all plus."""
    inv = {(p[r], p[s]) for r in range(3) for s in range(r + 1, 3) if p[r] > p[s]}
    signs = [-1 if i == j else 1 for i in range(3)]
    m = sum((signs[a] * signs[b] for a, b in inv))
    ab = [(-17, 65) if i == j else (68, -65) for i in range(3)]
    coeff = [ab[0][k & 1] * ab[1][k >> 1 & 1] * ab[2][k >> 2] for k in range(8)]
    coeff[0] -= 3 ** 3 if j == 3 else 3 ** 2 * 48
    return (m, tuple(coeff))

def v2(z):
    return (z & -z).bit_length() - 1

def roots(A, B, C):
    """Every positive or negative exponent b with A*16**(2*b)+B*16**b+C=0."""
    opts = []
    if A and B:
        opts.append(v2(B) - v2(A))
    if B and C:
        opts.append(v2(C) - v2(B))
    if A and C and ((v2(C) - v2(A)) % 2 == 0):
        opts.append((v2(C) - v2(A)) // 2)
    for q in set(opts):
        if q % 4:
            continue
        value = ((A << (2*q)) + (B << q) + C if q >= 0
                 else A + (B << (-q)) + (C << (-2*q)))
        if value == 0:
            yield (q // 4)

@lru_cache(None)
def equal_table(m):
    """Use a superset of the winding table and clear powers of 16."""
    out = []
    for a, b in product(range(-3, 3), repeat=2):
        c = -m - a - b
        if -3 <= c <= 2:
            ks = (a, b, c)
            d = [sum((ks[i] for i in range(3) if z >> i & 1)) for z in range(8)]
            out.append((ks, [4 * (n - min(d)) for n in d]))
    return out

def solve(u, p, L):
    """All survivors of the winding bounds, signed sum and V(-4)=1."""
    f = dots(u, L)
    m, v = data(p, 3)
    w = [a * b for a, b in zip(f, v)]
    for k, shifts in equal_table(m):
        if not sum((a << d for a, d in zip(w, shifts))):
            yield (3, k)
    for j in range(3):
        m, v = data(p, j)
        w = [a * b for a, b in zip(f, v)]
        for i in range(3):
            if j == i:
                continue
            l = 3 - i - j
            x, y, z = (1 << i, 1 << l, 1 << j)
            for a in range(-2, 3):
                t = max(0, 4 * a)
                r = max(0, -4 * a)
                h = max(0, 4 * (a + m))
                g = max(0, -4 * (a + m))
                A = (w[y + z] << r) + (w[7] << t) << h
                B = ((w[y] << r) + (w[y + x] << t) << g) + ((w[z] << r) + (w[z + x] << t) << h)
                C = (w[0] << r) + (w[x] << t) << g
                assert A
                for b in roots(A, B, C):
                    if abs(b) < abs(a) or (abs(b) == abs(a) and i > l):
                        continue
                    ks = [0] * 3
                    ks[i] = a
                    ks[l] = b
                    ks[j] = b + a + m
                    yield (j, tuple(ks))
u0 = (1, 0, 0, 0, 1, 0, 1, 0, 1, 0)
p0 = (0, 1, 2)

def walk(N):
    """Stream reduced words with boundary Z absorbed, identifying XZ and ZX."""

    def rec(w, u, p, ns):
        if not w or w.rstrip('Xx')[-1:] not in ('z', 'Z'):
            yield (w, u, p, ns)
        if len(w) == N:
            return
        for g in 'XxYyZz':
            if w and g == w[-1].swapcase():
                continue
            if g in 'Zz' and 'Y' not in w.upper():
                continue
            if g in 'Xx' and w[-1:] in ('Z', 'z'):
                continue
            new = list(ns)
            if g.upper() == 'Z':
                new[p[2]] += 1 if g == 'Z' else -1
            yield from rec(w + g, *letter(u, p, g), tuple(new))
    yield from rec('', u0, p0, (0, 0, 0))

def inv(w):
    """Invert a free-group word."""
    return tuple((-x for x in w[::-1]))

def red(word):
    """Freely reduce."""
    w = []
    for i in word:
        if w and w[-1] == -i:
            w.pop()
        else:
            w.append(i)
    return tuple(w)

def cyc(w):
    """Freely and cyclically reduce."""
    w = red(w)
    i = 0
    while 2 * i < len(w) and w[i] == -w[-1 - i]:
        i += 1
    return w[i:len(w) - i]

def diagram(w, p, n, j, k):
    """Return oriented visits (positive overpass) and crossing signs.

    Track all eight top endpoints. After the lower twists, travel
    up E, down L1, up R1, etc. Opposite legs have opposite orientations."""
    paths = [[] for i in range(8)]
    dirs = [1, -1] * 4
    labels = list(range(8))
    signs = [0]

    def crossing(g):
        i = abs(g)
        d = 1 if g > 0 else -1
        if g < 0:
            i += 1
        a, b = (labels[i], labels[i + d])
        paths[a].append(len(signs))
        paths[b].append(-len(signs))
        signs.append(d * dirs[a] * dirs[b])
        labels[i], labels[i + d] = (b, a)
    blocks = {'X': (2, 1, 3, 2), 'Y': (4, 3, 5, 4), 'Z': (6, 5, 5, 6)}
    for g in w:
        for l in blocks[g.upper()]:
            crossing(l if g.isupper() else -l)
    for idx, label in enumerate(p):
        power = n[label] - k[label]
        for _ in range(2 * abs(power)):
            crossing((1 + 2 * idx) * (1 if power > 0 else -1))
    for i in reversed(range(3)):
        g = (2 * i + 2) * (1 if p[i] == j else -1)
        crossing(g)
        crossing(g)
        del labels[-3:-1]
    return (tuple((z for i, f in enumerate(paths) for z in f[::-dirs[i]])), signs)

def easy(D, s):
    """Remove Reidemeister I and II pairs in the spherical diagram."""
    while D:
        pos = {a: i for i, a in enumerate(D)}
        for a in D:
            b = D[pos[a] - 1]
            if a == -b:
                break
            if a * b > 0 and s[abs(a)] != s[abs(b)] and (-b in (D[pos[-a] - 1], D[(pos[-a] + 1) % len(D)])):
                break
        else:
            return D
        D = tuple((i for i in D if i not in (a, b, -a, -b)))
    return D

def rels(D, s):
    """A Wirtinger presentation with one arc per underpass."""
    m = len(D) // 2
    i = m
    arcs = {}
    for x in D:
        arcs[x] = i
        if x < 0:
            i = i % m + 1
    return [(i if s[x] == 1 else -i, arcs[-x], -i if s[x] == 1 else i, -(arcs[-x] % m + 1)) for x, i in arcs.items() if x > 0]

def simplify(r, q):
    """Replace more than half a cyclic relator in another by the inverse complement."""
    l = len(r)
    t = l // 2 + 1
    for y in (r, inv(r)):
        yy = y + y
        qq = q + q
        for a, u in enumerate(y):
            if u not in q:
                continue
            sub = yy[a:a + t]
            for b, v in enumerate(q):
                if u == v and qq[b:b + t] == sub:
                    return cyc(inv(yy[a + t:a + l]) + qq[b + t:b + len(q)])
    return None

def eliminate(R, full=False, enough_abelian=False):
    """Reduce by exact Tietze moves. Failure is inconclusive.

    Eliminating a generator which occurs once in r does not change
    the group. The cost and cutoff only control the order and runtime."""
    count = len(R)
    if count <= 1:
        return True
    R = [cyc(r) for r in R]
    while True:
        R = [r for r in R if r]
        if not R:
            return count == 1
        if enough_abelian and count == 2:
            # Two remaining generators commuting suffices for all fillings.
            if any(len(v) == 4 and v[0] == -v[2] and v[1] == -v[3]
                   and abs(v[0]) != abs(v[1]) for v in R):
                return True
        R.sort(key=len)
        if len(R[0]) >= 4:
            costs = Counter((abs(x) for r in R for x in r))
            opts = [((len(r) - 2) * (costs[abs(u)] - 1) - len(r), idx, i, u) for idx, r in enumerate(R) for i, u in enumerate(r) if r.count(u) + r.count(-u) == 1]
            if opts:
                cost, ix, i, u = min(opts)
            if full or not opts or cost > 0:
                done = False
                for a, r in enumerate(R):
                    for b in range(a + 1, len(R)):
                        m = simplify(r, R[b])
                        if m is not None:
                            R[b] = m
                            done = True
                            break
                    if done:
                        break
                if done:
                    continue
                if not opts or cost > 160:
                    return False
        else:
            ix = 0
            i = 0
            u = R[0][0]
            if R[0].count(u) + R[0].count(-u) != 1:
                return False
        r = R.pop(ix)
        count -= 1
        a = r[i + 1:] + r[:i]
        b = inv(a)
        R = [cyc((v for z in q for v in (b if z == u else a if z == -u else (z,)))) if u in q or -u in q else q for q in R]

def check(D, s, full=False):
    """Try both diagram and mirror."""
    return eliminate(rels(D, s), full) or eliminate(rels(tuple((-i for i in D)), [-i for i in s]), full)

def artin(w):
    """Free-group images of four center meridians under the Artin action."""
    p = [(j,) for j in range(1, 5)]
    for g in w:
        i = 'XYZ'.index(g.upper())
        for _ in range(2 if i == 2 else 1):
            a, b = p[i:i + 2]
            if g.isupper():
                p[i:i + 2] = (red(a + b + inv(a)), a)
            else:
                p[i:i + 2] = (b, red(inv(b) + a + b))
    return tuple(p)

def key(w):
    """Append full suffix twists to normalize linking with the traveler.

    Equal keys certify braid equality after those twists. We cache
    only with the same winding triple and terminal signs."""
    a, b, c, d = artin(w)
    p = [a, b, c, d]
    ns = [0] * 3
    for i in range(3):
        r = p[i]
        ns[i] = sum((1 if z == 4 else -1 for z in r[:len(r) // 2] if abs(z) == 4))
        suffix = red(sum(p[i:], ()))
        conj = red((inv(suffix) if ns[i] > 0 else suffix) * abs(ns[i]))
        for j in range(i, 4):
            p[j] = red(conj + p[j] + inv(conj))
    return tuple(p)

def certify(D, s):
    """Try additional cyclic basepoints or the reverse traversal if needed."""
    if check(D, s):
        return True
    if check(D, s, True):
        return True
    for d in (D[::-1], D):
        for u in [d, tuple((-x for x in d))]:
            eps = s if u is d else [-i for i in s]
            for ix in (len(u) // 2, 1, len(u) // 3, len(u) * 3 // 4, 0):
                if eliminate(rels(u[ix:] + u[:ix], eps)):
                    return True
    # Only the search order changes. All successful reductions are exact.
    from random import Random
    for seed in range(64):
        for v, eps in ((D, s), (tuple(-i for i in D), [-i for i in s])):
            R = rels(v, eps)
            Random(seed).shuffle(R)
            if eliminate(R):
                return True
    return False

def run(limit):
    from itertools import permutations
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    seen = set()
    words, hits, proofs = Counter(), Counter(), Counter()
    for w, u, p, n in walk(limit):
        words[p] += 1
        survivors = list(solve(u, p, len(w)))
        if not survivors:
            continue
        braid = key(w)
        for j, k in survivors:
            hits[p] += 1
            if (braid, j, k) in seen:
                continue
            visits, signs = diagram(w, p, n, j, k)
            assert len(visits) == 2 * (len(signs) - 1)
            assert certify(easy(visits, signs), signs), (w, p, n, j, k)
            proofs[p] += 1
            seen.add((braid, j, k))
    print("Order   Words   Survivors   Group proofs")
    for p in permutations(range(3)):
        name = "ABC" + "".join("ABC"[i] for i in reversed(p))
        print(f"{name} {words[p]:7} {hits[p]:10} {proofs[p]:10}")
    totals = tuple(sum(c.values()) for c in (words, hits, proofs))
    print("Total", *totals)
    if limit == 8:
        assert totals == (75041, 62172, 4816)
    if limit == 9:
        assert totals == (317829, 189737, 8144)
    print("All survivors certified cyclic.")

if __name__ == "__main__":
    import sys
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    if limit < 0:
        raise ValueError("Length must be nonnegative")
    run(limit)
