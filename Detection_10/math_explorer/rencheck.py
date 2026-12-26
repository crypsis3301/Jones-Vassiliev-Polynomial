"""Exact TL expansion of the block in Q. Ren, arXiv:2609.11084, §2.2.

Rows correspond to Y, columns to X in Y T X = F I + G e.  Use the three
one-cup diagrams first, then the two diagrams with no through strands.
An integer tuple m records partners, m[m[i]] = i, with bottom endpoints
first and both edges numbered left to right, from zero.
"""

import json
from collections import Counter
from math import comb


WORD = (-2, 1, 1, 1, -2, 4, -5, -5, -5, 4)
IDENTITY = (2, 3, 0, 1)
TURNBACK = (1, 0, 3, 2)


def _cup(m, i):
    """Insert two mutually paired endpoints starting at index i."""
    shifted = tuple(v + 2 if v >= i else v for v in m)
    return shifted[:i] + (i + 1, i) + shifted[i:]


def _cap(m, i):
    """Join adjacent endpoints and count any new circle."""
    x, y = m[i:i + 2]
    loop = x == i + 1
    partners = list(m)
    if not loop:
        partners[x], partners[y] = y, x
    del partners[i:i + 2]
    return tuple(v - 2 if v > i else v for v in partners), int(loop)


BASIS = tuple(_cup(IDENTITY, 2 + i) for i in range(3)) + (
    (1, 0, 3, 2, 5, 4),  # (12)(34) on the four-point edge
    (1, 0, 5, 4, 3, 2),  # (14)(23)
)


def _block(x, word=WORD):
    """Apply T to x. Keys are (matching, A exponent, circle count)."""
    bottom = len(x) - 4
    middle = bottom + 2  # positions 3 and 4 in Ren's one-based notation
    states = Counter({(_cup(x, middle), 0, 0): 1})
    for g in reversed(word):  # rightmost factor acts first
        i = bottom + abs(g) - 1
        sign = 1 if g > 0 else -1
        result = Counter()
        for (m, power, loops), count in states.items():
            # sigma_i^sign = A^sign I + A^-sign E_i
            result[m, power + sign, loops] += count
            h, extra = _cap(m, i)
            result[_cup(h, i), power - sign, loops + extra] += count
        states = result
    result = Counter()
    for (m, power, loops), count in states.items():
        h, extra = _cap(m, middle)
        result[h, power, loops + extra] += count
    return result


def _finish(m, row):
    """Apply the reflection of BASIS[row] as Y."""
    if row < 3:
        return _cap(m, 2 + row)
    # Close (12) or the inner (23), then join the remaining pair.
    h, first = _cap(m, 2 if row == 3 else 3)
    h, second = _cap(h, 2)
    return _cup(h, 2), first + second


def _expand(states, row=None):
    """Collect exact integer Laurent polynomials, expanding every circle."""
    result = {}
    for (m, power, loops), count in states.items():
        if row is not None:
            m, extra = _finish(m, row)
            loops += extra
        poly = result.setdefault(m, Counter())
        for k in range(loops + 1):
            poly[power - 2 * loops + 4 * k] += count * (-1)**loops * comb(loops, k)
    return {m: {p: c for p, c in poly.items() if c}
            for m, poly in result.items() if any(poly.values())}


def _jet(poly):
    """Return P(a), (A P'/2)(a) modulo 5 for an even Laurent polynomial.

    Differentiate before evaluating.  All basis outputs have even powers
    because the block has ten crossings and each circle adds even powers.
    Thus the answer is in the prime subfield, using a^(2k) = 2^k.
    """
    value = derivative = 0
    for power, coeff in poly.items():
        if power % 2:
            raise ValueError("Only even Laurent powers are supported")
        k = power // 2
        term = coeff * pow(2, k, 5)
        value += term
        derivative += k * term
    return value % 5, derivative % 5


def run() -> dict:
    """Compute all 25 pairs and check the first-order relation at A² = 2."""
    identity4 = (4, 5, 6, 7, 0, 1, 2, 3)
    if identity4 in _expand(_block(identity4)):
        raise ArithmeticError("Ren's four-through coefficient did not vanish")
    f, df, g = ([[0] * 5 for _ in BASIS] for _ in range(3))
    for j, x in enumerate(BASIS):
        states = _block(x)
        for i in range(len(BASIS)):
            pair = _expand(states, i)
            if pair.keys() - {IDENTITY, TURNBACK}:
                raise ArithmeticError("Unexpected two-strand matching")
            f[i][j], df[i][j] = _jet(pair.get(IDENTITY, {}))
            g[i][j], _ = _jet(pair.get(TURNBACK, {}))
            if f[i][j] or (df[i][j] - 3 * g[i][j]) % 5:
                raise ArithmeticError(f"Failed at row {i + 1}, column {j + 1}")
    return {
        "word": list(WORD),
        "basis": ["cup 1", "cup 2", "cup 3", "(12)(34)", "(14)(23)"],
        "pairs": len(BASIS)**2,
        "four_through_zero": True,
        "F": f, "DF": df, "G": g,
        "scope": (
            "Rows Y, columns X. Values at A^2 = 2 modulo 5, D = (A/2) d/dA "
            "before evaluation. The implication G(a) = 0 assumes F is "
            "identically zero in the Laurent ring."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
