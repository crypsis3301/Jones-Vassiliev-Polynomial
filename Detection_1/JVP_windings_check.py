#!/usr/bin/env python3
"""Exact arithmetic for JVP_windings.tex. Requires SymPy.

Checks the finite-angle sieve, all fourteen pairing states, the scalar jets
through order four, and the nested lattice enumeration. The unbounded
estimates and the geometric inputs are arguments in the accompanying notes.
"""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import isqrt
import sympy as S
from sympy.polys.domains import QQ_I as G


def disk_grid(j):
    """Exact squared inequality in Q(i)."""
    t = G(j, 1)/G(j, -1)
    r = (1-t**3)/(t*(1+t*t))

    def norm(z):
        return z.x**2 + z.y**2

    @lru_cache(None)
    def power(k):
        return t**(2*k)

    R = norm(r)

    def permitted(a, b, z, mixed):
        c = -t if mixed else G(1)
        F = 2+c+(1+2*c)*r+c*r**2-power(a)-power(b)-c*power(z)
        w = norm(F)-9*R-R**2
        return w <= 0 or w**2 <= 36*R**3

    return permitted


def cases():
    grid = [disk_grid(j) for j in range(2, 41)]
    for m in range(4):
        hits = []
        for a, b in product(range(-14, 15), repeat=2):
            z = -m-a-b
            if a <= b <= z <= 14 and all(f(a, b, z, False) for f in grid):
                hits.append((a, b, z))
        yield m, hits


def mixed():
    grid = [disk_grid(j) for j in range(2, 41)]
    for m in range(-2, 2):
        hits = {}
        for a in range(-14, 15):
            passed = [b for b in range(-14, 15) if abs(a) <= abs(b)
                      and all(f(a, b, a+b+m, True) for f in grid)]
            if abs(8*a+4*m+1) <= 9:
                assert len(passed) == sum(abs(a) <= abs(b) for b in range(-14, 15))
                hits[a] = "any"
            elif passed:
                hits[a] = passed
        assert all(abs(a) <= 2 for a in hits)
        yield m, hits


def match(i, j):
    if i == j:
        yield ()
        return
    for k in range(i+1, j, 2):
        for left in match(i+1, k):
            for right in match(k+1, j):
                yield ((i, k),)+left+right


d = S.Symbol('d', real=True)


def act(pairing, i):
    P = dict(pairing)
    P.update({b: a for a, b in pairing})
    if P[i] == i+1:
        return pairing, d
    l = [c for c in pairing if not ({i, i+1} & set(c))]
    return tuple(sorted(l+[(i, i+1), tuple(sorted((P[i], P[i+1])))])), 1


def loops(p, q):
    L = list(range(2*len(p)))
    for i, j in p+q:
        a, b = L[i], L[j]
        L = [a if x == b else x for x in L]
    return len(set(L))


@lru_cache(None)
def basis(n):
    P = list(match(0, 2*n+2))
    I = S.eye(len(P))
    H = S.Matrix([[d**(loops(p, q)-1) for p in P] for q in P])

    @lru_cache(None)
    def e(i):
        M = S.zeros(len(P))
        for j, p in enumerate(P):
            q, r = act(p, i)
            M[P.index(q), j] = r
        return M

    F = S.prod(I-e(i)/d for i in range(1, 2*n+1, 2))
    keep = [j for j, p in enumerate(P)
            if all((i, i+1) not in p for i in range(1, 2*n+1, 2))]
    return P, I, H, e, F, keep


def gram():
    P, I, H, e, F, keep = basis(3)
    assert len(P) == 14 and keep == [0, 4, 8, 12]
    M = (H*F).extract(keep, keep).applyfunc(S.factor)
    N = (d*d-1)/d
    for i, target in enumerate((N**3, N**4*(d*d-2), N**5*(d*d-2)**2,
                                N**4*(d*d-2)**3*(d**4-3*d*d+1)/d**2), 1):
        assert S.cancel(M[:i, :i].det()-target) == 0
    print("Projected Gram minors passed.")


