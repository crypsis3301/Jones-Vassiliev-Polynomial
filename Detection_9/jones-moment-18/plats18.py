"""Exact six-plat checks for Note 18. Run with python3 -I plats18.py.

The braid smoothing and orientation conventions follow Note 13 (redcheck.py).
Each Laurent polynomial is a dictionary from exponent to integer coefficient.
No input files or third-party modules are needed.
"""

from collections import defaultdict
from math import comb, isqrt


CAPS = (1, 0, 3, 2, 5, 4)  # Partners of the six endpoints, numbered from zero.
ARROWS = (1, -1, -1, 1, 1, -1)
ONE = {0: 1}


def collect(terms):
    result = defaultdict(int)
    for degree, coefficient in terms:
        result[degree] += coefficient
    return {j: b for j, b in result.items() if b}


def inverse(word):
    return [-a for a in reversed(word)]


def comm(a, b):
    return a + b + inverse(a) + inverse(b)


def braid(k, x, y, j=0):
    """Insert j positive full twists into the middle D^(-k) block."""
    assert 0 <= j <= k
    g = comm(comm([2] * 2, [3 if x > 0 else -3] * abs(x)), [4] * y)
    full = [1, 2] * 3
    twists = full * k
    other = g + twists + inverse(g)
    return twists + other + inverse(full) * (k-j) + inverse(other) + [2, 4]


def circles(a, b):
    """Count cycles made by gluing two perfect matchings."""
    remaining = set(range(6))
    count = 0
    while remaining:
        count += 1
        i = min(remaining)
        while i in remaining:
            remaining.remove(i)
            remaining.remove(a[i])
            i = b[a[i]]
    return count


def topology(word):
    labels = list(range(6))
    writhe = 0
    for letter in word:
        i = abs(letter) - 1
        x, y = labels[i:i+2]
        writhe += (1 if letter > 0 else -1) * ARROWS[x] * ARROWS[y]
        labels[i:i+2] = y, x
    assert labels == [0, 2, 1, 4, 3, 5]
    bottom = tuple(labels[CAPS[labels.index(i)]] for i in range(6))
    for matching in (CAPS, bottom):
        assert all(ARROWS[i] == -ARROWS[j] for i, j in enumerate(matching))
    assert circles(CAPS, bottom) == 1
    return writhe


def turnback(pair, i):
    """Apply e_i (one-based braid index), returning the pairing and loop count."""
    left, right = i - 1, i
    x, y = pair[left], pair[right]
    if x == right:
        return pair, 1
    out = list(pair)
    out[left], out[right] = right, left
    out[x], out[y] = y, x
    return tuple(out), 0


def smooth(states, word):
    """Read top to bottom. Each key stores a matching and an A exponent."""
    for letter in word:
        sign = 1 if letter > 0 else -1
        nxt = defaultdict(int)
        for (pair, j), c in states.items():
            nxt[pair, j + sign] += c
            other, loop = turnback(pair, abs(letter))
            if loop:  # d = -A^2 - A^(-2)
                nxt[other, j - sign + 2] -= c
                nxt[other, j - sign - 2] -= c
            else:
                nxt[other, j - sign] += c
        states = {key: c for key, c in nxt.items() if c}
    return states


def closure(states, bottom, phase):
    """Close with bottom, using reduced bracket d^(circles-1) and (-A^3)^(-phase)."""
    result = defaultdict(int)
    for (pair, j), c in states.items():
        loops = circles(pair, bottom) - 1
        sign = -1 if (loops + phase) % 2 else 1
        for r in range(loops + 1):
            result[j - 3*phase + 4*r - 2*loops] += c * sign * comb(loops, r)
    return {j: c for j, c in result.items() if c}


