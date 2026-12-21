#!/usr/bin/env python3
"""Exact tests of three formal width-one tuples. Python 3.10+, no dependencies.

The listed braids realize the individual knot polynomials. A shared
positive crossing realizing both entries of a pair is NOT asserted.
"""
from collections import Counter

ONE = {0: 1}


def add(*terms):
    result = Counter()
    for term in terms:
        result.update(term)
    return {k: x for k, x in result.items() if x}


def shift(f, n, sign=1):
    return {k+n: sign*a for k, a in f.items()}


def mul(f, g):
    return add(*(shift(f, k, x) for k, x in g.items()))


def sub(f, g):
    return add(f, shift(g, 0, -1))


def exact_div(numerator, denominator):
    """Laurent division with top coefficient +/-1 in the denominator."""
    out = {}
    k = max(denominator)
    assert abs(denominator[k]) == 1
    while numerator:
        i = max(numerator)-k
        assert i >= min(numerator)-min(denominator)
        x = numerator[i+k]*denominator[k]
        out[i] = x
        numerator = sub(numerator, shift(denominator, i, x))
    return out


def value(f, z):
    assert z in (-1, 1)
    return sum(a * z**(k % 2) for k, a in f.items())


def u2(f):
    return sum(a * (k*(k-1)//2) for k, a in f.items())


def jones(word):
    """Closed three-braid via the trace formula of Birman."""
    a, b, c, d = ONE, {}, {}, ONE
    perm, w = [0, 1, 2], 0
    for letter in word:
        i = 'xy'.index(letter.lower())
        perm[i], perm[i+1] = perm[i+1], perm[i]
        w += 1 if letter.islower() else -1
        if letter == 'x':
            a, b = shift(a, 1, -1), add(a, b)
            c, d = shift(c, 1, -1), add(c, d)
        elif letter == 'X':
            a, b = shift(a, -1, -1), add(shift(a, -1), b)
            c, d = shift(c, -1, -1), add(shift(c, -1), d)
        elif letter == 'y':
            a, b = add(a, shift(b, 1)), shift(b, 1, -1)
            c, d = add(c, shift(d, 1)), shift(d, 1, -1)
        elif letter == 'Y':
            a, b = add(a, b), shift(b, -1, -1)
            c, d = add(c, d), shift(d, -1, -1)
    assert all(i != k for i, k in enumerate(perm)) and w % 2 == 0
    return shift(add(a, d, {-1: 1, 1: 1}), w//2)


def possible_half_writhes(f):
    # R=f-t^m(t+t^-1) must be symmetric about 2m. Outside this
    # window the center already lies strictly outside the support.
    bound = max(2, max(abs(k) for k in f)+1)
    out = set()
    for m in range(-bound, bound+1):
        r = sub(f, {m+1: 1, m-1: 1})
        if r == {4*m-k: a for k, a in r.items()}:
            out.add(m)
    return out


def check_tuple(wf, wg, wh, winding, m, dets):
    f, g, h = map(jones, (wf, wg, wh))
    assert jones(wf.replace('Y', 'y', 1)) == ONE
    # a=an/d, b=bn/d.  F=1 is the first switched response.
    d, an, bn = {0: 1, 1: 1}, {1: 1, 3: 1}, {0: 1, 3: -1}
    assert add(an, bn) == d
    A = exact_div(sub(d, mul(an, f)), bn)
    B = exact_div(sub(mul(d, h), mul(an, g)), bn)
    k = exact_div(add(an, shift(bn, 2*winding)), d)
    assert add(mul(an, mul(f, g)), shift(mul(bn, mul(A, B)), -2*winding)) == d
    assert all(value(p, 1) == 1 for p in (f, g, A, B, h, k))
    assert value(A, -1) == value(f, -1) and value(B, -1) == value(g, -1)
    assert tuple(value(p, -1) for p in (f, g, h)) == dets
    assert f != ONE and g != ONE
    assert u2(k) == u2(h) == -3*winding
    assert possible_half_writhes(g) == possible_half_writhes(h) == {m}
    print(wf, wg, wh, 'winding', winding, 'dets', dets, 'm', m)
    if not winding:
        assert A == {-1: -1, 0: 2, 1: -1, 2: 1}
        assert B == {0: 1, 1: -1, 2: 2, 3: -3, 4: 4, 5: -4, 6: 3, 7: -2, 8: 1}
        assert (u2(f), u2(g), u2(h)) == (3, 3, 0)
    return g, h


def linking_obstruction():
    # For the actual alternating diagram x^5 Y x Y, the reduced
    # checkerboard matrix (up to sign) is [[7,-2],[-2,3]].
    d = 7*3 - 2*2
    assert d == 17
    squares = {x*x % d for x in range(1, d)}
    required = {s*2*pow(21, -1, d) % d for s in (-1, 1)}
    actual = {s*a % d for s in (-1, 1) for a in (3, 7)}
    assert required <= squares and not (actual & squares)
    print('Required linking residues', sorted(required),
          'are squares modulo 17. Actual residues', sorted(actual), 'are nonsquares.')


# Six-point bracket routines adapted from companion 08.
from itertools import product
TOP = (1, 0, 3, 2, 5, 4)
X = (2, 1, 3, 2)
B = (4, 3, 3, 4)


def power(w, n):
    return w*n if n >= 0 else tuple(-i for i in w[::-1])*(-n)


A = power(X, -1)+B+X
C = (4, 3, 2, 1, 1, 2, 3, 4)


def join(pair, i):
    """Cap adjacent sites. Return new external matching and loop count."""
    j = list(pair)
    a, b = j[i:i+2]
    if a == i+1:
        return pair, 1
    j[a], j[b] = b, a
    j[i], j[i+1] = i+1, i
    return tuple(j), 0


def post_add(state, pair, poly, k, factor=1):
    dst = state.setdefault(pair, Counter())
    for deg, coeff in poly.items():
        if coeff:
            dst[deg+k] += factor*coeff


def cross(state, letter):
    i, s = abs(letter), 1 if letter > 0 else -1
    out = {}
    for pair, poly in state.items():
        q, loop = join(pair, i)
        if loop:
            post_add(out, pair, poly, -3*s, -1)
        else:
            post_add(out, pair, poly, s)
            post_add(out, q, poly, -s)
    return out


def cap(state, i):
    out = {}
    for pair, poly in state.items():
        q, loop = join(pair, i)
        q = tuple(a-2*(a > i+1) for a in q[:i]+q[i+2:])
        if loop:
            post_add(out, q, poly, 2, -1)
            post_add(out, q, poly, -2, -1)
        else:
            post_add(out, q, poly, 0)
    return out


def raw(w):
    state = {TOP: {0: 1}}
    for i in w:
        state = cross(state, i)
    return state


def post_jones(word, a, b, e, s, r):
    # Word in algebraic order with letters +/-1 (A), +/-2 (B).
    braid = ()
    for i in word[::-1]:
        braid += power(A if abs(i) == 1 else B, 1 if i > 0 else -1)
    braid += power((1, 1), a)+power((3, 3), b)+power(X, -e)
    first, second = (s, r) if e else (r, s)
    state = cap(raw(braid+power((4, 4), -first)), 3)
    for i in power((2, 2), -second):
        state = cross(state, i)
    result = cap(state, 1)[(1, 0)]
    wr = 2*(s+r-a-b)
    assert all((d-3*wr) % 4 == 0 for d, x in result.items() if x)
    return {(3*wr-d)//4: x for d, x in result.items() if x}


def check_turns():
    """Independent six-point diagrams, both visit orders and all terminal signs."""
    count = 0
    for w, e, s, r in product([(), (1,), (-1, 2), (1, 2, -1, -2)],
                               (0, 1), (-1, 1), (-1, 1)):
        V = [post_jones(w, 0, 0, e, s*(a & 1), r*(a >> 1)) for a in range(4)]
        assert V[0] == ONE
        # a_i=(t^s + t^(3s))/(1+t^s), b_i=1-a_i.
        d1, d2 = {0:1,s:1}, {0:1,r:1}
        n1, n2 = {s:1,3*s:1}, {r:1,3*r:1}
        coefficients = [mul(n1,n2), mul(n2,sub(mul(d1,V[1]),n1)),
                        mul(n1,sub(mul(d2,V[2]),n2)),
                        sub(sub(add(mul(mul(d1,d2),V[3]),mul(n1,n2)),
                                mul(mul(d1,n2),V[1])),mul(mul(n1,d2),V[2]))]
        for mask, coeff in enumerate(coefficients):
            k = mask.bit_count()
            assert [value(coeff,1),sum(i*c for i,c in coeff.items())][:k] == [0]*k
            assert [value(coeff,1),sum(i*c for i,c in coeff.items()),u2(coeff)][k] % (2**(3-k)) == 2**(2-k)
        for x, y in product(range(-2,3), repeat=2):
            actual = post_jones(w,-x,-y,e,s,r)
            expected = add(*(shift(p,2*(x*(j&1)+y*(j>>1))) for j,p in enumerate(coefficients)))
            assert mul(mul(d1,d2),actual) == expected
            det = value(V[3],-1)-4*s*x*value(V[2],-1)-4*r*y*value(V[1],-1)+16*s*r*x*y
            assert value(actual,-1)==det
            count += 1
    print('Internal turns, coefficient parity and signed determinants:',count,'diagrams')

def check_goeritz():
    for p,q in ((3,3),(5,1)):
        base='x'*p+'Y'+'x'*q+'Y'
        det=(p+2)*(q+2)-4
        assert value(jones(base),-1)==det
        for i,c in enumerate(base):
            new=base[:i]+c.swapcase()+base[i+1:]
            diagonal = p+q if c=='Y' else q+2 if i<p else p+2
            assert value(jones(new),-1)==(-1 if c=='Y' else 1)*(2*diagonal-det)
    for a,d in ((5,7),(3,17)):
        assert (2*pow(a,-1,d))%d not in {z*z%d for z in range(d)}
    print("Both signed Goeritz obstructions and 16 single flips verified.")


def main():
    check_turns()
    check_goeritz()
    pairs = [
        check_tuple('xYxY', 'xxxYxxxY', 'xxxxxYxY', 0, 2, (5, 21, 17)),
        check_tuple('xYYY', 'xxxYxYYY', 'xxxxYYxYxYYY', -1, 0, (-3, 25, 133)),
        check_tuple('xYYY', 'xxYxYxYYxY', 'xxxYxYYxYxYxYY', -1, 0, (-3, 97, 517)),
    ]
    linking_obstruction()
    prime = 2147483647
    for pair in pairs:
        print('Residues at t=4 modulo 2^31-1:',
              *(sum(a*pow(4, k, prime) for k, a in f.items()) % prime for f in pair))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Please run without -O.')
    main()
