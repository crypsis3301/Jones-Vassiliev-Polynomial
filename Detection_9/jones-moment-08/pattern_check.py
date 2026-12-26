"""Exact spin-tensor checks for fresh-wrap.md, independent of fresh.py.

Run with Python 3.8+ and assertions enabled. All Laurent powers are in A.
A vector is a dict mapping (binary word, degree) to integer coefficient.
"""

from collections import defaultdict


def inverse(word):
    return tuple(-j for j in word[::-1])


# Transcribed as generator powers from Bigelow (1999), p. 403.
X = (-3, 2) + (1,) * 2 + (2,) + (4,) * 3 + (3, 2)
Y = (-4, 3, 2) + (-1,) * 2 + (2, 1, 1, 2, 2, 1) + (4,) * 5
T = (4, 3, 2, 1) + (1, 2, 3, 4)
B = X + inverse(Y) + T + Y + inverse(X)


def oriented_check():
    # A signed endpoint is positive on top and negative on the bottom.
    strands = [1, 2, 3, 4, 5]
    crossings = []
    for j in B:
        i = abs(j) - 1
        a, b = strands[i:i+2]
        crossings.append((a, b, 1 if j > 0 else -1))
        strands[i:i+2] = b, a
    assert strands == [1, 2, 3, 4, 5]
    outside = {}
    for a, b in ((4, 5), (-1, -2), (-3, 1), (-4, 2), (-5, 3)):
        outside[a], outside[b] = b, a
    visits, winding, start = [], 0, 1
    while start not in visits:
        visits.append(start)
        end = -start   # purity
        start = outside[end]
        winding += (start > 0) - (end > 0)
    assert start == 1 and visits == [1, -2, -4, 5, 3] and winding == 1
    writhe = sum(s if (a in visits) == (b in visits) else -s
                 for a, b, s in crossings)
    exponent = sum(s for a, b, s in crossings)
    assert (len(B), writhe, exponent) == (60, -4, 8)
    print("visits, winding, writhe, exponent", visits, winding, writhe, exponent)
    return writhe, exponent


# Local rules give a new binary word, A-degree shift, and integer sign.
def cup(_):
    return (("01", -2, -1), ("10", 0, 1))


def cap(pair):
    if pair == "01":
        return (("", 0, 1),)
    if pair == "10":
        return (("", 2, -1),)
    return ()


def crossing(pair, s):
    # Full R^(+/-1), without removing an overall monomial.
    if pair[0] == pair[1]:
        return ((pair, s, 1),)
    terms = ((pair[::-1], -s, 1),)
    if (pair == "01") == (s == 1):
        terms += ((pair, s, 1), (pair, -3*s, -1))
    return terms


def apply(v, i, rule, *args):
    width = 0 if rule is cup else 2
    out = defaultdict(int)
    for (bits, k), c in v.items():
        assert 0 <= i <= len(bits) - width
        for new, e, sign in rule(bits[i:i+width], *args):
            out[bits[:i] + new + bits[i+width:], k+e] += sign*c
    return {key: c for key, c in out.items() if c}


def insert_pattern(v, r):
    for j in range(r):
        v = apply(v, 3*r+j, cup)
    return v


def braid(v, r):
    for j in B:
        # Move the r left strands across the right block, rightmost first.
        for a in reversed(range(r)):
            for b in range(r):
                i = (abs(j)-1)*r + a + b
                v = apply(v, i, crossing, 1 if j > 0 else -1)
    return v


def close_pattern(v, r):
    for j in reversed(range(r)):
        v = apply(v, j, cap)
    return v


def verify_top(exponent):
    state = insert_pattern({("000", 0): 1}, 1)
    image = braid(state, 1)
    assert image == {(b, k+exponent-4): c for (b, k), c in state.items()}
    assert not close_pattern(image, 1)
    cable = insert_pattern({("000000", 0): 1}, 2)
    cable = close_pattern(braid(cable, 2), 2)
    assert cable and all(b == "000000" for b, k in cable)
    raw = {k: c for (b, k), c in cable.items()}
    assert set(raw) == set(range(-152, 121, 4))
    assert raw[-152] == raw[120] == -1
    m = 1000003
    value = sum(c*pow(2, k-4*exponent, m) for k, c in raw.items()) % m
    assert value == 861674
    print("raw [z^6] extreme terms", [(k, raw[k]) for k in (min(raw), max(raw))])
    print("raw [z^6] support size, value after A^-32 at 2 mod 1000003", len(raw), value)


def verify_closure(writhe):
    # Close to the right using nested cups and caps. There are three
    # spectator strands throughout the five-strand braid computation.
    v = {("", 0): 1}
    for i in range(3):
        v = apply(v, i, cup)
    v = close_pattern(braid(insert_pattern(v, 1), 1), 1)
    for i in reversed(range(3)):
        v = apply(v, i, cap)
    assert all(b == "" for b, k in v)
    corrected = {k-3*writhe: (-1)**abs(writhe)*c for (b, k), c in v.items()}
    # Divide by d = -A^2-A^-2 by cancelling successive leading terms.
    W = {}
    while corrected:
        e = max(corrected) - 2
        assert e % 4 == 0 and e >= -52
        c = -corrected.pop(e+2)
        W[-e//4] = c
        corrected[e-2] = corrected.get(e-2, 0) + c
        if not corrected[e-2]:
            del corrected[e-2]
    expected = [1, -6, 22, -61, 138, -269, 463, -715, 1001, -1277, 1485,
                -1564, 1468, -1180, 721, -150, -448, 983, -1376, 1583,
                -1597, 1449, -1194, 895, -608, 370, -197, 88, -29, 4,
                3, -3, 1]
    assert W == dict(enumerate(expected, -19))
    assert sum(W.values()) == 1 and sum(k*c for k, c in W.items()) == 0
    assert sum((-1)**(k % 2)*c for k, c in W.items()) == 293
    m = 1000003
    assert sum(pow(2, -4*k-20, m)*c for k, c in W.items()) % m == 939087
    print("W from t^-19 through t^13", [W[k] for k in sorted(W)])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled")
    w, e = oriented_check()
    verify_top(e)
    verify_closure(w)
