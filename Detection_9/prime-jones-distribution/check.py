"""Exact arithmetic for Sections 5 and 7 of the distribution paper.

No knot tables or floating arithmetic. Uses the rational tangle recursion
and a separate determinant computation on the Seifert relations.
These checks do not verify the group, placement or recognition theorems.
Run with Python 3.9 or newer, assertions enabled.
"""
from itertools import permutations
from math import gcd, prod


def adjacent(word):
    # First entry is a twist. Each later entry follows a quarter turn.
    a, b = word[0], 1
    for j in word[1:]:
        a, b = j*a - b, a
    if b < 0:
        a, b = -a, -b
    assert gcd(a, b) == 1
    return a, b


def channels(word, m):
    # Pair in I,e/d. Projectors are used only when d^2 is invertible.
    d2 = (2-2-pow(2, -1, m)) % m
    assert gcd(d2, m) == 1
    u, v = 1, 0
    for i, j in enumerate(word):
        if i:
            u, v = v, d2*u
        v = (pow(2, j, m)*(u+v)-u) % m
    return u, (u+v) % m


def determinant(mat):
    n = len(mat)
    return sum((-1)**sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
               * prod(row[p[i]] for i, row in enumerate(mat))
               for p in permutations(range(n)))


def turn_and_add(pair, j):
    a, b = pair
    return j*a-b, a


def ell_for_pair(fractions):
    (_,p),(_,q) = fractions
    ell, rem = divmod(p-q-1, q*q)
    assert rem == 0
    return ell


def check(words, correction, optional, m, name):
    fractions = [adjacent(w) for w in words]
    assert all(b > 1 for _, b in fractions)
    B = prod(b for _, b in fractions)
    A = sum(a*(B//b) for a, b in fractions)
    assert gcd(A, B) == 1
    # H_1: generators x_i and h, relations b_i x_i+a_i h.
    n = len(words)
    mat = [[b*int(i == j) for j in range(n)]+[a]
           for i, (a, b) in enumerate(fractions)]
    minors = [determinant([r[:i]+r[i+1:] for r in mat]) for i in range(n+1)]
    g = 0
    for d in minors:
        g = gcd(g, d)
    assert g == 1
    assert determinant(mat+[[1]*n+[0]]) == -A
    assert determinant(mat+[[0]*n+[1]]) == B
    eig = [channels(w, m) for w in words]
    assert all(prod(row) % m == 0 for row in zip(*eig))
    kernel, fiber = (A, B), (1, 0)
    for j in correction:
        kernel = turn_and_add(kernel, j)
        fiber = turn_and_add(fiber, j)
    a, b = fiber
    assert kernel in ((0, -1), (0, 1)) and abs(a) == B
    other = a, b - optional*a
    assert abs(a*other[1]-b*other[0]) == optional*B*B
    # Either one-crossing closure has distance one from the corrected
    # kernel. The farther one from the fiber gives a hyperbolic base.
    n = max(abs(b-a), abs(b+a))
    assert n == abs(a) + abs(b) and n >= B
    assert sum(B//q for _,q in fractions)*n + B < B*n
    if name == "small":
        assert fractions == [(-7, 10), (1, 3)]
        assert eig == [(0, 2), (6, 0)]
        assert fiber == (-30, 11) and n == 41
    else:
        assert fractions[0][0] == -1 and fractions[1][0] == 1
        assert abs(b) == fractions[1][1]*ell_for_pair(fractions) + 1
    cost = sum(abs(j) for w in words+[correction] for j in w)+optional
    print(name, "fractions", fractions, "channels", eig)
    print("  (a,b) kernel", kernel, "fiber", fiber, "cost", cost)
    print("  chosen closure has third cone order",n)
    return cost


def quadratic_power(n):
    # In Z[y]/(y^2-y+2), return the constant and linear terms of y^n.
    u, v = 1, 0
    for _ in range(n):
        u, v = -2*v, u+v
    return u, v


def check_linear_cost():
    # In this quadratic ring, the norm of u+v*y is u^2 + u*v + 2v^2.
    for D in range(2, 1025, 2):
        p, q = 8*D, 4*D+1
        u, v = quadratic_power(4*D)
        assert u*u + u*v + 2*v*v == 2**(4*D)
        N = (u+1)**2+(u+1)*v+2*v*v
        assert N > 2 and N % 4 == 2
        assert gcd(p, q) == 1
        new, old = (p-q, p*q), (1, 0)
        for j in (8*D+4, -D, -4):
            new = turn_and_add(new, j)
        for j in (4, 0, -4):
            old = turn_and_add(old, j)
        assert new == (0, 1) and old == (0, -1)
        fiber = (1, 0)
        for j in (8*D+4, -D, -4):
            fiber = turn_and_add(fiber, j)
        assert fiber == (p*q, -8*D*D-4*D-1)
        n = abs(fiber[0])+abs(fiber[1])
        assert (p+q)*n+p*q < p*q*n
        assert p+q+(8*D+4)+D+4+D == 22*D+9
    print("Linear correction: 512 even periods through 1024 checked.")


def is_prime(x):
    return x >= 2 and all(x % i for i in range(2, x) if i*i <= x)


def cases(D, q, m):
    assert D % 2 == 0 and is_prime(q) and q % D == 1
    assert m > 3 and is_prime(m) and m % q != 1
    assert (3*pow(2, q-1, m)-1) % m == 0
    order = next(j for j in range(1, m) if pow(2, j, m) == 1)
    period = D*order//gcd(D, order)
    ell = (-(q+1)*pow(q*q, -1, period)) % period
    if ell < 2:
        ell += period
    s, p = q*ell+1, q*(q*ell+1)+1
    assert p % period == (ell+2) % D == 0
    # Reduction of the shorter correction on the old diagrams.
    assert (q % D, -ell % D, q*q % D) == (1, 2 % D, 1)
    old = (1, 0)
    for j in (1, 2, 1):
        old = turn_and_add(old, j)
    assert old == (0, 1)
    print("D q m ell p s =", D, q, m, ell, p, s)
    row = [[p, 0], [-q, 0]]
    assert check(row, [q, -ell, q*q], D, m, "two") == p+2*q+ell+q*q+D


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    assert check([[3, -2, 1, 0], [-3, 0]], [-2, 1, -2, 1, -2], 1, 11, "small") == 18
    for parameters in ((2, 3, 11), (4, 5, 47), (6, 7, 191), (12, 13, 11)):
        cases(*parameters)
    check_linear_cost()
    # Diagram enumeration and the explicit mean bound.
    assert 4*2**4*4*2 == 512 and 512**18 == 2**162
    print("All arithmetic checks passed.")
