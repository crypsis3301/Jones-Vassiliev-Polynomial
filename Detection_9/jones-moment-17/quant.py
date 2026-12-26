"""Exact checks of constants and numerical cross-checks for quant.md."""

from cmath import exp, phase
from fractions import Fraction
from itertools import combinations_with_replacement
from math import cos, pi, prod, sin, sqrt


def constants():
    a, b, c = map(Fraction, ("1.987", "2.949", "3.84"))
    s = Fraction(".051")
    assert a*a < 4-s and b == 3-s
    assert 1 / ((1 + Fraction(".974")) ** 2) * s + 1 / (
        2 + 2 * Fraction(".993")
    ) < Fraction(".515") ** 2
    assert a / Fraction(".515") > c
    assert 4 * Fraction(".993") * (1-s/2) > c
    for m, e in [
        ((a, b, b), ("0", ".05", ".05")),
        ((a, b, c), ("0", ".05", ".095")),
        ((a, c, c), ("0", ".095", ".095")),
        ((b, b, b), (".095", ".095", ".095")),
    ]:
        u, v, w = (1 - 1 / (r*r) for r in m)
        radial = (u+v+w)/2 - 1 - s*u*(v+w)/4
        L = prod(m)
        loss = (Fraction("2.5") + Fraction(".18") * sum(t*t for t in m)
                + 2*L * sum(t*Fraction(r) for t, r in zip(m, e)))
        assert radial > Fraction(".24") and radial**2 * L**2 > loss
        print(tuple(map(float, m)), float(radial), float(radial**2 * L**2), float(loss))


def sample(k):
    theta = 2*pi/k
    x, d = exp(1j*theta), 2*sin(theta/2)
    s = d*d
    v = 1-s

    # Generate (a,b,p mod 2,q mod 2) by quarter-turns of twisted tangles.
    states = [(1, 0, 1, 0)]
    for _ in range(2):
        states = [
            (x**j*b + (x**j - 1)*a/d, a, (q + j*p) % 2, p)
            for a, b, p, q in states for j in (-5, -3, -2, 2, 3, 5)
        ]
    states.extend([((x**j - 1)/d, 1, j % 2, 1)
                   for j in range(-9, 10) if abs(j) >= 2])
    states = [(a, a+d*b, p, q) for a, b, p, q in states if abs(a) > 1.5]

    # Stack three rational tangles and take the trace. Include a free vertical
    # twist, selecting the optimal exponent of each parity by rounding.
    minimum, count = float("inf"), 0
    for triple in combinations_with_replacement(states, 3):
        (a, z, p, q), (b, w, r, t), (c, u, h, i) = triple
        ang = phase((a*b*c)/(z*w*u))/theta
        for parity in range(2):
            if (q*r*h + p*t*h + p*r*i + parity*p*r*h) % 2 == 0:
                continue
            j = 2*round((ang-parity)/2)+parity
            value = abs(x**j * z*w*u - v*a*b*c)/d
            assert value > 1
            count += 1
            minimum = min(value, minimum)
    print(k, count, minimum)


if __name__ == "__main__":
    constants()
    for k in (12, 26, 28, 30, 42, 64, 100, 1000, 10000, 1000000):
        sample(k)
