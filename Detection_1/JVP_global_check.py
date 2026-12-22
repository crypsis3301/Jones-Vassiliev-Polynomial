#!/usr/bin/env python3
"""Exact local calculations for JVP_global.tex. Run with Python 3 and SymPy."""
from functools import lru_cache
from itertools import product
from math import gcd
import sympy as s

x = s.Symbol('x')
t = x**2
delta = -x - 1/x
S = 1 + t + 1/t


def paths(n, d):
    """Link states. -1 marks an unmatched end, paired ends store each other's indices."""
    for steps in product((1, -1), repeat=n):
        if sum(steps) != d:
            continue
        f, stack = [-1]*n, []
        for i, step in enumerate(steps):
            if step == 1:
                stack.append(i)
            elif stack:
                j = stack.pop()
                f[i], f[j] = j, i
            else:
                break
        else:
            yield tuple(f)


def cap(f, i):
    a, b = f[i:i+2]
    if a == i+1:
        return f, delta
    if a == b == -1:
        return f, 0
    h = list(f)
    h[i:i+2] = [i+1, i]
    if a != -1:
        h[a] = b
    if b != -1:
        h[b] = a
    return tuple(h), 1


def red(M):
    return M.applyfunc(s.cancel)


def blocks(d):
    states = list(paths(5, d))
    dim = len(states)
    I = s.eye(dim)

    @lru_cache(None)
    def E(i):
        M = s.zeros(dim)
        for j, f in enumerate(states):
            g, weight = cap(f, i-1)
            M[states.index(g), j] = weight
        return M

    def word(*indices):
        return red(s.prod(I+x*E(i) for i in indices)/t)

    B = word(4, 3, 3, 4)
    X = word(2, 1, 3, 2)
    A = red(X*B*X.inv())
    F = red((I-E(1)/delta)*(I-E(3)/delta))
    K = [j for j, f in enumerate(states) if f[0] != 1 and f[2] != 3]
    U = F[:, K]
    assert red(U*F[K, :]-F).is_zero_matrix
    assert U[K, :] == s.eye(len(K))
    for M in [A, B]:
        assert red(M*F-F*M).is_zero_matrix
    assert red((B-I)*(B-t**2*I)*(B-I/t)).is_zero_matrix
    assert red((B-t**2*I)*(B-I/t)*(I-E(3)/delta)).is_zero_matrix
    assert red((B-I)*E(3)).is_zero_matrix
    A, B = [red((M*U)[K, :]) for M in (A, B)]
    z = s.Symbol('z')
    expected = {1: (z-1)*(z-t**2), 3: (z-t**3)*(z-1/t), 5: z-1/t**2}
    assert s.cancel((A*B).charpoly(z).as_expr()-expected[d]) == 0
    assert all(s.Poly(s.denom(s.cancel(c)), x).is_monomial for c in list(A)+list(B))
    if d != 5:
        for M in [A, B]:
            assert s.cancel(M.charpoly(z).as_expr()-(z-t**2)*(z-1/t)) == 0
            assert M.subs(x, 1) == M.subs(x, -1) == s.eye(2)
        h, k = [M.diff(x).subs(x, 1)/2 for M in (A, B)]
        assert not (h*k-k*h).is_zero_matrix
        assert (h+k).trace()**2 - 4*(h+k).det() == {1:4, 3:16}[d]
    # Matrices at x=1 check that all TL basis diagrams act independently.
    return dim, [E(i).subs(x, 1) for i in range(1,5)]


def faithfulness():
    blocks_at_one = [blocks(d) for d in (1,3,5)]
    assert sum(dim**2 for dim, _ in blocks_at_one) == 42
    gen = [s.diag(*(E[i] for _, E in blocks_at_one)) for i in range(4)]

    def vec(M):
        return [M[i,j] for lo, hi in [(0,5),(5,9),(9,10)]
                for i in range(lo, hi) for j in range(lo, hi)]
    # A nonzero minor modulo 101 gives the same lower bound over Q.
    basis, waiting = {}, [s.eye(10)]
    while waiting and len(basis) < 42:
        M = waiting.pop()
        v = [int(a)%101 for a in vec(M)]
        for i in range(42):
            if v[i]:
                if i not in basis:
                    basis[i] = [a*pow(v[i], -1, 101)%101 for a in v]
                    waiting.extend(E*M for E in gen)
                    break
                v = [(a-v[i]*b)%101 for a,b in zip(v, basis[i])]
    assert len(basis) == 42
    print("TL5 rank 42, local spectra and the two Lie algebra gaps verified.")


