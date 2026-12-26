"""Appendix calculation for Note 17. Run python3 -I curvcheck.py separately.
Here use python3 -I normcheck.py. Only the standard library is required.
"""
from fractions import Fraction
from pathlib import Path
import runpy

cc = runpy.run_path(str(Path(__file__).with_name("curvcheck.py")))
Poly, D, E, ONE, POS = (cc[k] for k in ("Poly", "D", "E", "ONE", "POS"))
glue, twist, shear, stack, rational = (cc[k] for k in
                                        ("glue", "twist", "shear", "stack", "rational"))


def product(p, n):
    result = ONE
    for _ in range(n):
        result = result * p
    return result


def check_interval(q, a, b):
    # Transform the whole closed interval to the nonnegative ray and infinity.
    r = Poly()
    degree = len(q) - 1
    for i, c in enumerate(q):
        r = r + Poly({0: c}) * product(Poly({0: a, 1: b}), i) * product(
            Poly({0: 1, 1: 1}), degree - i)
    return min(r.get(j, 0) for j in range(degree + 1))


def main():
    assert __debug__
    cc["check_pd"](POS)
    assert POS[3] == (2, 12, 3, 11)
    piece = cc["crossing_complement"](POS, 3)
    assert piece == (Poly({-1: -1, 5: -1, 7: 1, 11: -1, 13: 1}),
                     Poly({0: -1, 2: 1, 4: -1, 8: 1, 10: -1, 12: 1}))
    b = twist(shear(stack(rational(2, 1), rational(3, 1)), -1), -5)
    t = shear(stack(shear(b, 1), shear(piece, -3)), 2)
    closure = glue(t, E)
    assert cc["slope"](t) == (1, 0)
    assert (closure.norm0(), closure.curvature(), len(closure.reduced()) - 1) == (1, 0, 18)
    print("E-closure, up to signed monomial", closure.reduced())
    print("Determinant 1, curvature 0, Jones span 18")

    # Verify the quotient by multiplying back. Variables in Poly are z=A^-2.
    q = [1, -8, 36, -58, -81, 319, -110, -420, 372, 106, -209, 23, 43, -11, -3, 1]
    y = Poly({2: 1, -2: 1})
    expanded = Poly()
    for c in reversed(q):
        expanded = y * expanded + Poly({0: c})
    numerator = D * glue(t, tuple(p.star() for p in t)) + Poly({0: -1})
    assert numerator == (ONE + y) * expanded
    grid = [Fraction(k, 2) for k in (-4, -2, -1, 0, 1, 2, 4)]
    minima = [check_interval(q, a, b) for a, b in zip(grid, grid[1:])]
    assert minima == [1, Fraction(289133, 32768), 1, Fraction(4343, 32768),
                      Fraction(4343, 32768), 1]
    print("Positive interval certificates", *minima)

    # Multiply by t^16 and use t=z^2. Modulo 2 group terms by degree mod 5.
    assert min(numerator) == -32 and all(j % 2 == 0 for j in numerator)
    degrees = sorted(16 + j // 2 for j, c in numerator.items() if c % 2)
    residues = [sum(i % 5 == r for i in degrees) % 2 for r in range(5)]
    assert len(set(residues)) == 1  # multiple of 1+t+...+t^4
    assert [i - 1 for i in degrees if i % 2] == [14, 16]
    assert [2**i % 5 for i in range(1, 5)] == [2, 4, 3, 1]
    print("Numerator in characteristic two, exponents", *degrees)
    print("Simple fifth cyclotomic factor. No rational filling with Jones polynomial one.")


if __name__ == "__main__":
    main()
