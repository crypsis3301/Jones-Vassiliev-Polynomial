"""Exact finite checks for ordered-products.tex. Run with Python 3.9+.

These computations test algebra and counting only. They assume the geometric
interpretation of the tangle diagrams, in particular the unknot cap closure.
"""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb, gcd, isqrt


def euclid(u, v):
    total = 0
    while v:
        digit, rest = divmod(u, v)
        total += digit
        u, v = v, rest
    assert u == 1
    return total


def alphabet(limit):
    """Independently enumerate all unsigned letters of cost at most limit."""
    h_max = (limit - 1) // 2
    pairs = Counter()
    counts = Counter()
    # From (1,1), h-1 inverse subtraction steps at most double the maximum
    # at each step. This loose bound suffices for exhaustive small searches.
    for p in range(2, 2**(h_max - 1) + 1):
        for w in range(1, p):
            if gcd(p, w) != 1:
                continue
            h = euclid(w, p)
            if h > h_max:
                continue
            pairs[h] += 1
            for j in range(1, limit - 2*h + 1):
                q = j*p + w
                a = pow(q, -1, p)
                b = (a*q - 1) // p
                assert 0 < a < p and 0 < b < q and a*q - b*p == 1
                assert euclid(a, p) == h and euclid(b, q) == h+j
                counts[2*h+j] += 2
                yield p, q, a, b, 2*h+j
    assert all(pairs[h] == 2**(h-2) for h in range(2, h_max+1))
    # (1-z)(1-2z^2) B(z) = 2z^5, with both signs included.
    for k in range(limit+1):
        assert counts[k] - counts[k-1] - 2*counts[k-2] + 2*counts[k-3] == 2*(k == 5)
    print("Signed letter counts for costs 5 through", limit)
    print(*(counts[k] for k in range(5, limit+1)))


def root():
    lo, hi = Fraction(1, 2), Fraction(2, 3)
    for _ in range(70):
        z = (lo + hi) / 2
        if 2*z**5 < (1-2*z*z)*(1-z):
            lo = z
        else:
            hi = z
    for name, a, b in (("rho", lo, hi), ("1/rho", 1/hi, 1/lo)):
        scale = 10**12
        n = int(a*scale)
        assert n < a*scale < b*scale < n+1
        print(f"{n//scale}.{n%scale:012d} < {name} < {(n+1)//scale}.{(n+1)%scale:012d}")


# Sparse Laurent polynomials with integer coefficients. The variable is A
# unless explicitly converted to t. No division by d is needed anywhere.
ONE = {0: 1}
D = {-2: -1, 2: -1}


def collect(terms):
    result = Counter()
    for e, c in terms:
        result[e] += c
    return {e: c for e, c in result.items() if c}


def add(*polys):
    return collect(term for poly in polys for term in poly.items())


def mul(f, g):
    return collect((i+j, a*b) for i, a in f.items() for j, b in g.items())


def span(f):
    return max(f) - min(f)


def mirror(f):
    return {-i: a for i, a in f.items()}


