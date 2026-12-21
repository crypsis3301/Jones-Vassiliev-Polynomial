#!/usr/bin/env python3
"""Exact checks for Minimality and the monomial cut criterion.

Python 3.10+, standard library. Run with assertions enabled.
Laurent polynomials are dictionaries from exponents to integer coefficients.
The two computations use t and the Kauffman bracket variable v, respectively.
"""
from collections import defaultdict
from math import comb


def add(*terms):
    result = defaultdict(int)
    for poly in terms:
        for k, a in poly.items():
            result[k] += a
    return {k: a for k, a in result.items() if a}


def shift(poly, n, factor=1):
    return {k+n: a*factor for k, a in poly.items()}


def multiply(p, q):
    return add(*(shift(p, i, b) for i, b in q.items()))


def divide(p, q):
    """Divide exactly, proceeding from the lowest degree upwards."""
    assert q[0] == 1 and min(q) == 0
    lo, hi = min(p), max(p)-max(q)
    quotient, remainder = {}, p.copy()
    for k in range(lo, hi+1):
        a = remainder.get(k, 0)
        if a:
            quotient[k] = a
            for i, b in q.items():
                remainder[k+i] = remainder.get(k+i, 0)-a*b
    assert not any(remainder.values())
    assert multiply(quotient, q) == p
    return quotient


def leading(poly, center):
    """First nonzero Taylor coefficient, after clearing negative powers."""
    assert center in (1, -1) and poly
    lo = min(poly)
    for n in range(max(poly)-lo+1):
        # [u^n] of (center+u)^(-lo) poly(center+u), times center^lo.
        total = sum(a*comb(k-lo, n)*center**((k-n) % 2) for k, a in poly.items())
        if total:
            return n, total
    raise AssertionError("Nonzero Laurent polynomial required")


def inverse(word):
    return tuple(-i for i in reversed(word))


def difference(word):
    """V-1 from the measurement pair S times (p_A,p_B)."""
    S = {-1: 1, 0: 1, 1: 1}
    x, y = {0: -1}, S
    for i in reversed(word):
        h = 1 if i > 0 else -1
        if abs(i) == 2:
            x, y = y, x
        x, y = shift(x, 2*h), add(shift(y, -h), x, shift(x, h, -1))
        if abs(i) == 2:
            x, y = y, x
    # t (1-t^3)^2 (y-S) / ((1+t)^2 (1+t+t^2)).
    numerator = multiply(add(y, shift(S, 0, -1)), {1: 1, 4: -2, 7: 1})
    denominator = {0: 1, 1: 3, 2: 4, 3: 3, 4: 1}
    return divide(numerator, denominator)


