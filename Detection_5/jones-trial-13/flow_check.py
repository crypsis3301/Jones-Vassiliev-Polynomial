"""Independent finite checks accompanying flow-review.md. Uses Python 3 only."""

from collections import Counter
from itertools import product


def rank(columns):
    """Binary rank, with each column represented by the mask of its nonzero rows."""
    basis = {}
    for value in columns:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    return len(basis)


def matrix_test():
    # All A,B,C,D have dimension two. M: A -> C, N: B -> D, L: A -> D.
    # q is the rank of L(ker M) modulo im N. Compare W=1 and W^2=0.
    matrices = list(product(range(4), repeat=2))
    for M, N, L in product(matrices, repeat=3):
        images = [a * L[0] ^ b * L[1] for a, b in product([0, 1], repeat=2)
                  if (a * M[0] ^ b * M[1]) == 0]
        q = rank(list(N) + images) - rank(N)
        zero = [*M, *(x << 2 for x in N)]
        one = [x << 2 for x in L] + [0, 0]
        t = rank(zero)
        assert rank([a ^ b for a, b in zip(zero, one)]) == t + q
        mod_sq = [a ^ (b << 4) for a, b in zip(zero, one)] + [a << 4 for a in zero]
        assert rank(mod_sq) == 2 * t + q
    return len(matrices) ** 3


def levels_test():
    sites = list(product(range(4), range(3)))

    def weight(row, level):
        if row in (1, 2):
            return -1
        return int((row, level) not in [(0, 0), (3, 2)])

    count = 0
    for (j, d), (k, e) in product(sites, repeat=2):
        di = (k - j) - (e - d)
        pair = weight(j, d) + weight(k, e)
        if k > j and di == 1:
            assert pair <= 0
            count += 1
        if di >= 3 and di % 2 == 1 and k - j >= di - 1:
            assert pair == (0 if k - j == 2 else 1 + int(d == 1))
            count += 1
    for x, y, z in product(range(3), repeat=3):
        if x + 2 * y + z <= 2 and x + y + z >= 2:
            for sign in [-1, 1]:
                assert abs(2 * (x - y + z) + sign) != 1
    return count


def table_test():
    sites = {r + str(d) for r, levels in zip("ABCD", ["0123", "23", "01", "0123"])
             for d in levels}
    constant = ["A1C0", "A2C1", "B2D1", "B3D2"]
    linear = ["A0D0", "A3D3"]
    bn = ["A0D2", "A1D3", "A2B2", "A3B3", "C0D0", "C1D1"]

    def ij(s):
        j = "ABCD".index(s[0])
        return j - int(s[1]), j

    for edges in [constant + linear, bn]:
        assert Counter(s for edge in edges for s in (edge[:2], edge[2:])) == Counter(sites)
        for edge in edges:
            i, j = ij(edge[:2])
            u, v = ij(edge[2:])
            if edges == bn:
                assert u - i == 1 and v > j
            else:
                assert u - i == 3 and v - j == 2 + int(edge in linear)
    for row in "ABCD":
        assert sum(1 - 2 * (ij(s)[0] % 2) for s in sites if s[0] == row) == 0
    survivors = sites - {s for edge in constant for s in (edge[:2], edge[2:])}
    assert survivors == {"A0", "A3", "D0", "D3"}
    assert Counter(s[1] for s in survivors if ij(s)[1] % 2) == {"0": 1, "3": 1}
    assert len(sites) == 12 and len(survivors) == 4


if __name__ == "__main__":
    print("Checked", matrix_test(), "matrix triples.")
    print("Checked", levels_test(), "allowed edges on three levels.")
    table_test()
    print("Checked the formal twelve-generator block.")
