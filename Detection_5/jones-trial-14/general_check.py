"""Finite checks of the signed two-level profile and offset arithmetic."""
from itertools import product


def check_profiles():
    total = exact = 0
    for e, o, m, u in product(range(-16, 17, 2), range(-15, 16, 2),
                              range(0, 50, 2), range(-16, 17)):
        if m + u < 0 or 2 * m + u <= 0:
            continue
        counts = {(e, 0): m + u + 1, (e, 1): m, (o, 0): m + u, (o, 1): m}
        sign = 1 if o > e else -1
        D = o - e + sign
        for sigma in (-1, 1):
            offsets = {(d, p): sigma * p + (D if d == o else 0) for d, p in counts}
            def moment(center, power):
                return sum((-1 if (d+p) % 2 else 1) * count *
                           (offsets[d, p] - center) ** power
                           for (d, p), count in counts.items())
            assert moment(0, 0) == 1
            A = moment(0, 1)
            assert A == -D * u
            variance = moment(A, 2)
            assert variance == 2 * D * sigma * m - D**2 * u * (u + 1)
            if sigma == -sign:
                assert variance < 0
            for P, Q in product(counts, repeat=2):
                d, p = P
                t, q = Q
                v = t - d + 1
                if v <= 0 or (p - v - q) % 2:
                    continue
                defect = offsets[Q] - offsets[P] - v
                assert defect == (-2 if d == t and 2*p == 1+sigma else 0)
            survivors = (offsets[e, 0] - e, offsets[o, 1] - o)
            if variance == 0 and A in survivors:
                assert sigma == sign and m > 0 and m % abs(D) == 0
                assert u not in (0, -1) and e * o > 0
                assert e in (D*u, D*u + 2*sign)
                exact += 1
            total += 1
    assert exact > 0
    print(total, "signed offset profiles,", exact, "passing the two scalar equalities")


if __name__ == "__main__":
    check_profiles()
