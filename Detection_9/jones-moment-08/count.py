"""Finite checks for count.md. No imports from the archived programs."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, lcm
from functools import lru_cache


def primes_below(n):
    for a in range(2, n):
        if all(a % b for b in range(2, isqrt(a)+1)):
            yield a


@lru_cache(None)
def marker_parameters(M):
    # Small examples only. Search for a suitable prime divisor.
    q, m = next((q, m) for q in primes_below(200000) if q % M == 1
                for m in primes_below(5000)
                if m % q != 1 and (3 * pow(2, q - 1, m) - 1) % m == 0)
    order = next(k for k in range(1, m) if pow(2, k, m) == 1)
    d = lcm(M, order)
    L = (-(q + 1) * pow(q*q, -1, d)) % d
    while L < 2:
        L += d
    s = q * L + 1
    p = q * s + 1
    assert p % d == (L + 2) % M == 0 and p % 2 == 0
    assert all(gcd(a, b) == 1 for a, b in combinations([p, q, s], 2))
    assert -Fraction(1, p) + Fraction(1, q) - Fraction(L, s) == Fraction(1, p*q*s)
    return q, m, L, p, s


class Kauffman:
    """Horizontal bracket algebra over (Z/b)[A]/(A^4-c)."""
    def __init__(self, b, c):
        self.b, self.c = b, c
        self.zero = (0, 0, 0, 0)
        self.one = (1, 0, 0, 0)
        self.I = (self.one, self.zero)
        self.e = (self.zero, self.one)
        self.O = (self.zero, self.zero)
        self.delta = tuple(-x % b for x in self.plus(self.power(2), self.power(-2)))
        self.pos = (self.power(1), self.power(-1))
        self.neg = self.pos[::-1]
        assert self.row(self.pos, self.neg) == self.I

    def power(self, k):
        u, r = divmod(k, 4)
        return tuple(pow(self.c, u, self.b) if i == r else 0 for i in range(4))

    def plus(self, *terms):
        return tuple(sum(col) % self.b for col in zip(*terms))

    def times(self, x, y):
        v = [0] * 4
        for i, a in enumerate(x):
            for j, b in enumerate(y):
                v[(i+j) % 4] += a*b*(1 if i+j < 4 else self.c)
        return tuple(a % self.b for a in v)

    def row(self, u, v):
        a, b = u
        c, d = v
        return self.times(a, c), self.plus(self.times(b, c), self.times(a, d),
                                           self.times(self.delta, self.times(b, d)))

    def twist(self, n):
        z, x, k = self.I, self.pos if n >= 0 else self.neg, abs(n)
        while k:
            if k % 2:
                z = self.row(z, x)
            x = self.row(x, x)
            k //= 2
        return z

    def relative(self, q, L, p, sign=1):
        a = self.twist(sign*p)[::-1]
        b = self.twist(-sign*q)[::-1]
        c = self.row(self.twist(sign*q), self.twist(-sign*L)[::-1])[::-1]
        return a, b, c

    def T(self, q, L, p, sign=1):
        a, b, c = self.relative(q, L, p, sign)
        return self.row(self.row(a, b), c)

    def check_zero(self, q, L, p):
        a, b, _ = self.relative(q, L, p)
        assert a[0] == self.zero and a != self.O and b != self.O
        assert self.row(a, b) == self.O and self.T(q, L, p) == self.O

    def check_identity(self, q, L, p):
        R, mirror = [self.T(q, L, p, sign)[::-1] for sign in [1, -1]]
        assert R[1] == mirror[1] == self.zero
        assert self.row(R, mirror) == self.I
        for sign in [1, -1]:
            # Swap the positive child with either negative one by moving
            # one integer twist. The bracket is unchanged before simplifying.
            a, b, c = self.relative(q, L, p, sign)
            b2 = self.row(b, self.twist(-sign))
            for a2, c2 in ((self.row(a, self.twist(sign)), c),
                           (a, self.row(c, self.twist(sign)))):
                assert self.row(self.row(a2, b2), c2) == self.T(q, L, p, sign)


def fox_test(q, L, p, s):
    # Directly solve the three-child row over small primes, including the
    # cases of denominators equal to zero in the field.
    for m in primes_below(24):
        triples = [(u, v, w) for u, v, w in product(range(m), repeat=3)
                   if (p*u - q*v) % m == (q*v - s*w) % m == 0]
        assert len(triples) == m
        for u, v, w in triples:
            k = (-u + v - L*w) % m
            assert (u, v, w) == (q*s*k % m, p*s*k % m, p*q*k % m)


def sublists():
    cases = 0
    for n in range(1, 6):
        for gain in product(range(3), repeat=n):
            order = sorted(range(n), key=lambda i: (-gain[i], i))
            for k in range(n+1):
                negatives = set(order[:k])
                for mask in range(2**n):
                    remain = [i for i in range(n) if mask >> i & 1]
                    retain = negatives.intersection(remain)
                    ranked = sorted(remain, key=lambda i: (-gain[i], i))
                    assert set(ranked[:len(retain)]) == retain
                    cases += 1
    print("canonical sign restrictions", cases)


def bipyramid():
    from collections import Counter
    opposite = {}
    def connect(centre, a, b):
        opposite[a, centre] = b
        opposite[b, centre] = a
    for i in range(5):
        for z in "ud":
            connect((z,i), (z,(i-1)%5), ("b",i))
            connect((z,i), (z,(i+1)%5), ("b",(i-1)%5))
        connect(("b",i), ("u",i), ("d",(i+1)%5))
        connect(("b",i), ("u",(i+1)%5), ("d",i))
    tour = [("u",0),("u",1)]
    for _ in range(30):
        tour.append(opposite[tour[-2], tour[-1]])
    assert tour[:2] == tour[-2:]
    tour = tour[:-2]
    assert tour == [(z, (i+j)%5) for i in (0,4,3,2,1)
                    for z,j in zip("uubddb", (0,1,1,2,3,3))]
    assert len(Counter(tour)) == 15 and set(Counter(tour).values()) == {2}
    assert tour[7] == ("u",0) and len(set(tour[1:7])) == 6
    assert len(set(tour[1:7]).intersection(tour[8:])) == 6
    print("bipyramid tour, visits", len(tour))


def main():
    if not __debug__:
        raise RuntimeError("checks require assertions")
    for M in (2, 4, 6, 8, 10, 12, 16, 20, 24, 28, 30, 36, 40, 42):
        q, m, L, p, s = marker_parameters(M)
        Kauffman(m, pow(-2, -1, m)).check_zero(q, L, p)
        fox_test(q, L, p, s)
        print("period & q,m,L,p,s", M, (q, m, L, p, s))
    cnt = 0
    for b in range(2, 17):
        for c in range(1, b):
            if gcd(c, b) > 1:
                continue
            alg = Kauffman(b, c)
            X, j = alg.pos, 1
            while X != alg.I:
                X = alg.row(X, alg.pos)
                j += 1
            M = lcm(2, j, *(m-1 for m in primes_below(b+1) if b % m == 0))
            assert alg.twist(M) == alg.I
            q, m, L, p, s = marker_parameters(M)
            alg.check_identity(q, L, p)
            Kauffman(m, pow(-2, -1, m)).check_zero(q, L, p)
            cnt += 1
    print("old finite rings checked", cnt)
    sublists()
    bipyramid()


if __name__ == "__main__":
    main()
