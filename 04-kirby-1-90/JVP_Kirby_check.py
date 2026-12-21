#!/usr/bin/env python3
"""Exact regression checks for the two reductions of Kirby Problem 1.90.

No dependencies. Tests use finite fields and integers, never floats.
Brute force on small examples, not a general Pfaffian solver. Python 3.10+.
"""
from itertools import product, combinations
from math import comb
from random import Random


def choose(n, r):
    return comb(n, r) if n >= 0 else (-1)**r * comb(-n+r-1, r)


def check_tensors(p):
    # A=A0*(1+h) at a primitive eighth root, through degree four.
    root = next(x for x in range(p) if pow(x, 4, p) == p-1)
    eq = (1, 0, 0, 0, 0)
    zero = (0,)*len(eq)

    def mono(k):
        return tuple(pow(root, k, p)*choose(k, r) % p for r in range(len(eq)))

    def scale(t, c):
        return tuple(c*x % p for x in t)

    def add(a, b):
        return tuple((x+y) % p for x, y in zip(a, b))

    def mul(a, b):
        return tuple(sum(a[j]*b[r-j] for j in range(r+1)) % p for r in range(len(eq)))

    delta = scale(add(mono(2), mono(-2)), -1)

    def crossing(e):
        a, b = mono(e), mono(-e)
        f = [zero]*16
        f[0] = f[15] = a
        f[5] = f[10] = b
        f[6] = add(a, scale(mono(2-e), -1))
        f[9] = add(a, scale(mono(-2-e), -1))
        assert add(add(mul(f[6], f[9]), scale(mul(b, b), -1)),
                   scale(mul(a, a), -1)) == delta
        flip = 6 if f[6][0] else 9
        g = [f[j ^ flip][0]*pow(f[flip][0], -1, p) % p for j in range(16)]
        assert g[0] == 1 and not any(g[j] for j in (5, 10, 15))
        assert (g[12]*g[3] + g[6]*g[9]) % p == 0
        assert all(t[0] or t == zero for t in f)
        return f

    gates = {s: crossing(s) for s in (-1, 1)}
    tested = 0
    for n in range(1, 6):
        for word in product((-1, 1), repeat=n):
            # Direct bracket. Every successive cup-cap adds one loop.
            direct = zero
            for choices in product((0, 1), repeat=n):
                k = sum(choices)
                term = mono(sum(e*(1-2*c) for e, c in zip(word, choices)))
                for _ in range(k-1 if k else 1):
                    term = mul(term, delta)
                direct = add(direct, term)
            # Cut the left closure strand and pin both ends to zero.
            expanded = zero
            for right in (0, 1):
                for interior in product(range(4), repeat=n-1):
                    states = (right,) + interior + (right,)
                    entries = [scale(mono(2-4*right), -1)]
                    for i, e in enumerate(word):
                        j = states[i+1]
                        idx = 4*states[i] + (j % 2)*2 + j//2
                        entries.append(gates[e][idx])
                    if any(t[0] == 0 for t in entries):
                        continue
                    factor, base = eq, 1
                    for t in entries:
                        base = base*t[0] % p
                        factor = mul(factor, scale(t, pow(t[0], -1, p)))
                    expanded = add(expanded, scale(factor, base))
            assert expanded == direct
            tested += 1
    print(f"F_{p}  {tested} bracket expansions through degree 4")


def sign(order):
    return (-1)**sum(x > y for x, y in combinations(order, 2))


def pf(a):
    if not a:
        return 1
    return sum((-1)**(j+1)*a[0][j]*pf(
        [row[1:j]+row[j+1:] for row in a[1:j]+a[j+1:]])
        for j in range(1, len(a)) if a[0][j])


def sub(a, indices):
    return [[a[i][j] for j in indices] for i in indices]


