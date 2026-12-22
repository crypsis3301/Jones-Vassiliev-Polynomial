#!/usr/bin/env python3
"""Exact symbolic checks for JVP_four_braid.tex. Requires SymPy.

Checks the closure trace on 14 diagrams, the rational inequalities for
all w >= 7, the two-phase obstruction and the full-arc countercheck.
Also checks the integral generators and the finite folded-braid theorem.
The example checks a spectral condition only. It does not realize a Jones
unit. Run without Python's -O flag, as the checks use assertions.
"""
from sympy import (Rational as Q, Poly, cancel, cyclotomic_poly,
                   discriminant, expand, eye, fraction, prod, symbols, trace, zeros)

x, y, v, lam = symbols("x y v lambda")
L = x + 1/x
S, T = expand(L**2-1), expand(L**4-3*L**2+1)


def blocks(m):
    gram = L*eye(m)
    for i in range(m-1):
        gram[i, i+1] = gram[i+1, i] = -1
    block = {}
    for i in range(m):
        e = zeros(m)
        e[i, :] = -gram[i, :]
        block[str(i+1)] = e
    if m == 2:
        block["3"] = block["1"]
    return block


def trace_test():
    """Check both the matrix traces and the planar closure circle counts."""
    M, B = blocks(3), blocks(2)
    table = {4: [""], 3: ["1", "2", "3"],
             2: ["12", "21", "23", "32", "13", "2132"],
             1: ["123", "321", "132", "213"]}

    def circles(word):
        if not word:
            return 4
        # Four nodes per level. Identify the last level with the first.
        labels = list(range(4*len(word)))

        def join(i, j):
            a, b = labels[i % len(labels)], labels[j % len(labels)]
            labels[:] = [a if n == b else n for n in labels]

        for step, letter in enumerate(word):
            p = int(letter)-1
            for i in range(4):
                k = 4*step+i
                if i == p:
                    join(k, k+1)
                    join(k+4, k+5)
                elif i != p+1:
                    join(k, k+4)
        return len(set(labels))

    for count, words in table.items():
        for word in words:
            assert circles(word) == count
            result = T if not word else 0
            for m, block, weight in [(3, M, S), (2, B, 1)]:
                mat = prod((block[i] for i in word), start=eye(m))
                result += weight * trace(mat)
            assert expand(result-(-L)**count) == 0
    z, zbar, d = symbols("z zbar d")
    poly = lam**3-z*lam**2+d*zbar*lam-d
    assert cancel(discriminant(poly, lam)/d**2 -
                  ((z*zbar)**2-4*(z**3/d+d*zbar**3)+18*z*zbar-27)) == 0
    print("Closure trace on 14 diagrams and normalized cubic discriminant verified.")


def rational_bounds():
    r, R = Q("1.732"), Q("1.733")
    ell, a, b = Q("1.91"), Q("0.27"), Q("0.969")
    assert r*r < 3 < R*R
    assert 2*Q(22, 7)/21 < Q("0.3") and 2-Q("0.3")**2 == ell
    assert ell**2-2-1/(ell-1) > 2*a
    assert r*(ell**2-2+1/(ell+1))-4/(ell**2-1) > 2*b
    assert 36*b-3*R > 0 and 24*b-12*R > 0
    assert 12*b**2-3+(36-24*R)/2 > 5
    lower = ((a*a+b*b)**2-4*a**3+12*a*b*b-12*R*a*a*b
             +4*r*b**3+18*(a*a+b*b)-27)
    assert lower > Q("0.035")
    print("Rational lower bound for the forced discriminant:", lower)


def normalized(m, d):
    bar = m.subs(x, 1/x)
    return (m*bar)**2 - 4*(m**3/d+d*bar**3) + 18*m*bar-27


