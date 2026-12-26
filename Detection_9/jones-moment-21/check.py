"""Exact finite checks for the marker calculations. Run with Python 3.9+."""
from collections import deque
from math import gcd, lcm


class Field:
    """Prime fields and F8. In F8 the bits encode 1, y, y^2, low to high."""

    def __init__(self, size, y):
        self.size = size
        self.y = y
        self.r = next(n for n in range(1, size) if self.power(y, n) == 1)
        self.u = self.sub(self.sub(self.add(1, 1), y), self.power(y, -1))
        assert self.r >= 7 and self.u not in (0, 1)

    def add(self, *terms):
        if self.size != 8:
            return sum(terms) % self.size
        result = 0
        for x in terms:
            result ^= x
        return result

    def sub(self, x, y):
        return x ^ y if self.size == 8 else (x - y) % self.size

    def mul(self, x, y):
        if self.size != 8:
            return x * y % self.size
        result = 0
        while y:
            if y & 1:
                result ^= x
            y >>= 1
            x <<= 1
            if x & 8:
                x ^= 0b1101  # y^3 + y^2 + 1
        return result

    def power(self, x, n):
        assert x or n >= 0
        result = 1
        for _ in range(n % (self.size - 1) if x else n):
            result = self.mul(result, x)
        return result

    def channels(self, word, start=(1, 0)):
        a, g = start
        for step in word:
            if step in ("R", "Ri"):
                a, g = g, self.mul(self.u, a)
            else:
                g = self.sub(self.mul(self.power(self.y, step), self.add(a, g)), a)
        return a, g


def power(x, n, one, multiply):
    result = one
    while n:
        if n & 1:
            result = multiply(result, x)
        n //= 2
        if n:
            x = multiply(x, x)
    return result


class Bracket:
    """Compute in the basis I,e over k[A]/(A^4 - t^(-1)), even in char 2."""

    zero = (0, 0, 0, 0)
    one = (1, 0, 0, 0)
    identity = (one, zero)

    def __init__(self, field):
        self.k = field
        self.a4 = field.power(field.sub(0, field.y), -1)
        A = (0, 1, 0, 0)
        Ai = (0, 0, 0, field.power(self.a4, -1))
        self.positive, self.negative = (A, Ai), (Ai, A)
        self.d = tuple(field.sub(0, x) for x in self.add(self.mul(A, A), self.mul(Ai, Ai)))
        assert self.mul(self.d, self.d) == (field.u, 0, 0, 0)
        assert self.join(self.positive, self.negative) == self.identity

    def add(self, *terms):
        return tuple(self.k.add(*xs) for xs in zip(*terms))

    def mul(self, a, b):
        c = [0] * 7
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i+j] = self.k.add(c[i+j], self.k.mul(x, y))
        for i in range(4, 7):
            c[i-4] = self.k.add(c[i-4], self.k.mul(self.a4, c[i]))
        return tuple(c[:4])

    def join(self, left, right):
        a, b = left
        c, d = right
        return self.mul(a, c), self.add(self.mul(a, d), self.mul(b, c),
                                         self.mul(self.d, self.mul(b, d)))

    def box(self, word):
        value = self.identity
        for step in word:
            if step in ("R", "Ri"):
                value = value[::-1]
            else:
                crossing = self.positive if step > 0 else self.negative
                value = self.join(value, power(crossing, abs(step), self.identity, self.join))
        return value


# Words are chronological. Integers are right twists, R and Ri opposite turns.
def turns(*indices):
    return tuple(step for j in indices for step in ("R", j))


def lower(s):
    return ("Ri", -s, "R")


def inverse(word):
    return tuple(-s if isinstance(s, int) else {"R": "Ri", "Ri": "R"}[s]
                 for s in reversed(word))


def slope(word, start=(0, 1)):
    a, b = start
    for s in word:
        if s == "R":
            a, b = -b, a
        elif s == "Ri":
            a, b = b, -a
        else:
            a += s * b
    return a, b


def cost(word):
    return sum(abs(s) for s in word if isinstance(s, int))


