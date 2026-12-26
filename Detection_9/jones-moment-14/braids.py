"""Test a proposed Mahler bound from the ordinary coefficient norm.

All decisions are exact. No external packages. A sample counts words and
does not try to identify different presentations of the same knot.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb
from random import Random


def is_knot(r, word):
    perm = list(range(r))
    for a in word:
        i = abs(a)-1
        assert 0 <= i < r-1
        perm[i], perm[i+1] = perm[i+1], perm[i]
    i = perm[0]
    size = 1
    while i:
        size += 1
        i = perm[i]
    return size == r


@lru_cache(None)
def cap(pair, i):
    a, b = pair[i], pair[i+1]
    if a == i+1:
        return None
    p = list(pair)
    p[a], p[b] = b, a
    p[i], p[i+1] = i+1, i
    return tuple(p)


@lru_cache(None)
def loops(pair):
    r = len(pair)//2
    unseen = set(range(2*r))
    components = 0
    while unseen:
        i = min(unseen)
        components += 1
        while i in unseen:
            unseen.remove(i)
            j = pair[i]
            unseen.remove(j)
            i = (j+r) % (2*r)
    return components


def cable(word):
    for a in word:
        s = 1 if a > 0 else -1
        i = 2*abs(a)
        yield from (s*i, s*(i-1), s*(i+1), s*i)


def polynomial(r, word, third=False):
    # x = A^2. Scale each crossing by A^3 and close with x^r.
    # Evaluate at x = 2^bits. For m crossings and r strands the coefficient
    # mass is <= 2^m * 2^(m+r) before removing the vacuum or dimension.
    assert is_knot(r, word)
    if third:
        r *= 2
        word = tuple(cable(word))
    m = len(word)
    bits = 2*m+r+4
    base = 1 << bits
    state = {tuple(range(r, 2*r))+tuple(range(r)): 1}
    for a in word:
        i = abs(a)-1
        p, q = (2*bits, bits) if a > 0 else (bits, 2*bits)
        updated = {}
        for pair, c in state.items():
            target = cap(pair, i)
            if target is None:
                # A closed loop contributes -(x+x^{-1}).
                d = -c if a > 0 else -(c << (3*bits))
                updated[pair] = updated.get(pair, 0) + d
            else:
                updated[pair] = updated.get(pair, 0) + (c << p)
                updated[target] = updated.get(target, 0) + (c << q)
        state = {k: v for k, v in updated.items() if v}
    value = 0
    for pair, c in state.items():
        j = loops(pair) if third else loops(pair)-1
        value += c * (-(base*base+1))**j << ((r-j)*bits)
    if third:
        # e_2 = two parallels minus the empty curve. A framing shift
        # on e_2 is monomial and has no effect after stripping endpoints.
        value -= 1 << ((r+3*m//2)*bits)
    data = []
    while value:
        digit = value % base
        if digit >= base//2:
            digit -= base
        assert abs(digit) <= (1 << (2*m+r))+1
        data.append(digit)
        value = (value-digit) >> bits
    start = next(i for i, a in enumerate(data) if a)
    assert not any(data[start+1::2])
    coeff = data[start::2]
    if third:
        # Divide by q+1+q^{-1} with q=x^2, up to monomial.
        for i in range(len(coeff)-2):
            coeff[i+1] -= coeff[i]
            coeff[i+2] -= coeff[i]
        assert coeff[-2:] == [0, 0]
        coeff = coeff[:-2]
    assert abs(sum(coeff)) == 1
    sign = sum(coeff)
    return tuple(sign*c for c in coeff)


def square_roots(f):
    # Even^2 - q Odd^2. The transformed roots are the old roots squared.
    g = [0]*len(f)
    for j, sign in [(0, 1), (1, -1)]:
        h = f[j::2]
        for a, x in enumerate(h):
            for b, y in enumerate(h):
                g[j+a+b] += sign*x*y
    return tuple(g)


def test(r, w):
    v = polynomial(r, w)
    bound = sum(x*x for x in v)
    j = polynomial(r, w, True)
    for steps in range(13):
        if sum(x*x for x in j) <= bound*bound:
            return steps
        if any(abs(x) > bound*comb(len(j)-1, i) for i, x in enumerate(j)):
            return -1
        if steps < 12:
            j = square_roots(j)
            bound *= bound
    return -2


def words():
    for length in (2, 4, 6, 8):
        for w in product((1, -1, 2, -2), repeat=length):
            if all(a+b for a, b in zip(w, w[1:]+w[:1])) and is_knot(3, w):
                yield 3, w
    rng = Random(14)
    for r, total in [(3, 150), (4, 120)]:
        count = 0
        while count < total:
            w = []
            length = rng.randrange(5, 11)*2+(r-1)%2
            while len(w) < length:
                a = rng.randrange(1, r)*rng.choice((-1, 1))
                if not w or w[-1] != -a:
                    w.append(a)
            if not is_knot(r, w) or w[0] == -w[-1]:
                continue
            count += 1
            yield r, tuple(w)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    for w in [(1,), (1, 2), (1, -2, 3)]:
        for third in (True, False):
            assert polynomial(len(w)+1, w, third) == (1,)
    trefoil = (1, 1, 1)
    for third in (False, True):
        p = polynomial(2, trefoil, third)
        assert p == polynomial(3, trefoil+(-2,), third)
        assert p == polynomial(2, (-1,)*3, third)[::-1]
        assert polynomial(3, (1, -2, 1, -2), third) == polynomial(3, (-1, 2, -1, 2), third)
        print("Trefoil, third color", third, p)
    stats = Counter()
    for r, w in words():
        result = test(r, w)
        if result < 0:
            print("Unresolved" if result == -2 else "Counterexample", r, w, flush=True)
        stats[r, result] += 1
    print("Counts by (strands, number of root squarings)", sorted(stats.items()))
