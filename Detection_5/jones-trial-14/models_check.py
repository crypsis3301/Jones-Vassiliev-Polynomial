"""Check the five-row construction in models.md. Python 3, no dependencies."""

from collections import Counter
from itertools import product


def sign(i):
    return 1 - 2 * (i % 2)


def pair(poly, i, j, di, dj, multiplicity=1):
    poly[i, j] += multiplicity
    poly[i + di, j + dj] += multiplicity


def euler(poly):
    out = Counter()
    for (i, j), c in poly.items():
        out[j] += sign(i) * c
    return out


def ladder(vertices, d, p, length):
    """Track exponents under elimination, using distinct source and sink labels."""
    arrows = {}
    for k in range(length):
        j = (p + k) % 2
        i = j - d - k
        pair(vertices, i, j, 3, 3)
        arrows[k, k] = 1
        if k:
            old_j = 1 - j + 3
            old_i = old_j - d - k + 1
            assert (old_i - i, old_j - j) in {(3, 2), (5, 4)}
            arrows[k, k - 1] = 0
    for k in range(length - 1):
        assert arrows.pop((k + 1, k)) == 0
        arrows[0, k + 1] = arrows.pop((0, k)) + arrows.pop((k + 1, k + 1))
    assert arrows == {(0, length - 1): length}
    assert (j + 3) % 2 == (p + length) % 2


def check(free, bars):
    p = free % 2
    vertices = Counter({(p - free, p): 1})
    for d, parity, length in bars:
        ladder(vertices, d, parity, length)
    n = sum(vertices.values())
    counts = euler(vertices)
    transfer = Counter({(0, 0): 1 - counts[0], (0, 1): -counts[1],
                        (0, 2): counts[4]})
    residual = vertices.copy()
    for (i, j), c in transfer.items():
        pair(residual, i, j, 3, 2, c)
    residual[0, 0] -= 1
    assert not any(euler(residual).values())
    bn = Counter()
    rem = Counter()
    for (i, j), c in residual.items():
        while j:
            i, j = i - 1, j - 1
            bn[i, j, 1] += c
            c = -c
        rem[i] += c
    for i in range(min(rem), max(rem)):
        c = rem[i]
        rem[i + 1] -= c
        bn[i, 0, 1] += c
        bn[i + 1, 1, 1] -= c
        bn[i + 1, 0, 2] += c
    assert rem[max(rem)] == 0

    def pad(i, j, r, c):
        assert 0 <= j <= 2 - r
        for k in (i, i + 1):
            transfer[k, j] += c
            transfer[k + 1, j + r] += c
            bn[k, j, r] += c
            bn[k + 3, j + 2, r] += c

    for i, j in list(transfer):
        if transfer[i, j] < 0:
            offset = int(j == 2)
            pad(i - offset, j - offset, 1, -transfer[i, j])
    for i, j, r in list(bn):
        if bn[i, j, r] < 0:
            offset = int(j >= 2)
            pad(i - 3 * offset, j - 2 * offset, r, -bn[i, j, r])
    for (i, j), c in transfer.items():
        assert c >= 0
        pair(vertices, i, j, 3, 2, c)
    target = Counter({(0, 0): 1})
    for (i, j, r), c in bn.items():
        assert c >= 0 and r in (1, 2)
        pair(target, i, j, 1, r, c)
    assert +vertices == +target
    assert all(0 <= j <= 4 for i, j in vertices)
    assert euler(vertices) == Counter({0: 1})
    h = sum(vertices.values())
    assert h <= 131 * (n + 1) + 24 * abs(free)
    return h


if __name__ == "__main__":
    # Synthetic Smith data satisfying the two Euler sums, no realization assumed.
    cases = []
    for d, p, e in product(range(-4, 5), range(2), range(1, 17)):
        bars = [(d, p, e)]
        if e % 2:
            bars.append((d + 1, 1 - p, e))
        for free in (-6, 0, 8):
            cases.append(check(free, bars))
        cases.append(check(-3, bars + [(0, p, 1)]))
    cases.append(check(0, [(8, 1, 1000)]))
    cases.append(check(0, []))
    # Equal-variable profile of D_+(D_+(U,1),0) from Detection_4/05-colors.tex.
    print("Five-row synthetic checks", len(cases), "largest h", max(cases))
    print("Whitehead-double profile h", check(0, [(d, p, 1)
          for d, p in product((-1, 0), range(2))] * 2))
