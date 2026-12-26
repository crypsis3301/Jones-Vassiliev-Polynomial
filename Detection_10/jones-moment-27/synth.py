"""Checks for synth.md. Run with python3 -IB jones-moment-27/synth.py."""
from itertools import product

# Ordinary cup matrices. Scalar A factors cancel on commutator words.
X = (1, 2) * 12
Y = (3,) + X + (-3,)


def inv(h):
    return tuple(-i for i in reversed(h))


def comm(x, y):
    return x + y + inv(x) + inv(y)


def test_point(p, z):
    def mul(a, b):
        return [[sum(x*y for x, y in zip(r, c)) % p for c in zip(*b)] for r in a]

    def add(a, b):
        return [[(x+y) % p for x, y in zip(r, s)] for r, s in zip(a, b)]

    def scale(c, a):
        return [[c*x % p for x in r] for r in a]

    def eye(n):
        return [[int(i == j) for i in range(n)] for j in range(n)]

    def div(a, b):
        return a*pow(b, -1, p) % p

    t = z*z % p
    d = (-z-div(1, z)) % p
    s = d*d % p
    G = [[d, 1, 0], [1, d, 1], [0, 1, d]]
    I = eye(3)
    B = {}
    for k in range(3):
        for sign in (1, -1):
            B[(k+1)*sign] = add(I, scale(pow(z, sign, p),
                                        mul([[x] for x in I[k]], [G[k]])))

    def matrix(word):
        a = I
        for letter in word:
            a = mul(a, B[letter])
        return a

    kap = div(d*(s-2), s-1)
    f = (1+z*kap) % p
    j = (1+div(kap, z)) % p
    R = f*j % p
    assert R == div(1, (s-1)**2)
    lam = pow(t, -12, p)
    pp = [[div(1, s-1)], [div(-d, s-1)], [1]]
    r = add(mul(B[3], pp), scale(-f, pp))
    basis = [u+v for u, v in zip(pp, r)]
    T, Ti = [[f, 1-R], [1, -j]], [[j, 1-R], [1, -f]]
    assert mul(T, Ti) == eye(2)
    MX = [[lam, 0], [0, 1]]
    MY = mul(mul(T, MX), Ti)
    for word, mat in ((X, MX), (Y, MY)):
        assert mul(matrix(word), basis) == scale(pow(t, 12, p), mul(basis, mat))
    w = [[0, z*kap % p]]
    eta = [[z], [div(-j*z, 1-R)]]
    assert mul([G[1]], basis) == w
    M = {1: MX, 2: MY, -1: [[pow(lam, -1, p), 0], [0, 1]]}
    M[-2] = mul(mul(T, M[-1]), Ti)

    def small(word):
        a = eye(2)
        for k in word:
            a = mul(a, M[k])
        return a

    def expand(word):
        words = {1: X, -1: inv(X), 2: Y, -2: inv(Y)}
        return sum((words[i] for i in word), ())

    rows = []
    for k in ((), (-1,), (-2,), (-2, -1)):
        C = mul(mul(small(inv(k)), mul(eta, w)), small(k))
        rows.append(sum(C, []))
    for col in range(4):
        i = next(i for i in range(col, 4) if rows[i][col])
        rows[col], rows[i] = rows[i], rows[col]
        for i in range(col+1, 4):
            pivot = div(rows[i][col], rows[col][col])
            rows[i] = [(x-pivot*y) % p for x, y in zip(rows[i], rows[col])]
    for h in product((1, 2), repeat=5):
        word = h + comm((1,), (2,)) + inv(h)
        orig = matrix(expand(word) + (3,))
        a = -z*mul([G[1]], orig)[0][1] % p
        diff = add(small(word), scale(-1, eye(2)))
        assert a == (1-z*mul(mul(w, diff), eta)[0][0]) % p
    return 32


# Compute a_h in the z Laurent ring via the original braid, without
# projectors, fixed-space splitting or denominators.
def shift_add(dest, poly, shift=0, factor=1):
    for i, x in poly.items():
        k = i+shift
        v = dest.get(k, 0) + factor*x
        if v:
            dest[k] = v
        else:
            dest.pop(k, None)


def through(h):
    v = [{}, {0: 1}, {}]
    for g in reversed(h + (3,)):
        i, sign = abs(g)-1, 1 if g > 0 else -1
        r = {}
        shift_add(r, v[i], 2*sign, -1)
        for j in (i-1, i+1):
            if 0 <= j < 3:
                shift_add(r, v[j], sign)
        v[i] = r
    a = {}
    for i, shift, factor in ((0, 1, -1), (1, 2, 1), (1, 0, 1), (2, 1, -1)):
        shift_add(a, v[i], shift, factor)
    assert all(i % 2 == 0 for i in a)
    return {k//2: x for k, x in a.items()}


def exact():
    assert through(()) == {0: 1}
    a = through(comm(X*5, Y*7))
    shift_add(a, {0: -1})
    # s=(1+t)^2/t. Divide once before squaring.
    q = {}
    r = a.copy()
    bottom = min(a)
    while r:
        i = max(r)-1
        assert i >= bottom
        q[i] = r[i+1]
        shift_add(r, {0: 1, 1: 1}, i, -q[i])
    Vminus1 = {}
    for i, x in q.items():
        shift_add(Vminus1, q, i+1, x)
    for i, x in a.items():
        shift_add(Vminus1, a, i, -x)
    assert Vminus1
    for m in (1, 2, 3, 5, 6, 7, 10, 14, 30, 42):
        residues = [0]*m
        for i, x in Vminus1.items():
            residues[i % m] += x
        assert not any(residues)
    for sign in (1, -1):
        for k in range(4):
            assert sum(x*i**k * (sign if i % 2 else 1) for i, x in Vminus1.items()) == 0
    for p in (2, 3, 7, 11, 31, 43):
        for t in range(1, p):
            assert sum(x*pow(t, i, p) for i, x in Vminus1.items()) % p == 0
    return min(Vminus1), max(Vminus1), len(Vminus1)


if __name__ == '__main__':
    assert __debug__
    print('Matrix checks', sum(test_point(*point) for point in ((101, 2), (103, 3), (107, 5))))
    print('V-1 first power, last power, terms', exact())