def check_minors(p):
    rng = Random(190)
    checked = 0
    for size in (6, 8):
        for rank in range(0, size+1, 2):
            # M=U J U^T with independent columns, then permute vertices.
            u = [[int(i == j) if i < rank else rng.randrange(p)
                  for j in range(rank)] for i in range(size)]
            rng.shuffle(u)
            a = [[sum(x[i]*y[i+1]-x[i+1]*y[i] for i in range(0, rank, 2)) % p
                  for y in u] for x in u]
            block = next(b for b in combinations(range(size), rank) if pf(sub(a, b)) % p)
            block = list(block)
            for d in range(0, 5, 2):
                for D in combinations(range(size), d):
                    free = [j for j in range(size) if j not in D]
                    ref = pf(sub(a, free)) % p
                    if size-rank > d:
                        assert ref == 0
                    else:
                        bordered = [row[:] + [int(i == j) for j in D]
                                    for i, row in enumerate(a)]
                        bordered += [[-int(i == j) for i in range(size)]+[0]*d for j in D]
                        perm = block + [j for j in range(size+d) if j not in block]
                        b = sub(bordered, perm)
                        # Eliminate the chosen block via skew Schur complements.
                        out = sign(perm)
                        for _ in range(rank//2):
                            k = next(k for k in range(1, len(b)-(size+d-rank)) if b[0][k] % p)
                            if k != 1:
                                b[1], b[k] = b[k], b[1]
                                for row in b:
                                    row[1], row[k] = row[k], row[1]
                                out *= -1
                            out = out*b[0][1] % p
                            inv = pow(b[0][1], -1, p)
                            b = [[(b[i][j]+(b[1][i]*b[0][j]-b[0][i]*b[1][j])*inv) % p
                                  for j in range(2, len(b))] for i in range(2, len(b))]
                        pairorder = [z for k, x in enumerate(D) for z in (x, size+k)] + free
                        assert (sign(pairorder)*out*pf(b)) % p == ref
                    checked += 1
    print(f"F_{p}  {checked} signed Pfaffian minor checks")


def components(n, edges, bits):
    labels = list(range(n))
    for (s, t), live in zip(edges, bits):
        if live:
            a, b = labels[s], labels[t]
            labels = [a if j == b else j for j in labels]
    return len(set(labels)), labels[0] == labels[1]


def check_reduction(p):
    w = next(i for i in range(2, p) if (1+i+i*i) % p == 0)
    zeta = 1+w
    alpha, beta = w, w+2
    half = pow(2, -1, p)
    A = next(i for i in range(1, p) if pow(i, -4, p) == w)
    delta = (-A**2 - pow(A, -2, p)) % p
    assert delta**2 % p == 1
    qprime = (1-pow(w, -2, p)) % p
    delta_log = qprime*half % p
    a_log = -pow(4*w, -1, p)
    z_log = -pow(w, -1, p)  # logarithmic derivative of 1+z

    def network(tree, index, s, t, new):
        edges = [(s, t)]
        u, h, trees, forests = zeta, 0, 1, 1
        # Use s and t as variable endpoints. When extending in series
        # first rename the old t to a fresh vertex.
        for op in ("S" if tree else "P") + "SSPP"*index:
            if op == "S":
                edges = [(new if x == t else x, new if y == t else y) for x, y in edges]
                edges.append((new, t))
                new += 1
                h = (h+(1-u)*(1-zeta)) % p
                u, forests = u*zeta % p, forests+trees
            else:
                edges.append((s, t))
                u, trees = (1-(1-u)*(1-zeta)) % p, trees+forests
        assert (trees % 2, forests % 2) == (int(tree), int(not tree))
        assert u == ((alpha if tree else beta)+index*beta) % p
        return new, edges, h

    def bracket_extract(n, E):
        # Unnormalized alternating medial bracket and its t-derivative.
        # Divide out the prefactors at the end. Writhe cancels identically.
        m = len(E)
        value = deriv = trees = 0
        terms = {}
        for k in range(1, n+1):
            for j in range(m+1):
                loops = 2*k-n+j-1
                term = pow(A, 2*j-m, p)*pow(delta, loops, p) % p
                terms[k, j] = term, term*((2*j-m)*a_log + loops*delta_log) % p
        for bits in product((0, 1), repeat=m):
            k, _ = components(n, E, bits)
            j = sum(bits)
            trees += (k == 1 and j == n-1)
            v, d = terms[k, j]
            value += v
            deriv += d
        assert trees % 2 == 1
        c = pow(A, -m, p)*pow(delta, -n-1, p)*pow(-pow(w, -1, p), m, p) % p
        assert value % p == c
        dc = c*(-m*a_log-(n+1)*delta_log+m*z_log)
        return (deriv-dc)*pow(c*qprime, -1, p) % p

    def prob(bits, values):
        v = 1
        for live, a in zip(bits, values):
            v = v*(a if live else 1-a) % p
        return v

    def lagrange(table):
        out = 0
        for x, y in table.items():
            for a in table:
                if a != x:
                    y = y*(half-a)*pow(x-a, -1, p) % p
            out += y
        return out % p

    def recover(n, edges):
        # The first n-1 edges are the chosen spanning tree.
        m = len(edges)
        tab = {}
        for i in range(n):
            row = {}
            for j in range(m-n+2):
                new, all_edges, correction = n, [], 0
                for k, (s, t) in enumerate(edges):
                    tree = k < n-1
                    new, net, dh = network(tree, i if tree else j, s, t, new)
                    all_edges.extend(net)
                    correction += dh
                u, v = (alpha+i*beta) % p, (beta+j*beta) % p
                expected = sum(components(n, edges, bits)[0] *
                               prob(bits, [u]*(n-1)+[v]*(m-n+1))
                               for bits in product((0, 1), repeat=m)) % p
                if len(all_edges) <= 14:
                    from_deriv = (bracket_extract(new, all_edges)-correction) % p
                    assert from_deriv == expected
                    row[v] = from_deriv
                else:
                    row[v] = expected
            tab[u] = lagrange(row)
        return lagrange(tab)

    for n, E in [(2, [(0, 1)]), (2, [(0, 1)]*2),
                 (3, [(0, 2), (2, 1)]), (3, [(0, 2), (2, 1), (0, 1)])]:
        r = (1-2*(recover(n, E)-recover(n, E+[(0, 1)]))) % p
        direct = sum(components(n, E, bits)[1] for bits in product((0, 1), repeat=len(E)))
        assert r == direct*pow(half, len(E), p) % p
    print(f"F_{p}  component identities, tree parity and interpolation passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O for active assertions.")
    for prime in (97, 193, 241):
        check_tensors(prime)
        check_minors(prime)
        check_reduction(prime)
    print("All checks passed.")
