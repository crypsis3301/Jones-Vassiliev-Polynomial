"""Exact finite checks of the examples and torus conventions in Trial 22."""
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def cyclo10(terms):
    # Reduce in Z[A]/(Phi_10), treating A^10 as 1.
    a = [0]*10
    for j, value in terms:
        a[j % 10] += value
    for j in range(9, 3, -1):
        for k in range(1, 5):
            a[j-k] += (-1)**(k-1)*a[j]
    return a[:4]


def check_example():
    # Expand the displayed cube integrally before reduction modulo 3.
    terms = [(6, 1)] + [(i+j, c*f) for i, c in [(0, 1), (1, -1), (4, 1)]
                        for j, f in [(9, 1), (10, 3), (11, 3), (12, 1)]]
    v = cyclo10(terms)
    norm = cyclo10((i-j, a*b) for i, a in enumerate(v) for j, b in enumerate(v))
    assert v == [-3, 0, -4, 2] and norm == [21, 0, 10, -10]
    assert [u % 3 for u in norm] != [1, 0, 0, 0]
    print("Whitehead example B and norm representatives", v, norm)


def check_levels():
    # Assemble a word S T^a S T^b S with a*b = 1 (mod m).
    # Acting on the vacuum tests the diagonal action (signs of labels
    # are immaterial on odd functions). Work in an auxiliary finite
    # field of characteristic 1 mod m without normalizing scalars.
    total = 0
    for m in [5, 7, 9, 11, 15, 21, 25, 27, 33, 35, 45, 49, 55]:
        field = next(k*m+1 for k in range(1, 1000) if prime(k*m+1))
        q = next(x for x in range(2, field) if pow(x, m, field) == 1
                 and all(pow(x, j, field) != 1 for j in range(1, m)))
        powers = [pow(q, i, field) for i in range(m)]

        def fourier(v):
            return [sum(c*powers[(x*y) % m] for y, c in enumerate(v)) % field
                    for x in range(m)]

        def twist(v, k):
            return [(vx*powers[(-k*x*x*pow(2, -1, m)) % m]) % field
                    for x, vx in enumerate(v)]

        v = [0]*m
        v[1], v[-1] = 1, -1
        f = fourier(v)
        for a in range(1, m):
            if gcd(a, m) != 1:
                continue
            b = pow(a, -1, m)
            # ST^a ST^b S = [[-a, ab-1], [1, -b]].
            result = fourier(twist(fourier(twist(f, b)), a))
            assert {i for i,x in enumerate(result) if x} == {a, m-a}
            assert (result[a]+result[-a]) % field == 0
            total += 1
    print("Torus signed vacuum permutations checked", total)


def check_balanced():
    n, nn, k, l, r = 3, 8, -1, 3, 5
    assert n*nn-r*r*(nn*k+n*l) == -1
    assert gcd(n, k*r) == gcd(nn, l*r) == 1
    assert n % r in (2, r-2) and nn % r in (2, r-2)
    print("Balanced example determinant -1, lens numerators 3 and 8")
    # Directly test the excluded interval supports at prime levels.
    tests = 0
    for r in range(5, 102):
        if not prime(r):
            continue
        h = (r-1)//2
        for shift in range(r):
            gap = set(range(h, r))
            assert gap & {shift, (shift+h) % r}
            assert gap - {shift, (shift+h) % r}
            tests += 1
    print("Two-residue support tests", tests)


if __name__ == "__main__":
    check_example()
    check_levels()
    check_balanced()
