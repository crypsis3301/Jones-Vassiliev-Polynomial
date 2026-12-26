"""Finite examples in Paper VII. Standard library only. No assertions on real units."""
from fractions import Fraction
from itertools import product
from math import comb

def rows(d, offset):
    # Bits record the side of a sphere containing each foot.
    for colors in range(1 << (d // 2)):
        row = 0
        for i in range(d // 2):
            if colors & (1 << i):
                j = (2 * i + offset) % d
                row |= (1 << j) | (1 << ((j + 1) % d))
        yield row

def frame(d):
    a, b = list(rows(d, 0)), list(rows(d, 1))
    all_ones = (1 << d) - 1
    # Minimize over the two outer rows independently.
    first = {y: min((x ^ y).bit_count() for x in a) for y in b}
    last = {z: min((z ^ t).bit_count() for t in b) for z in a}
    return min(first[y] + (y ^ z).bit_count() + last[z]
               for y, z in product(b, a) if y != z or y not in (0, all_ones))

def mul(a, b):
    return tuple(sum(a[3*i+k] * b[3*k+j] for k in range(3)) % 3
                 for i, j in product(range(3), repeat=2))

def deck_actions():
    identity = (1,0,0,0,1,0,0,0,1)
    total = 0
    for g in product(range(3), repeat=9):
        if mul(mul(g, g), g) == identity:
            z = tuple((a - b) % 3 for a, b in zip(g, identity))
            assert mul(mul(z, z), z) == (0,)*9
            total += 1
    return total

def main():
    for d in range(4, 19, 2):
        v = frame(d)
        assert v == 4
        print(f"{d:2d} columns, minimum hits separating central feet = {v}")
    total = deck_actions()
    assert total == 729
    print(f"3 x 3 matrices over F3 with g^3=I and (g-I)^3=0 = {total}")
    # Worst allowed margins, with s the unit and epsilon <= 1/128.
    assert Fraction(1, 128) >= Fraction(1, 4*32)
    gain = 16 - 2 - 1 - 1 - Fraction(1,128)
    assert gain > 11
    print(f"lower bound for the weight gain in units of s = {gain}")
    # Sum the charges from all candidate subsets, even the discarded sizes.
    for q in range(101):
        assert sum(Fraction(comb(q, j), 2**q) for j in range(q+1)) == 1
    print("terminal subset charges sum to one for q=0,...,100")

if __name__ == "__main__":
    main()
