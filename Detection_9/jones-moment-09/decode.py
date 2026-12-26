"""Recover the normalized annular bracket as in closures.tex, Sections 18–23.

decode(F, E, c, D) takes F = delta * V(P(C)) at t = A**(-4), and E[j]
the unreduced, zero-framed companion colors for 0 <= j <= D+1. Laurent
polynomials are dicts {A exponent: integer coefficient}, omitting zeros.
The result maps each nonzero index term j to its coefficient p_j in the
Chebyshev basis, including index 0 when present. Inputs are left intact.

For odd c use E = [odd_color(c, j) for j in range(D+2)]. For even c
supply the colors for the amphichiral companion of Section 22. The
theorem assumes a knot pattern within budget. This code does not decide
whether the supplied data are realized by knots.

Run python3 -IB decode.py to check the degree cutoffs on finite samples.
"""
from collections import defaultdict


def odd_color(c, j):
    """Section 20, negative two-braid knot T(2,-c)."""
    if c < 3 or c % 2 == 0 or j < 0:
        raise ValueError("expected odd c >= 3 and j >= 0")
    color = defaultdict(int)
    for i in range(j + 1):
        center = 2*c*(j*(j + 2) - i*(i + 1))
        for shift in range(-4*i, 4*i + 1, 4):
            color[center + shift] += (-1)**i
    return dict(color)


def decode(F, E, c, D):
    """Divide from the top, subtracting each recovered term in full."""
    if c < 3 or not 0 <= D < c:
        raise ValueError("expected c >= 3 and 0 <= D < c")
    R = {k: v for k, v in F.items() if v}
    p = {}

    def take(j, floor):
        # No lower color contributes in degrees >= floor + h.
        color = E[j]
        h = max(color)
        while R:
            k = max(R)
            if k < floor + h:
                break
            coeff, rem = divmod(R[k], color[h])
            if rem:
                raise ValueError("nonintegral coefficient")
            p.setdefault(j, {})[k - h] = coeff
            for power, value in color.items():
                t = k - h + power
                R[t] = R.get(t, 0) - coeff * value
                if not R[t]:
                    del R[t]

    width = 4*D + 4
    if c % 2:
        floor = -6*D - 2
        for j in range(D + 1, 2, -1):
            take(j, floor)
        if R:
            span = max(R) - min(R)
            if span <= width:
                take(0, floor)
            elif 4*c + 4 <= span <= 8*c:
                take(1, floor)
            elif span >= 12*c - 8 and D >= 1:
                take(2, floor)
                take(0, floor)
    else:
        for j in range(D + 1, -1, -1):
            if not R:
                break
            d = c*j*(j + 1) + 2*j
            if 2*d <= max(R) - min(R) <= 2*d + width - 4*j:
                take(j, min(R) + d)
    if R:
        raise ValueError("remainder outside the predicted ranges")
    return p


def _test_color(c, j):
    if c % 2:
        return odd_color(c, j)
    if j == 0:
        return {0: 1}
    if c == 4 and j == 1:
        return {-10: -1, 10: -1}  # actual figure-eight E_1
    # Synthetic even colors. Only the two extreme degrees are prescribed.
    d = c*j*(j + 1) + 2*j
    return {-d: -1, 4-d: 2, d-4: 2, d: -1}


def _evaluate(p, E):
    F = defaultdict(int)
    for j, poly in p.items():
        for a, x in poly.items():
            for b, y in E[j].items():
                F[a + b] += x*y
    return {k: v for k, v in F.items() if v}


def check():
    delta = {-2: -1, 2: -1}
    for c, V in [(3, {4: 1, 12: 1, 16: -1}),
                 (4, {-8: 1, -4: -1, 0: 1, 4: -1, 8: 1})]:
        E = [_test_color(c, j) for j in range(2)]
        F = _evaluate({0: delta}, [V])
        assert E[1] == F and decode(F, E, c, 0) == {1: {0: 1}}
        assert decode(delta, E, c, 0) == {0: delta}

    # At c=3 the low terms of E_2 can cancel against p_0.
    E = [odd_color(3, j) for j in range(4)]
    p = {2: {0: 1}, 0: {4: -1, 8: -1}}
    assert decode(_evaluate(p, E), E, 3, 2) == p

    count = 0
    for c in range(3, 12):
        E = [_test_color(c, j) for j in range(c + 1)]
        for D in range(c):
            for L in (-6*D-2, -2*D-2, 2*D-2):
                U = L + 4*D + 4
                for j in range(D + 2):
                    # One parity, both ends of the allowed range. Test
                    # full width and the two singleton extremes at index j.
                    p = {i: {L+2*i: 3, U-2*i: -2}
                         for i in range(j, -1, -2)}
                    for top in (p[j], {L+2*j: 1}, {U-2*j: -1}):
                        p[j] = top
                        F = _evaluate(p, E)
                        assert decode(F, E, c, D) == p, (c, D, L, j, p)
                        count += 1
    print("PASS trefoil and figure-eight E_1, low-term cancellation,",
          count, "support tests (synthetic even colors except E_0 and figure-eight E_1)")


if __name__ == "__main__":
    check()