def bracket(word, switch_a, switch_b):
    """Independent six-point bracket closure, using the braids of draft 08.

    Strand 0 is the exterior return. Each state pairs the current endpoints.
    Generators in the expanded braid occur in traversal (time) order.
    """
    X = (2, 1, 3, 2)
    B = (4, 3, 3, 4)
    A = inverse(X)+B+X
    braids = {1: A, 2: B, -1: inverse(A), -2: inverse(B)}
    state = {(1, 0, 3, 2, 5, 4): {0: 1}}

    def operation(i, cap=False):
        nonlocal state
        out = {}
        s, k = (1 if i > 0 else -1), abs(i)
        for pair, p in state.items():
            a, b = pair[k:k+2]
            loops = a == k+1
            joined = list(pair)
            if not loops:
                joined[a], joined[b] = b, a
                joined[k:k+2] = k+1, k
            if cap:
                joined = [h-2*(h > k+1) for h in joined[:k]+joined[k+2:]]
                term = p
            else:
                out[pair] = add(out.get(pair, {}), shift(p, s))
                term = shift(p, -s)
            if loops:
                term = add(shift(term, 2, -1), shift(term, -2, -1))
            key = tuple(joined)
            out[key] = add(out.get(key, {}), term)
        state = out

    for letter in reversed(word):
        for i in braids[letter]:
            operation(i)
    for k, active in [(3, switch_b), (1, switch_a)]:
        if active:
            operation(-k-1)
            operation(-k-1)
        operation(k, cap=True)
    writhe = 2*(switch_a+switch_b)
    result = state[(1, 0)]
    assert all((3*writhe-k) % 4 == 0 for k in result)
    return {(3*writhe-k)//4: a for k, a in result.items()}


def check_words():
    word = (2, 2)
    for j in range(2, 10):
        word = (1, 1)+word+(-1, -1)+inverse(word)
        assert all(word.count(k) == word.count(-k) for k in (1, 2))
        if j % 2 == 0:
            continue
        d = difference(word)
        if j == 3:
            delta = d
        plus, minus = leading(d, 1), leading(d, -1)
        assert plus == (j+2, 4*6**j//9)
        assert minus == (j, 16*(-6)**j)
        if j in (3, 5):
            for a in (0, 1):
                for b in (0, 1):
                    assert bracket(word, a, b) == add({0: 1}, d if a*b else {})
        print(f"j={j}  letters={len(word)}  at +1 {plus}  at -1 {minus}")
    print("All eight bracket closures agree for j=3,5.")
    return delta


def verify_transform(m, I, K, delta):
    """Direct subset transform vs block product, all positive signs.

    Use numerator (1-t^3)^|C| P_C throughout. Each step replaces the
    entry containing i by (1+t) times itself minus (t+t^3) times its
    partner without i. No power series or point evaluations are used.
    """
    unit, one_plus, top = {0: 1}, {0: 1, 1: 1}, {0: 1, 3: -1}
    v = add(unit, delta)
    blocks = [frozenset((2*i, 2*i+1)) for i in range(m)]
    active = [pair-I for pair in blocks]
    subsets = [frozenset()]
    for i in sorted(K):
        subsets += [T | {i} for T in subsets]
    vpow = [unit]
    for _ in blocks:
        vpow.append(multiply(vpow[-1], v))
    data = {T: vpow[sum(E <= T for E in active)] for T in subsets}
    for i in sorted(K):
        for C in subsets:
            if i in C:
                prev = data[C-{i}]
                data[C] = add(multiply(data[C], one_plus),
                              shift(prev, 1, -1), shift(prev, 3, -1))

    def small_power(x, k):
        return (unit, x, multiply(x, x))[k]

    for C in subsets:
        expected = unit
        for pair, E in zip(blocks, active):
            n = len(pair & C)
            factor = small_power(top, n)
            if E <= C:
                factor = add(factor, multiply(delta, small_power(one_plus, n)))
            expected = multiply(expected, factor)
        assert data[C] == expected
        # Clear the known denominator and check the two local orders.
        denominator = unit
        for _ in C:
            denominator = multiply(denominator, top)
        diff = add(data[C], shift(denominator, 0, -1))
        if diff:
            assert leading(diff, 1)[0] >= 3+len(C)
            assert leading(diff, -1)[0] >= 3
    return len(subsets)


def check_cuts(m, delta):
    # Labels 2i and 2i+1 are the switches A_i and B_i (zero-based blocks).
    a, b = 2*m-2, 2*m-1
    inner = list(range(a))
    word = [a]+inner+inner[::-1]+[b, b, a]
    F = set(word)
    assert len(F) == 2*m and all(word.count(i) == 2 for i in F)
    assert word[0] == word[-1] == a
    eligible, factors = [], 0
    for k in range(1, len(word)):
        left, right = set(word[:k]), set(word[k:])
        I, K, J = left-right, left & right, right-left
        if not (I and K and J):
            continue
        assert [i for i in word[:k] if i in K][::-1] == [i for i in word[k:] if i in K]
        eligible.append(len(K))
        if m <= 5:
            factors += verify_transform(m, I, K, delta)
        if any((i ^ 1) in I for i in I):
            continue  # P_empty is a positive power of the nonunit
        assert I == {a-1} and J == {b} and a-2 in K
        assert len(K) == 2*m-2
    assert eligible == list(range(2*m-2, 0, -1))
    return len(eligible), factors


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that assertions are checked.")
    delta = check_words()
    gaps, factors = zip(*(check_cuts(m, delta) for m in range(2, 33)))
    count = sum(gaps)
    print(f"Checked {sum(factors)} normalized factors exactly for j=3 and 2 <= m <= 5.")
    print(f"Checked {count} eligible gaps in the switch words for 2 <= m <= 32.")
