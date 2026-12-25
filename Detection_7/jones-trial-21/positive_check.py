"""Finite diagnostics for positive.md. Run with python3 -IB positive_check.py."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import exp, fsum, log1p, pi, sin, sqrt


def variance_checks():
    count = 0
    for positions in combinations(range(7), 4):
        for amounts in product(range(1, 6), repeat=4):
            h = sum(amounts)
            if h % 2 == 0 or 2 * max(amounts) > h + 1:
                continue
            x = list(zip(positions, amounts))
            s = Q(sum(a * b * (i - j) ** 2
                      for (i, a), (j, b) in combinations(x, 2)), h*h)
            c = Q(sum(a*a for a in amounts), h*h)
            assert c <= Q(5, 9)
            assert s >= (1-Q(1, h*h))/4
            assert s >= Q(9, 125)/c**2 - Q(1, 12)
            count += 1
    print("exact four-atom inequalities", count)


def compare(B, H):
    # One six-generator block, H scaled copies and one survivor.
    k = B // 7
    n = 256 * (2 * (B + 1))**6
    d = 3*k  # an actual heavy distance
    h = 7 + 6*H
    x = [(0, 3+2*H), (3, 2), (7, 2), (3*k, 2*H), (7*k, 2*H)]
    terms = [(j-i, 4*a*b / (h*h)) for (i, a), (j, b) in combinations(x, 2)]
    s = fsum(c*t*t for t, c in terms)/4
    assert sum(c for t, c in terms if t == d)/2 >= 1/(3*B)

    # Compute 1-phi by positive terms. Reduce phases before adding a tiny v.
    def value(j, z):
        v = z / sqrt(n*s)
        defect = fsum(c * sin(pi * ((j*t) % d) / d + v*t/2)**2
                      for t, c in terms)
        return 0.0 if defect >= 1 else exp(n * log1p(-defect))

    R = fsum(value(j, 0) for j in range(d))
    # Direct local quadrature of phi^n, with Gaussian tails truncated.
    # Scaling by sqrt(n) keeps the predicted answer of order one.
    def integrate(step):
        m = 12*step
        def weight(i):
            if abs(i) == m:
                return 1
            return 4 if i % 2 else 2
        return fsum(weight(i)*value(j, i/step)
                    for j in range(d) for i in range(-m, m+1))/(6*step*pi*sqrt(s))

    observed = integrate(4)
    assert abs(observed - integrate(8)) < 1e-10
    predicted = R / sqrt(4*pi*s)
    error = abs(observed/predicted - 1)
    assert error < 1e-8
    assert R <= 1 + d*sqrt(pi*h/(8*n)) + 1e-12
    if H >= 10000*n/(k*k):
        assert R >= 2
    c = fsum((a/h)**2 for _, a in x)
    F = max((1-h**-2)/4, 9/(125*c*c)-1/12)
    assert observed**2 <= 1/(4*pi*F) + 1e-8
    print(f"B={B} H={H:.4g} R={R:.9g} y={observed**2:.9g} relative_error={error:.2g}")
    return observed**2


if __name__ == "__main__":
    variance_checks()
    B = 350
    n = 256 * (2 * (B + 1))**6
    k = B // 7
    for H in [n//1000, n//10, (10000*n+k*k-1)//(k*k), n, 10*n]:
        compare(B, H)
    y = compare(B, 2**(B//4))
    assert abs(y/(9/(296*pi))-1) < 1e-6
