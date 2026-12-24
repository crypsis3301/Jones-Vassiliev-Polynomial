"""Exact finite checks of the ternary Jones-line calculations in growth.md."""

from collections import Counter
from itertools import product


def gauss_coefficients(terms):
    """Represent the sum at each weight as a + b*zeta, zeta^2 = -1-zeta."""
    counts = Counter((weight, phase % 3) for weight, phase in terms)
    result = {}
    for weight, _ in counts:
        a, b, c = (counts[weight, j] for j in range(3))
        if a != c or b != c:
            result[weight] = a - c, b - c
    return result


def plane_checks():
    # All nonsingular binary quadratic forms over F_3 and all small
    # sums on the four projective classes of coordinate functionals.
    directions = [(1, 0), (0, 1), (1, 1), (1, -1)]
    tests = 0
    for a, b, c in product(range(3), repeat=3):
        if (a * c - b * b) % 3 == 0:
            continue
        # The matrix adjugate gives dual isotropy up to an invertible scalar.
        isotropic = [(c*x*x - 2*b*x*y + a*y*y) % 3 == 0 for x,y in directions]
        for sums in product(range(-2, 3), repeat=4):
            terms = []
            for x, y in product(range(3), repeat=2):
                weight = sum(s for s, (i,j) in zip(sums, directions) if (i*x+j*y)%3)
                terms.append((weight, a*x*x + 2*b*x*y + c*y*y))
            active = [i for i, s in enumerate(sums) if s]
            predicted = not active or (len(active) == 1 and isotropic[active[0]])
            assert (set(gauss_coefficients(terms)) == {0}) == predicted
            tests += 1
    print("Plane tests", tests)


def surface_check():
    # Directly use all 3^10 assignments of x in the Gauss sum for Q.
    # Here Q = [[2 M, I], [I, 0]] and coedges project to last five entries.
    u = (1, 2, 2, 0, 3)
    rates = (1, 1, 1, 1, -1)
    assert sum(i*i*j for i, j in zip(u, rates)) == 0
    vectors = list(product(range(3), repeat=5))
    terms = Counter()
    for x in vectors:
        upper = 4 * x[3] * sum(i*j for i, j in zip(x, u))
        for y in vectors:
            phase = (upper + 2 * sum(i*j for i, j in zip(x, y))) % 3
            weight = sum(i for i,j in zip(rates, y) if j)
            terms[weight,phase] += 1
    result = gauss_coefficients(terms.elements())
    assert result == {0:(81,0), 1:(162,0), 3:(162,0), 4:(-162,0)}
    print("Five-site coefficients before normalization", dict(sorted(result.items())))


def rank_three_check():
    columns = [(2,0,0), (0,2,0), (0,0,2)] + [(1,s,t) for s,t in product((-1,1),repeat=2)]
    rates = (-1,-1,-1,1,1,1,1)
    directions = set()
    for c in columns:
        directions.add(min(tuple((sign*i)%3 for i in c) for sign in (1,-1)))
    assert len(directions) == 7
    for i,j in product(range(3), repeat=2):
        assert sum(c[i]*c[j]*s for c,s in zip(columns,rates)) == 0
    counts = Counter()
    for x,y,z in product(range(3),repeat=3):
        weight = sum(r for (i,j,k),r in zip(columns,rates) if (x*i+y*j+z*k)%3)
        counts[weight,(2*x*y+y*y-z*z)%3] += 1
    assert {w for w,_ in counts} == {0,3}
    assert [counts[3,i] for i in range(3)] == [2,2,2]
    assert set(gauss_coefficients(counts.elements())) == {0}
    print("Rank-three weight and phase counts", dict(sorted(counts.items())))


if __name__ == "__main__":
    plane_checks()
    surface_check()
    rank_three_check()