def parabolic():
    """Work in Q[x]/Phi_(2k), with x = exp(i pi/k)."""
    q2 = x**2+x**-2
    cases = [(12, (5, 29), 24+26*q2), (12, (11, 35), 64-30*q2),
             (8, (17, 23), 2436-1668*q2), (8, (41, 47), 364-252*q2)]
    assert sorted(n for k, ns, val in cases for n in ns) == list(range(5, 48, 6))
    for k, ns, val in cases:
        mod = Poly(cyclotomic_poly(2*k, x), x, domain="QQ")
        for n in ns:
            z = (L*x**-10-T*x**-5-(x**(-n)-x**n))/S
            # Clear Laurent denominators and S before expanding.
            diff = normalized(z, -x**-5)-val
            num, den = fraction(diff.together())
            assert Poly(num, x, domain="QQ").rem(mod).is_zero
            assert not Poly(den, x, domain="QQ").rem(mod).is_zero
    assert 64**2 > 30**2*3 and 2436**2 > 1668**2*2 and 364**2 > 252**2*2
    print("All eight writhe-five parabolic residues excluded.")


def full_arc():
    B = blocks(2)
    a, b = (eye(2)+x*B[i] for i in "12")
    h = ((a*b)**3).applyfunc(expand)
    assert h == x**6*eye(2)
    tr_b = expand(trace(h*a**2*b**-3))
    assert tr_b == x**10-x**8+2*x**6-2*x**4+x**2-1
    m = cancel((L*x**-5-T-tr_b)/S)
    assert expand(m) == -x**8+2*x**6-3*x**4+2*x**2-1-x**-2+x**-4
    F = (y**12-2*y**11-7*y**10-4*y**9+56*y**8+124*y**7-480*y**6
         -56*y**5+1284*y**4-1360*y**3+480*y**2-32*y-16)
    assert expand(normalized(expand(m), -x**10)-F.subs(y, x**2+x**-2)) == 0
    for j in (0, 1):
        cert = Poly(cancel(-(1+v)**12*F.subs(y, j+v/(1+v))), v)
        coeffs = cert.all_coeffs()[::-1]
        assert len(coeffs) == 13 and min(coeffs) > 0
        print(f"Full-arc sign certificate on [{j},{j+1}]: {coeffs}")


def derivative_test():
    """Verify generator blocks and the derivative identity used at -1."""
    from sympy import Matrix
    t = symbols("t")
    basis = Matrix([[1, 0, 1], [0, 1, 0], [0, 0, 1]])
    J, q = Matrix([[0, 1], [-1, 0]]), Matrix([-1, -1])
    for letter in "123":
        mat = eye(3)+x*blocks(3)[letter]
        P = Matrix.diag(1, x, x**2)
        mat = (P.inv()*mat*P).applyfunc(lambda val: expand(val).subs(x**2, t))
        mat = basis.inv()*mat*basis
        assert not mat.has(x)
        val = mat.subs(t, -1)
        C, r = val[:2, :2], val[2:, :2]
        assert val[:, 2] == Matrix([0, 0, 1])
        assert C == (Matrix([[1, 0], [1, 1]]) if letter == "2"
                     else Matrix([[1, -1], [0, 1]]))
        v = mat.diff(t).subs(t, -1)[:2, 2]
        assert v == (eye(2)-C)*q+2*C*J*r.T
    a, b, c, d = symbols("a b c d")
    C = Matrix([[a, b], [c, d]])
    assert ((eye(2)-C).adjugate()*C-C+C.det()*eye(2)).applyfunc(expand) == zeros(2)
    print("Integral generator derivatives and adjugate identity verified.")


def folds(trace_bound=183, length_bound=13):
    """List mixed cyclic representatives of exponent 5 mod 6 under either bound.

    A and B here are sigma_1 and sigma_2^(-1). After conjugation by
    diag(1,-1) and omitting the center, both have nonnegative entries.
    """
    def visit(h, k, a, b, c, d):
        if len(h) > length_bound and (a+d > trace_bound or
                                      (not c and 2+b > trace_bound)):
            return
        if (h[-1] == "B" and (5-k) % 6 == 0 and
                h == min(h[j:]+h[:j] for j in range(len(h)))):
            power = (5-k)//6
            sign = -1 if power % 2 else 1
            yield h, power, tuple(sign*z for z in (a, -b, -c, d))
        yield from visit(h+"A", k+1, a, a+b, c, c+d)
        yield from visit(h+"B", k-1, a+b, b, c+d, d)
    yield from visit("A", 1, 1, 1, 0, 1)