def row(k, left, right, fractions, endings, costs):
    """Recover the kernel from the two filling relations and test both endings."""
    (a, p), (v, q) = fractions
    for word, pair in zip((left, right), fractions):
        assert slope(word) in (pair, tuple(-x for x in pair))
        assert gcd(*pair) == 1
    assert min(p, q) >= 3 and gcd(p, q) == 1 and p + q < p*q
    x1, x2, f = -a*q, -v*p, p*q  # signed maximal minors
    assert gcd(x1, x2, f) == gcd(x1 + x2, f) == 1
    kernel = (-(x1 + x2), f)
    channels = [k.channels(word) for word in (left, right)]
    assert all(pair != (0, 0) for pair in channels)
    assert any(x == 0 for x, g in channels) and any(k.add(x, g) == 0 for x, g in channels)
    bracket = Bracket(k)
    boxes = [bracket.box(word) for word in (left, right)]
    for (x, g), (alpha, beta) in zip(channels, boxes):
        # Cross-multiply the proposed projective line against (alpha,d*beta).
        assert (alpha, beta) != (bracket.zero, bracket.zero)
        assert bracket.mul((x, 0, 0, 0), bracket.mul(bracket.d, beta)) == \
            bracket.mul((g, 0, 0, 0), alpha)
    assert bracket.join(*boxes) == (bracket.zero, bracket.zero)
    print(f"  slopes {fractions}, channels (alpha,gamma) {channels}, direct bracket zero")
    print(f"  kernel {kernel}, box costs {cost(left)} + {cost(right)}")
    fibers = []
    for word, expected in zip(endings, costs):
        meridian = slope(word, kernel)
        fiber = slope(word, (1, 0))
        total = cost(left + right + word)
        assert meridian in ((0, 1), (0, -1)) and abs(fiber[0]) == f and total == expected
        print(f"  meridian {meridian}, fiber {fiber}, cost {total}")
        fibers.append(fiber)
    (x, y), (z, w) = fibers
    assert x*w != y*z
    return channels, boxes


def small():
    print("F8, y^3 + y^2 + 1 = 0, t = y, coefficients encoded by bits")
    k = Field(8, 2)
    assert k.u == 4
    channels, boxes = row(k, (3, "R"), (-2,) + turns(1, -1, 0),
                          ((-1, 3), (3, 5)), [turns(3, -1, 3), turns(3, -1, 2, -1)], (14, 14))
    assert channels == [(4, 4), (0, 1)]
    A = k.power(k.y, 5)
    assert k.power(A, -4) == k.y
    values = [tuple(k.add(*(k.mul(x, k.power(A, i)) for i, x in enumerate(c)))
                    for c in box) for box in boxes]
    assert values == [(4, 2), (0, 1)]
    print(f"  at A=y^5, direct coefficients (I,e) {values}")

    print("F11, t = -2")
    prefix = turns(-2, 1, -2, 1)
    channels, _ = row(Field(11, 2), (3,) + turns(-2, 1, 0), (-3, "R"),
                      ((-7, 10), (1, 3)), [prefix + turns(-2), prefix + turns(-1, 1)], (17, 17))
    assert channels == [(0, 2), (6, 5)]


def steer(k, D):
    """Search the projective coefficient line and the full slope matrix mod r."""
    moves = [(D,), (-D,), lower(D), lower(-D)]
    start = (1, 0, 0, 1)
    seen = set()
    queue = deque([((), (1, 0), start)])
    while queue:
        word, (a, g), matrix = queue.popleft()
        if matrix == start and k.add(a, g) == 0:
            return word
        line = k.mul(g, k.power(a, -1)) if a else None
        if (line, matrix) in seen:
            continue
        seen.add((line, matrix))
        for move in moves:
            cols = slope(move, matrix[:2]) + slope(move, matrix[2:])
            queue.append((word + move, k.channels(move, (a, g)), tuple(x % k.r for x in cols)))
    raise AssertionError("no steering word")


def general(k, D):
    g = steer(k, D)
    print(f"F{k.size}, y = {k.y}, r = {k.r}, D = {D}, chronological word {g}")
    if slope(g)[0] == 0:
        g += (D*k.r,)
    v, q = slope(g)
    if q < 3:
        step = D*k.r*abs(v)
        g += lower(D*k.r*((3-q+step-1)//step)*(1 if v > 0 else -1))
    b, c = slope(g, (1, 0))
    v, q = slope(g)
    M = lcm(k.r, D)
    assert b*q-v*c == 1 and q >= 3 and v
    assert (b % M, c % M, v % M, q % M) == (1, 0, 0, 1)
    j = abs(c) + 11
    j += (-1-j) % M
    p = 1 + j*q*q - c*q
    assert p >= 10 and p % M == 0
    print(f"  adjusted g (rows) {((b, v), (c, q))}, j = {j}, P = {p}")
    a = slope(inverse(g), (p*v-q, p*q))
    assert a == (-q*q, p+c*q) and slope(lower(j), a) == (-q*q, 1)
    assert slope(lower(-1) + (1,), (1, 0)) == (0, -1)
    correction = inverse(g) + lower(j) + (q*q,)
    base_cost = p + 2*cost(g) + j + q*q
    row(k, (p, "R"), g, ((-1, p), (v, q)), [correction, correction + lower(D)],
        (base_cost, base_cost + D))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the checks are enabled.")
    small()
    general(Field(13, 2), 2)
    general(Field(8, 2), 2)
    print("All finite arithmetic checks passed.")
