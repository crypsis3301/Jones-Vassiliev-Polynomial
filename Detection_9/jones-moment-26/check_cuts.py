"""An exploratory common-zero test for the three examples from Note 17.

Run python3 -I jones-moment-26/check_cuts.py from the prototype directory.
Only the standard library and the adjacent Note 17 source are needed.
The crossing numbers in the output are one-based positions in the PD list.
"""
from math import isqrt
from pathlib import Path
from runpy import run_path

cc = run_path(str(Path(__file__).resolve().parents[1] / "jones-moment-17" / "curvcheck.py"))
I, E, glue = cc["I"], cc["E"], cc["glue"]
twist, shear, rational, stack = (cc[k] for k in ("twist", "shear", "rational", "stack"))


def coefficients(f):
    """Remove an invertible power of z from f(z), then take t=z^2=A^-4."""
    lo = min(f)
    assert all((j - lo) % 2 == 0 for j in f)
    return [f.get(i, 0) for i in range(lo, max(f) + 1, 2)]


def evaluate(f, x, p):
    y = 0
    for a in reversed(f):
        y = (x*y + a) % p
    return y


def mod97(f):
    """Return the coefficients of 1 and z with z^2 = 30 in characteristic 97."""
    return tuple(sum(a*pow(30, j//2, 97) for j, a in f.items() if j % 2 == r) % 97
                 for r in (0, 1))


def abs_resultant(f, g):
    """Fraction-free elimination of the Sylvester matrix."""
    n, m = len(f) - 1, len(g) - 1
    rows = [[0]*i + f + [0]*(m-1-i) for i in range(m)]
    rows += [[0]*i + g + [0]*(n-1-i) for i in range(n)]
    assert n + m > 0
    prev = 1
    for k in range(n + m - 1):
        pivot = next((i for i in range(k, n + m) if rows[i][k]), None)
        if pivot is None:
            return 0
        rows[k], rows[pivot] = rows[pivot], rows[k]
        for i in range(k + 1, n + m):
            for j in range(k + 1, n + m):
                x = rows[i][j]*rows[k][k] - rows[i][k]*rows[k][j]
                assert x % prev == 0
                rows[i][j] = x // prev
        prev = rows[k][k]
    return abs(rows[-1][-1])


def certificate(tangle):
    f, g = map(coefficients, tangle)
    p = abs_resultant(f, g)
    if p == 1:
        # The integral Bezout relation rules out a common root in every field.
        return None
    # Special to this dataset. A general search must handle zero and composite
    # resultants, extension fields, and roots at zero or infinity separately.
    assert p >= 2 and all(p % i for i in range(2, isqrt(p)+1))
    roots = [x for x in range(1, p) if evaluate(f, x, p) == evaluate(g, x, p) == 0]
    assert len(roots) == 1
    return p, roots[0]


def main():
    assert __debug__
    for label, pd, expected in (("K14n10510", cc["NEG"], 11), ("K14n21881", cc["POS"], 7)):
        cc["check_pd"](pd)
        found = {}
        reference = None
        for j in range(len(pd)):
            piece = cc["crossing_complement"](pd, j)
            v = glue(piece, twist(I, 1))
            assert v.norm0() == 1
            if reference is None:
                reference = v.reduced()
            assert v.reduced() == reference
            hit = certificate(piece)
            if hit:
                p, x = hit
                assert evaluate(reference, x, p) == 0
                found[j+1] = hit
        assert len(found) == expected
        print(label, len(found), "of", len(pd), "crossing complements (p, t)", found)

    # The tangle T in the last section of Note 17, in normcheck.py conventions.
    piece = cc["crossing_complement"](cc["POS"], 3)
    b = twist(shear(stack(rational(2, 1), rational(3, 1)), -1), -5)
    left, right = shear(b, 1), shear(piece, -3)
    assert mod97(cc["D"]) == (0, 41)
    assert tuple(map(mod97, left)) == ((0, 0), (0, 12))
    assert tuple(map(mod97, right)) == ((0, 41), (96, 0))
    assert tuple(map(mod97, stack(left, right))) == ((0, 0), (0, 0))
    t = shear(stack(left, right), 2)
    v = glue(t, E)
    assert (v.norm0(), v.curvature(), len(v.reduced())-1) == (1, 0, 18)
    assert certificate(t) == (97, 30)
    assert evaluate(v.reduced(), 30, 97) == 0
    print("Note 17 tangle T, (p, t)", certificate(t))
    for f in t:
        print(coefficients(f), "at 30 modulo 97 gives", evaluate(coefficients(f), 30, 97))


if __name__ == "__main__":
    main()
