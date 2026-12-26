"""Exact identities for geo.md. Run with python3 -I jones-moment-26/geo-check.py."""
from fractions import Fraction as F


def verify_moments():
    # For a polynomial in k of degree d, uniform means on k = -m,...,m
    # have degree <= d in m (sum of powers and division by 2m+1,
    # with zero remainder by the empty sum at 2m+1=0). Signed means with
    # weights (-1)^(m+k) also have degree <= d for integral m. For even
    # powers the sum S(m) obeys S(m)+S(m-1)=2m^d. The unique polynomial
    # solution is symmetric about -1/2, hence S(0)=0 for d>0 and 1 for
    # d=0. Odd powers vanish. Thus EH^j has degree <=2j+1 in m and <= j+1
    # in p for 1<=j<=4. Compare RAW fourth moments, before squaring EH^2.
    count = 0
    for signed in (False, True):
        for m in range(10):
            n, M = 2*m+1, m*(m+1)
            for p in range(2, 8):
                def weight(k):
                    return (-1)**(m+k) if signed else F(2*p*k+1, n)
                def H(k):
                    return p*M - p*k*k - k
                u = p*p - 1
                k2 = -u*M if signed else -F(u*M, 3)
                k3 = (3 if signed else 1)*p*k2
                if signed:
                    k4 = 2*(p**4-1)*M*M - u*(17*p*p-1)*M
                else:
                    k4 = F(2*(p**4-1)*M*M-u*(9*p*p-1)*M, 15)
                for j, expected in enumerate((1, 0, k2, k3, k4+3*k2*k2)):
                    assert sum(weight(k)*H(k)**j for k in range(-m, m+1)) == expected
                    count += 1
    print("Raw moment interpolation checks", count)


def transfer(signed, data, p, r):
    a, b, c, d = map(F, data)
    if signed:
        u, v, w = F(1, 2), -F(1, 12), -F(1, 24)
        i, j = -(p*p-1), -3*p*(p*p-1)
        x, y = 2*(p**4-1), -(p*p-1)*(17*p*p-1)
    else:
        u, v, w = F(1, 6), -F(1, 180), -F(1, 360)
        i, j = -F(p*p-1, 3), -F(p*(p*p-1), 3)
        x, y = F(2*(p**4-1), 15), -F((p*p-1)*(9*p*p-1), 15)
    alpha, gamma = a+u, c+v
    return (
        p*p*alpha-u + i*r*r*F(1, 2),
        p*p*b-i*p*alpha*r+j*r**3*F(1, 6),
        p**4*gamma-v+x*r**4*F(1, 24),
        p*p*(d+w)-w+i*(p*p*alpha**2-2*p*b*r+2*p*p*gamma)*F(1, 2)
        - j*r*r*p*alpha*F(1, 2)+y*r**4*F(1, 24)
    )


def minus(data):
    a, b, c, d = data
    return 3*a, 9*b, 15*c, 27*d-6*c


def verify_transfer():
    # Polynomials have separate degrees <=4 in p,r. They are affine in
    # b,c,d and quadratic in a, with no mixed terms among these variables.
    count = 0
    for p in range(2, 7):
        for r in (-2, -1, 0, 1, 2):
            for data in ((0, 0, 0, 0), (1, 0, 0, 0), (-1, 0, 0, 0),
                         (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)):
                a, b, c, d = map(F, data)
                out = transfer(False, data, p, r)
                assert minus(out) == transfer(True, minus(data), p, r)
                assert out[0] == p*p*a-F((p*p-1)*(r*r-1), 6)
                assert out[1] == p*p*b+p*r*(p*p-1)*(a/3-F(r*r-1, 18))
                assert out[2] == p**4*c+F((p**4-1)*(r**4-1), 180)
                if abs(r) == 1 and a == b == 0:
                    assert out[3] == p*p*d-p*p*(p*p-1)*c/3
                count += 1
    print("Transfer interpolation checks", count)


def verify_base_and_even_step():
    # Separate sample checks of the Habiro expansion in h^2 through h^4
    # and of the half-integral alternating sums used in (6).
    for n in range(1, 22, 2):
        M = F(n*n-1, 4)
        for sign in (1, -1):
            first, second = F(0), F(0)
            v0, v1, v2 = 1, F(0), F(0)
            for j in range(1, n):
                a = 2*(sign**n-sign**j)
                b = sign**n*n**2-sign**j*j**2
                c = F(sign**n*n**4-sign**j*j**4, 12)
                v0, v1, v2 = a*v0, a*v1+b*v0, a*v2+b*v1+c*v0
                first += v1
                second += v2
            data = 4, 0, F(28, 3), -F(34, 3)
            A, _, C, D = data if sign == 1 else minus(data)
            assert first == A*M
            assert second-first**2/2 == C*M*M+D*M
    for m in range(1, 11):
        M = m*m-F(1, 4)
        for p in range(2, 16, 2):
            for degree, rhs in [(1, p), (2, 2*p**3*(M-F(1, 2)))]:
                total = F(0)
                for j in range(-m, m):
                    k = j+F(1, 2)
                    total += (1 if j % 2 == 0 else -1)*(p*k*(p*k+1))**degree
                assert total == rhs*(-1)**(m-1)*m
    print("Figure-eight and even winding checks passed")


if __name__ == "__main__":
    verify_moments()
    verify_transfer()
    verify_base_and_even_step()



def verify_recovery():
    from itertools import permutations
    rows = [(4, 0, F(28, 3), -F(34, 3))]
    for p, r in ((2, 3), (2, -3), (2, 5)):
        rows.append(transfer(False, (0, 0, 0, 0), p, r))
    assert rows[1:] == [
        (-4, -8, F(20, 3), -F(62, 3)),
        (-4, 8, F(20, 3), -F(62, 3)),
        (-12, -40, 52, -174)]
    det = F(0)
    for perm in permutations(range(4)):
        term = F(1)
        for j, i in enumerate(perm):
            term *= rows[j][i]
            for k in range(j):
                if perm[k] > i:
                    term *= -1
        det += term
    assert det != 0
    # Each identity below has degree <=5 in p.
    for p in range(2, 14, 2):
        N = (F(p*p+2*p, 4), F(p*p-2*p, 4))
        weights = (F(p+1, 2), F(1-p, 2))
        ratio = F(5*p*p+4, 12)
        assert sum(w*x for w, x in zip(weights, N)) == F(3*p*p, 4)
        assert sum(w*x*x for w, x in zip(weights, N)) == F(3*p*p, 4)*ratio
        assert N[0]-N[1] == p
        assert 15*sum(N)-6-27*ratio == -15*F(p*p+4, 4)
    print("Recovery checks passed, determinant of test values", det)


if __name__ == "__main__":
    verify_recovery()
