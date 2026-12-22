#!/usr/bin/env python3
"""Derive the projected matrices and the finite-fiber equations exactly.

Requires SymPy and the adjacent JVP_three_post_check.py. Run with Python 3.
"""
from itertools import permutations, product, combinations
from functools import lru_cache
import sympy as s
from JVP_three_post_check import letter, dots, data, roots

x = s.Symbol('x')
t = x*x
delta = -x - 1/x
S = 1 + t + 1/t
N = S/delta


def match(i, j):
    if i == j:
        yield ()
    for k in range(i+1, j, 2):
        for l, r in product(match(i+1, k), match(k+1, j)):
            yield ((i, k),) + l + r


def reconnect(f, i):
    if (i, i+1) in f:
        return f, delta
    rest = []
    new = set()
    for a, b in f:
        if {a, b} & {i, i+1}:
            new.update((a, b))
        else:
            rest.append((a, b))
    rest.extend([(i, i+1), tuple(sorted(new - {i, i+1}))])
    return tuple(sorted(rest)), 1


def loops(a, b):
    labels = list(range(2*len(a)))
    for i, j in a+b:
        h, k = labels[i], labels[j]
        labels = [k if c == h else c for c in labels]
    return len(set(labels))


def reduce_matrix(M):
    return M.applyfunc(s.cancel)


def derive(r):
    F = list(match(0, 2*r+2))
    odd = range(1, 2*r, 2)
    K = [j for j, f in enumerate(F) if all((i, i+1) not in f for i in odd)]
    I = s.eye(len(F))
    D = s.diag(1, *([x]*(len(K)-1)))

    @lru_cache(None)
    def E(i):
        M = s.zeros(len(F))
        for j, f in enumerate(F):
            g, coefficient = reconnect(f, i)
            M[F.index(g), j] = coefficient
        return M

    U = reduce_matrix(s.prod(I-E(i)/delta for i in odd)[:, K]*D)
    G = s.Matrix([[delta**(loops(a, b)-1) for b in F] for a in F])
    gram = reduce_matrix(U.subs(x, 1/x).T*G*U/N**r)
    row = [1, -(1+t)/S]
    if r == 3:
        row += [row[1], -(1+t)*(1+t*t)/(t*S**2)]
    assert reduce_matrix(gram[0, :]-s.Matrix([row])).is_zero_matrix
    d = (S**2-1)/S**2
    minors = [1, d, d**2, d**3*(S*S-S-1)/S**2]
    for i in range(len(K)):
        assert s.cancel(gram[:i+1, :i+1].det()-minors[i]) == 0

    def move(indices):
        V = U
        for i in indices:
            V = reduce_matrix((I+x*E(i))*V)
        V = reduce_matrix(V/t)
        B = reduce_matrix(D.inv()*V[K, :])
        assert reduce_matrix(U*B - V).is_zero_matrix
        return B

    X = move([2, 1, 3, 2])
    Z = move([2*r, 2*r-1, 2*r-1, 2*r])
    if r == 2:
        assert X == s.Matrix([[-t, 0], [-t, t**2]])
        assert Z == s.Matrix([[t**2, 1-t**2], [0, 1/t]])
    else:
        assert X == s.Matrix([[-t, t+1, 0, 0], [0, 1/t, 0, 0],
                              [-t, t, t**2, 0], [0, 1, 0, -t]])
        assert Z == s.Matrix([[t**2, 1-t**2, 0, 1-t**2], [0, 1/t, 0, 0],
                              [0, 0, t**2, 1-t], [0, 0, 0, 1/t]])
        Y = move([4, 3, 5, 4])
        assert Y == X.extract([0, 2, 1, 3], [0, 2, 1, 3])
    return [X, Y if r == 3 else X, reduce_matrix(Z/t**2)], gram[0, :]


def specialize():
    (L, l), (M, m) = derive(2), derive(3)
    u = s.symbols('v:10')
    for i, g in enumerate('XYZ'):
        for h, power in [(g, 1), (g.lower(), -1)]:
            for p in permutations(range(3)):
                A = [M[i]]
                for j in range(3):
                    active = (j != p[2]) if i == 2 else (p[2-2*i] == j)
                    A.append(L[i] if active else s.eye(2))
                result = 64*s.diag(*A).subs(x, 2*s.I)**power*s.Matrix(u)
                value, perm = letter(u, p, h)
                assert tuple(result) == value
                dest = list(p)
                if i < 2:
                    dest[i:i+2] = dest[i:i+2][::-1]
                assert perm == tuple(dest)
    a = dots(u, 0)
    assert (169*m.subs(x, 2*s.I)*s.Matrix(u[:4]))[0] == a[7]
    for i in range(3):
        assert (169*l.subs(x, 2*s.I)*s.Matrix(u[4+2*i:6+2*i]))[0] == a[7-(1<<i)]
    for j in range(4):
        den = 27 if j == 3 else 432
        b = [(1-s.Integer(-4)**(3*k))/(1+s.Integer(-4)**k)
             for k in [-1 if i == j else 1 for i in range(3)]]
        expected = [den*(s.prod(b[i] if z >> i & 1 else 1-b[i]
                                for i in range(3))-int(z == 0)) for z in range(8)]
        assert tuple(expected) == data((0, 1, 2), j)[1]
    for a, b in product(range(-5, 6), repeat=2):
        f = lambda j: s.Integer(16)**j
        scale = 16**10
        assert set(roots(scale, -int(scale*(f(a)+f(b))), int(scale*f(a)*f(b)))) == {a, b}
    print("Projected actions, Gram minors, signed generators and specialization passed.")


def fibers():
    # Work modulo u^4 after dividing out the common factor of order one.
    a, b, shift, u, h, z = s.symbols("a b shift u h z")
    H = s.symbols("H12 H13 H23")
    J = s.symbols("J12 J13 J23")
    r = -3*u/2 + 3*u**2/4
    def exp2(q):
        return 1 + 2*q*u + 2*q**2*u**2 + s.Rational(4, 3)*q**3*u**3
    for mixed in [False, True]:
        k = [a, b, shift+(a+b if mixed else -a-b)]
        c = [1, 1, -exp2(s.Rational(1, 2)) if mixed else 1]
        F = sum(c[i]*(exp2(k[i])-1) for i in range(3))
        for j, (i, l) in enumerate(combinations(range(3), 2)):
            F += r*c[i]*c[l]*((H[j]+J[j]*u)*exp2(k[i]+k[l])-1)
        F += r**2*c[2]*(h*exp2(sum(k))-1)
        def coeff(n):
            return s.Poly(F.expand().coeff(u, n), a, b)
        def homogeneous(P, d):
            return P.as_expr().subs({a: z*a, b: z*b}).expand().coeff(z, d)
        P, Q = coeff(2), coeff(3)
        assert coeff(1).total_degree() == 0
        if not mixed:
            assert homogeneous(P, 2) == (4*(a*a+a*b+b*b)).expand()
            assert homogeneous(Q, 3) == (-4*a*b*(a+b)).expand()
        else:
            assert homogeneous(P, 2) == -4*a*b
            assert homogeneous(Q, 3) == (-4*a*b*(a+b)).expand()
            R = Q - P*s.Poly(a+b, a, b)
            assert R.total_degree() <= 2
            assert R.coeff_monomial(a*a) == 6*H[1]
            assert R.coeff_monomial(b*b) == 6*H[2]
    print("Leading forms for arbitrary signs, motion jets and target coefficients passed.")


if __name__ == '__main__':
    specialize()
    fibers()