def in_t(p):
    assert all(j % 4 == 0 for j in p)
    return {-j // 4: c for j, c in p.items()}


def plat(word):
    """Compute f and f-dY directly, then check the auxiliary crossing identity."""
    writhe = topology(word)
    assert writhe == 2
    states = smooth({(CAPS, 0): 1}, word)
    original = closure(states, CAPS, writhe)
    bottom, loops = turnback(CAPS, 4)
    assert loops == 0
    alternate = closure(states, bottom, writhe)
    assert all(j % 4 == 2 for j in alternate)
    f = in_t(original)
    difference = in_t(collect(list(original.items()) + [
        (j + shift, c) for j, c in alternate.items() for shift in (-2, 2)
    ]))
    # The extra crossing has a formal phase choice of 1.
    h = in_t(closure(smooth(states, [4]), CAPS, 1))
    assert difference == collect([(j-1, -c) for j, c in f.items()] + [
        (j + shift, -c) for j, c in h.items() for shift in (0, 1)
    ])
    return f, difference


def fold(p, n):
    return collect((j % n, c) for j, c in p.items())


def moments(p, sign, order):
    """Logarithmic derivatives at 1 or -1, including order zero."""
    return tuple(sum(c * j**r * sign**(j % 2) for j, c in p.items())
                 for r in range(order + 1))


def at_i(p, derivative=False):
    residues = [0] * 4
    for j, c in p.items():
        residues[j % 4] += c * (j if derivative else 1)
    return residues[0] - residues[2], residues[1] - residues[3]


def middle_disk(f, k, x, y):
    """Check f_k = 1 and (f_k-f) = (1+t^-3+...+t^(-3(k-1)))(f_1-f)."""
    def twisted(j):
        word = braid(k, x, y, j)
        writhe = topology(word)
        assert writhe == 2 - 2*j
        return in_t(closure(smooth({(CAPS, 0): 1}, word), CAPS, writhe))

    first, deleted = twisted(1), twisted(k)
    assert first != ONE and deleted == ONE
    delta = collect(list(first.items()) + [(j, -c) for j, c in f.items()])
    assert collect(list(f.items()) + [
        (j-3*r, c) for j, c in delta.items() for r in range(k)
    ]) == deleted


def check_radius(radius):
    """Numerical margins in the propagation argument of Note 13."""
    # At width two, 4 B_0 - 2(6h + 6 ell + radius) increases in both
    # h and ell. Test h = 0, ell = 2.
    assert 4 * (864*2 + 4) > 2 * (6*2 + radius)
    # At width >= 3, d >= 6 and ell >= 2. Thus C >= qp >= 180
    # and C' <= C + radius <= 5C <= (d-1)C.
    assert radius <= 4 * comb(6, 2) * (6*2)


def short_lifts(f):
    """All surviving representatives for 3 | N and N <= span(f)."""
    value, deriv = at_i(f), at_i(f, True)
    survivors = []
    for n in range(3, max(f) - min(f) + 1, 3):
        q = fold(f, n)
        for start in q:  # Smallest exponent modulo n.
            a = {start + (j-start) % n: c for j, c in q.items()}
            shift = -sum(j*c for j, c in a.items())
            assert shift % n == 0
            lift = {j + shift: c for j, c in a.items()}
            if at_i(lift) != value:
                continue
            if n % 4 == 0 and at_i(lift, True) != deriv:
                continue
            assert lift == ONE
            survivors.append(n)
    return tuple(survivors)


def prefix_checks(f):
    """For N > span(f), test P(i) != [P(1)]_z for all z = i^N."""
    prefix = {}
    small = []
    for j in sorted(f)[:-1]:
        prefix[j] = f[j]
        x, y = at_i(prefix)
        m = sum(prefix.values())
        assert y != 0  # In particular (x,y) != (m,0) at z=1.
        for r in (1, 2, 3):
            # The four-term sum vanishes, so m modulo 4 works even for m < 0.
            geometric = {r*s: 1 for s in range(m % 4)}
            assert (x, y) != at_i(geometric)
        if max(abs(x), abs(y)) <= 1:
            small.append((x, y, m))
    return tuple(sorted(small))


def norm(p):
    return collect((j-k, b*c) for j, b in p.items() for k, c in p.items())


def norm_test(f, difference, prime, b):
    """P = (1-d^2)(1-f f*) + (f-dY)(f-dY)*, with 1-d^2 = -1-t-t^-1."""
    v = {-1: -1, 0: -1, 1: -1}
    p = collect(list(v.items()) + list(norm(difference).items()) + [
        (j + k, c) for j, c in norm(f).items() for k in v
    ])
    radius = max(p)
    assert min(p) == -radius and all(p[-j] == c for j, c in p.items())
    assert prime > 2 and all(prime % n for n in range(2, isqrt(prime) + 1))
    disc = (b*b - 4) % prime
    assert disc not in {n*n % prime for n in range(prime)}

    def remainder(derivative):
        # Horner for t^radius times P or D_t P, using t^2 = bt - 1.
        u = w = 0
        for j in range(radius, -radius-1, -1):
            c = p.get(j, 0) * (j if derivative else 1)
            u, w = (c-w) % prime, (u+b*w) % prime
        return u, w

    first, second = remainder(False), remainder(True)
    assert first == (0, 0) and second != first
    return radius, disc, first, second


def verify(k, x, y, *, length, extrema, mass, ninth, deriv_i, survivors, small,
           prime, b, expected_norm):
    word = braid(k, x, y)
    assert len(word) == length
    f, difference = plat(word)
    assert (min(f), max(f)) == extrema and len(f) == max(f)-min(f)+1
    assert sum(map(abs, f.values())) == mass
    assert fold(f, k) == ONE
    positive = moments(f, 1, 9)
    negative = moments(f, -1, 2)
    assert positive == (1,) + (0,)*8 + (ninth,)
    assert negative == (1, 0, 0)
    assert at_i(f) == (1, 0) and at_i(f, True) == deriv_i
    check_radius(4 * max(map(abs, f)))
    middle_disk(f, k, x, y)
    assert short_lifts(f) == survivors
    assert prefix_checks(f) == small
    result = norm_test(f, difference, prime, b)
    assert result == expected_norm
    radius, disc, first, second = result
    print(f"(k,x,y) = {(k,x,y)}   letters = {length}   components = 1   writhe = 2")
    print(f"  degrees = {extrema}   span = {max(f)-min(f)}   mass = {mass}")
    print(f"  A-radius = {4*max(map(abs, f))}   f mod (t^{k}-1) = 1")
    print(f"  moments at 1 = {positive}   at -1 = {negative}")
    print(f"  (f,Df) at i as (real,imag) = {(at_i(f), deriv_i)}")
    print(f"  middle disk recurrence checked, f_1 != 1 and f_{k} = 1")
    print(f"  short lifts, all equal to 1, at N = {survivors}")
    print(f"  {len(f)-1} proper nonempty prefixes excluded, small (Re,Im,m) = {small}")
    print(f"  direct turnback agrees with auxiliary crossing, P degrees = {(-radius,radius)}")
    print(f"  mod {prime}, t^2-{b}t+1   nonsquare discriminant = {disc}")
    print(f"  t^{radius} (P,DP) remainders as (constant,linear) = {first}, {second}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable all checks.")
    verify(10, 2, 2, length=322, extrema=(-49, 79), mass=2419941287,
           ninth=19595520000, deriv_i=(0, -128), survivors=(3, 6, 15, 30),
           small=((0, -1, 1),), prime=13, b=7,
           expected_norm=(130, 6, (0, 0), (3, 10)))
    verify(20, -4, 4, length=610, extrema=(-99, 163), mass=1482595470802655,
           ninth=2508226560000, deriv_i=(0, 0), survivors=(3, 6, 12, 15, 30, 60),
           small=((0, 1, 1), (1, 1, 0)), prime=41, b=31,
           expected_norm=(263, 14, (0, 0), (32, 9)))
    print("All checks passed.")