def obstruction(C):
    """An odd prime where the binary form cannot represent one."""
    from sympy import factorint
    a, b, c, d = C
    assert a*d-b*c == 1 and (a+d) % 2 == 0
    for p in factorint(abs((2-a-d)//2)):
        if p == 2:
            continue
        # Q = -b r1^2 + (a-d) r1 r2 + c r2^2.
        assert ((a-d)**2+4*b*c) % p == 0
        q = -b if b % p else c
        if pow(q, (p-1)//2, p) != 1:
            return p
    return None


def phase_discriminant(word, power, slope):
    """Exact normalized discriminant for x=(1+i*s)/(1-i*s), s=slope/100."""
    from sympy.polys.domains import QQ_I as G
    z = G(100, slope)/G(100, -slope)
    assert z.x*z.x + z.y*z.y == 1 and 2*z.x*z.x > 1 and z.x > 0
    t = z*z
    a, b, c, d = G(1), G(0), G(0), G(1)
    for letter in word:
        if letter == "A":
            a, b, c, d = -t*a, z*a+b, -t*c, z*c+d
        else:
            a, b, c, d = a+b/z, -b/t, c+d/z, -d/t
    tr_b = z**(6*power)*(a+d)
    ell = z+z**-1
    m = (ell*z**-5-(ell**4-3*ell**2+1)-tr_b)/(ell**2-1)
    norm = m.x**2+m.y**2
    return norm**2+8*(m**3/z**10).x+18*norm-27


def finite_fold_test():
    reps = list(folds())
    assert len(set(h for h, _, _ in reps)) == len(reps) == 696
    assert sum(abs(C[0]+C[3]) <= 183 for h, k, C in reps) == 588
    assert sum(len(h) <= 13 for h, k, C in reps) == 300
    assert obstruction((-7, 2, 3, -1)) == 5
    counts = [0]*4
    for h, k, C in reps:
        if obstruction(C):
            counts[0] += 1
            continue
        for j, s in enumerate((20, 37, 18), 1):
            if phase_discriminant(h, k, s) > 0:
                counts[j] += 1
                break
        else:
            raise AssertionError(("Unresolved fold", h, k, C))
    assert counts == [549, 125, 14, 8]
    print(f"All {sum(counts)} folds excluded. Odd-prime and three phase counts: {counts}")


def published_examples():
    """The six 3-braid words listed in Korzun-Lanina-Sleptsov, Section 4.3."""
    from sympy import Matrix
    P, Q2 = Matrix([[1, -1], [0, 1]]), Matrix([[1, 0], [1, 1]])
    rows = [
        ((-5, 2, 6, 2), -122, 31, 30),
        ((-2, -1, 1, 7), 22, 5, 2),
        ((-2, -1, 3, 5), 28, 13, 8),
        ((-2, 2, 3, 2), -26, 7, 6),
        ((-1, 1, 2, 3), -8, 5, 3),
        ((-2, 2, 1, 4), -8, 5, 3),
    ]
    for (a, b, c, d), tr, p, coeff in rows:
        C = P**a * Q2**b * P**c * Q2**d
        assert a+b+c+d == 5 and C.trace() == tr
        assert (2-tr) % (2*p) == 0 and -C[0, 1] % p == coeff
        assert pow(coeff, (p-1)//2, p) == p-1
        assert obstruction(tuple(map(int, C))) == p
    print("All six published numerical survivors excluded by the integral test.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    trace_test()
    rational_bounds()
    parabolic()
    full_arc()
    derivative_test()
    finite_fold_test()
    published_examples()
