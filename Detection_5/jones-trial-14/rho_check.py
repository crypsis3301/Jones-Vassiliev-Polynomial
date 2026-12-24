"""Replay the sharp population table and small mixed-rank minima over F_2."""
from collections import Counter
from itertools import product


def sharp_table():
    rows = range(4)
    minus = [Counter() for _ in rows]
    bn = [Counter() for _ in rows]

    def pair(population, source, target, levels, shift):
        for level in levels:
            population[source][level] += 1
            population[target][level + shift] += 1

    u, v = [9, 10], [1]
    a, b, c = [3, 3, 6, 7, 8], [2, 3], [0, 2, 4, 4, 5, 5, 6, 7]
    bn[3][3] += 1
    for edge in [(0, 1, u, 0), (2, 3, v, 0), (0, 2, a, 1),
                 (1, 3, b, 1), (0, 3, c, 2)]:
        pair(bn, *edge)

    minus[0][0] += 1
    p = [d + 1 for d in v] + [d + 2 for d in a]
    q = u + b
    x = [d for bottom in (3, 4) for d in (bottom, bottom + 3)] * 2
    for edge in [(0, 2, p, -1), (1, 3, q, -1), (0, 3, x, 0)]:
        pair(minus, *edge)
    assert minus == bn
    assert [sum(pop.values()) for pop in minus] == [15, 4, 6, 12]
    assert [sum(n * (-1)**(j - d) for d, n in minus[j].items())
            for j in rows] == [1, 0, 0, 0]
    assert 2 * len(x) + 1 == 17
    assert minus[1] == Counter(q) and minus[2] == Counter(d - 1 for d in p)
    assert set(u).isdisjoint(d + 1 for d in v)
    assert len(u) + len(v) == 3
    print("Sharp table passed")


def rank(columns):
    pivots = {}
    for x in columns:
        while x:
            j = x.bit_length()
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return len(pivots)


def small_squares():
    # P and Q are rectangular identities of their given ranks in adapted bases.
    count = 0
    for a, b, c, d in product(range(3), repeat=4):
        for p, q in product(range(min(a, c) + 1), range(min(b, d) + 1)):
            minima = {}
            for U in product(range(1 << b), repeat=a):
                QU = [x & ((1 << q) - 1) for x in U]
                for V in product(range(1 << d), repeat=c):
                    VP = V[:p] + (0,) * (a - p)
                    mixed = rank(x ^ y for x, y in zip(QU, VP))
                    key = rank(U), rank(V)
                    minima[key] = min(minima.get(key, mixed), mixed)
            for (u, v), actual in minima.items():
                expected = max(0, u - (b - q) - min(v, p),
                               v - (c - p) - min(u, q))
                assert actual == expected, (a, b, c, d, p, q, u, v, actual)
                count += 1
    print(f"Passed {count} dimension/rank tuples")


if __name__ == "__main__":
    sharp_table()
    small_squares()
