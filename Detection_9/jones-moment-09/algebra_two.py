"""Finite field calculations at primitive eighth roots for algebra.md."""
from itertools import combinations, product
from math import isqrt
from algebra_test import matrix, B, mul

p = 800057
root = 128548
assert all(p % k for k in range(2, isqrt(p)+1)) and pow(root, 4, p) == p-1
mod8 = range(8)
M1 = matrix(B)


def plus(a, b):
    return tuple((x+y) % p for x,y in zip(a,b))


def scale(t, a):
    return tuple(t*x % p for x in a)


def prod(a, b):
    return tuple(x % p for x in mul(a,b))


def data(q):
    """Output normalized matrices and four coordinates for each residue pair."""
    def power(n):
        return pow(q, n, p)

    inv = pow(q-1, -1, p)

    def U(j):
        return power(j), (power(j)-1)*inv % p, 0, 1

    def L(j):
        return 1, 0, -q*U(j)[1] % p, power(j)

    R = (0, 0, q-1, 1)
    M = tuple(sum(c*pow(q, i, p) for i,c in z.items()) % p for z in M1)
    D = scale(pow(q*q-1, -1, p), plus(scale(power(-2), M), scale(-1, R)))
    E = (0, 0, -q*inv % p, 1)
    W = [[] for _ in range(4)]
    jets = []
    for j, k in product(mod8, repeat=2):
        h = 2-(-44 if j % 2 else 100)
        right = scale(power(-3-j-k), prod(U(j), L(k)))
        for n in range(4):
            m = scale(power(h*n), plus(R, scale(power(2*n)-1, D)))
            W[n].append(prod(prod(prod(m, U(3)), L(98*n)), right))
        g0 = prod(R, U(3))
        g1 = prod(plus(scale(h, R), scale(2, D)), U(3))
        g2 = prod(plus(scale(h*h//2, R), scale(2+2*h, D)), U(3))
        b1 = plus(g1, scale(98, prod(g0, E)))
        b2 = plus(g2, prod(plus(scale(98, g1), scale(98*49, g0)), E))
        A, C = prod(b1, right), prod(b2, right)
        v = ((q-1+q*inv)*power(-k)-q*inv) % p
        assert prod(g0, right) == (0, 0, v, 1)
        f = v*A[1]+A[3]
        extra = prod(b1, scale(power(-3-j), (0, inv, 0, -1)))
        fj = v*extra[1]+extra[3]
        fk = -(q-1+q*inv)*power(-k)*A[1]
        square = prod(A, A)
        base = 2*(v*C[1]+C[3])
        jets.append(tuple(x % p for x in (
            f, fj, fk, base-square[0]-square[3], base-v*square[1]-square[3])))
    return W, jets


def rank_three(a, b, c):
    for i, j, k in combinations(range(4), 3):
        det = (a[i]*(b[j]*c[k]-b[k]*c[j]) + a[j]*(b[k]*c[i]-b[i]*c[k])
               + a[k]*(b[i]*c[j]-b[j]*c[i]))
        if det % p:
            return True
    return False


def jet_checks(jets):
    # Four evaluations give columns of length four over F_p.
    columns = [list(zip(*pair)) for pair in zip(*jets)]
    assert len(columns) == 64
    assert all(rank_three(*c) for c in combinations([row[0] for row in columns], 3))
    for _, fj, fk, g2, g3 in columns:
        for g in (g2, g3):
            assert rank_three(fj, fk, g)
    print("Ranks passed for 41664 first-order triples and 128 second-order triples.")