def branching(n=60):
    row = [2,2,1]
    for q in range(3,n+1):
        previous = row
        row = [sum(previous[max(l-1,0):l+2]) for l in range(q+1)]
        data = [(row[l], tuple(range(max(0,l-1),min(l+2,q-1)))) for l in range(q)]
        assert len(set(data)) == q
        if q >= 4:
            assert min(previous[:-1]) >= 3
        for L in range(1,q):
            assert -2 < s.Rational(2,2*L+1) < 1
            assert -2 < -s.Rational(2*L-1,2*L+1) < 1
    print("Branch support and dimension checks through", n, "posts.")


def valuation(n, p):
    assert n != 0
    a, b = s.fraction(s.cancel(n))
    def power(m):
        m, count = abs(int(m)), 0
        while m%p == 0:
            count, m = count+1, m//p
        return count
    return power(a)-power(b)


def rational_tests():
    for m in range(1,40,2):
        for n in range(1,40,2):
            if m == n or gcd(m,n) != 1 or (m-n)%4:
                continue
            t0 = s.Rational(m,n)
            for y in (t0, 1/t0):
                b = (1-y**3)/(1+y)
                assert valuation(1-b,2) == 0
                assert valuation(b,2) == valuation(t0-1,2)-1
    print("Rational valuation samples verified.")


def spin_rank(r, prime=101):
    """Direct matrices on highest weight 1, in the polynomial sl2 model.

    Degree vector is (1,2,...,2). H_i = h0*hi/2 + e0*fi + f0*ei.
    At small r verify full traceless Lie rank without the induction.
    """
    degrees = (1,) + (2,)*r
    def weight(down):
        return [a for a in product(*(range(d+1) for d in degrees)) if sum(a) == down]
    domain, target = weight(r), weight(r-1)
    raising = s.zeros(len(target), len(domain))
    for c, a in enumerate(domain):
        for i, m in enumerate(a):
            if m:
                b = list(a)
                b[i] -= 1
                raising[target.index(tuple(b)), c] = m
    U = s.Matrix.hstack(*raising.nullspace())
    k = U.cols
    rows = list(U.T.rref()[1])
    factor = U[rows,:].inv()
    generators = []
    for i in range(1,r+1):
        A = s.zeros(len(domain))
        for c, a in enumerate(domain):
            A[c,c] = (1-2*a[0])*(1-a[i])
            for j, l in ((0,i), (i,0)):
                if a[j] and a[l] < degrees[l]:
                    b = list(a)
                    b[j] -= 1
                    b[l] += 1
                    A[domain.index(tuple(b)), c] = a[j]*(degrees[l]-a[l])
        H = factor*(A*U)[rows,:]
        assert A*U == U*H
        generators.append(k*H-H.trace()*s.eye(k))

    def residue(a):
        m, n = s.fraction(a)
        return int(m)*pow(int(n), -1, prime)%prime
    generators = [H.applyfunc(residue) for H in generators]
    basis, waiting = {}, generators[:]
    while waiting and len(basis) < k*k-1:
        A = waiting.pop()
        v = [int(a)%prime for a in A]
        for i in range(len(v)):
            if not v[i]:
                continue
            if i in basis:
                v = [(a-v[i]*b)%prime for a,b in zip(v, basis[i])]
            else:
                basis[i] = [a*pow(v[i], -1, prime)%prime for a in v]
                M = s.Matrix(k,k,basis[i])
                waiting.extend(H*M-M*H for H in generators)
                break
    assert len(basis) == k*k-1
    print(f"{r} posts, dimension {k}, traceless Lie rank {len(basis)}.")


def limiting_deficits():
    h, K2, K3, j = s.symbols("h K2 K3 j", real=True)
    r = -s.I*s.exp(-s.I*h/2)*s.sin(3*h/2)/s.cos(h)
    D = 2*K2*h**2 + 4*s.I*K3*h**3/3
    c = s.Rational
    y = c(3,2) - 4*K2/3
    w = 2*K2/3 + 8*K3/9 + c(3,4)
    assert s.simplify(s.series(-D/r-r, h, 0, 3).removeO()-s.I*y*h-w*h**2) == 0
    for q, k2, k3 in [(4+2*j,4+2*j,0), (3+2*j,6+2*j,6), (3+j,0,0)]:
        margin = (q*(q-1)*w-y**2).subs({K2:k2, K3:k3})
        assert all(a > 0 for a in s.Poly(margin, j).all_coeffs())
    print("Pair deficit expansion and strict disk inequalities verified for all q >= 3.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    faithfulness()
    branching()
    rational_tests()
    limiting_deficits()
    for r in (2,3,4):
        spin_rank(r)