def in_t(f):
    assert all(i % 4 == 0 for i in f)
    return {-i//4: c for i, c in f.items()}


def slope_check(box, u, v):
    # At A^4=-1, d=0 and A^2 beta / alpha is the fraction. Test both
    # coordinates up to a common unit even for a zero numerator.
    def reduce(f):
        return collect((i % 4, -a if i//4 % 2 else a) for i, a in f.items())

    alpha, beta, _ = box
    den, num = reduce(alpha), reduce(mul({2: 1}, beta))
    assert len(den) == 1 and abs(next(iter(den.values()))) == v
    assert mul({0: v}, num) == mul({0: u}, den)


# Each box records both bracket coefficients and its actual arc pairing.
# I = straight, X = swapped, e = vertical. Two adjoining e's make a circle.
IDENTITY = (ONE, {}, "I")


def join(left, right):
    a, b, r = left
    c, f, s = right
    assert (r, s) != ("e", "e")
    pairing = "e" if "e" in (r, s) else ("I" if r == s else "X")
    return mul(a, c), add(mul(a, f), mul(b, c), mul(D, mul(b, f))), pairing


def turn(box):
    a, b, r = box
    return b, a, {"I": "e", "e": "I", "X": "X"}[r]


def integer(n):
    box = IDENTITY
    s = 1 if n > 0 else -1
    for _ in range(abs(n)):
        box = join(box, ({s: 1}, {-s: 1}, "X"))
    return box


def rational(u, v):
    s = 1 if u > 0 else -1
    n, r = divmod(abs(u), v)
    box = integer(s*n)
    if r:
        box = join(box, turn(rational(-s*v, r)))
    slope_check(box, u, v)
    return box


def cap(box):
    a, b, _ = box
    return add(a, mul(D, b))


def letter(p, q, a, b, cost, s):
    row = join(rational(s*a, p), rational(-s*b, q))
    f, x1, x2 = p*q, -s*a*q, s*b*p
    assert gcd(f, x1, x2) == 1 and x1+x2 == -s
    assert p*x1 == -s*a*f and q*x2 == s*b*f
    slope_check(row, s, p*q)
    box = turn(row)
    slope_check(box, -s*p*q, 1)
    assert box[2] == ("X" if p*q % 2 else "I")
    assert span(box[0]) == 4*(cost-1)
    # A cap on the unknot has bracket (-A^3)^w.
    (e, c), = cap(box).items()
    assert e % 3 == 0 and c == (-1 if (e//3) % 2 else 1)
    return box


PERIODS = (2, 4, 12)
SLOTS = {m: turn(integer(m)) for m in PERIODS}


def closure(stack, m):
    slot = SLOTS[m]
    slope_check(slot, -1, m)
    a, b, pairing = join(stack, slot)
    assert pairing == "e"
    # Numerator closure, with writhe -m in the closing slot.
    v = mul({3*m: 1}, add(mul(D, a), b))
    d2 = mul(D, D)
    lhs = mul(d2, add(v, {0: -1}))
    rhs = mul({0: 1, 4*m: -1}, mul(add(d2, {0: -1}), add(stack[0], {0: -1})))
    assert lhs == rhs
    v = in_t(v)
    assert v != ONE and sum(v.values()) == 1
    assert sum(i*c for i, c in v.items()) == 0
    assert sum(-c if i % 2 else c for i, c in v.items()) == 1
    assert collect((i % m, c) for i, c in v.items()) == ONE
    return v


def check_stronger_congruence(value, m):
    # Exact Laurent division retains repeated factors even at 1 and cube roots.
    difference = add(value, {0: -1})
    assert difference
    modulus = mul(mul({m: 1, 0: -1}, {2: 1, 1: -2, 0: 1}),
                  {2: 1, 1: 1, 0: 1})
    low = min(difference)
    remainder = {i-low: c for i, c in difference.items()}
    while remainder and max(remainder) >= max(modulus):
        k = max(remainder)
        sub = mul({k-max(modulus): -remainder[k]}, modulus)
        remainder = add(remainder, sub)
    assert not remainder


def check_word(letters, word):
    stack = IDENTITY
    width = 0
    assert len(word) >= 3
    assert sum(s*p*q for p, q, s in word) == 0
    for key in word:
        box, cost = letters[key]
        stack = join(stack, box)
        width += cost-1
    assert stack[2] == "I"
    slope_check(stack, 0, 1)
    # The cap writhe is the stack writhe. Its monomial cancels on
    # mirror-balanced multisets. In general invert it by reflection.
    unit = cap(stack)
    assert mul(unit, mirror(unit)) == ONE
    a, b, r = stack
    stack = mul(a, mirror(unit)), mul(b, mirror(unit)), r
    assert cap(stack) == ONE
    values = [closure(stack, m) for m in PERIODS]
    if Counter(word) == Counter((p, q, -s) for p, q, s in word):
        assert unit == ONE
        for v, m in zip(values, PERIODS):
            assert span(v) == m + width
            assert min(v) == -m - width//2 and max(v) == width//2
            check_stronger_congruence(v, m)
    return in_t(stack[0]), values


def polynomial_checks():
    letters = {}
    for p, q, a, b, cost in alphabet(17):
        for s in (1, -1):
            letters[p, q, s] = letter(p, q, a, b, cost, s), cost
        pos = letters[p, q, 1][0]
        neg = letters[p, q, -1][0]
        assert neg == (mirror(pos[0]), mirror(pos[1]), pos[2])
        assert cap(join(pos, neg)) == ONE
    swapped = sum(box[2] == "X" for box, cost in letters.values())
    print(f"Checked {len(letters)} signed letters, including {swapped} with swapped strands")
    base = ((2, 3, 1), (2, 3, -1))
    assert letters[base[0]][0][0] == {7: -1, -5: -1, -9: 1}
    print("Closing periods", *PERIODS)
    for p, q, s in letters:
        if s == 1:
            pair = ((p, q, 1), (p, q, -1))
            check_word(letters, base + pair)
            check_word(letters, pair + pair)
    print(f"Checked {len(letters)//2} mirror pairs, each doubled and each also prefixed by the two (2,3) signs")
    # The second word balances 6+15-21 without mirror multiplicities.
    for word in (base + ((3, 5, 1), (3, 5, -1)),
                 ((2, 3, 1), (3, 5, 1), (3, 7, -1))):
        reference = check_word(letters, word)
        orders = list(permutations(word))
        for order in orders:
            assert check_word(letters, order) == reference
        print(f"Identical polynomials for all {len(orders)} orders of {word}")

    factor = {0: 3, 3: 1, -3: 1, 1: -1, -1: -1, 4: -1, -4: -1}
    power = ONE
    for j in range(1, 9):
        power = mul(power, factor)
        if j >= 2:
            alpha, values = check_word(letters, base*j)
            assert alpha == power
            assert all(span(v) == m+8*j for v, m in zip(values, PERIODS))
    print("Checked the explicit alpha power and span m+8j for 2 <= j <= 8")
    print("Mirror-balanced words passed exact span and division of V-1 by (t^m-1)(t-1)^2(t^2+t+1)")
    print("All closures passed the polynomial identity, V != 1, V(1) = V(-1) = 1,")
    print("V'(1) = 0, V = 1 mod (t^m - 1), and the mirror-balanced span where applicable")


def large_example():
    # Equation (11), evaluated in t by exact division for j=10, m=900.
    m, j = 900, 10
    alpha = ONE
    factor = {0: 3, 3: 1, -3: 1, 1: -1, -1: -1, 4: -1, -4: -1}
    for _ in range(j):
        alpha = mul(alpha, factor)
    d2 = {-1: 1, 0: 2, 1: 1}
    delta = add(alpha, {0: -1})
    quotient = {}
    while delta:
        assert span(delta) >= 2
        degree = max(delta)
        term = {degree-1: delta[degree]}
        quotient = add(quotient, term)
        delta = add(delta, mul({0: -1}, mul(term, d2)))
    v = add(ONE, mul({0: 1, -m: -1}, mul(add(d2, {0: -1}), quotient)))
    check_stronger_congruence(v, m)
    types = comb(2*j, j)//2
    assert span(v) == 980 and types == 92378
    assert collect((i % m, c) for i,c in v.items()) == ONE
    print("m = 900, j = 10, cost at most", m+10*j, "span", span(v),
          "type lower bound", types)
    print("Coefficients of the shared polynomial, descending by exponent")
    print(" ".join(f"{i}:{v[i]}" for i in sorted(v, reverse=True)))


def counting_checks():
    # At fixed output budget the binomial weights must exhaust one unit.
    for t in range(41):
        for u in (Fraction(1, 5), Fraction(1, 2), Fraction(5, 7)):
            assert sum(comb(t, k)*u**k*(1-u)**(t-k) for k in range(t+1)) == 1
    # Model systems are subsets of an n-element line modulo reversal.
    # Count orbits by Burnside. An invariant subset comprises whole
    # reflected pairs and possibly the center of an odd-length line.
    for n in range(2, 65):
        d = []
        for k in range(n+1):
            fixed = 0 if k % 2 and n % 2 == 0 else comb(n//2, k//2)
            d.append((comb(n, k) + fixed) // 2)
        M = d[1] + d[2]
        for j in range(1, 1+min(8, M)):
            assert sum(d[1:2*j+1])*comb(j*(2*j+1), j) >= comb(M, j)
        for x in (Fraction(1, 3), Fraction(1, 2), Fraction(1)):
            j = isqrt(int(x*x*M/16))
            assert sum(c*x**k for k, c in enumerate(d)) >= Fraction(16, 3)**j
    print("Binomial charging through t = 40 and subset bounds on lines through n = 64 passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    root()
    polynomial_checks()
    counting_checks()
    large_example()