def jet(w):
    """Scalar and derivative at u=0, t=exp(u), v=exp(-u/4)."""
    P, I, H, e, F, keep = basis(3)
    h = F[:, 0].subs(d, -2)
    phi = I[:, 0].T*H.subs(d, -2)
    q, r = h, h*0
    for i in reversed(w):
        E = e(abs(i)).subs(d, -2)
        r = (I+E)*r-(i//abs(i))*(I-E)*q/4
        q = (I+E)*q
    return (phi*q)[0]/(phi*h)[0], (phi*r)[0]/(phi*h)[0]


def inv(w):
    return [-i for i in reversed(w)]


def jets():
    X, Y, Z = [2, 1, 3, 2], [4, 3, 5, 4], [6, 5, 5, 6]
    reps = [[], inv(X), inv(Y), inv(X+Y), inv(Y+X), inv(X+Y+X)]
    generators = [X*2, Y+X*2+inv(Y), Y*2, X+Y+Z+inv(Y)+inv(X),
                  Y+Z+inv(Y), Z]
    for w, target in zip(reps, [
        (9, 0, 24, -8, 24, 2, -6, 18),
        (-3, 0, 0, -8, -8, 2, 2, -6),
        (-3, 0, -8, -8, 0, 10, -6, -6),
        (1, 0, 0, 0, 8, 2, -6, 2),
        (1, 0, 8, 0, 0, -6, 2, 2),
        (5, -8, 16, -16, 16, 10, -6, 10),
    ]):
        h, g = jet(w)
        values = [h, g]+[jet(w+u)[1]-g for u in generators]
        assert tuple(9*v for v in values) == target
    print("Six terminal exchange jets and all 36 generator derivatives passed.")


def coefficients():
    u, x, y, z = S.symbols('u x y z')
    l1, l2, l3 = S.symbols('l1 l2 l3')
    k = x, y, z
    l = l1, l2, l3
    r = -3*u/2+3*u**2/4
    g = S.exp(u)
    assert ((1-g**3)/(g*(1+g**2))).series(u, 0, 4).removeO() == r
    c = -1/(1+g+1/g)
    assert S.cancel((c**2+(1-c**2)*g**-3).series(u, 0, 3).removeO()
                    - (1-8*u/3+4*u**2)) == 0
    q = [sum((2*u*w)**j/S.factorial(j) for j in range(4)) for w in k]
    for mixed in (False, True):
        signs = (1, 1, -1-u-u*u/2 if mixed else 1)
        total = sum(a*(b-1) for a, b in zip(signs, q))
        for i, j in combinations(range(3), 2):
            total += r*signs[i]*signs[j]*(-q[i]*q[j]/3-1)
        total += r**2*S.prod(signs)*(S.Rational(5, 9)-1)
        value = total.expand()
        Z = S.solve(value.coeff(u, 1), z)[0]
        assert Z == (x+y-1 if mixed else -x-y-3)
        target = -4*x*y if mixed else 4*(x*x+x*y+y*y+3*x+3*y+2)
        assert S.expand(value.coeff(u, 2).subs(z, Z)-target) == 0
    total = sum(q)-3
    for i, j in combinations(range(3), 2):
        m = l[3-i-j]
        total += r*(q[i]*q[j]*(1-8*m*u/3+4*m**2*u**2)-1)
    total += r**2*u*(2*sum(k)-8*(l1+l3)/3+8*l2/9)
    value = total.expand().subs(z, -x-y).expand()
    k = (x, y, -x-y)
    K2, K3 = [sum(w**p for w in k) for p in (2, 3)]
    assert S.expand(value.coeff(u, 2)-2*K2-4*sum(l)) == 0
    # Subtract the cubic relation when computing the next order.
    V = value.coeff(u, 3).subs(l3, -K2/2-l1-l2)
    L = [l1, l2, -K2/2-l1-l2]
    residual = sum((6*w+4*(a-b))**2 for a, b, w in zip(k, (0, 1, 0), L))
    residual -= 6*K2+8*K3+16*sum((a-b)**2 for a, b in zip(k, (0, 1, 0)))
    assert S.expand(6*V+residual) == 0
    print("Cubic and quartic identities passed.")


def lattice(triples):
    hits = []
    for k in sorted({p for triple in triples for p in permutations(triple)}):
        v = (k[0], k[1]-1, k[2])
        k2 = sum(q*q for q in k)
        M = 6*k2+8*sum(q**3 for q in k)+16*sum(q*q for q in v)
        if M < 0:
            continue
        R = isqrt(M)
        bounds = [range(-((R+4*p)//6), (R-4*p)//6+1) for p in v]
        for l in product(*bounds):
            if 2*sum(l)+k2 == 0 and sum((6*w+4*a)**2 for w, a in zip(l, v)) == M:
                hits.append((k, l))
    assert hits == [((-1, -1, 2), (0, -1, -2)), ((0, 0, 0), (0, 0, 0)),
                    ((2, -1, -1), (-2, -1, 0))]
    print("Nested lattice:", hits)


def mixed_lattice():
    """Multiply out the nested mixed-sign cubic and quartic relations."""
    u, x, y, a, b, c = S.symbols("u x y a b c")
    for j in (0, 1, 2):
        signs = [1, 1, 1]
        signs[j] = -1-u-u**2/2
        k = [x, y]
        k.insert(j, x+y)
        if j == 0:
            k = [x+y, y, x]
        l = [[c, a, b], [b, c, a], [b, a, c]][j]
        q = [sum((2*u*w)**h/S.factorial(h) for h in range(4)) for w in k]
        r = -3*u/2 + 3*u**2/4
        total = sum(v*(p-1) for v, p in zip(signs, q))
        for i, h in combinations(range(3), 2):
            m = l[3-i-h]
            total += r*signs[i]*signs[h]*(q[i]*q[h]*(1-8*m*u/3+4*m*m*u*u)-1)
        total += r*r*S.prod(signs)*u*(2*sum(k)-8*(l[0]+l[2])/3+8*l[1]/9)
        total = S.expand(total)
        L = a+b+x*y-x-y
        assert total.coeff(u, 1) == 0
        assert S.expand(total.coeff(u, 2)-4*(c-L)) == 0
        A = 3*a+3*x*y-3*x-y
        B = 3*b+3*x*y-x-3*y
        D = 2*A*B-x*y*(9*x*y-7) if j == 1 else 2*(A-2)*B-x*(9*x*y*y-7*y-8)
        assert S.expand(3*total.coeff(u, 3).subs(c, L)+2*D) == 0
    assert all((7*y+8) % (9*y*y) for y in (-8,-4,-2,-1,1,2,4,8))
    print("Three nested mixed-sign divisor identities passed.")


def sixth_root():
    """Represent specialization in Q[t]/(t^2-t+1) by rational matrices."""
    t = S.Symbol("t")
    phi = S.Poly(t*t-t+1, t, domain=S.QQ)

    @lru_cache(None)
    def scalar(z):
        n, d = S.cancel(z).as_numer_denom()
        den = S.invert(S.Poly(d, t, domain=S.QQ), phi)
        rem = (den*S.Poly(n, t, domain=S.QQ)) % phi
        x, y = rem.nth(0), rem.nth(1)
        return S.Matrix([[x, -y], [y, x+y]])

    def specialize(W):
        return S.Matrix.vstack(*(S.Matrix.hstack(*(scalar(z) for z in row))
                                 for row in W.tolist()))

    # Conjugated matrices from the companion three-post note.
    X = S.Matrix([[-t, 1+t, 0, 0], [0, 1/t, 0, 0],
                  [-t, t, t*t, 0], [0, 1, 0, -t]])
    R = S.eye(4)
    R.row_swap(1, 2)
    Y = R*X*R
    Z = S.Matrix([[t*t, 1-t*t, 0, 1-t*t], [0, 1/t, 0, 0],
                  [0, 0, t*t, 1-t], [0, 0, 0, 1/t]])
    U = S.Matrix([[-t, 0], [-t, t*t]])
    W = S.Matrix([[t*t, 1-t*t], [0, 1/t]])
    A = U*W*U.inv()
    B = Y*Z*Y.inv()
    I = S.eye(2)
    generators = [S.diag(X*X, I, I, U*U), S.diag(Y*X*X*Y.inv(), I, U*U, I),
                  S.diag(Y*Y, U*U, I, I),
                  S.diag(X*B*X.inv()/t**2, I, A/t**2, A/t**2),
                  S.diag(B/t**2, A/t**2, I, W/t**2),
                  S.diag(Z/t**2, W/t**2, W/t**2, I)]
    generators = list(map(specialize, generators))
    initial = S.ImmutableMatrix([int(j in (0, 8, 12, 16)) for j in range(20)])
    states = {initial}
    todo = [initial]
    while todo:
        v = todo.pop()
        for g in generators:
            w = S.ImmutableMatrix(g*v)
            if w not in states:
                states.add(w)
                todo.append(w)
                assert len(states) <= 27
    assert len(states) == 27
    h = 1+t+t*t
    b = -t*(1+t)/h
    r = (1-t**3)/(t*(1+t*t))
    pair = specialize(S.Matrix([[1, b]]))
    triple = [1, b, b, b*(1+t*t)/h]
    allowed = {S.ImmutableMatrix([1, 0]), S.ImmutableMatrix([-S.Rational(1, 2), 0])}
    for q in (S.Integer(1), t**-2):
        row = specialize(S.Matrix([[r**2*q**3*x for x in triple]
                                    + [r*q*q*x for x in [1, b]*3]]))
        target = scalar(3-3*q+3*r+r**2)[:, 0]
        hits = [v for v in states if row*v == target]
        if q == 1:
            assert hits == [initial]
        else:
            counts = []
            for v in hits:
                values = [S.ImmutableMatrix(pair*v[i:i+4, :]) for i in (8, 12, 16)]
                assert set(values) <= allowed
                counts.append(sum(x[0] != 1 for x in values))
            assert sorted(counts) == [2]*12+[3]*4
    print("Sixth-root orbit size 27 and both equal-sign filters passed.")


def fox():
    """Fox coloring updates, terminal relation and all definite matrices."""
    l, d, m, e, z = S.symbols('L D M E C')

    def cross(values, word):
        t = list(values)
        for g in word:
            i = abs(g)-1
            x, y = t[i:i+2]
            t[i:i+2] = [2*x-y, x] if g > 0 else [y, 2*y-x]
        return list(map(S.expand, t))

    assert cross([l, l+d, m, m+e], [2, 1, 3, 2]) == [m-2*d, m+e-2*d, l, l+d]
    assert cross([l, l+d], [1, 1]) == [l-2*d, l-d]
    assert cross([l, l+d, z], [2, 1, 1, 2]) == [2*z-4*d-l, 2*z-5*d-l, z-2*d]
    for s in (-1, 1):
        assert cross([m, z], [-s, -s]) == [S.expand(x+2*s*(z-m)) for x in (m, z)]
    a, b, c = S.symbols('n12 n13 n23')
    d, e, f = S.symbols('d1 d2 d3')
    mat = S.Matrix([[d, 2*a, 2*b], [2*a, e, 2*c], [2*b, 2*c, f]])
    assert mat.det() == S.expand(d*e*f-4*(d*c*c+e*b*b+f*a*a)+16*a*b*c)
    expected = {
        (0, 0, 0): {(0, 0, 0)},
        (-1, 0, 0): {(1, 0, 0), (0, 1, 0)},
        (-2, 0, 0): {(1, 1, 0)},
        (-1, -1, 0): {(1, 0, 1), (1, 1, 0), (2, 1, 1)},
        (-2, -1, 0): {(1, 1, 1), (3, 1, 1)},
    }
    for k, target in expected.items():
        d, e, f = [1-4*u for u in k]
        hits = set()
        for q in product(*(range(-isqrt(i-1), isqrt(i-1)+1) for i in (d*e, d*f, e*f))):
            if any(i % 2 for i in q):
                continue
            a, b, c = [i//2 for i in q]
            if a%2+b%2+c%2 != -sum(k):
                continue
            if d*e*f-4*(d*c*c+e*b*b+f*a*a)+16*a*b*c == 1:
                assert a*b*c >= 0
                hits.add(tuple(map(abs, (a, b, c))))
        assert hits == target
    print("Fox color updates and positive definite determinant tables passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks")
    gram()
    jets()
    coefficients()
    mixed_lattice()
    sixth_root()
    fox()
    for m, triples in cases():
        print("Equal signs", m, triples)
        if not m:
            lattice(triples)
    for m, pairs in mixed():
        print("Mixed signs", m, pairs)
