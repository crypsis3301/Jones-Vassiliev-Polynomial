"""Finite checks for Fixed ranks in Jones polynomial fibers (Python 3.8+)."""
from itertools import product
from math import comb


def inverse(word):
    return [-s for s in word[::-1]]


def commutator(x, y):
    return x + y + inverse(x) + inverse(y)


def fox_differences():
    # Independent expansion in the twelve strands, without force.py's cabling.
    x = [3, 2, 2, 3]
    y = [4, 5, 5, 4]
    z = [8, 7, 6, 5, 5, 6, -7, -8]
    w = [9, 10, 10, 9]
    middle = commutator(commutator(x, y), commutator(z, w))
    assert len(middle) == 80
    word = [6] + middle + [1, -3, 9, -11]
    # Propagate one basis vector at a time, with exact integer operations.
    for j in range(6):
        colors = [int(i // 2 == j) for i in range(12)]
        for letter in word:
            index = abs(letter) - 1
            a, b = colors[index:index + 2]
            colors[index:index + 2] = (2*a-b, a) if letter > 0 else (b, 2*b-a)
        diff = [colors[i]-colors[i+1] for i in range(1, 11, 2)]
        assert diff == [int(j == i)-int(j == i+1) for i in range(5)]
    print("Fox differences at n=0: a-b, b-c, c-d, d-e, e-f")


def words(k, budget):
    if k == 0:
        yield ()
    else:
        for u in range(budget+1):
            for suffix in words(k-1, budget-u):
                yield (u,) + suffix


def counts():
    total = 0
    for k, budget in product(range(2, 8), range(10)):
        candidates = list(words(k, budget))
        total += len(candidates)
        assert len(candidates) == comb(budget+k, k)
        representatives = {w[:-2]+tuple(sorted(w[-2:])) for w in candidates}
        symmetric = sum(w[-2] == w[-1] for w in candidates)
        assert 2*len(representatives) == len(candidates)+symmetric
        for v, w in product(range(1, 6), repeat=2):
            assert 4*(k*v+k+w-2) <= 4*(v+w+1)*k
    print("Word counts and terminal swaps:", total, "tuples in 60 cases")


def two_coefficient_check():
    # P is the projection onto the turnback H in the basis (H, D).
    from fractions import Fraction as Q
    for a in (Q(2), Q(3), Q(-3, 2)):
        delta = -a**2 - a**(-2)
        for x, y in product(range(-3, 4), repeat=2):
            px = x + y / delta
            for m, n in product(range(-2, 3), repeat=2):
                def value(j):
                    return px + a**(-8*j)*(x+delta*y-px)
                if m != n:
                    assert (value(m) == value(n)) == (y == 0)
                    assert (value(m) == value(n) == 1) == (x == 1 and y == 0)
    print("Two-coefficient test passed at three rational bracket parameters")


if __name__ == "__main__":
    fox_differences()
    counts()
    two_coefficient_check()
